"""File-based handoff from standalone potofgold; never imports or executes it."""
import hashlib
import json
from pathlib import Path
if __package__:
    from .potfile_parser import PARSER_REVISION
else:
    from potfile_parser import PARSER_REVISION


def resolve_run(directory, view='entries'):
    directory = Path(directory).resolve()
    manifest_path = directory/'export.json'
    if not manifest_path.is_file():
        raise ValueError('No potofgold export.json; regenerate with potofgold 1.0+, or pass the old merged.potfile directly with explicit format options')
    try:
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        if manifest.get('schema') != 'potofgold.export.v1' or manifest['parser_revision'] != PARSER_REVISION:
            raise ValueError('Unsupported potofgold schema or parser revision')
        if view not in ('entries', 'passwords'):
            raise ValueError('Unsupported potofgold view')
        counts = manifest['counts']
        for key in ('valid_records', 'unique_entries', 'unique_passwords', 'rejected_records', 'conflicting_hashes'):
            if type(counts[key]) is not int or counts[key] < 0:
                raise ValueError('Invalid potofgold counts')
        if view == 'entries' and not counts['unique_entries']:
            raise ValueError('This run has no potfile entries; use --potofgold-view passwords')
        role = 'merged' if view == 'entries' else 'passwords_hex'
        entry = manifest['outputs'][role]
        target = (directory/entry['path']).resolve()
        if not target.is_relative_to(directory) or not target.is_file():
            raise ValueError('Potofgold artifact path escapes its run or is missing')
        digest = hashlib.sha256()
        with target.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024*1024), b''):
                digest.update(chunk)
        if digest.hexdigest() != entry['sha256']:
            raise ValueError('Potofgold artifact checksum mismatch; regenerate the export after editing')
        fmt = manifest['input_format']
        if fmt not in ('auto', 'hashcat', 'john'):
            raise ValueError('Unsupported potofgold potfile dialect')
        separator = bytes.fromhex(manifest['separator_hex'])
        field = manifest['password_field']
        if not separator or b'\r' in separator or b'\n' in separator or (field is not None and (type(field) is not int or field < 1)):
            raise ValueError('Invalid potofgold boundary settings')
        if view == 'passwords':
            fmt, separator, field = 'hex-wordlist', b':', None
        elif fmt == 'auto':
            fmt = 'potfile'
        return target, fmt, separator, field, {'tool': 'potofgold', 'version': manifest['version'],
            'view': view, 'counts': counts, 'artifact': entry['path'],
            'frequency_semantics': 'Distinct original potfile entries; original duplicate frequencies removed' if view == 'entries' else 'Each distinct password byte sequence counted once'}
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
        raise ValueError('Malformed potofgold export manifest') from error

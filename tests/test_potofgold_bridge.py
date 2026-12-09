import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import perp
from potofgold_bridge import resolve_run
from potfile_parser import PARSER_REVISION


class PotofgoldBridgeTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.run=self.root/'cleaned'
        self.run.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def export(self, merged=b'h:$HEX[ff0041]\nh2:pw\n', passwords=(b'\xff\0A',b'pw')):
        (self.run/'merged.potfile').write_bytes(merged)
        (self.run/'passwords.hex.txt').write_bytes(b'\n'.join(word.hex().encode() for word in passwords)+b'\n')
        outputs={role:{'path':name,'sha256':hashlib.sha256((self.run/name).read_bytes()).hexdigest()}
                 for role,name in (('merged','merged.potfile'),('passwords_hex','passwords.hex.txt'))}
        manifest={'schema':'potofgold.export.v1','version':'1.0','parser_revision':PARSER_REVISION,
                  'input_format':'auto','separator_hex':'3a','password_field':None,
                  'counts':{'valid_records':3,'unique_entries':2,'unique_passwords':len(passwords),
                            'rejected_records':0,'conflicting_hashes':0},'outputs':outputs}
        self.save(manifest)
        return manifest

    def save(self, manifest):
        (self.run/'export.json').write_text(json.dumps(manifest),encoding='utf-8')

    def test_manifest_driven_entries_import(self):
        self.export()
        self.assertEqual(perp.main(['--potofgold-run',str(self.run),'-o',str(self.root/'reports')]),0)
        summary=json.loads(next((self.root/'reports').glob('results-*/summary.json')).read_text())
        self.assertEqual(summary['total'],2)
        self.assertEqual(summary['preprocessing']['counts']['valid_records'],3)
        self.assertEqual(summary['preprocessing']['view'],'entries')

    def test_unique_hex_view_is_lossless_for_controls_bom_and_literal_hex(self):
        words=(b'',b'a\nb',b'a\rb',b'\xff\0',b'\xef\xbb\xbf',b'$HEX[4142]')
        self.export(passwords=words)
        path,fmt,sep,field,info=resolve_run(self.run,'passwords')
        self.assertEqual(fmt,'hex-wordlist')
        self.assertEqual([item[1] for item in perp.records(path,fmt,'utf-8',sep,field)],list(words))
        self.assertEqual(info['view'],'passwords')

    def test_custom_boundary_is_carried_without_guessing(self):
        manifest=self.export(merged=b'h|salt|pa|ss\n')
        manifest.update(separator_hex='7c',password_field=2)
        self.save(manifest)
        path,fmt,sep,field,_=resolve_run(self.run)
        self.assertEqual(list(perp.records(path,fmt,'utf-8',sep,field))[0][1],b'pa|ss')

    def test_tampered_artifact_and_path_escape_rejected(self):
        manifest=self.export()
        (self.run/'merged.potfile').write_bytes(b'h:changed\n')
        with self.assertRaisesRegex(ValueError,'checksum'):
            resolve_run(self.run)
        outside=self.root/'outside.potfile'
        outside.write_bytes(b'h:pw\n')
        manifest['outputs']['merged']={'path':'../outside.potfile','sha256':hashlib.sha256(outside.read_bytes()).hexdigest()}
        self.save(manifest)
        with self.assertRaisesRegex(ValueError,'escapes'):
            resolve_run(self.run)

    def test_old_runs_and_unknown_schemas_need_explicit_import(self):
        with self.assertRaisesRegex(ValueError,'regenerate'):
            resolve_run(self.run)
        manifest=self.export()
        manifest['parser_revision']=999
        self.save(manifest)
        with self.assertRaises(ValueError):
            resolve_run(self.run)

    def test_manifest_cannot_be_silently_overridden(self):
        self.export()
        target=self.root/'out'
        self.assertEqual(perp.main(['--potofgold-run',str(self.run),'--format','hashcat','-o',str(target)]),1)
        self.assertFalse(target.exists())

    def test_utf16_and_invalid_hex_fail_before_outputs(self):
        source=self.root/'input.txt'
        source.write_bytes('password\n'.encode('utf-16'))
        target=self.root/'out'
        self.assertEqual(perp.main([str(source),'-o',str(target)]),1)
        self.assertFalse(target.exists())
        source.write_bytes(b'ff0\n')
        with self.assertRaisesRegex(ValueError,'hex wordlist'):
            list(perp.records(source,'hex-wordlist','utf-8',b':',None))

    def test_backups_are_potfiles_and_staging_directories_are_skipped(self):
        source=self.root/'old.potfile.sorted'
        source.write_bytes(b'h:pw\n')
        stage=self.root/'.potofgold-staging'
        stage.mkdir()
        (stage/'old.pot').write_bytes(b'h:ignore\n')
        self.assertIn(source,perp.discover([str(self.root)],True))
        self.assertNotIn(stage/'old.pot',perp.discover([str(self.root)],True))
        self.assertEqual(perp.collect([source],'auto','utf-8',b':',None)[1]['sources'][0]['format'],'potfile')

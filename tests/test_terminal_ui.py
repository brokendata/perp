import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import perp
from terminal_ui import TerminalUI


class TTY(io.StringIO):
    def isatty(self):
        return True


class TerminalTests(unittest.TestCase):
    def setUp(self):
        self.sample = Path(perp.__file__).resolve().parent/'sample/terminal/recovery.potfile'

    def test_standalone_banner_is_available_without_inputs(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            self.assertEqual(perp.main(['--banner', '--no-colour']), 0)
        self.assertIn(f'perp v{perp.VERSION}', stdout.getvalue())
        self.assertIn('?u', stdout.getvalue())
        self.assertNotIn('\x1b', stdout.getvalue())
        self.assertEqual(stderr.getvalue(), '')

    def test_banner_uses_mask_identity_and_narrow_fallback(self):
        for columns in (80, 30):
            stream = TTY()
            with patch('terminal_ui.shutil.get_terminal_size', return_value=os.terminal_size((columns, 24))):
                ui = TerminalUI(no_colour=True, stream=stream)
                ui.banner(perp.VERSION)
            self.assertIn(f'perp v{perp.VERSION}', stream.getvalue())
            self.assertEqual('?u' in stream.getvalue(), columns >= 64)

    def test_redirected_output_is_plain_and_phase_only(self):
        stream = io.StringIO()
        ui = TerminalUI(stream=stream)
        ui.banner(perp.VERSION)
        for completed in (0, 1, 2):
            ui.update({'phase': 'analyse', 'label': 'Reading inputs', 'completed': completed, 'total': 2})
        ui.done('Complete')
        self.assertEqual(stream.getvalue(), '[.] Reading inputs\n[+] Complete\n')

    def test_colour_opt_out_controls_and_terminal_escape_safety(self):
        for no_colour, env in ((True, {}), (False, {'NO_COLOR': '1'}), (False, {'TERM': 'dumb'})):
            with self.subTest(env=env, flag=no_colour), patch('terminal_ui.enable_ansi', return_value=True):
                stream = TTY()
                ui = TerminalUI(no_colour=no_colour, environ=env, stream=stream)
                ui.banner(perp.VERSION)
                ui.update({'phase': 'read', 'label': 'file\x1b[2J\nname', 'completed': 1, 'total': 1})
                ui.error('bad\ninput')
                self.assertNotIn('\x1b', stream.getvalue())
                self.assertIn('file?[2J?name', stream.getvalue())

    def test_two_pass_progress_counts_all_original_bytes(self):
        events = []
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder)/'example.pot'
            source.write_bytes(b'\xef\xbb\xbfh:Demo1!\r\n\r\nh2:$HEX[ff00]\n')
            rows, summary = perp.collect([source], 'hashcat', 'utf-8', b':', None, on_progress=events.append)
            self.assertEqual(summary['total'], 2)
            self.assertEqual(events[0]['completed'], 0)
            self.assertEqual(events[-1]['completed'], 2 * source.stat().st_size)
            self.assertEqual(events[-1]['total'], events[-1]['completed'])
            self.assertEqual(rows[1]['password'], '$HEX[ff00]')

    def test_flag_aliases_keep_reports_identical(self):
        reports = []
        with tempfile.TemporaryDirectory() as folder:
            for flag in ('--no-colour', '--no-color'):
                target = Path(folder)/flag
                stderr, stdout = TTY(), io.StringIO()
                with contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(stdout):
                    self.assertEqual(perp.main([str(self.sample), '--format', 'hashcat', '--no-banner', flag, '-o', str(target)]), 0)
                self.assertNotIn('?u?u?u', stderr.getvalue())
                self.assertNotIn('\x1b', stderr.getvalue()+stdout.getvalue())
                run = next(target.glob('results-*'))
                reports.append((run/'passwords.csv').read_bytes())
                summary = json.loads((run/'summary.json').read_text())
                self.assertEqual(summary['total'], 5)
            self.assertEqual(reports[0], reports[1])

    def test_explicit_ansi_banner_and_version_suppression(self):
        with patch('terminal_ui.enable_ansi', return_value=True):
            stream = TTY()
            TerminalUI(stream=stream, environ={}).banner(perp.VERSION)
            self.assertIn('\x1b[36;1m', stream.getvalue())
        stdout, stderr = TTY(), TTY()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as result:
            perp.main(['--version'])
        self.assertEqual(result.exception.code, 0)
        self.assertEqual(stdout.getvalue(), f'perp {perp.VERSION}\n')
        self.assertEqual(stderr.getvalue(), '')

    def test_conflicting_banner_flags_are_rejected(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as result:
            perp.main(['--banner', '--no-banner'])
        self.assertEqual(result.exception.code, 2)

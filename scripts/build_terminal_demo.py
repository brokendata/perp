"""Record the synthetic CLI sample as an asciicast and a paced terminal GIF.

Pillow is needed only to rebuild the GIF, never to run perp.
"""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import perp


class Recorder(io.StringIO):
    def __init__(self, replacement):
        super().__init__()
        self.events = []
        self.replacement = replacement

    def isatty(self):
        return True

    def write(self, text):
        text = text.replace(self.replacement, './reports').replace('./reports\\', './reports/')
        text = re.sub(r'results-\d{8}-\d{6}(?:-\d+)?', 'results-DEMO', text).replace('results-DEMO\\', 'results-DEMO/')
        self.events.append(text)
        return len(text)


def record():
    events = []
    with tempfile.TemporaryDirectory() as folder:
        for flags in ([], ['--no-banner', '--no-colour'], ['--help']):
            command = 'python3 perp.py ' + (' '.join(flags) if flags == ['--help'] else './sample/terminal/recovery.potfile --format hashcat -o ./reports ' + ' '.join(flags))
            events.append(('\x1b[2J\x1b[H', 0.1))
            events.append(('\x1b[33;1m$ \x1b[0m', 0.3))
            for offset in range(0, len(command), 6):
                events.append((command[offset:offset+6], 0.06))
            events.append(('\r\n', 0.3))
            stream = Recorder(str(Path(folder)/'reports'))
            previous = Path.cwd()
            try:
                os.chdir(ROOT)
                with contextlib.redirect_stderr(stream), contextlib.redirect_stdout(stream), \
                     patch('terminal_ui.enable_ansi', return_value=True), \
                     patch('terminal_ui.shutil.get_terminal_size', return_value=os.terminal_size((96, 27))), \
                     patch.dict(os.environ, {'NO_COLOR': '', 'TERM': 'xterm-256color'}):
                    try:
                        status = perp.main(['--help'] if flags == ['--help'] else ['./sample/terminal/recovery.potfile', '--format', 'hashcat', '-o', str(Path(folder)/'reports'), *flags])
                        if status:
                            raise RuntimeError('Sample command failed')
                    except SystemExit as error:
                        if error.code:
                            raise
            finally:
                os.chdir(previous)
            # Pace real output events for legibility; do not fabricate counters.
            for text in stream.events:
                events.append((text, 0.45 if text.startswith('\r') or '[+]' in text else 0.12))
            events.append(('', 2.8))
    return events


def font_path(explicit):
    candidates = [explicit] if explicit else [
        Path(os.environ.get('WINDIR', '/nonexistent'))/'Fonts/consola.ttf',
        Path('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'),
        Path('/System/Library/Fonts/Menlo.ttc'),
    ]
    return next((path for path in candidates if path and path.is_file()), None)


def render(events, destination, font):
    from PIL import Image, ImageDraw, ImageFont
    face = ImageFont.truetype(str(font), 18) if font else ImageFont.load_default()
    colours = ['#0d1521', '#d5dce5', '#f7bf3b', '#63d5d1', '#77db94', '#ff7c83', '#243247', '#90a1b8']
    palette = [component for colour in colours for component in tuple(bytes.fromhex(colour[1:]))]
    palette += [0] * (768-len(palette))
    rows, columns = 27, 96
    screen = [[(' ', 1) for _ in range(columns)] for _ in range(rows)]
    x = y = 0
    ink = 1
    frames, durations = [], []
    preview_frame = None
    for text, delay in events:
        for token in re.findall(r'\x1b\[[0-9;]*[A-Za-z]|[^\x1b]', text):
            if token.startswith('\x1b['):
                if token == '\x1b[2J':
                    screen = [[(' ', 1) for _ in range(columns)] for _ in range(rows)]
                elif token == '\x1b[H':
                    x = y = 0
                elif token.endswith('m'):
                    codes = token[2:-1].split(';')
                    for code in codes:
                        ink = {'0': 1, '31': 5, '32': 4, '33': 2, '36': 3}.get(code, ink)
                continue
            if token == '\r':
                x = 0
            elif token == '\n':
                x, y = 0, y+1
            elif token.isprintable():
                if x >= columns:
                    x, y = 0, y+1
                if y >= rows:
                    screen.pop(0)
                    screen.append([(' ', 1) for _ in range(columns)])
                    y = rows-1
                screen[y][x] = token, ink
                x += 1
            if y >= rows:
                screen.pop(0)
                screen.append([(' ', 1) for _ in range(columns)])
                y = rows-1
        frame = Image.new('P', (1100, 680), 0)
        frame.putpalette(palette)
        draw = ImageDraw.Draw(frame)
        draw.rectangle((0, 0, 1100, 44), fill=6)
        for left, colour in ((18, 5), (40, 2), (62, 4)):
            draw.ellipse((left, 16, left+10, 26), fill=colour)
        draw.text((94, 10), 'perp | synthetic sample', font=face, fill=1)
        for row, cells in enumerate(screen):
            for column, (char, colour) in enumerate(cells):
                if char != ' ':
                    draw.text((22+column*11, 57+row*21), char, font=face, fill=colour)
        draw.text((22, 643), 'Actual CLI output / replay paced for readability', font=face, fill=7)
        frames.append(frame)
        durations.append(max(40, int(delay*1000)))
        if not text and preview_frame is None:
            preview_frame = frame.copy()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # A completed real sample frame also makes a useful static GIF thumbnail.
    if preview_frame is not None:
        frames.insert(0, preview_frame)
        durations.insert(0, 1200)
    frames[0].save(destination, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    # Useful still for reviewing without an animation player.
    preview = ROOT/'dist/terminal-demo-preview.png'
    preview.parent.mkdir(exist_ok=True)
    (preview_frame or frames[-1]).save(preview)


def build_logo(explicit_font=None):
    from PIL import Image, ImageDraw, ImageFont
    face_path = font_path(explicit_font)
    face = ImageFont.truetype(str(face_path), 28) if face_path else ImageFont.load_default()
    small = ImageFont.truetype(str(face_path), 18) if face_path else ImageFont.load_default()
    lines = (ROOT/'web/logo.txt').read_text(encoding='ascii').splitlines()
    cell = face.getlength(' ')
    image = Image.new('RGB', (900, 350), '#0d1521')
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((1, 1, 898, 348), radius=16, outline='#263b53', width=2)
    palette = {'?u':'#63d5d1', '?l':'#b9a1ff', '?d':'#f7bf3b', '?s':'#77db94'}
    for index, line in enumerate(lines):
        for token in re.finditer(r'\?[ulds]', line):
            draw.text((42 + token.start()*cell, 30+index*34), token.group(), font=face, fill=palette[token.group()])
    draw.text((42, 284), 'Password Excel(lent) Reporting Python', font=small, fill='#d5dce5')
    target = ROOT/'docs/branding/perp-logo.png'
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'docs/media/terminal-demo.gif')
    parser.add_argument('--font', type=Path, help='Optional monospace TrueType/OpenType font')
    args = parser.parse_args()
    build_logo(args.font)
    events = record()
    render(events, args.output, font_path(args.font))
    header = {'version': 2, 'width': 96, 'height': 27, 'title': 'perp synthetic sample (paced replay)', 'env': {'TERM': 'xterm-256color'}}
    cast = [json.dumps(header)]
    timestamp = 0.0
    for text, delay in events:
        if text:
            cast.append(json.dumps([round(timestamp, 3), 'o', text]))
        timestamp += delay
    args.output.with_suffix('.cast').write_text('\n'.join(cast)+'\n', encoding='utf-8')
    print('Created terminal GIF and asciicast from synthetic sample commands.')


if __name__ == '__main__':
    main()

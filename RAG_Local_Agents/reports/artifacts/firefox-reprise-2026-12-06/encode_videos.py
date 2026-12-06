"""Add exact captions below unmodified Firefox frames; keep SRT sidecars."""
import json
from pathlib import Path
import shutil
import subprocess

root = Path.cwd()
recordings = root / '.runtime/qa/reprise-2026-12-06/recordings'
destination = root / 'docs/assets/demos/2026-12-06'
report = json.loads((recordings / 'report.json').read_text())
sources = json.loads((destination / 'sources.json').read_text())
style = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1366
PlayResY: 864
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,24,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,1,0,2,35,35,20,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''


def stamp(milliseconds):
    value = max(0, round(milliseconds / 10))
    return f'{value // 360000}:{value // 6000 % 60:02d}:{value // 100 % 60:02d}.{value % 100:02d}'


for scenario in report['scenarios']:
    name = scenario['name']
    captions = scenario['captions']
    lines = []
    for index, caption in enumerate(captions):
        end = (captions[index + 1]['start_ms'] if index + 1 < len(captions) else scenario['duration_ms']) - 40
        text = caption['text'].replace('\\', '\\\\').replace('{', '\\{').replace('}', '\\}').replace('\n', r'\N')
        lines.append(f"Dialogue: 0,{stamp(caption['start_ms'])},{stamp(end)},Default,,0,0,0,,{text}")
    ass = recordings / (name + '.ass')
    ass.write_text(style + '\n'.join(lines) + '\n')
    shutil.copy2(recordings / (name + '.srt'), destination / (name + '.fr.srt'))
    command = ['ffmpeg', '-hide_banner', '-nostdin', '-y', '-i', scenario['raw_video'],
               '-filter_threads', '1', '-vf', f'pad=iw:ih+96:0:0:black,ass={ass}',
               '-c:v', 'libx264', '-threads', '2', '-preset', 'medium', '-crf', '22',
               '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart',
               '-metadata', f'title={name} — Firefox réel, moteur indisponible',
               '-metadata', 'copyright=Copyright © 2023 W3C. https://www.w3.org/copyright/document-license-2023/',
               '-metadata', 'comment=Originals: ' + ' ; '.join(item['source_url'] for item in sources)
               + ' . No model generation evaluated.', str(destination / (name + '.mp4'))]
    with (recordings / (name + '-encode.log')).open('w') as log:
        subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)
    metadata = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=width,height,codec_name',
        '-of', 'json', str(destination / (name + '.mp4'))], text=True))
    print(name, json.dumps(metadata))

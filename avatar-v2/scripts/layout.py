"""Apply avatar-v2 geometry to new Jianying draft objects before serialization."""
from copy import deepcopy
import json
from pathlib import Path

# x, y, zoom, font size, Jianying resource ID
HEI = '6740499317733200388'
SONG = '7130644288047682085'
LAYOUT = {
    'title': (0, 1161, 1.16, 13, HEI),
    'edition': (266, 758, .66, 15, HEI),
    'opening': (0, 0, 1, 9, SONG),
    'body': (0, -381, 1, 8, SONG),
    'drawing': (0, -1224, 1, None, None),
}


def apply(role, segment, material=None, donor=None):
    """Use an existing verified font material, retaining the target text and outline."""
    x, y, scale, size, font = LAYOUT[role]
    if font:
        source = donor or material
        if str(source.get('font_resource_id')) != font or not Path(source.get('font_path') or '').is_file():
            raise ValueError(f'{role}: missing verified font {font}')
        content = json.loads(material['content'])
        if role == 'title' and len([s for s in content['text'].splitlines() if s.strip()]) != 3:
            raise ValueError('主标题需按本篇内容排成三行')
        if not content.get('styles'):
            raise ValueError('缺少文字样式')
        for key, value in source.items():
            if key.startswith('font_') or key == 'fonts':
                material[key] = deepcopy(value)
        for entry in material.get('fonts', []):
            entry.update(path=source['font_path'], id=material['id'])
        for style in content['styles']:
            style.update(size=size, font={'id': font, 'path': source['font_path']})
        if role in ('opening', 'body'):
            # Keep the verified YanSong shadow instead of legacy body outlines.
            native = json.loads(source['content'])['styles'][0]
            for key, value in source.items():
                if key.startswith('shadow_') or key == 'has_shadow':
                    material[key] = deepcopy(value)
            for style in content['styles']:
                style['strokes'] = []
                if 'shadows' in native:
                    style['shadows'] = deepcopy(native['shadows'])
            material['border_width'] = 0
        material.update(font_size=size, alignment=1, content=json.dumps(content, ensure_ascii=False))
    segment['clip'].update(transform={'x': x/1080, 'y': y/1920}, scale={'x': scale, 'y': scale})


def subtitle(segment, material, boundary_us, song_donor):
    t = segment['target_timerange']
    if t['start'] < boundary_us < t['start'] + t['duration']:
        raise ValueError('字幕跨切图点，先按口播拆句')
    apply('opening' if t['start'] < boundary_us else 'body', segment, material, song_donor)

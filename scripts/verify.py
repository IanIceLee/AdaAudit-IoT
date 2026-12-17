"""Check release integrity, group separation, image coverage and reported measurements."""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def verify(raw=None):
    manifest = (ROOT / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for line in manifest:
        digest, name = line.split('  ', 1)
        path = ROOT / name
        check(ROOT in path.resolve().parents, name)
        check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
    print(f'Checked {len(manifest)} files')
    config = json.loads((ROOT / 'configs/partitions.json').read_text())
    for dataset, info in config.items():
        groups, images, counts = {}, set(), Counter()
        with (ROOT / 'splits' / (dataset + '.csv')).open(encoding='utf-8', newline='') as file:
            for row in csv.DictReader(file):
                image, group, split = row['image'], row['group_id'], row['split']
                check(image and group and image not in images, image)
                check(not Path(image).is_absolute() and '..' not in Path(image).parts, image)
                if raw is not None:
                    check((raw / image).is_file(), 'Missing image ' + image)
                check(groups.setdefault(group, split) == split, 'Group overlap ' + group)
                counts[split] += 1
                images.add(image)
        check(dict(counts) == info['counts'], dataset)
        print(f'{dataset}: {len(images):,} images, {len(groups)} groups')
    for name in ('jetson_power', 'jetson_engines'):
        with (ROOT / 'results' / (name + '.csv')).open(newline='') as file:
            for row in csv.DictReader(file):
                n = int(row.get('frames') or row['total_frames'])
                fps = n / float(row['elapsed_sec'])
                check(math.isclose(fps, float(row['fps'])), name + ' fps')
                energy = 1000 * float(row['mean_power_w']) / fps
                check(math.isclose(energy, float(row['mj_per_frame'])), name + ' energy')
                check(0 < float(row['p50_ms']) <= float(row['p99_ms']), name + ' latency')
    print('Measurements verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', type=Path, help='Optional root of the four original collections')
    verify(parser.parse_args().raw)

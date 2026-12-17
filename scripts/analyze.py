"""Derive comparisons from the released aggregate records. Writes only to stdout."""
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / 'results' / (name + '.csv')).open(encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file))


def indexed(records, key, value):
    table = {}
    for row in records:
        pair = row['pair']
        table.setdefault(pair, {})[row[key]] = row[value] if value else row
    return table


def analyze():
    print('Post-drift AUROC at fixed 30% upload | Static-Unc | ORD-DTR | difference')
    scores = indexed(rows('recalibration'), 'method', 'post_drift_auroc')
    tests = {r['pair']: float(r['mean']) for r in rows('paired_tests')
             if r['comparison'] == 'dual_gated_vs_static_unc' and r['metric'] == 'post_drift_auroc_gain'}
    for pair, methods in scores.items():
        base = float(methods['static_unc'])
        full = float(methods['online_dual_gated'])
        if not math.isclose(full - base, tests[pair], abs_tol=1e-10):
            raise ValueError(pair + ' paired gain')
        print(f'{pair:30} {base:.4f}  {full:.4f}  {full-base:+.4f}')

    print('\nSeven-stage replay | fixed | adaptive | uploads saved | IPCW-2S bias')
    duty = [r for r in rows('offloading') if r['stream'] == 'factory_duty_cycle_7stage']
    biases = []
    for pair, policies in indexed(duty, 'policy', None).items():
        fixed = float(policies['fixed_p1_030']['mean_s1_upload_rate'])
        adaptive = policies['ada_audit_bounded']
        rate = float(adaptive['mean_s1_upload_rate'])
        bias = float(adaptive['ipcw_cv_bias'])
        biases.append(abs(bias))
        print(f'{pair:30} {fixed:.2%}  {rate:.2%}  {1-rate/fixed:.2%}  {bias:+.6f}')
    print(f'Maximum absolute bias: {max(biases):.4f}')

    print('\nMeasured network replay | backpressure drops per input frame')
    for row in rows('network'):
        rate = int(row['dropped_backpressure']) / int(row['stream_frames'])
        print(f"{row['link_mbps']} Mbps  {row['mode']:16}  {rate:.1%}")

    print('\nProjected cameras per access point | cameras per GPU')
    cfg = json.loads((ROOT / 'configs/platform.json').read_text())
    available = cfg['capacity_link_mbps'] * cfg['capacity_utilization']
    projected = {}
    for row in rows('capacity'):
        # Use the recorded bitrate to avoid compounding rounded upload fractions.
        link = math.floor(available / float(row['per_camera_bitrate_mbps']))
        gpu = math.floor(cfg['measured_rtx3090_convnext_imgs_per_sec'] /
                         (cfg['reference_fps'] * float(row['mean_upload_rate'])))
        if link != int(row['max_cameras_per_20mbps_ap']) or gpu != int(row['max_cameras_per_rtx3090']):
            raise ValueError(row['policy'])
        projected[row['policy']] = link
        print(f"{row['policy']:30} {link}  {gpu}")
    ratio = projected['ada_audit_iot_int8'] / projected['edge_int8_fixed30_jpeg']
    print(f'Projected access-point capacity ratio: {ratio:.2f}x')


if __name__ == '__main__':
    analyze()

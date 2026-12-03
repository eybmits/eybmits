"""Run the checks for this manuscript and record their outputs."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CHECKS = (
    'comparator_certificate', 'check_pivot_witness', 'comparator_witness',
    'four_list_prefix', 'prefix_product_check', 'selector_state_check',
    'selected_state', 'check_occupancy', 'check_projection',
)

def main():
    if not __debug__:
        raise SystemExit('Run without -O so the mathematical assertions are active.')
    records = []
    for name in CHECKS:
        result = subprocess.run([sys.executable, str(ROOT / (name + '.py'))],
                                check=True, stdout=subprocess.PIPE, text=True)
        record = f'[{name}]\n{result.stdout.strip()}'
        print(record, flush=True)
        records.append(record)
    out = ROOT.parent / 'data'
    out.mkdir(exist_ok=True)
    (out / 'verification.txt').write_text('\n\n'.join(records)+'\n')

if __name__ == '__main__':
    main()

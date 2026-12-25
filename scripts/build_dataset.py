# Pipeline: rebuild all processed data from the raw data
# Run from the main folder: python scripts/build_dataset.py
#
# Part 1: run all cleaning scripts and the timeline check, one after another.
# Part 2: join the cleaned files on year, save the combined dataset and check all output files.
# The Wikipedia scraping (Q9) is not run again: the downloaded page is saved in data/raw/wikipedia/.

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # main folder of the project
SCRIPTS = ROOT / 'scripts'

# the steps of the pipeline, in this order
STEPS = [
    'q1_clean.py',
    'q2_clean.py',
    'q3_clean.py',
    'q6_clean.py',
    'timeline_check.py',
    'combined_dataset.py',
    'check_outputs.py',
]

print('Pipeline: rebuild data/processed/ from data/raw/', flush=True)
for number, script in enumerate(STEPS, start=1):
    print(f'\n[{number}/{len(STEPS)}] {script}', flush=True)
    result = subprocess.run([sys.executable, str(SCRIPTS / script)], cwd=ROOT)
    if result.returncode != 0:
        print(f'\nStopped: {script} failed. Fix it and run the pipeline again.')
        sys.exit(1)

print(f'\nPipeline finished: all {len(STEPS)} steps passed.')
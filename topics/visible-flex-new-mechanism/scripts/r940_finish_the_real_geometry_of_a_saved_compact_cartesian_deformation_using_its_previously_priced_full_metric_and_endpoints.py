"""Reuse the actual compact program, its returned independent price and its physical endpoints."""
from pathlib import Path
import json
import attained_compact_geometry as law
RUN=48958490898
HASH='c47e072d4832a933d5d2ff094c2a61d33673d634f755561b646934e3a2ef3e59'
if __name__=='__main__':
    report=json.loads((Path('previous')/law.OUT).read_text())
    if not any(x.get('endpoint',{}).get('valid') and 'independent' in x for x in report['trials']):raise ValueError('no authenticated previously priced field')
    law.main(saved_report=law.OUT)

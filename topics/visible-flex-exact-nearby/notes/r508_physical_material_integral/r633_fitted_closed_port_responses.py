"""Combine a fitted correction with the complete meridian loads and five physical borders."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

from r623_parameter_and_field_skew import get_json
from r633_closed_active_diagnostic import calculate,read_sources
from r633_localized_turn_reactions import run

BARE='b30930b349ae640aa4021c0fd5aa5d0e5ed7b5985b0f027fcd030375c897c937'
CANDIDATES={
    'P10':('10db99fc611e3e3864a036d1c2df06f3dcca00126d78c9a5f5c08ab55b997092',
           ('11b064be6a51821fe47e3524c02b5780cb801fbc381e10fc03b6cf0643e2df50',
            'd1ffb56ce57418e220afa845401d52ddf788281008ef85fc922cf2fc4d56b89f')),
    'fitted':('7fe4248c074cee72be019bd3886733b1bfdf69076dfb4e9aab17261d192892df',
              ('2424c56c2018c0944cf0804e0d0aa3f19e26b7c629c3363e737ad7e5bbbb77a8',
               '0bdc2c1cb99588c401f4149b105732a48dc0155105ae64864bc5afbde7371902'))}

def verify(base,output,bare_sha=BARE):
    reports={}
    name='bare-reference-force-and-signed-stress-sectors.json'
    raw=get_json(base/'bare',name,bare_sha)
    if len(raw['rows'])!=4:raise ValueError('incomplete two weights and rays')
    for mode,(sha,matrix) in CANDIDATES.items():
        folder=output/mode;folder.mkdir(exist_ok=True,parents=True)
        shutil.copy2(next((base/'bare').rglob(name)),folder/name)
        run(base,folder,base/mode,sha,matrix)
        source=folder/'corrected-bare-force-and-material-reactions.json'
        # Keep the uniquely identified observation inputs in the read directory.
        for key in ('prev','obs','phase','native','dual'):
            for f in (base/key).rglob('*.json'):
                shutil.copy2(f,folder/f.name)
        fingerprint=hashlib.sha256(source.read_bytes()).hexdigest()
        unit=read_sources(folder,source.name,fingerprint)
        result={rho:calculate(unit,rho,None) for rho in ('4.79154e-10','2.43e-10')}
        reports[mode]=dict(rows=result,source=fingerprint,turns=sha,bare=bare_sha)
        print('FIVE_PHYSICAL_BORDERS',mode,json.dumps(reports[mode],sort_keys=True),flush=True)
    (output/'fitted-complete-five-physical-borders.json').write_text(json.dumps(reports,sort_keys=True,allow_nan=False)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--bare-sha',default=BARE)
    o=p.parse_args();verify(o.base,o.output,o.bare_sha)

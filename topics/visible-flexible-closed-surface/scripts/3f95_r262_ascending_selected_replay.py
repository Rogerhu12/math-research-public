"""Reconstruct only the selected numerical ascending-crown family and its two historical fixed levels."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
fixed=module("3f95_r262_ascending_crown_fixed")
source=fixed.source
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","data","out"):p.add_argument("--"+k,type=Path,required=True)
    o=p.parse_args()
    o.out.mkdir(parents=True,exist_ok=False)
    fam=source.inc.IncomingCuts(o.manifest,o.data);s0=.85
    port=fam.at(s0,0)
    lm=source.left(port,source.MID);mu=(float(lm[0,0,:,0].mean()),float(lm[0,0,:,2].mean()))
    d=source.Design((1.05,1.25,.07,.4089625397995302,0.),mu)
    t,u=source.grid(143,631,True)
    g=source.metric(port,t,source.physical(lm,None,t,source.MID,d),d)
    y=source.physical(source.left(port,u),None,t,u,d)
    row=dict(s0=s0,d=list(d),fine=source.observe(y,g),common_metric_sha=source.digest(g))
    packet=dict(donor=port.payload_sha,source=source.inc.core.arc.hashfile(Path(source.__file__)),
                crown=source.inc.core.arc.hashfile(Path(source.crown.__file__)),final=[row])
    file=o.out/"selected-canonical-input.json";file.write_text(json.dumps(packet,allow_nan=False)+"\n")
    source.emit("one_selected_ascending_input",replayed_search_run=46310767429,common=row["common_metric_sha"],
                historical_numerical_common=(row["common_metric_sha"]=="e067afbc99dc898b779f618d8f2dfc56f625e824bad5d2deb5d51d4a8c9ebd1e"),
                true_donor=port.payload_sha)
    sys.argv=[fixed.__file__,"--manifest",str(o.manifest),"--data",str(o.data),"--screen",str(file),
              "--out",str(o.out/"fixed"),"--steps","8","--modal-recovery"]
    fixed.main()
if __name__=="__main__":main()

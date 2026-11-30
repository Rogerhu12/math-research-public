"""Finite prefix coupled to the linear Dirichlet-to-Neumann map of the smooth regular polar disk."""
import argparse
import json
from pathlib import Path

from solve import HERE, digest, run
from turn_profile import KIND

METRIC_SHA="390eb46eedd4e74e3c414fd26affae5e8b611727555c0dd7dcbe9f9895a5360a"
PORT_SHA="dba0af66fd538d7e797b153cf3765ea9d539ccf94726c49f3ec2d4d885ed494c"


def provider():
    metric=HERE/"regular_polar_metric.json"
    port=HERE/"regular_polar_port.json"
    if digest(metric)!=METRIC_SHA or digest(port)!=PORT_SHA:
        raise ValueError("The specified regular higher-frequency cap differs")
    cfg=json.loads(metric.read_text())
    p=json.loads(port.read_text())
    if p["full_config_sha256"]!=METRIC_SHA or p["modes"]!=list(range(2,49,2)):
        raise ValueError("Different regular polar modes")
    r,w=cfg["rCut"],cfg["wCut"]
    cut=dict(radius=r,backgroundSlope=w,backgroundSecond=0.0,E=1+w*w,Ep=0.0,_prefix_bridge={"kind":KIND})
    return dict(cut=cut,parameters=p,modes=p["modes"],linearSlope=p["D"]),port


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--restart",type=Path);p.add_argument("--freeze",type=Path);p.add_argument("--fixed",action="store_true")
    p.add_argument("--q",type=float,required=True);p.add_argument("--modes",type=int,required=True)
    p.add_argument("--turn-caps",nargs=2,type=float,default=[1.5,1.9]);p.add_argument("--linear-peak",type=float,default=.5457)
    p.add_argument("--tol",type=float,required=True);p.add_argument("--max-nodes",type=int,default=3200)
    run(p.parse_args(),provider)

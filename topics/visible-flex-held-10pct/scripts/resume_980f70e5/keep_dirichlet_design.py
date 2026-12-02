"""Reconstruct the physically changed rim, free R229 axis and both fixed numerical Dirichlet inputs."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from macro_axis_port import END, make, radial_port

BASE = 'ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3'
FRESH = '5b2249d6fbf1766905a940050af3993e78781f698698145f59b673695d192afa'
AXIS = '26fb79ad888f76b6afd9db4f44369edc7417a824b9e787ff9e63d8110face6da'
CHANGES = {
    2: '0x1.422aca7c26795p-9',
    4: '-0x1.b2068182af268p-17',
    6: '0x1.120d9ae3c0c4ep-19',
    8: '-0x1.a0c6717e955c4p-23',
    10: '-0x1.42005b64a634bp-27',
    12: '-0x1.9b69179bd08e6p-25',
    14: '0x1.704a7546baf64p-30',
    16: '-0x1.ab5602a1360b5p-32',
    18: '0x1.3efbd5cf00d72p-33',
    20: '0x1.526724d52d83ep-35',
    22: '-0x1.318cd5d7339afp-38',
    24: '0x1.ef263ef96ce50p-35',
    26: '-0x1.3876232e42936p-35',
    28: '0x1.3dee4f46083a4p-35',
}
PARAMETERS = {
    2: Q('15743272919600037/50000000000000000000'),
    3: Q('-9747551326394341/5000000000000000000000'),
    4: Q('33397946705794483/5000000000000000000000000'),
    5: Q('30512172818359431/10000000000000000000000000'),
}
LAMBDA=Q('5239745146577697/6250000000000000')
POLE=1.2312483980491513


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--raw',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    assert sha(a.raw)==BASE
    rim=json.loads(a.raw.read_text())
    for k,v in CHANGES.items():rim['z_even_cos_hex'][k//2-1]=v
    file=a.out/'dirichlet-updated-rim.json';file.write_text(json.dumps(rim,indent=2,ensure_ascii=False)+'\n');assert sha(file)==FRESH
    X,z=make(PARAMETERS,5,LAMBDA);jet=[[float(row.get(k,0)) for k in range(0,11,2)] for j in (0,1) for row in [radial_port(X,END,j)[2]]]
    axis=dict(jets=jet,macro=z['macro_upper'],deep=z['deep_upper'],p=z['parameters'],lam=z['lambda_ratio'])
    file=a.out/'dirichlet-updated-axis.json';file.write_text(json.dumps(axis)+'\n');assert sha(file)==AXIS
    for tag,nr,nt in [('updated',384,256),('fine',768,512)]:
        opts=dict(trace=dict(m=144,N=2048,inner=.2566,step=.00012),solve=dict(nr=nr,nt=nt,poleAbsolute=POLE),
                  rawSha=FRESH,axisSha=AXIS,rebuildSpeed=True)
        (a.out/('dirichlet-'+tag+'-options.json')).write_text(json.dumps(opts,indent=2)+'\n')


if __name__=='__main__':main()

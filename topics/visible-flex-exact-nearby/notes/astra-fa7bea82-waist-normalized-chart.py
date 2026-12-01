"""Admission of the physical root-even input chart of the normalized waist lift."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import flint
import numpy as np


def load(path,name):
    spec=spec_from_file_location(name,path)
    mod=module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path)
    p.add_argument('--work',required=True,type=Path)
    a=p.parse_args()
    t=a.repo/'topics/visible-flex-exact-nearby'
    checker=t/'notes/astra-fa7bea82-waist-normalized-lift.py'
    require=lambda path,sha: hashlib.sha256(path.read_bytes()).hexdigest()==sha
    assert require(checker,'a1c83224410bfbdf9c01ddaf6c97b9c47c95bb562e33dabbe67684cc091fa7e9')
    assert require(a.work/'normalized-lift.json','b63c7dbb532267125cc323ced428ca8edb24e2e4a87bb3f3e638b664f466ab46')
    core=load(checker,'normlift'); ar=load(t/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py','ratar')
    up=load(t/'notes/astra-fa7bea82-waist-signed-lift.py','lift').up
    flint.ctx.prec=256
    # Restore the already defined signed head, then test a new left inverse.
    M0,_,displacement=core.angular(t,a.repo)
    R=ar.Rat.from_array
    M=R(M0)
    buf=(a.work/'anchors/negative_state_192/3073.bin').read_bytes()
    ar.check(ar.sha(buf)=='95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac','original signed waist')
    state=np.frombuffer(buf,dtype='<f8').reshape(385,128)
    W=R([[-F(float(v))/(4*j) for v in row] for j,row in enumerate(state[:128],1)])
    I=ar.identity(1,128)[:96,:]
    X=R(np.linalg.solve(W.numeric().T,I.numeric().T).T)
    r=up((I-X@W).frob2())/F('.000016724476')
    X=X[:,:120]
    J=X@M
    err=r*F('1.02')+F(7330)*F('2e-13')
    ar.lower(J,F('8.50')+err)
    D=R(np.linalg.solve(J.numeric(),X.numeric()))
    ar.upper(D,F('1.36157'))
    sub=(up((X-J@D).frob2())+r+err*F('1.36157'))/F('8.50')
    ar.check(sub<F('.00001'),'whole chart rectangular inverse defect')
    A=core.A
    fee=A('1.36158')*(displacement(96)+A('1.017').sqrt()*A('1.335')/4)
    ar.check(fee<A('.459') and A('.73524954')/(A('8.50')*(1-A('.459')))<A('.160'),'true root-even chart isomorphism')
    output={'source':ar.sha(Path(__file__).read_bytes()),'normalized_lift':'b63c7dbb532267125cc323ced428ca8edb24e2e4a87bb3f3e638b664f466ab46',
            'compound_chart_head_lower':'8.50','whole_left_preconditioned_upper':'1.36158','full_chart_relative_fee':'.459','true_root_coordinate_inverse':'.160'}
    raw=ar.canonical(output)
    (a.work/'normalized-chart.json').write_bytes(raw)
    print(len(raw),ar.sha(raw),flush=True)


if __name__=='__main__':
    main()

"""Exact dyadic outer trace certificate for the finite material-phase family."""
from fractions import Fraction as F
from hashlib import sha256
import argparse
import numpy as np

def run(path):
    f=np.load(path);co=f['coeff'];k=f['knots'];desc=f['desc'];sha=sha256(co.astype('<f8').tobytes()).hexdigest()
    assert sha=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'
    col=np.where(np.all(desc==[9,2,0],axis=1))[0].item()
    p=F(float(co[-1,col]));length=[1-F(float(v)) for v in k[-9:-6][::-1]]
    v=F(60)*p/(length[0]*length[1]*length[2])
    assert p==F(399917874906653,36893488147419103232) and v>F(149,100)
    print('position dyadic',p,'knot distances',length,'inward third vertical cosine 9',v,'decimal',float(v))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('position');run(p.parse_args().position)

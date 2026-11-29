"""Recovered original R773 material keys and the physical positive-collar coordinates."""
from fractions import Fraction as F
from hashlib import sha256

B=F(11,50)
L0=F(1,512)
LEFT=L0/4
RIGHT=L0/2
RHO={-1:F(15,44),1:F(1)}
PACKS={
    'prepared_8_32_5_1_6':(832415,'e1635c1ae23cd5f49e2c96951b7ce4ee68e5254e489e879b15f8280c11fa2b5b'),
    'prepared_8_32_6_2_9':(2522048,'c88cfbf17a7ca2d7a0e4ac2940a5e520a415a0dd1b69cf19e1711a669a57d1b0'),
}


def native_address(side,j,r):
    if side not in RHO or j not in (2,3) or isinstance(r,float):raise ValueError('Expected a prescribed exact native radius.')
    raw=f'r773_actual_positive_xyz_{side}_{j}_{F(r)}'
    return raw,'native_'+sha256(raw.encode()).hexdigest()

"""Receive the true selected high observation of the whole finite physical low response."""
import argparse,hashlib,json
from fractions import Fraction as F
from pathlib import Path
from math import isqrt

def root(x,degree=2,bits=110):
    q=F(x)*(1<<(bits*degree));z=-((-q.numerator)//q.denominator)
    if degree==2:k=isqrt(z)
    else:
        lo=0;hi=1
        while hi**degree<z:hi*=2
        while hi-lo>1:
            m=(hi+lo)//2
            if m**degree>=z:hi=m
            else:lo=m
        k=hi
    return F(k+(k**degree<z),1<<bits)

def main():
    p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);w=p.parse_args().work
    r=(w/'complete-141-low-waist.json').read_bytes()
    assert hashlib.sha256(r).hexdigest()=='131e881cd03b06883bd3286ad1ed933f6ce57586fcd0408b245616ce1c8db2b0'
    a={k:F(v) for k,v in json.loads(r)['costs'].items()}
    x,y=a['root_even'],a['stable'];g0,g1=F('.000008487561'),F('.000002820521')
    whole=F('.73524954')*root(1/F('.983'));k=F('3.877496')*F('7.83')/F('.73524916')
    jroot=x*root((g0/k)**2+F('.00000025733669')**2+F('.00000001304010')**2)+y*root((g1/k)**2+F('.00000008602772')**2+F('.00000000433810')**2)
    droot=x*F('.00000000027735')+y*F('.00000000008794')
    j=root(a['J2']**2+jroot**2);d=a['tent']+droot
    strong=F('.00238')*F('8.22')*F('1.36')
    weak=F('7.83')*root(F(1,388**5),6)
    c=F('134.205547');aa=strong*c;bb=strong*root(2)+weak
    beta=aa+root(aa*aa+bb*bb)
    pos=beta*j+strong*root(1+384**2)*d
    # R235 began by taking 208 times the entire ordinary volume norm.
    ordinary=(x*F('.0000006516045')+y*F('.00000001734248'))/208
    taper=(strong*F('1263.110255')+bb*F('4.70032'))*ordinary
    pilot=F('7.83')*(x*F('4.344590263e-8')+y*F('4.759415492e-8'))
    rootneg=whole*(x*(F('.000000766282373')+F('2e-16'))+y*(F('.000000254967970')+F('2e-16')))
    s=max(whole,388*F('.00238'))
    neg=s*(a['neg_high97']+x*(F('2.185893185e-9')+F('6.198022038e-9'))+y*(F('7.52923831e-10')+F('3.166354426e-9')))
    h=a['nom_high']+pos+taper+pilot+neg+rootneg
    vals=dict(strong=strong,weak_high=weak,dual_coefficient=beta,root_J=jroot,combined_J=j,combined_direct=d,
              joint_positive=pos,taper=taper,positive_pilots=pilot,negative_grid_and_pilots=neg,
              other_negative_terminal_height=rootneg,nominal=a['nom_high'],whole=h,
              calibrated=h*a['inverse'])
    ceiling=lambda x:str(F(-((-x*(1<<95))//1),1<<95))
    data=(json.dumps({'source':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'grid':hashlib.sha256(r).hexdigest(),
        'costs':{k:ceiling(z) for k,z in vals.items()}},sort_keys=True,separators=(',',':'))+'\n').encode()
    (w/'physical-whole-low-to-high.json').write_bytes(data)
    print(len(data),hashlib.sha256(data).hexdigest());print({k:float(z) for k,z in vals.items()})
if __name__=='__main__':main()

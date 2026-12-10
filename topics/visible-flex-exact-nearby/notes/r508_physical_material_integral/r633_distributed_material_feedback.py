"""Refine the scalar feedback at the measured millionth gap, using the certified small ports."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
from r633_global_material_observation_certificate import small, inverse, inertia, PERT, DELTA, SCALE

PORTS={('domain',-1):'1cc3feb0d8e179176d758708a0e8279187cd73c44ebd84452385121cbf180f0e',
       ('domain',1):'e40ee692a09195bb67c2692a4eb128cc7aa8e8719fab7a19db3f5582d9ce4bc3',
       ('range',-1):'5906fd2e5308f0744244dd79e2f13f746ba58a919bf85d378187fb49bb82ceb7',
       ('range',1):'687366333b0ffe02e622c3347e8c366e26269245d79d8e83abc87e331c8994c8'}
IDS={('domain',-1):16347826891,('domain',1):16348742633,
     ('range',-1):16347169445,('range',1):16349386471}

def measure(root):
    c=F('1e-6');rho=F('4.79154174e-10');results={}
    for key,o in (('domain',-1),('range',1)):
        faces=[]
        for side in (-1,1):
            path=root/(str(IDS[key,side])+'.zip')
            if hashlib.sha256(path.read_bytes()).hexdigest()!=PORTS[key,side]:raise ValueError('input')
            with ZipFile(path) as z:
                name,=[p for p in z.namelist() if p.endswith('-global-observations.json')]
                faces.append(json.loads(z.read(name)))
        lo,up=faces
        if any(lo[k]!=up[k] for k in ('key','proposal','finite','width')):raise ValueError('unmatched ports')
        base=small(lo,up,c,o,2)
        gram=[[F(x) for x in row[:4]] for row in lo['gram'][:4]]
        inv=inverse([r[2:] for r in gram[2:]])
        sch=[[gram[i][j]-sum(gram[i][k+2]*inv[k][l]*gram[l+2][j] for k in range(2) for l in range(2)) for j in range(2)] for i in range(2)]
        det=sch[0][0]*sch[1][1]-sch[0][1]**2
        e=max(det/(sch[0][0]+sch[1][1]),min(sch[0][0],sch[1][1])-abs(sch[0][1]))
        width=F(lo['width']);j2=1+(1+1062**2)*(width/11)**2
        def test(m):
            s=c*m
            a=[r.copy() for r in base]
            for i in range(4):
                for j in range(4):
                    a[i+6][j+6]-=gram[i][j]/(s*(1-DELTA)/2*int(SCALE)**2)
            num=8773825+lo['count']-up['count']+inertia(a)-2-4
            split=2*s*(1/DELTA-1)
            need=c+PERT+split*F(lo['finite'])/e
            rooms=[F('.49')*(F('2.13e-6')-F(v['field'])-F('3e-11')-rho) for v in faces]
            zero=F('.09989084022195')-2*need*j2-split*F('5.073e-14')/e
            return dict(s=str(s),multiple=str(m),count=num,required=str(need),rooms=list(map(str,rooms)),
                        zero=str(zero),passed=num==8773827 and need<min(rooms) and zero>F('.0998'))
        grid=10**6;low=16*grid;high=64*grid
        assert not test(F(low,grid))['passed'] and test(F(high,grid))['passed']
        while high-low>1:
            mid=(high+low)//2
            if test(F(mid,grid))['passed']:high=mid
            else:low=mid
        results[key]=dict(below=test(F(low,grid)),above=test(F(high,grid)),gramSchur=str(e),original=test(F(64)))
    return results


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('four_archives',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();d=measure(a.four_archives)
    a.out.write_text(json.dumps(d,sort_keys=True)+'\n')
    print({k:(v['below']['multiple'],v['below']['count'],v['above']['multiple'],v['above']['count']) for k,v in d.items()})

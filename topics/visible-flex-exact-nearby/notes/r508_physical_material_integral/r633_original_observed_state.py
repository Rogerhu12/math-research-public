"""Combine the two original Riesz observations with the actual two global trace bounds."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile
from r633_rebalanced_quarter_source import reprice, root

def load(base, z, sha, member):
    path=base/z
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    with ZipFile(path) as arc:
        return json.loads(arc.read(member))

def matrix(a,b):
    return [[sum(x*y for x,y in zip(row,col,strict=True)) for col in zip(*b,strict=True)] for row in a]

def calc(base):
    shift=(base/'original-shifted-reserve.json').read_bytes()
    assert hashlib.sha256(shift).hexdigest()=='a89028554a9914adc426f8b2fc48fb1b3c5beafd77020e2b2208c3048300cb05'
    beta,=[b for b in json.loads(shift)['softState'] if b.get('alpha')=='1/4' and b['certified']]
    assert F(beta['nu'])==F('5e-9') and beta['negative']==8773827
    info=reprice()
    c,nu=F('1e-8'),F(beta['nu'])
    sigma=F(info['source'])
    q=root(sigma**2/(c+nu))
    d=load(base,'domain-lower.zip','1cc3feb0d8e179176d758708a0e8279187cd73c44ebd84452385121cbf180f0e','domain-lower-global-observations.json')
    z=load(base,'original.zip','1eb511eeba9c791c88f9549a3c3e793333414629f7b1012a8c51be7704fcb23f','actual-controlled-distributed-source.json')
    m=load(base,'mixed.zip','d2b60d191cffd70c8dff7849450ebe0b1dca8b89edec97b42d42d53fb3f8f663','mixed-material-observation-feedback.json')
    G=[[F(x) for x in row[:4]] for row in d['gram'][:4]]
    a,b,d=G[0][0],G[0][1],G[1][1]
    det=a*d-b*b
    assert a>0 and det>0
    iq=[[d/det,-b/det],[-b/det,a/det]]
    U=[row[2:] for row in G[:2]]
    h=matrix(list(zip(*U,strict=True)),matrix(iq,U))
    S=[[G[2+i][2+j]-h[i][j] for j in range(2)] for i in range(2)]
    floor=min(S[0][0],S[1][1])-abs(S[0][1])
    assert floor>0 and S[0][1]==S[1][0]
    t=[max(min(F(mb['observation'][j]),abs(F(cb['center'][j]))+F(cb['radii'][j])) for mb,cb in zip(m['boxes'],z['boxes'],strict=True)) for j in (2,3)]
    tr=[t[i]+q*root(h[i][i]) for i in range(2)]
    source_actions=(base/'four-original-correlated-source-actions.json').read_bytes()
    section=(base/'correlated-material-section.json').read_bytes()
    assert hashlib.sha256(source_actions).hexdigest()=='444d8808b9c63b582c5c0a626b47bb37f0db02b0cb0b5c0a961190c7c9f30cad'
    assert hashlib.sha256(section).hexdigest()=='01c5e38703c1b40eee7ebd591c3617434494715a0b835eaa1bcd3f8ea7fd511d'
    act=json.loads(source_actions)
    fix=list(map(F,json.loads(section)['iterations'][-1]['remaining']))
    e=[max(abs(F(row[i]))+F(hh[i]) for row,hh in zip(act['center'],act['radius'],strict=True))+fix[i] for i in range(4)]
    P=list(zip(*act['coefficientMatrix'],strict=True))
    p,r=P[0];s,w=P[1]
    det=p*w-r*s
    pi=[[F(w,det),F(-r,det)],[F(-s,det),F(p,det)]]
    M=matrix(P[2:],pi)
    A=matrix(list(zip(*U,strict=True)),iq)
    DD=[[x-y for x,y in zip(rr,ss,strict=True)] for rr,ss in zip(M,A,strict=True)]
    qh=matrix(matrix(DD,[row[:2] for row in G[:2]]),list(zip(*DD,strict=True)))
    tr=[min(val,e[2+i]+sum(abs(a)*b for a,b in zip(M[i],e[:2],strict=True))+q*root(qh[i][i])) for i,val in enumerate(tr)]
    err=sum(v*v for v in tr)/floor
    y=root(q*q+err)
    # x^2 <= A^2 + K y^2, and y^2 <= (sigma^2-c*x^2)/nu + err.
    k=F('36.927315');a=F('7.082200e-11')
    whole=root((nu*a*a+k*sigma*sigma+k*nu*err)/(nu+k*c))
    unheld=whole+F('1.870001e-14');held=unheld+F('.0036')*F('1.503783e-9')
    return dict(qProjection=str(q),nodeLimits=list(map(str,t)),schurFloor=str(floor),
                twoTraceComplement=str(root(err)),observation=str(y),whole=str(whole),
                unheld=str(unheld),held=str(held))

if __name__=='__main__':
    out=calc(Path(sys.argv[1]))
    print(json.dumps(out,sort_keys=True))

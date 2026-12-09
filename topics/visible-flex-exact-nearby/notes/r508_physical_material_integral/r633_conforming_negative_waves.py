"""Genuine one-sided jets and a conforming Hermite lift of the two stored P7 waves."""
import argparse
import hashlib
import io
import json
import math
import os
import subprocess
import zipfile
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

import numpy as np

from r623_adaptive_cap_wave import BANK_SHA

LD=np.longdouble
UP=LD('1.00000002')
ROUND=LD('5e-17')
TINY=LD('1e-90')
OBS=(355,356,357,363,400,512)
JETS=('h','theta','theta2','tau','tauTheta','tau2')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tolong(x):
    return LD(str(x.numerator))/LD(str(x.denominator))


def norm2(a):
    return np.sum(a*a,dtype=LD)*UP+TINY


def padded(a,n):
    if a.shape[-1]==n:
        return a
    shape=[(0,0)]*a.ndim
    shape[-1]=(0,n-a.shape[-1])
    return np.pad(a,shape)


class Cell:
    def __init__(self,band,interval,local,data,forward):
        l,r=map(Q,map(float,interval))
        a,b=map(Q,map(float,local))
        if not (l<r and 0<=a<b<=1):
            raise ValueError('invalid original time coordinates')
        if not forward:
            data=data[::-1]
        self.b=data.copy()
        self.c0,self.c1=(l+(r-l)*a,l+(r-l)*b)
        if not forward:
            self.c0,self.c1=self.c1,self.c0
        self.width=abs(self.c1-self.c0)
        self.h=tolong(self.width)
        self.band=int(band)
        self.db=np.zeros_like(data,dtype=LD)
        self.dr=self.db.copy()
        self.pad=None

    def grow(self,n):
        self.b=padded(self.b,n)
        self.db=padded(self.db,n)
        self.dr=padded(self.dr,n)

    def endpoint(self,right):
        b=self.b[-3:][::-1] if right else self.b[:3]
        z=b.astype(LD);h=self.h
        v=(7*(-1 if right else 1)/h)*(z[1]-z[0])
        a=(42/h**2)*(z[2]-2*z[1]+z[0])
        ev=(abs(z[0])+abs(z[1]))*(7*ROUND/h)+TINY
        ea=(abs(z[2])+2*abs(z[1])+abs(z[0]))*(42*ROUND/h**2)+TINY
        return v,a,ev,ea

    def exact(self,right,j):
        b=self.b[-3:][::-1] if right else self.b[:3]
        p,v,a=map(Q,map(float,b[:,j]))
        return ((-1 if right else 1)*7*(v-p)/self.width,
                42*(a-2*v+p)/self.width**2)

    def prescribe(self,right,d,a,ed,ea):
        # In our increasing travel coordinate the right-end slope has the
        # opposite Bernstein orientation. Endpoint heights remain literal.
        first,last=(6,5) if right else (1,2)
        u=d*self.h*((-1 if right else 1)/LD(7))
        w=a*(self.h**2/42)
        self.db[first]=u
        self.db[last]=2*u+w
        self.dr[first]=(self.h/7*ed+ROUND*abs(u))*UP+TINY
        self.dr[last]=(2*self.dr[first]+self.h**2/42*ea+ROUND*(2*abs(u)+abs(w)))*UP+TINY

    def empty_pad(self,right):
        v,a,ev,ea=self.endpoint(right)
        self.pad=(right,abs(v)+ev,abs(a)+ea)

    def price(self):
        h=self.h
        omega=3*np.arange(self.b.shape[1],dtype=LD)
        mass=np.full(len(omega),LD('1.414213562373096'));mass[0]=1
        mag=abs(self.db)+self.dr
        dabs=abs(np.diff(self.db,axis=0))+self.dr[1:]+self.dr[:-1]+ROUND*(mag[1:]+mag[:-1])
        # Jensen for Bernstein values and derivatives. Each degree-seven
        # control has integral h/8, each degree-six derivative control h/7.
        energy=np.array([h*norm2(mag)/8,h*norm2(mag*omega)/8,7*norm2(dabs)/h])*UP+TINY
        z=self.b.astype(LD)+self.db
        er=self.dr+ROUND*(abs(self.b)+mag)+TINY
        dz=np.diff(z,axis=0)
        dze=er[:-1]+er[1:]+ROUND*(abs(z[:-1])+abs(z[1:]))+TINY
        ddz=np.diff(dz,axis=0)
        ddze=dze[:-1]+dze[1:]+ROUND*(abs(dz[:-1])+abs(dz[1:]))+TINY
        # Angular L-infinity by the full real orthonormal Fourier sum.
        zw=abs(z)+er;tw=(abs(dz)+dze)*(7/h);ww=(abs(ddz)+ddze)*(42/h**2)
        strong=np.array([np.max(np.sum(value*w,axis=1)) for value,w in
                         [(zw,mass),(zw,mass*omega),(zw,mass*omega**2),
                          (tw,mass),(tw,mass*omega),(ww,mass)]])*UP+TINY
        return energy,strong


def pair(left,right,forward,reads):
    n=max(left.b.shape[1],right.b.shape[1])
    left.grow(n);right.grow(n)
    if left.c1!=right.c0 or not np.array_equal(left.b[-1],right.b[0]):
        raise ValueError(('nonconforming original endpoint',left.band,right.band,left.c1,right.c0))
    if left.band!=right.band and max(left.band,right.band)<=24:
        row={}
        for j in OBS:
            l=left.exact(True,j);r=right.exact(False,j)
            # Report physical right minus physical left, with physical tau
            # differentiation. Reversing both trace orientation and derivative
            # cancels for the first derivative, with one sign left for second.
            row[str(j)]=[str(r[0]-l[0]),str((1 if forward else -1)*(r[1]-l[1]))]
        reads[str(left.c1)]=row
    v,a,ev,ea=left.endpoint(True)
    w,b,ew,eb=right.endpoint(False)
    dv=(w-v)/2;da=(b-a)/2
    rd=((ew+ev)+ROUND*(abs(v)+abs(w)))/2*UP+TINY
    ra=((eb+ea)+ROUND*(abs(a)+abs(b)))/2*UP+TINY
    left.prescribe(True,dv,da,rd,ra)
    right.prescribe(False,-dv,-da,rd,ra)


def bins(archive,work,forward,expected):
    label,art,sha=archive
    dest=work/'input.zip'
    with dest.open('wb') as f:
        subprocess.run(['gh','api','repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/artifacts/'+str(art)+'/zip'],
                       stdout=f,check=True)
    with dest.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=sha:
            raise ValueError(('archive identity',label))
    with zipfile.ZipFile(dest) as z:
        manifest=json.loads(z.read('blocks.json'))
        name='south-to-north' if forward else 'north-to-south'
        if manifest['identity']['direction']!=name or sorted(manifest['identity']['bank'].values())!=sorted(BANK_SHA):
            raise ValueError('incorrect launch or coefficient bank')
        if manifest['first']!=expected:
            raise ValueError('gap in original archive chain')
        end=int(label.split('-')[4])
        if manifest['end']!=end:
            raise ValueError('wrong original archive extent')
        files=manifest['blocks']
        for row in files:
            buf=z.read(row['name'])
            if digest(buf)!=row['sha256']:
                raise ValueError('damaged original Bernstein block')
            with np.load(io.BytesIO(buf),allow_pickle=False) as f:
                data=f['bernstein'];native=f['native'];interval=f['interval'];loc=f['local']
                if data.shape!=(len(native),8,row['K']+1,1,2) or not np.all(np.isfinite(data)):
                    raise ValueError('invalid original sample frame')
                for i,k in enumerate(native):
                    yield Cell(k,interval[i],loc[i],data[i,:,:,0,0],forward)
    dest.unlink()


def pad_options(cell):
    """Local zero-slope/zero-curvature endpoint extensions, without moving height."""
    _,v,a=cell.pad
    omega=3*np.arange(len(v),dtype=LD)
    mass=np.full(len(v),LD('1.414213562373096'));mass[0]=1
    out={}
    for eps in ('1e-4','1e-6','1e-8','1e-10','1e-12','1e-14'):
        # On a length d, place the two nonzero endpoint correction controls
        # 1,2 (or 6,5). All other controls are zero. At the interior end
        # the first and second derivative vanish identically.
        h=min(cell.h,LD(eps))
        ma=v*h/7;mb=2*ma+a*h*h/42
        dz=np.stack((ma,ma+mb,mb))
        d2=np.stack((2*ma+mb,ma+2*mb,mb))
        m=np.maximum(ma,mb)
        h1=(h/8*(norm2(ma)+norm2(mb)+norm2(omega*ma)+norm2(omega*mb))
            +7/h*norm2(dz))*UP
        ss=[np.sum(m*mass),np.sum(m*mass*omega),np.sum(m*mass*omega**2),
            7/h*np.max(np.sum(dz*mass,axis=1)),7/h*np.max(np.sum(dz*mass*omega,axis=1)),
            42/h**2*np.max(np.sum(d2*mass,axis=1))]
        out[eps]=dict(width=float(h),energySquared=float(h1*UP+TINY),
                      strong=[float(x*UP+TINY) for x in ss])
    return out


def run(side,work,pins,out):
    if np.finfo(LD).nmant<63:
        raise ArithmeticError('extended-precision rounding required')
    forward=side=='sn'
    old=None;reads={};count=0;maxima=np.zeros(6,dtype=LD);squares=np.zeros(3,dtype=LD)
    work.mkdir(exist_ok=True,parents=True);start=0;nodes=0;pad=[]
    for p in json.loads(pins.read_text())[side]:
        for c in bins(p,work,forward,start):
            if old is None:
                c.empty_pad(False)
                pad.append(pad_options(c))
            else:
                pair(old,c,forward,reads)
                energy,strong=old.price()
                squares+=energy;maxima=np.maximum(maxima,strong)
                nodes+=old.band!=c.band
            old=c;count+=1
        start=int(p[0].split('-')[4])
        print('CONFORMING_WAVE_PREFIX',side,start,count,flush=True)
    old.empty_pad(True)
    pad.append(pad_options(old))
    energy,strong=old.price()
    squares+=energy;maxima=np.maximum(maxima,strong)
    if nodes!=3929 or start!=3930 or len(reads)!=24:
        raise ValueError(('incomplete negative meridian',nodes,start,len(reads)))
    end_options={}
    for eps in pad[0]:
        sew=math.sqrt(sum(r[eps]['energySquared'] for r in pad))*float(UP)
        end_options[eps]=dict(padRepairH1=sew,totalRepairH1=float((sew+np.sqrt(np.sum(squares)))*UP),
            fullJets=[float((a+max(p[eps]['strong'][j] for p in pad))*UP)
                      for j,a in enumerate(maxima)])
    result=dict(side=side,records=count,native=nodes+1,endpointOptions=end_options,repairSlots=np.sqrt(squares*UP).tolist(),
                repairH1=float(np.sqrt(np.sum(squares)*UP)),jets=dict(zip(JETS,map(float,maxima))),
                exactPhysicalJump=reads,originalArchives=json.loads(pins.read_text())[side])
    # Convert extended outputs only after the upward enclosure.
    result['repairSlots']=list(map(float,result['repairSlots']))
    out.mkdir(parents=True,exist_ok=True)
    dest=out/(side+'-conforming-wave.json')
    dest.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('CONFORMING_NEGATIVE_FIELD',side,result['repairH1'],result['jets'],digest(dest.read_bytes()),flush=True)


def join(root,out):
    rows=[json.loads(next(root.rglob(k+'-conforming-wave.json')).read_text()) for k in ('sn','ns')]
    data=[r['exactPhysicalJump'] for r in rows]
    if set(data[0])!=set(data[1]):
        raise ValueError('the two original tapes have distinct requested physical boundaries')
    proof=[]
    for order in (0,1):
        best=Q(0);choice=None
        for t in sorted(data[0],key=Q):
            for a,b in combinations(OBS,2):
                x=[[Q(d[t][str(j)][order]) for d in data] for j in (a,b)]
                det=x[0][0]*x[1][1]-x[0][1]*x[1][0]
                if abs(det)>abs(best):
                    best=det;choice=dict(time=t,modes=[a,b],matrix=[[str(q) for q in v] for v in x])
        if choice:
            choice.update(determinant=str(best),decimal=float(best))
        proof.append(choice)
    result=dict(rankTests=proof,scopes=[{k:v for k,v in r.items() if k!='exactPhysicalJump'} for r in rows])
    rules=[]
    for p in sorted(root.rglob('*.rules.jsonl')):
        rules.extend(json.loads(line) for line in p.read_text().splitlines() if line)
    result['rules']=rules
    out.mkdir(exist_ok=True,parents=True)
    dest=out/'two-conforming-negative-fields.json'
    dest.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('TWO_NEGATIVE_WAVE_REPAIRS',json.dumps(result,sort_keys=True),digest(dest.read_bytes()),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest='op',required=True)
    p=sub.add_parser('wave');p.add_argument('side',choices=('sn','ns'))
    for k in ('work','pins','out'):p.add_argument(k,type=Path)
    p=sub.add_parser('join');p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    opts=vars(ap.parse_args());(run if opts.pop('op')=='wave' else join)(**opts)

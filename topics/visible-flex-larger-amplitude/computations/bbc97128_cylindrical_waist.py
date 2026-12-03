"""Continue the entire verified wide-cap body after giving its actual waist an exact cylindrical collar."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from bbc97128_nested_fixed import waist_test
from bbc97128_weak_cylindrical import CurvedModel, CurvedRaw, SLOTS, check, step
from bbc97128_sparse_free import optimize

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class CylinderWaist(CurvedModel):
    def __init__(self,raw,J,K,settings,core,speed,origin):
        self.core=Q(core);self.speed=Q(speed);self.origin=origin
        size=self.core*J
        if size.denominator!=1 or size<1 or size>J-5:raise ValueError('core edge must coincide with an interior knot')
        self.cells=int(size)
        self.gamma={(c,k):raw.rats[c][k][0] for c in (1,2) for k in range(raw.k+1)}
        super().__init__(K,J,raw.l,0.,np.pi/2,.520,4*K,3,settings,raw.endcap)
        self.greville=[]
        knots=[Q(0)]*4+[Q(i,J) for i in range(1,J)]+[Q(1)]*4
        for i in range(J+3):self.greville.append(sum(knots[i+1:i+4])/3)
        self.Lq=Q(raw.d['meridian_scale'])
        old=self.rows;self.rows=[];self.next=0;s=self.cells+3
        for c,k,A,p,ids in old:
            exact=self.prescribed(c,k);left=np.asarray(exact[:s],float)
            active=np.flatnonzero(abs(A[:s]).max(0)>0)
            v=np.linalg.lstsq(A[:s,active],left-p[:s],rcond=1.e-13)[0]
            p=p+A[:,active]@v
            if abs(p[:s]-left).max()>1.e-11:raise ValueError('inconsistent hard core')
            A=np.delete(A,active,axis=1);ids=np.arange(self.next,self.next+A.shape[1]);self.next+=len(ids)
            self.rows.append((c,k,A,p,ids))
        self.anchor=np.zeros((2,self.next));self.rhs=np.array((0.,-raw.rho))
        for c,k,A,p,ids in self.rows:
            if c>0 and k==1:
                self.anchor[0,ids[-1]]=1.
                if c==1:self.anchor[1,ids[-1]]=1.
        self.reset_constraints()
        # The complete cylinder is fixed; every RF residual on it is constant in the unknowns.
        self.grid=self.grid[self.grid>float(self.core)+1.e-12]
        self.grid=np.unique(np.r_[self.grid,float(self.core)+np.arange(1,13)/(12*J)])
        self.rings=None
    def prescribed(self,c,k):
        if c==0 and k==0:return [self.speed*self.Lq*g for g in self.greville]
        value=self.gamma.get((c,k),Q(0)) if c else Q(0)
        return [value]*len(self.greville)
    def initial_body(self,raw,blend):
        if self.j%raw.j or self.k<raw.k:raise ValueError('retain or nest the source coefficient space')
        q=raw.sp;ratio=self.j//raw.j
        for i in range(1,self.j):
            if i%ratio:q=q.insert_knot(i/self.j)
        x=np.zeros(self.next);g=np.array(self.greville,float);s=self.cells+3
        for c,k,A,p,ids in self.rows:
            dec=np.asarray(self.prescribed(c,k),float)
            src=q.c[:,c,k] if k<=raw.k else np.zeros(len(p))
            if blend:
                weight=step((g-g[s-1])/(3/raw.j))
                src=weight*src+(1-weight)*dec
            src=src.copy();src[:s]=dec[:s]
            x[ids]=np.linalg.lstsq(A,src-p,rcond=1.e-13)[0]
        return x[self.kept]
    def write(self,z,file):
        super().write(z,file);p=Path(file);d=json.loads(p.read_text());s=self.cells+3
        for row in d['rows']:
            a=self.prescribed(row['component'],row['frequency']);row['coefficients'][:s]=list(map(str,a[:s]))
        d['cylindrical_waist']=dict(fraction=str(self.core),speed=str(self.speed),waist_source_sha256=self.origin)
        p.write_text(json.dumps(d,separators=(',',':'))+'\n')

def core_check(raw):
    d=raw.d['cylindrical_waist'];frac=Q(d['fraction']);speed=Q(d['speed']);L=Q(raw.d['meridian_scale']);j=raw.j
    size=frac*j;knots=[Q(0)]*4+[Q(i,j) for i in range(1,j)]+[Q(1)]*4
    if size.denominator!=1:raise ValueError('wrong core knot')
    for row in raw.d['rows']:
        c,k=row['component'],row['frequency'];vals=list(map(Q,row['coefficients']));first=vals[0] if c else Q(0)
        for i in range(int(size)+3):
            want=L*speed*sum(knots[i+1:i+4])/3 if (c,k)==(0,0) else first
            if vals[i]!=want:raise ValueError('cylindrical control identity failed')
    return dict(fraction=str(frac),physical_width=float(frac*L),unit_meridian_length=float(frac*L*speed),source=d['waist_source_sha256'],
                squared_waist_witness=str(raw.witness2()),actual_waist=waist_test(raw,raw,512))

def compare(raw,old):
    t=np.linspace(0,1,7*raw.j+1);u=np.arange(160)*2*np.pi/160;core=float(Q(raw.d['cylindrical_waist']['fraction']))
    # Last altered control is within the tapered neighborhood; two extra spans cover its support.
    far=t>core+8/old.j
    ans={}
    for name,mask in [('full',np.ones(len(t),bool)),('core',t<=core),('far',far)]:
        ans[name]=[float(np.max(abs(raw.at(t[mask],u,a,b)-old.at(t[mask],u,a,b)))/raw.l**a) for a,b in SLOTS]
    return ans

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['seed','solve','audit'])
    p.add_argument('source');p.add_argument('out',nargs='?');p.add_argument('--cells',type=int,default=1)
    p.add_argument('--steps',type=int,default=85);p.add_argument('--j',type=int);p.add_argument('--k',type=int)
    p.add_argument('--peak',type=float,default=.004);p.add_argument('--per',type=int,default=8);p.add_argument('--nu',type=int,default=208)
    p.add_argument('--pairs',action='store_true');d=p.parse_args();raw=CurvedRaw(d.source)
    if d.mode=='audit':
        print(json.dumps(dict(core=core_check(raw),whole=check(d.source,d.per,d.nu,d.pairs))));return
    if d.out is None:raise ValueError('missing output')
    J=d.j or raw.j;K=d.k or raw.k
    if d.mode=='seed':
        u=np.arange(512)*2*np.pi/512;A=raw.at([0.],u,1,0)[:,0]/raw.l;V=raw.at([0.],u,0,1)[:,0];w=np.linalg.norm(V,axis=0)
        v=np.sqrt(np.sum(np.sum(A*A,axis=0)*w)/w.sum())
        core=Q(d.cells,J);speed=Q(float(v)).limit_denominator(10**8);origin=digest(d.source)
    else:
        data=raw.d['cylindrical_waist'];core=data['fraction'];speed=data['speed'];origin=data['waist_source_sha256']
    options=dict(stream=True,collar_points=20,peak=d.peak,gauge=0.,arc_fair=0.,cw=.75,kr=3.84,rw=3.,rb=1.28,
                 ball_weight=8.,mirror_ball=.255,support=.254,support_weight=2.)
    model=CylinderWaist(raw,J,K,options,core,speed,origin);initial=model.initial_body(raw,d.mode=='seed')
    if d.mode=='seed':model.write(initial,d.out)
    else:optimize(model,initial,d.steps,d.out)
    new=CurvedRaw(d.out);print(json.dumps(dict(core=core_check(new),start_to_result_six=compare(new,raw),
                                              whole=check(d.out,d.per,d.nu,d.pairs))),flush=True)
if __name__=='__main__':main()

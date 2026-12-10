"""On one returned physical movie compare two classes of full-vector world deformations."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
import actual_compact_physical_gradient as previous
from compact_affine_moments import transform
from selected_oblique_world_input import ID,ZIP
from complete_marked_world_basis import Fourier,Planes,deformed
from complete_marked_world_cones import Slice,response,finite_site_step
from full_normal_chord_prices import chords
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from physical_conormal_world import focal
from joint_period_physical_torus_step import points,unique_rows,distances,report

DEN=2**38
OUTPUT='full_induced_initial_metric_on_the_obliquely_deformed_returned_compact_affine_torus.json'
COEFF='the_oblique_and_coordinate_world_deformations_of_the_closed_torus_with_exact_endpoint_marks.npz'


class Source:
    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP or previous.KIND!='affine':raise ArithmeticError('different physical input')
        class Prior:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':previous.ID,'sha256':previous.ZIP}))
                return path/k
            def __fspath__(self):return str(path)
            def __getattr__(self,k):return getattr(path,k)
        A=previous.Source(Prior());self.A=A
        rec=json.loads((path/previous.OUTPUT).read_text());sel=rec['selected']
        if rec['parent']!=previous.ID or sel is None or rec['previous_world']!=A.world or rec['target']!=A.ref.sha:
            raise ArithmeticError('physical compact affine history')
        with np.load(path/previous.PARAMETERS) as z:
            if int(z['selected'])!=sel or int(z['denominator'])!=previous.DEN:raise ArithmeticError('different compact controls')
            self.clock=z['clock'].copy();self.ticks=z['ticks'][[sel]].copy()
        digest=hashlib.sha256(A.world.encode()+A.anchors.tobytes()+np.float64(A.radius).tobytes()+self.clock.tobytes()+self.ticks[0].tobytes()).hexdigest() if sel else A.world
        if digest!=rec['world']:raise ArithmeticError('different previous physical world')
        self.world=digest;self.D=arb(rec['initial_D']);self.r=A.r;self.ts=A.ts;self.required=A.qh
        self.signed=rec['terminal_signed'];self.image=arb(rec['image'])
        i=rec['independent_indices'].index(sel);sites=np.asarray(rec['witnesses'][i]);k=int(np.argmax(rec['independent'][i][:2]))
        self.peak=sites[k,1:];self.hot=sites[:,1:];self.ht=sites[:,0];self.frames={};self.harmonics={}
        self.marks=self.frame(1.,A.original.raw.a.mark_points,True)[0]

    def raw(self,t,q,reg):
        data=self.A.frame(t,q,reg);a=previous.interpolation(t,self.clock,self.ticks)[0]
        return transform(*data,self.A.centers(t),self.A.radius,a) if np.any(a) else data

    def frame(self,t,q,reg):
        if float(t) not in self.frames:
            X,T,n,_=self.raw(t,self.peak[None,:],True);u=np.array([3.,2.])@T[0];u/=np.linalg.norm(u)
            Q=np.stack((np.array([1.,-1.,0.])/np.sqrt(2),np.array([1.,1.,-2.])/np.sqrt(6),np.ones(3)/np.sqrt(3)))
            self.frames[float(t)]=(X[0],np.stack((u,np.cross(n[0],u),n[0]),axis=1)@Q)
        O,R=self.frames[float(t)];X,T,n,N=self.raw(t,q,reg)
        return (X-O)@R,T@R,n@R,N@R

    def metric(self,q):
        T=self.frame(0.,q,True)[1];return T@T.swapaxes(1,2)

    def period(self,sh):
        if sh not in self.harmonics:
            T=self.frame(0.,points(sh),False)[1];self.harmonics[sh]=Periods(T.reshape(*sh,2,3)).H
        return self.harmonics[sh]


def gate(t):
    a=np.clip((t-.875)/.125,0.,1.);return a**3*(10.-15.*a+6.*a*a)


def blend(t,clock,b):
    j=np.clip(np.searchsorted(clock,t,'right')-1,0,len(clock)-2);w=(t-clock[j])/(clock[j+1]-clock[j])
    return ((1-w)*b[j]+w*b[j+1])/DEN


def packs(K,raw,g):
    return [K.prepare(tuple(v[i:i+512] for v in raw),g) for i in range(0,len(raw[0]),512)]


def changed(raw,parts,c):
    if not np.any(c):return raw
    p=[deformed(q,c) for q in parts]
    return tuple(np.concatenate([x[j] for x in p]) for j in range(4))


def price(S,K,clock,bank,times,q,feet=None):
    H=S.metric(q);v=np.zeros((len(bank),5));where=np.zeros((len(bank),5,3))
    for t in times:
        raw=S.frame(t,q,True);aux=S.frame(t,feet,False) if feet is not None else None
        active=any(np.any(c) for c in bank)
        one=packs(K,raw,gate(t)) if active else []
        two=packs(K,aux,gate(t)) if active and aux is not None else []
        for i,b in enumerate(bank):
            c=blend(t,clock,b);_,T,n,N=changed(raw,one,c);ev=spectrum(T,H)[0];ix=ev.argmax(0)
            aa,ii=focal(T,N,limit=1);cur=S.r*np.sqrt(aa[0]);pq=q[ii[0]];ball=np.zeros(2);pairs=np.zeros((2,2))
            if aux is not None:
                x,u,m,m1=changed(aux,two,c);aa,ii=focal(u,m1,limit=1)
                if S.r*np.sqrt(aa[0])>cur:cur=S.r*np.sqrt(aa[0]);pq=feet[ii[0]]
                val,ij=chords(x,m,S.r);ball=val[:2];pairs=feet[ij[:,0]]
            a=np.r_[ev[ix,np.arange(2)],cur,ball];hq=np.vstack((q[ix],pq,pairs))
            for j in np.flatnonzero(a>v[i]):v[i,j]=a[j];where[i,j]=[t,*hq[j]]
    return v,where


def image(S,K,c):
    loss=arb(0)
    if isinstance(K,Fourier):
        for k,row in zip(K.ints,c):
            norm=sum((arb(int(x))**2 for x in k),arb(0)).sqrt()
            amp=sum(((arb(int(x))/DEN)**2 for x in row),arb(0)).sqrt()
            loss+=3*S.D*amp/(arb.pi()*norm)
    else:
        # On a degree-five Hermite interval both endpoint values vanish. The Bernstein
        # derivative bound times half the largest width bounds the displacement.
        from math import comb
        for i,edges in enumerate(K.edges):
            upper=arb(0)
            for node in range(len(edges)-1):
                for j in range(5):
                    v=[arb(0),arb(0),arb(0)]
                    for side,k in enumerate((node,node+1)):
                        if not 0<k<len(edges)-1:continue
                        row=K.starts[i]+2*(k-1)
                        for s in (0,1):
                            b=sum((arb(comb(j,t))*arb(float(K.dp[side+2*s,t]))/comb(4,t) for t in range(j+1)),arb(0))
                            # Recover a conservative bound without evaluating true gaps.
                            for a in range(3):
                                val=abs(b*arb(int(c[row+s,a]))/DEN)
                                v[a]+=val
                    x=sum((w*w for w in v),arb(0)).sqrt()
                    if x.upper()>upper:upper=x.upper()
            loss+=S.D*upper/6
    return (S.image-loss).lower()


def audit(S,K,t,c):
    q=np.vstack((points((7,9),.331),S.peak[None,:]));u=S.frame(t,q,True);p=K.prepare(u,gate(t));X,T,n,N=deformed(p,c)
    err=[]
    for i in range(2):
        a=[]
        for power in (17,19,21,23):
            h=2.**-power;d=np.eye(2)[i]*h;ends=[]
            for s in (-1.,1.):
                r=S.frame(t,(q+s*d)%1.,True);ends.append(deformed(K.prepare(r,gate(t)),c))
            a.append(np.stack((np.max(abs((ends[1][0]-ends[0][0])/(2*h)-T[:,i]),1),np.max(abs((ends[1][2]-ends[0][2])/(2*h)-N[:,i]),1)),1))
        a=np.asarray(a);ii=np.argmin(a.max(2),axis=0);err+=a[ii,np.arange(len(q))].max(0).tolist()
    sh=(19,23);r=S.frame(t,points(sh),False);H=S.period(sh)
    _,J,probes=response(r,sh,K,gate(t),H,S.r,True)
    rng=np.random.default_rng(942603);v=rng.uniform(-.3,.3,size=c.shape)/np.sqrt(len(c))
    p=K.prepare(r,gate(t));a=J@v.ravel();fd=[]
    step=min(2e-5,.0001/max(1.,np.max(abs(p[1][:,4:]@v))))
    for h in (step,step/4,step/16):
        b=[response(deformed(p,s*h*v),sh,K,gate(t),H,S.r,False,probes)[0] for s in (-1.,1.)]
        fd.append(float(np.max(abs((b[1]-b[0])/(2*h)-a)/(1+abs(a)))))
    if max(err)>.007 or min(fd)>.0001:raise ArithmeticError(('actual six-jet and harmonic load verification',err,fd))
    return [float(t),err,fd]


def main():
    ctx.prec=192;S=Source(Path('previous'));out=Path('world');out.mkdir(exist_ok=True)
    keep=np.vstack((S.marks,np.zeros((1,3)),[S.frame(t,q[None,:],True)[0][0] for t,q in zip(S.ht,S.hot)]))
    Klist=[Planes(keep,float(S.D)),Fourier(S.marks,float(S.D))]
    clock=np.unique(np.r_[0.,1.,.875,S.ht,S.clock[::5],S.ts[::19],(np.arange(15)+.413)/15])
    q=unique_rows(np.vstack((S.hot,S.required[::20],points((25,29),.519))))
    H=S.metric(q);sh=(23,27);hq=points(sh);Hh=S.period(sh)
    curves=[];models=[];checks=[]
    for K in Klist:
        init=response(S.frame(0.,hq,False),sh,K,0.,Hh,S.r)[0]
        work=np.zeros((5,len(clock),K.dim,3));ml=[];ac=[]
        center=S.peak[None,:];Hc=S.metric(center);_,Tc,_,Nc=S.frame(0.,center,True);b0=-.5*(Tc[0]@Nc[0].T+Nc[0]@Tc[0].T)
        for j,t in enumerate(clock):
            if not t:continue
            g=gate(t);raw=S.frame(t,q,True);model=Slice(K,raw,H,S.r,g,gate(clock[min(j+1,len(clock)-1)]))
            vals,J,_=response(S.frame(t,hq,False),sh,K,g,Hh,S.r,True);vals[4:]-=init[4:]
            weight=np.minimum(16.,.81/np.maximum(.035,abs(vals)))
            for k,(trust,load) in enumerate(((.16,None),(.36,(weight*vals,weight[:,None]*J))),1):
                work[k,j],st=model.solve(trust,load);ml.append([float(t),trust,st])
            work[3,j]=finite_site_step(K,raw,H,S.r,g,.27)
            work[4,j]=finite_site_step(K,S.frame(t,center,True),Hc,S.r,g,.27,b0)
            if not ac and t>.15:ac.append(audit(S,K,t,work[3,j]))
        bank=np.rint(np.asarray([work[0]]+[a*z for z in work[1:] for a in (1.,.5,.25,.125)])*DEN).astype(np.int64)
        _,idx=np.unique(bank.reshape(len(bank),-1),axis=0,return_index=True);curves.append(bank[np.sort(idx)]);models.append(ml);checks.append(ac)
    wt=np.unique(np.r_[clock,S.ts[::4],(np.arange(39)+.757)/39]);wq=unique_rows(np.vstack((q,S.required[::6],points((37,41),.631))))
    coarse=[price(S,K,clock,b,wt,wq) for K,b in zip(Klist,curves)]
    hot=np.vstack([w.reshape(-1,3)[:,1:] for _,w in coarse]);feet=unique_rows(np.vstack((S.hot,hot,points((39,43),.339))))
    q=unique_rows(np.vstack((feet,wq,S.required,points((53,59),.511))))
    times=np.unique(np.r_[wt,S.ts,S.clock,(clock[:-1]+clock[1:])/2,(np.arange(101)+.777)/101])
    base,bs=price(S,Klist[0],clock,curves[0][:1],times,q,feet);peak=max(base[0,:2]);best=(peak,0,0)
    records=[]
    for h,(K,b,(v,w)) in enumerate(zip(Klist,curves,coarse)):
        ids=[i for i in range(1,len(b)) if max(v[i,:2])<peak and v[i,2]<=1. and image(S,K,b[i,-1])>0]
        a,z=price(S,K,clock,b[ids],times,q,feet) if ids else (np.empty((0,5)),np.empty((0,5,3)))
        for j,i in enumerate(ids):
            if max(a[j,2:])<=1.:best=min(best,(max(a[j,:2]),h,i))
        records.append(dict(ids=ids,values=a.tolist(),where=z.tolist(),working=v.tolist(),working_sites=w.tolist()))
    _,h,i=best;K=Klist[h];b=curves[h][i];row=records[h]['values'][records[h]['ids'].index(i)] if i else base[0].tolist()
    m=image(S,K,b[-1]);maxjac=max(K.budget(z/DEN,gate(clock[min(j+1,len(clock)-1)]))[0] for j,z in enumerate(b))
    if maxjac>=.37:raise ArithmeticError('positive whole world map')
    for t in (.363,.903,1.):checks[h].append(audit(S,K,t,blend(t,clock,b)))
    res=float(abs(K.data(S.marks,1.)[0]@(b[-1]/DEN)).max())
    if res>2e-12:raise ArithmeticError('moved a protected terminal mark')
    grid=(31,37);pq=points(grid);target=S.period(grid);values=np.zeros((2,4));init=None
    for t in wt:
        r=S.frame(t,pq,False);p=K.prepare(r,gate(t));y=deformed(p,blend(t,clock,b))
        for j,o in enumerate((r,y)):
            a,ph,_=response(o,grid,K,gate(t),target,S.r)
            if init is None:init=a[4:]
            values[j]=np.maximum(values[j],np.r_[distances(ph.H[None],target)[0],abs(a[4:]-init)])
    world=hashlib.sha256(S.world.encode()+np.int64(h).tobytes()+clock.tobytes()+b.tobytes()+S.peak.tobytes()+keep.tobytes()).hexdigest() if i else S.world
    rec=dict(parent=ID,source=S.world,world=world,selected=[h,i],grid=[len(times),len(q),len(feet)],baseline=base[0].tolist(),objective=row,
        signed=S.signed,image=str(m),D=str(S.D),global_derivative_bound=maxjac,terminal_anchor_check=res,seven_jet_checks=checks,
        full_H_area_and_curvature=values.tolist(),retained=records,proposals=models)
    report(out,OUTPUT,rec);np.savez_compressed(out/COEFF,bank0=curves[0],bank1=curves[1],clock=clock,selected=[h,i],denominator=DEN,marks=S.marks,planes=keep,center=S.peak,normal_corrector_axis=Klist[1].e)
    print('finite transverse and oblique actual closed world',dict(selected=[h,i],world=world,grid=rec['grid'],baseline=rec['baseline'],
          objective=row,signed=S.signed,image=str(m),H_area_curvature=values.tolist(),checks=checks[h]),flush=True)


if __name__=='__main__':main()

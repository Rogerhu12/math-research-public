"""Price the continuous radial complements of the eight saved BK responses."""
import argparse
import bisect
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, ballstack
from material_terminal_moments import Bank
from material_terminal_load_budget import sources
from material_terminal_phase_row import digest, only
from material_terminal_phase_radial_complement import core, fit, J, MASS
from r596_selected_meridian_adjoint import dot, gauss10
from r596_full_wave_low_adjoints import legendre_transform
from r596_p6_low_adjoint_primitives import flat, connection, response
from material_two_turn_meridian_center import NODE_SHA

def transform(T,values):
    n=values.c.shape[-1]
    return flat(dot(T,flat(values,(10,355*n))),(10,355,n))

def projected_flux(C,V,ds,previous):
    first=V.at(0)*ds/2
    primitive=[first+previous,first]+[Ball(np.zeros_like(first.c)) for _ in range(9)]
    for k in range(1,10):
        q=V.at(k)*ds/(2*(2*k+1))
        primitive[k+1]=primitive[k+1]+q
        primitive[k-1]=primitive[k-1]-q
    return ballstack([(C.at(k) if k<10 else Ball(0.))-q for k,q in enumerate(primitive)]),previous+2*first


def value_mass(z,H):
    # Exact integrated Legendre basis and physical cosine mass at each order.
    c=[(Ball(z[0])+z[1])/2,(Ball(z[1])-z[0])/2]+[Ball(0.) for _ in range(5)]
    for k in range(2,7):
        coef=Ball(z[k])/(2*k-1)
        c[k]=c[k]+coef;c[k-2]=c[k-2]-coef
    mass=H.mag()*MASS[:,None]*sum(t.mag()**2/(2*k+1) for k,t in enumerate(c))*(1+1e-10)+1e-180
    if not np.isfinite(mass).all():raise ArithmeticError('invalid modal observation energy')
    return mass

def run(root,data,inner,side,part,out,all_transposed=False,values_only=False):
    path=only(data,'part.json');meta=json.loads(path.read_text())
    expected=['transpose']*8 if all_transposed else ['normal','normal','transpose']+['normal']*5
    if meta['side']!=side or meta['originalMesh']!=NODE_SHA or meta['kind']!=expected:
        raise ValueError('unexpected physical column or border')
    folder=path.parent
    def array(path):
        if digest(path)!=meta['files'][path.name]:raise ValueError(('changed BK field',path.name))
        return np.load(path,mmap_mode='r',allow_pickle=False)
    values=array(folder/'values.npy');parameters=np.array(array(folder/'parameters.npy'))
    nodes=array(folder/'nodes.npy');inside=array(only(inner,'interiors.npy'))
    start,end=meta['first'],meta['end'];total=end-start
    if values.shape!=(total+1,355,8) or inside.shape!=(total,5,355,8) or parameters.shape!=(2,8):
        raise ValueError('shapes differ on the two sweeps')
    parameters[:,np.asarray(meta['kind'])=='transpose']=0.  # Adjoint parameters are gauge outputs.
    if values_only:
        if not all_transposed:raise ValueError('mode masses requested for the wrong fields')
        q=np.empty((total,355,8))
        for i in range(total):
            z=np.concatenate((values[i:i+2],inside[i]),axis=0)
            q[i]=value_mass(z,Ball(nodes[i+1])-nodes[i])
        out.mkdir(exist_ok=True,parents=True)
        file=out/'value-mass-squared.npz'
        np.savez_compressed(file,first=start,end=end,side=side,mesh=NODE_SHA,names=meta['names'],
                            order=np.arange(355),valueMassSquared=q)
        print('ACTUAL_OBSERVATION_MASSES',start,end,digest(file),flush=True)
        return
    a=part*total//8; b=(part+1)*total//8
    base=root/'banks';lo=sorted(root.rglob('spline-low-border-*/border.bin'))
    hi=sorted(root.rglob('spline-high-border-0-*/border.bin'))+sorted(p for p in root.rglob('spline-border-*/border.bin') if not p.parent.name.startswith('spline-border-0-'))
    paths=list(base.rglob('rows.bin'))
    if (len(paths),len(lo),len(hi))!=(24,24,24):raise ValueError('incomplete signed bank')
    B=Bank(paths,base/'ritz-clock.json',base/'directional-head.json',None,lo,hi);clock=B.clock
    x,w=gauss10();T=legendre_transform(x,w);zsq=np.zeros((b-a,355,8));num=0
    mode_value=np.zeros_like(zsq) if all_transposed else None
    errors=np.empty((b-a,4));zero=lambda l,r:np.zeros(6)
    for i in range(a,b):
        l,r=nodes[i:i+2];H=Ball(r)-l;pos=l
        errors[i-a]=sources(B,l,r,zero,details=True)[3]
        z=np.concatenate((values[i:i+2],inside[i]),axis=0)
        if all_transposed:mode_value[i-a]=value_mass(z,H)
        prefix=Ball(np.zeros((355,8)));mm=Ball(np.zeros((6,355,8)));parts=[]
        while pos<r:
            ib=bisect.bisect_right(B.starts,pos)-1;ic=bisect.bisect_right(clock[:,0],pos)-1
            idx=[bisect.bisect_right(o.starts,pos)-1 for o in B.borders]
            bl,br=B.rows[ib][0][:2]; cr=clock[ic]
            right=min(r,br,cr[1],*(o.rows[j][1] for o,j in zip(B.borders,idx)))
            if not(bl<=pos<right and cr[0]<=pos and all(o.rows[j][0]<=pos for o,j in zip(B.borders,idx))):raise ValueError('incomplete interval')
            ds=Ball(right)-pos
            def loc(c,d):return ((Ball(pos)-c)+(Ball(right)-d)+ds*x)/(Ball(d)-c)
            def loc2(c,d):return loc(c,d).at((slice(None),0,0)).at((slice(None),None))
            P,Q=core(B,ib,z,loc,l,r)
            if not num:
                ii=np.array([0,37,354])
                aa,vv=response(B,ib,z[:,:,:2],loc,x,J,ii,ii[:,None]+J,abs(ii[:,None]-J),np.sign(J-ii[:,None]),l,r)
                for v,ref in ((P,aa),(Q,vv)):
                    got=v.at((slice(None),ii,slice(None,2)))
                    if np.any(abs(got.c-ref.c)>got.r+ref.r):raise ValueError('angular sign mismatch')
            xx=loc2(bl,br);yy=loc2(cr[0],cr[1]);data4=B.data(ib)
            c=fit(cr[3:6],yy);g=fit(cr[7:10],yy)
            ep=c*fit(data4[:,4,:355],xx)/16
            ev=(g*fit(data4[:,5,:355],xx)+c*fit(data4[:,6,:355],xx))/16
            ks=[fit(o.data(j),loc2(*o.rows[j][:2])) for o,j in zip(B.borders,idx)]
            kw=Ball(np.concatenate([v.c for v in ks],axis=1), np.concatenate([np.broadcast_to(v.r,v.c.shape) for v in ks],axis=1))
            def expand(v):return v.at((slice(None),slice(None),None))
            P=P+expand(ep)*parameters[0];Q=Q+expand(ev)*parameters[0]+expand(kw)*parameters[1]
            F,prefix=projected_flux(transform(T,P),transform(T,Q),ds,prefix)
            M=connection(T,loc(l,r));MT=Ball(M.c.T,M.r.T)
            v=flat(F.at(slice(0,6))/(2*np.arange(6)[:,None,None]+1),(6,355*8))
            mm=mm+flat(dot(MT,v),(6,355,8))*(ds/H);parts.append((ds,M,F))
            pos=right;num+=1
        target=flat(Ball(mm.c*(2*np.arange(6)[:,None,None]+1)),(6,355*8))
        for ds,M,F in parts:
            Y=flat(dot(M,target),(6,355,8))
            rem=np.concatenate(((F.at(slice(0,6))-Y).mag(),F.at(slice(6,None)).mag()))
            zsq[i-a]+=ds.mag()*np.sum(rem**2/(2*np.arange(11)[:,None,None]+1),axis=0)/MASS[:,None]*(1+1e-10)+1e-180
    if not np.isfinite(zsq).all() or np.min(zsq)<0:raise ArithmeticError('invalid squared radial remainder')
    out.mkdir(exist_ok=True,parents=True)
    name=out/'eight-radial-complements.npz'
    extra={} if mode_value is None else {'valueMassSquared':mode_value}
    np.savez_compressed(name,first=start+a,end=start+b,side=side,derivativeSquared=zsq,parameterError=errors,names=meta['names'],**extra)
    print('BK_EIGHT_RADIAL',json.dumps(dict(first=start+a,end=start+b,subcells=num,sha=digest(name),
        derivative=(np.sqrt(zsq.sum(axis=(0,1)))*(1+1e-9)).tolist())),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for a in ('root','data','inner','out'):p.add_argument('--'+a,type=Path,required=True)
    p.add_argument('--side',choices=['south','north'],required=True);p.add_argument('--part',type=int,choices=range(8),required=True)
    p.add_argument('--all-transposed',action='store_true')
    p.add_argument('--values-only',action='store_true')
    a=p.parse_args();run(a.root,a.data,a.inner,a.side,a.part,a.out,a.all_transposed,a.values_only)

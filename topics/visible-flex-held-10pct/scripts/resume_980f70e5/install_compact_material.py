"""Install fixed material splines in angular blocks, preserving their complete shared rim and nonlinear equator."""
import argparse,json,gc,ctypes
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from arc_port_jet import sha
from geometric_gram_step import frames
from physical_center_jet import lift,center
from readback_closed_step import eval_field
from refine_coupled_shoulder import radial_weights
from smallcut_c2_representative import SharedJetQuintic


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('shoulder','control','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=176);p.add_argument('--batch',type=int,default=14)
    p.add_argument('--minimum-gap',type=float,default=2.5e-5)
    a=p.parse_args();report=json.loads(a.shoulder.with_suffix('.json').read_bytes())
    assert report['arrays']==sha(a.shoulder)
    with np.load(a.shoulder) as z:data={k:z[k] for k in z.files}
    with np.load(a.control) as z:
        c=z['coeff'];kn=z['knots'];group=z['components'];freq=z['frequencies']
        assert z['shoulder'].item()==sha(a.shoulder)
        cd=np.zeros_like(data['core_coefficients'])
        if 'core_indices' in z.files:cd[z['core_indices']]=z['core_direction']
        physical=bool(z['physical_modes'].item()) if 'physical_modes' in z.files else False
    oldk=data['knots'];oldcoeff=data['core_coefficients'].copy()
    extra=[v for v in np.unique(kn) if np.min(abs(oldk-v))>a.minimum_gap]
    k=np.sort(np.r_[oldk,extra]);assert min(np.diff(k))>0
    old_idx=np.searchsorted(k,oldk);assert np.array_equal(k[old_idx],oldk)
    original=SharedJetQuintic(oldk,data['jets'])
    for name in ('jets','radius_jets'):
        old=data[name];rep=(original if name=='jets' else SharedJetQuintic(oldk,old));vals=np.stack([np.concatenate([rep(k[j:j+128],i) for j in range(0,len(k),128)],axis=1) for i in range(3)])
        vals[:,:,old_idx]=old;data[name]=vals
    data['knots']=k
    S=BSpline(kn,np.eye(len(kn)-6),5);B=[S(k,i)[:,3:-3] for i in range(3)]
    odd=data['odd'];even=data['even'];width=float(data['lift_width']);warp=float(data['chart_E0']);ck=data['core_frequencies']
    assert 2*a.quarter>max(odd[-1],even[-1])
    cnew=oldcoeff+cd
    bind=radial_weights(k,k[-1]);ch=np.zeros_like(data['jets']);compensated=np.zeros_like(ch)
    t0=np.linspace(0,np.pi/2,a.quarter+1);w=np.full(len(t0),2./a.quarter);w[[0,-1]]*=.5
    for j in range(0,len(t0),a.batch):
        th=t0[j:j+a.batch];W=w[j:j+a.batch]
        fn=lambda kk,i,an:eval_field(original,kk,i,th,odd,even,False,an)
        X={(i,an):fn(k,i,an) for i,an in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
        lift(k,width,X,lambda i,an:fn(k[:1],i,an)[:,0],ck,oldcoeff,warp,th)
        F,Fs,_=frames(X[1,0],X[0,1],X[2,0],X[1,1],X[0,2]);del X
        delta=center(ck,cnew,warp,th)[0]-center(ck,oldcoeff,warp,th)[0] if np.any(cd) else np.zeros((len(th),3))
        dc=[delta[:,None,:]*bind[d][None,:,None] for d in range(3)]
        if physical:
            u=np.clip(4*k/k[-1]-3,0.,1.)
            e=warp*(1-u**3*(10-15*u+6*u*u));ep=-120*warp*u**2*(1-u)**2/k[-1]
            epp=-960*warp*u*(1-u)*(1-2*u)/k[-1]**2
            phi=th[:,None]-.5*np.outer(np.sin(2*th),e)
            ps=-.5*np.outer(np.sin(2*th),ep);pss=-.5*np.outer(np.sin(2*th),epp)
        for h in range(3):
            ix=group==h;f=freq[ix];Q=c[:,ix];P=[bv@Q for bv in B]
            if physical:
                phase=phi[...,None]*f;A=np.sin(phase) if h==1 else np.cos(phase)
                A1=(np.cos(phase) if h==1 else -np.sin(phase))*f
                A2=-A*f**2
                z=np.einsum('trm,rm->tr',A,P[0]);zs=np.einsum('trm,rm->tr',A,P[1])+ps*np.einsum('trm,rm->tr',A1,P[0])
                zss=np.einsum('trm,rm->tr',A,P[2])+2*ps*np.einsum('trm,rm->tr',A1,P[1])+pss*np.einsum('trm,rm->tr',A1,P[0])+ps**2*np.einsum('trm,rm->tr',A2,P[0])
            else:
                A=np.sin(np.outer(th,f)) if h==1 else np.cos(np.outer(th,f))
                z,zs,zss=[A@v.T for v in P]
            fss=np.gradient(Fs[h],k,axis=1,edge_order=2)
            dc[0]+=z[...,None]*F[h];dc[1]+=zs[...,None]*F[h]+z[...,None]*Fs[h]
            dc[2]+=zss[...,None]*F[h]+2*zs[...,None]*Fs[h]+z[...,None]*fss
        co=(W[:,None]*np.cos(np.outer(th,odd))).T;si=(W[:,None]*np.sin(np.outer(th,odd))).T
        ez=(W[:,None]*np.cos(np.outer(th,even))).T
        for d,Z in enumerate(dc):
            part=np.concatenate([co@Z[:,:,0],si@Z[:,:,1],((W/2)@Z[:,:,2])[None,:],ez@Z[:,:,2]])
            y=part-compensated[d];acc=ch[d]+y;compensated[d]=(acc-ch[d])-y;ch[d]=acc
    assert np.max(abs(ch[:,:,-1]))==0 and np.max(abs(ch[1:,:,0]))==0
    if not np.any(cd):assert np.max(abs(ch[:,:,0]))==0
    data['jets']+=ch;data['core_coefficients']=cnew
    del original,fn,ch,compensated,rep,B,dc,part,y,acc,S
    gc.collect();ctypes.CDLL(None).malloc_trim(0)
    out=a.out.with_suffix('.npz');tmp=out.with_suffix('.partial')
    with tmp.open('wb') as f:np.savez_compressed(f,**data)
    tmp.replace(out)
    report.update(arrays=sha(out),prior=sha(a.shoulder),source=sha(Path(__file__)),control=sha(a.control),radial_spans=len(k)-1,
                  angular_quadrature=4*a.quarter,minimum_added_node_gap=a.minimum_gap,exact_common_rim=True,
                  scope='New finite Cartesian chart with shared Hermite jets, controlled raw or physical angular splines, and the specified analytic arclength equator.')
    a.out.write_text(json.dumps(report,indent=2)+'\n');print(sha(out),len(k))
if __name__=='__main__':main()

"""Conformally move the returned physical torus to change its unmarked flat-area affinity, preserving each Hodge matrix."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import change_the_actual_180_world_by_unmarked_affinity as af
import joint_symplectic_world_on_the_180_coordinate_torus as sw

from exact_periods import Periods
from directed_motions_after_the_returned_material_fourier_fields import Ends
from selected_180_world_for_unmarked_conformal_change import ID,ZIP

DEN=2**28
OUT='conformal_world_changes_against_the_unmarked_affinity_of_the_accepted_second_torus.json'
PAR='dyadic_poles_and_physical_scales_on_the_accepted_affinity_torus.npz'


def restore():
    p=Path('previous');read=lambda f:json.loads((p/f).read_text())
    b=read('bound_complete_physical_parent.json');r=read(af.OUT);original=sw.ID,sw.ZIP
    if b['run']!=ID or b['sha256']!=ZIP or not r['finished'] or r['selected']!=6:raise ArithmeticError('different returned affinity world')
    with np.load(p/af.PAR) as z:
        if int(z['selected'])!=r['selected'] or int(z['denominator'])!=af.DEN or int(z['source'])!=original[0]:raise ArithmeticError('selected physical displacements')
        k,gain=r['choices'][r['selected']];C=z['fields'][k].copy();tt=z['knots'].copy()
    try:
        sw.ID,sw.ZIP=ID,ZIP
        w=sw.World(sw.read())
    finally:sw.ID,sw.ZIP=original
    old=w.field
    w.field=lambda t: old(t)+gain*sw.mix.interpolate(tt,C,t)/af.DEN
    return w,r,tt


def wave(X,b):
    x2=(X*X).sum(-1);w=1-2*(X@b)+(b@b)*x2
    if w.min()<=0:raise ArithmeticError('conformal denominator')
    return w,2*(x2[...,None]*b-X)


def rational_jets(F,b):
    x=F[:,0];x2=(x*x).sum(1);b2=b@b;w=1-2*x@b+b2*x2
    if w.min()<=0:raise ArithmeticError('nonpositive physical denominator')
    y=np.empty_like(F);y[:,0]=(x-x2[:,None]*b)/w[:,None]
    x1=2*np.einsum('ni,nki->nk',x,F[:,1:3]);w1=b2*x1-2*(F[:,1:3]@b)
    y[:,1:3]=(F[:,1:3]-x1[...,None]*b-w1[...,None]*y[:,:1])/w[:,None,None]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        d2=2*((F[:,i]*F[:,j]).sum(1)+(x*F[:,k]).sum(1))
        w2=b2*d2-2*(F[:,k]@b)
        y[:,k]=(F[:,k]-d2[:,None]*b-w2[:,None]*y[:,0]-w1[:,i-1,None]*y[:,j]-w1[:,j-1,None]*y[:,i])/w[:,None]
    return y


def periods(F,shape):
    T=F[:,1:3].reshape(*shape,2,3);P=Periods(T);v=P.D[...,0]
    length=np.linalg.norm(v[...,0,None]*T[...,1,:]-v[...,1,None]*T[...,0,:],axis=-1)
    return (P.density/P.density.mean()).ravel(),(length/np.sqrt(P.H[0,0]*P.density.mean())).ravel(),P.H


def affinity(X,b,mu,L):
    w,dw=wave(X,b);m=mu/(w*w);a=L/w;B=a.mean()/np.sqrt(m.mean())
    db=B*(m@(dw/w[:,None])/m.sum()-a@(dw/w[:,None])/a.sum())
    return float(B),db


def curvatures(F,fun):
    x=F[:,0];T=F[:,1:3];Z=np.cross(T[:,0],T[:,1]);n=Z/np.linalg.norm(Z,axis=1,keepdims=True)
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    II=np.einsum('nik,nk->ni',F[:,[3,4,4,5]],n).reshape(-1,2,2)
    k=np.linalg.eigvalsh(L@II@L.swapaxes(1,2))
    hits=np.empty((len(F),2));ind=np.empty((len(F),2),np.int32)
    fun(len(F),np.ascontiguousarray(x),np.ascontiguousarray(n),hits,ind)
    dx=x[ind]-x[:,None];l2=(dx*dx).sum(-1)
    if l2.min()<=0:raise ArithmeticError('coincident distinct sampled feet')
    chords=2*(n[:,None]*dx).sum(-1)/l2
    return n,np.c_[k,chords.min(1),chords.max(1)]


def stations(T,X,G,P,L,fun,hshape):
    u=np.linalg.eigvalsh((L@T)@(L@T).swapaxes(1,2));n,k=curvatures(G,fun)
    return X,u,G[:,0],n,k,P[:,0],*periods(P,hshape)


def prices(st,c,scale,r,target,weight,rows=False):
    x,u,xf,n,k,xp,mass,length,H=st;R=1+scale;b=c[:3]/R;s=1+c[3]
    w,dw=wave(x,b);ww,dd=wave(xf,b);v=u*(s/w[:,None])**2
    B,db=affinity(xp,b,mass,length)
    co=2*((xf*n).sum(1)*(b@b)-n@b)
    geom=r*(ww[:,None]*k+co[:,None])/s
    e=np.array([1-v[:,0].min(),v[:,1].max()-1])
    gres=np.array([abs(geom[:,:2]).max(),-geom[:,2].min(),geom[:,3].max()])
    if not rows:return e,gres,B
    A=[];bound=[]
    def add(z,ex,slack):
        z=np.atleast_2d(z)
        G=np.zeros((len(z),6));G[:,:4]=z
        if slack is not None:G[:,slack]=-1
        A.extend(G);bound.extend(np.atleast_1d(-ex))
    for j,sg in enumerate((-1,1)):
        p=sg*(v[:,j]-1);ix=np.argsort(p)[-18:]
        dg=sg*v[ix,j,None]*np.c_[-2*dw[ix]/(R*w[ix,None]),np.full(len(ix),2/s)]
        add(dg,p[ix],4)
    dg=2*(2*(xf*n).sum(1)[:,None]*b-n)
    for sg in (-1,1):
        ix,j=np.unravel_index(np.argsort((sg*geom).ravel())[-18:],geom.shape)
        d=sg*r*(dd[ix]*k[ix,j,None]+dg[ix])/(s*R)
        add(np.c_[d,-sg*geom[ix,j]/s],sg*geom[ix,j]-.99998,None)
    for sg in (-1,1):add(np.r_[sg*db/R,0],sg*(B-target),5)
    return np.asarray(A),np.asarray(bound),e,gres,B


def main():
    ctx.prec=180;fit=sw.fit;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,old,oldclock=restore();K,ts,g,layers,ref,ep,qheld,held,geo,spots=W.raw
    proof=Ends(W,old,af,old['source']);zero=np.zeros(4,np.int64)
    start=proof.price(zero,DEN)
    if not start['valid']:raise ArithmeticError('lost original certified material endpoints')
    r=np.nextafter(float((proof.D/10).upper()),np.inf);limit=min(.22,float((arb('.80')/proof.R).lower())/np.sqrt(3))
    if not limit>0:raise ArithmeticError('positive true pole trust')
    q=fit.unique_rows(np.vstack((qheld[::6],spots[:,1:3],fit.points((35,39),.317))))
    qg=fit.unique_rows(np.vstack((g['BG'].x[::3],spots[:,1:3],fit.points((29,33),.773))))
    hshape=(35,39);qh=fit.points(hshape);L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    target_ref=float(af.affinity.values(af.fake(ref,qh,hshape))[0][0]['affinity'])
    clock=np.unique(np.r_[oldclock,ts[[0,1,2,3,4,8,20,46,80,125,164,210,265,298,315,327,330,332]],np.linspace(0,1,23)])
    controls=np.zeros((3,len(clock),4),np.int64);checks=[]
    S=dict(finished=False,selected=-1,source=ID,source_selection=old['selected'],fixed_tensor=ref.sha,local=checks,
           pole_radius_bound=str(proof.R),initial_diameter=str(proof.D),base_endpoints=start,station_count=len(clock))
    def save():
        fit.report(o,OUT,S)
        np.savez_compressed(o/PAR,fields=controls,denominator=DEN,clock=clock,source=ID,selected=S['selected'])
    save()
    z0=W.jets(0,qh,2);mass0,la0,_=periods(z0,hshape);initial=la0.mean()
    S['targets']=[float(initial),target_ref,(initial+target_ref)/2]
    for j,t in enumerate(clock):
        F=W.jets(t,q,2);G=W.jets(t,qg,2);P=W.jets(t,qh,2);scale=float(W.cache[1][-1])
        st=stations(F[:,1:3],F[:,0],G,P,L,g['fun'],hshape)
        base=prices(st,np.zeros(4),scale,r,initial,0)
        row=[float(t),base[0].tolist(),base[1].tolist(),base[2],[]];checks.append(row)
        if t==0:continue
        for m,(target,weight) in enumerate(zip(S['targets'],(8.,5.,2.))):
            c=np.zeros(4);score=max(base[0])+weight*abs(base[2]-target)
            for it in range(4):
                a,bb,_,_,_=prices(st,c,scale,r,target,weight,True)
                trust=.08/(1+it);bd=[(max(-trust,-limit-c[i]),min(trust,limit-c[i])) for i in range(3)]+[(max(-trust,-.12-c[3]),min(trust,.12-c[3])),(0.,1.),(0.,1.)]
                lp=linprog([0,0,0,0,1.,weight],A_ub=a,b_ub=bb,bounds=bd,method='highs')
                if not lp.success:break
                moved=False
                for h in (1.,.5,.25,.125,.0625):
                    tick=np.rint(DEN*(c+h*lp.x[:4])).astype(np.int64);x=tick/DEN
                    e,gv,B=prices(st,x,scale,r,target,weight)
                    if max(gv)>=1 or (t==1 and not proof.price(tick,DEN)['valid']):continue
                    sc=max(e)+weight*abs(B-target)
                    if sc<score-2.e-9:score=sc;c=x;moved=True;break
                if not moved:break
            controls[m,j]=np.rint(c*DEN).astype(np.int64);row[4].append([m,c.tolist(),score])
        save()
    hf=(39,43);qh2=fit.points(hf)
    qf=fit.unique_rows(np.vstack((qheld[::2],q,fit.points((43,49),.257))))
    qgf=fit.unique_rows(np.vstack((g['BG'].x,qg,fit.points((43,47),.137))))
    LL=np.linalg.inv(np.linalg.cholesky(ref.at(qf)))
    tt=np.unique(np.r_[clock,held[::3],ts[::2],(clock[:-1]+clock[1:])/2,(ts[:-1]+ts[1:])[::2]/2])
    gt=np.unique(np.r_[clock,geo[::2],(clock[:-1]+clock[1:])/2])
    ht=np.unique(np.r_[clock,ts[::5],np.linspace(0,1,56)]);all_t=np.unique(np.r_[tt,gt,ht]);gg=set(gt);hh=set(ht);ff=set(tt)
    gains=(1.,.5,.25,.125);choices=[(0,0.)]+[(k,v) for k in range(3) for v in gains]
    marks=[proof.price(int(8*a)*controls[m,-1],8*DEN) for m,a in choices]
    scores=np.zeros((len(choices),6));rng=np.tile([1.,0.],(len(choices),1));hvar=0.;direct_error=0.
    refB=float(af.affinity.values(af.fake(ref,qh2,hf))[0][0]['affinity'])
    for i,t in enumerate(all_t):
        if t in ff:
            Y=W.jets(t,qf,2);sv=np.linalg.eigvalsh((LL@Y[:,1:3])@(LL@Y[:,1:3]).swapaxes(1,2))
        if t in gg:
            G=W.jets(t,qgf,2);n,k=curvatures(G,g['fun'])
        if t in hh:
            P=W.jets(t,qh2,2);mu,l,H=periods(P,hf)
        scale=float(W.cache[1][-1]);vectors=[sw.mix.interpolate(clock,C,t)/DEN for C in controls]
        for ix,(m,a) in enumerate(choices):
            c=a*vectors[m];b=c[:3]/(1+scale);s=1+c[3]
            if t in ff:
                w=wave(Y[:,0],b)[0];ev=sv*(s/w[:,None])**2
                scores[ix,:2]=np.maximum(scores[ix,:2],[1-ev[:,0].min(),ev[:,1].max()-1])
            if t in gg:
                x=G[:,0];w=wave(x,b)[0];kc=r*(w[:,None]*k+2*((x*n).sum(1)*(b@b)-n@b)[:,None])/s
                scores[ix,2:5]=np.maximum(scores[ix,2:5],[abs(kc[:,:2]).max(),-kc[:,2].min(),kc[:,3].max()])
                if i%37==0 and ix==2:
                    actual=sw.saved.shape_rows(s*rational_jets(G,b),r,g['fun'])
                    direct_error=max(direct_error,float(max(abs(actual-np.array([abs(kc[:,:2]).max(),-kc[:,2].min(),kc[:,3].max()])))))
            if t in hh:
                B,_=affinity(P[:,0],b,mu,l);rng[ix]=[min(rng[ix,0],B),max(rng[ix,1],B)];scores[ix,5]=max(scores[ix,5],abs(B-refB))
                if i%37==0 and ix==2:
                    P2=s*rational_jets(P,b);m2,l2,H2=periods(P2,hf)
                    hvar=max(hvar,float(np.max(abs(H2-H))),abs(l2.mean()-B))
        if (i+1)%50==0:S.update(priced=i+1,scores=scores.tolist(),ranges=rng.tolist());save()
    if hvar>2.e-8 or direct_error>1.e-7:raise ArithmeticError(('direct physical Mobius validation',hvar,direct_error))
    ok=[i for i in range(1,len(choices)) if marks[i]['valid'] and max(scores[i,2:5])<1 and max(scores[i,:2])<max(scores[0,:2])-1.e-8]
    better=[i for i in ok if scores[i,5]<scores[0,5] and np.ptp(rng[i])<np.ptp(rng[0])]
    selection=min(better or ok,key=lambda i:max(scores[i,:2])) if ok else -1
    S.update(finished=True,selected=selection,choices=choices,marks=marks,scores=scores.tolist(),ranges=rng.tolist(),
             direct_formula_error=[hvar,direct_error],grids=[len(tt),len(qf),len(gt),len(qgf),len(ht)])
    save();print('physical conformal change of the attained affinity torus',S['grids'],S['direct_formula_error'],
                 S['scores'][0],S['ranges'][0],selection,
                 ([S['choices'][selection],S['scores'][selection],S['ranges'][selection],marks[selection]] if selection>=0 else None),flush=True)

if __name__=='__main__':main()

"""Move physical quartic surfaces against their unsmoothed, translation-invariant harmonic density and price the whole material tensor."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import vstack,csr_matrix,hstack
from scipy.optimize import linprog
import geometry as E
from harmonic_world import grid,wrapcoef,pull
from class_reserve import interp
from density_mob import Family
from covector_world import World,array,material
from covector_rows import Fourier,gram_direct,hodge_rows,geometric_rows
from covector_cone import clock,marked_rows,velocity
from return_jets import Retract,PeriodAreaReturn,invariants
from shared_covector import prices,signed
from true_density import Reference
from phase_density import Anchor,moments,unimodular_pairs,price
from complete_primal import price_all

def block(A,t,kn,k):
    A=np.atleast_2d(A);v=np.zeros((len(A),len(kn)*k))
    for j,a in clock(kn,t):v[:,j*k:(j+1)*k]+=a*A
    return csr_matrix(v)

def displacement(w,z,b,h):
    return velocity(w,z,b,np.r_[np.zeros(2*b.size),h])

def atlas(o,shape,shift,labels):
    chart=wrapcoef(o.U-grid(*shape),*shape)
    x,K=pull(chart,labels-shift)
    return x,np.linalg.inv(K),chart

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    c=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev);cap=float(c['diameter_cap'])
    labs=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    worlds={};refs=[None,None]
    def world(t):
        t=float(t)
        if t not in worlds:
            w=World(fam,t,interp(t,c['times'],c['coeff']),*refs);worlds[t]=w
            if refs[0] is None:refs[:]=[w.ref_H,w.ref_area]
        return worlds[t]
    work=np.unique(np.r_[np.linspace(0,1,15),(np.arange(17)+.19)/17])
    sh=(47,55);z=material(sh,0.);geo=material((97,107),.193);kn=np.linspace(0.,1.,11);b=Fourier(4);k=b.size
    wave=b.wave;co=[];moment=[];jets=[]
    for t in work:
        w=world(t);W=w.jets(z,False);_,o=invariants(array(W),sh);co.append(o);jets.append(W);moment.append(moments(o,wave)[0])
    ref=Reference(co[0]);best=None
    for condition,i,j in unimodular_pairs(wave,moment)[:15]:
        a=Anchor(wave[[i,j]],moment[0][[i,j]])
        X=[];wavescores=[]
        for p in (0,len(work)-1):
            o=co[p];shift=a.translation(moment[p][[i,j]])
            if p==0:
                ch=wrapcoef(o.U-grid(*sh),*sh);target=labs+E.Basis(labs,*sh,0).jets(ch)[:,0]+shift
            x,_,_=atlas(o,sh,shift,target)
            X.append(world(work[p]).jets(x,False)[0,0])
        witness=min(np.array(signed(*X,rec))/cap)
        for p,o in enumerate(co):wavescores.append(price(o,ref,a)['energy'])
        key=(witness<.302,max(wavescores),condition)
        if best is None or key<best[0]:best=(key,i,j,a,witness)
    key,i,j,anchor,witness=best
    print('actual harmonic translation lattice and endpoint witness',i,j,anchor.waves.tolist(),witness,key,flush=True)
    es=[];grows=[];eq=[];ineq=[];rhs=[];fd=[]
    rng=np.random.default_rng(12081);dr=rng.normal(size=k);dr/=np.linalg.norm(dr)
    for p,t in enumerate(work):
        w=world(t);row,S=price(co[p],ref,anchor,loads=True);es.append(row['energy'])
        G,dG=gram_direct(jets[p],b,z);dG=dG[:,:,:,-k:];grad=np.einsum('pab,pabh->h',S.reshape(-1,2,2),dG)
        grows.append(block(grad,t,kn,k));eq.append(block(hodge_rows(co[p],dG),t,kn,k))
        v,M=geometric_rows(w,geo,b,cap,-1 if t==0 else 1 if t==1 else 0)
        ineq.append(block(M[:,-k:],t,kn,k));rhs.extend(np.maximum(0.,-v))
        if p in (3,len(work)-3):
            Y,V=displacement(w,z,b,dr);pred=grad@dr
            shifted=price(co[p],ref,anchor,offset=np.array([.431,-.273]))
            ferr=[]
            for ep in (2e-5,7e-6):
                f=[price(invariants(Y+sg*ep*V,sh)[1],ref,anchor)['energy'] for sg in (1,-1)]
                ferr.append(abs((f[0]-f[1])/(2*ep)-pred))
            recfd=[float(t),float(pred),ferr,abs(shifted['energy']-row['energy']),max(abs(np.array(row['additive_chart_cotangent'])))]
            fd.append(recfd);print('actual full material and world phase-lock derivative',recfd,flush=True)
            if min(ferr)>3e-6 or max(recfd[-2:])>4e-6:raise ValueError('physical derivative or translation invariance')
    # Remove tangential columns of the original raw signed witnesses. The newly registered witnesses are also independently evaluated below.
    mr,ma=marked_rows(world(0.),world(1.),rec,labs,b,cap,kn)
    ineq.append(ma[:,2*k:]);rhs.extend(-mr)
    es=np.array(es);M=vstack(ineq,format='csr');Eg=vstack(eq,format='csr');G=vstack(grows,format='csr')
    n=len(kn)*k
    A=vstack([hstack([M,csr_matrix((M.shape[0],1))]),hstack([G,csr_matrix(-np.ones((len(work),1)))])],format='csr')
    obj=np.r_[np.asarray(G.mean(0)).ravel()*.12,1.]
    ans=linprog(obj,A_ub=A,b_ub=np.r_[rhs,es.max()-es],A_eq=hstack([Eg,csr_matrix((Eg.shape[0],1))]),
                b_eq=np.zeros(Eg.shape[0]),bounds=[(-.0018,.0018)]*n+[(-1.,0.)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    coeff=ans.x[:-1].reshape(len(kn),k)
    print('full translation-free density and constrained physical direction',es.max(),ans.x[-1],abs(coeff).max(),flush=True)
    np.savez_compressed(out/'period-area-projected-entire-phase-invariant-density-normal-step.npz',coefficients=coeff,times=kn,wave=anchor.waves,base=anchor.base)
    times=np.unique(np.r_[work,(np.arange(37)+.627)/37]);sh=(61,69);z=material(sh,0.)
    gg=material((121,135),.317);probe=material((43,49),.273);w0=world(0.)
    refh=Reference(invariants(array(w0.jets(z,False)),sh)[1])
    steps=[0.,.125,.375,.70,1.];records=[[] for v in steps];grams=[[] for v in steps];marks=[[] for v in steps];rawmarks=[[] for v in steps];anchors={}
    for t in times:
        w=world(t);h=sum(a*coeff[j] for j,a in clock(kn,t))
        Y,V=displacement(w,z,b,h);pr=PeriodAreaReturn(Y,V,w.form.b,w.scale,sh)
        def data(v):
            B,C=displacement(w,v,b,h)
            _,d=Retract(B,w.form.b,w.scale).apply(np.zeros(6),pr.cdir[:,None]);return B,C+d[0]
        D,dD=data(gg);baseline,_=invariants(D,(121,135))
        for p,step in enumerate(steps):
            cc,res,_=pr.return_to_target(Y+step*pr.V,w.form.b,w.scale)
            def field(loc):
                F,Q=data(loc);return Retract(F+step*Q,w.form.b,w.scale).apply(cc)
            obs=Retract(Y+step*pr.V,w.form.b,w.scale).apply(cc);_,ol=invariants(obs,sh)
            # One fixed initial reference/phase basis for every finite candidate and time.
            if t==0 and p==0:ah=Anchor(anchor.waves,moments(ol,anchor.waves)[0])
            q=price(ol,refh,ah);shift=np.array(q['shift'])
            geoF=Retract(D+step*dD,w.form.b,w.scale).apply(cc);phys=prices(geoF,cap/10,t in (0.,1.))
            q['physical']=phys;q['H_A_residual']=abs(res).max();q['independent_H_area_change']=abs(invariants(geoF,(121,135))[0]-baseline).max()
            x,K,ch=atlas(ol,sh,shift,probe)
            tangent=K.swapaxes(1,2)@field(x)[:,1:3]
            grams[p].append(tangent@tangent.swapaxes(1,2));records[p].append(q)
            if t in (0.,1.):
                if t==0:anchors[p]=labs+E.Basis(labs,*sh,0).jets(ch)[:,0]+shift
                xm,_,_=atlas(ol,sh,shift,anchors[p]);marks[p].append(field(xm)[:,0]);rawmarks[p].append(field(labs)[:,0])
    report=[]
    for p,step in enumerate(steps):
        v,H=price_all(np.array(grams[p]),14);rows=records[p];g=np.array([q['physical'] for q in rows])
        info=dict(step=step,**v,max_energy=max(q['energy'] for q in rows),max_log_density=max(q['peak'] for q in rows),
                  max_rms=max(q['rms'] for q in rows),min_anchor=np.min([q['anchor_moduli'] for q in rows],axis=0).tolist(),
                  positive_chart=min(q['min_chart'] for q in rows),focal=g[:,0].max(),ball=g[:,1].max(),diameter=g[g[:,2]>0,2].tolist(),
                  signed_registered=(np.array(signed(*marks[p],rec))/cap).tolist(),signed_original_material=(np.array(signed(*rawmarks[p],rec))/cap).tolist(),
                  H_A_residual=max(q['H_A_residual'] for q in rows),independent_H_area_change=max(q['independent_H_area_change'] for q in rows))
        report.append(info);np.savez_compressed(out/f'whole-translation-fixed-common-tensor-{p}.npz',material=probe,target=H)
        print('held complete actual G under the harmonic phase gauges',info,flush=True)
    (out/'complete-actual-world-translation-free-density-and-common-tensor.json').write_text(json.dumps(dict(waves=anchor.waves.tolist(),fd=fd,records=report,times=times.tolist()),default=lambda x:x.item()))
if __name__=='__main__':main()

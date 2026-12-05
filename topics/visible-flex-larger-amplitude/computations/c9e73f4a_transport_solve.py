"""Whole-world fixed-reference continuation of the actual R1312 shoulder checkpoint."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from c9e73f4a_core_nested import field
from c9e73f4a_true_core_joint import fg,Guide,CoreChart,Shoulder,survey,full_geometry,iterate,save,uniform_core,emit
from c9e73f4a_core_metric_bound import certify
from c9e73f4a_material_companion import Companion
from c9e73f4a_transport_parent import reopen

STATE='7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243'
FROZEN='58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686'
MATERIAL='79edbbb4a39de7a1e30e97d2848c128320d2c204fd62a207ee672eefd12bb532'


def checkpoint_bound(ch,c,expected):
    if len(c)!=ch.n or not np.array_equal(c[ch.nv+ch.nq:],expected):
        raise ArithmeticError('frozen A or R changed')


def check_transport(g,ch,c):
    t=np.unique(np.r_[g.conformal_breaks[::5],np.linspace(0.,1.,29)])
    u=np.linspace(0.,np.pi/2,27);old=np.zeros(g.dim);new=old.copy();at_anchor=0.
    for i in range(0,len(t),2):
        tt=t[i:i+2];ch.transport_mix=0.;a=fg.Bank(g,ch,tt,u,True);ra,_,_,A=a.evaluate(c,True,True)
        ch.transport_mix=1.;b=fg.Bank(g,ch,tt,u,True);rb,_,_,B=b.evaluate(c,True,True)
        at_anchor=max(at_anchor,abs(ra-rb).max(),max(abs(x-y).max() for x,y in zip(a.fields(c),b.fields(c))))
        old=np.maximum(old,np.max(abs(np.stack(A)),axis=(0,1)));new=np.maximum(new,np.max(abs(np.stack(B)),axis=(0,1)))
    live=old>1e-7
    # Compare the material shape derivative in the same frozen source frame.
    tt=np.array([.05,.23,.378,.66,.811]);uu=np.array([.1,.63,1.06])
    base=fg.Bank(g,ch,tt,uu,True);r,m,_,B=base.evaluate(c,True,True)
    rng=np.random.default_rng(7137);dz=rng.normal(size=g.dim);dz/=np.linalg.norm(dz)
    exact=np.array([z@dz for z in B]);errors=[]
    for h in (2e-7,5e-8):
        rr=[]
        for sign in (-1,1):
            v=Shoulder(g.base,g.modes,np.unique(g.sp.t),g.z+sign*h*dz)
            bk=fg.Bank(v,ch,tt,uu);bk.normalizer=base.I;rr.append(bk.evaluate(c)[0])
        fd=(rr[1]-rr[0])/(2*h);errors.append(float(abs(fd-exact).max()/max(1.,abs(exact).max())))
    if at_anchor>1e-12 or min(errors)>2e-6:raise ArithmeticError('anchor identity or companion derivative failed')
    emit('material_transport_anchor',state=STATE,mix_zero_includes_old_chart=True,unchanged_anchor=at_anchor,
         checked_live=len(old[live]),relative_column_sup_quantiles=np.quantile(new[live]/old[live],[0.,.25,.5,.75,.9,1.]),
         old_max=old.max(),new_max=new.max(),finite_difference=errors)


def enrich_chart(g,ch,c):
    raw=ch.guide.guide.guide
    out=CoreChart(g,raw,len(ch.k)+1,40,frozen=ch)
    out.guide=ch.guide;out.transport=ch.transport;out.transport_mix=ch.transport_mix
    vc=field(ch.V.base.base,out.V.base.base,c[:ch.nv],len(ch.k),len(out.k))
    qc=field(ch.Q.base.base,out.Q.base.base,c[ch.nv:ch.nv+ch.nq],len(ch.k)-1,len(out.k)-1)
    cc=np.r_[vc,qc,c[ch.nv+ch.nq:]]
    v=np.unique(np.r_[ch.R.t,np.linspace(0.,1.,4097)])
    left=ch.reference(v,ch.fixed_radius,c,False)[:4];right=out.reference(v,out.fixed_radius,cc,False)[:4]
    if not all(np.array_equal(x,y) for x,y in zip(left,right)) or out.R is not ch.R:
        raise ArithmeticError('enrichment changed target')
    change=np.zeros(6);gram=0.;u=np.linspace(0,np.pi/2,33)
    ts=np.unique(np.r_[np.linspace(0.,1.,65),g.conformal_breaks,np.linspace(0.,4*g.base.w,9)])
    for i in range(0,len(ts),3):
        t=ts[i:i+3];a=fg.Bank(g,ch,t,u);b=fg.Bank(g,out,t,u)
        change=np.maximum(change,[abs(x-y).max() for x,y in zip(a.fields(c),b.fields(cc))])
        gram=max(gram,abs(a.evaluate(c)[0]-b.evaluate(cc)[0]).max())
    if max(change)>2e-10 or gram>2e-10:raise ArithmeticError('real material map failed to prolong')
    emit('same_physical_world_material_enrichment',old_modes=len(ch.k)-1,new_modes=len(out.k)-1,
         material_jets=change,Gram_change=gram,identical_physical_object=True,identical_target=True)
    return out,cc


def phases(g,ch,c,n):
    def point(t,u):
        b=fg.Bank(g,ch,np.array([t]),np.array([u]))
        v,vt,vu,q,qt,qu=[x.item() for x in b.fields(c)]
        R,_,A,*_=ch.reference(np.array([v]),ch.fixed_radius,c,False)
        e,f,h=b.I[:,0];M=np.array([[vt,vu],[qt,qu]])
        return np.array([v,q]),M,np.array([[e,f],[f,h]]),M.T@np.diag([A[0]**2,R[0]**2])@M
    peak=defect=0.;count=0
    for t,u in ((0.,.18),(.02,.7),(.145,.38),(.24,.04),(.3783,1.063),(.52,.3),(.79,.9),(1.,.72)):
        P,J,_,T=point(t,u);L=np.linalg.inv(np.linalg.cholesky(T))
        for a in np.arange(n)*2*np.pi/n:
            goal=P+np.array([0.,a]);v,w=t,u+a
            for _ in range(16):
                y,K,I,U=point(v,w);d=y-goal
                if max(abs(d))<2e-12:break
                dy=np.linalg.solve(K,d);v=np.clip(v-dy[0],0.,1.);w-=dy[1]
            else:raise ArithmeticError('native inverse did not close for finite phase')
            D=np.linalg.solve(K,J)
            err=lambda G:max(abs(np.linalg.eigvalsh(L@(D.T@G@D-T)@L.T)))
            peak=max(peak,err(I));defect=max(defect,err(U));count+=1
    return dict(time_samples=n,physical_start_points=8,physical_cases=count,fixed_g_peak=peak,target_covariance_error=defect)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','state','frozen','guide','harmonic','out'):p.add_argument(k,type=Path)
    p.add_argument('--steps',type=int,default=5);p.add_argument('--extra',type=int,default=3)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    g,ch,c,raw,rad,bound=reopen(a.source,a.warm,a.collar,a.state,STATE,a.guide,a.harmonic)
    ff=a.frozen.read_bytes()
    if hashlib.sha256(ff).hexdigest()!=FROZEN or hashlib.sha256(a.guide.read_bytes()).hexdigest()!=MATERIAL:
        raise ValueError('different reference or selected mixed material guide')
    target=c[ch.nv+ch.nq:].copy();old=json.loads(ff)
    if not np.array_equal(old['coordinates_and_fixed_metric'][-len(target):],target):raise ValueError('reference ancestry')
    ch.transport=Companion.from_state(g,ch,c);ch.transport_mix=1.
    file=a.out/'material-transport.json'
    file.write_text(json.dumps(dict(anchor=STATE,frozen=FROZEN,original_guide=MATERIAL,mix=1.,
        t=ch.transport.stations.tolist(),coefficients=ch.transport.coefficients.tolist()),separators=(',',':'))+'\n')
    transport_sha=hashlib.sha256(file.read_bytes()).hexdigest()
    # Every generated state in this run is paired with this same material
    # carrier and its archived anchor, including states produced by iterate().
    (a.out/'state-model.json').write_text(json.dumps(dict(anchor=STATE,guide=MATERIAL,frozen_reference=FROZEN,
        material_transport_sha256=transport_sha,material_transport_file=file.name,mix=1.))+'\n')
    check_transport(g,ch,c);gshape=full_geometry(g);m,pairs=survey(g,ch,c)
    if abs(m['peak']-.004399128086142384)>2e-9:raise ValueError('actual frozen parent did not reproduce')
    emit('true_refined_parent',state=STATE,reference=FROZEN,guide=MATERIAL,carrier=transport_sha,Gram=m,
         curvature_enclosure=bound,physical=gshape,core_Gram=uniform_core(ch,g,c))
    g,c,m,geo,pairs=iterate(g,ch,c,m,gshape,pairs,rad,a.steps,a.out,MATERIAL,'transport',True)
    checkpoint_bound(ch,c,target)
    emit('first_fixed_time_grid',Gram=m,physical=geo,phases=phases(g,ch,c,12))
    ch,c=enrich_chart(g,ch,c);checkpoint_bound(ch,c,target)
    # Preserve prior locations, then densify the independent native survey.
    t=ch.guide.t;ch.guide.t=np.unique(np.r_[t,t[:-1]+.5*np.diff(t)])
    m,pairs=survey(g,ch,c);geo=full_geometry(g)
    g,c,m,geo,pairs=iterate(g,ch,c,m,geo,pairs,rad,a.extra,a.out,MATERIAL,'enriched',True)
    checkpoint_bound(ch,c,target);fine,_=survey(g,ch,c,True)
    emit('frozen_time_and_space_enriched',final=save(a.out,'transport-final',g,ch,c,MATERIAL),carrier=transport_sha,
         finer_native= fine,physical=geo,phases=phases(g,ch,c,24),reference=certify(ch,c,rad))


if __name__=='__main__':main()

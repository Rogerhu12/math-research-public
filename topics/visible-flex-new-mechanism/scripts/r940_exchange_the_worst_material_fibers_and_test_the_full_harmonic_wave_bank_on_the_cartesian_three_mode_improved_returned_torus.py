"""Reconstruct the retained Cartesian physical step, match its worst material fibers, and measure all short harmonic modes."""
from new_coordinate import *
from coupled_quotient import Real,raw_basis,local
from return_jets import invariants
from lifted_modes import price_lifted
from mode_quotient import FREQUENCIES

class Improved:
    def __init__(self,w,t,C,b,ac):
        self.w=w;self.t=t;self.C=C;self.b=b;self.ac=ac;self.coeff=local(C,t)[:3]
        self.scale=.125
        sh=(75,83);z=material(sh,0.);W=w.fields(z)
        self.op=PeriodAreaReturn(W,raw_basis(z,b)@self.coeff.T,w.old.form.b,w.old.scale,sh)
        self.c,self.return_error,_=self.op.return_to_target(W+self.scale*self.op.V,w.old.form.b,w.old.scale)
        self.sh=(95,107);eye=self.actual(material(self.sh,0.))[:,0].reshape(*self.sh,3)
        self.smooth=np.stack([spline_filter(eye[:,:,i],order=5,mode='grid-wrap') for i in range(3)],axis=2).reshape(-1,3)
        self.oracle=False

    def actual(self,z):
        W=self.w.fields(z);V=raw_basis(z,self.b)@self.coeff.T
        transform=Retract(W,self.w.old.form.b,self.w.old.scale)
        _,extra=transform.apply(np.zeros(6),self.op.cdir[:,None])
        return Retract(W+self.scale*(V+extra[0]),self.w.old.form.b,self.w.old.scale).apply(self.c)

    def chart(self,z):
        q,J=self.w.chart(z)
        return increment(q,J,self.t,self.C[:,3:],self.b,self.ac,self.scale)

    gram=ModeWorld.gram
    jets=ModeWorld.jets


def wave_bank(world,times,stored):
    ks=np.array([(i,j) for i in range(6) for j in range(-5,6) if (i>0 or j>0) and i*i+j*j<=25])
    sh=(79,87);z=material(sh,0.);mm=[]
    for t in times:
        o=invariants(world(t).actual(z),sh)[1]
        rho=o.density/o.density.sum();mm.append(np.einsum('ij,ijk->k',rho,np.exp(2j*np.pi*(o.U@ks.T))))
    mm=np.array(mm);norm=np.linalg.norm(ks,axis=1)
    old3=[np.flatnonzero((ks==k).all(1))[0] for k in FREQUENCIES]
    error=np.max(abs(mm[:,old3]-stored))
    # Select the largest radius constraints and the parents, then price successive banks.
    radial=np.max(abs(abs(mm)-abs(mm[0])),axis=0)/norm
    strength=np.min(abs(mm),axis=0)/norm
    pick=np.unique(np.r_[old3,np.argsort(-radial)[:12],np.argsort(-strength)[:12]])
    outputs=[]
    for subgroup in [np.array(old3),pick,np.arange(len(ks))]:
        coeff=mm[:,subgroup];w=ks[subgroup]
        lifted=np.unwrap(np.angle(coeff*coeff[0].conj()),axis=0)
        result=price_lifted(w,coeff,lifted)
        lower=max(result['curve_lower'],result['radial_lower'])
        idx=int(np.argmax([x['radius'] for x in result['prices']]))
        outputs.append(dict(waves=w.tolist(),count=result['count'],sampled_lift_lower=lower,radial=result['radial_lower'],
                    full_arc_cap=result['open_arc_time_cap'],sampled_unwrap_jump=float(abs(np.diff(lifted,axis=0)).max()),
                    minimum_sampled_amplitude=result['smallest_amplitude'],active_at_observed_maximum=[idx,result['prices'][idx]]))
    return ks,mm,error,outputs


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev);ref=[None,None];cache={}
    cap=float(base['diameter_cap']);b0=Fourier(4);b=Fourier(5)
    chart=np.load(prev/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
    oldlayers=list(zip(chart['steps'],chart['coefficients']));ac=Anchors(chart['anchors'])
    first=np.load(prev/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
    mode=np.load(prev/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz')['coefficients']
    recent=np.load(prev/'positive-material-map-after-the-returned-three-mode-physical-step.npz')
    extra=list(zip(recent['steps'],recent['controls']))
    xyz=np.load(prev/'coupled-real-cartesian-and-positive-material-torus-controls.npz')['coefficients']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    fixed=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    known=np.load(prev/'full-cartesian-and-material-step-3.npz');wt0=known['times'];pts0=known['z']
    def world(t):
        if float(t) not in cache:
            old=World(fam,t,interp(t,base['times'],base['coeff']),*ref)
            if ref[0] is None:ref[:]=[old.ref_H,old.ref_area]
            parent=Real(ModeWorld(old,t,b0,ac,oldlayers,first,mode),t,b,ac,extra)
            cache[float(t)]=Improved(parent,t,xyz,b0,ac)
        return cache[float(t)]
    def replay(z,t,layers,b,ac):
        q,J=world(t).chart(z)
        for scale,C in layers:q,J=increment(q,J,t,C,b,ac,scale)
        return q,J
    def value(times,points,layers):
        G=[]
        for t in times:
            q,J=replay(points,t,layers,b,ac);G.append(world(t).gram(q,J))
        return np.array(G)
    world(0.)
    ks,mm,err,obs=wave_bank(world,wt0,known['m'])
    print('actual shortest harmonic characters on the returned Cartesian images',
          [(len(r['waves']),r['count'],r['sampled_lift_lower'],r['radial'],r['full_arc_cap'],r['sampled_unwrap_jump']) for r in obs],err,flush=True)
    np.savez_compressed(out/'short-harmonic-character-bank-of-the-returned-cartesian-images.npz',k=ks,m=mm,times=wt0)
    (out/'all-two-and-three-wave-dependencies-on-the-true-cartesian-torus.json').write_text(json.dumps(obs,default=lambda x:x.item()))
    marks_before=np.array(signed(*[world(t).actual(world(t).chart(fixed)[0])[:,0] for t in (0.,1.)],rec))/cap
    if max(abs(marks_before-[.33504991734421646,.40552296410343974]))>3e-8:raise ArithmeticError(('wrong marked geometry',marks_before))
    k=b.size;cert=ChartCertificate(ac,b);nt=17
    wt=np.unique(np.r_[wt0,np.linspace(0,1,17)])
    gr=value(wt0,pts0,[]);scan=candidates(Chords(22),gr)
    ids=np.unique(np.concatenate([np.argsort(-val)[:180] for val,*_ in scan]))
    pts=np.unique(np.vstack([pts0[ids],material((41,49),.187),ac.extra_points(.631,6)]),axis=0)
    print('exchanged material points and all original times',len(ids),len(pts),len(wt),flush=True)
    P=basis_fields(ac.z,b)[0];Eq=np.zeros((4*len(P),nt*2*k))
    for i,j in enumerate((0,1,2*nt-2,2*nt-1)):
        Eq[i*len(P):(i+1)*len(P),j*k:(j+1)*k]=P
    Eq=csr_matrix(Eq)
    layers=[];logs=[];ch=Chords(20);trust=.0025
    def value(times,points,layers):
        G=[]
        for t in times:
            zz,j=replay(points,t,layers,b,ac);G.append(world(t).gram(zz,j))
        return np.array(G)
    G=value(wt,pts,layers)
    F0=price(candidates(ch,G))
    for it in range(8):
        rows=candidates(ch,G);R=price(rows);pieces=[];bounds=[];checks=[]
        for val,phase,v,weight,_ in rows:
            ids=np.argsort(-val)[:min(520,len(val))];A=np.zeros((len(ids),nt*2*k))
            den=sum(weight[ids,l]*np.einsum('pa,pab,pb->p',v[ids,l],G[phase[ids,l],ids],v[ids,l]) for l in (2,3))
            for h,t in enumerate(wt):
                for l in range(4):
                    sub=np.flatnonzero((phase[ids,l]==h)&(weight[ids,l]>1e-12))
                    if len(sub)==0:continue
                    targets=ids[sub];zz,J=replay(pts[targets],t,layers,b,ac)
                    e=np.einsum('pab,pb->pa',J,v[targets,l]);Z=world(t).jets(zz)
                    tang=np.stack([Z[1,0],Z[0,1]],1);H=np.stack([2*Z[2,0],Z[1,1],Z[1,1],2*Z[0,2]],1).reshape(-1,2,2,3)
                    ray=np.einsum('pa,pai->pi',e,tang)
                    pos=np.einsum('pa,pabi,pi->pb',e,H,ray);der=np.einsum('pi,pbi->pb',ray,tang)
                    fac=weight[targets,l]/den[sub]
                    if l>=2:fac*=-val[targets]
                    for node,coeff in clock(t,nt):
                        phi,dphi=basis_fields(zz,b,ac if node in (0,nt-1) else None)
                        vphi=np.einsum('pa,pak->pk',e,dphi)
                        r=2*(pos[:,:,None]*phi[:,None]+der[:,:,None]*vphi[:,None])
                        A[sub,node*2*k:(node+1)*2*k]+=r.reshape(len(sub),2*k)*(coeff*fac[:,None])
            checks.append((ids[0],phase[ids[0]],v[ids[0]],weight[ids[0]],A[0]))
            pieces.append(csr_matrix(A));bounds.extend(R-val[ids])
        M=vstack(pieces);n=M.shape[1]
        r=linprog(np.r_[np.zeros(n),1.],A_ub=hstack([M,-np.ones((M.shape[0],1))]),b_ub=bounds,
            A_eq=hstack([Eq,csr_matrix((Eq.shape[0],1))]),b_eq=np.zeros(Eq.shape[0]),bounds=[(-trust,trust)]*n+[(-1.,0.)],method='highs')
        if not r.success:raise ArithmeticError(r.message)
        d=r.x[:-1].reshape(nt,2,k);L=cert.bound(d)
        if not L:break
        err=[]
        for i,ii,v,w,row in checks:
            def f(a):
                y=[]
                for j in range(4):
                    t=wt[ii[j]];zz,J=replay(pts[i:i+1],t,layers,b,ac);zz,J=increment(zz,J,t,d,b,ac,a)
                    g=world(t).gram(zz,J)[0];y.append(w[j]*(v[j]@g@v[j]))
                return sum(y[:2])/sum(y[2:])
            ep=1e-5;err.append(abs((f(ep)-f(-ep))/(2*ep)-row@d.ravel()))
        if max(err)>4e-6:raise ArithmeticError('inverse-world physical two-jet derivative '+str(err))
        scale=2.**min(0,int(np.floor(np.log2(.80/float(L)))));got=[];accepted=False
        for a in scale*np.array([1.,.5,.25,.125,.0625,.03125]):
            a=float(a);assert Q.from_float(a)*L<1
            next_layers=layers+[(a,d)]
            gg=value(wt,pts,next_layers);x=price(candidates(ch,gg));got.append([a,x])
            if x<R-1e-6:
                G=gg;layers=next_layers;accepted=True;break
        logs.append(dict(i=it,start=R,predicted=r.fun,degree_bound=float(L)*(1+1e-13),fd=err,trials=got,accepted=accepted))
        np.savez_compressed(out/'incremental-cartesian-material-layer-checkpoint.npz',steps=[v for v,c in layers],controls=np.asarray([c for v,c in layers]),anchors=ac.z)
        print('canonical witness-fixed material update',logs[-1],flush=True)
        trust=min(.012,trust*1.12) if accepted else trust*.49
        if trust<.00015:break
    ht=np.unique(np.r_[wt0,(np.arange(69)+.267)/69])
    held=np.vstack([material((63,69),.214),ac.extra_points(.397,8)])
    for t in ht:world(t).oracle=True
    before_G=value(wt0,pts0,[]);parent,H0=price_all(before_G,20)
    Q0=np.linalg.inv(np.linalg.cholesky(known['target']));eig=np.linalg.eigvalsh(Q0@before_G@Q0.swapaxes(-1,-2))
    replay_error=max(eig.max()-1,1-eig.min())
    if abs(replay_error-.4707100715937964)>2e-8:raise ArithmeticError(('same physical field under the same stored tensor',replay_error))
    revised,H1=price_all(value(wt0,pts0,layers),20)
    before,H=price_all(value(ht,held,[]),20);after,H=price_all(value(ht,held,layers),20)
    jac=np.inf;anchorerr=0.
    for t in ht:
        q,J=replay(held,t,layers,b,ac);jac=min(jac,np.linalg.det(J).min())
        if t in (0.,1.):
            q,J=replay(ac.z,t,layers,b,ac);anchorerr=max(anchorerr,abs((q-ac.z+.5)%1-.5).max())
    report=dict(common_parent=parent,common_revised=revised,independent_parent=before,independent_revised=after,
        held_time=len(ht),held_material=len(held),minimum_sampled_material_det=jac,maximum_mark_displacement=anchorerr,
        motion=marks_before.tolist(),wave_grid_reproduction_error=err,steps=len(layers),history=logs)
    np.savez_compressed(out/'anchored-material-correction-on-the-new-three-dimensional-world.npz',steps=[s for s,c in layers],controls=np.array([c for s,c in layers]),anchors=ac.z,held=held,target=H)
    (out/'whole-short-wave-bank-and-exchanged-actual-material-fibers.json').write_text(json.dumps(report,default=lambda x:x.item()))
    print('exchanged material and physical image unchanged', {k:v for k,v in report.items() if k!='history'},flush=True)
if __name__=='__main__':main()

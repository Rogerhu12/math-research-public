"""Move the actually attained conformal torus by a full symmetric world matrix at each time, pricing every flat-density threshold."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import actual_conformal_response_on_the_affinity_torus as mob
import full_affine_torus_tail_loads as op
from complete_unmarked_flat_density_thresholds import Distribution,peak
from balanced_area_transport_on_the_torus import Transport
from signed_directed_quaternion_support import quadratic
from directed_motions_after_the_returned_material_fourier_fields import mob as mob_endpoint,norm as norm_endpoint
from selected_returned_conformal_field_for_complete_density_law import ID,ZIP

DEN=2**25
OUT='full_density_threshold_and_both_marked_period_responses_of_the_affinely_moved_second_torus.json'
PAR='true_symmetric_world_endomorphisms_selected_with_the_entire_density_distribution.npz'


def read():
    p=Path('previous');rec=json.loads((p/mob.OUT).read_text());bd=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if bd['run']!=ID or bd['sha256']!=ZIP or not rec['finished']:raise ArithmeticError('incomplete actual conformal movie')
    before=mob.ID,mob.ZIP
    try:
        mob.ID,mob.ZIP=ID,ZIP;world,ar,_=mob.restore()
    finally:mob.ID,mob.ZIP=before
    with np.load(p/mob.PAR) as z:
        sel=int(z['selected']);kn=z['clock'].copy();md=int(z['denominator'])
        if sel!=rec['selected'] or int(z['source'])!=before[0] or md!=mob.DEN:raise ArithmeticError('different selected conformal field')
        if sel>=0:
            k,a=rec['choices'][sel];C=z['fields'][k].copy();num=int(8*a)
        else:C=np.zeros((len(kn),4),np.int64);num=0
    ends=mob.Ends(world,ar,mob.af,ar['source'])
    def movie(t,q):
        Y=world.jets(t,q,2)
        u=num*mob.sw.mix.interpolate(kn,C,t)/(8*md)
        if np.all(u==0):return Y
        return (1+u[3])*mob.rational_jets(Y,u[:3]/(1+world.cache[1][-1]))
    return movie,world,ends,num*C[-1],8*md,kn,rec


class End:
    def __init__(self,e,tick,md):
        self.e=e;self.base=e.price(tick,md);self.chord=None
        if not self.base['valid']:raise ArithmeticError('lost inherited endpoint amplitude')
        s=1+arb(int(tick[3]))/md;b=np.array([arb(int(z))/md for z in tick[:3]],object)/(1+e.scale[1])
        self.X=e.z[0];self.Y=np.array([s*mob_endpoint(x,b) for x in e.z[1]],object)
        c,d=e.chord;u=e.terminalU;bb=b@b
        highs=[(1-2*(x@b)+bb*(x@x)+2*u*(norm_endpoint(b)+bb*norm_endpoint(x))+bb*u*u).upper() for x in (c,d)]
        self.chord=(s*(norm_endpoint(c-d)-2*u)/(highs[0]*highs[1]).sqrt()).lower()

    def price(self,c,den):
        if np.all(c==0):return self.base
        A=np.array([[arb(int(i==j))+sum((arb(int(u))*int(v[i,j])/den for u,v in zip(c,op.E)),arb(0)) for j in range(3)] for i in range(3)],object)
        l=min(A[i,i]-sum((abs(A[i,j]) for j in range(3) if i!=j),arb(0)) for i in range(3)).lower()
        if not l>0:return dict(valid=False)
        Y=self.Y@A.T;e=self.e;signs=[]
        for r,sg in zip(e.orig['signed'],(1,-1)):
            ii=[e.labels.index(j) for j in r['labels']];a,b,t=quadratic(self.X[ii].tolist(),Y[ii].tolist(),dict(weights=r['weights'],sign=sg,labels=list(range(len(ii)))))
            q=a+b-2*t;signs.append((q.sqrt()/e.D).lower() if q>0 else arb(0))
        image=((l*self.chord-e.D)/2).lower()
        return dict(valid=bool(min(signs)>arb(3)/10 and image>0),signed=list(map(str,signs)),D=str(e.D),image=str(image))


def main():
    ctx.prec=180;fit=mob.sw.fit;o=Path('world');o.mkdir(exist_ok=True)
    movie,W,ends,endtick,emd,kn,old=read();endp=End(ends,endtick,emd)
    K,ts,g,layers,ref,ep,qheld,held,geo,spots=W.raw;r=np.nextafter(float((ends.D/10).upper()),np.inf)
    clock=np.unique(np.r_[kn,ts[::32],ts[[0,2,164,315,327,332]]]);sh=(31,35);qh=fit.points(sh)
    q=fit.unique_rows(np.vstack((qheld[::7],spots[:,1:3],fit.points((33,37),.41))))
    qg=fit.unique_rows(np.vstack((g['BG'].x[::3],spots[:,1:3],fit.points((29,33),.67))))
    L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    refd=Distribution(mob.af.fake(ref,qh,sh));first=Distribution(movie(0.,qh)[:,1:3].reshape(*sh,2,3))
    bank=np.zeros((3,len(clock),6),np.int64);rows=[];S=dict(finished=False,selected=-1,source=ID,parent_selection=old['selected'],fixed_tensor=ref.sha,physical_rows=rows)
    def save():
        fit.report(o,OUT,S);np.savez_compressed(o/PAR,fields=bank,denominator=DEN,clock=clock,selected=S['selected'],source=ID)
    saved=Path('previous')/'partial_six_direction_and_density_law_progress.json'
    raw=Path('previous')/'partial_six_direction_and_density_law_controls.npz'
    if saved.exists():
        R=json.loads(saved.read_text())
        if R['source']!=ID or R['parent_selection']!=old['selected'] or R['fixed_tensor']!=ref.sha or R['finished']:
            raise ArithmeticError('unexpected saved affine progress')
        with np.load(raw) as z:
            if int(z['source'])!=ID or z['fields'].shape!=bank.shape or not np.array_equal(z['clock'],clock) or int(z['denominator'])!=DEN:
                raise ArithmeticError('unexpected partial affine controls')
            bank[:]=z['fields']
        rows[:]=R['physical_rows']
        if any(float(v[0])!=float(clock[j]) or len(v[1])!=3 for j,v in enumerate(rows)):raise ArithmeticError('incomplete saved station')
        S['physical_finite_differences']=R.get('physical_finite_differences',[])
        S['completed_input_stations']=len(rows)
    resume=len(rows);save()
    for n,t in enumerate(clock):
        if n<resume:continue
        T=L@movie(t,q)[:,1:3];F=movie(t,qg);Th=movie(t,qh)[:,1:3].reshape(*sh,2,3)
        stamp=[];rows.append([float(t),stamp])
        for m,(hp,dp,ow) in enumerate(((.55,8.,refd),(1.5,20.,refd),(1.2,15.,first))):
            method='transport' if m==1 else 'tail'
            ht=op.coords(ow.p.H);c=np.zeros(6);best0,_=op.price(T,Th,F,op.matrix(c),r,g['fun'],ow,ht,method)
            best=max(best0[:2])+hp*best0[2]+dp*best0[3];stamp.append([m,best0.tolist(),[]])
            if t==0:continue
            for it in range(3):
                A=op.matrix(c);htail,hr,d,th,sg=op.harmonic_rows(Th,A,ht,ow,method)
                sr=op.tensor_rows(T,A);gr,g0=op.contact_rows(F,A,r,g['fun']);R=[];rhs=[]
                if m in (0,1) and it==0 and n in (1,len(clock)//2,len(clock)-1):
                    z=np.cos(np.arange(6)*.91+.44);dv=float(htail[0][0]@z);steps=[]
                    for power in range(15,25):
                        h=2.**-power;x=[]
                        for v in (-h,h):
                            e=Distribution(Th@op.matrix(c+v*z).T)
                            x.append(th.expectation(e) if method=='transport' else sg*e.order(th)/(1+th)**2)
                        fd=(x[1]-x[0])/(2*h);steps.append([power,fd,abs(fd-dv)])
                        if len(steps)>1 and max(a[2] for a in steps[-2:])<1e-7:break
                    if max(a[2] for a in steps[-2:])>=1e-7:
                        print('actual complete-density derivative discrepancy',t,method,dv,steps,flush=True)
                        raise ArithmeticError('independent physical finite difference has not converged')
                    S.setdefault('physical_finite_differences',[]).append([float(t),method,None if method=='transport' else th,dv,steps])
                def add(z,ev,slack):
                    z=np.atleast_2d(z);a=np.zeros((len(z),9));a[:,:6]=z
                    if slack is not None:a[:,6+slack]=-1.
                    R.extend(a);rhs.extend(np.atleast_1d(-ev))
                for z,ev,slack in [htail,*hr,*sr,*gr]:add(z,ev,slack)
                if t==1:
                    def reserve(x):
                        r0=endp.price(np.rint(DEN*x).astype(np.int64),DEN)
                        return np.array([float(arb(i).lower())-.3000001 for i in r0['signed']]+[float(arb(r0['image']).lower())])
                    h=2**-14
                    G=np.stack([(reserve(c+h*e)-reserve(c-h*e))/(2*h) for e in np.eye(6)],axis=1)
                    add(-G,-reserve(c),None)
                trust=.035/(1+it)
                ans=linprog(np.r_[np.zeros(6),1.,hp,dp],A_ub=R,b_ub=rhs,
                    bounds=[(max(-trust,-.09-v),min(trust,.09-v)) for v in c]+[(0.,1.)]*3,method='highs')
                if not ans.success:break
                accepted=False
                for a in (1.,.5,.25,.125,.0625):
                    z=np.rint(DEN*(c+a*ans.x[:6])).astype(np.int64);x=z/DEN
                    if t==1 and not endp.price(z,DEN)['valid']:continue
                    A=op.matrix(x);st,th=op.price(T,Th,F,A,r,g['fun'],ow,ht,method)
                    merit=max(st[:2])+hp*st[2]+dp*st[3]
                    if merit<best-2.e-9 and max(mob.sw.saved.shape_rows(F@A.T,r,g['fun']))<1:
                        c=x;best=merit;stamp[-1][-1].append([it,a,st.tolist(),th]);accepted=True;break
                if not accepted:break
            bank[m,n]=np.rint(c*DEN).astype(np.int64)
        save()
    qf=fit.unique_rows(np.vstack((q,qheld[::2],fit.points((43,47),.277))))
    gf=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((41,45),.881))))
    L=np.linalg.inv(np.linalg.cholesky(ref.at(qf)));hf=(39,43);hq=fit.points(hf);reference=Distribution(mob.af.fake(ref,hq,hf));ht=op.coords(reference.p.H)
    tt=np.unique(np.r_[clock,ts,held[::3],(clock[:-1]+clock[1:])/2]);gg=np.unique(np.r_[clock,geo[::2],(ts[:-1]+ts[1:])[::4]/2]);hh=np.unique(np.r_[clock,ts[::7],np.linspace(0,1,45)])
    tset,gset,hset=set(tt),set(gg),set(hh);dt=np.unique(np.r_[tt,gg,hh])
    choices=[(0,0.)]+[(m,a) for m in range(3) for a in (1.,.5,.25,.125)];proofs=[endp.price(int(8*a)*bank[m,-1],8*DEN) for m,a in choices]
    score=np.zeros((len(choices),9));witness=np.zeros((len(choices),2));ranges=np.tile([1.,0.],(len(choices),1))
    for j,t in enumerate(dt):
        if t in tset:T=L@movie(t,qf)[:,1:3]
        if t in gset:F=movie(t,gf)
        if t in hset:Th=movie(t,hq)[:,1:3].reshape(*hf,2,3)
        v=[mob.sw.mix.interpolate(clock,z,t)/DEN for z in bank]
        for i,(m,a) in enumerate(choices):
            A=op.matrix(a*v[m])
            if t in tset:
                U=T@A.T;sv=np.linalg.eigvalsh(U@U.swapaxes(1,2))
                score[i,:2]=np.maximum(score[i,:2],[1-sv[:,0].min(),sv[:,1].max()-1])
            if t in gset:score[i,2:5]=np.maximum(score[i,2:5],mob.sw.saved.shape_rows(F@A.T,r,g['fun']))
            if t in hset:
                d=Distribution(Th@A.T);e,k,sg=peak(d,reference)
                score[i,8]=max(score[i,8],Transport(d,reference).value)
                score[i,5]=max(score[i,5],max(abs(op.coords(d.p.H)-ht)))
                score[i,6]=max(score[i,6],abs(d.affinity-reference.affinity))
                if e>score[i,7]:score[i,7]=e;witness[i]=[t,k]
                ranges[i]=[min(ranges[i,0],d.affinity),max(ranges[i,1],d.affinity)]
        if (j+1)%25==0:S.update(priced=j+1,scores=score.tolist(),tail_peaks=witness.tolist());save()
    valid=[j for j in range(1,len(choices)) if proofs[j]['valid'] and max(score[j,2:5])<1 and max(score[j,:2])<max(score[0,:2])-1.e-8]
    joint=[j for j in valid if score[j,5]<score[0,5]-1e-8 and score[j,7]<score[0,7]-1e-8 and score[j,8]<score[0,8]-1e-8]
    sel=min(joint or valid,key=lambda j:max(score[j,:2])) if valid else -1
    S.update(finished=True,selected=sel,choices=choices,ends=proofs,scores=score.tolist(),tail_peaks=witness.tolist(),affinity_ranges=ranges.tolist(),grids=[len(tt),len(qf),len(gg),len(gf),len(hh)])
    save();print('whole density distribution on the actually affine physical successor',S['grids'],score[0].tolist(),witness[0].tolist(),sel,
        ([choices[sel],score[sel].tolist(),witness[sel].tolist(),proofs[sel]] if sel>=0 else None),flush=True)


if __name__=='__main__':main()

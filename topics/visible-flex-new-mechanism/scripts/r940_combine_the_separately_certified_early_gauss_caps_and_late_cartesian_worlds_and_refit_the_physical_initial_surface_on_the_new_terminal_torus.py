"""Join certified disjoint world changes, reprice both signed witnesses, and refit the real initial caps."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import certified_local_gauss_caps as local
import attained_late_on_odd_initial as late

early=local.early
old=local.old
EARLY_RUN=48951457022
EARLY_ZIP='8394a9df6be333a6a16c4b92bebae68480edc64721434b91083213cdf470a5e9'
LATE_RUN=48950581559
LATE_ZIP='305cc59561664f5f0cb325476a0ad5c18d9eea7fa991c66b37195b6afc746ac1'
OUT='joined_early_local_gauss_caps_and_late_world_controls_on_one_complete_torus_with_both_true_signed_witnesses.json'
PAR='attained_coupled_early_and_late_world_coefficients_with_independent_curvature_reserve_controls.npz'


def restore(p):
    data,rec,a0,end=late.read(p);K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data
    a=json.loads((p/local.OUT).read_text());b=json.loads((p/late.OUT).read_text())
    if not a['finished'] or a['selected']!=1 or a['source']!=local.RUN or a['sha256']!=local.HASH:raise ValueError('different local initial cap world')
    if not b['finished'] or b['selected']!=12 or b['source']!=late.RUN or b['sha256']!=late.HASH or not b['trial'][12]['tube']['complete']:
        raise ValueError('different late physical control net')
    with np.load(p/local.PAR,allow_pickle=False) as z:
        if int(z['source'])!=local.RUN or str(z['sha256'])!=local.HASH or int(z['unit'])!=local.UNIT:raise ValueError('invalid saved normal caps')
        axes=z['axes'].copy();cut=z['thresholds1024'].copy();res=z['reserves4096'].copy();laws=z['laws'].copy()
        if not np.array_equal(z['old_cubic'],a0) or list(z['first_time'])!=rec['collar_end']:raise ArithmeticError('incompatible old initial field or clock')
    with np.load(p/late.PAR,allow_pickle=False) as z:
        if int(z['source'])!=late.RUN or str(z['sha256'])!=late.HASH or int(z['choice'])!=12 or not np.array_equal(z['times'],tk) or not np.array_equal(z['scales'],scales):raise ValueError('invalid saved late physical world')
        Y=z['controls'].copy()
        if not np.array_equal(z['initial_coefficients'],a0) or not np.array_equal(z['nodes'],nodes) or int(z['denominator'])!=den:raise ValueError('different retained scale field')
    changes=np.flatnonzero(np.any(Y!=K,axis=(1,2,3)))
    if not len(changes) or changes[0]==0 or tk[changes[0]-1]<=end:raise ArithmeticError('the two physical changes are not disjoint')
    if b['trial'][12]['tube']['changed_cells']!=sum(1 for i,*_ in cells if i in changes or i+1 in changes):
        raise ArithmeticError('wrong set of continuously certified cells')
    return data,rec,a0,end,axes,cut,res,laws,Y,a,b


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    data,rec,a0,end,axes,cut,res,oldlaws,Y,prior,proof=restore(p)
    K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data;r=float(cap/10);unit=local.UNIT
    nx,ny=K.shape[1:3];site=old.parent.core.parent.points;Basis=old.parent.core.parent.geom.Basis
    def B(q,order):return Basis(q,nx,ny,order)
    def eval_field(net,t,b2,b1):
        if t>=end:return np.interp(t,nodes,scales)/old.UNIT*b1.jets(old.source_at(net,t,tk)/den)[:,1:3],None
        T,N,dN=early.raw(net,tk,den,scales,nodes,b2,t);tap=early.taper(t,end)
        T+=tap*np.tensordot(a0/early.UNIT,early.modes(N,dN,r),axes=1)
        return T,tap*local.columns(N,dN,r,axes,cut)
    def newT(T,C,a):return T+np.tensordot(a/unit,C,axes=1) if C is not None else T
    def white(T):return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    peak=np.vstack([np.asarray(prior['worst'][1])[:,1:],np.asarray(proof['actual']['12']['worst'])[:,1:]])
    q=np.unique(np.vstack([site((53,59),.347),site((47,53),.661),peak]),axis=0)
    b2=B(q,2);b1=B(q,1);T0,C0=eval_field(Y,0.,b2,b1)
    train=np.unique(np.r_[tk[::13],tk[-15:],1.,np.linspace(0.,end,5),(np.arange(43)+.693)/43])
    dirs=[];models=[];m=len(axes);weights=4096/res.astype(float)
    for center in (oldlaws[1],np.zeros(m,dtype=np.int64)):
        Tbase=newT(T0,C0,center);W=white(Tbase);X=W@Tbase;Xc=W@C0;rows=[];rhs=[]
        for t in train:
            T,C=eval_field(Y,t,b2,b1);Z=W@newT(T,C,center);ev,V=np.linalg.eigh(Z@Z.swapaxes(1,2));cols=W@C if C is not None else None
            for ii,sg in ((0,-1),(1,1)):
                f=sg*(ev[:,ii]-1);idx=np.argsort(-f)[:50];v=V[idx,:,ii];x=np.einsum('pi,pia->pa',v,X[idx])
                grad=-2*ev[idx,ii,None]*np.einsum('pa,pi,mpia->pm',x,v,Xc[:,idx])
                if cols is not None:
                    y=np.einsum('pi,pia->pa',v,Z[idx]);grad+=2*np.einsum('pa,pi,mpia->pm',y,v,cols[:,idx])
                g=sg*grad
                rows.extend(np.c_[g,-g,-np.ones(len(idx))]);rhs.extend(-f[idx]+g@(center/unit))
        rows.append(np.r_[weights,weights,0.]);rhs.append(1.)
        opt=linprog(np.r_[np.zeros(2*m),1.],A_ub=rows,b_ub=rhs,bounds=[(0.,float(s/4096)) for s in res]*2+[(0.,3.)],method='highs')
        if not opt.success:raise ArithmeticError(opt.message)
        proposed=np.trunc(unit*(opt.x[:m]-opt.x[m:2*m])).astype(np.int64)
        dirs.append(proposed);models.append(float(opt.fun))
    laws=list(oldlaws.copy())
    for v in dirs:
        for donor in (np.zeros(m,dtype=np.int64),oldlaws[1]):
            for frac in (1.,.5,.25):
                a=np.trunc(donor+frac*(v-donor)).astype(np.int64)
                if not any(np.array_equal(a,w) for w in laws):laws.append(a)
    laws=np.asarray(laws);base=int(prior['zero']);marks=local.marked_values(local.mark_normals(K,den,guards),axes,cut)
    donor=proof['trial'][12]['signs']['signed'];signs=[]
    for a in laws:
        if sum((F(abs(int(x))*4096,int(unit)*int(y)) for x,y in zip(a,res)),F(0))>1:raise ArithmeticError('combined normal reserves exceeded')
        signs.append(local.losses(marks,a,donor))
    valid=[all(10*x>3*y for _,x,y in sg) for sg in signs]
    D=dict(finished=False,early_run=EARLY_RUN,early_zip=EARLY_ZIP,late_run=LATE_RUN,late_zip=LATE_ZIP,late_choice=12,
           old_cap_choice=1,donor_zero=base,diameter=ep['D_rational'],radius=rec['radius'],signed=signs,image=proof['trial'][12]['image'],
           earlier_gap=float(tk[np.flatnonzero(np.any(Y!=K,axis=(1,2,3)))[0]-1]-end),models=models)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    qf=np.unique(np.vstack([q,site((79,83),.427),site((67,71),.748),site((59,61),.213),site((73,79),.419)]),axis=0)
    b2=B(qf,2);b1=B(qf,1);T0,C0=eval_field(K,0.,b2,b1);ws=[white(newT(T0,C0,a)) for a in laws]
    ts=np.unique(np.r_[tk,nodes,(tk[:-1]+tk[1:])/2,(np.arange(167)+.441)/167,(np.arange(139)+.681)/139,np.linspace(0.,end,8)])
    lo=np.full((2,len(laws)),np.inf);hi=-lo.copy();loc=np.zeros((2,len(laws),2,3))
    first=np.flatnonzero(np.any(Y!=K,axis=(1,2,3)))[0];start=tk[first-1]
    for i,t in enumerate(ts):
        T,C=eval_field(K,t,b2,b1);other=T if t<start else eval_field(Y,t,b2,b1)[0]
        for j,a in enumerate(laws):
            for v,T1 in enumerate((T,other)):
                J=ws[j]@newT(T1,C,a);m0,M=old.contraction.generalized(J);il=m0.argmin();iu=M.argmax()
                if m0[il]<lo[v,j]:lo[v,j]=m0[il];loc[v,j,0]=[t,*qf[il]]
                if M[iu]>hi[v,j]:hi[v,j]=M[iu];loc[v,j,1]=[t,*qf[iu]]
        if (i+1)%160==0:D.update(priced=i+1,lower=lo.tolist(),upper=hi.tolist());save()
    peaks=np.maximum(1-lo,hi-1)
    ok=[j for j in range(len(laws)) if j!=base and valid[j] and peaks[1,j]<peaks[1,base]-1.e-8 and peaks[1,j]<peaks[0,j]-1.e-8]
    pick=min(ok,key=lambda j:peaks[1,j],default=None)
    sh=(39,43);qh=site(sh,.519);b2h=B(qh,2);bh=B(qh,1);modes=old.wave.half_lattice(5)
    ht=np.unique(np.r_[tk[::13],1.,end/2,(np.arange(23)+.571)/23]);hist={}
    for v,j in sorted({(0,1),(1,base),(1,1),*([(1,pick)] if pick is not None else [])}):
        hh=[];net=Y if v else K
        for t in ht:
            T,C=eval_field(net,t,b2h,bh);J=newT(T,C,laws[j])
            h=old.wave.Section(J.reshape(*sh,2,3),qh,modes)
            if not hh:h0=h;ww=np.linalg.inv(np.linalg.cholesky(h.h.H))
            hh.append([float(t),float(old.wave.price(h,h0)[0]['unsmoothed']),float(np.log(np.linalg.eigvalsh(ww@h.h.H@ww.T)[-1])),float(h.h.area)])
        hist[str((v,j))]=hh
        print('joined true time pieces, sphere supports and complete marks',v,j,lo[v,j],hi[v,j],max(z[1] for z in hh),max(z[2] for z in hh),flush=True)
    np.savez_compressed(o/PAR,early_run=EARLY_RUN,late_run=LATE_RUN,denominator=den,physical_late_choice=12,chosen=-1 if pick is None else pick,
                        axes=axes,thresholds1024=cut,unit=unit,normal_laws=laws,old_cubic=a0,first_time=np.asarray(rec['collar_end']))
    D.update(finished=True,selected=pick,grid=[len(ts),len(qf)],peaks=peaks.tolist(),lower=lo.tolist(),upper=hi.tolist(),worst=loc.tolist(),intrinsic=hist);save()
    print('entire combined tube and independent held-initial comparisons',base,pick,D['grid'],peaks[:,[base,1]],flush=True)
    if pick is not None:print('combined signed controls and final bounds',laws[pick],signs[pick],D['image'],loc[1,pick],flush=True)


if __name__=='__main__':main()

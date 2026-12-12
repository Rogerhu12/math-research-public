"""Select odd normal supports by the actually available curvature at their Gauss caps."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import time
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import attained_odd_initial_support as early

old=early.old
RUN=48949314119
HASH='feb66d942183d7c7a414252a3914fd09925afbaab026a7c5b90de542ea01c6cb'
CHOICE=1
UNIT=1<<24
OUT='local_gauss_cap_curvature_reserves_and_the_true_initial_tensor_of_the_width_preserving_torus.json'
PAR='rational_odd_gauss_cap_axes_thresholds_and_physical_initial_world_controls.npz'


def compile_cover(K,den,ep,o,stop):
    cover=old.base.repair.cover;cover.DEN=den;cover.OUT=o;cover.prove(K,ep,[],stop,{},lambda:None)
    source=Path('c4reach.cpp').read_text()
    replacements={
        'bool affine_positive(const Net&p':'''long long gx,gy,gz,gn,gd;
bool outside_cap(const array<V,5>&u){
    V w=cross3(u[0],u[1]);I x=I(double(gx))*w[0]+I(double(gy))*w[1]+I(double(gz))*w[2];
    I g2=I(double(gx*gx+gy*gy+gz*gz)),c=I(double(gn))/I(double(gd));
    return sq(x).h<(g2*sq(c)*length_sq(w)).l;
}
bool affine_positive(const Net&p''',
        'if(positive(w)){fastpass++;return;}':'if(outside_cap(w)||positive(w)){fastpass++;return;}',
        'if(positive(a)){fvisit++;fastpass++;continue;}':'if(outside_cap(a)||positive(a)){fvisit++;fastpass++;continue;}',
        'int t;long long scaleq;':'ifstream capstream("active-gauss-cap.txt");if(!(capstream>>gx>>gy>>gz>>gn>>gd))return 43;int t;long long scaleq;',
        '        hier.clear();tiles.resize(n*m);':'        stat<<t<<" "<<scaleq<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<" 0 0 0 0 0 0 0\\n";stat.flush();continue;\n        hier.clear();tiles.resize(n*m);'}
    for a,b in replacements.items():
        if source.count(a)!=1:raise ValueError(('unknown directed verifier cut',a,source.count(a)))
        source=source.replace(a,b)
    Path('selective_focal.cpp').write_text(source)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','selective_focal.cpp','-o','c4reach'],check=True)


def columns(N,DN,r,axes,cut):
    out=[]
    for axis,ck in zip(axes,cut):
        e=axis/np.linalg.norm(axis);c=ck/1024;d=1-c;z=N@e;absz=abs(z);y=np.maximum(0.,(absz-c)/d);sg=np.sign(z)
        tang=e-z[:,None]*N
        lam=-sg*(4*c*y**3+3*d*y**4)/(4-d);second=sg*12*y**2/(d*(4-d))
        out.append(r*(lam[:,None,None]*DN+second[:,None,None]*(DN@tang[:,:,None])*tang[:,None,:]))
    return np.asarray(out)


def mark_normals(K,den,guards):
    cover=old.base.repair.cover;cover.DEN=den;alln=[]
    for g in guards:
        normals=[]
        for q in g['q']:
            u=cover.exact_jet(K[0],q,1,0);v=cover.exact_jet(K[0],q,0,1)
            z=np.cross(np.asarray(u,dtype=object),np.asarray(v,dtype=object));norm=early.qarb(z@z).sqrt()
            normals.append(np.array([early.qarb(y)/norm for y in z],dtype=object))
        alln.append((int(g['sign']),g['weights'],normals))
    return alln


def marked_values(groups,axes,cut):
    output=[]
    for sign,weights,normals in groups:
        mat=[]
        for n in normals:
            v=[]
            for a,k in zip(axes,cut):
                e=np.array([arb(int(i))/arb(int(a@a)).sqrt() for i in a],dtype=object)
                z=e@n;c=early.qarb(F(int(k),1024));d=1-c
                if abs(z)<c:v.append(np.array([arb(0)]*3));continue
                if not (z>c or z<-c):
                    # Whole formula on an interval meeting the cutoff, enlarged to include zero.
                    v.append(np.array([arb(0,1)]*3));continue
                sg=1 if z>c else -1;y=(abs(z)-c)/d
                h=sg*d*y**4/(4-d);fp=4*y**3/(4-d)
                v.append((h-z*fp)*n+fp*e)
            mat.append(v)
        output.append((sign,np.array(weights,dtype=np.int64),np.array(mat,dtype=object)))
    return output


def losses(markrows,x,donor):
    signs=[]
    for sign,w,M in markrows:
        den=int(w.sum());v=np.tensordot(np.array([early.qarb(F(int(a),UNIT)) for a in x],dtype=object),M,axes=(0,1))
        mean=np.array([sum((int(j)*q for j,q in zip(w,v[:,i])),arb(0))/den for i in range(3)])
        upper=sum((int(j)*sum((abs(t)**2 for t in q-mean),arb(0)) for j,q in zip(w,v)),arb(0))/den
        # The dimensionless loading is measured in units Dcap/10.
        if upper.upper()<=0:loss=F(0)
        else:loss=F(float(np.nextafter(float(upper.upper().sqrt().upper()),np.inf)))/10
        prev=next(F(a,b) for s,a,b in donor if s==sign);res=prev-loss
        signs.append([sign,res.numerator,res.denominator])
    return signs


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    K,tk,den,ep,R,cap,guards,cells,nodes,scales,data=early.stored.read(p);r=float(cap/10)
    donor=json.loads((p/early.OUT).read_text())
    if not donor['finished'] or donor['selected']!=CHOICE or donor['zip']!=early.HASH:raise ValueError('incorrect physical initial support')
    with np.load(p/early.PAR,allow_pickle=False) as z:
        if int(z['parent'])!=early.RUN or int(z['unit'])!=early.UNIT:raise ValueError('wrong initial coefficients')
        a0=z['coefficients'][CHOICE].copy();end=F(*map(int,z['first_time']))
    B=old.parent.core.parent.geom.Basis;site=old.parent.core.parent.points;nx,ny=K.shape[1:3]
    def basis(q,d):return B(q,nx,ny,d)
    def raw(t,b):return early.raw(K,tk,den,scales,nodes,b,t)
    def init(t,b):
        T,N,DN=raw(t,b)
        return T+early.taper(t,float(end))*np.tensordot(a0/early.UNIT,early.modes(N,DN,r),axes=1),N,DN
    q=np.unique(np.vstack([site((65,69),.217),site((41,47),.583),np.asarray(donor['worst'][CHOICE])[:,1:]]),axis=0)
    b=basis(q,2);T,N,DN=init(0.,b);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    Z=W@(np.interp(1.,nodes,scales)/old.UNIT*b.jets(K[-1].astype(float)/den)[:,1:3]);E=np.linalg.eigvalsh(Z@Z.swapaxes(1,2))
    centers=early.stored.distinct(q,E[:,1],4,[np.asarray(donor['worst'][CHOICE])[1,1:]])
    centers+=early.stored.distinct(q,-E[:,0],2,[np.asarray(donor['worst'][CHOICE])[0,1:]])
    _,n,_=init(0.,basis(np.asarray(centers),2));axes=[];cut=[]
    for normal in n:
        k=np.rint(32768*normal).astype(np.int64)
        for c in (986,1010):
            if not any(c==v and np.array_equal(k,z) for z,v in zip(axes,cut)):axes.append(k);cut.append(c)
    stop=int(os.environ['BOUR_SCIENCE_START'])+302*60
    compile_cover(K,den,ep,o,stop)
    frac=F(*donor['spacing']);delta=F(*donor['admissible_normal_radius_budget'])
    if len(K)<2 or cells[0][0]!=0 or F(float(tk[1]))*frac!=end:raise ArithmeticError('lost actual initial collar')
    d=frac.denominator;i=frac.numerator
    if int(np.max(abs(K[:2])))*d>=2**53:raise ArithmeticError('inexact focal endpoint')
    binary=o/'world-time-spline-sites.bin';stat=o/'continuous-new-full-step-slab-counts.txt'
    with binary.open('wb') as fp:
        (K[0].astype('<f8')/den).tofile(fp);(((d-i)*K[0]+i*K[1]).astype('<f8')/(d*den)).tofile(fp)
    # A cap's curvature reserve only has to cover normals in that cap or its antipode.
    # The conservative global reserve for the previous odd cubic is already in delta.
    budget=[];notes=[]
    try:
        for k,c in zip(axes,cut):
            Path('active-gauss-cap.txt').write_text(' '.join(map(str,[*k,c,1024])))
            success=0;rows=[]
            for units in (768,256,96,32,8,2):
                if time.time()>stop-90:break
                Rcap=cap*(1+delta+F(units,4096))
                ret=old.base.repair.run_cell(0,Rcap,int(min(scales[:2])),stat,stop)
                rows.append([units,ret])
                if ret[5]==0:success=units;break
            budget.append(success);notes.append(rows)
    finally:binary.unlink(missing_ok=True)
    D=dict(finished=False,source=RUN,sha256=HASH,choice=CHOICE,diameter=ep['D_rational'],radius=donor['radius'],image=donor['invariant_unmarked_diameter_witness'],
           previous_budget=donor['admissible_normal_radius_budget'],collar=donor['collar_end'],axes=np.asarray(axes).tolist(),thresholds=cut,budget4096=budget,certificates=notes)
    def save():(o/OUT).write_text(json.dumps(D))
    save();keep=np.flatnonzero(budget)
    if not len(keep):D.update(finished=True,selected=None);save();print('no stronger radius on tested Gauss caps',budget,flush=True);return
    axes=np.asarray(axes)[keep];cut=np.asarray(cut)[keep];budget=np.asarray(budget)[keep];D['retained']=keep.tolist()
    unitbudget=budget/4096.;CG=columns(N,DN,r,axes,cut);WX=W@T;Z0=W@CG
    rows=[];rhs=[]
    for t in np.unique(np.r_[tk[::11],tk[-14:],1.,np.linspace(0.,float(end),5),(np.arange(53)+.419)/53]):
        if t<float(end):
            V,N0,dN=init(t,b);moving=early.taper(t,float(end))*(W@columns(N0,dN,r,axes,cut))
        else:V=np.interp(t,nodes,scales)/old.UNIT*b.jets(old.source_at(K,t,tk)/den)[:,1:3];moving=None
        Z=W@V;ev,S=np.linalg.eigh(Z@Z.swapaxes(1,2))
        for ii,sign in ((0,-1),(1,1)):
            cost=sign*(ev[:,ii]-1);idx=np.argsort(-cost)[:60];v=S[idx,:,ii]
            g=-2*ev[idx,ii,None]*np.einsum('pa,pb,mpba->pm',np.einsum('pb,pba->pa',v,WX[idx]),v,Z0[:,idx])
            if moving is not None:g+=2*np.einsum('pa,pb,mpba->pm',np.einsum('pb,pba->pa',v,Z[idx]),v,moving[:,idx])
            rows.extend(np.c_[sign*g,-sign*g,-np.ones(len(idx))]);rhs.extend(-cost[idx])
    m=len(keep);rows.append(np.r_[1/unitbudget,1/unitbudget,0.]);rhs.append(1.)
    opt=linprog(np.r_[np.zeros(2*m),1.],A_ub=rows,b_ub=rhs,bounds=[(0.,float(s)) for s in unitbudget]*2+[(0.,3.)],method='highs')
    if not opt.success:raise ArithmeticError(opt.message)
    v=np.trunc(UNIT*(opt.x[:m]-opt.x[m:2*m])).astype(np.int64)
    laws=np.unique(np.array([np.zeros(m,dtype=np.int64),*(np.trunc(v/j).astype(np.int64) for j in (1,2,4,8,16))]),axis=0)
    zero=int(np.flatnonzero(~np.any(laws,axis=1))[0]);sg=marked_values(mark_normals(K,den,guards),axes,cut)
    signs=[]
    for a in laws:
        if sum((F(abs(int(x))*4096,UNIT*int(y)) for x,y in zip(a,budget)),F(0))>1:raise ArithmeticError('combined cap curvature resources exceeded')
        signs.append(losses(sg,a,donor['endpoints'][CHOICE]['signed']))
    np.savez_compressed(o/PAR,source=RUN,sha256=HASH,choice=CHOICE,axes=axes,thresholds1024=cut,reserves4096=budget,unit=UNIT,laws=laws,
                        old_cubic=a0,first_time=np.array(donor['collar_end'],dtype=np.int64))
    qf=np.unique(np.vstack([q,site((73,79),.419),site((59,61),.213),site((67,71),.748)]),axis=0);bf=basis(qf,2);b1=basis(qf,1)
    T,N,DN=init(0.,bf);C=columns(N,DN,r,axes,cut);wh=[]
    for a in laws:
        J=T+np.tensordot(a/UNIT,C,axes=1);wh.append(np.linalg.inv(np.linalg.cholesky(J@J.swapaxes(1,2))))
    ts=np.unique(np.r_[tk,nodes,(tk[:-1]+tk[1:])/2,(np.arange(155)+.529)/155,(np.arange(129)+.781)/129,np.linspace(0.,float(end),8)])
    lo=np.full(len(laws),np.inf);hi=-lo.copy();where=np.zeros((len(laws),2,3));oldprice=np.zeros(len(laws))
    for t in ts:
        if t<float(end):T,N,DN=init(t,bf);C=early.taper(t,float(end))*columns(N,DN,r,axes,cut)
        else:T=np.interp(t,nodes,scales)/old.UNIT*b1.jets(old.source_at(K,t,tk)/den)[:,1:3];C=None
        for j,a in enumerate(laws):
            J=T+np.tensordot(a/UNIT,C,axes=1) if C is not None else T
            m,M=old.contraction.generalized(wh[j]@J);l=m.argmin();u=M.argmax()
            if m[l]<lo[j]:lo[j]=m[l];where[j,0]=[t,*qf[l]]
            if M[u]>hi[j]:hi[j]=M[u];where[j,1]=[t,*qf[u]]
            if C is not None:
                om,oM=old.contraction.generalized(wh[j]@T);oldprice[j]=max(oldprice[j],1-om.min(),oM.max()-1)
            else:oldprice[j]=max(oldprice[j],1-m[l],M[u]-1)
    peak=np.maximum(1-lo,hi-1);ok=[j for j in range(len(laws)) if j!=zero and peak[j]<peak[zero]-1.e-8 and all(10*u>3*w for _,u,w in signs[j])]
    sel=min(ok,key=lambda j:peak[j],default=None)
    D.update(finished=True,selected=sel,zero=zero,grid=[len(ts),len(qf)],lower=lo.tolist(),upper=hi.tolist(),peaks=peak.tolist(),
             donor_against_new_targets=oldprice.tolist(),worst=where.tolist(),signs=signs,lp=float(opt.fun));save()
    print('separate directed curvature resources on the actual Gauss caps',keep,budget,flush=True)
    print('odd cap initial metric and complete world',zero,sel,D['grid'],lo,hi,oldprice,flush=True)
    if sel is not None:print('attained odd cap controls and two original weighted witnesses',laws[sel],signs[sel],where[sel],flush=True)


if __name__=='__main__':main()

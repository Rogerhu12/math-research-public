"""Change only the initial stationary interval of the period-return movie.
Every new direction acts on the true normal and is made area-neutral by
one scalar. Optimize the exact support-width formula on a spherical work
net and check a finer net. The directed continuation prices all directions.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from shoot_actual_periods_and_project_contact import Base,Bank
from gauss_support_on_two_period_return import Section,physical
from constant_area_parallel_repair import report
D0=2.65521983
def sphere(n):
    a=np.linspace(-1,1,n+1);x,y=np.meshgrid(a,a,indexing='ij')
    f=np.stack((np.ones(x.size),x.ravel(),y.ravel()),axis=1)
    # All functions and widths are even; positive faces cover both signs.
    z=np.vstack([np.roll(f,k,axis=1) for k in (0,1,2)])
    return z/np.linalg.norm(z,axis=1)[:,None]
def directions(ctrl):
    p=sphere(18);h=np.ptp(p@ctrl.T,axis=1);sel=[]
    for i in np.argsort(-h):
        if all(abs(p[i]@v)<.94 for v in sel):sel.append(p[i])
        if len(sel)==7:break
    for j in range(10):
        z=(j+.5)*.2-1;t=j*np.pi*(3-np.sqrt(5))
        sel.append(np.array([np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z]))
    return np.array(sel)
def packet(n,dn,axes):
    from released_world_and_full_metric import E
    values=[];points=[];tangent=[]
    for b in E:
        bn=n@b;h=(n*bn).sum(axis=1);values.append(h)
        if dn is not None:
            points.append(2*bn-h[:,None]*n)
            db=dn@b;tangent.append(2*(db-np.einsum('nsc,nc->ns',db,n)[:,:,None]*n[:,None])-h[:,None,None]*dn)
    for a in axes:
        k=n@a;v=a-k[:,None]*n
        for m in (4,6):
            h=k**m/m;df=k**(m-1);dd=(m-1)*k**(m-2)
            values.append(h)
            if dn is not None:
                points.append(h[:,None]*n+df[:,None]*v)
                tangent.append((h-k*df)[:,None,None]*dn+(dd[:,None]*(dn@a))[:,:,None]*v[:,None,:])
    return np.stack(values,axis=1),None if dn is None else np.stack(points,axis=1),None if dn is None else np.stack(tangent,axis=1)
def newsection(st,axes,neutral_from=None):
    a=object.__new__(Section);a.st=st;a.x,a.T,a.N,a.D,a.s=physical(st,np.array([0,0,0,0,0,.0114]))
    a.n=st.n;a.q=st.q;a.axes=axes
    h,z,b=packet(a.N,a.D,axes);G=a.T@a.T.transpose(0,2,1);rho=np.sqrt(np.linalg.det(G));invT=np.linalg.solve(G,a.T)
    # The constant support moves by N and has tangent increment dN.
    area_direction=np.einsum('n,nsc,nksc->k',rho[:a.n],invT[:a.n],b[:a.n],optimize=True)
    area_constant=np.einsum('n,nsc,nsc->',rho[:a.n],invT[:a.n],a.D[:a.n])
    neutral=area_direction/area_constant if neutral_from is None else neutral_from
    a.Z=z-a.N[:,None,:]*neutral[None,:,None]
    a.B=b-a.D[:,None,:,:]*neutral[None,:,None,None]
    a.proj=np.eye(len(neutral));a.area=rho[:a.n].mean()
    return a,neutral
def width(p,ctrl):
    y=[]
    for i in range(0,len(p),1000):y.extend(np.ptp(p[i:i+1000]@ctrl.T,axis=1))
    # Raw B-spline basis is a positive partition; the old all-direction
    # diameter upper bound is independent of this direction-specific hull.
    return np.minimum(2.63241983,y)+.0228
def mark(z,ctrls,wf):
    X,N,base_last=ctrls;h,Z,_=packet(N,np.zeros((len(N),2,3)),wf[0])
    Y0=X+np.einsum('nkc,k->nc',Z-N[:,None,:]*wf[1][None,:,None],z)
    result=[]
    for wt in wf[2]:
        ids=wt['labels'];w=np.array(wt['weights']);w=w/w.sum()
        a=Y0[ids];b=base_last[ids];a=a-w@a;b=b-w@b;c=(w[:,None]*a).T@b
        sv=np.linalg.svd(c,compute_uv=False);sg=wt['sign']*np.linalg.slogdet(c)[0]
        v=w@(a*a+b*b).sum(axis=1)-2*(sv[0]+sv[1]+sg*sv[2])
        result.append(np.sqrt(max(0.,v)))
    return result
def main():
    import json
    from scipy.linalg import expm
    from released_world_and_full_metric import E
    from constant_area_parallel_repair import frame
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);m=Base(p)
    old=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    sh=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    src=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    cb=src['controls'][0].reshape(-1,3).astype(float)/int(src['denominator']);ctrl=cb[ConvexHull(cb).vertices]
    axes=directions(ctrl);dirs=sphere(30);wc=width(dirs,ctrl)
    sets=np.unique(sh['feet'][::4].reshape(-1,2),axis=0)
    b=Bank(m,(27,33),.429,sets,float(old['common_scalar']),old['tensor'])
    s,project=newsection(b.at(0),axes);W=2*(packet(dirs,None,axes)[0]-project)
    n=len(project);L=6;zero=np.zeros(n);x=zero.copy();h0=s.evaluate(x)[0]
    measures=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    ids=np.asarray(measures['exact_material_labels'])
    t=m.f.at(0,ids);end=m.f.at(1,ids);no=-frame(t)[0];endN=-frame(end)[0]
    last=sh['controls'][-1];scale=sh['area_scales'][-1]
    marked=(t[:,0]+.0114*no,no,scale*(end[:,0]+last[5]*endN)@expm(np.tensordot(last[:5],E,axes=1)).T)
    weight=(axes,project,measures['signed_measures'])
    print('original-two-signed',mark(x,marked,weight),flush=True)
    def evaluate(x,der):
        d=float((wc+W@x).max());allz=[];rows=[];rhs=[];tags=[]
        for a in (.25,.5,.75,1.):
            z=s.evaluate(a*x,der);allz.append([max(abs(z[0]-h0)),*z[2]])
            if der:
                Y=np.r_[z[3],z[0]-h0,h0-z[0]]
                J=a*np.vstack((z[4],z[1],-z[1]));tg=np.r_[z[5],np.full(4,3)]
                rows.extend(J);rhs.extend(Y);tags.extend(tg)
        return d,np.max(allz,axis=0),np.asarray(rows),np.asarray(rhs),np.asarray(tags,int)
    hist=[];target=2.615
    def cost(d,z):return d+4*max(0.,z[2:].max()*d/D0-.998)+8*z[0]+.015*z[1]
    for k in range(16):
        d,z,J,Y,tg=evaluate(x,True);nt=4
        extra=np.zeros((len(Y),nt));extra[tg==0,1]=-1
        extra[(tg==1)|(tg==2),2]=-1;extra[tg==3,3]=-1
        vals=wc+W@x;active=np.where(vals>vals.max()-.075)[0]
        e2=np.zeros((len(active),nt));e2[:,0]=-1
        M=np.vstack((np.column_stack((J,extra)),np.column_stack((W[active],e2))))
        rhs=np.r_[-Y,-vals[active]]
        # A fixed radius window used in the phase-I linear model; every
        # accepted point is rechecked at its *own* computed diameter.
        M=np.vstack((M,np.r_[np.zeros(n),0.,0.,1.,0.]))
        rhs=np.r_[rhs,max(1.002*D0/target,z[2:].max()+.0001)]
        bounds=[(max(-.012,-.075-q),min(.012,.075-q)) for q in x]+[(2.4,None),(0,None),(.99,None),(0,None)]
        res=linprog(np.r_[np.zeros(n),1.,.015,.22,8.],A_ub=M,b_ub=rhs,bounds=bounds,method='highs')
        if not res.success:hist.append([k,res.message]);break
        yes=False
        for t in (1.,.5,.25,.125,.0625):
            xx=np.rint((x+t*res.x[:n])*2**36)/2**36
            dd,zz,*_=evaluate(xx,False);mm=min(mark(xx,marked,weight))/dd
            if mm>.3015 and cost(dd,zz)<cost(d,z)-1e-6:
                x=xx;yes=True;break
        hist.append([k,yes,t,dd,*zz,mm])
        if not yes:break
    dense=sphere(78);b=Bank(m,(47,59),.713,sets,float(old['common_scalar']),old['tensor'])
    sk,alpha=newsection(b.at(0.),axes);field=packet(dense,None,axes)[0]
    nominal=width(dense,ctrl)+2*(field-alpha)@x;dnew=nominal.max();pred=[]
    for t in np.linspace(0,1,19):
        z=sk.evaluate((1-3*t*t+2*t**3)*x);pred.append([*z[0]-h0,*z[2],z[9]])
    data=np.array(pred);costA=mark(x,marked,(axes,alpha,measures['signed_measures']))
    gs=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    late=np.max(gs['held_metrics'][gs['held']>1/16,1,3:5],axis=0)*dnew/D0
    z=dict(steps=hist,controls=n,active=int(np.count_nonzero(x)),sampled_new_D_upper=float(dnew),
        plain_raw_hull_max=float(width(dense,ctrl).max()),required_new_radius=dnew/10,
        early_focal_ball_at_new_D=(data[:,3:5].max(axis=0)*dnew/D0).tolist(),
        unchanged_later_focal_ball_at_new_D=late.tolist(),early_H_errors=abs(data[:,:2]).max(axis=0).tolist(),
        early_full_tensor=data[:,2].max(),area_integration_error=max(abs(data[:,5])),
        sampled_signed_over_new_D=(np.array(costA)/dnew).tolist(),most_diametral_direction=dense[nominal.argmax()].tolist())
    np.savez_compressed(o/'new_initial_gauss_width_controls_for_the_area_neutral_period_torus.npz',controls=x,axes=axes,
        work_area_coeff=project,held_area_coeff=alpha,held_width_directions=dense[::13],width=nominal[::13],early=pred)
    report(o,'new-initial-hull-width-period-and-contact-response.json',z)
    print('active-initial-width-and-rolling-response',z,flush=True)
if __name__=='__main__':main()

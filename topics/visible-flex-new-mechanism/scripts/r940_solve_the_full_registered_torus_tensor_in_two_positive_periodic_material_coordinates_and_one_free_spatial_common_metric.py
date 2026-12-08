"""Register a saved complete physical torus against one free SPD tensor.
The two material coordinates and all three components of the common metric
are spatial fields. Both Loewner inequalities keep their full 2 by 2 cones.
"""
import json
import numpy as np
import scipy.sparse as sp
from scipy.spatial.distance import pdist
import clarabel
import r940_continue_the_actual_period_corrected_torus_under_positive_full_density_pressure_and_certified_degree_one_material_charts as post

import r940_differentiate_the_same_torus_tensor_in_the_complete_world_field_both_material_coordinates_and_the_free_common_metric as joint

chart = post.chart
NT, NX, NY = 9, 12, 6
SITES = NX*NY
NM = 2*NT*SITES
TOTAL = NM + 3*SITES + 1
Q = chart.Q
TIME = np.linspace(0., .7, NT)
I = np.eye(2)

def symmetric(x):
    return np.stack((x[...,0], x[...,1], x[...,1], x[...,2]),axis=-1).reshape(x.shape[:-1]+(2,2))

def cubic(t, n):
    f = np.floor(t*n).astype(int)
    w = t*n-f
    a = np.stack(((1-w)**3, 3*w**3-6*w*w+4, -3*w**3+3*w*w+3*w+1, w**3),axis=-1)/6
    b = n*np.stack((-3*(1-w)**2,9*w*w-12*w,-9*w*w+6*w+3,3*w*w),axis=-1)/6
    d = n*n*np.stack((1-w,3*w-2,1-3*w,w),axis=-1)
    return (f[:,None]+np.arange(-1,3))%n,a,b,d

class Basis:
    def __init__(self,x):
        ix,a,ax,axx = cubic(x[:,0],NX)
        iy,b,by,byy = cubic(x[:,1],NY)
        def cross(q,r):
            return (q[:,:,None]*r[:,None,:]).reshape(len(x),16)
        self.ids = (ix[:,:,None]*NY+iy[:,None,:]).reshape(len(x),16)
        self.v = cross(a,b)
        self.d = np.stack((cross(ax,b),cross(a,by)),axis=1)
        self.dd = np.stack((cross(axx,b),cross(ax,by),cross(a,byy)),axis=1)
    def field(self,c):
        z = c.reshape(SITES,-1)[self.ids]
        return np.einsum('pi,pij->pj',self.v,z),np.einsum('pai,pij->paj',self.d,z)
    def calc_second(self,c):
        return np.einsum('pai,pij->paj',self.dd,c.reshape(SITES,-1)[self.ids])

def clock(h):
    x = max(0.,min(1.,h/.7))*(NT-1)
    j = min(int(x),NT-2)
    s = x-j
    a = s**3*(10+s*(-15+6*s))
    return j,np.array([1-a,a])

def at(c,h):
    j,a = clock(h)
    return a[0]*c[j]+a[1]*c[j+1]

class World:
    def __init__(self):
        read=post.phys.read
        book=read('repaired-whole-torus-after-strict-localized-world-fields.npz')
        base=read('whole-torus-coupled-period-pressure-and-rolling-update.npz')
        last=read('enriched-world-torus-after-coupled-intrinsic-power-and-bispectrum-targets.npz')
        if not np.array_equal(last['parent_world'],base['controls']):
            raise ArithmeticError('physical parent mismatch')
        self.shape=post.PhysicalScene(chart.Current(book,base),last['time_knots'],last['controls'],last['sites'],last['widths'])
        self.ci=last['exact_chart_integer']/int(last['chart_unit'])
        self.shift=last['chart_translations']
        from scipy.spatial import ConvexHull
        initial=last['six'][0,:,:,0,:].reshape(-1,3)
        self.sampled_D0=float(np.max(pdist(initial[ConvexHull(initial).vertices])))
        self.identity=bool(np.max(abs(self.ci))==0 and np.max(abs(self.shift))==0)
    def six(self,h,x):
        if self.identity:
            return self.shape.six(h,x%1)
        return chart.resix(self.shape,h,chart.blend(self.ci,h),x+chart.blend(self.shift,h))[0]

class Layout:
    def __init__(self,world,hs,x):
        self.world=world
        self.hs=np.asarray(hs)
        self.x=x
        self.bs=Basis(x)
        total=np.zeros((len(x),2,2))
        for h in TIME:
            T=world.six(h,x)[:,1:3]
            total+=T@T.swapaxes(-1,-2)
        # Fixed smooth coordinates for the target, independent of all unknowns.
        self.frame=np.linalg.cholesky(total/len(TIME))
        self.inverse=np.linalg.inv(self.frame)

    def transform(self,h,material,all_six=False):
        c=at(material,h)
        z,J=self.bs.field(c)
        D=J+I
        W=self.world.six(h,self.x+z)
        T=D@W[:,1:3]
        if not all_six:return T,W,D
        jet=[W[:,0],T[:,0],T[:,1]]
        d2=self.bs.calc_second(c)
        for ij,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            a,b=D[:,i,0],D[:,i,1]
            f,g=D[:,j,0],D[:,j,1]
            jet.append((a*f)[:,None]*W[:,3]+(a*g+b*f)[:,None]*W[:,4]+(b*g)[:,None]*W[:,5]+np.einsum('pj,pjk->pk',d2[:,ij],W[:,1:3]))
        return np.stack(jet,axis=1)

    def evaluate(self,material,metric,keep=False):
        H=I+symmetric(self.bs.field(metric)[0])
        LH=np.linalg.inv(np.linalg.cholesky(H))
        r=[];cstore=[];ge=[]
        for h in self.hs:
            T,W,D=self.transform(h,material)
            Z=self.inverse@T
            C=Z@Z.swapaxes(1,2)
            A=LH@C@LH.swapaxes(1,2)
            ev=np.linalg.eigvalsh(A)
            r.append(np.log(ev))
            ge.append(C)
            if keep:cstore.append((W,D,T,C))
        e=np.array(r);peak=float(np.max(abs(e)))
        return dict(peak=peak,worst_stretch=float(np.expm1(peak)),rms=float(np.sqrt(np.mean(e**2))),
                    min_eigen=float(np.exp(e.min())),max_eigen=float(np.exp(e.max())),
                    pair=chart.two_time(np.array(ge))), e,cstore,H

def directions(layout,phase,ids,raw):
    # For a site coefficient in material component k the pulled-back tangent
    # derivative equals grad B times W_k plus B times the Hessian along k.
    W,D,T,_=raw[phase]
    W,D,T,inv=W[ids],D[ids],T[ids],layout.inverse[ids]
    b=layout.bs.v[ids]
    bd=layout.bs.d[ids]
    z=inv@T
    columns=[]
    for k,pairs in ((0,(3,4)),(1,(4,5))):
        WA=D@W[:,list(pairs)]
        dT=bd.transpose(0,2,1)[:,:,:,None]*W[:,None,None,k+1,:]+b[:,:,None,None]*WA[:,None,:,:]
        dt=inv[:,None,:,:]@dT
        half=dt@z[:,None,:,:].swapaxes(-1,-2)
        columns.append(half+half.swapaxes(-1,-2))
    return np.stack(columns,axis=2)  # points,16,2,2,2

def convert(A):
    return np.stack((A[...,0,0]+A[...,1,1],A[...,0,0]-A[...,1,1],2*A[...,0,1]),axis=-1)

def active_rows(e,nx,ny):
    r=np.max(abs(e),axis=-1)
    seeds=set()
    for i,row in enumerate(r):
        for j in np.argsort(row)[-12:]:
            seeds.add((i,int(j)))
        im=row.reshape(nx,ny)
        for a in range(0,nx,12):
            for b in range(0,ny,8):
                patch=im[a:a+12,b:b+8]
                p,q=np.unravel_index(np.argmax(patch),patch.shape)
                seeds.add((i,int((p+a)*ny+b+q)))
    for site in np.argsort(r.max(axis=0))[-95:]:
        for i in np.argsort(r[:,site])[-3:]:
            seeds.add((int(i),int(site)))
    return sorted(seeds)

DM=np.array([.009,.019])
DH=.055
TEMPLATE=convert(symmetric(np.eye(3)))
def cone_direction(layout,material,metric,tau,keep,other=(),trust=1.,coupled=None):
    nvar=TOTAL+(0 if coupled is None else coupled.size)
    eraw,raw,H,nx,ny=keep
    rows=[];cols=[];vals=[];rhs=[];cones=[];dual_meta=[]
    def insert(index,A,start):
        # A[n,k,3] contains columns of the PSD slack. Clarabel uses Ax+s=b.
        rr=start+3*np.arange(len(index))[:,None,None]+np.arange(3)[None,None,:]
        rows.append(np.broadcast_to(rr,A.shape).ravel());cols.append(np.broadcast_to(index[:,:,None],A.shape).ravel())
        vals.append(-A.ravel())
    for lay,ee,rr,hh,seeds in [(layout,eraw,raw,H,active_rows(eraw,nx,ny)),*other]:
        pairs=np.array(seeds)
        for t in np.unique(pairs[:,0]):
            ids=pairs[pairs[:,0]==t,1]
            sites=lay.bs.ids[ids];bv=lay.bs.v[ids]
            knot,alpha=clock(lay.hs[t])
            mid=2*sites[:,:,None]+np.arange(2)
            mi=np.concatenate([((knot+j)*SITES*2+mid).reshape(len(ids),32) for j in range(2)],axis=1)
            hi=NM+3*sites[:,:,None]+np.arange(3)
            dc=convert(directions(lay,t,ids,rr))*DM[None,None,:,None]
            dc=dc.reshape(len(ids),32,3)
            dh=(DH*bv[:,:,None,None]*TEMPLATE[None,None,:,:]).reshape(len(ids),48,3)
            C=rr[t][3][ids];HP=hh[ids]
            nominal=float(np.exp(tau))
            for upper in (True,False):
                base=nominal*HP-C if upper else nominal*C-HP
                # d tau uses the full current H or C. Both cones include
                # the independently variable target and coordinate columns.
                dt=convert(nominal*(HP if upper else C))
                zm=(-1 if upper else nominal)*dc
                zh=(nominal if upper else -1)*dh
                block=np.concatenate([alpha[0]*zm,alpha[1]*zm,zh,dt[:,None,:]],axis=1)
                index=np.column_stack((mi,hi.reshape(len(ids),48),np.full(len(ids),TOTAL-1)))
                if coupled is not None:
                    indices,wc=coupled.columns(lay,t,ids,rr,material)
                    index=np.concatenate((index,TOTAL+indices),axis=1)
                    block=np.concatenate((block,(-1 if upper else nominal)*wc),axis=1)
                if coupled is not None:dual_meta.append((lay,t,ids,upper,len(rhs)))
                insert(index,block,len(rhs));rhs.extend(convert(base).ravel())
                cones.extend(clarabel.SecondOrderConeT(3) for _ in ids)
    A=sp.coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(len(rhs),nvar)).tocsc()
    eye=sp.eye(nvar,format='csc')
    bound=np.r_[np.full(TOTAL-1,trust),.12*trust];lower=bound.copy();lower[-1]=min(tau,.24*trust)
    if coupled is not None:
        ag,bg,btop,bbottom=coupled.inequalities()
        A=sp.vstack((A,sp.hstack((sp.csr_matrix((len(bg),TOTAL)),ag))),format='csc')
        rhs=np.r_[rhs,bg]
        cones.append(clarabel.NonnegativeConeT(len(bg)))
        bound=np.r_[bound,btop];lower=np.r_[lower,bbottom]
    A=sp.vstack((A,eye,-eye),format='csc')
    bound=np.r_[rhs,bound,lower];cones.append(clarabel.NonnegativeConeT(2*nvar))
    settings=clarabel.DefaultSettings();settings.max_iter=120;settings.max_threads=1;settings.verbose=False
    penalty=np.r_[np.full(NM,.00007),np.full(3*SITES,.00006),.002]
    linear=np.r_[np.zeros(TOTAL-1),1.]
    if coupled is not None:
        penalty=np.r_[penalty,coupled.penalty]
        linear=np.r_[linear,coupled.linear]
    Qp=sp.diags(penalty,format='csc')
    sol=clarabel.DefaultSolver(Qp,linear,A,bound,cones,settings).solve()
    status=str(sol.status)
    if status not in ('Solved','AlmostSolved'):
        raise ArithmeticError('registered PSD direction '+status)
    z=np.asarray(sol.x)
    if coupled is not None:coupled.dual_response(dual_meta,np.asarray(sol.z),tau,material)
    result=(z[:NM].reshape(NT,NX,NY,2)*DM,z[NM:TOTAL-1].reshape(NX,NY,3)*DH,
            float(z[TOTAL-1]),dict(status=status,cones=len(cones)-1,iterations=sol.iterations))
    return result if coupled is None else (*result,z[TOTAL:])

def positive_metric(q):
    # Cardinal weights are nonnegative, hence the global matrix lower bound
    # is the minimum eigenvalue of I+q at all control sites.
    a=np.rint(q*Q).astype(np.int64).reshape(-1,3).tolist()
    lower=1.
    for u,b,v in a:
        u+=Q;v+=Q
        determinant=u*v-b*b
        if u<=0 or v<=0 or determinant<=0:
            return 0.
        lower=min(lower,determinant/((u+v)*Q))
    return lower

def mark(world,v):
    x=chart.grid(16,4);b=Basis(x);d=[]
    for h in (0.,.7):
        z=b.field(at(v,h))[0];d.append(pdist(world.six(h,x+z)[:,0]))
    k=int(np.argmax(abs(d[0]-d[1])))
    return float(abs(d[0][k]-d[1][k])/2),int(k)

def held_rows(e,n=55):
    r=np.max(abs(e),axis=-1);ids=np.argpartition(r.ravel(),-n)[-n:]
    a,b=np.unravel_index(ids,r.shape)
    return list(zip(a.tolist(),b.tolist()))

def fdcheck(lay,v,q):
    g,e,raw,H=lay.evaluate(v,q,True)
    t=len(lay.hs)//3;ids=np.array([1,9,44,123])
    k,a=clock(lay.hs[t]);rng=np.random.default_rng(227)
    dz=rng.normal(size=v.shape)*DM*.11
    vloc=at(dz,lay.hs[t]).reshape(SITES,2)[lay.bs.ids[ids]]
    pred=np.einsum('pmkab,pmk->pab',directions(lay,t,ids,raw),vloc)
    # Work at nonzero material maps to test transport as well as D map.
    ans=[]
    for h in (.001,.0003,.0001):
        delt=[]
        for sign in (-1,1):
            z=lay.transform(lay.hs[t],v+sign*h*dz)[0][ids];t0=lay.inverse[ids]@z
            delt.append(t0@t0.swapaxes(-1,-2))
        ans.append([h,float(np.max(abs((delt[1]-delt[0])/(2*h)-pred)))])
    if ans[-1][1]>3e-7:raise ArithmeticError('transport derivative '+str(ans))
    return ans

def main():
    world=World()
    joint_fd=joint.check_on_physical_scene(world,Basis,post.world,chart.grid)
    train=Layout(world,np.linspace(0.,.7,25),chart.grid(60,24))
    held=Layout(world,np.linspace(0.,.7,37),(chart.grid(83,31)+[.173/83,.213/31])%1)
    v=np.zeros((NT,NX,NY,2));q=np.zeros((NX,NY,3))
    rng=np.random.default_rng(25)
    fd=fdcheck(train,rng.normal(size=v.shape)*.00023,q)
    base,_,_,_=held.evaluate(v,q)
    best=base;history=[];steps=[];mark0,_=mark(world,v)
    print('INITIAL',base,'transport checks',fd,flush=True)
    for it in range(7):
        trainval,tr,raw,H=train.evaluate(v,q,True)
        hv,he,hr,HH=held.evaluate(v,q,True)
        other=[(held,he,hr,HH,held_rows(he,110))]
        dv,dq,dg,detail=cone_direction(train,v,q,max(hv['peak'],trainval['peak']), (tr,raw,H,60,24),other)
        record=dict(step=it,predicted=dg,solver=detail,attempts=[],accepted=0.)
        for scale in (1.,.55,.3,.16,.08,.035,.012):
            w=np.rint(Q*(v+scale*dv)).astype(np.int64)
            det=chart.integral_det(w)
            q1=np.rint(Q*(q+scale*dq))/Q
            eig=positive_metric(q1)
            if det<=0 or eig<=0:
                record['attempts'].append(dict(scale=scale,det=int(det),metric_floor=eig));continue
            v1=w/Q
            mv,mk=mark(world,v1)
            if mv<.3*world.sampled_D0:
                record['attempts'].append(dict(scale=scale,mark=mv));continue
            # Positive determinant on every spatial cell and every time slab,
            # and degree one, give a global torus diffeomorphism at each phase.
            cand,_,_,_=held.evaluate(v1,q1)
            record['attempts'].append(dict(scale=scale,peak=cand['peak'],det=int(det),metric_floor=eig,mark=mv))
            if cand['peak']<best['peak']-2e-6:
                v,q,best=v1,q1,cand
                record['accepted']=scale;history.append(np.r_[v.ravel(),q.ravel()]);break
        steps.append(record)
        print('STEP',it,record,'actual',best,flush=True)
        if not record['accepted']:break
    fine=Layout(world,np.linspace(0.,.7,81),(chart.grid(113,47)+[.313/113,.411/47])%1)
    fine_initial,_,_,_=fine.evaluate(np.zeros_like(v),np.zeros_like(q))
    fine_last,_,_,_=fine.evaluate(v,q)
    x=chart.grid(96,32);out=Layout(world,np.linspace(0.,.7,57),x)
    six=np.array([out.transform(h,v,True).reshape(96,32,6,3) for h in out.hs])
    mid=I+symmetric(out.bs.field(q)[0]);g=out.frame@mid@out.frame.swapaxes(-1,-2)
    m,k=mark(world,v);integer=np.rint(v*Q).astype(np.int64)
    summary=dict(fd=fd,joint_world_material_and_target_fd=joint_fd,reference_times=TIME.tolist(),initial_held=base,final_held=best,
        fine_initial=fine_initial,fine_final=fine_last,initial_sampled_mark=mark0,initial_physical_diameter_sample=world.sampled_D0,
        final_sampled_mark=m,pair_index=k,degree_one_det_numerator=int(chart.integral_det(integer)),
        degree_one_det_denominator=Q**2,common_tensor_coefficient_eigen_lower=positive_metric(q),
        accepted=len(history),identity_inherited=world.identity)
    np.savez_compressed('whole-torus-and-one-common-physical-spd-metric-after-free-material-cones.npz',
        six=six,phase=out.hs,grid=x,common_metric=g.reshape(96,32,2,2),material=integer,common_coeff=np.rint(q*Q).astype(np.int64),unit=Q,
        history=np.asarray(history),reference_times=TIME)
    with open('actual-full-torus-gram-and-positive-material-cones.json','w') as fp:
        json.dump(dict(summary=summary,steps=steps),fp)
    print('RESULT '+json.dumps(summary,separators=(',',':')))
if __name__=='__main__':main()

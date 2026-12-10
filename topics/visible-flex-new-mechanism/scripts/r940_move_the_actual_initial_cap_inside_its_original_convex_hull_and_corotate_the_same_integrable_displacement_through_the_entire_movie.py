"""Release the comparison metric through a physical initial cap of provably nonincreased diameter."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import (
    Canon,Added,ETA,TAU,R,raw,normalized,prices)
from r940_match_the_actual_circumference_and_material_speed_of_every_soft_cap_latitude_in_the_changed_full_waist_movie import Initial
from r940_release_the_entire_positive_terminal_waist_curvature_radius_at_fixed_width_perimeter_and_two_true_macro_marks import NewRim,Ellipses,shape
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import price

NR=7
NU=12
NK=7
NM=NR*NU
def scalar_basis(y,u):
    n=NR+6;knots=np.r_[np.zeros(6),np.linspace(0.,1.,n-4)[1:-1],np.ones(6)]
    sp=BSpline(knots,np.eye(n)[:,3:-3],5,axis=0)
    width=ETA-.006;v=np.clip((y-.006)/width,0.,1.);on=(y>.006)&(y<ETA)
    Y=[sp(v,nu=i)*on[:,None]/width**i for i in range(3)]
    b=BSpline.basis_element(np.arange(7),extrapolate=False);d=(u[:,None]*NU/TAU-np.arange(NU)+NU/2)%NU-NU/2
    U=[np.nan_to_num(b(d+3,nu=i),nan=0.)*(NU/TAU)**i for i in range(3)]
    return [np.einsum('yi,uj->yuij',Y[i],U[j]).reshape(len(y)*len(u),NM) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

def anchors(W):
    yy,uu=np.meshgrid(ETA*np.linspace(.14,.86,NR),TAU*np.arange(NU)/NU,indexing='ij')
    y=yy.ravel();u=uu.ravel();ans=[]
    for dy,du in ((-.17,0.),(.17,0.),(0.,-.57),(0.,.57),(.15,1.05),(-.15,-1.05),(0.,np.pi)):
        A=W.world(np.clip(y+dy,.001,ETA),u+du)[0]
        ans.append(A[:,0])
    return np.stack(ans,axis=1)

def axrot(t,rule):
    axis,angle=rule
    return Rotation.from_rotvec(t*float(angle)*np.asarray(axis)/np.linalg.norm(axis)).as_matrix()

class Worlds:
    def __init__(self,W,rim,table,fields,points,angles):
        self.P=Canon(W,rim,table,points,angles);self.P.disp=fields;self.xy=self.P.Y.ravel();self.uu=self.P.U.ravel()
        self.S=scalar_basis(self.P.y,self.P.u);self.a=self.P.base.reshape(-1,6,3)
        self.anchor=anchors(W);self.cache={};self.c=np.zeros((NM,NK));self.du=self.a*0.
        self.rule=([0.,0.,1.],0.)
    def set(self,c,rule):
        self.rule=rule;self.c=c
        B=np.stack([s@c.sum(axis=1) for s in self.S],axis=1)
        q=np.einsum('mj,mjk->mk',c,self.anchor);Z=np.stack([s@q for s in self.S],axis=1)
        a=self.a;z0=a[:,0]
        Z-=B[:,:,None]*z0[:,None,:];Z[:,1:]-=B[:,0,None,None]*a[:,1:]
        Z[:,3]-=2*B[:,1,None]*a[:,1];Z[:,4]-=B[:,1,None]*a[:,2]+B[:,2,None]*a[:,1]
        Z[:,5]-=2*B[:,2,None]*a[:,2];self.du=Z
        self.initial=normalized(self.P.w,a+Z)
        tt=(a+Z)[:,1:3];self.iv=np.linalg.inv(np.linalg.cholesky(tt@tt.swapaxes(-1,-2)))
    def physical(self,t):
        if t not in self.cache:self.cache[t]=raw(self.P.w,self.P.physical(t)[0])
        return self.cache[t]+self.du@axrot(t,self.rule).T
    def field(self,t):
        x=self.physical(t);T=x[:,1:3];lt=self.iv@T;gram,B=np.linalg.eigh(lt@lt.swapaxes(-1,-2))
        n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        li=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        b=np.einsum('nja,na->nj',x[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
        k,V=np.linalg.eigh(li@b@li.swapaxes(-1,-2))
        return x,gram,B,n,li,k,V
    def assess(self,t,feet):
        x,g,_,n,_,k,_=self.field(t);e=np.max(abs(g-1),axis=1);z=R*np.max(abs(k),axis=1)
        a=e.argmax();b=z.argmax()
        val=dict(t=float(t),gram=float(e[a]),focal=float(z[b]),gram_hot=[self.xy[a],self.uu[a]],
                 focal_hot=[self.xy[b],self.uu[b]],mirror=float(np.min(x[:,0,2]-R*abs(n[:,2]))))
        if feet:
            out=price(np.stack((self.initial,normalized(self.P.w,x))),R,True)[0]
            val.update(ordinary=float(max(v[0] for v in out['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in out['held_ordinary_and_opposite'])))
        return val
    def dp(self,idx):
        return self.S[0][idx,:,None,None]*(self.anchor[None]-self.a[idx,None,None,0])
    def dq(self,idx,v):
        a=self.a[idx];Sv=self.S[1][idx]*v[:,0,None]+self.S[2][idx]*v[:,1,None]
        av=np.einsum('ni,nic->nc',v,a[:,1:3])
        return Sv[:,:,None,None]*(self.anchor[None]-a[:,None,None,0])-self.S[0][idx,:,None,None]*av[:,None,None,:]

    def d2q(self,idx,v):
        z=self.a[idx]
        sq=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
        sv=np.einsum('ni,nim->nm',v,np.stack([self.S[j][idx] for j in (1,2)],axis=1))
        h=np.einsum('ni,nim->nm',sq,np.stack([self.S[j][idx] for j in (3,4,5)],axis=1))
        zv=np.einsum('ni,nij->nj',v,z[:,1:3]);zz=np.einsum('ni,nij->nj',sq,z[:,3:])
        return h[:,:,None,None]*(self.anchor[None]-z[:,None,None,0])-2*sv[:,:,None,None]*zv[:,None,None,:]-self.S[0][idx,:,None,None]*zz[:,None,None,:]

def contract(v,z):
    return np.einsum('nimc,nc->nim',v,z).reshape(len(z),-1)

def direction(B,ts,eps,trust):
    m=NM*NK;cs=[];rhs=[];base=B.a+B.du
    def add(matrix,offset,e,k):
        cs.append(np.c_[-matrix,np.full(len(matrix),-e),np.full(len(matrix),-k)])
        rhs.extend(offset)
    for t in ts:
        x,g,Q,n,il,k,V=B.field(float(t));rot=axrot(t,B.rule)
        pk=np.max(abs(g-1),axis=1);f=R*np.max(abs(k),axis=1)
        ids=np.unique(np.r_[np.argsort(pk)[-24:],np.argsort(f)[-30:],np.arange(0,len(f),max(1,len(f)//27))])
        ids=ids[(B.xy[ids]>.002)&(B.xy[ids]<ETA-.001)]
        for j in range(4):
            qt=Q[ids,:,(j%2)] if j<2 else (Q[ids,:,0]+(1 if j==2 else -1)*Q[ids,:,1])/np.sqrt(2.)
            v=(B.iv[ids].swapaxes(-1,-2)@qt[:,:,None])[:,:,0]
            a=np.einsum('ni,nij->nj',v,base[ids,1:3]);b=np.einsum('ni,nij->nj',v,x[ids,1:3])
            w=B.dq(ids,v);h=np.sum(a*a,axis=1);diff=np.sum(b*b,axis=1)-h
            d0=2*contract(w,a);dd=2*contract(w,b@rot-a)
            for sign in (-1.,1.):add(eps*d0+sign*dd,eps*h+sign*diff,1.,0.)
        for j in (0,1):
            v=(il[ids].swapaxes(-1,-2)@V[ids,:,j,None])[:,:,0]
            sq=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
            Tx=x[ids,1:3];tt=np.einsum('ni,nij->nj',v,Tx)
            hv=np.einsum('ni,nij->nj',sq,x[ids,3:]);beta=np.linalg.solve(Tx@Tx.swapaxes(-1,-2),Tx@hv[:,:,None])[:,:,0]
            dk=R*(contract(B.d2q(ids,v)-B.dq(ids,beta),n[ids]@rot)-2*k[ids,j,None]*contract(B.dq(ids,v),tt@rot))
            for sign in (-1.,1.):add(sign*dk,sign*R*k[ids,j],0.,1.)
        # Contract each actual normal derivative with the current center-to-center direction.
        from scipy.spatial import cKDTree
        X=x[:,0];sg=np.array([1.,1.,-1.]);nt=len(n);T=x[:,1:3]
        def deriv(j,d,e):
            # d is in world coordinates of the northern material sample.
            outward=d@rot;z=contract(B.dp(j),outward)
            if e:
                rhs=(T[j]@d[:,:,None])[:,:,0];beta=np.linalg.solve(T[j]@T[j].swapaxes(-1,-2),rhs[:,:,None])[:,:,0]
                z-=e*R*contract(B.dq(j,beta),n[j]@rot)
            return z
        for e,ee,rad in ((1.,0.,R),(-1.,0.,R),(1.,-1.,2*R),(-1.,1.,2*R)):
            cc=X+ee*R*n;cloud=np.vstack((cc,cc*sg));orig=X+e*R*n;di,idx=cKDTree(cloud).query(orig,k=4)
            flat=di.ravel();q=np.flatnonzero((flat<1.00001*rad)&(flat>1e-9))
            if not len(q):continue
            q=q[np.argsort(flat[q])[:10]];i=q//4;p=idx.ravel()[q];j=p%nt;d=(orig[i]-cloud[p])/flat[q,None]
            e2=np.where((p>=nt)[:,None],d*sg,d)
            grad=(deriv(i,d,e)-deriv(j,e2,ee))/rad
            add(grad,flat[q]/rad-2.,0.,1.)
    sum_rows=np.zeros((NM,m+2));sum_rows[:,:m]=np.repeat(np.eye(NM),NK,axis=1)
    cs.append(sum_rows);rhs.extend(1-B.c.sum(axis=1))
    v=B.c.ravel();lim=list(zip(np.maximum(-v,-trust),np.minimum(1.-v,trust)))+[(0.,None),(.990,None)]
    fit=linprog(np.r_[np.full(m,.00003),1.,2.7],A_ub=np.vstack(cs),b_ub=np.array(rhs),bounds=lim,method='highs')
    if not fit.success:return None
    return fit.x[:m].reshape(NM,NK)

def literal_weights(z):
    from fractions import Fraction
    z=np.maximum(0.,z.copy());z=z/np.maximum(1.,z.sum(axis=1)[:,None])
    for row in z:
        amount=sum(Fraction.from_float(float(x)) for x in row)
        if amount>1:
            row*=np.nextafter(float(1/amount),0.)
            while sum(Fraction.from_float(float(x)) for x in row)>1:row*=np.nextafter(1.,0.)
    return z

def audit(B):
    rng=np.random.default_rng(631901);c=literal_weights(.013*rng.random((NM,NK)));rot=([1.,2.,1.],1.31)
    B.set(c,rot);t=.611;O=axrot(t,rot);z=B.cache.get(t)
    if z is None:B.physical(t);z=B.cache[t]
    ids=np.flatnonzero((B.xy>.04)&(B.xy<.95))[::37];t0=B.a[ids,1:3];tt=z[ids,1:3];u=B.du[ids,1:3]
    d0=tt@tt.swapaxes(-1,-2)-t0@t0.swapaxes(-1,-2)
    ua=u@O.T
    true=(tt+ua)@(tt+ua).swapaxes(-1,-2)-(t0+u)@(t0+u).swapaxes(-1,-2)
    lin=(tt@O-t0)@u.swapaxes(-1,-2);pred=d0+lin+lin.swapaxes(-1,-2)
    errs=[float(np.max(abs(pred-true)/(1+abs(true))))]
    v=rng.normal(size=(len(ids),2));qv=np.einsum('nija,ij->na',B.dq(ids,v),c)
    vv=np.einsum('ni,nij->nj',v,u);errs.append(float(np.max(abs(qv-vv)/(1+abs(vv)))))
    q2=np.einsum('nija,ij->na',B.d2q(ids,v),c)
    sq=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1);vv=np.einsum('ni,nij->nj',sq,B.du[ids,3:])
    errs.append(float(np.max(abs(q2-vv)/(1+abs(vv)))))
    if max(errs)>5e-10:raise ArithmeticError(('finite shared-Gram or anchored physical two-jet identity',errs))
    return errs

def cost(B,c,rule,ts,feet):
    B.set(c,rule);rr=[B.assess(float(t),feet) for t in ts]
    g=max(v['gram'] for v in rr);k=max(v['focal'] for v in rr);score=g+3*max(0.,k-.994)+2*max(0.,-min(v['mirror'] for v in rr))
    if feet:score+=2*max(0.,max(v['ordinary'] for v in rr)-1.,1.-min(v['opposite'] for v in rr))
    return score,g,k,rr

def read_state(root,aux):
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    context=read('one-complete-position-and-clamped-local-corrections-on-its-true-six-jets.json')
    network,=aux.rglob('one-material-position-for-the-full-cap-movie.npz')
    with np.load(network) as f:table={k:f[k].copy() for k in f.files}
    wa=read('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')['selected']
    original=read('integrated-spatial-unit-tangents-and-centers-on-the-current-macro-cap.json')
    W=Initial(root);term=Ellipses(W.p,wa['params']);ii=term.weights>0;term.weights=term.weights[ii];term.angles=term.angles[ii]
    if original.get('waist') is not None:term=shape(W.p,term,original['waist'])
    phi=Added();phi.layers=[[(np.array(C),np.array(b)) for C,b in q['values']] for q in context['layers']]
    return W,NewRim(W,term),table,phi

def main(root,aux,out):
    W,rim,table,phi=read_state(root,aux)
    def bank(n,m,s,h=()):
        y=np.unique(np.r_[0.,.006,.032,.26,.41,.527,.72,.874,.94,.973,.982,.9999996,(np.arange(n)+s)/n,h])
        return Worlds(W,rim,table,phi,y,m)
    B=bank(28,101,.437);H=bank(49,151,.613);ts=np.linspace(0.,1.,7);held=np.unique(np.r_[np.linspace(0.,1.,19),table['time']])
    tests=audit(B);print('ACTUAL FINITE SHARED-GRAM AND CONVEX ANCHOR DISPLACEMENT TESTS',tests,flush=True)
    c=np.zeros((NM,NK));rule=([0.,0.,1.],0.);score,g,k,rr=cost(H,c,rule,held,True)
    out.mkdir(exist_ok=True);file=out/'convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json'
    rec=dict(tests=tests,initial=rr,coeff=c.tolist(),rule=rule,steps=[],trials=[])
    def save():file.write_text(json.dumps(rec))
    save();print('SOURCE SINGLE POSITION AND EXACT CONVEX-HULL DIAMETER INHERITANCE',score,g,k,rr[-1],flush=True)
    trust=.16
    for it in range(12):
        options=[rule] if np.any(c) else [rule,([0.,0.,1.],np.pi),([0.,1.,0.],np.pi),([1.,0.,0.],np.pi),([1.,1.,0.],np.pi/2)]
        trial=[]
        for ir,rot in enumerate(options):
            B.set(c,rot);delta=direction(B,ts,max(.000001,.81*g),trust)
            if delta is None:continue
            for a in (1.,.5,.25,.125,.0625):
                z=literal_weights(c+a*delta)
                val,_,_,_=cost(B,z,rot,ts,False);trial.append((val,ir,a,z))
        inc=False
        for _,j,a,z in sorted(trial,key=lambda q:q[0])[:8]:
            rot=options[j];v,eg,kc,rr=cost(H,z,rot,held,True)
            entry=dict(it=it,trial=j,alpha=a,score=v,gram=eg,focus=kc);rec['trials'].append(entry)
            if v>=score-1e-6 or eg>=g-1.e-7:continue
            c=z;score=v;g=eg;k=kc;rule=rot;inc=True;rec['coeff']=c.tolist();rec['rule']=rot
            rec['steps'].append(dict(**entry,all_times=rr));save()
            print('ACCEPTED ACTUAL PHYSICAL INITIAL AND ALL CO-ROTATED FRAMES',it,v,eg,kc,rot,rr[0],rr[-1],flush=True);break
        if not inc:
            trust*=.43;save()
            if trust<.001:break
        else:trust=min(.24,trust*1.2)
    phi.cache.clear();F=bank(63,197,.389);rr=cost(F,c,rule,np.unique(np.r_[np.linspace(0,1,25),table['time']]),True)
    rec['independent']=rr[3];rec['max_convex_weight']=float(c.sum(axis=1).max());save()
    print('INDEPENDENT RELEASED PHYSICAL INITIAL TENSOR AND BOTH GEOMETRIC SIGNS',rr[:3],rr[3][0],rr[3][-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

"""One position and its analytic material two-jet over the complete waist-to-pole movie."""
import json
import sys
from pathlib import Path
from math import comb
import numpy as np
from r940_move_the_actual_complete_macro_cap_by_a_polar_frame_dirichlet_step_with_the_signed_normal_curvature_derivative import initial_state,N_SH
from r940_close_every_material_latitude_after_rotating_its_true_horizontal_tangent_and_changing_its_physical_height_on_the_new_waist_movie import Disk,raw,normalized,TAU,R,rates

ETA=.982
def gate(y):
    v=np.clip(y/ETA,0.,1.)
    return v**3*(10+v*(-15+6*v)),30*v*v*(1-v)**2/ETA,60*v*(1-v)*(1-2*v)/ETA**2

def floor_jet(base,y,delta,p):
    a,b,c=gate(y)
    h=base.copy()
    h[:,:,0]+=(1-a)[:,None,None]*delta[None,:,0]+a[:,None,None]*p
    h[:,:,1]+=b[:,None,None]*(p-delta[None,:,0])
    h[:,:,2]+=(1-a)[:,None,None]*delta[None,:,1]
    h[:,:,3]+=c[:,None,None]*(p-delta[None,:,0])
    h[:,:,4]-=b[:,None,None]*delta[None,:,1]
    h[:,:,5]+=(1-a)[:,None,None]*delta[None,:,2]
    return h

def boundary(a):
    return np.stack((a.real,a.imag,np.zeros_like(a.real)),axis=-1)

def bern(d,x):
    return np.stack([comb(d,j)*x**j*(1-x)**(d-j) for j in range(d+1)],axis=1)

def polygon(y,coeff):
    h=np.diff(y)[:,None,None]
    f,d,z=np.moveaxis(coeff,1,0)
    return np.stack((f[:-1],f[:-1]+h*d[:-1]/5,f[:-1]+2*h*d[:-1]/5+h*h*z[:-1]/20,
                     f[1:]-2*h*d[1:]/5+h*h*z[1:]/20,f[1:]-h*d[1:]/5,f[1:]),axis=1)

def time_row(t,kn):
    i=np.clip(np.searchsorted(kn,t,'right')-1,0,len(kn)-2)
    v=(t-kn[i])/(kn[i+1]-kn[i]);return i,v

class Canon(Disk):
    def __init__(self,W,rim,npz,y,n):
        super().__init__(W,rim,y,n);self.table=npz
        yy=npz['y'];kn=npz['time']
        self.cell=np.clip(np.searchsorted(yy,y,'right')-1,0,len(yy)-2)
        self.hy=np.diff(yy)[self.cell];v=np.clip((y-yy[self.cell])/self.hy,0,1)
        self.bb=[bern(5-j,v) for j in range(3)]
        self.m=np.arange(npz['c'].shape[-2])
        ep=np.exp(1j*self.m[:,None]*self.u[None,:]);ep[1:]*=2.
        self.tr=[(1j*self.m[:,None])**j*ep for j in range(3)]
        self.disp=None
    def physical(self,t,p=None):
        if t==0:return self.initial,dict(closure=0.,min_jac=1.,seam=0.,max_b=0.)
        i,v=time_row(t,self.table['time'])
        tail=(1-v)*self.table['pole'][i]+v*self.table['pole'][i+1]
        delta=boundary(self.waist(t)[0])
        h=floor_jet(self.base,self.y,delta,tail)
        cc=(1-v)*self.table['c'][i]+v*self.table['c'][i+1]
        vals=[]
        for j in range(3):
            block=np.einsum('yc,yckd->ykd',self.bb[j],cc[self.cell])
            vals.append(block)
            if j<2:cc=(5-j)*np.diff(cc,axis=1)/np.diff(self.table['y'])[:,None,None,None]
        idx=(self.y>0.)&(self.y<ETA)
        for k,(j,d) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            h[idx,:,k]+=np.einsum('ykd,kn->ynd',vals[j][idx],self.tr[d],optimize=True).real
        if self.disp is not None:h+=self.disp(t,self.y,self.u)
        a=normalized(self.w,h.reshape(-1,6,3));outside=np.repeat(self.y>=ETA,len(self.u))
        a[outside]=self.initial[outside];a[outside,0]+=tail
        return a,dict(closure=0.,min_jac=1.,seam=0.,max_b=0.)

def fit(parent,aux):
    f,=aux.rglob('physical-clamped-full-cap-frame-correction-on-the-fixed-initial-metric.json')
    actual=json.loads(f.read_text());cn=np.asarray(actual['controls'])
    if cn.shape!=(4,N_SH,3):raise ValueError('attained physical displacement dimensions')
    xx=np.arange(43)/42;yy=ETA*(xx-.036*np.sin(TAU*xx))
    yy=np.unique(np.r_[yy,.006,.032,.40,.62,.939,.973,ETA])
    kn=np.unique(np.r_[np.linspace(0.,1.,17),.28,.55,.78]);nu=241
    B=parent(1,nu,.41,16,7,yy);B.world_coeff=cn
    sel=np.searchsorted(B.y,yy);fixed=B.base[sel];cp=[];pp=[];audit=[]
    for t in kn:
        if t==0:
            d=np.zeros((len(yy),3,nu//2+1,3),complex);p=np.zeros(3);audit.append([0.,0.,0.])
        else:
            val,st=B.physical(float(t),B.pp);Z=raw(B.w,val).reshape(B.base.shape)[sel]
            delta=boundary(B.waist(float(t))[0]);pd=Z[-1,:,0]-fixed[-1,:,0];p=pd.mean(axis=0)
            rem=Z-floor_jet(fixed,yy,delta,p)
            check=[float(np.max(abs(pd-p))),float(np.max(abs(rem[0]))),float(np.max(abs(rem[-1])))]
            if max(check)>2e-7:raise ValueError(('polar or waist coefficient boundary',t,check))
            audit.append(check)
            r=rem[:,:,[0,1,3],:].transpose(0,2,1,3)
            d=np.fft.rfft(r,axis=2)/nu;d[0]=0.;d[-1]=0.
        cp.append(polygon(yy,d));pp.append(p)
    return dict(y=yy,time=kn,c=np.stack(cp),pole=np.stack(pp)),actual,audit,B

def jprod(a,b):
    a0,ay,au,ayy,ayu,auu=np.moveaxis(a,-1,0);b0,by,bu,byy,byu,buu=np.moveaxis(b,-1,0)
    return np.stack((a0*b0,ay*b0+a0*by,au*b0+a0*bu,ayy*b0+2*ay*by+a0*byy,
                     ayu*b0+ay*bu+au*by+a0*byu,auu*b0+2*au*bu+a0*buu),axis=-1)
def local_basis(Y,U,centers):
    res=[];zero=np.zeros_like(Y);one=zero+1.
    for yc,uc,sy,su in centers:
        a=(Y-yc)/sy;du=U-uc;b=np.sin(du)/su;sn=np.sin(du);cs=np.cos(du)
        q=a*a+2*(1-cs)/su**2;v=np.maximum(0.,1-q)
        qy=2*a/sy;qu=2*sn/su**2;v3=v**3;v2=v*v
        gate=np.stack((v**4,-4*v3*qy,-4*v3*qu,12*v2*qy*qy-8*v3/sy**2,
                       12*v2*qy*qu,12*v2*qu*qu-8*v3*cs/su**2),axis=-1)
        A=np.stack((a,one/sy,zero,zero,zero,zero),axis=-1)
        B=np.stack((b,zero,cs/su,zero,zero,-b),axis=-1)
        res.extend([gate,jprod(gate,A),jprod(gate,B),.5*jprod(gate,jprod(A,A)),
                    jprod(gate,jprod(A,B)),.5*jprod(gate,jprod(B,B))])
    return np.stack(res,axis=-1)

TN=np.linspace(0.,1.,6)
class Added:
    def __init__(self):self.layers=[];self.cache={}
    def __call__(self,t,y,u):
        Y,U=np.meshgrid(y,u,indexing='ij');j,b=time_row(t,TN)
        val=np.zeros(Y.shape+(6,3))
        for n,layer in enumerate(self.layers):
            for h,fac in ((j,1-b),(j+1,b)):
                if not h or fac==0.:continue
                C,coef=layer[h-1];key=(id(y),id(u),n,h)
                if key not in self.cache:
                    arr=local_basis(Y.ravel(),U.ravel(),C)@np.array(coef)
                    self.cache[key]=arr.reshape(val.shape)
                val+=fac*self.cache[key]
        return val

def station(B,t):
    q=raw(B.w,B.physical(t)[0])
    ii=np.flatnonzero((B.Y.ravel()>.003)&(B.Y.ravel()<ETA-.002))
    y=B.Y.ravel()[ii];u=B.U.ravel()[ii];z=q[ii];T=z[:,1:3]
    T0=B.base.reshape(-1,6,3)[ii,1:3];inv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(-1,-2)))
    A=inv@T;g,Q=np.linalg.eigh(A@A.swapaxes(-1,-2));err=np.max(abs(g-1),axis=1)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    ig=np.linalg.inv(T@T.swapaxes(-1,-2));iv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    s=np.einsum('nia,na->ni',z[:,3:],n)
    k,V=np.linalg.eigh(iv@s[:,[0,1,1,2]].reshape(-1,2,2)@iv.swapaxes(-1,-2))
    cur=np.max(abs(k),axis=1)*R;flags=[]
    def add(nums,take,wide):
        count=0
        for i in nums:
            if all(((y[i]-v[0])/.080)**2+(2*np.sin((u[i]-v[1])/2)/.56)**2>1. for v in flags):
                sy=min(wide,.98*y[i],.98*(ETA-y[i]));flags.append((y[i],u[i],sy,.73))
                count+=1
                if count==take:break
    add(np.argsort(-err),7,.23);add(np.argsort(-cur),5,.16)
    hit=np.unique(np.r_[np.argsort(err)[-32:],np.argsort(cur)[-32:],np.arange(0,len(y),max(1,len(y)//38))])
    return ii,flags,hit,z,T,inv,A,g,Q,n,ig,iv,k,V

def cone(B,t,trust):
    import clarabel
    from scipy import sparse
    ii,flags,i,Z,T,inv,A,g,Q,n,ig,iv,k,V=station(B,t)
    # All trial station coordinates are physical material coordinates, including the last rejected sites.
    ids=ii[i]; y=B.Y.ravel()[ids];u=B.U.ravel()[ids]
    S=local_basis(y,u,flags);dS=S[:,1:3];V0=inv[i]@dS;A=A[i];Q=Q[i]
    nf=S.shape[-1];nvar=3*nf+3;rows=[];off=[];cones=[]
    def dom(a,b,co):
        rows.append(sparse.csc_matrix(-a));off.extend(np.ravel(b));cones.append(co)
    def pos(w,b):dom(w[None,:],[b],clarabel.NonnegativeConeT(1))
    def pack(d):return np.r_[d.ravel(),0.,0.,0.]
    for j in range(len(i)):
        for q0 in (Q[j,:,0],Q[j,:,1],(Q[j,:,0]+Q[j,:,1])/np.sqrt(2),(Q[j,:,0]-Q[j,:,1])/np.sqrt(2)):
            f=q0@A[j];v=q0@V0[j];w=pack(2*v[:,None]*f);w[-3]=1.;pos(w,f@f-1.)
            mat=np.zeros((5,nvar));mat[[0,4],-3]=1.
            for c in range(3):mat[1+c,c:3*nf:3]=2*v
            dom(mat,np.r_[2.,2*f,0.],clarabel.SecondOrderConeT(5))
        site=i[j];tt=T[site];nn=n[site]
        for h in (0,1):
            v=iv[site].T@V[site,:,h];sq=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
            vv=v@tt;fv=sq@Z[site,3:];beta=ig[site]@tt@fv
            da=R*((sq@S[j,3:]-beta@dS[j])[:,None]*nn-2*k[site,h]*(v@dS[j])[:,None]*vv)
            for sign in (-1.,1.):
                w=pack(sign*da);w[-2]=1.;pos(w,sign*R*k[site,h])
        # An outward support and the cross-equator center height.
        src=Z[site,0];orient=np.sign(nn@src);beta=ig[site]@tt@src
        w=pack(orient*(S[j,0]-beta@dS[j])[:,None]*nn);w[-1]=1.;pos(w,abs(nn@src)-R)
        e=np.array([0.,0.,1.]);beta=ig[site]@tt@e
        dw=S[j,0,:,None]*e+R*np.sign(nn[2])*(beta@dS[j])[:,None]*nn
        w=pack(dw);w[-1]=1.;pos(w,src[2]-R*abs(nn[2]))
    from scipy.spatial import cKDTree
    npt=len(Z);mirror=np.array([1.,1.,-1.])
    for e0,e1,rr in ((1.,0.,R),(-1.,0.,R),(1.,-1.,2*R),(-1.,1.,2*R)):
        source=Z[:,0]+e0*R*n;target=Z[:,0]+e1*R*n;cloud=np.vstack((target,target*mirror))
        dist,js=cKDTree(cloud).query(source,k=5);flat=dist.ravel()
        cand=np.flatnonzero((flat<rr*1.00005)&(flat>.0001))
        if not len(cand):continue
        cand=cand[np.argsort(flat[cand])[:18]];aa=cand//5;jp=js.ravel()[cand];bb=jp%npt
        delta=(source[aa]-cloud[jp])/flat[cand,None];db=np.where((jp>=npt)[:,None],delta*mirror,delta)
        def contact_der(ids,vec,sg):
            xyz=ii[ids];ss=local_basis(B.Y.ravel()[xyz],B.U.ravel()[xyz],flags)
            beta=(ig[ids]@T[ids]@vec[:,:,None])[:,:,0]
            return ss[:,0,:,None]*vec[:,None,:]-sg*R*np.einsum('ni,nij->nj',beta,ss[:,1:3])[:,:,None]*n[ids,None,:]
        rows0=(contact_der(aa,delta,e0)-contact_der(bb,db,e1))/rr
        for jac,dd in zip(rows0,flat[cand]):
            w=pack(jac);w[-2]=1.;pos(w,dd/rr-2.)
    bounds=np.repeat(np.tile([1.,.55,.55,.21,.21,.21],len(flags)),3)*trust
    I=np.eye(nvar)[:3*nf]
    dom(np.vstack((I,-I)),np.r_[bounds,bounds],clarabel.NonnegativeConeT(6*nf))
    for j,base in ((-3,0.),(-2,.985),(-1,0.)):
        w=np.zeros(nvar);w[j]=1;pos(w,-base)
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=90
    obj=np.r_[np.zeros(3*nf),1.,2.7,3.]
    prob=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(3*nf,.2),0.,0.,0.],format='csc'),obj,sparse.vstack(rows,format='csc'),np.array(off),cones,st)
    out=prob.solve()
    if str(out.status) not in ('Solved','AlmostSolved'):return flags,np.zeros((nf,3))
    return flags,np.array(out.x[:3*nf]).reshape(-1,3)

def prices(B,tt,balls):
    rows=[B.prices(float(t),None,balls)[0] for t in tt];g=max(x['gram'] for x in rows);k=max(x['focal'] for x in rows)
    score=g+3*max(0.,k-.994)+2*max(0.,-min(v['mirror'] for v in rows))
    if balls:score+=2*max(0.,max(v['ordinary'] for v in rows)-1.,1.-min(v['opposite'] for v in rows))
    return score,g,k,rows

class Blend:
    def __init__(self,old,step):self.old=old;self.step=step;self.amp=0.
    def __call__(self,t,y,u):return self.old(t,y,u)+self.amp*self.step(t,y,u)

def main(root,aux,out):
    bank,_=initial_state(root,aux);table,original,audit,P=fit(bank,aux)
    out.mkdir(exist_ok=True);np.savez_compressed(out/'one-material-position-for-the-full-cap-movie.npz',**table)
    rim=P.rim;W=rim.W;del P
    def grid(n,m,s,extra=()):
        y=np.unique(np.r_[0.,.006,.032,.39,.62,.939,.973,.982,.9999996,(np.arange(n)+s)/n,extra])
        return Canon(W,rim,table,y,m)
    # Unseen spatial positions/first and second derivatives, with physical cap before coefficient projection.
    prior=bank(28,149,.598,17,7);prior.world_coeff=np.asarray(original['controls'])
    D=Canon(W,rim,table,prior.y,149);transfer=[]
    for t in (.125,.375,.615,.75,1.):
        xo=prior.physical(t,prior.pp)[0];yc=D.physical(t,None)[0];mask=(D.Y.ravel()<ETA)&(D.Y.ravel()>.002)
        error=np.linalg.norm(yc[mask]-xo[mask],axis=2)/(1.+np.linalg.norm(xo[mask],axis=2))
        transfer.append([t,np.max(error,axis=0).tolist()])
    del D,prior
    B=grid(31,113,.41);H=grid(41,167,.563)
    held=np.unique(np.r_[np.linspace(0.,1.,19),TN,table['time']]);old=Added()
    H.disp=old;B.disp=old
    cur,gmax,kmax,row=prices(H,held,True)
    rec=dict(parent_steps=len(original['steps']),coefficient_boundary_checks=audit,transfer=transfer,baseline=row,layers=[],rejected=[])
    dst=out/'one-complete-position-and-clamped-local-corrections-on-its-true-six-jets.json'
    def save():dst.write_text(json.dumps(rec))
    save();print('SINGLE POSITION TRANSFER WITH ALL SIX INDEPENDENT SPATIAL ROWS',transfer,flush=True)
    print('ACTUAL NEW ANALYTIC POSITION THROUGH THE ENTIRE MACRO INTERVAL',cur,gmax,kmax,row[-1],flush=True)
    radius=.042
    for it in range(18):
        B.disp=old;H.disp=old
        dirs=[cone(B,float(t),radius) for t in TN[1:]]
        step=Added();step.layers=[dirs];blend=Blend(old,step);B.disp=blend;H.disp=blend
        cand=[]
        for a in (1.,.5,.25,.125,.0625):
            blend.amp=a;score,er,kr,_=prices(B,TN,False);cand.append((score,a))
        take=False
        for _,a in sorted(cand)[:4]:
            blend.amp=a;sc,er,k,rr=prices(H,held,True)
            rec['rejected'].append([it,a,sc,er,k])
            if sc>=cur-8e-6 or er>=gmax-1e-6:continue
            cur,gmax,kmax=sc,er,k
            old.layers.append([(C,a*co) for C,co in dirs])
            rec['layers'].append(dict(it=it,amplitude=a,values=[(np.asarray(C).tolist(),(a*co).tolist()) for C,co in dirs],price=rr))
            save();print('ATTAINED FINITE UPPER GRAM AND LOCAL TWO-JET LOWER ROWS',it,a,sc,er,k,rr[-1],flush=True)
            radius=min(.08,radius*1.25);take=True;break
        if not take:
            radius*=.44;save()
            if radius<.0004:break
        if it%3==2 and take:
            extra=np.unique([q[key][0] for q in rr for key in ('focal_hot','gram_hot')])
            B=grid(35,131,.411,extra);old.cache.clear()
    B.disp=None;H.disp=None;del B,H,blend,step
    old.cache.clear();F=grid(56,223,.381);F.disp=old
    sc,g,k,final=prices(F,np.unique(np.r_[np.linspace(0.,1.,27),TN,table['time']]),True)
    rec.update(independent=final,independent_score=sc);save()
    print('INDEPENDENT THREE GRAM AND GEOMETRY OF ONE FIXED POSITION ON THE WHOLE MOVIE',sc,g,k,final[-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

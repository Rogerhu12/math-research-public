"""Close a true all-angle Enneper collar to a deeper physical disk and fit the new complete free tail."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from tensor import TensorBasis
from rods import hard
import template,physical,whole
from pathwindow import PathWindow

R=.49
A=.12
SPLICE=.90
L_OLD=6.2
STORED=None

def rotation(pose):
    ex,ez,x,z=[(0.,1.,0.,-2.70),(-20/101,99/101,.12,-2.70),(-8/17,15/17,.90,-2.44)][pose]
    axis=np.array([ex,0.,ez]);M=np.array([[ez,0.,ex],[0.,1.,0.],[-ex,0.,ez]])
    return M,axis,np.array([x,0.,z])

def exact_upper(s,u):
    W=whole.all_fields(np.array([s]),u,18)[0][0]
    C,Cu,Cuu,T,Tu,Tuu,N,Nu,Nuu=whole.seam(u)
    c,cu,cuu=np.cos(2*u),-2*np.sin(2*u),-4*np.cos(2*u)
    v=((1-c)/2)**6;vu=-3*((1-c)/2)**5*cu
    vuu=7.5*((1-c)/2)**4*cu**2-3*((1-c)/2)**5*cuu
    h=whole.step_integral(s,whole.soft);j=whole.step_integral(s-whole.switch,whole.width)
    g=2*(s-h)/(1+whole.q**2)**2
    d=2*h/whole.R-(whole.late+1/whole.R)*j
    ph=g*c+d*v-h/whole.R
    pu=g*cu+d*vu;puu=g*cuu+d*vuu
    co,si=np.cos(ph)[:,None],np.sin(ph)[:,None]
    T1=co*T+si*N;Q=-si*T+co*N
    Tu1=co*Tu+si*Nu+pu[:,None]*Q
    Qu=-si*Tu+co*Nu-pu[:,None]*T1
    Tuu1=co*Tuu+si*Nuu+2*pu[:,None]*(-si*Tu+co*Nu)+puu[:,None]*Q-pu[:,None]**2*T1
    Quu=-si*Tuu+co*Nuu-2*pu[:,None]*(co*Tu+si*Nu)-puu[:,None]*T1-pu[:,None]**2*Q
    K=2*(1-whole.positive_step(s/whole.soft))/(1+whole.q**2)**2
    B=2*whole.positive_step(s/whole.soft)/whole.R-(whole.late+1/whole.R)*whole.positive_step((s-whole.switch)/whole.width)
    kk=K*c+B*v-whole.positive_step(s/whole.soft)/whole.R;ku=K*cu+B*vu;kuu=K*cuu+B*vuu
    return np.array([[W[:,0],W[:,2],W[:,5]],[T1,Tu1,Tuu1],
                     [kk[:,None]*Q,ku[:,None]*Q+kk[:,None]*Qu,kuu[:,None]*Q+2*ku[:,None]*Qu+kk[:,None]*Quu]])

def old(t,u):
    return template.seed(t,u,L_OLD,1.15,.25,-2.50)+TensorBasis(t,u,L_OLD,18,6).eval(STORED)

def upper_difference(start,u):
    grid=np.arange(32)*2*np.pi/32
    W=old(np.array([start]),grid)[0][:,[0,1,3]].transpose(1,0,2)
    freq=np.fft.fftfreq(32,1/32);coeff=np.fft.fft(W,axis=1)/32
    V=np.empty((3,3,len(u),3))
    for j in range(3):V[:,j]=np.einsum('uk,k,rkc->ruc',np.exp(1j*u[:,None]*freq[None,:]),(1j*freq)**j,coeff).real
    return exact_upper(SPLICE,u)-V

def base(v,u,start,pose):
    L=L_OLD*(1-start);W=old(start+(1-start)*v,u)
    M,_,center=rotation(pose)
    radial=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),-1)
    tangent=np.stack((-np.sin(u),np.cos(u),np.zeros_like(u)),-1)
    old_center=np.array([0.,0.,-2.50])
    D=W@(M-np.eye(3)).T
    D[:,:,0]+=center-old_center-old_center@(M-np.eye(3)).T+(A-.25)*(radial@M.T)
    D[:,:,2]+=(A-.25)*(tangent@M.T);D[:,:,5]-=(A-.25)*(radial@M.T)
    z=np.clip((v-.15)/.65,0,1);h=whole.positive_step(z)[:,None,None]
    h1=(30*z**2*(1-z)**2/(.65*L))[:,None,None]
    h2=(60*z*(1-z)*(1-2*z)/(.65*L)**2)[:,None,None]
    C=np.array(D,copy=True)
    C[:,:,0]=h*D[:,:,0];C[:,:,1]=h*D[:,:,1]+h1*D[:,:,0];C[:,:,2]=h*D[:,:,2]
    C[:,:,3]=h*D[:,:,3]+2*h1*D[:,:,1]+h2*D[:,:,0]
    C[:,:,4]=h*D[:,:,4]+h1*D[:,:,2];C[:,:,5]=h*D[:,:,5]
    W+=C
    diff=upper_difference(start,u)
    # A compact C2 change of the actual value, first and second physical radial derivatives.
    span=.66*L;x=np.clip(v*L/span,0,1)
    for j,(a,b) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
        weight=template.hermite(x,a)[:,:3]*(np.array([1.,span,span**2])[None,:]/span**a)
        W[:,:,j]+=np.einsum('vs,suk->vuk',weight,diff[:,b])
    return W

class Scene:
    def __init__(self,start,pose,n,nt,sp=18,m=7):
        self.start=start;self.pose=pose;self.L=L_OLD*(1-start)
        self.v=np.linspace(0,1,n);u=self.u=2*np.pi*np.arange(nt)/nt
        self.B=TensorBasis(self.v,u,self.L,sp,m)
        self.base=base(self.v,u,start,pose)
        self.guide=np.maximum(.21,(1-self.v)*np.sqrt(np.mean(np.sum(self.base[0,:,2]**2,axis=-1)))+A*self.v)[:,None]
        p=np.linspace(0,1.15,17 if n>50 else 11);pp,tt=np.meshgrid(p,u,indexing='ij');core,NC=hard(tt,pp)
        ss=np.linspace(0,SPLICE,25 if n>50 else 11)[1:-1]
        J,NH,*_=whole.all_fields(ss,u,16);collar=J[:,:,0]
        M,axis,center=rotation(pose)
        rad=np.linspace(A,0,7)[1:]
        er=np.stack((np.cos(u),np.sin(u),0*u),-1)@M.T
        disk=center+rad[:,None,None]*er
        self.X=np.concatenate((core.reshape(-1,3),collar.reshape(-1,3),disk.reshape(-1,3)))
        self.N=np.concatenate((NC.reshape(-1,3),NH.reshape(-1,3),np.broadcast_to(-axis,disk.shape).reshape(-1,3)))
        self.guards=PathWindow(p,core,collar,disk,u,axis,center,n)
        self.before=[*core,*collar];self.after=[*disk]
        new_start=exact_upper(SPLICE,u)
        self.top_error=float(np.max(abs(self.base[0]-np.stack((new_start[0,0],new_start[1,0],new_start[0,1],
                                      new_start[2,0],new_start[1,1],new_start[0,2]),axis=1))))
        target=np.moveaxis(template.outer(A,0.,u),0,1)@M.T;target[:,0]+=center
        self.bottom_error=float(np.max(abs(self.base[-1]-target)))
        if max(self.top_error,self.bottom_error)>3.e-10:raise ArithmeticError((self.top_error,self.bottom_error))
    def assess(self,c,weights,wp,detail=False):
        W=self.base+self.B.eval(c)
        val,g,stats=physical.objective(W,self.guide,self.X,self.N,weights)
        extra,load,pstat=self.guards.evaluate(W[:,:,0],wp,detail)
        g[:,:,0]+=load;stats.update(pstat);stats['total']=float(val+extra)
        stats['boundary_jet_errors']=[self.top_error,self.bottom_error]
        if detail:
            stats['triangles']=physical.tri_audit([*self.before,*W[:,:,0],*self.after])
            G,N,k,J,E=template.metrics(W)
            stats['angle_gram_max']=float(abs(E).max())
            stats['tail_area']=float(2*np.pi*np.trapezoid(J.mean(1),self.L*self.v))
        return val+extra,self.B.transpose(g),stats,W

def main():
    global STORED
    cfg=json.loads(Path('input.json').read_text());pose=int(sys.argv[1]);retain=Path('retained')
    orig=next(retain.rglob('independent-physical-2.npz'))
    with np.load(orig) as z:STORED=z['coeff']
    out=Path('out');out.mkdir(exist_ok=True)
    weights=dict(focal=5.,pencil=4.,rank=2.,ordinary=50.,opposite=40.,diameter=16.)
    candidates=[]
    for t in cfg['cut_stations']:
        model=Scene(t,pose,32,56);z=np.zeros(model.B.shape)
        _,_,stats,W=model.assess(z,weights,2.,True)
        code=str(t).replace('.','p')
        (out/('seed-'+code+'.json')).write_text(json.dumps(stats))
        np.savez_compressed(out/('seed-'+code+'.npz'),six=W,u=model.u,v=model.v)
        print('COMPLETE_NEW_SEED',t,json.dumps({k:v for k,v in stats.items() if k not in ('path','path_xyz')}),flush=True)
        candidates.append(((stats['triangles']['nonadjacent_intersections']>0,stats['total']),t))
    start=min(candidates)[1]
    model=Scene(start,pose,37,56);fine=Scene(start,pose,73,112)
    c=np.zeros(model.B.shape);forward,adjoint=physical.prep(model.B,model.L);hist=[]
    for stage,wp in enumerate((3.,8.)):
        st=dict(weights)
        if stage:st.update(focal=12.,ordinary=140.,opposite=95.,diameter=35.)
        anchor=c.copy()
        def fun(x):
            v,g,_,_=model.assess(anchor+forward(x),st,wp)
            return v,adjoint(g)
        if stage==0:
            rng=np.random.default_rng(44720);x0=rng.normal(size=model.B.size)*1.9e-5
            d=rng.normal(size=model.B.size);d/=np.linalg.norm(d)
            v,g=fun(x0);test=[]
            for h in (2e-6,4e-7):
                num=(fun(x0+h*d)[0]-fun(x0-h*d)[0])/(2*h)
                test.append([float(num),float(g@d),float(abs(num-g@d))])
            print('TRUE_CARTESIAN_PATH_FD',test,flush=True)
        res=minimize(fun,np.zeros(model.B.size),jac=True,method='L-BFGS-B',
                     options=dict(maxiter=cfg['iterations'][stage],maxls=28,ftol=1.e-15,gtol=1.e-10,maxcor=12))
        c=anchor+forward(res.x)
        for name,mesh in [('work',model),('held',fine)]:
            _,_,stats,W=mesh.assess(c,st,wp,True)
            stats.update(start=start,pose=pose,iterations=int(res.nit),message=str(res.message))
            stem=f'{name}-stage-{stage}'
            (out/(stem+'.json')).write_text(json.dumps(stats))
            np.savez_compressed(out/(stem+'.npz'),c=c,six=W,v=mesh.v,u=mesh.u,start=start,pose=pose,span=mesh.B.spans,modes=mesh.B.modes)
            print('REAL_DEEP_COMPLETE_TAIL',stem,json.dumps({k:v for k,v in stats.items() if k not in ('path','path_xyz')}),flush=True)
if __name__=='__main__':main()

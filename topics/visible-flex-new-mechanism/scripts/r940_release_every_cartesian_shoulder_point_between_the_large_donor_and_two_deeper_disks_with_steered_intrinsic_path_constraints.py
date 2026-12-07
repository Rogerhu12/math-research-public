"""Release all three world coordinates between the two real hard circles of the new Enneper body."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from tensor import TensorBasis
from rods import hard
from steergraph import SteeredGraph
import newtail,whole,physical,template

L=6.2
rho=.49
def transition(v,left,right):
    z=np.clip((v-left)/(right-left),0,1)
    return (whole.positive_step(z)[:,None,None],(30*z**2*(1-z)**2/(right-left))[:,None,None],
           (60*z*(1-z)*(1-2*z)/(right-left)**2)[:,None,None])
def product(D,h,h1,h2):
    V=D.copy()
    V[:,:,0]=h*D[:,:,0]
    V[:,:,1]=h*D[:,:,1]+h1*D[:,:,0]
    V[:,:,2]=h*D[:,:,2]
    V[:,:,3]=h*D[:,:,3]+2*h1*D[:,:,1]+h2*D[:,:,0]
    V[:,:,4]=h*D[:,:,4]+h1*D[:,:,2]
    V[:,:,5]=h*D[:,:,5]
    return V
def physical_base(v,u,pose,alpha,switch):
    W=newtail.old(v,u);s=v*L
    M,axis,center=newtail.rotation(pose)
    er=np.stack((np.cos(u),np.sin(u),0*u),axis=-1)
    eu=np.stack((-np.sin(u),np.cos(u),0*u),axis=-1)
    C0=np.array([0.,0.,-2.50]);D=W@(M-np.eye(3)).T
    D[:,:,0]+=center-C0-C0@(M-np.eye(3)).T+(.12-.25)*(er@M.T)
    D[:,:,2]+=(.12-.25)*(eu@M.T);D[:,:,5]-=(.12-.25)*(er@M.T)
    ht=transition(s,.25*L,.90*L)
    B=W+product(D,*ht)
    active=s<1.55
    if alpha and np.any(active):
        original=whole.switch
        try:
            whole.switch=switch
            arc=whole.all_fields(s[active],u,18)[0]
        finally:whole.switch=original
        f,f1,f2=transition(s[active],.52,1.55)
        B[active]+=product(arc-W[active],alpha*(1-f),-alpha*f1,-alpha*f2)
    return B

class FullScene:
    def __init__(self,pose,alpha,switch,n,nt,sp=23,m=8):
        self.v=np.linspace(0,1,n);self.u=u=2*np.pi*np.arange(nt)/nt
        self.basis=TensorBasis(self.v,u,L,sp,m)
        self.W=physical_base(self.v,u,pose,alpha,switch)
        self.guide=np.maximum(.20,(1-self.v)*2.671+.12*self.v)[:,None]
        p=np.linspace(0,1.15,19 if n>60 else 10);pp,tt=np.meshgrid(p,u,indexing='ij');core,NC=hard(tt,pp)
        M,axis,center=newtail.rotation(pose)
        er=np.stack((np.cos(u),np.sin(u),0*u),-1)@M.T
        rad=np.linspace(.12,0,7)[1:];disk=center+rad[:,None,None]*er
        self.graph=SteeredGraph(p,core,NC,disk,u,axis,center,n)
        self.H=np.vstack((core.reshape(-1,3),disk.reshape(-1,3)))
        self.NH=np.vstack((NC.reshape(-1,3),np.broadcast_to(-axis,disk.shape).reshape(-1,3)))
        self.before=[*core[:-1]];self.after=[*disk]
        upper=np.moveaxis(template.enneper(np.full(nt,1.15),u)[0],0,1)
        target=np.moveaxis(template.outer(.12,0.,u),0,1)@M.T;target[:,0]+=center
        self.boundary=(float(abs(self.W[0]-upper).max()),float(abs(self.W[-1]-target).max()))
        if max(self.boundary)>1.e-10:raise ArithmeticError(('hard boundary mismatch',self.boundary))
    def evaluate(self,coef,weights,path_weight,save=False):
        J=self.W+self.basis.eval(coef)
        val,loads,info=physical.objective(J,self.guide,self.H,self.NH,weights)
        X=J.reshape(-1,6,3);N,area=physical.flat_normals(X)
        extra,gX,gN,geom=self.graph.evaluate(J[:,:,0],N.reshape(J.shape[:2]+(3,)),path_weight,save)
        loads[:,:,0]+=gX
        physical.apply_normal_load(X,N,area,gN.reshape(-1,3),loads.reshape(-1,6,3))
        info.update(geom);info['total']=val+extra;info['hard_jets']=self.boundary
        if save:
            G,NN,k,J0,err=template.metrics(J)
            info['angle_gram_max']=float(abs(err).max())
            info['true_area']=float(np.pi*(1.15**2+1.15**4+1.15**6/3+.12**2)+2*np.pi*np.trapezoid(J0.mean(1),self.v*L))
            info['triangles']=physical.tri_audit([*self.before,*J[:,:,0],*self.after])
        return val+extra,self.basis.transpose(loads),info,J

def register(pose,alpha,switch,n,nt):
    return FullScene(pose,alpha,switch,n,nt)
def main():
    inp=json.loads(Path('input.json').read_text());pose=int(sys.argv[1]);out=Path('out');out.mkdir(exist_ok=True)
    with np.load(next(Path('retained').rglob('independent-physical-2.npz'))) as z:newtail.STORED=z['coeff']
    weights=dict(focal=7.,pencil=4.,rank=2.,ordinary=65.,opposite=50.,diameter=20.)
    candidates=[]
    def report(key,info):print(key,json.dumps({k:v for k,v in info.items() if k not in ('path','path_xyz')}),flush=True)
    for i,(alpha,sw) in enumerate(inp['soft_seeds']):
        model=register(pose,alpha,sw,39,64);z=np.zeros(model.basis.shape)
        _,_,info,J=model.evaluate(z,weights,3.,True);code=f'soft-seed-{i}'
        info.update(alpha=alpha,switch=sw,pose=pose)
        (out/(code+'.json')).write_text(json.dumps(info));np.savez_compressed(out/(code+'.npz'),six=J,s=model.v*L,u=model.u)
        report('REAL_RELEASED_SEED',info)
        # Select a regular, nonintersecting starting shell before descent on the full loss.
        quality=(info['triangles']['nonadjacent_intersections']>0,info['max_abs_k']>12.,info['total'])
        candidates.append((quality,alpha,sw))
    _,alpha,sw=min(candidates);model=register(pose,alpha,sw,43,64);held=register(pose,alpha,sw,87,128)
    for mesh,label in ((model,'work'),(held,'held')):
        _,_,info,J=mesh.evaluate(np.zeros(mesh.basis.shape),weights,3.,True)
        info.update(alpha=alpha,switch=sw,pose=pose);report(label+'_ACTUAL_BASELINE',info)
        (out/(label+'-baseline.json')).write_text(json.dumps(info))
    c=np.zeros(model.basis.shape);forward,adjoint=physical.prep(model.basis,L)
    for j,count in enumerate(inp['iterations']):
        st=dict(weights);wp=3.+4*j;st.update(focal=7+5*j,ordinary=65+70*j,opposite=50+60*j,diameter=20+18*j)
        ref=c.copy()
        def fun(x):
            z,g,diag,J=model.evaluate(ref+forward(x),st,wp)
            return z,adjoint(g)
        if j==0:
            rng=np.random.default_rng(74502)
            x0=rng.normal(size=model.basis.size)*4e-4;v,g=fun(x0);checks=[]
            for dx in rng.normal(size=(2,model.basis.size)):
                dx/=np.linalg.norm(dx)
                for h in (1.3e-6,3.1e-7):
                    fd=(fun(x0+h*dx)[0]-fun(x0-h*dx)[0])/(2*h)
                    checks.append([fd,float(g@dx),float(abs(fd-g@dx))])
            print('FULL_TRUE_STEERED_FD',json.dumps(checks),flush=True)
        opt=minimize(fun,np.zeros(model.basis.size),jac=True,method='L-BFGS-B',
              options=dict(maxiter=count,maxls=40,gtol=1e-10,ftol=1e-15,maxcor=17))
        c=ref+forward(opt.x)
        for mesh,label in ((model,'work'),(held,'held')):
            _,_,info,J=mesh.evaluate(c,st,wp,True);key=f'{label}-free-stage-{j}'
            info.update(pose=pose,alpha=alpha,switch=sw,iterations=int(opt.nit),status=str(opt.message))
            (out/(key+'.json')).write_text(json.dumps(info))
            np.savez_compressed(out/(key+'.npz'),six=J,v=mesh.v,s=mesh.v*L,u=mesh.u,coeff=c,alpha=alpha,switch=sw,
                                pose=pose,L=L,spans=mesh.basis.spans,modes=mesh.basis.modes)
            report('ACTUAL_ENTIRELY_RELEASED_'+key,info)
if __name__=='__main__':main()

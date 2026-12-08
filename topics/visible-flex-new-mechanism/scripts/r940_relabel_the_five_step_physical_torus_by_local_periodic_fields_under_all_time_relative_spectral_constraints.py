"""Adjust both coordinates on the complete physical torus. Image sets and
two original material marks are kept exactly by the registration formulas."""
import gc,json,math,pathlib
from functools import lru_cache
import numpy as np
import scipy.sparse as sp
import clarabel
import r940_continue_the_geometry_repaired_torus_in_true_midwall_world_fields_with_both_rolling_radii_held_strictly_above_the_target as world
pa=world.pa;TAU=world.TAU;BS=12;BU=6;NB=BS*BU;NT=5;CONTROL=.08
def weights(h):
    x=h/.7
    return np.array([math.comb(4,k)*x**k*(1-x)**(4-k) for k in range(5)])
def grid(nx,nu,L,offset=0):
    s,u=np.meshgrid((np.arange(nx)+offset)*L/nx,(np.arange(nu)+offset)*TAU/nu,indexing='ij')
    return s.ravel(),u.ravel()
def basis(s,u,L,second=False):
    a,b=np.meshgrid(TAU*np.arange(BS)/BS,TAU*np.arange(BU)/BU,indexing='ij')
    a=a.ravel();b=b.ravel();omega=TAU/L
    theta=s[:,None]*omega-a;phi=u[:,None]-b
    k,l=3.0,1.8
    B=np.exp(k*(np.cos(theta)-1)+l*(np.cos(phi)-1))
    val1=np.exp(k*(np.cos(TAU/8-a)-1)+l*(np.cos(b)-1))
    val2=np.exp(k*(np.cos(5*TAU/8-a)-1)+l*(np.cos(b)-1))
    v=val1-val2;d=s[:,None]*omega-TAU/8
    bs=-k*omega*np.sin(theta);bu=-l*np.sin(phi)
    H=B-val2-(1+np.cos(d))*v/2
    Hs=B*bs+omega*np.sin(d)*v/2;Hu=B*bu
    if not second:return H,Hs,Hu
    return H,Hs,Hu,B*(bs**2-k*omega**2*np.cos(theta))+omega**2*np.cos(d)*v/2,B*bs*bu,B*(bu**2-l*np.cos(phi))

class Scene:
    def __init__(self,book,P):
        self.data=book;self.P=P;self.L=P[3]
    @lru_cache(15)
    def model(self,h):
        h=float(h);book=self.data;sites=book['sites'];o=pa.RegularOracle(self.P,h,-.495*h,6)
        m=world.Base([o],8,6,self.L,blend=book['blend'],scale=book['scale'])
        m.s=sites[:,0]*self.L;m.u=sites[:,1]*TAU;m.B=world.m.prev.moments(m.s,m.u,self.L)
        centers=m.composed(0,book['parent'],np.arange(len(sites)))['world']
        cn=np.r_[np.full(3,.030),np.full(len(sites),.046)]
        coeff=(world.temporal(h)@book['final'].reshape(4,-1)).reshape(-1,3)*cn[:,None]
        return m,centers,coeff
    def six(self,h,s,u):
        m,c,coeff=self.model(float(h));m.s=s;m.u=u;m.B=world.m.prev.moments(s,u,self.L)
        W=m.six(0,self.data['parent'],np.arange(len(s)))
        return world.composed_six(W,coeff,c,self.data['sites'][:,2])

def assemble(scene,hs,s,u,v,need_second=False):
    H,Hs,Hu,*HH=basis(s,u,scene.L,need_second)
    Z=[];raw=[];JJ=[];rows=[]
    for h in hs:
        w=weights(h);c=np.tensordot(w,v,axes=1)*CONTROL
        shift=H@c;D=np.stack((Hs@c,Hu@c),axis=1)+np.eye(2)[None]
        W=scene.six(h,s+shift[:,0],u+shift[:,1]);t=D@W[:,1:3];G=t@t.swapaxes(1,2)
        Z.append(G[:,[0,0,1],[0,1,1]])
        if need_second:
            out=[W[:,0],t[:,0],t[:,1]]
            for i,j,h2 in ((0,0,HH[0]),(0,1,HH[1]),(1,1,HH[2])):
                a,b=D[:,i,0],D[:,i,1];d,e=D[:,j,0],D[:,j,1];q=h2@c
                out.append((a*d)[:,None]*W[:,3]+(a*e+b*d)[:,None]*W[:,4]+(b*e)[:,None]*W[:,5]+np.einsum('pi,pij->pj',q,W[:,1:3]))
            rows.append(np.stack(out,axis=1))
        raw.append(W);JJ.append(D)
    return np.asarray(Z),np.asarray(raw),np.asarray(JJ),rows

def guard(scene,v):
    # Uniform in time by the nonnegative Bernstein basis. Uniform in the two
    # periodic spatial coordinates by the explicit bounds on basis Hessians.
    nx=192;nu=96;L=scene.L;s,u=grid(nx,nu,L,.5);_,ds,du=basis(s,u,L)
    omega=TAU/L;k=3.;l=1.8
    # Every centered basis function has the following absolute second partial bounds.
    Hss=omega**2*(k*k+k+.5);Hsu=k*l*omega;Huu=l*l+l
    upper=0
    for c in v*CONTROL:
        D=np.stack((ds@c,du@c),axis=1)
        bound=np.linalg.norm(c,axis=1).sum()
        center=np.linalg.norm(D,axis=(1,2)).max()
        err=bound*np.hypot(Hss*L/(2*nx)+Hsu*TAU/(2*nu),Hsu*L/(2*nx)+Huu*TAU/(2*nu))
        upper=max(upper,float(center+err))
    return upper

def collect(scene,hs,s,u,v,dirs,ids,raw,J):
    H,Hs,Hu=basis(s[ids],u[ids],scene.L)
    val=[];loads=[];n=len(ids);m=NB*2
    for i,h in enumerate(hs):
        W=raw[i,ids];D=J[i,ids];w=weights(h)
        z=np.einsum('pi,pij->pj',dirs,D);y=np.einsum('pi,pij->pj',z,W[:,1:3])
        norm=np.sum(y*y,axis=1)
        hd=dirs[:,0,None]*Hs+dirs[:,1,None]*Hu
        ac=np.stack((W[:,3]*z[:,0,None]+W[:,4]*z[:,1,None],W[:,4]*z[:,0,None]+W[:,5]*z[:,1,None]),axis=1)
        d1=2*np.einsum('pi,pji->pj',y,ac)/norm[:,None]
        d2=2*np.einsum('pi,pji->pj',y,W[:,1:3])/norm[:,None]
        local=CONTROL*(H[:,:,None]*d1[:,None,:]+hd[:,:,None]*d2[:,None,:])
        loads.append(local.reshape(n,m));val.append(np.log(norm))
    val=np.asarray(val);loads=np.asarray(loads);order=np.argsort(val,axis=0);ar=np.arange(n)
    banks=[];targets=[]
    allw=np.array([weights(h) for h in hs])
    for ix,jx in ((-1,0),(-2,0),(-1,1)):
        t,k=order[ix],order[jx]
        A=allw[t,:,None]*loads[t,ar,None,:]-allw[k,:,None]*loads[k,ar,None,:]
        banks.append(A.reshape(n,-1));targets.append(val[t,ar]-val[k,ar])
    return np.vstack(banks),np.concatenate(targets)

def main():
    b=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    scene=Scene(b,pa.bsh.prep(384,12288));v=np.zeros((NT,NB,2));tv=np.linspace(0,.7,25)
    sx,ux=grid(80,32,scene.L);sf,uf=grid(120,48,scene.L,.29);tf=np.linspace(0,.7,41)
    fine=lambda v:float(pa.pair_extrema(assemble(scene,tf,sf,uf,v)[0])[0].max())
    initial=fine(v);best=initial;hist=[v.copy()];records=[]
    for step in range(10):
        G,W,D,_=assemble(scene,tv,sx,ux,v);pk,dir0=pa.pair_extrema(G)
        patches=np.arange(len(sx)).reshape(10,8,8,4).transpose(0,2,1,3).reshape(-1,32)
        ids=np.unique(np.r_[np.argsort(pk)[-220:],patches[np.arange(len(patches)),pk[patches].argmax(1)]])
        Bs=[];bs=[]
        for angle in (0.,-.18,.18):
            dirs=dir0[ids].copy();c,s=np.cos(angle),np.sin(angle)
            dirs=dirs@np.array([[c,s],[-s,c]])
            M,d=collect(scene,tv,sx,ux,v,dirs,ids,W,D);Bs.append(M);bs.append(-d)
        M=np.vstack(Bs);d=np.concatenate(bs);n=M.shape[1];eye=sp.eye(n,format='csc')
        A=sp.vstack((sp.csc_matrix(np.column_stack((M,-np.ones(len(M))))),sp.hstack((eye,sp.csc_matrix((n,1)))),sp.hstack((-eye,sp.csc_matrix((n,1))))),format='csc')
        rhs=np.r_[d,np.full(2*n,.38)];Q=sp.diags(np.r_[np.full(n,.010),0.],format='csc')
        st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=110;st.max_threads=1
        sol=clarabel.DefaultSolver(Q,np.r_[np.zeros(n),1.],A,rhs,[clarabel.NonnegativeConeT(len(rhs))],st).solve()
        rec=dict(step=step,status=str(sol.status),accepted=None,attempts=[]);records.append(rec)
        if str(sol.status) not in ('Solved','AlmostSolved'):break
        dv=np.asarray(sol.x[:-1]).reshape(v.shape)
        for factor in (1.,.60,.36,.20,.12,.06,.03,.012,.005):
            trial=v+factor*dv;lip=guard(scene,trial)
            if lip>=.96:rec['attempts'].append([factor,lip,None]);continue
            residual=fine(trial);rec['attempts'].append([factor,lip,residual])
            if residual<best-3e-6:
                v=trial;best=residual;hist.append(v.copy());rec['accepted']=factor;break
        print('STEP',step,rec,best,flush=True)
        if rec['accepted'] is None:break
    s,u=grid(168,56,scene.L,.43);hs=np.linspace(0,.7,81)
    # Avoid keeping all large temporary six-jet tensors during the held pass.
    field=[assemble(scene,[h],s,u,v)[0][0] for h in hs];coarse=pa.pair_extrema(np.asarray(field))[0]
    j=np.argmax(coarse);sh,uh=grid(96,32,scene.L);tau=np.linspace(0,.7,57)
    bank=np.asarray([assemble(scene,[h],sh,uh,v,True)[3][0].reshape(96,32,6,3) for h in tau])
    np.savez_compressed('five-world-fields-followed-by-two-full-periodic-material-coordinates.npz',six=bank,phases=tau,
        parent=b['parent'],blend=b['blend'],scale=b['scale'],sites=b['sites'],world=b['final'],material=v,history=hist)
    out=dict(initial=initial,training_final=best,independent_max=float(coarse.max()),independent_material_point=[s[j]/scene.L,u[j]/TAU],all_time_uniform_gradient_bound=guard(scene,v),steps=records)
    with open('full-periodic-material-exchange-on-the-five-step-physical-torus.json','w') as f:json.dump(out,f)
    print('RESULT '+json.dumps({k:z for k,z in out.items() if k!='steps'}|{'accepted':[x['accepted'] for x in records]},separators=(',',':')))
if __name__=='__main__':main()

"""Four Cartesian pole degrees at each scale on the actual pair of changed worlds."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,sys
import numpy as np
from scipy.optimize import linprog
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import Paired,Material,World,Waist,TAU,registered,spline
from r940_enclose_the_actual_complete_waist_cap_jets_against_the_true_initial_metric_and_the_complete_arclength_inverse import Audit,dot3,bounds

powers=(3,8,24)
def closed_lip(mats):
    b=Fraction(0)
    for k,A in zip(powers,mats):
        b+=2*Fraction(2*k-2,2*k-1)**(k-1)*sum(abs(Fraction.from_float(float(x))) for x in A.flat)
    return b
def dot(a,b):return (a*b).sum(axis=1)
def det(a,b):return a[:,0]*b[:,1]-a[:,1]*b[:,0]
def polar(y,u,mats):
    e=np.column_stack((np.cos(u),np.sin(u)));f=np.column_stack((-e[:,1],e[:,0]));s=(1-y)*(1+y+y*y+y**3);v=np.zeros(e.shape,dtype=np.result_type(mats,float));vy=v.copy();vu=v.copy()
    for k,A in zip(powers,mats):
        h=4*k-4;v+=y[:,None]**h*(e@A.T);vy+=h*y[:,None]**(h-1)*(e@A.T);vu+=y[:,None]**h*(f@A.T)
    q=e+y[:,None]**4*v;qy=4*y[:,None]**3*v+y[:,None]**4*vy;qu=f+y[:,None]**4*vu
    h=2*dot(e,v)+y**4*dot(v,v);hy=2*dot(e,vy)+4*y**3*dot(v,v)+2*y**4*dot(v,vy);hu=2*(dot(f,v)+dot(e,vu))+2*y**4*dot(v,vu)
    g=1-s*h;g4=g**.25;gy=4*y**3*h-s*hy;gu=-s*hu
    Y=y*g4;U=u+np.arctan(det(e,q)/dot(e,q))
    J=np.stack((np.column_stack((g4+.25*y*gy/g4**3,det(q,qy)/dot(q,q))),np.column_stack((.25*y*gu/g4**3,det(q,qu)/dot(q,q)))),axis=1)
    return Y,U,J
def all_six(p,m,c,bank,coef,y,u,t):
    X=registered(p,m,c,y,u,t);X+=np.stack(spline(bank,y,u),axis=1)@coef
    return X
def check_K(root,wfile,jfile):
    arc,=root.rglob('true-015-material-waist-angular-brackets.npz');a=Audit(wfile,arc,jfile)
    for y,turn in [(Fraction(947,1024),Fraction(87,160)),(Fraction(1019,1024),Fraction(7,8)),(Fraction(1,1024),Fraction(9,10))]:
        k=np.array([round(4*a.n*turn)]);six,_=a.alljets(y,y,a.angular(k,k))
        P,Q=six[1:3];normal=[Q[1]*P[2]-Q[2]*P[1],Q[2]*P[0]-Q[0]*P[2],Q[0]*P[1]-Q[1]*P[0]];d=dot3(normal,normal)
        cur=(dot3(six[3],normal)*dot3(six[5],normal)-dot3(six[4],normal).square())/d.square()
        b=bounds(cur);print('DIRECTED ORIGINAL K',str(y),int(k[0]),4*a.n,b,flush=True)
        if (y==Fraction(947,1024) and b[1]>=0) or (y!=Fraction(947,1024) and b[0]<=0):raise ValueError('initial sign did not enclose')
class Disk:
    def __init__(self,root):
        wf,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');cf,=root.rglob('actual-joint-015-physical-and-material.npz');pf,=root.rglob('actual-common-rotated-two-cap-updates.npz');d=np.load(cf);z=np.load(pf)
        if str(z['source_sha'])!=hashlib.sha256(cf.read_bytes()).hexdigest():raise ValueError('unmatched actual parent')
        if len(z['increments'])!=2:raise ValueError('two accepted physical moves required')
        W=World(wf);self.p=Paired(W,Waist(W),d['world'],int(d['ns']),int(d['mm']));self.m=Material(int(d['material_radial']),int(d['material_angular']));self.c=d['material'];self.b=Material(int(z['bank_radial']),int(z['bank_angular']));self.co=(z['initial'],z['endpoint'])
        self.wf=wf;self.cf=cf
        p=self.p;u=np.array([0.,np.pi/2]);base=np.exp(1j*u)+np.exp(1j*np.outer(u,W.k))@W.H[-1,0];T=np.column_stack((base.real*p.scale[0],base.imag*p.scale[1],np.zeros(2)));self.poleL=np.linalg.inv(np.linalg.cholesky(T@T.T))
        b=p.bank;W1=(np.exp(1j*np.outer(u,b.mode))*np.where(b.cs,-1j,1)).real*(b.mode==1)
        V=(b.rad(np.array([1.]))[:,3:]@p.c)*W1*p.scale[b.ax]
        self.poleT=T+np.column_stack([V[:,b.ax==j].sum(1) for j in range(3)])
    def six(self,y,u,t):
        return all_six(self.p,self.m,self.c,self.b,self.co[int(bool(t))],y,u,t)
    def pole(self,mats):
        T=self.poleL@(np.eye(2)+mats.sum(axis=0)).T@self.poleT
        return T@T.T-np.eye(2)
    def L(self,y,u):
        P=self.six(y,u,0)[:,1:3];return np.linalg.inv(np.linalg.cholesky(P@P.swapaxes(1,2)))
    def matrix(self,y,u,L,mats,der=False):
        Y,U,J=polar(y,u,mats);s=self.six(Y,U,.15);T=s[:,1:3]
        t=L@J@T;R=t@t.swapaxes(1,2)-np.eye(2)
        if not der:return R
        columns=[]
        for v in np.eye(mats.size).reshape((-1,)+mats.shape):
            step=1e-25
            yp,up,jp=polar(y,u,mats+1j*step*v)
            dy=yp.imag/step;du=up.imag/step;dj=jp.imag/step
            dt=np.stack((s[:,3]*dy[:,None]+s[:,4]*du[:,None],s[:,4]*dy[:,None]+s[:,5]*du[:,None]),axis=1)
            w=L@(dj@T+J@dt);D=w@t.swapaxes(1,2);columns.append(D+D.swapaxes(1,2))
        return R,np.stack(columns,axis=-1)
class Stations:
    def __init__(self,d,y,u):
        Y,U=np.meshgrid(y,u,indexing='ij');self.y=Y.ravel();self.u=U.ravel();self.shape=Y.shape;self.L=np.concatenate([d.L(self.y[a:a+320],self.u[a:a+320]) for a in range(0,len(self.y),320)])
    def score(self,d,M):
        rows=[d.matrix(self.y[a:a+320],self.u[a:a+320],self.L[a:a+320],M) for a in range(0,len(self.y),320)]
        R=np.concatenate(rows);return np.abs(np.linalg.eigvalsh(R)).max(axis=1)
    def sites(self,d,M,ids):
        return d.matrix(self.y[ids],self.u[ids],self.L[ids],M,True)
def proposal(R,D,trust):
    vals,V=np.linalg.eigh(R);one=np.einsum('nip,nijc,njp->npc',V,D,V)
    A=np.concatenate((one[:,-1],-one[:,0]));b=np.r_[-vals[:,-1],vals[:,0]]
    result=linprog(np.r_[np.zeros(D.shape[-1]),1.],A_ub=np.column_stack((A,-np.ones(len(A)))),b_ub=b,bounds=[(-trust,trust)]*D.shape[-1]+[(0,None)],method='highs')
    return result.x[:-1].reshape(len(powers),2,2) if result.success else None
def run(root,out):
    out.mkdir(exist_ok=True);d=Disk(root);check_K(root,d.wf,d.cf)
    M=np.zeros((len(powers),2,2));y=np.unique(np.r_[0.,np.arange(12,22)/22,np.arange(38,65)/66,np.arange(371,512,3)/512,(np.arange(63)+.53)/63,1-2e-7]);u=TAU*(np.arange(85)+.373)/85
    h=Stations(d,y,u);v=h.score(d,M);pole=np.max(abs(np.linalg.eigvalsh(d.pole(M))));peak=max(pole,v.max());trust=.008;history=[]
    i=np.flatnonzero((h.y>.4)&(h.y<.96))[::211];r,dR=h.sites(d,M,i);w=np.cos(np.arange(M.size)+.5).reshape(M.shape);dd=2e-6
    fd=(d.matrix(h.y[i],h.u[i],h.L[i],M+dd*w)-d.matrix(h.y[i],h.u[i],h.L[i],M-dd*w))/(2*dd)
    err=float(np.max(abs(fd-np.einsum('nijc,c->nij',dR,w.ravel()))));print('TRUE TWO-WORLD DERIVATIVE',err,'START',peak,'POLE',pole,flush=True)
    if err>3e-6:raise ValueError('whole pullback derivative')
    for step in range(15):
        grid=v.reshape(h.shape);ids=set(np.argpartition(v,-160)[-160:]);ids.update((i*grid.shape[1]+a) for i,a in enumerate(grid.argmax(axis=1)));ids.update(np.argmax(grid,axis=0)*grid.shape[1]+np.arange(grid.shape[1]));ids=np.array(sorted(ids))
        R,D=h.sites(d,M,ids);rp=d.pole(M);pd=np.stack([(d.pole(M+1e-6*x)-d.pole(M-1e-6*x))/2e-6 for x in np.eye(M.size).reshape((-1,)+M.shape)],axis=-1)
        dm=proposal(np.concatenate((R,rp[None])),np.concatenate((D,pd[None])),trust)
        if dm is None:break
        for j in range(8):
            cand=M+2.**-j*dm
            if closed_lip(cand)>=Fraction(7,10):continue
            vv=h.score(d,cand);cp=float(np.max(abs(np.linalg.eigvalsh(d.pole(cand)))));px=max(cp,float(vv.max()))
            if px<peak-2e-8:
                M,v,peak=cand,vv,px;row=dict(step=step,peak=px,pole=cp,alpha=2.**-j,lip=float(closed_lip(M)));history.append(row);print('ACCEPTED TRUE POLE CHART',row,flush=True);np.savez_compressed(out/'actual-cartesian-pole-disk-on-two-changed-worlds.npz',matrices=M,powers=powers);trust=min(.012,1.1*trust);break
        else:
            trust*=.27
            if trust<2e-5:break
    f=Stations(d,np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7]),TAU*(np.arange(233)+.719)/233)
    v=f.score(d,M);j=v.argmax();end=dict(independent=float(max(v[j],np.max(abs(np.linalg.eigvalsh(d.pole(M)))))),spatial_peak=[float(f.y[j]),float(f.u[j])],pole=d.pole(M).tolist(),steps=len(history),lip_exact_numerator=str(closed_lip(M).numerator),lip_exact_denominator=str(closed_lip(M).denominator))
    print('FULL REFINED DISK',json.dumps(end),flush=True);(out/'actual-pole-chart-receipt.json').write_text(json.dumps(dict(history=history,final=end)))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))

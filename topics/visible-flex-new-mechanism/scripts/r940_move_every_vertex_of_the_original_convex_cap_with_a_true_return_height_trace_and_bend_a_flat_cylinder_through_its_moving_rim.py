"""Nonlinear fixed-edge cap and an arclength-registered smooth rim.

Each receiving polygon chord is held at its true initial value. A scalar bump
on each smooth arc adjusts the separate arclength without moving its endpoint
jets. The exact rectifying developable then has the original Euclidean collar
metric while its circumferential Jacobian stays positive.
"""
import json
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
import cap
L=cap.PERIOD
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
def peak(x):return float(np.max(abs(x),initial=0.))

def plsystem(x,edges,rim):
    x0=x.copy();nv=len(x);i,j=edges.T;l0=norm(x0[i]-x0[j]);n=len(rim)
    C=np.zeros((n+3,3*nv));C[np.arange(n),3*rim+1]=1
    C[n,3*rim]=1/n;C[n+1,3*rim+2]=1/n
    z=x0[rim]-x0[rim].mean(axis=0)
    C[n+2,3*rim]=z[:,2]/n;C[n+2,3*rim+2]=-z[:,0]/n;C=sp.csr_matrix(C)
    row=np.repeat(np.arange(len(i)),6)
    col=np.column_stack((3*i[:,None]+np.arange(3),3*j[:,None]+np.arange(3))).ravel()
    def op(x,desired):
        d=x[i]-x[j];l=norm(d);u=d/l[:,None]
        res=np.r_[l-l0,C@(x-desired).ravel()]
        H=sp.vstack((sp.csr_matrix((np.column_stack((u,-u)).ravel(),(row,col)),shape=(len(i),3*nv)),C),format='csc')
        return res,H
    return op

def solve(op,desired,guess):
    x=guess.copy();path=[]
    for it in range(24):
        f,G=op(x,desired);err=peak(f);path.append(err)
        if err<2e-12:return x,path
        dx=spsolve(G,-f).reshape(x.shape)
        if not np.all(np.isfinite(dx)):break
        for k in range(15):
            trial=x+2.**(-k)*dx
            if peak(op(trial,desired)[0])<err:
                x=trial;break
        else:break
    raise ArithmeticError(('cap edge-height equations',path))

class Fourier:
    def __init__(self,x):
        x=np.asarray(x);n=len(x);self.c=np.fft.rfft(x,axis=0)/n
        self.c[1:]*=2
        if n%2==0:self.c[-1]*=.5
        self.om=2j*np.pi*np.arange(len(self.c))/L
    def array(self,s,kmax):
        sh=s.shape;p=np.exp(s.ravel()[:,None]*self.om[None])
        return np.array([(p@(self.c*self.om[:,None]**k)).real.reshape(*sh,3) for k in range(kmax+1)])

class Original:
    def __init__(self,n,s):
        self.s=s;self.cell=L/n
        x,z,co,si,k,ks=cap.circle(s,0.)
        T=np.stack((co,co*0,si),axis=-1);N=np.stack((-si,si*0,co),axis=-1)
        rp=-22*64*si*co**63;rpp=-22*64*(co**64-63*si**2*co**62);rho=1/k
        kss=3*rp**2/rho**5-rpp/rho**4
        vec=lambda a,b:a[...,None]*b
        self.J=np.array([np.stack((x,np.full_like(s,1.34),z),axis=-1),T,vec(k,N),
                         vec(ks,N)-vec(k**2,T),vec(kss-k**3,N)-vec(3*k*ks,T)])
        mids=(np.arange(n)+.5)*self.cell
        _,_,c,t,_,_=cap.circle(mids,0.)
        self.normal=np.c_[-t,c*0,c]
        poly=np.polynomial.Polynomial([0.,1.])**6*np.polynomial.Polynomial([1.,-1.])**6*4096
        # Rows are disjoint cells. Include the right endpoint using the
        # correct left cell even when s is exactly a knot.
        self.t=(s-np.arange(n)[:,None]*self.cell)/self.cell
        self.D=np.array([poly.deriv(k)(self.t)/self.cell**k for k in range(5)])
    def field(self,dx,eta):
        corr=self.D[:,:,:,None]*eta[None,:,None,None]*self.normal[None,:,None,:]
        return self.J+dx+corr

def invariant(j):
    v,a,b,c=j[1:];vxa=np.cross(v,a);P=norm(v);Q=norm(vxa)
    H=Q/P**3;Qlog=dot(vxa,np.cross(v,b))/Q**2
    Hp=H*(Qlog-3*dot(v,a)/P**2);tau=dot(vxa,b)/Q**2
    tp=dot(vxa,c)/Q**2-2*tau*Qlog
    return P,H,-tau/H,(-tp/H+tau*Hp/H**2)/P

def smooth_rim(old,x,vel,phase,station,high,independent,probes):
    n=len(old);cell=L/n
    # Material endpoint velocities come from the genuine 384-site return.
    # Its literal samples are interpolated as a periodic analytic field.
    # Their derivatives between those sites define this new receiver.
    error=x-old-phase*vel[::len(vel)//n]
    curve=Fourier(vel); change=Fourier(error)
    evaluate=lambda v:phase*curve.array(v.s,4)+change.array(v.s,4)
    base=evaluate(station); weights=high
    root=station.J+base
    def price(e):
        v=root[1]+station.D[1,:,:,None]*e[:,None,None]*station.normal[:,None,:]
        speed=norm(v)
        return speed@weights-cell,(dot(v,station.normal[:,None,:])*station.D[1]/speed)@weights
    eta=np.zeros(n)
    for it in range(16):
        res,der=price(eta)
        if peak(res)<1e-13:break
        if np.min(abs(der))<1e-12:raise ArithmeticError(('arc derivative vanished',float(np.min(abs(der)))))
        step=-res/der
        for j in range(16):
            q=eta+2.**(-j)*step
            if peak(price(q)[0])<peak(res):eta=q;break
        else:raise ArithmeticError(('arc corrections',peak(res)))
    if peak(price(eta)[0])>2e-11:raise ArithmeticError(('arc lengths',peak(price(eta)[0])))
    fine,w=independent; independent_six=fine.field(evaluate(fine),eta)
    circle=probes.field(evaluate(probes),eta)
    P,H,q,qa=invariant(circle)
    N=np.cross(np.cross(circle[1],circle[2]),circle[1]);N/=norm(N)[:,:,None]
    T=circle[1]/P[:,:,None];V=np.cross(N,T)
    # Integrate the degree-79 Gauss projection of the actual speed once in
    # each cell for the reported material labels. The mathematical label is
    # the integral itself; the independent 48-node rule checks full arcs.
    nodes=2*fine.t[0]-1; leg=np.polynomial.legendre
    Pmat=leg.legvander(nodes,len(nodes)-1)
    coeff=(norm(independent_six[1])*(w/cell))@Pmat
    coeff*=2*np.arange(len(nodes))+1
    ant=leg.legint(coeff,axis=1)
    positions=leg.legvander(2*probes.t[0]-1,len(nodes))
    left=leg.legvander(np.array([-1.]),len(nodes))
    arc=(ant@(positions-left).T)*cell/2+np.arange(n)[:,None]*cell
    fields={};rows={}
    for d in (0.,.001,.005,.025,.10):
        jac=1+d*qa;X=circle[0]+d*(V+q[:,:,None]*T)
        normalcurv=N*H[:,:,None]/jac[:,:,None]
        fields[str(d)]=np.stack((X,V,T,q[:,:,None]**2*normalcurv,-q[:,:,None]*normalcurv,normalcurv),axis=2)
        rows[str(d)]=dict(min_jac=float(jac.min()),max_jac=float(jac.max()),
                         max_curvature=peak(H*(1+q*q)/jac) if np.min(jac)>0 else None)
    # Vertices and parameters in this output are physical. The fixed angular
    # material coordinate on a ruling is arclength plus d*q.
    arc_error=peak(norm(independent_six[1])@w-cell);node_error=peak(circle[0,:,0]-x)
    return dict(independent_arc_error=arc_error,rim_vertex_error=node_error,max_bump=peak(eta),
            min_speed=float(P.min()),min_kappa=float(H.min()),max_source_kappa=peak(H),
            max_abs_torsion_over_kappa=peak(q),max_abs_dq_darc=peak(qa),collars=rows),dict(jets=circle,
            independent_quadrature_jets=independent_six,independent_nodes=fine.s,independent_weights=w,
            q=q,q_arc=qa,cell_bumps=eta,raw_parameter=probes.s,material_rim_arc=arc,**{'offset_'+k:v for k,v in fields.items()})

def initial_geom(x,faces,initial):
    J=x[faces[:,1:]]-x[faces[:,0,None]];H=initial[faces[:,1:]]-initial[faces[:,0,None]]
    W=np.linalg.inv(np.linalg.cholesky(H@H.transpose(0,2,1)))
    dG=W@(J@J.transpose(0,2,1)-H@H.transpose(0,2,1))@W.transpose(0,2,1)
    N=np.cross(J[:,0],J[:,1]);area=norm(N);N/=area[:,None]
    support=N@x.T-dot(N,x[faces[:,0]])[:,None]
    return dict(all_face_gram=peak(np.linalg.eigvalsh(dG)),outward_support_violation=float(support.max()),
                minimum_oriented_area=float(np.min(dot(np.cross(J[:,0],J[:,1]),np.cross(H[:,0],H[:,1]))/norm(np.cross(H[:,0],H[:,1]))**2)))

def main():
    out=Path('out');out.mkdir(exist_ok=True);src=np.load('rim.npz')
    x0=src['xyz'];ri=src['rim'];faces=src['faces'];n=len(ri);cell=L/n
    op=plsystem(x0,src['edges'] if 'edges' in src else np.unique(np.sort(np.vstack([faces[:,[i,(i+1)%3]] for i in range(3)]),axis=1),axis=0),ri)
    def gauss(p):
        t,w=np.polynomial.legendre.leggauss(p)
        return Original(n,(np.arange(n)[:,None]+.5*(t+1)[None])*cell),w*cell/2
    station,w=gauss(48);fine,w2=gauss(80)
    probes=Original(n,(np.arange(n)[:,None]+np.arange(49)[None]/48)*cell)
    report={}
    for name in ('0-0','2-1'):
        frame=np.load('load-'+name+'.npz');cv=frame['cap_velocity'];vel=frame['curved_smooth_rim'][:,0]
        branch={};prev=x0.copy();previous=0.
        for t in (0.,.0001,.0005,.001,.002,.005,.01,.025,.05,.1):
            try:
                x,errors=solve(op,x0+t*cv,prev+(t-previous)*cv)
            except ArithmeticError as exc:
                branch[str(t)]={'cap_failed':str(exc)};break
            row=initial_geom(x,faces,x0);row['cap_residual']=errors[-1];row['cap_corrections']=len(errors)-1
            try:
                rim,fields=smooth_rim(x0[ri],x[ri],vel,t,station,w,(fine,w2),probes)
                row.update(rim);np.savez_compressed(out/(name+'-phase-'+str(t)+'.npz'),cap_xyz=x,cap_faces=faces,
                                        cap_rim=ri,rim_vertical_speed=cv[ri,1],**fields)
            except ArithmeticError as exc:row['curve_failed']=str(exc)
            branch[str(t)]=row;prev=x;previous=t
            print('TRUE_NONLINEAR_CAP_AND_LOCAL_FLAT_COLLAR',name,t,json.dumps(row),flush=True)
        report[name]=branch
        (out/'nonlinear-cap-and-local-collar.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()

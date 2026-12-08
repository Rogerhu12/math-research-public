"""Full periodic fixed-target structure equations and geometric projection from the genuine saved joint state."""
from pathlib import Path
import time
import json
import math
import numpy as np
from scipy.signal import resample
import r940_evaluate_the_fixed_nondiagonal_torus_cartan_connection_and_the_complete_periodic_gauss_codazzi_and_euclidean_monodromy_system as co
import r940_use_all_repaired_time_contacts_and_a_full_log_matrix_cone_to_move_the_registered_prescribed_area_torus_in_world_space as saved
fix=saved.fix;J=fix.joint;base=fix.base


class Parent:
    def __init__(self):
        self.m=saved.Changed()
        z=np.load(next(Path('true-joint').rglob('complete-guarded-matrix-cone-world-and-material-field.npz')))
        if int(z['parent'])!=48104077023 or not np.array_equal(z['time'],self.m.clock):raise ArithmeticError('wrong reconstructed parent state')
        self.m.C=z['new_world'];self.m.M=z['new_net'];self.m.cent=z['centers'];self.m.matrices=z['matrices'];self.m.wdir=z['normal'];self.m.rings=z['focal_centers']
        self.kn=self.m.clock
    def raw(self,h,p):
        m=self.m;B=J.net(p);C=saved.blend(m.clock,m.M,h);x=(p+B[:,0]@C)%1;D=np.eye(2)+B[:,1:3]@C
        w=m.transform(m.base.registered(h,x),h,saved.blend(m.clock,m.C,h));Y=w.copy();Y[:,1:3]=D@w[:,1:3]
        S=w[:,[3,4,4,5]].reshape(-1,2,2,3)
        Y[:,3:]=np.einsum('pai,pbj,pijd->pabd',D,D,S,optimize=True)[:,[0,0,1],[0,1,1]]+(B[:,3:]@C)@w[:,1:3]
        return Y

def shape(W):
    T=W[:,1:3];nn=np.cross(T[:,0],T[:,1]);nn/=np.linalg.norm(nn,axis=1)[:,None]
    U=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    h=np.einsum('pid,pd->pi',W[:,3:],nn)[:,[0,1,1,2]].reshape(-1,2,2);s=U@h@U.swapaxes(1,2)
    return s[:,[0,0,1],[0,1,1]].T.ravel()

def fourier(z):
    return np.fft.fftn(z,axes=(0,1))/(z.shape[0]*z.shape[1])

def f_eval(C,p):
    n,m=C.shape[:2];k=np.fft.fftfreq(n)*n;l=np.fft.fftfreq(m)*m
    X=np.exp(2j*np.pi*p[:,:1]*k);Z=np.exp(2j*np.pi*p[:,1:]*l);ret=[]
    for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        v=np.tensordot(X*(2j*np.pi*k)**i,C,axes=(1,0));ret.append(np.einsum('pl,pld->pd',Z*(2j*np.pi*l)**j,v,optimize=True).real)
    return np.stack(ret,axis=1)

def anchors(W,sys,h,first,last,marks):
    p=sys.p;r=base.shape_data(W)[0];used=[]
    for i in np.argsort(r):
        if used and r[i]>.97:break
        if all(np.linalg.norm((p[j]-p[i]+.5)%1-.5)>.07 for j in used):used.append(i)
        if len(used)>=8:break
    distant=[]
    _,far=base.far_sets(W,5)
    for rad,i,j,op in far:
        if np.linalg.norm((p[i]-p[j]+.5)%1-.5)>.08:
            distant.extend([p[i],p[j]])
    if first:
        di=base.diameter_pairs(W[:,0],5)[0];distant.extend(p[np.asarray(di).ravel()].tolist())
    if first or last:distant.extend(marks.tolist())
    return p[used],np.array(distant).reshape(-1,2)

def pin(C,curves,points):
    n,m=C.shape[:2];k,l=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(m)*m,indexing='ij');k=k.ravel();l=l.ravel()
    rows=[]
    for pts,ords in ((curves,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))),(points,((0,0),))):
        for q in pts:
            ex=np.exp(2j*np.pi*(k*q[0]+l*q[1]))
            for i,j in ords:rows.append(ex*(2j*k/n)**i*(2j*l/m)**j)
    if not rows:return C,0.
    A=np.asarray(rows);inv=1/(1+(.21*k*k+.31*l*l)**2);W=inv[:,None]*A.T.conj()
    vv=C.reshape(-1,3);rhs=(A@vv).real;G=(A@W).real
    out=vv-W@(np.linalg.pinv(G,rcond=2e-12,hermitian=True)@rhs)
    return out.reshape(C.shape),float(abs(A@out).max())

def price(m,h,p,L):
    W=m.raw(h,p);v=np.linalg.eigvalsh((L@W[:,1:3])@(L@W[:,1:3]).swapaxes(1,2))
    return [float(abs(np.log(v)).max()),float(abs(v-1).max()),float(np.mean(np.log(v)**2))]

def up(x,n,m,nn,mm):
    return resample(resample(x.reshape(3,n,m),nn,axis=1),mm,axis=2).real.ravel()

class Movie:
    def __init__(self,par,knots,C):
        self.par=par;self.kn=knots;self.C=C;self.scale=1.
    def raw(self,h,p):
        z=self.par.raw(h,p)
        return z+self.scale*f_eval(saved.blend(self.kn,self.C,h),p) if self.scale else z

def main():
    tic=time.monotonic();par=Parent();metric=co.target.Metric();n,m=33,23
    t=np.linspace(par.kn[0],par.kn[-1],5);sys=co.System(metric,n,m);fine=co.System(metric,63,43);pot=[];sh=[];logs=[]
    for i,h in enumerate(t):
        W=par.raw(h,sys.p);st=shape(W);x,it=sys.optimize(st,9)
        if i==0:
            v,J0,_=sys.residual(st,st,True);d=np.random.default_rng(92817).normal(size=len(st))*.012
            q=2e-5;left=sys.residual(st+q*d,st,False)[0];right=sys.residual(st-q*d,st,False)[0]
            error=float(np.max(abs((left-right)/(2*q)-J0@d)))
            if error>3e-5:raise ArithmeticError(('period/Codazzi/Gauss derivative failed',error))
        z,rot=co.rotate_frame(W,x,sys);f=r=0.;curves,pts=anchors(W,sys,h,i==0,i+1==len(t),par.m.base.ms)
        C,mis=pin(fourier(z),curves,pts);pot.append(C);sh.append(x.reshape(3,n,m));xh=up(x,n,m,fine.n,fine.m);sthi=up(st,n,m,fine.n,fine.m)
        log=dict(h=float(h),initial_training=sys.residual(st,st,False)[2],final_training=sys.residual(x,st,False)[2],
                 initial_held=fine.residual(sthi,sthi,False)[2],final_held=fine.residual(xh,sthi,False)[2],iteration=it,
                 periodic_frame=rot,retained_focal_anchors=len(curves),retained_contact_points=len(pts),anchor_scaled_jet_error=mis)
        logs.append(log);print('GENUINE SHAPE FIELD',h,log['initial_held'],log['final_held'],rot,flush=True)
    movie=Movie(par,t,np.stack(pot));q=fix.pts(77,39,.37,.62);p=fix.pts(91,49,.157,.557);L=par.m.base.metric(p)
    ts=np.unique(np.r_[t,np.linspace(t[0],t[-1],25)]);baseW=[par.raw(h,q) for h in ts];baseMet=[par.raw(h,p) for h in ts]
    duq=[f_eval(saved.blend(t,movie.C,h),q) for h in ts];dup=[f_eval(saved.blend(t,movie.C,h),p) for h in ts]
    mark0=[par.raw(h,par.m.base.ms)[:,0] for h in (t[0],t[-1])];dmark=[f_eval(C,par.m.base.ms)[:,0] for C in (pot[0],pot[-1])]
    audit=[]
    for a in (0.,1.,.5,.25,.125,.0625,.03125,.015625):
        spec=[];geom=[]
        for j,h in enumerate(ts):
            w=baseMet[j]+a*dup[j];u=L@w[:,1:3];ev=np.linalg.eigvalsh(u@u.swapaxes(1,2));spec.append([abs(np.log(ev)).max(),abs(ev-1).max(),np.mean(np.log(ev)**2)])
            w=baseW[j]+a*duq[j];r=base.shape_data(w)[0].min();far,_=base.far_sets(w,2);geom.append([r,far.min()])
        tab=np.array(spec);g=np.array(geom);D=base.diameter_pairs((baseW[0]+a*duq[0])[:,0],3)[1]
        macro=base.macro([u+a*v for u,v in zip(mark0,dmark)],par.m.base.weights)
        audit.append(dict(a=a,log=float(tab[:,0].max()),relative=float(tab[:,1].max()),rms=float(np.sqrt(tab[:,2].mean())),
                          D=float(D),focal=float(g[:,0].min()),remote=float(g[:,1].min()),macro=float(macro)))
    ok=[z for z in audit if z['D']<=saved.DMAX and min(z['focal'],z['remote'])>=saved.R and z['macro']>=.3*saved.DMAX+.01]
    best=min(ok or [audit[0]],key=lambda z:z['log']);movie.scale=best['a']
    out=dict(mesh=[n,m],held_mesh=[fine.n,fine.m],unique_actual_shape_solves=len(t),real_gn_steps=sum(sum(int(z[-1]>0) for z in x['iteration']) for x in logs),
            held_Gauss_rms_initial=max(x['initial_held'][2] for x in logs),held_Gauss_rms_final=max(x['final_held'][2] for x in logs),
            held_Codazzi_rms_initial=max(x['initial_held'][0] for x in logs),held_Codazzi_rms_final=max(x['final_held'][0] for x in logs),
            initial=auditsafe(audit[0]),best_on_finite_geometry=auditsafe(best),frechet_error=error,seconds=time.monotonic()-tic)
    np.savez_compressed('five-genuine-periodic-shape-fields-and-their-fourier-world-increments.npz',shape=np.asarray(sh),time=t,world_increment=np.asarray(pot),selected_alpha=best['a'],
                  joint_parent=48108074928,spatial_shape=[n,m])
    Path('genuine-cartesian-world-return-after-both-periods-and-all-gauss-codazzi-equations.json').write_text(json.dumps(dict(summary=out,shapes=logs,all_scales=audit)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
def auditsafe(z):return z
if __name__=='__main__':main()

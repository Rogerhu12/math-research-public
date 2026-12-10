"""One actual complete cap movie with the initial circumferential Gram restored on a fixed annulus."""
from pathlib import Path
from types import SimpleNamespace
import json
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from r940_replace_the_obstructed_terminal_waist_by_a_positive_rotated_ellipse_support_while_keeping_the_actual_initial_sphere_and_macro_marks import ChangedWaist
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import FinalPair,Points,disk_jets
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import normalized as from_disk
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import normalized,weights,price
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import raw
from r940_reconstruct_one_periodic_cartesian_cap_from_the_squared_radius_frame_and_exchange_all_new_physical_curvature_feet import cutoff
TAU=2*np.pi
R=.206213

class Initial:
    def __init__(self,root):
        f,=root.rglob('actual-distributed-global-two-cap-fields.npz')
        self.pair=FinalPair(root,f);p=self.pair.d.p;z=np.zeros(6)
        self.M=SimpleNamespace(S=SimpleNamespace(p=p),offset=0.,end=0.,q=0.,F=SimpleNamespace(offset=z,anchor=0.,speed=z))
        self.q=0.;self.p=p
    def world(self,y,u):
        n=len(y);v=[]
        for i in range(0,n,192):
            Y=y[i:i+192];U=u[i:i+192];pt=Points(self.p,Y,U)
            xy,P,Q,A,B,C=disk_jets(pt,self.pair.d,slice(None))
            X,T,H=self.pair.jets(Y,U,positions=True)
            v.append(from_disk(X[0],T[0],H[0],np.stack((P,Q),axis=1),np.stack((A,B,C),axis=1)))
        A=np.concatenate(v);return A,A,weights(self.p,y)

class FromInitialWaist(ChangedWaist):
    def rim(self,u,s,with_angle=False):
        if s:return super().rim(u,s,with_angle)
        p=self.p;u=np.asarray(u)%TAU
        C=p.scale[0]*np.stack([p.w.curve(u,k) for k in range(3)],axis=1)
        return (C,u+np.angle(C[:,0]*np.exp(-1j*u))) if with_angle else C

def dot(x,y):return np.einsum('...i,...i->...',x,y)

def Spline(v):
    n=len(v);kn=TAU*np.arange(n+1)/n
    return CubicSpline(kn,np.concatenate((v,v[:1])),bc_type='periodic')

class Arc:
    def __init__(self,X):
        Y,U,YY,YU,UU=np.moveaxis(X[:,1:],1,0)
        speed=np.linalg.norm(U,axis=1);T=U/speed[:,None];vy=dot(T,YU)
        Ty=YU-T*vy[:,None];Tu=(UU-T*dot(T,UU)[:,None])/speed[:,None]
        inner=dot(Ty,Ty)/speed-dot(Tu,YY)
        self.p=Spline(np.c_[speed,vy,inner]).antiderivative();self.off=self.p(0)
        self.edge=dot(T[0],YY[0]);self.L=self.p(TAU)-self.off
        self.center=np.mean(X[:,[0,1,3]],axis=0)
        if self.L[0]<=0 or speed.min()<=0:raise ValueError('nonregular latitude')
    def fraction(self,u):return (self.p(u)[:,0]-self.off[0])/self.L[0]
    def jets(self,u,X):
        A,Ay,Ayy=(self.p(u)-self.off).T
        speed=np.linalg.norm(X[:,2],axis=1);T=X[:,2]/speed[:,None]
        Ayy=Ayy+dot(T,X[:,3])-self.edge
        L,Ly,Lyy=self.L
        v=A/L;vy=(Ay-Ly*v)/L;vb=speed/L
        return np.stack((v,vy,vb,(Ayy-2*Ly*vy-Lyy*v)/L,(dot(T,X[:,4])-Ly*vb)/L,dot(T,X[:,5])/L),axis=1)

class At:
    def __init__(self,W,rim,y,u,s):
        self.W=W;self.rim=rim;self.y=y;self.u=u;self.s=s;self.n=len(u)
        Y,U=np.meshgrid(y,u,indexing='ij');self.ys=Y.ravel();self.us=U.ravel()
        self.initial,_,self.w=W.world(self.ys,self.us)
        self.base=rim.map(self.initial,self.w,s)
        self.X0=raw(self.w,self.initial).reshape(len(y),len(u),6,3)
        self.X=raw(self.w,self.base).reshape(self.X0.shape)
    def evaluate(self,angles):
        y=self.ys;u=angles.ravel();X0,_,w=self.W.world(y,u)
        return raw(w,self.rim.map(X0,w,self.s)).reshape(self.X.shape)
    def transform(self,alpha):
        if self.s==0 or alpha==0:return self.base
        Y=self.y;lu=len(self.u);rows=[]
        c,cy,cyy=cutoff(Y,.012,.055);v,vy,vyy=cutoff(Y,.89,.965)
        mask=alpha*c*(1-v);dm=alpha*(cy*(1-v)-c*vy);ddm=alpha*(cyy*(1-v)-2*cy*vy-c*vyy)
        for j in range(len(Y)):
            if mask[j]==0:rows.append(None);continue
            A=Arc(self.X0[j]);B=Arc(self.X[j]);P=A.jets(self.u,self.X0[j]);lo=np.zeros(lu);hi=np.full(lu,TAU)
            for _ in range(50):
                t=(lo+hi)/2;h=B.fraction(t)-P[:,0];hi=np.where(h>=0,t,hi);lo=np.where(h<0,t,lo)
            t[0]=0.
            if np.max(abs(B.fraction(t)-P[:,0]))>3e-10:raise ArithmeticError('incomplete material inverse on latitude')
            g=A.L[0]/B.L[0];gy=(A.L[1]-g*B.L[1])/B.L[0];gyy=(A.L[2]-g*B.L[2]-2*gy*B.L[1])/B.L[0]
            rows.append((B,P,t,g,gy,gyy))
        target=np.stack([r[2] if r else self.u for r in rows]);Xfull=self.evaluate(target)
        chosen=self.u[None,:]+mask[:,None]*(target-self.u[None,:])
        Xchosen=Xfull if np.all(mask==1.) else self.evaluate(chosen)
        output=[]
        for j,r in enumerate(rows):
            if r is None:output.append(self.X[j]);continue
            B,P,t,g,gy,gyy=r;Q=B.jets(t,Xfull[j]);a=mask[j];b=dm[j];c=ddm[j]
            D=Q[:,2]
            fy=(P[:,1]-Q[:,1])/D;fu=P[:,2]/D
            fyy=(P[:,3]-Q[:,3]-2*Q[:,4]*fy-Q[:,5]*fy*fy)/D
            fyu=(P[:,4]-Q[:,4]*fu-Q[:,5]*fy*fu)/D;fuu=(P[:,5]-Q[:,5]*fu*fu)/D
            hh=1+a*(g-1);hy=b*(g-1)+a*gy;hyy=c*(g-1)+2*b*gy+a*gyy
            yy=(b*(t-self.u)+a*fy)[:,None];uu=(1+a*(fu-1))[:,None]
            y2=(c*(t-self.u)+2*b*fy+a*fyy)[:,None];yu=(b*(fu-1)+a*fyu)[:,None];u2=(a*fuu)[:,None]
            Z=Xchosen[j];C,Cy,Cyy=B.center
            X=Z[:,0]-C;V=Z[:,1]+Z[:,2]*yy-Cy;T=Z[:,2]*uu
            W=Z[:,3]+2*Z[:,4]*yy+Z[:,5]*yy**2+Z[:,2]*y2-Cyy
            VT=Z[:,4]*uu+Z[:,5]*yy*uu+Z[:,2]*yu;TT=Z[:,5]*uu**2+Z[:,2]*u2
            output.append(np.stack((C+hh*X,Cy+hy*X+hh*V,hh*T,
                        Cyy+hyy*X+2*hy*V+hh*W,hy*T+hh*VT,hh*TT),axis=1))
        return normalized(self.w,np.concatenate(output))

def measure(B,X,balls):
    g=B.initial[:,1:3]@B.initial[:,1:3].transpose(0,2,1)
    L=np.linalg.inv(np.linalg.cholesky(g));T=L@X[:,1:3]
    rel=T@T.transpose(0,2,1)-np.eye(2)
    value,k,shape=price(np.stack((B.initial,X)),R,balls)
    m=(B.ys>=.055)&(B.ys<=.89)
    angular=dot(X[:,2],X[:,2])/g[:,1,1]-1
    i=np.argmax(abs(np.linalg.eigvalsh(rel)).max(axis=1))
    ret=dict(time=B.s,gram=float(value['peak']),focus=float(max(value['focal'])),support=float(min(value['support'])),
             interior_angular=float(max(abs(angular[m]))),gram_hot=[float(B.ys[i]),float(B.us[i])])
    if balls:ret.update(ordinary=max(a[0] for a in value['held_ordinary_and_opposite']),opposite=min(a[1] for a in value['held_ordinary_and_opposite']))
    return ret

def score(rows):
    return max(z['gram'] for z in rows)+.5*max(0.,max(z['focus'] for z in rows)-.998)+max(0.,R-min(z['support'] for z in rows))

def independently_check_a_ring_jet(W,rim,n):
    # Differentiate the actual position at fixed material u by independent centered physical evaluations.
    y0=.417123;h=7.e-5
    ys=np.array([y0-h,y0-h/2,y0,y0+h/2,y0+h])
    B=At(W,rim,ys,TAU*np.arange(n)/n,.68);X=raw(B.w,B.transform(1.)).reshape(len(ys),n,6,3)
    diag=[]
    for step,l,r in ((h,0,4),(h/2,1,3)):
        d=(X[r,:,0]-X[l,:,0])/(2*step);dd=(X[r,:,0]+X[l,:,0]-2*X[2,:,0])/step**2
        diag.append([float(np.max(abs(d-X[2,:,1])/(1+abs(X[2,:,1])))),float(np.max(abs(dd-X[2,:,3])/(1+abs(X[2,:,3]))))])
    return diag

def main(root,aux,out):
    W=Initial(root);f,=aux.rglob('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')
    selected=json.loads(f.read_text())['selected'];rim=FromInitialWaist(W,selected['params'])
    active=rim.terminal.weights>0;rim.terminal.angles=rim.terminal.angles[active];rim.terminal.weights=rim.terminal.weights[active]
    out.mkdir(exist_ok=True);rec=dict(selected_waist=selected,construction='initial 114 physical world on the full unit interval',trials={});file=out/'true-latitude-length-and-clock-on-the-full-new-waist-sphere.json'
    Y=np.unique(np.r_[0.,.012,.055,.89,.965,.9999998,(np.arange(18)+.41)/18]);u=TAU*np.arange(65)/65
    rec['independent_position_jet']={str(n):independently_check_a_ring_jet(W,rim,n) for n in (129,513)}
    file.write_text(json.dumps(rec));print('INDEPENDENT DERIVATIVES OF THE RETURNED RING POSITIONS',rec['independent_position_jet'],flush=True)
    amps=(0.,.25,.5,.75,1.)
    for phase in (0.,.2,.4,.6,.8,1.):
        B=At(W,rim,Y,u,phase)
        for a in amps:
            rows=rec['trials'].setdefault(a,[]);rows.append(measure(B,B.transform(a),False))
        file.write_text(json.dumps(rec));print('EXACTLY INTEGRABLE RING-LENGTH WORLD TRIAL',phase,[rec['trials'][a][-1] for a in amps],flush=True)
    best=min(amps,key=lambda a:score(rec['trials'][a]))
    rec['selected_amplitude']=best;rec['independent']=[]
    Y=np.unique(np.r_[0.,.012,.055,.89,.965,.9999998,(np.arange(26)+.683)/26]);u=TAU*np.arange(129)/129
    for phase in np.linspace(0.,1.,13):
        B=At(W,rim,Y,u,float(phase));row={str(a):measure(B,B.transform(a),True) for a in set((0.,best,1.))}
        rec['independent'].append(row);file.write_text(json.dumps(rec));print('INDEPENDENT ENTIRE CAP RING WORLD',phase,row,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

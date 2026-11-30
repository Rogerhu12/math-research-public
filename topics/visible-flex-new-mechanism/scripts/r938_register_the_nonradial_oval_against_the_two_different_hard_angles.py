"""All material edges of a nonradial line and exact orthogonal registration at the chosen material point."""
from itertools import product
import numpy as np
from scipy.spatial.transform import Rotation
from r938_full_closed_spherical_directrix_and_two_actual_wings import RL,RR,SL,SR,U,TWOPI,hardends
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate
from r938_nonconical_oval_and_two_implicit_material_derivatives import functions,inverse_value,safe

def norm(x):return np.linalg.norm(x,axis=-1)
def data(theta,coef):
    lam,a,k,kt,h,z,X,Y,sn,cs=functions(theta,coef);r0=(RL+RR)/2
    unitT=np.column_stack((-h*cs,-h*sn,z));V=np.column_stack((-sn,cs,0*theta))
    N=np.cross(unitT,V)
    return dict(center=(-U*r0)*np.column_stack((X,Y,0*theta)),T=unitT,V=V,
                N=N,H=unitT-k[:,None]*V,lam=lam,k=k,kt=kt/a,n=z/a,theta=theta)

def along(l,r):
    r0=(RL+RR)/2;w=-U;k=l['k'];a=np.arctan(k);delta=a-np.arcsin(r0/r*np.sin(a))
    v=(r0*r0-r*r)/(r0+np.sqrt(r*r+(r*r-r0*r0)*k*k))
    J=w*r0+v*(U*(1+k*k)-l['kt'])
    if np.any(J<=0):raise ValueError('nonpositive complete ruling Jacobian')
    return (l['center']+v[:,None]*l['H'],l['lam']+delta/w,
            np.cos(delta)[:,None]*l['T']-np.sin(delta)[:,None]*l['V'],
            np.sin(delta)[:,None]*l['T']+np.cos(delta)[:,None]*l['V'],
            (1+k*k)*l['n']/J,v)

def source(coef,c):
    r=RL-(c['s0']-SL);t=inverse_value(np.array([c['oval_roll']]),r,coef)
    P,p,T,V,*_=along(data(t,coef),r)
    return P[0],T[0],V[0]

def matrix(c,fr):
    P,T,V=fr
    a=np.array(c['T']);n=np.array(c['source_normal'])
    R=np.stack((T,V,np.cross(T,V))).T@np.stack((a,np.cross(n,a),n))
    return R if c['parity']==1 else R@(np.eye(3)-2*np.outer(n,n))

def rays(c,theta,fre=None):
    coef=np.asarray(c['oval_coeff']);safe(coef)
    l=data(theta,coef);L,pL,_,_,kl,_=along(l,RL);R,pR,_,_,kr,_=along(l,RR)
    A,B=hardends(pL+c['p0']-c['oval_roll'])[0],hardends(pR+c['p0']-c['oval_roll'])[1]
    C=fre if fre is not None else source(coef,c)
    M=matrix(c,C);P=np.array(c['source'])
    ll=(L-C[0])@M+P;rr=(R-C[0])@M+P;n=c['parity']*l['N']@M
    return ll,rr,n,A,B,np.maximum(abs(kl),abs(kr))

def metrics(c,theta):
    X,Y,n,A,B,k=rays(c,theta);H=Y-X;W=np.array(c['target']);D=c['diameter_hint']
    def dist(offset):
        z=W-X+offset*n
        f=np.clip(np.sum(z*H,axis=-1)/np.sum(H*H,axis=-1),0,1)
        return norm(z-f[:,None]*H)
    a=norm(X-A);b=norm(Y-B);m=dist(0);inn=dist(.1*D)
    v=np.stack((a/1.25-1,b-1,.3*D-m,.4*D-inn,.1*D*k-1))
    return v,dict(left_chord_max=float(max(a)),right_chord_max=float(max(b)),
           point_clearance_min=float(min(m)),inward_center_clearance_min=float(min(inn)),
           ruling_curvature_max=float(max(k)))

def refine(c,x):
    c=dict(c);n=len(c['oval_coeff'])
    c['oval_coeff']=(np.asarray(c['oval_coeff'])+x[:n]).tolist()
    Q=Rotation.from_rotvec(x[n:n+3]).as_matrix()
    c['T']=(Q@c['T']).tolist();c['source_normal']=(Q@c['source_normal']).tolist()
    return c

def offers(region,cfg):
    den=region['scale']
    group=next(b for b in region['branches'] if b['branch']=='outside')
    specs=group['examples_satisfying_selected_inequalities'][:4]
    theta=np.arange(cfg['samples'])*TWOPI/cfg['samples']
    poss=[];tried=0;branches=[]
    for coeff in cfg['oval_starts']:
        coef=np.array(coeff);safe(coef);l=data(theta,coef)
        L,pL,_,_,_,_=along(l,RL);R,pR,_,_,_,_=along(l,RR)
        for ds,roll,p0 in product(cfg['label_offsets'],cfg['oval_origin_angles'],np.arange(8)*np.pi/4):
            part=dict(s0=float(SL+ds),p0=float(p0),oval_roll=roll,oval_coeff=coeff)
            center,T,V=source(coef,part)
            A,B=hardends(pL+p0-roll)[0],hardends(pR+p0-roll)[1]
            raw=np.vstack(((L-center)/1.25,R-center))
            for slot,(_,box,tag) in enumerate(specs):
                xyz=np.array([int(x[0])/den for x in box]);D=xyz[3]
                for flip in (-1.,1.):
                    W=xyz[:3]*np.array([flip,1.,1.])
                    for beta in (np.pi/4,np.pi/2,np.pi):
                        P=rotate(W,-beta);target=np.vstack(((A-P)/1.25,B-P))
                        u,_,vh=np.linalg.svd(raw.T@target);det=np.linalg.det(u@vh)
                        for sign in (-1,1):
                            M=(u*np.array((1.,1.,sign*det)))@vh
                            x=(L-center)@M+P;y=(R-center)@M+P;H=y-x
                            n=(sign*l['N'])@M
                            def miss(wanted,offset):
                                q=W-x+offset*n;t=np.clip(np.sum(q*H,axis=1)/np.sum(H*H,axis=1),0,1)
                                return wanted-float(np.min(norm(q-t[:,None]*H)))
                            maximum=max(float(max(norm(x-A))/1.25-1),float(max(norm(y-B))-1),
                                miss(.3*D,0),miss(.4*D,.1*D))
                            t=T@M;nn=np.cross(t,V@M)
                            c={**part,'source':P.tolist(),'target':W.tolist(),'T':t.tolist(),'parity':sign,
                               'source_normal':nn.tolist(),'phase_radians':float(beta),'slot':slot,
                               'diameter_hint':float(D),'opening_registration_loss':maximum}
                            poss.append((maximum,c));tried+=1
    poss.sort(key=lambda z:z[0])
    for score,c in poss:
        if any(c['slot']==d['slot'] and c['s0']==d['s0'] and
               c['phase_radians']==d['phase_radians'] and c['parity']==d['parity'] for d in branches):continue
        branches.append(c)
        if len(branches)==cfg['n_best_registrations']:break
    return branches,tried

"""Develop closed space sections of exact length from finite unit tangent spectra and independent body velocities."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r938_distribute_the_true_bishop_bend_through_both_arms_and_move_nonround_sections_on_the_entire_sphere_movie as b
import r938_move_both_true_spines_and_noncircular_sections_while_preserving_the_entire_material_latitude_length_at_every_time as wide

NCTRL=3*3*10+6
EYE=np.eye(3)
V_ANGLE=2*np.pi*np.arange(17)/17
TANGENT=np.stack([-np.sin(V_ANGLE),np.cos(V_ANGLE),0*V_ANGLE],axis=-1)
MM=np.arange(1,8)
GEN=np.array([[[0.,0,0],[0,0,-1],[0,1,0]],[[0.,0,1],[0,0,0],[-1,0,0]],[[0.,-1,0],[1,0,0],[0,0,0]]])


def times(z,t):
    return (np.array([(1-t)**2,2*t*(1-t),t*t])@z[:-6].reshape(3,-1)).reshape(3,10)


def rot(angle,j):
    A=GEN[j];x=angle[...,None,None]
    return EYE+np.sin(x)*A+(2*np.sin(x/2)**2)*(A@A)


def rot2(angles,j):
    x,dx,ddx=angles;A=GEN[j];R=rot(x,j)
    return (R,(R@A)*dx[:,None,None],(R@A)*ddx[:,None,None]+(R@A@A)*(dx*dx)[:,None,None])


def prod(A,B):
    a,d,dd=A;c,e,ee=B
    return (a@c,d@c+a@e,dd@c+2*d@e+a@ee)


def conjugated(k,angles):
    N=rot(k*V_ANGLE,2)
    M=prod(rot2(angles[:,: ,0],0),rot2(angles[:,:,1],1))
    return tuple(N[None]@x[:,None]@np.swapaxes(N,-2,-1)[None] for x in M)


def tangents(c):
    A=conjugated(3,c[:,:,:2]);B=conjugated(4,c[:,:,2:4])
    return np.stack([(q@TANGENT[None,:,:,None])[...,0] for q in prod(B,A)])


def pr(z,t,s,p,second=False):
    cs=wide.modes(s)@times(z,t)
    fields=p.jets(s);F,Fq,Fqq=fields.T;F=F-np.pi/2
    pat=wide.modes(s)
    phi=np.stack([F,np.sin(2*F),np.sin(4*F),0*s+1,pat[0,:,0],pat[0,:,2]])
    p1=np.stack([Fq,2*Fq*np.cos(2*F),4*Fq*np.cos(4*F),0*s,pat[1,:,0],pat[1,:,2]])
    p2=np.stack([Fqq,2*Fqq*np.cos(2*F)-4*Fq**2*np.sin(2*F),
        4*Fqq*np.cos(4*F)-16*Fq**2*np.sin(4*F),0*s,pat[2,:,0],pat[2,:,2]])
    psi,dpsi,ddpsi=[-(t-.5)*(z[-6:]@v) for v in [phi,p1,p2]]
    k,kp=b.curvature(s);zs,r,zp,rp,zpp,rpp=b.shape(s)
    v=cs[0,:,4:7].copy();v[:,2]+=zp
    w=cs[0,:,7:].copy();w+=np.stack([k*np.sin(psi),k*np.cos(psi),t*Fq+dpsi],axis=-1)
    if not second:return v,w
    vp=cs[1,:,4:7].copy();vp[:,2]+=zpp
    wp=cs[1,:,7:].copy();wp+=np.stack([kp*np.sin(psi)+k*np.cos(psi)*dpsi,kp*np.cos(psi)-k*np.sin(psi)*dpsi,t*Fqq+ddpsi],axis=-1)
    return cs[:,:,:4],v,w,vp,wp,r,rp,rpp


class Station:
    def __init__(self,s,u,p):
        self.s=s;self.u=u;self.p=p
        x=(u[:,None]-V_ANGLE[None,:])[...,None]*MM
        self.map=[(2*np.sum(np.sin(x)/MM,axis=-1))/17,(1+2*np.sum(np.cos(x),axis=-1))/17,
                  -2*np.sum(MM*np.sin(x),axis=-1)/17]

    def read(self,z,t,full=False):
        c,v,w,vp,wp,r,rp,rpp=pr(z,t,self.s,self.p,True)
        T=tangents(c)
        take=lambda B,A:np.einsum('ij,sjk->sik',B,A,optimize=True)
        P,E,Eu=take(self.map[0],T[0]),take(self.map[1],T[0]),take(self.map[2],T[0])
        Ps=take(self.map[0],T[1])
        r,rp,rpp=[x[:,None,None] for x in (r,rp,rpp)]
        Q=r*P;Qq=rp*P+r*Ps;Qu=r*E
        vv,ww=v[:,None],w[:,None]
        V=vv+np.cross(ww,Q)+Qq
        dot=lambda x,y:np.sum(x*y,axis=-1)
        a=dot(V,V);bb=dot(V,Qu);cc=dot(Qu,Qu)
        I=np.stack([a,bb,bb,cc],axis=-1).reshape(-1,2,2)
        if not full:return I
        Qqq=rpp*P+2*rp*Ps+r*take(self.map[0],T[2]);Quq=rp*E+r*take(self.map[1],T[1])
        A=vp[:,None]+np.cross(ww,vv)+np.cross(wp[:,None],Q)+np.cross(ww,np.cross(ww,Q))+2*np.cross(ww,Qq)+Qqq
        B=np.cross(ww,Qu)+Quq;D=r*Eu
        J=np.stack([Q,V,Qu,A,B,D])
        return I,J,float(np.max(abs(cc-np.square(r[...,0]))/np.maximum(np.square(r[...,0]),1e-22))),float(np.max(abs(T[0].mean(axis=1))))


def hat(w):
    return np.einsum('si,ijk->sjk',w,GEN)


def se(v,w):
    th=np.linalg.norm(w,axis=1);H=hat(w);H2=H@H
    f=np.sinc(th/np.pi);g=.5*np.sinc(th/(2*np.pi))**2
    h=(1-f)/np.maximum(th*th,1e-15)
    small=th<.002;h[small]=1/6-th[small]**2/120+th[small]**4/5040
    A=np.tile(np.eye(4),(len(th),1,1));A[:,:3,:3]=EYE+f[:,None,None]*H+g[:,None,None]*H2
    A[:,:3,3]=((EYE+g[:,None,None]*H+h[:,None,None]*H2)@v[:,:,None])[:,:,0]
    return A


def poses(z,t,s,p,dh):
    edges=np.unique(np.r_[s,0.,b.ARM,-b.ARM,b.CUT,-b.CUT,b.POLE,-b.POLE,p.edges,
                          wide.CENTER-wide.WIDTH,wide.CENTER+wide.WIDTH])
    nodes=np.unique(np.concatenate([np.linspace(a,c,max(2,int(np.ceil((c-a)/dh))+1)) for a,c in zip(edges[:-1],edges[1:])]))
    d=np.diff(nodes);mid=(nodes[1:]+nodes[:-1])/2;k=np.sqrt(3)/6
    vm,wm=pr(z,t,mid-k*d,p);vp,wp=pr(z,t,mid+k*d,p)
    A=.25+k;B=.25-k
    P=se((A*vm+B*vp)*d[:,None],(A*wm+B*wp)*d[:,None])@se((B*vm+A*vp)*d[:,None],(B*wm+A*wp)*d[:,None])
    out=np.empty((len(nodes),4,4));iz=np.searchsorted(nodes,0.);out[iz]=np.eye(4)
    for i in range(iz,len(d)):out[i+1]=out[i]@P[i]
    for i in range(iz-1,-1,-1):
        A=P[i];inv=np.eye(4);inv[:3,:3]=A[:3,:3].T;inv[:3,3]=-A[:3,:3].T@A[:3,3]
        out[i]=out[i+1]@inv
    return out[np.searchsorted(nodes,s)],out[[0,-1],:3,3]


def layout(n,m,shift,p):
    s=np.unique(np.r_[np.linspace(-b.POLE,b.POLE,n+2)[1:-1],b.ARM,-b.ARM,b.CUT,-b.CUT,p.edges,
                      wide.CENTER,wide.CENTER-wide.WIDTH,wide.CENTER+wide.WIDTH])
    return Station(s,b.TAU*(np.arange(m)+shift)/m,p)

def initial_bound(z,p,cx):
    s=np.unique(np.r_[np.linspace(-b.POLE,b.POLE,465),b.ARM,-b.ARM,b.CUT,-b.CUT,p.edges,0.])
    # At a pole the true normalized tangent is still defined in the body;
    # this read only uses Q and its radial limit.
    W=Station(s,b.TAU*np.arange(113)/113,p)
    J=W.read(z,0.,True)[1];R,_=poses(z,0.,s,p,.021)
    X=(R[:,:3,:3]@J[0].transpose(0,2,1)).transpose(0,2,1)+R[:,:3,3][:,None]
    X=X.reshape(-1,3);center=np.array([cx,0.,0.]);best=float('inf')
    for i in range(15):
        d=np.linalg.norm(X-center,axis=1);j=np.argmax(d)
        if d[j]<best:best=float(d[j])
        center=center+(X[j]-center)/(9+i)
    row=times(z,0.);base=np.sum(np.linalg.norm(row[:,4:7],axis=1))+1
    fs=np.pi/p.mass;dv=.5*(fs*(abs(z[-6])+2*abs(z[-5])+4*abs(z[-4]))+
                          3*(abs(z[-2])+abs(z[-1]))/min(wide.WIDTH))
    spin=1/b.R+dv+np.sum(np.linalg.norm(row[:,7:],axis=1))
    # A zero-mean primitive of a bounded periodic field has norm at most pi/2 times the bound.
    # (1-x^2)^4 has |derivative|<2.0 on [-1,1]; 3 is used here.
    section_rate=np.sum(3*abs(row[:,:4])/wide.WIDTH[:,None])
    max_speed=base+spin*np.pi*b.A/2+np.pi*(1+b.A*section_rate)/2
    D=2*(best+max_speed*np.max(np.diff(s))/2+np.pi*b.A/113)
    return float(D),float(2*best),float(max_speed)


def certify_angles(z,ts,s,p,floor):
    W=Station(s,b.TAU*np.arange(65)/65,p)
    I=np.stack([W.read(z,t) for t in ts]).reshape(len(ts),len(s),65,2,2)
    rr=b.shape(s)[1][:,None];E=I[...,0,0];B=I[...,0,1]/rr
    A=(E[0]+E[-1])/2;C=(B[0]+B[-1])/2;dE=E-A;dB=B-C
    def test(eps):
        trial=[]
        for sg in [-1.,1.]:
            g=eps*(eps*A+sg*dE)-(eps*C+sg*dB)**2
            h=np.fft.rfft(g,axis=-1)/65
            # Every row is an actual trigonometric polynomial of degree at most 28.
            tail=2*np.sum(abs(h[...,29:]),axis=-1);h=h[...,:29]
            fine=np.fft.irfft(h*768,n=768,axis=-1)
            cur=2*np.sum(abs(h)*np.arange(29)**2,axis=-1)
            trial.append(np.min(fine,axis=-1)-cur*(b.TAU/768)**2/8-tail-3e-10)
        return float(np.min(trial))
    lo=0.;hi=max(.01,floor+.004)
    while test(hi)<0:hi=1.25*hi+.01
    for _ in range(15):
        mid=(lo+hi)/2
        if test(mid)>=0:hi=mid
        else:lo=mid
    return float(hi),float(test(hi))


def check(W,z,ts,cx,dh,angular=False):
    D,Dsample,speed=initial_bound(z,W.p,cx)
    fields=[W.read(z,t,True) for t in ts];I=np.stack([f[0] for f in fields]);_,ev,_=b.comparison(I)
    balls=[-1.,-1.];rows=[];tip=[]
    for j,(t,(_,Y,ge,debt)) in enumerate(zip(ts,fields)):
        Z,ends=poses(z,t,W.s,W.p,dh);tip.append(float(np.linalg.norm(ends[1]-ends[0])))
        X,S,U,SS,SU,UU=Y;X=(Z[:,:3,:3]@X.transpose(0,2,1)).transpose(0,2,1)+Z[:,:3,3][:,None]
        X=X.reshape(-1,3);v=np.cross(U,S);v/=np.linalg.norm(v,axis=-1)[...,None]
        n=(Z[:,:3,:3]@v.transpose(0,2,1)).transpose(0,2,1).reshape(-1,3)
        J=np.stack([S,U],axis=-1);G=(np.swapaxes(J,-2,-1)@J).reshape(-1,2,2)
        II=np.stack([np.sum(v*y,axis=-1) for y in [SS,SU,UU]],axis=-1).reshape(-1,3)
        k=b.el.profiles.eigen(II,np.stack([G[:,0,0],G[:,0,1],G[:,1,1]],axis=1));r=D/10
        tree=cKDTree(np.vstack([X,ends]));bd=[]
        for a,sg in enumerate([-1.,1.]):
            d,idx=tree.query(X+sg*r*n,k=2);near=np.where(idx[:,0]==np.arange(len(X)),d[:,1],d[:,0])
            # The regular poles have axial normal given by the endpoint body frame.
            po,_=poses(z,t,np.array([-b.POLE,b.POLE]),W.p,dh)
            pn=po[:,:3,2]*np.array([[-1],[1]])
            d,idx=tree.query(ends+sg*r*pn,k=2)
            pn_dist=np.where(idx[:,0]==len(X)+np.arange(2),d[:,1],d[:,0])
            bd.append(float(r-min(near.min(),pn_dist.min())));balls[a]=max(balls[a],bd[-1])
        rows.append([float(np.max(abs(ev[j]-1))),float(np.max(np.abs(np.asarray(k)))),*bd,ge,debt])
    ar=certify_angles(z,ts,W.s,W.p,max(q[0] for q in rows)) if angular else None
    return dict(error=float(np.max(abs(ev-1))),angular_polynomial_bound=ar,minimum=float(ev.min()),
                curv=max(q[1] for q in rows),balls=balls,D0=D,initial_sample_ball=Dsample,initial_speed_bound=speed,
                macro=(tip[-1]-tip[0])/2,hausdorff=(tip[-1]-D)/2,pole_chords=tip,frames=rows)


def end_linearization(z,t,p):
    s=np.unique(np.r_[np.linspace(-b.POLE,b.POLE,175),p.edges,b.ARM,-b.ARM,0.,-b.CUT,b.CUT])
    F,P=poses(z,t,s,p,.026);C=F[:,:3,3];R=F[:,:3,:3]
    d=P[1]-P[0];l=np.linalg.norm(d);d=d/l
    refp,refw=pr(z,t,s,p);dest=np.where((s>=0)[:,None],P[1],P[0])-C
    grad=[]
    for i in range(len(z)):
        zz=z.copy();zz[i]+=2e-6;pp,ww=pr(zz,t,s,p)
        u=(R@(pp-refp)[:,:,None])[:,:,0]+np.cross((R@(ww-refw)[:,:,None])[:,:,0],dest)
        # The spatial anchoring at s=0 assigns a separate endpoint integral to each half.
        up= s>=0;down=s<=0;f=u@d
        # At the common center the endpoint-specific lever changes.  Use the left lever on its own interval.
        k0=np.searchsorted(s,0.);f0=f[k0];f[k0]=(R[k0]@(pp[k0]-refp[k0])+np.cross(R[k0]@(ww[k0]-refw[k0]),P[0]-C[k0]))@d
        left=np.trapezoid(f[down],s[down]);f[k0]=f0
        grad.append((left+np.trapezoid(f[up],s[up]))/2e-6)
    return float(l),np.array(grad)


def solve(W,z,ts,prev):
    I=np.stack([W.read(z,t) for t in ts]);G,ev,V=b.comparison(I)
    er=abs(ev-1).ravel();order=np.argsort(er);idx=np.unique(np.r_[order[-740:],order[::max(1,len(er)//550)]])
    tt,ii,which=np.unravel_index(idx,ev.shape);v=V[tt,ii,:,which];val=ev[tt,ii,which];sg=np.sign(val-1)
    n=len(z);col=[]
    for j in range(n):
        zz=z.copy();zz[j]+=2e-6;Iv=np.stack([W.read(zz,t) for t in ts])
        d=Iv[tt,ii]-I[tt,ii]-val[:,None,None]*((Iv[0,ii]+Iv[-1,ii])/2-G[ii])
        col.append(sg*np.einsum('ni,nij,nj->n',v,d,v)/2e-6)
    c0,d0=end_linearization(z,0.,W.p);c1,d1=end_linearization(z,1.,W.p)
    A=np.stack(col,axis=1);m=len(idx)
    AA=np.block([[A,np.zeros((m,n)),-np.ones((m,1))],
                 [-(d1-d0)[None,:]/2,np.zeros((1,n)),np.zeros((1,1))],
                 [np.eye(n),-np.eye(n),np.zeros((n,1))],[-np.eye(n),-np.eye(n),np.zeros((n,1))]])
    bounds=[]
    for j in range(n):
        v=.068 if j>=n-6 else (.041 if j%10<4 else .045 if j%10<7 else .026)
        bounds.append((-v,v))
    opt=linprog(np.r_[z*0,np.full(n,.0028),1.],A_ub=AA,
                b_ub=np.r_[-er[idx],(c1-c0)/2-.30*prev['D0']-.035,np.zeros(2*n)],
                bounds=bounds+[(0,None)]*n+[(0,None)],method='highs')
    if not opt.success:raise RuntimeError(opt.message)
    return opt.x[:n],float(np.max(er)),float(opt.x[-1])

def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);wide.setup(cfg['front'])
    p=b.Phase(cfg['width'],np.pi);ts=np.linspace(0,1,9)
    _,cx,_=b.base_budget()
    z=np.zeros(NCTRL);z[-6]=.29
    coef=z[:-6].reshape(3,3,10)
    coef[:,1,0]=[.065,.032,-.052];coef[:,0,3]=[-.039,.009,.046]
    coef[:,2,2]=[-.038,.013,-.024];coef[:,0,4]=[-.007,.005,.009]
    hold=layout(*cfg['guard'],.163,p)
    prev=check(hold,z,ts,cx,.027)
    result=dict(initial=prev,time=list(ts),start_center=cx,steps=[],section_degree=7,frame_conjugations=[3,4],
                physical_modes=['two Euler angles at k=3','two Euler angles at k=4','three center velocities','three rotation velocities'],
                field_definition='centered finite primitive of the exactly closed unit tangent at each latitude and time')
    def save():(out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda a:a.item())+'\n')
    slim=lambda q:{k:v for k,v in q.items() if k not in ['frames','pole_chords']}
    print('TWOROT_INITIAL',json.dumps(slim(prev)),flush=True);save()
    for j in range(cfg['stages']):
        work=layout(*cfg['work'],.121+.129*j,p);step,old,linear=solve(work,z,ts[::2],prev)
        pick=None;best=prev['error'];trials=[]
        for amp in [1.,.58,.3,.14,.066]:
            cand=z+amp*step;val=check(hold,cand,ts,cx,.027)
            ok=bool(val['curv']*val['D0']*.1<.999 and max(val['balls'])<2e-7 and val['macro']>.30*val['D0']+.009 and val['hausdorff']>.015)
            trials.append([amp,ok,val['error'],val['curv'],max(val['balls']),val['D0'],val['macro'],val['hausdorff']])
            if ok and val['error']<best-1e-8:pick=cand,val;best=val['error']
        if pick is not None:z,prev=pick
        row=dict(j=j,old=old,linear=linear,trials=trials,accepted=bool(pick is not None),error=prev['error'],controls=z.tolist(),direction=step.tolist())
        result['steps'].append(row);save()
        print('TWOROT_STEP',json.dumps({k:v for k,v in row.items() if k not in ['direction','controls']},default=lambda x:x.item()),flush=True)
    result['controls']=z.tolist()
    result['held']=[check(layout(*ll,shift,p),z,ts,cx,hh,True)
                    for ll,shift,hh in zip(cfg['held'],[.207,.449],[.017,.010])]
    print('TWOROT_HELD',json.dumps([slim(q) for q in result['held']],default=lambda x:x.item()),flush=True);save()
    np.savez_compressed(out/'recover.npz',control=z,body_times=ts,center=wide.CENTER,width=wide.WIDTH,
                        finite_tangent_angles=V_ANGLE,body_frame_nodes=cfg['held'])

if __name__=='__main__':main()

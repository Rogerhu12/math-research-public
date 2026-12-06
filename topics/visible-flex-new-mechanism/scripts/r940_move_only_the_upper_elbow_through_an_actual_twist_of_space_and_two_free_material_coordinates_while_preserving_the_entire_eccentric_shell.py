"""Full upper shape and material continuation with the same eccentric bottom disk, positive roll, and elbow entrance."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.optimize import least_squares

import entire
import joint
import matches
import move
import waves


# Scalar jets in the two actual material parameters (x,u).
def field(v):
    j=np.zeros((len(v),6));j[:,0]=v
    return j


def mul(f,g):
    x,a,b,c,d,e=f.T;y,h,i,j,k,l=g.T
    return np.column_stack([x*y,a*y+x*h,b*y+x*i,c*y+2*a*h+x*j,
                            d*y+a*i+b*h+x*k,e*y+2*b*i+x*l])


def unary(f,v,g,h):
    x,a,b,c,d,e=f.T
    return np.column_stack([v,g*a,g*b,g*c+h*a*a,g*d+h*a*b,g*e+h*b*b])


def sin(f):
    x=f[:,0];return unary(f,np.sin(x),np.cos(x),-np.sin(x))


def cos(f):
    x=f[:,0];return unary(f,np.cos(x),-np.sin(x),-np.cos(x))


def shift(f,c):
    g=f.copy();g[:,0]+=c;return g


def smooth(f):
    s=np.clip(f[:,0],0.,1.);v,d,dd=entire.quintic(s)
    return unary(f,v,d,dd)


def pulse(f):
    s=np.clip(f[:,0],0.,1.);h=s*(1-s);p=1-2*s
    return unary(f,64*h**3,192*h**2*p,384*h*p*p-384*h**2)


def eval_native(o,x,u):
    # This domain begins strictly inside the elbow. The full unchanged part
    # and true uncovered entrance collar are joined outside this function.
    xx=x[:,0];seg=np.clip(np.searchsorted(o.edges[1:],xx,side='right'),3,5)
    t=np.clip((xx-o.edges[seg])/o.lengths[seg],0.,1.)
    A,B=o.body.nose.curve(t);e=o.body.nose.eps;L=o.body.nose.length
    z=np.minimum(t,1-t)/e
    p=np.minimum(1.,z);rate=L*p**2*(3-2*p);dr=L*6*p*(1-p)/e*np.where(t<.5,1.,-1.)
    left=e*p**3*(1-p/2)
    angle=np.where(t<e,L*left,np.where(t>1-e,np.pi/2-L*left,L*(t-e/2)))
    co=np.cos(angle);si=np.sin(angle)
    end=t>1-e;co[end]=np.sin(L*left[end]);si[end]=np.cos(L*left[end])
    cu=np.cos(u[:,0]);su=np.sin(u[:,0]);Z=np.zeros((len(xx),6,3))
    ex=entire.EX;ez=entire.EZ;ey=entire.EY
    def ext(v):return v[:,None]
    ix=seg==3
    if ix.any():
        T=ext(si[ix])*ex+ext(co[ix])*ez;n=ext(co[ix])*ex-ext(si[ix])*ez
        V=ext(cu[ix])*n+ext(su[ix])*ey;W=-ext(su[ix])*n+ext(cu[ix])*ey
        kap=rate[ix]/o.lengths[3];kp=dr[ix]/o.lengths[3]**2;h=1-o.a*kap*cu[ix]
        center=ext(o.R*B[ix])*ex+ext(o.body.zv+o.cfg['vertical']+o.R*A[ix])*ez
        Z[ix]=np.stack([center+o.a*V,ext(h)*T,o.a*W,ext(h*kap)*n-ext(o.a*kp*cu[ix])*T,
                        ext(o.a*kap*su[ix])*T,-o.a*V],axis=1)
    ix=seg>=4
    if ix.any():
        y=seg[ix]==5; c=np.where(y,o.xe+o.cfg['horizontal']+o.rn*A[ix],o.xe+xx[ix]-o.edges[4])
        r=np.where(y,o.a-o.rn*B[ix],o.a);cp=np.where(y,co[ix],1.);rp=np.where(y,-si[ix],0.)
        cpp=np.where(y,-si[ix]*rate[ix]/o.lengths[5],0.);rpp=np.where(y,-co[ix]*rate[ix]/o.lengths[5],0.)
        V=-ext(cu[ix])*ez+ext(su[ix])*ey;W=ext(su[ix])*ez+ext(cu[ix])*ey
        Z[ix]=np.stack([ext(c)*ex+o.ze*ez+ext(r)*V,ext(cp)*ex+ext(rp)*V,ext(r)*W,
                        ext(cpp)*ex+ext(rpp)*V,ext(rp)*W,-ext(r)*V],axis=1)
    P=Z[:,1].copy();Q=Z[:,2].copy();H=Z[:,3:].copy();J=Z.copy()
    for j in [1,2]:J[:,j]=ext(x[:,j])*P+ext(u[:,j])*Q
    for k,i,j in [(3,1,1),(4,1,2),(5,2,2)]:
        J[:,k]=ext(x[:,k])*P+ext(u[:,k])*Q+ext(x[:,i]*x[:,j])*H[:,0]+ext(u[:,i]*u[:,j])*H[:,2]
        J[:,k]+=ext(x[:,i]*u[:,j]+x[:,j]*u[:,i])*H[:,1]
    return J


def body_map(o,Z,c):
    Z=waves.move_upper(o,Z,c[14:16],(field,mul,shift,smooth,unary))
    theta,span,rho_weight,swell,upper_scale,dx,dy,dz=c[:8]
    X,Y,H=Z.transpose(2,0,1)
    z0=o.body.zv+o.cfg['vertical']+.022
    height=shift(H,-z0);rad2=shift(mul(X,X)+mul(Y,Y),-o.a**2)
    w=smooth(height/span);entrance=smooth(height/.32)
    f=mul(entrance,smooth((height+rho_weight*rad2)/span))
    a=-theta*f; co=cos(a);si=sin(a)
    level=shift(upper_scale*w+4*swell*mul(w,shift(-w,1)),1)
    xx=mul(level,mul(co,X)-mul(si,Y))+dx*w
    yy=mul(level,mul(si,X)+mul(co,Y))+dy*w
    return np.stack([xx,yy,H+dz*w],axis=2)


class Grid:
    def __init__(self,o,b,ng,na,offset):
        self.o=o;self.b=b;mesh=o.layout(ng,na,offset);self.x0=o.edges[3]+.03
        self.x1=o.edges[5]+.57*o.lengths[5];self.span=self.x1-self.x0
        # Keep every original site that can change under the two material clocks or actual ambient map.
        ix=mesh.x>o.edges[3]
        self.x=field(np.repeat(mesh.x[ix],na));self.x[:,1]=1
        self.u=field(np.tile(mesh.u,ix.sum()));self.u[:,2]=1
        self.upper_reference=eval_native(o,self.x,self.u)
        true=o.sample(mesh.x[ix],mesh.u).reshape(-1,6,3)
        self.native_residual=float(np.max(abs(true-self.upper_reference)))
        if self.native_residual>3.e-8:raise ValueError(('true native jet restoration',self.native_residual))
        self.lower=o.sample(mesh.x[~ix],mesh.u).reshape(-1,6,3)
        self.y0=np.vstack([self.upper_reference,self.lower])
        self.static=move.outside(o,na,offset)
        self.m=SimpleNamespace(h=np.linalg.norm(self.y0[:,1],axis=1),p=np.linalg.norm(self.y0[:,2],axis=1))
        self.allmesh=SimpleNamespace(h=np.r_[self.m.h,np.linalg.norm(self.static[:,1],axis=1)],
            p=np.r_[self.m.p,np.linalg.norm(self.static[:,2],axis=1)])
        P,N=matches.marked(o,b,0.);self.mark=np.zeros((len(P),6,3));self.mark[:,0]=P
    def read(self,c):
        x,u=self.x,self.u;v=shift(x,-self.x0)/self.span;q=pulse(v)
        h=shift(c[9]*cos(u)+c[10]*sin(u),c[8])
        x1=x+self.span*mul(q,h)
        q1=pulse(shift(x1,-self.x0)/self.span)
        u1=u+mul(q1,shift(c[12]*cos(u)+c[13]*sin(u),c[11]))
        Y=body_map(self.o,np.vstack([eval_native(self.o,x1,u1),self.lower]),c)
        mark=body_map(self.o,self.mark,c)[:,0]
        return Y,matches.witness(self.b,mark),mark
    def report(self,c,full=True):
        Y,room,M=self.read(c)
        dat=joint.basic(Y,self.m);e=dat[8];k=dat[6]
        if full:stats=move.measured(np.vstack([Y,self.static]),self.allmesh,.9854)
        else:stats=[np.max(abs(e)),np.max(abs(k)),0.]
        return dict(gram=float(stats[0]),curvature=float(stats[1]),balls=float(stats[2]),
            marked_room=float(room[0]),unmarked_room=float(room[1]),native_check=self.native_residual),Y,M
    def objective(self,c,terminal):
        Y,room,_=self.read(c);x=joint.basic(Y,self.m);e=x[8];k=x[6]
        # The signed Gram eigenvalues and actual focal residuals enter jointly.
        # Fiducial penalties guard both material and unmarked motion in the terminal frame.
        h=np.r_[e.ravel(),2*np.maximum(abs(k).ravel()*.9854-1,0.)]
        scale=max(np.max(abs(h)),1.)
        return np.r_[h*(abs(h)/scale+.1),4*max(0.,-room[0])*np.sqrt(len(e))*terminal,
                      4*max(0.,-room[1])*np.sqrt(len(e))*terminal,.12*c[3:]]


def point_jets(o,xa,ua,c):
    x=field(xa);x[:,1]=1.;u=field(ua);u[:,2]=1.
    lo=o.edges[3]+.03;L=o.edges[5]+.57*o.lengths[5]-lo
    q=pulse(shift(x,-lo)/L);x1=x+L*mul(q,shift(c[9]*cos(u)+c[10]*sin(u),c[8]))
    u1=u+mul(pulse(shift(x1,-lo)/L),shift(c[12]*cos(u)+c[13]*sin(u),c[11]))
    return body_map(o,eval_native(o,x1,u1),c)


def jet_check(o,c):
    xa=o.edges[3]+np.array([.123,.251,.462,.704,.883])*o.lengths[3]
    ua=np.array([.31,1.13,2.32,3.17,5.51]);h=2e-6;Y=point_jets(o,xa,ua,c)
    dx=(point_jets(o,xa+h,ua,c)-point_jets(o,xa-h,ua,c))/(2*h)
    du=(point_jets(o,xa,ua+h,c)-point_jets(o,xa,ua-h,c))/(2*h)
    diffs=[dx[:,0]-Y[:,1],du[:,0]-Y[:,2],dx[:,1]-Y[:,3],du[:,1]-Y[:,4],
           dx[:,2]-Y[:,4],du[:,2]-Y[:,5]]
    e=float(np.max(abs(np.array(diffs))))
    if e>6.e-5:raise ValueError(('upper material and ambient six-jet FD',e))
    return e


def shape_at(t,terminal):
    c=terminal.copy();c[0]*=t;c[3:]*=t
    return c


def upper_disk_response(o,c,nr,na,modes):
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import splu
    # This is the actual same MATERIAL entrance boundary in each world. Its
    # positions can change by the continued lower-harmonic field. All angular nodes
    # at the true pole represent one point. Compute energy in native labels.
    cuts=np.unique(np.r_[o.edges[3:],o.edges[3]+np.array([.024,.976])*o.lengths[3],
                         o.edges[5]+np.array([.024,.976])*o.lengths[5],
                         np.linspace(o.edges[3],o.edges[-1],nr+1)])
    z=np.arange(len(cuts));a=np.arange(na);du=2*np.pi/na
    radial,angle=np.meshgrid(z[:-1],a,indexing='ij');ii=radial.ravel();jj=angle.ravel()
    pole=(len(cuts)-1)*na
    nodes=np.column_stack([ii*na+jj,ii*na+(jj+1)%na,np.minimum((ii+1)*na+jj,pole),
                           np.minimum((ii+1)*na+(jj+1)%na,pole)])
    dx=np.diff(cuts)[ii];A=np.zeros((len(ii),4,4))
    for ga in (0.5-np.sqrt(1/12),0.5+np.sqrt(1/12)):
        for gb in (0.5-np.sqrt(1/12),0.5+np.sqrt(1/12)):
            x=field(cuts[ii]+ga*dx);x[:,1]=1;u=field((jj+gb)*du);u[:,2]=1
            Y=body_map(o,eval_native(o,x,u),c);P=Y[:,1:3];G=P@P.swapaxes(1,2)
            Q=np.linalg.inv(G)*np.sqrt(np.linalg.det(G))[:,None,None]
            B=np.empty((len(ii),4,2));B[:,:,0]=np.array([gb-1,-gb,1-gb,gb])/dx[:,None]
            B[:,:,1]=np.array([ga-1,1-ga,-ga,ga])/du
            A+=(B@Q@B.swapaxes(1,2))*(dx*du/4)[:,None,None]
    I=np.broadcast_to(nodes[:,:,None],A.shape);J=np.broadcast_to(nodes[:,None,:],A.shape)
    T=coo_matrix((A.ravel(),(I.ravel(),J.ravel())),shape=(pole+1,pole+1)).tocsc()
    u=a*du;f=np.stack([fun(k*u) for k in range(1,modes+1) for fun in (np.cos,np.sin)],axis=1)
    q=splu(T[na:,na:]).solve(-(T[na:,:na]@f))
    U=f.T@(T[:na,:na]@f+T[:na,na:]@q);U=(U+U.T)/2
    shift=np.roll(f,-1,axis=0);B=(f+shift).T@(shift-f)/2
    L=B@np.linalg.solve(U,B.T);L=(L+L.T)/2
    return U,L


def compare_energies(o,times,q,out):
    from scipy.linalg import eigvalsh
    for nr,na in [(34,48),(53,71)]:
        U0,L0=upper_disk_response(o,shape_at(0.,q),nr,na,5);layers=[]
        for v in times:
            t=v['time']
            U,L=(U0,L0) if not t else upper_disk_response(o,np.array(v['parameters']),nr,na,5)
            ratios=[float(eigvalsh(L,U0)[-1]),float(eigvalsh(L0,U)[-1])]
            e=max(0.,(max(ratios)-1)/(max(ratios)+1))
            v.setdefault('numerical_boundary_energy',[]).append(dict(radial=nr,angle=na,
                      ratios=ratios,common_metric_tolerance=e))
            layers.append((U,L));print('UPPER_ONLY_FREE_POLE_FULL_BOUNDARY_RESPONSES',nr,na,t,ratios,e,flush=True)
        np.savez_compressed(out/f'upper-energy-{nr}-{na}.npz',pairs=np.array(layers),U0=U0,L0=L0)


def run(cfg,inp,natural,out):
    out.mkdir(parents=True,exist_ok=True);o=entire.Body(cfg['body']);bound=waves.install(o,natural)
    print('TRUE_RADIAL_CLAMPED_SEED_AND_AMBIENT_BUDGET',json.dumps(bound),flush=True)
    b=next(i for i in json.loads(next(inp.rglob('three-rigid-invariant-spatial-motion-budgets.json')).read_text())
           if i['case']==cfg['case'])
    work=Grid(o,b,1,19,.247);held=Grid(o,b,3,37,.739);finer=Grid(o,b,4,53,.397)
    lo=np.array([2.1,.67,-.1,-.24,-.22,-1.6,-1.6,-.22,-.044,-.044,-.044,-.85,-.28,-.28,-1.,-1.])
    hi=np.array([3.13,2.8,.95,.24,.22,1.6,1.6,.65,.044,.044,.044,.85,.28,.28,1.,1.])
    proposals=[]
    for c0 in cfg['seeds']:
        c=np.array(c0[:8]+[0.]*6+c0[8:]);before=held.report(c)[0]
        ret=least_squares(lambda p:work.objective(p,True),c,bounds=(lo,hi),max_nfev=cfg['calls'],
                          ftol=3e-6,xtol=1e-7,gtol=1e-7,x_scale='jac')
        for tag,p in [('initial',c),('optimized',ret.x)]:
            wh=held.report(p)[0];fh=finer.report(p)[0]
            proposals.append((p,wh,fh,tag,ret.nfev))
        print('ACTUAL_UPPER_ONLY_SHAPE',json.dumps(dict(seed=c0,before=before,
              coefficients=ret.x.tolist(),held=proposals[-1][1],independent=proposals[-1][2])),flush=True)
    def quality(row):
        c,h,f,tag,num=row;return max(h['gram'],f['gram'],4*max(0.,max(h['curvature'],f['curvature'])*.9854-1),
            100*max(0.,-h['marked_room'],-h['unmarked_room']))
    best=min(proposals,key=quality);q=best[0];states=[];check=jet_check(o,q)
    print('UPPER_ONLY_BOTH_MATERIAL_AND_PHYSICAL_FULL_JET_CHECK',check,flush=True)
    for t in cfg['times']:
        c=shape_at(t,q);r,Y,M=held.report(c);s,Z,ZM=finer.report(c)
        np.savez_compressed(out/f'upper-only-whole-surface-{t:.5f}.npz',parameters=c,
                  held=Y,independent=Z,measured=M,independent_witnesses=ZM)
        states.append(dict(time=t,parameters=c.tolist(),held=r,independent=s))
        print('ACTUAL_UPPER_ONLY_CONTINUATION',t,json.dumps(s),flush=True)
    compare_energies(o,states,q,out)
    np.savez_compressed(out/'same-eccentric-reference-and-full-rigid-patches.npz',held=held.y0,
        held_static=held.static,independent=finer.y0,independent_static=finer.static,
        held_x=held.x[:,0],held_u=held.u[:,0],independent_x=finer.x[:,0],independent_u=finer.u[:,0])
    (out/'actual-heavy-shoulder-with-the-entire-bottom-fixed.json').write_text(json.dumps(dict(
        trials=[dict(coeff=p.tolist(),held=h,independent=i,stage=tag,calls=n) for p,h,i,tag,n in proposals],
        selected=best[0].tolist(),full_jet_check=check,clamped_budget=bound,states=states),indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]),Path(sys.argv[4]))

"""True upper-cap yaw by a positive mixture of center sections with whole-area and material derivatives."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r939_twist_the_actual_wide_outer_sections_rotate_the_hard_spindle_and_close_the_whole_physical_area_before_reading_the_material_metric_and_both_rolling_sides as outer
import r939_fit_the_induced_initial_metric_and_two_material_maps_by_true_shape_derivatives_of_the_outer_flow_graph_and_both_rolling_ball_contacts as reg
from r939_develop_the_true_outer_two_jet_in_anisotropic_orbit_coordinates_from_a_center_support_without_inverting_outer_height import Orbit,fields,compose

receiver=outer.receiver
PER=2*np.pi


def rotate(W,angle):
    return outer.lift(outer.xy(W)*np.exp(1j*angle),W[...,2])


class Turned:
    def __init__(self,source,angle):
        self.source=source
        self.angle=angle
    def section(self,z,phi):
        return self.source.section(z,phi-self.angle)


class Center:
    def __init__(self,src,angle):
        self.src=src;self.angle=angle
        for k in ('zl','zr','r','left','body','time','settings'):setattr(self,k,getattr(src,k))
        self.right=Turned(src.right,angle);self.receiver=Turned(src.receiver,angle)
        self.L=self.zr-self.zl
        self.knots=np.r_[[0.]*6,[.04,.11,.20,.31,.43,.55,.67,.78,.88,.96],[1.]*6]
        self.n=len(self.knots)-6;self.spline=BSpline(self.knots,np.eye(self.n),5)
        self.phase=np.array([0.,angle,np.pi/2])
        g=np.array([self.knots[i+1:i+6].mean() for i in range(self.n)])
        s=g**3*(10+g*(-15+6*g))
        self.co=np.stack((1-s,s,np.zeros_like(s)),axis=1)
        self.co[:3]=[1,0,0];self.co[-3:]=[0,1,0]
        self.size=self.co[3:-3].size
    def table(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        angles=np.concatenate([phi-a for a in self.phase]);heights=np.tile(z,3)
        a=np.concatenate([self.src.center(heights[i:i+450],angles[i:i+450]) for i in range(0,len(angles),450)],axis=1)
        a=a.reshape(6,3,len(z)).transpose(0,2,1)
        # Exact hard donors for all points outside the interpolation interval.
        x=np.clip((z-self.zl)/self.L,0,1)
        b,b1,b2=(self.spline(x,nu=k)/self.L**k for k in range(3))
        d=[b[:,:,None]*v[:,None,:] for v in a]
        d[1]+=b1[:,:,None]*a[0,:,None,:]
        d[2]+=2*b1[:,:,None]*a[1,:,None,:]+b2[:,:,None]*a[0,:,None,:]
        d[4]+=b1[:,:,None]*a[3,:,None,:]
        d=np.stack(d);fixed=np.einsum('knij,ij->kn',d[:,:,:3],self.co[:3])+np.einsum('knij,ij->kn',d[:,:,-3:],self.co[-3:])
        return z,phi,fixed,d[:,:,3:-3].reshape(6,len(z),self.size)
    def get(self,table):
        return table[2]+np.einsum('kni,i->kn',table[3],self.co[3:-3].ravel())
    def center(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        if len(z)>384:return np.concatenate([self.center(z[i:i+384],phi[i:i+384]) for i in range(0,len(z),384)],axis=1)
        return self.get(self.table(z,phi))


def cubature(S,order,angles,shift):
    n,w=np.polynomial.legendre.leggauss(order);span=S.L
    z=np.unique(np.r_[S.src.curve.x,S.zl+S.knots*span,S.zl+S.src.spline.t*span,S.zl+S.src.d,S.zr-S.src.d])
    Z=(z[:-1,None]+.5*np.diff(z)[:,None]*(1+n)).ravel()
    weights=np.repeat((.5*np.diff(z)[:,None]*w).ravel(),angles)*PER/angles
    phi=(np.arange(angles)+shift)*PER/angles;Z,U=np.meshgrid(Z,phi,indexing='ij')
    return S.table(Z.ravel(),U.ravel()),weights


def fixed_area(S,n,phase):
    # Integrating the second angular support derivative by parts at each z eliminates it also on the boundary.
    u=(np.arange(n)+phase)*PER/n
    def boundary(d,z):
        h,p,k,v,b,rho=d.section(np.full(n,z),u);a=np.hypot(1.,p)
        return S.r*PER*np.mean(h*np.arctan(p)-v*b/a**2+S.r*p/a)
    cap,_=outer.cap_area(S.src,n,20,phase)
    return cap+boundary(S.left,S.zl)-boundary(S.right,S.zr)


def area(S,T,w,cap,gradient=False):
    H=S.get(T);h,p,k,v,b,rho=H;a=np.hypot(1.,p);q=p/a;r=S.r
    f=a*h-v*q*b+r*(1+p*np.arctan(p))
    val=float(w@f+cap)
    if not gradient:return val
    D=T[3]
    der=w@(a[:,None]*D[0]+(h*q-v*b/a**3+r*(np.arctan(p)+p/a**2))[:,None]*D[1]-
           (q*b)[:,None]*D[3]-(q*v)[:,None]*D[4])
    return val,der


def spectra(H,r):
    p,k,b,rho=H[[1,2,4,5]];a=np.hypot(1.,p);c=1/(a*rho);m=b/a;q=k/a**3
    v=.5*(c+c*m*m-q-np.hypot(c-c*m*m+q,2*c*m))
    larger=c+c*m*m-q-v
    return v,np.column_stack((v/(1+r*v),larger/(1+r*larger))),1-r*q


class Material:
    def __init__(self,S,wide):
        l,r,lo,hi=reg.donors(S.src,wide);self.S=S;self.lo=lo;self.hi=hi
        self.hard=(l,lambda x,u:rotate(r(x,u),S.angle))
        self.M=reg.mat.Material(*self.hard,.18,lock=.001,stop=.0017,ramp=.0017)
        self.labels=reg.Labels()
    def read(self,x,u,grad):
        S=self.S;A,B,basis=self.labels.mapping(x,u)
        w0,b0,_=self.M.labels(A[0],B[0]);w=reg.mat.pull(w0,A,B);b=reg.mat.pull(b0,A,B)
        orbit=Orbit(S.center,S.r,.18,self.lo,self.hi,32,53)
        W,info,Z,U=orbit.evaluate(w[0],b[0],return_nodes=True);Y=compose(W,w,b)
        g=Y[1:3].transpose(1,0,2);I=g@g.transpose(0,2,1)
        if not grad:return Y,I,info,None
        tab=S.table(Z,U);H=S.get(tab);geom=fields(lambda z,phi:H,Z,U,S.r,.18)
        dW=reg.diff.spatial_variation(H,U,geom,W,tab[3],.18)
        dY=reg.diff.material_columns(W,w,b,dW)
        plain=compose(W,w0,b0);zero=np.zeros_like(basis[:3]);nc=self.labels.size
        A1=np.concatenate((basis[:3],zero),axis=2);B1=np.concatenate((zero,basis[:3]),axis=2)
        dL=reg.diff.material_columns(plain,A,B,np.zeros((3,len(x),3,nc)),A1,B1)
        return Y,I,info,reg.diff.metric_variation(Y,np.concatenate((dY,dL),axis=3))


def metric_row(ref,G):
    mu,V=reg.eigen_rays(ref,G)
    return mu,V


def set_controls(S,M,v):
    S.co[3:-3]=v[:S.size].reshape(S.n-6,3);M.labels.co=v[S.size:].reshape(M.labels.co.shape)


def controls(S,M):
    return np.r_[S.co[3:-3].ravel(),M.labels.co.ravel()]


def extrema(S,A):
    H=S.get(A);k,K,E=spectra(H,S.r);i=k.argmin()
    return dict(k=float(k[i]),site=[float(A[0][i]),float(A[1][i])],radii=[float(K.min()),float(K.max())],
                min_rho=float(H[5].min()),height=float(E.min()))


def step(S,M,quad,cuts,goal,ref,mat,limit):
    T,w,cap=quad;ns=S.size;nl=M.labels.size;n=ns+nl
    rows=[];values=[]
    def add(X,val,slot):
        if X.shape[1]==ns:X=np.pad(X,((0,0),(0,nl)))
        sl=np.zeros((len(X),4))
        if slot>=0:sl[:,slot]=-1.
        rows.append(np.column_stack((X,sl)));values.append(np.broadcast_to(val,len(X)))
    H=S.get(cuts);D=cuts[3];h,p,k,v,b,rho=H
    B=1/.599;a=np.hypot(1.,p);y=np.clip(b/(1/a+B*rho),-5.8,5.8)
    f=B*(a**3-y*y/a+2*b*y-B*rho*y*y)
    ratio=(k-f)/a**3
    ids=np.unique(np.r_[np.argsort(ratio)[-440:],np.arange(len(p))[::14]])
    g=(D[2]-B*((3*a*p+y*y*p/a**3)[:,None]*D[1]+(2*y)[:,None]*D[4]-(B*y*y)[:,None]*D[5]))/a[:,None]**3
    add(g[ids],-ratio[ids],0)
    A,da=area(S,T,w,cap,True)
    for sign in (-1,1):add(sign*da[None,:]/goal,-sign*(A-goal)/goal,1)
    mu,V=metric_row(ref,mat[1])
    for j in (0,1):
        a=V[:,:,j];dg=np.einsum('ni,nijk,nj->nk',a,mat[3],a,optimize=True)/mu[:,j,None]
        l=np.log(mu[:,j])
        for sig in (-1,1):add(sig*dg,-sig*l,2)
    block=np.repeat(np.eye(S.n-6),3,axis=1);past=S.co[3:-3]
    add(block,1.18-past.sum(axis=1),-1);add(-block,past.sum(axis=1)-.82,-1)
    eye=np.eye(n);add(eye,0.,3);add(-eye,0.,3)
    bb=[(-min(max(0.,v),limit),min(limit,1.18-v)) for v in past.ravel()]
    bb.extend([(-.024,.024)]*nl)
    opt=linprog(np.r_[np.zeros(n),1.,6.,.030,.001],A_ub=np.vstack(rows),b_ub=np.concatenate(values),
                bounds=bb+[(0,None)]*4,method='highs-ipm')
    if not opt.success:raise ArithmeticError(opt.message)
    return opt.x[:n],opt.x[n:]


def nodes(nr,na,phase):
    x=np.unique(np.r_[0.,(np.arange(nr)+.414)/nr,1.,.001,.005,.989,.999])
    return np.meshgrid(x,PER*(np.arange(na)+phase)/na,indexing='ij')


def err(ref,G):
    e,_=metric_row(ref,G);return float(e.min()),float(e.max())


def cost(ex,res,spec):
    return max(0.,-1/.599-ex['k'])+6*abs(res)+.030*max(abs(np.log(spec)))


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(exist_ok=True)
    ar=outer.before.Archive(a.input/'enlarged_return');fam=ar.summary['families'][2];par=fam['parameters'];opt=cfg['center_yaw']
    def read(key,k):return receiver.op.prior.before.read(a.input/key,cfg[key][k])
    n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
    amps=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
    F=receiver.op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amps,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
    F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
    left=receiver.old.ports.Donor(F.wide,False,.30);ww=np.stack([ar.member(x['file'])['weights'] for x in fam['anchors']])
    layouts=[nodes(16,27,.313),nodes(25,43,.589)]
    refs=[];targets=[];start=time.perf_counter_ns()
    doc=dict(status='started',frames=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def file(name,**data):
        f=a.out/name;np.savez_compressed(f,**data);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    for j in (0,9,5,3,7,2,4,6,8):
        fr=fam['frames'][j];t=fr['time'];raw,_,_=F.field(t);r=ar.member(fr['mirror_curve'])
        base=receiver.Body(raw.body,cfg['round_centers'],t,par,left,r['z'][0],.3,cached=(r,fr['mirror_displacements']))
        base.weights=np.einsum('i,ijk->jk',outer.paid.audit.weights(t),ww)
        S=Center(base,opt['terminal_yaw']*t*t*(3-2*t));m=Material(S,F.wide)
        q=dict(time=t,steps=[]);doc['frames'].append(q);write()
        try:
            cw=cubature(S,3,100,.371);ch=cubature(S,5,139,.612)
            quad=(*cw,fixed_area(S,1080,.273));held=(*ch,fixed_area(S,1537,.819))
            if j==0:
                targets=[area(S,*quad),area(S,*held)]
                for x,u in layouts:refs.append(m.read(x.ravel(),u.ravel(),False)[1])
            current=controls(S,m);target=targets[0]
            def metric(grad,idx=0):
                x,u=layouts[idx];return m.read(x.ravel(),u.ravel(),grad)
            for it in range(opt['steps'] if j else 0):
                Y=metric(True);spectrum=err(refs[0],Y[1]);ex=extrema(S,ch[0])
                area_err=area(S,*held)/targets[1]-1;oldcost=cost(ex,area_err,spectrum)
                change,slack=step(S,m,quad,ch[0],target,refs[0],Y,.22/(1+.18*it))
                rec=dict(held_before=ex,slacks=slack.tolist(),line=[]);q['steps'].append(rec)
                accepted=False
                for alpha in (1.,.55,.28,.13):
                    test=current+alpha*change;set_controls(S,m,test)
                    if m.labels.jac_bound(m.labels.co).max()>=.82:continue
                    ex=extrema(S,ch[0]);area_err=area(S,*held)/targets[1]-1
                    if 1+.3*ex['k']<.16:continue
                    try:Y=metric(False)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError):continue
                    sp=err(refs[0],Y[1]);score=cost(ex,area_err,sp)
                    rec['line'].append([alpha,score,ex['k'],area_err,list(sp)])
                    if score<oldcost-1e-6 and ex['k']>=min(-1/.599-.001,rec['held_before']['k']-.025):
                        current=test;accepted=True;rec['accepted']=alpha;break
                if not accepted:set_controls(S,m,current);write();break
                write()
            q['coefficients']=file('yaw-center-and-labels-'+str(j)+'.npz',weights=S.co,labels=m.labels.co,knots=S.knots,phases=S.phase)
            q['area']=[area(S,*quad),area(S,*held)];q['area_gaps']=[a-b for a,b in zip(q['area'],targets)]
            q['fine']=extrema(S,ch[0]);q['material']=[]
            for i,(x,u) in enumerate(layouts):
                try:
                    W,G,info,_=m.read(x.ravel(),u.ravel(),False);W=W.reshape((6,)+x.shape+(3,))
                    hard=[float(abs(W[:,k]-f(x[k],u[k])).max()) for k,f in ((0,m.hard[0]),(-1,m.hard[1]))]
                    q['material'].append(dict(spectrum=list(err(refs[i],G)),hard=hard,minimum_positive_flow=info['minimum_positive_flow_support'],
                        file=file(f'center-yaw-material-{j}-{i}.npz',W=W,G=G.reshape(x.shape+(2,2)),x=x,u=u)))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:q['material'].append(dict(issue=repr(e)))
            # The cap and its rolling centers rotate about the same vertical axis.
            q['cloud'],data=outer.paid.measures(S,n,F.wide,t,.3,54,87,.643)
            q['physical_file']=file('center-yaw-outer-'+str(j)+'.npz',**data)
            q['status']='complete'
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:q.update(issue=repr(e),status='partial')
        write()
    doc['status']='complete';write()
if __name__=='__main__':main()

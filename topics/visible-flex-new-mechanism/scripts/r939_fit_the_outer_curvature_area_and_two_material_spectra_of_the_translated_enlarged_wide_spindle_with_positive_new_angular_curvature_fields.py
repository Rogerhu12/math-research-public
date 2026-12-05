"""Joint correction of the actual movable receiver, curvature distribution, and both positive material fields."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r939_differentiate_positive_center_curvature_densities_the_physical_height_primitive_and_both_material_markings_with_a_rigidly_moving_polar_cap as mix

p=mix.pacing;yaw=mix.yaw;reg=mix.reg


class Pool:
    def __init__(self,law,order,na,phase,with_columns):
        self.q=p.Quadrature(law,order,na,phase);s=law.source
        Z,U=np.meshgrid(self.q.z,self.q.phi,indexing='ij')
        self.z=Z.ravel();self.u=U.ravel();self.base=self.q.H.copy()
        self.D=None
        if with_columns:
            self.D=np.empty((6,len(self.z),s.size))
            for j in range(0,len(self.z),240):
                _,self.D[:,j:j+240]=s.table(self.z[j:j+240],self.u[j:j+240])
        self.weight=np.repeat(self.q.weights,na)*yaw.PER/na
    def update(self,law):
        if self.D is not None:
            self.q.H=self.base+np.einsum('knj,j->kn',self.D,law.source.co.ravel()).reshape(self.base.shape)
        else:
            self.q.H=law.source.center(self.z,self.u).reshape(self.base.shape)
    def area(self,law):
        s=law.source;q=self.q;H=q.H.reshape(6,-1);h,pv,k,v,b,rho=H;r=s.r
        l=np.repeat(q.B@law.c,len(q.phi));T=np.hypot(l,pv);q0=pv/T
        Hd=(T,h*q0-v*b*l*l/T**3+r*(np.arctan(pv/l)+pv*l/T**2),0.,-q0*b,-q0*v,0.)
        d=np.zeros(s.size)
        for i in (0,1,3,4):d+=(self.weight*Hd[i])@self.D[i]
        a,dl=q.area(law.c,'parts',True)
        return a,np.r_[d,dl[law.free]]
    def sites(self,law,offset=0):
        H=self.q.H;bb=self.q.B@law.c;dd=self.q.D@law.c
        h=law.transform(H,bb[:,None],dd[:,None]).reshape(6,-1)
        e=yaw.spectra(h,law.r)[0].reshape(H.shape[1:])
        r=np.arange(len(self.q.z))[:,None];u=np.argsort(e,axis=1)[:,:3]
        return np.unique(np.r_[np.ravel_multi_index((np.broadcast_to(r,u.shape),u),e.shape).ravel(),
                               np.argsort(e.ravel())[:260],np.arange(offset,e.size,101)])


def hb(law,wide,nn,ang):
    s=p.Surface(law);na=ang
    P,PN=yaw.outer.paid.audit.lower_rows(nn,wide.ta,na)
    ph=yaw.PER*(np.arange(na)+.373)/na;r=s.r
    def cut(D,x):
        b=D.section(np.full(na,x),ph)[1]
        return x-r*b/np.hypot(1.,b)
    lo=cut(s.left,s.zl);hi=cut(s.right,s.zr)
    z=hi+np.r_[0.,np.linspace(.06,.92,10),.99,.999][:,None]*(s.body.H-hi);u=np.broadcast_to(ph,z.shape)
    def obtain(reader,z,u):
        z=z.ravel();u=u.ravel();C,N,_,_=yaw.receiver.op.physical.normal_data(reader.section(z,u),z,u)
        return C,N
    xc,nc=obtain(s.receiver,z,u)
    z=.104+np.linspace(0,1,8)[:,None]*(lo-.104);u=np.broadcast_to(ph,z.shape)
    xs,ns=obtain(wide,z,u)
    X=np.vstack((P[:-1],xc,xs,[[0,0,s.body.H]]));N=np.vstack((PN,nc,ns,[[0,0,1]]))
    upper=np.r_[np.zeros(len(P)-1,bool),np.ones(len(xc),bool),np.zeros(len(xs),bool),True]
    return (X,N),upper


def contacts(law,wide,n,with_rows):
    r=law.r;s=law.source;x,phi=np.meshgrid(np.linspace(.002,.998,32),yaw.PER*(np.arange(72)+.43)/72,indexing='ij')
    z=s.zl+s.L*x.ravel();u=phi.ravel()
    h,dh,A=mix.center_columns(law,z,u);_,_,AA=law.tables(z);Z=law.zl+AA@law.c
    C,N,K,rate=yaw.receiver.op.physical.normal_data(h,Z,u);X=C+r*N
    hard,upper=hb(law,wide,n,64);ans=yaw.receiver.op.contacts(X,N,hard,r)
    vals=[float(t[4].max()) for t in ans]
    if not with_rows:return vals
    nc=dh.shape[-1];ns=s.size;ax=np.c_[np.cos(u),np.sin(u),0*u];tan=np.c_[-ax[:,1],ax[:,0],0*u];a=np.hypot(1.,h[1])
    V=ax*h[1,:,None];V[:,2]=1.
    dn=-V[:,:,None]*dh[1,:,None,:]/a[:,None,None]**3
    dx=ax[:,:,None]*dh[0,:,None,:]+tan[:,:,None]*dh[3,:,None,:]+r*dn
    dx[:,2,ns:]+=A
    caps=np.zeros((len(upper),3,nc));caps[upper,2,ns:]=law.mass[law.free]
    dx=np.concatenate((dx,caps));dn=np.concatenate((dn,np.zeros_like(caps)));rows=[];depths=[]
    for sign,i,j,e,depth,count in ans:
        use=np.unique(np.r_[np.argsort(depth)[-90:],np.flatnonzero(depth>.0001)[::3]])
        i=i[use];j=j[use];e=e[use];depth=depth[use]
        left=dx[i%count]+sign*r*dn[i%count];right=dx[j%count].copy()
        left[i>=count,2]*=-1;right[j>=count,2]*=-1
        d=-np.einsum('ni,nij->nj',e,right-left)
        rows.append(d);depths.append(depth)
    return np.vstack(rows),np.concatenate(depths),vals


def lp(law,labels,work,held,x,u,ref,goal,wide,n):
    s=law.source;ns=s.size;nh=len(law.free);nl=labels.size;nv=ns+nh+nl
    rows=[];rhs=[]
    def add(a,v,slot=-1,weight=1.):
        if a.shape[1]<nv:a=np.pad(a,((0,0),(0,nv-a.shape[1])))
        sl=np.zeros((len(a),4))
        if slot>=0:sl[:,slot]=-weight
        rows.append(np.column_stack((a,sl)));rhs.append(np.broadcast_to(v,len(a)))
    for q in (work,held):
        idx=q.sites(law);H,D,A=mix.center_columns(law,q.z[idx],q.u[idx])
        orig,dk=mix.curvature_rays(H,D,law.r)
        add(-dk,orig+p.BEND,0)
    ca,da=work.area(law)
    for sig in (-1,1):add(sig*da[None,:]/goal,-sig*(ca/goal-1),1)
    Y,G,extra,dG=mix.material(law,wide,labels,x,u,True);mu,V=yaw.metric_row(ref,G)
    for j in (0,1):
        v=V[:,:,j];dlog=np.einsum('ni,nijk,nj->nk',v,dG,v)/mu[:,j,None]
        for sig in (-1,1):add(sig*dlog,-sig*np.log(mu[:,j]),2)
    ball,depth,both=contacts(law,wide,n,True)
    add(ball,-depth,3)
    ni,na=s.co.shape;cap=np.repeat(np.eye(ni),na,axis=1);add(cap,.69-s.co.sum(axis=1))
    mass=np.r_[np.zeros(ns),law.mass[law.free]]
    add(mass[None,:],.325-law.shift());add(-mass[None,:],.295+law.shift())
    bb=[(-min(c,.14),.14) for c in s.co.ravel()]+[(max(-.17,.47-law.c[j]),min(.17,2.34-law.c[j])) for j in law.free]+[(-.014,.014)]*nl
    obj=np.r_[.00012*np.ones(ns),np.zeros(nh+nl),1.,1.8,.23,12.]
    sol=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bb+[(0,None)]*4,method='highs-ipm')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:ns],sol.x[ns:ns+nh],sol.x[ns+nh:nv],dict(slacks=sol.x[nv:].tolist(),contact=both)


def error_spectrum(ref,G):
    spec=yaw.err(ref,G)
    return spec,max(abs(np.log(spec)))


def fetch_inputs(a,cfg):
    get=yaw.outer.before.Archive
    A=get(a.input/'enlarged_return');prev=get(a.input/'yaw_source');recent=get(a.input/'height_source');fam=A.summary['families'][2];par=fam['parameters']
    def read(k,n):return yaw.receiver.op.prior.before.read(a.input/k,cfg[k][n])
    n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)];amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
    F=yaw.receiver.op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
    F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
    left=yaw.receiver.old.ports.Donor(F.wide,False,.3);bank=np.stack([A.member(v['file'])['weights'] for v in fam['anchors']])
    def construct(t):
        f=next(f for f in prev.summary['frames'] if f['time']==t);j=next(i for i,v in enumerate(fam['frames']) if v['time']==t);fr=fam['frames'][j]
        h=next(z for z in recent.summary['frames'] if z['time']==t)
        raw,_,_=F.field(t);mir=A.member(fr['mirror_curve']);co=prev.member(f['coefficients'])
        base=yaw.receiver.Body(raw.body,cfg['round_centers'],t,par,left,mir['z'][0],.30,cached=(mir,fr['mirror_displacements']))
        base.weights=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(t),bank)
        old=yaw.Center(base,float(co['phases'][1]));old.co=co['weights'];s=mix.PositiveSections(old)
        law=p.Law(s);parc=recent.member(h['law'])
        if not np.array_equal(parc['knots'],law.spline_t):raise ArithmeticError('physical height spline changed')
        law.c=parc['coefficients'];lab=reg.Labels();lab.co=recent.member(h['labels'])['coefficients']
        return law,lab,j
    construct.physical_family=F
    return construct,F.wide,n


def calcs(law,lab,work,held,data,refs,goal,wide,n,check_balls=True):
    rad=held.q.curvature(law.c);sp=[]
    for (x,u),ref in zip(data,refs):
        _,G,_=mix.material(law,wide,lab,x,u)
        sp.append(error_spectrum(ref,G)[0])
    balls=contacts(law,wide,n,False) if check_balls else []
    price=max(0.,-p.BEND-rad['center'])+.23*max(abs(np.log(np.asarray(sp)).ravel()))+12*max([0.,*balls])
    return dict(curvature=rad,spectrum=sp,balls=balls,area=held.q.area(law.c,'parts')-goal),float(price)


def validate(law,lab,work,wide):
    s=law.source;c=s.co.copy();speed=law.c.copy();labels=lab.co.copy()
    t=np.arange(53)+.497;x=(.02+.96*t/53.)[:,None];u=(yaw.PER*np.mod(t*.6180339887,1.))[:,None]
    _,G,_,D=mix.material(law,wide,lab,x,u,True)
    vs=.04*np.sin(np.arange(s.size)*.349).reshape(c.shape)
    vh=.13+.05*np.cos(np.arange(len(law.free))*.81)
    vl=.003*np.cos(np.arange(lab.size)*.647).reshape(labels.shape)
    actual=np.r_[vs.ravel(),vh,vl.ravel()]
    pred=np.einsum('nijk,k->nij',D,actual)
    _,ga=work.area(law);pa=ga@actual[:len(ga)]
    values=[];h=2e-5
    for sign in (1.,-1.):
        s.co=c+sign*h*vs;law.c=speed.copy();law.c[law.free]+=sign*h*vh;lab.co=labels+sign*h*vl
        work.update(law)
        values.append((mix.material(law,wide,lab,x,u)[1],work.q.area(law.c,'parts')))
    s.co=c;law.c=speed;lab.co=labels;work.update(law)
    dg=(values[0][0]-values[1][0])/(2*h);da=(values[0][1]-values[1][1])/(2*h)
    err=float(np.max(abs(dg-pred)/(1+abs(pred))))
    ae=float(abs(da-pa)/(1+abs(pa)))
    if err>.003 or ae>.00005:raise ArithmeticError(f'physical density/upper cap derivative audit: {err}, {ae}')
    return dict(metric_relative_error=err,area_error=ae,cap_height_speed=float(law.mass[law.free]@vh))


def run(a,cfg):
    make,wide,n=fetch_inputs(a,cfg)
    def layout(order,angles,phase):
        knots=np.array([0.,.001,.0027,.004,.02,.036,.055,.08,.23,.42,.62,.81,.95,.976,.988,.996,.9973,.999,1.])
        pts=np.polynomial.legendre.leggauss(order)[0]
        x=np.unique(np.r_[knots,(knots[:-1,None]+.5*np.diff(knots)[:,None]*(pts+1)).ravel()])
        return np.meshgrid(x,yaw.PER*(np.arange(angles)+phase)/angles,indexing='ij')
    data=[layout(2,37,.174),layout(3,53,.704)]
    base,labels,_=make(0.)
    refs=[mix.material(base,wide,labels,x,u)[1] for x,u in data]
    target=[]
    for order,na,phase in ((3,91,.301),(4,113,.467)):
        q=p.Quadrature(base,order,na,phase);target.append(q.area(base.c,'parts'))
    doc=dict(status='running',frames=[]);start=time.perf_counter_ns()
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(tag,**data):
        path=a.out/tag;np.savez_compressed(path,**data);raw=path.read_bytes()
        return dict(name=tag,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    for t in cfg['joint_height']['times']:
        law,lab,j=make(t);s=law.source;q=dict(time=t,steps=[]);doc['frames'].append(q);write()
        w=Pool(law,3,91,.301,True);h=Pool(law,4,113,.467,True)
        for pool in (w,h):pool.update(law)
        if t==cfg['joint_height']['times'][0]:q['finite_difference']=validate(law,lab,w,wide);write()
        orig,cost=calcs(law,lab,w,h,data,refs,target[1],wide,n);q['baseline']=orig;write()
        for it in range(cfg['joint_height']['steps']):
            dc,dl,du,rec=lp(law,lab,w,h,*data[0],refs[0],target[0],wide,n)
            co=s.co.copy();l=law.c.copy();u=lab.co.copy();q['steps'].append(rec);rec['line']=[]
            success=False
            for amp in (1.,.65,.36,.19,.09):
                s.co=np.maximum(0.,co+amp*dc.reshape(co.shape))
                s.co/=np.maximum(1.,s.co.sum(axis=1,keepdims=True)/.689999999)
                lab.co=u+amp*du.reshape(u.shape)
                if lab.jac_bound(lab.co).max()>=.85:continue
                seed=l.copy();seed[law.free]+=amp*dl
                for pool in (w,h):pool.update(law)
                root=p.close_area(law,w.q,seed,target[0])
                if root is None:continue
                law.c,rootvalue=root
                if h.q.curvature(law.c)['center']<min(-p.BEND-.025,orig['curvature']['center']-.04):continue
                try:read,price=calcs(law,lab,w,h,data,refs,target[1],wide,n)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError):continue
                rec['line'].append(dict(fraction=amp,price=price,read=read,root=rootvalue))
                if price<cost-1e-5 and abs(read['area'])<max(.004,abs(orig['area'])+.0001):
                    success=True;rec['accept']=amp;orig=read;cost=price;break
            if not success:
                s.co=co;law.c=l;lab.co=u
                for pool in (w,h):pool.update(law)
                break
            write()
        q['file']=save('joint-shape-height-registration-'+str(j)+'.npz',sections=s.co,height=law.c,labels=lab.co,section_knots=s.t,physical_knots=law.spline_t)
        q['accepted']=orig;q['upper_translation']=float(law.shift());q['per_control_sums']=s.co.sum(axis=1).tolist()
        final=p.Surface(law);q['independent_contacts'],phys=yaw.outer.paid.measures(final,n,wide,t,.3,71,127,.729)
        q['physical']=save('independent-joint-outer-'+str(j)+'.npz',**phys)
        xx,uu=layout(4,67,.325);y,G,info=mix.material(law,wide,lab,xx,uu);_,G0,_=mix.material(base,wide,labels,xx,uu)
        q['independent_metric']=error_spectrum(G0,G)[0];q['independent_material']=save('independent-joint-material-'+str(j)+'.npz',W=y,G=G,x=xx,u=uu)
        q['material_diagnostics']=info;write()
    doc['status']='complete';write()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('input','out','config'):cli.add_argument('--'+k,type=Path,required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))

"""Change both actual spindle meridians at fixed physical arclength and fixed 103-coefficient radius."""
from fractions import Fraction as F
from math import comb
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r938_check_the_signed_quarter_rotation_and_the_entire_joint_world_chord_of_the_new_spindle_profile as hard

P=hard.P
HAF=np.pi/4
ALPHA=np.pi/2


def bern(n,x):
    return np.stack([comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)],axis=-1)


def products(b,c):
    # The last axis contains independent affine columns.
    n,m=len(b)-1,len(c)-1
    return np.stack([sum(comb(n,i)*comb(m,k-i)/comb(n+m,k)*b[i]*c[k-i]
        for i in range(max(0,k-m),min(k,n)+1)) for k in range(n+m+1)])


class Curves:
    def __init__(self,raw,ref,opt):
        self.r=raw;self.ref=ref;self.opt=opt
        old=json.loads(str(raw['rational_radius_definition']))
        self.knots,self.b,self.c,self.w,_=hard.expand(raw,old)
        self.a=list(map(F,ref['a']));self.height=float(raw['height']);self.B=5/self.height
        self.sp=np.array(list(map(float,self.knots)));self.L=self.sp[-1]
        k=np.asarray(opt['control_breaks']);t=np.r_[[0.]*3,k,[1.]*3]
        self.phi=BSpline(t,np.eye(len(t)-4),3)(self.sp[::2]/self.L)
        self.phi[:2]=0.;self.phi[-2:]=0.
        self.phi=self.phi[:,np.max(abs(self.phi),axis=0)>1e-6]
        self.m=self.phi.shape[1];self.n=2*self.m
        coarse=np.stack([np.column_stack((row[::2],np.array(list(map(float,row[::2])))[:,None]*self.phi)).astype(float) for row in self.b])
        self.bcols=np.empty((2,len(self.sp),self.m+1));self.bcols[:,::2]=coarse;self.bcols[:,1::2]=(coarse[:,:-1]+coarse[:,1:])/2
        ports=json.loads(str(raw['data']))['ports'][0]
        self.pos0=np.array([t['position'] for t in ports]);self.angle0=np.array([t['angle'] for t in ports])
        self.rate=[];self.th=[];self.profile=[];self.shape=[]
        p,v=F(ref['p0']),F(ref['v0']);ang=np.zeros((2,self.m+1));ang[:,0]=self.angle0
        for j,h in enumerate(y-x for x,y in zip(self.knots[:-1],self.knots[1:],strict=True)):
            a=P.product(P.product(self.w[j:j+2],self.c[0][j:j+2]),P.product(self.c[1][j:j+2],self.a[j:j+2]))
            V=P.integral(a,v,h);R=P.integral(V,p,h);v,p=V[-1],R[-1]
            self.profile.append([np.array(list(map(float,row))) for row in (R,V,a)])
            rate=[];theta=[]
            for i in range(2):
                wc=np.array(list(map(float,P.product(self.w[j:j+2],self.c[i][j:j+2]))))
                f=products(wc,self.bcols[i,j:j+2]);T=ang[i]+np.vstack((np.zeros(self.m+1),np.cumsum(f,axis=0)*float(h)/4))
                rate.append(f);theta.append(T);ang[i]=T[-1]
                pb=products(self.profile[-1][0],self.bcols[i,j:j+2])
                num=P.product(self.a[j:j+2],self.c[1-i][j:j+2])
                num=P.product(num,[F(1)]*(len(pb)-len(num)+1));ng=np.array(list(map(float,num)))
                self.shape.append((i, f[:,0]/self.B-1, f[:,1:]/self.B))
                self.shape.append((i,-f[:,0]/self.B-1,-f[:,1:]/self.B))
                # Normalized rows are exactly the circumferential Bernstein test at this fixed B.
                scale=np.maximum(self.B*pb[:,0],1e-8)
                self.shape.append((i,(abs(ng)-self.B*pb[:,0])/scale,-self.B*pb[:,1:]/scale[:,None]))
            self.rate.append(rate);self.th.append(theta)
        self.th=np.array(self.th);self.rate=np.array(self.rate)
        self.shape0=np.concatenate([z[1] for z in self.shape])
        self.shapem=np.concatenate([np.pad(z[2],((0,0),(z[0]*self.m,(1-z[0])*self.m))) for z in self.shape])
        if p!=F(ref['p1']) or v!=F(ref['v1']):raise ValueError('The frozen radius endpoint moments changed')
    def actual_nodes(self,y):
        return np.stack([self.bcols[i]@np.r_[1.,y[i*self.m:(i+1)*self.m]] for i in (0,1)])
    def certified_shapes(self,nodes):
        B=F(5)/P.fraction(self.r['height'])
        p,v=F(self.ref['p0']),F(self.ref['v0']);mins=[None,None];whole=0
        for j,h in enumerate(y-x for x,y in zip(self.knots[:-1],self.knots[1:],strict=True)):
            a=P.product(P.product(self.w[j:j+2],self.c[0][j:j+2]),P.product(self.c[1][j:j+2],self.a[j:j+2]))
            V=P.integral(a,v,h);R=P.integral(V,p,h);v,p=V[-1],R[-1]
            for i in range(2):
                b=[F.from_float(float(z)) for z in nodes[i,j:j+2]]
                if min(b)<=0:raise ValueError('The new physical turning multiplier lost positivity')
                f=P.product(P.product(self.w[j:j+2],self.c[i][j:j+2]),b)
                pb=P.product(R,b);ac=P.product(self.a[j:j+2],self.c[1-i][j:j+2])
                ac=P.product(ac,[F(1)]*(len(pb)-len(ac)+1))
                low=[min(B-abs(t) for t in f),min(B*u-abs(t) for u,t in zip(pb,ac,strict=True))]
                mins=[d if z is None else min(z,d) for z,d in zip(mins,low,strict=True)];whole+=len(f)+len(ac)
        return dict(rows=whole,radial_margin=str(mins[0]),circumferential_bernstein_margin=str(mins[1]),both_strict=min(mins)>0)


class Grid:
    def __init__(self,curves,n,order):
        self.c=curves;self.n=n;self.order=order
        g,w=leggauss(order);g=(1+g)/2
        j=np.repeat(np.arange(len(curves.sp)-1),n);x=np.tile(np.arange(n)/n,len(curves.sp)-1)
        real=np.r_[x,1.];jj=np.r_[j,j[-1]];self.ss=np.r_[curves.sp[j]+x*np.diff(curves.sp)[j],curves.L]
        self.t=np.einsum('nk,nikd->nid',bern(4,real),curves.th[jj],optimize=True)
        self.tg=np.einsum('nqk,nikd->nqid',bern(4,x[:,None]+g[None,:]/n),curves.th[j],optimize=True)
        self.w=np.diff(curves.sp)[j,None]*w[None,:]/(2*n)
        self.pp=np.stack([np.sum(bern(len(curves.profile[0][k])-1,real)*np.array([v[k] for v in curves.profile])[jj],axis=1) for k in range(3)],axis=1)
        self.sign=np.array([-1 if all(row[k]+row[k+1]<0 for row in curves.c) else 1 if all(row[k]+row[k+1]>0 for row in curves.c) else 0 for k in jj])
        self.base,self.target,_=self.positions(np.zeros(curves.n))
    def positions(self,y):
        c=self.c;cs=np.column_stack((np.ones(2),y.reshape(2,c.m)))
        ang=np.einsum('nid,id->ni',self.t,cs);g=np.einsum('nqid,id->nqi',self.tg,cs)
        tangent=np.stack((np.sin(g),np.cos(g)),axis=-1);normal=np.stack((np.cos(g),-np.sin(g)),axis=-1)
        inc=np.einsum('nq,nqic->nic',self.w,tangent,optimize=True)
        pos=np.concatenate((c.pos0[None],c.pos0[None]+np.cumsum(inc,axis=0)))
        dint=np.einsum('nq,nqic,nqid->nicd',self.w,normal,self.tg[:,:,:,1:],optimize=True)
        dp=np.concatenate((np.zeros((1,2,2,c.m)),np.cumsum(dint,axis=0)))
        values=np.concatenate((ang[:,:,None],pos),axis=2)
        G=np.concatenate((self.t[:,:,None,1:],dp),axis=2)
        M=np.zeros((*G.shape[:3],c.n));M[:,0,:,:c.m]=G[:,0];M[:,1,:,c.m:]=G[:,1]
        return values.reshape(len(ang),6),values[-1].ravel(),M.reshape(len(ang),6,c.n)
    def close(self,y):
        c=self.c;y=y.copy()
        for _ in range(7):
            X,end,J=self.positions(y);e=end-self.target
            if np.max(abs(e))<3e-13:return y
            # Scale the heading and two spatial sums separately within each actual planar mirror.
            mat=J[-1];step=np.linalg.lstsq(mat,-e,rcond=1e-10)[0]
            if not np.all(np.isfinite(step)) or np.max(abs(step))>.8:return None
            y+=step
        return None

def body_metrics(values,profile,sg,H):
    """All five physical freedoms enter both frame columns and the world displacement."""
    th0,r0,z0,th1,r1,z1=values.T;p,v,acc=profile.T;B=5/H
    K=-acc/p
    t0=np.column_stack((np.sin(th0),0*p,np.cos(th0)));n0=np.column_stack((np.cos(th0),0*p,-np.sin(th0)))
    t1=np.column_stack((0*p,np.sin(th1),np.cos(th1)));n1=np.column_stack((0*p,np.cos(th1),-np.sin(th1)))
    e0=np.zeros_like(t0);e0[:,1]=1;e1=np.zeros_like(t0);e1[:,0]=-1
    F0=np.stack((e0,t0,n0),axis=-1);F1=np.stack((e1,t1,n1),axis=-1);D=np.column_stack((-r0,r1,z1-z0))
    d=(th1-th0)/2;m=(th1+th0)/2
    q=np.column_stack((np.cos(d),np.sin(d),np.cos(m),-np.sin(m)))/np.sqrt(2)
    def norm(x):return np.linalg.norm(x,axis=1)
    def spec(a):return np.linalg.svd(a,compute_uv=False)[:,0]
    def two(a,b):return spec(np.stack((a,b),axis=-1))
    vals={'chord':norm(D)/(ALPHA*p)-1,'axis0_sphere':np.hypot(r0,z0)/H-1,'axis1_sphere':np.hypot(r1,z1)/H-1,
        'axis0_radius':.005-r0,'axis1_radius':.005-r1}
    res=t1-t0-(v/p)[:,None]*D
    dcur=(B-K/B)/2
    if np.min(dcur)<=0:raise ValueError('The frozen material exceeds the curvature budget')
    vals['unconditional_two_columns']=two((n1-n0)/B,res/dcur[:,None])/(ALPHA*p)-1
    for label,sign in (('general',0.),('positive',sg)):
        c=sign*(B+K/B)/2
        b=p*dcur if label=='positive' else p*B
        pc=p*c;eta=np.hypot(pc,v);x=HAF*eta;S=np.sinc(x/np.pi)
        sh=HAF*S;ch=HAF**2*np.sinc(x/(2*np.pi))**2/2
        b0=HAF**2*(1/6-x*x/120+x**4/5040)
        np.divide(1-S,eta**2,out=b0,where=x>.01)
        rho=np.sqrt(b0*(1+S));omega=np.zeros((len(p),3,3))
        omega[:,0,1]=v;omega[:,1,0]=-v;omega[:,0,2]=-pc;omega[:,2,0]=pc
        I=np.eye(3)+ch[:,None,None]*(omega@omega)
        A=F1@(I-sh[:,None,None]*omega)-F0@(I+sh[:,None,None]*omega)
        delta=D-p[:,None]*(sh[:,None]*(e0+e1)+ch[:,None]*(v[:,None]*(t1-t0)-pc[:,None]*(n1-n0)))
        k=b0[:,None]*omega[:,:,0]
        J=np.concatenate((A,((delta+p[:,None]*np.einsum('nij,nj->ni',A,k))/(p*rho)[:,None])[:,:,None]),axis=2)
        qdot=q[:,0]*np.cos(x)-sh*(q[:,2]*pc+q[:,3]*v)
        add={'joint':spec(J)-ALPHA*b,'signed_spin':np.where(HAF*b<np.pi,np.cos(HAF*b)-qdot,-1.)}
        if label=='positive':
            add['two_columns']=two(n1-n0+c[:,None]*D,res)/(ALPHA*p*dcur)-1
        for key,row in add.items():vals[label+'_'+key]=np.where((K>0)&(sg!=0),row,-1.) if label=='positive' else row
    return vals


def mirror_cloud(X,J,H,skip):
    from scipy.spatial import cKDTree
    ids=np.unique(np.r_[np.arange(0,len(X),skip),len(X)-1]);x=X[ids];jac=None if J is None else J[ids]
    pos=[];normals=[];pj=[];nj=[]
    for i in (0,1):
        t,r,z=x[:,3*i:3*i+3].T;st=np.sin(t);ct=np.cos(t)
        for a in (1.,-1.):
            for b in (1.,-1.):
                q=np.zeros((len(t),3));q[:,i]=a*r;q[:,2]=b*z
                v=np.zeros_like(q);v[:,i]=a*ct;v[:,2]=-b*st
                pos.append(q);normals.append(v)
                if jac is not None:
                    j=jac[:,3*i:3*i+3]
                    g=np.zeros((len(t),3,J.shape[-1]));g[:,i]=a*j[:,1];g[:,2]=b*j[:,2];pj.append(g)
                    m=np.zeros_like(g);m[:,i]=-a*st[:,None]*j[:,0];m[:,2]=-b*ct[:,None]*j[:,0];nj.append(m)
    pos.append(np.array([[0.,0.,H],[0.,0.,-H]]));normals.append(np.array([[0.,0.,1.],[0.,0.,-1.]]))
    if jac is not None:
        pj=np.concatenate(pj+[np.zeros((2,3,J.shape[-1]))]);nj=np.concatenate(nj+[np.zeros((2,3,J.shape[-1]))])
    pts=np.concatenate(pos);normals=np.concatenate(normals);tree=cKDTree(pts);radius=H/5
    reports=[];allval=[];allJ=[]
    for sign in (-1,1):
        mu=sign*radius
        d,js=tree.query(pts+mu*normals,k=3)
        ii=np.broadcast_to(np.arange(len(pts))[:,None],js.shape).ravel();jj=js.ravel()
        keep=ii!=jj;ii=ii[keep];jj=jj[keep];D=pts[jj]-pts[ii];l2=np.einsum('nc,nc->n',D,D)
        n=normals[ii];den=np.maximum(l2,.06**2);value=(2*mu*np.sum(n*D,axis=1)-l2)/den
        ix=np.argmax(value);reports.append(dict(sign=sign,normalized_max=float(value[ix]),source=int(ii[ix]),target=int(jj[ix]),
            physical_clearance=float(np.linalg.norm(D[ix]-mu*n[ix])-radius),separation=float(np.sqrt(l2[ix]))))
        # These are actual pairs. Only the most active are rows in a linearized proposal.
        ids=np.argsort(value)[-36:]
        allval.extend(value[ids])
        if jac is not None:
            ii,jj,D,n,den=ii[ids],jj[ids],D[ids],n[ids],den[ids]
            g=(2*mu*np.einsum('nc,ncp->np',D,nj[ii])+2*np.einsum('nc,ncp->np',mu*n-D,pj[jj]-pj[ii]))/den[:,None]
            allJ.extend(g)
    return np.asarray(allval),np.asarray(allJ),reports


def evaluate(grid,y,with_jac,skip):
    c=grid.c;X,end,J=grid.positions(y)
    val=body_metrics(X,grid.pp,grid.sign,c.height)
    # Five independent physical data determine the frame and chord; storing both
    # absolute heights also measures whether the changed hard pieces stay in B(H).
    signed_pairs,dpairs,balls=mirror_cloud(X,J if with_jac else None,c.height,skip)
    obs={};vals=[];jac=[]
    pert=2.e-6
    if with_jac:
        ds=[]
        for k in range(6):
            plus=X.copy();minus=X.copy();plus[:,k]+=pert;minus[:,k]-=pert
            a=body_metrics(plus,grid.pp,grid.sign,c.height);b=body_metrics(minus,grid.pp,grid.sign,c.height)
            ds.append({name:(a[name]-b[name])/(2*pert) for name in val})
    for key,v in val.items():
        j=np.argmax(v);obs[key]=dict(value=float(v[j]),s=float(grid.ss[j]))
        if with_jac:
            active=np.unique(np.r_[np.argsort(v)[-20:],np.flatnonzero(v>-.018)[::2]])
            D=np.stack([d[key][active] for d in ds],axis=1)
            jac.extend(np.einsum('ns,nsp->np',D,J[active]))
            vals.extend(v[active])
    if with_jac:
        vals.extend(signed_pairs);jac.extend(dpairs)
    nodes=c.actual_nodes(y);shape=c.shape0+c.shapem@y
    obs['all_bernstein_shapes']=dict(value=float(shape.max()),row=int(shape.argmax()))
    maxs=np.array([q['value'] for q in obs.values()]+[v['normalized_max'] for v in balls])
    report=dict(families=obs,balls=balls,maximum=float(max(maxs.max(),0.)),positive_family_norm=float(np.linalg.norm(np.maximum(0.,maxs))),
        minimum_nodal_multiplier=float(np.min(nodes/np.array(c.b,dtype=float))),
        maximum_position_change=np.max(abs(X-grid.base),axis=0).tolist(),max_endpoint_error=float(np.max(abs(end-grid.target))),
        angle_lifts_and_positions_at_end=end.tolist(),samples=len(X))
    return report,np.asarray(vals),np.asarray(jac),J[-1]


def qualify(record):
    return (record['minimum_nodal_multiplier']>.16 and record['max_endpoint_error']<2e-12
            and record['families']['all_bernstein_shapes']['value']<0.)


def new_program(c,opt,out,doc,save):
    work=Grid(c,*opt['work']);selection=Grid(c,*opt['selection'])
    y=np.zeros(c.n)
    def report2(q):
        return [evaluate(g,q,False,skip)[0] for g,skip in ((work,opt['work_cloud_stride']),(selection,opt['selection_cloud_stride']))]
    def merit(rr):
        return max(r['maximum'] for r in rr)+.03*max(r['positive_family_norm'] for r in rr)
    start=report2(y);doc['initial']=start;save()
    # The two independent radius tests are hard affine constraints for every step.
    # Original shape, arclength, radius, sign chambers and incoming ports are fixed.
    for i,trust in enumerate(opt['trusts']):
        center=report2(y);base=merit(center);best=(base,y.copy(),center,0.)
        r,h,J,Jend=evaluate(work,y,True,opt['work_cloud_stride'])
        if len(h)!=len(J) or J.shape[1]!=c.n:raise ValueError('A physical constraint row lost its variable register')
        A=np.r_[np.column_stack((J,-np.ones(len(h)))),np.column_stack((c.shapem,np.zeros(len(c.shape0))))]
        rhs=np.r_[-h,-1.e-8-c.shape0-c.shapem@y]
        # Leave room below strict curvature bounds when the final nonlinear endpoint correction is applied.
        E=np.column_stack((Jend,np.zeros(len(Jend))))
        bounds=[(max(-trust,-.80-q),min(trust,1.8-q)) for q in y]+[(0.,None)]
        result=linprog(np.r_[np.zeros(c.n),1.],A_ub=A,b_ub=rhs,A_eq=E,b_eq=np.zeros(len(E)),bounds=bounds,method='highs')
        info=dict(index=i,trust=trust,success=bool(result.success),message=result.message,work_rows=len(rhs),new_trials=[])
        doc['steps'].append(info);save()
        if not result.success:continue
        step=result.x[:-1];info['linear_objective']=float(result.fun)
        for fraction in opt['amplitudes']:
            q=work.close(y+fraction*step)
            if q is None or np.min(q)<-.80 or np.max(q)>1.8:
                info['new_trials'].append(dict(amplitude=fraction,endpoint_root_failed=True));save();continue
            rr=report2(q);score=merit(rr);ok=all(qualify(rec) for rec in rr)
            info['new_trials'].append(dict(amplitude=fraction,merit=score,qualifies=ok,
                worst=[rec['maximum'] for rec in rr],closure=[rec['max_endpoint_error'] for rec in rr]))
            if ok and score<best[0]-1e-9:best=(score,q.copy(),rr,fraction)
            save()
        score,y,rr,frac=best
        info.update(accepted=frac,merit=score,state=rr)
        nodes=c.actual_nodes(y);np.savez_compressed(out/('actual-curves-%02d.npz'%(i+1)),
            parameters=y,turning_nodal_multipliers=nodes,common_radius_sha256=doc['fixed_radius'],
            L=c.L,height=c.height,angular_rate_carriers=np.array(c.c,dtype=float),rate_weights=np.array(c.w,dtype=float),
            exact_physical_knots=np.array(list(map(str,c.knots))),initial_position=c.pos0,initial_heading=c.angle0)
        save()
        if score<opt['early_target']:break
    doc['final_exact_dyadic_shape_bounds']=c.certified_shapes(c.actual_nodes(y))
    doc['selected_parameters']=y.tolist();doc['selected_nodes']=c.actual_nodes(y).tolist()
    for n,order,skip in opt['held']:
        g=Grid(c,n,order);r,_,_,_=evaluate(g,y,False,skip);X,end,_=g.positions(y)
        path=out/('held-registered-curves-%d.npz'%n)
        np.savez_compressed(path,s=g.ss,physical_radius=g.pp,registered_heading_radius_height=X,
            control=y,nodal_rates=c.actual_nodes(y),radius_sha256=doc['fixed_radius'])
        r.update(subdivisions=n,quadrature_order=order,cloud_stride=skip,field=path.name)
        doc['held'].append(r);save()
    doc['status']='changed_registered_curves_measured' if np.max(abs(y))>0 else 'no_new_step_selected'
    return y



def directed_ends(knots,b,c,w,raw,n):
    # Selected finite controls are interpreted as exact dyadics. Compare
    # only the six terminal values with the former true physical curves.
    P=hard.P;ar=hard.ar
    d=json.loads(str(raw['data']))['ports'][0];T=[P.fraction(x['angle']) for x in d]
    X=[[ar(P.fraction(v)) for v in x['position']] for x in d]
    for j,h in enumerate(y-x for x,y in zip(knots[:-1],knots[1:],strict=True)):
        for i in (0,1):
            ff=P.product(P.product(w[j:j+2],c[i][j:j+2]),b[i][j:j+2])
            for f in hard.data.divide(ff,n):
                theta=P.integral(f,T[i],h/n);T[i]=theta[-1]
                X[i]=hard.data.advance(X[i],theta,f,h/n)
    return [[ar(t),*x] for t,x in zip(T,X,strict=True)]


def main():
    import argparse,hashlib,time,traceback
    from pathlib import Path
    from flint import ctx
    parse=argparse.ArgumentParser()
    for name in ('config','parent','out'):parse.add_argument('--'+name,type=Path,required=True)
    args=parse.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='entered',fixed_radius=cfg['files'][1]['sha256'],steps=[],held=[],
        old_optimizations=0,new_cap_or_shoulder_solves=0,geometry='Two independently changed signed turning rates on their original physical arclength intervals')
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;q=out/'summary.tmp'
        q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    save()
    try:
        paths=[]
        for rec in cfg['files']:
            f=args.parent/rec['name']
            with f.open('rb') as h:
                if f.stat().st_size!=rec['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=rec['sha256']:raise ValueError('Frozen argument changed')
            paths.append(f)
        source=json.loads(paths[2].read_bytes());witness=source['layers'][-1]['frame_tests']['physical_exclusions']['positive_coupled']
        if float(witness['defect_lower'].split()[0][1:])<.13:raise ValueError('The original dynamic-budget spatial exclusion changed')
        with np.load(paths[0],allow_pickle=False) as f:raw={k:f[k].copy() for k in f.files}
        ref=json.loads(paths[1].read_bytes());opt=cfg['operator'];ctx.prec=opt['precision']
        curves=Curves(raw,ref,opt);y=new_program(curves,opt,out,doc,save);save()
        if not np.any(y):
            print('CHANGED_MIRRORS',json.dumps(dict(status=doc['status'],initial=doc['initial'][-1],steps=[r.get('accepted') for r in doc['steps']])),flush=True)
            return
        old=json.loads(str(raw['rational_radius_definition']));new={**raw,'coefficients':raw['coefficients'].copy()}
        count=len(raw['spans']);new['coefficients'][count:3*count]=curves.actual_nodes(y)[:,::2].ravel()
        knots,b,c,w,_=hard.expand(new,old);n=opt['directed_subdivisions'];B=F(5)/P.fraction(raw['height'])
        old_ends=directed_ends(knots,curves.b,c,w,raw,n)
        new_ends=directed_ends(knots,b,c,w,new,n)
        doc['actual_end_difference_from_stored_curve_definition']=[[str(z-t) for z,t in zip(a,b,strict=True)] for a,b in zip(new_ends,old_ends,strict=True)]
        doc['max_certified_terminal_difference']=max(float(abs(z-t).upper()) for a,b in zip(new_ends,old_ends,strict=True) for z,t in zip(a,b,strict=True))
        # Keep the old radius arrays in the parental format only to restore the closed
        # two-mirror geometry. The physical radius used here is the separately pinned 103-vector.
        np.savez_compressed(out/'new-two-physical-meridians.npz',**new)
        np.savez_compressed(out/'new-full-bridge-mirror-definition.npz',
            data=raw['data'],height=raw['height'],L=raw['L'],spans=np.array([float(x/knots[-1]) for x in knots]),
            long_short_carriers=np.array(c,dtype=float),weights_w=np.array(w,dtype=float),
            rational_radius_definition=json.dumps(ref),coefficients=np.r_[np.array(list(map(float,map(F,ref['a'])))),np.array(b,dtype=float).ravel()],
            exact_physical_knots=np.array(list(map(str,knots))),exact_b=np.array([list(map(str,row)) for row in b]))
        save()
        cells,dl,axis_hi,shape=hard.enclosures(new,ref,n)
        lower=max(2*P.fraction(raw['height']),hard.data.down(dl));B=F(10)/lower
        doc['directed']=dict(cells=len(cells),minimum_hard_diameter=str(lower),axis_radius_upper=str(axis_hi),
            exact_hard_diameter=str(2*P.fraction(raw['height'])) if axis_hi<hard.ar(P.fraction(raw['height'])) else None,
            actual_budget=str(B),**hard.inspect(cells,shape,B))
        doc['status']='changed_meridians_retested';save()
        print('CHANGED_MIRRORS',json.dumps(dict(status=doc['status'],initial=doc['initial'][-1],steps=[t.get('accepted') for t in doc['steps']],
              measured=doc['held'][-1],terminal_error=doc['max_certified_terminal_difference'],directed=doc['directed']),allow_nan=False),flush=True)
    except Exception as err:
        doc.update(status='failed',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

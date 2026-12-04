"""Change the common meridian length, both true mirror shapes, the radius and cap height in one position model."""
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_move_the_registered_mirror_frames_and_world_chords_on_the_same_103_coefficient_spindle_radius as move
import r938_choose_a_new_rational_material_radius_from_the_two_actual_closed_spindle_meridians_and_their_frames as radius_poly
import r938_measure_the_full_rotation_and_position_between_two_registered_rims_at_every_material_angle as meridian

old=move.hard.data
poly=move.P


def nodal_product(P,b):
    """Bernstein coefficients of a degree-d polynomial times a linear polynomial."""
    n=P.shape[1]
    a=np.arange(n,0,-1)/n
    out=np.zeros((len(b),n+1))
    out[:,:n]=P*(a[None,:]*b[:,0,None])
    out[:,1:]+=P*((1-a+1/n)[None,:]*b[:,1,None])
    return out


def basis(nodes,interior):
    knots=np.r_[[0.]*4,interior,[1.]*4]
    result=BSpline(knots,np.eye(len(knots)-4),3)(nodes)
    return result[:,1:-1]


class Coordinates:
    def __init__(self,raw,ref,opt,rims):
        self.g=move.Curves(raw,ref,opt)
        self.raw=raw;self.ref=ref;self.opt=opt;self.ends=rims;self.H0=float(raw['height'])
        g=self.g;self.L0=g.L
        self.a=np.array(list(map(float,map(F,ref['a']))))
        self.aphi=basis(g.sp/g.L,opt['radius_interior_knots'])
        # All radius endpoints retain their physical acceleration. Additional free
        # nodes beside the two formerly obstructed latitudes resolve genuine local changes.
        extra=opt['extra_radius_nodes']
        if any(not 0<k<len(self.a)-1 for k in extra):raise ValueError('A local radius control changed a hard end acceleration')
        self.aphi=np.column_stack((self.aphi,np.eye(len(self.a))[:,extra]))
        self.na=self.aphi.shape[1];self.n=g.n+self.na+2
        self.geo=slice(0,g.n);self.rad=slice(g.n,g.n+self.na)
        self.Lcol=self.n-2;self.Hcol=self.n-1
        self.p0,self.v0,self.p1,self.v1=[float(F(ref[k])) for k in ('p0','v0','p1','v1')]
        raw_basis=radius_poly.affine_radius(g.knots,g.c,g.w,0)
        coef=np.column_stack((self.a,self.aphi))
        self.ff=[np.stack([cell[k][:,:len(self.a)]@coef for cell in raw_basis]) for k in range(3)]
        self.sbern=g.sp[:-1,None]+np.diff(g.sp)[:,None]*np.arange(self.ff[0].shape[1])/(self.ff[0].shape[1]-1)
        self.fr=np.array([[[float(t) for t in poly.product(g.w[j:j+2],g.c[i][j:j+2])]
                           for j in range(len(g.sp)-1)] for i in (0,1)])
        self.car=np.array(g.c,dtype=float)
        self.R_solve=opt['fixed_design_ball']
        # A positive acceleration is mandatory on the first and mixed-turn spans.
        # At a zero carrier the sign to either side still enforces the real open-interval sign.
        self.chamber={1:set(),-1:set()}
        for j in range(len(g.sp)-1):
            signs=np.sign(self.car[:,j]+self.car[:,j+1])
            if not np.all(signs==-1):
                self.chamber[int(np.prod(signs))].update((j,j+1))
        def elevation(x,d):
            while len(x)-1<d:
                n=len(x);t=np.arange(1,n)/n
                x=np.r_[x[0],t*x[:-1]+(1-t)*x[1:],x[-1]]
            return x
        # Precompute each linear coefficient of c_other * a elevated through degree 7.
        self.ac=[]
        for i in (0,1):
            left=[];right=[]
            for c0,c1 in zip(self.car[1-i,:-1],self.car[1-i,1:],strict=True):
                left.append(elevation(np.array([c0,c1/2,0.]),7))
                right.append(elevation(np.array([0.,c0/2,c1]),7))
            self.ac.append((np.stack(left),np.stack(right)))

    def coordinates(self,y):
        g=self.g
        L=self.L0+y[self.Lcol];H=self.H0+y[self.Hcol]
        if min(H,L)<=0:raise ValueError('Nonpositive proposed length or pole height')
        a=self.a+self.aphi@y[self.rad];b=g.actual_nodes(y[self.geo])
        return a,b,L,H,L/self.L0

    def fields(self,y):
        a,b,L,H,mul=self.coordinates(y);q=np.r_[1.,y[self.rad]]
        P=self.p0+self.v0*mul*self.sbern+mul**2*(self.ff[0]@q)
        V=self.v0+mul*(self.ff[1]@q);A=self.ff[2]@q
        return P,V,A

    def hard_rows(self,y):
        a,b,L,H,mul=self.coordinates(y);P,V,A=self.fields(y)
        B=5/max(self.R_solve,H)
        rows=[(self.opt['positive_radius_floor']-P).ravel(),(P-self.opt['radius_ceiling']).ravel()]
        names=['positive_radius','radius_ceiling']
        # Scale positive Gaussian curvature by pointwise p, not a global minimum.
        aa=A
        while aa.shape[1]<P.shape[1]:
            n=aa.shape[1];t=np.arange(1,n)/n;aa=np.column_stack((aa[:,0],t*aa[:,:-1]+(1-t)*aa[:,1:],aa[:,-1]))
        rows.extend(((aa/B**2-P).ravel(),(-aa/B**2-P).ravel()));names.extend(('gauss_positive_acceleration','gauss_negative_acceleration'))
        for sig,jj in self.chamber.items():
            ids=sorted(jj)
            if ids:
                rows.append(-sig*a[ids]);names.append('turn_sign_'+str(sig))
        for i in (0,1):
            bpair=np.column_stack((b[i,:-1],b[i,1:]))
            f=nodal_product(self.fr[i],bpair);pb=nodal_product(P,bpair)
            cl,cr=self.ac[i];other=cl*a[:-1,None]+cr*a[1:,None]
            rows.extend(((f/B-1).ravel(),(-f/B-1).ravel(),(other/B-pb).ravel(),(-other/B-pb).ravel(),
                         .1*np.array(self.g.b[i],dtype=float)-b[i]))
            names.extend([str(i)+'_'+tag for tag in ('rate+','rate-','angular+','angular-','multiplier_floor')])
        return dict(zip(names,rows,strict=True))

    def restore_radius(self,y):
        g=self.g;write=y.copy();P,V,_=self.fields(y);mul=(self.L0+y[self.Lcol])/self.L0
        mat=np.stack((mul**2*self.ff[0][-1,-1,1:],mul*self.ff[1][-1,-1,1:]))
        rhs=np.array([self.p1-P[-1,-1],self.v1-V[-1,-1]])
        write[self.rad]+=np.linalg.lstsq(mat,rhs,rcond=1e-13)[0]
        return write


def mirror_cloud(X,J,H,design_radius,skip,height_column):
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
        pole_jac=np.zeros((2,3,J.shape[-1]));pole_jac[:,2,height_column]=[1.,-1.]
        pj=np.concatenate(pj+[pole_jac]);nj=np.concatenate(nj+[np.zeros_like(pole_jac)])
    pts=np.concatenate(pos);normals=np.concatenate(normals);tree=cKDTree(pts);radius=max(H,design_radius)/5
    # At the single corner H=design_radius choose the stationary subgradient;
    # all finite proposals repeat the physical max with their candidate H.
    reports=[];allval=[];allJ=[]
    for sign in (-1,1):
        mu=sign*radius
        d,js=tree.query(pts+mu*normals,k=3)
        ii=np.broadcast_to(np.arange(len(pts))[:,None],js.shape).ravel();jj=js.ravel()
        keep=ii!=jj;ii=ii[keep];jj=jj[keep];D=pts[jj]-pts[ii];l2=np.einsum('nc,nc->n',D,D)
        n=normals[ii];den=np.maximum(l2,.06**2);value=(2*mu*np.sum(n*D,axis=1)-l2)/den
        ix=np.argmax(value);reports.append(dict(sign=sign,normalized_max=float(value[ix]),source=int(ii[ix]),target=int(jj[ix]),
            ball_radius=radius,actual_pole_height=H,physical_clearance=float(np.linalg.norm(D[ix]-mu*n[ix])-radius),separation=float(np.sqrt(l2[ix]))))
        # These are actual pairs. Only the most active are rows in a linearized proposal.
        ids=np.argsort(value)[-36:]
        allval.extend(value[ids])
        if jac is not None:
            ii,jj,D,n,den=ii[ids],jj[ids],D[ids],n[ids],den[ids]
            g=(2*mu*np.einsum('nc,ncp->np',D,nj[ii])+2*np.einsum('nc,ncp->np',mu*n-D,pj[jj]-pj[ii]))/den[:,None]
            if H>design_radius:g[:,height_column]+=2*(sign/5)*np.sum(n*D,axis=1)/den
            numerator=2*mu*np.sum(n*D,axis=1)-np.sum(D*D,axis=1)
            active=np.einsum('nc,nc->n',D,D)>.06**2
            dden=2*np.einsum('nc,ncp->np',D,pj[jj]-pj[ii])
            g-=np.where(active,numerator/den**2,0.)[:,None]*dden
            allJ.extend(g)
    return np.asarray(allval),np.asarray(allJ),reports



class Grid:
    def __init__(self,model,n,order,stride):
        self.model=model;self.b=move.Grid(model.g,n,order);self.stride=stride
        g=model.g;j=np.repeat(np.arange(len(g.sp)-1),n);t=np.tile(np.arange(n)/n,len(g.sp)-1)
        self.j=np.r_[j,j[-1]];ts=np.r_[t,1.]
        self.weights=[move.bern(f.shape[1]-1,ts) for f in model.ff]
        self.profile_matrices=[np.einsum('ij,ijk->ik',w,f[self.j]) for w,f in zip(self.weights,model.ff,strict=True)]
        Q,T,U=model.ends[1];self.target=np.array([v for i,j in enumerate((0,len(Q)//4)) for v in (np.arctan2(T[j,i],T[j,2]),Q[j,i],Q[j,2])])
        self.target_z=np.zeros(6);self.target_z[[2,5]]=1.

    def profiles(self,y):
        c=self.model;t=y[c.Lcol]/c.L0+1
        q=np.r_[1.,y[c.rad]]
        return np.stack((c.p0+c.v0*t*self.b.ss+t*t*(self.profile_matrices[0]@q),
                         c.v0+t*(self.profile_matrices[1]@q),self.profile_matrices[2]@q),axis=-1)

    def world(self,y,grad):
        m=self.model;c=m.g;b=self.b;mul=1+y[m.Lcol]/m.L0
        cs=np.column_stack((np.ones(2),y[m.geo].reshape(2,c.m)))
        th=np.einsum('nid,id->ni',b.t,cs)-c.angle0
        gg=np.einsum('nqid,id->nqi',b.tg,cs)-c.angle0
        ang=c.angle0+mul*th;gauss=c.angle0+mul*gg
        tan=np.stack((np.sin(gauss),np.cos(gauss)),axis=-1)
        nor=np.stack((np.cos(gauss),-np.sin(gauss)),axis=-1)
        def cumulative(array):
            return np.concatenate((np.zeros((1,*array.shape[1:])),np.cumsum(array,axis=0)))
        inc=np.einsum('nq,nqik->nik',b.w,tan)
        X=c.pos0+mul*cumulative(inc)
        state=np.concatenate((ang[:,:,None],X),axis=2).reshape(len(ang),6)
        if not grad:return state,None
        di=np.einsum('nq,nqik,nqid->nikd',b.w,nor,b.tg[:,:,:,1:],optimize=True)
        cols=np.concatenate((mul*b.t[:,:,None,1:],mul**2*cumulative(di)),axis=2)
        J=np.zeros((len(ang),2,3,m.n))
        J[:,0,:,:c.m]=cols[:,0];J[:,1,:,c.m:2*c.m]=cols[:,1]
        dil=inc+mul*np.einsum('nq,nqik,nqi->nik',b.w,nor,gg)
        J[:,:,:,m.Lcol]=np.concatenate((th[:,:,None],cumulative(dil)),axis=2)/m.L0
        return state,J.reshape(len(ang),6,m.n)

    def close(self,y):
        model=self.model;out=model.restore_radius(y)
        for _ in range(9):
            X,J=self.world(out,True);e=X[-1]-self.target-out[model.Hcol]*self.target_z
            if np.max(abs(e))<2e-13:return out
            dx=np.linalg.lstsq(J[-1,:,model.geo],-e,rcond=1e-12)[0]
            if not np.all(np.isfinite(dx)) or np.max(abs(dx))>1.2:return None
            out[model.geo]+=dx
        return None

    def hard_rims(self,y,profile):
        """All hard endpoint labels share the same registered choice of lift."""
        c=self.model;H=c.H0+y[c.Hcol];B=5/max(c.R_solve,H);L=c.L0+y[c.Lcol]
        old_s=self.b.ss
        p=profile[:,0];acc=profile[:,2]
        rate=self.b.sign
        if min(p)<=.22 or np.max(abs(acc/p))>=B*B:
            # Keep a stable set of residual families while restoring the physical fields.
            val=max(1.,np.max(abs(acc/np.maximum(p,.05)))-B*B)
            return {'meridian_joint':val,'meridian_global_spin':val,'meridian_chord':val,'unconditional_meridian_joint':val,'unconditional_meridian_spin':val}
        def ev(t):
            u=t*c.L0/L
            modes=[np.interp(u,old_s,v) for v in (p,acc)]
            k=np.clip(np.searchsorted(c.g.sp,u,side='right')-1,0,len(c.g.sp)-2)
            f=[c.car[i,k]+c.car[i,k+1] for i in (0,1)]
            return modes+f
        left,right,labels=c.ends
        first=[x[::self.stride] for x in left];last=[x[::self.stride].copy() for x in right]
        last[0][:,2]+=y[c.Hcol]
        # This floating-point proposal interpolates the profile at the supplied stations.
        # The separated exact-rational final reading evaluates its own integrated clock.
        ref=meridian.clock(ev,old_s*L/c.L0,3,B,True)
        rep=meridian.compare(ref,first,last,labels[::self.stride],(c.p0,c.p1),(c.v0,c.v1),B)
        # h=0 gives P(L)=L e2, center=L e2/2, and V=L²/12 exactly.
        general=dict(length=L,end_angle=0.,P_end=np.array([0.,L,0.]),mean=np.array([0.,L/2,0.]),var=L**2/12,W=B*L)
        un=meridian.compare(general,first,last,labels[::self.stride],(c.p0,c.p1),(c.v0,c.v1),B)
        return dict(unconditional_meridian_joint=un['full_frame_and_displacement_excess']['maximum'],
                    unconditional_meridian_spin=min(r['maximum'] for r in un['signed_common_choice_excess']),
                    meridian_joint=rep['full_frame_and_displacement_excess']['maximum'],
                    meridian_global_spin=min(r['maximum'] for r in rep['signed_common_choice_excess']),
                    meridian_chord=rep['same_label_chord_excess']['maximum'])

    def physical(self,y,with_jac=False):
        c=self.model;X,J=self.world(y,with_jac);pp=self.profiles(y)
        H=c.H0+y[c.Hcol];R=max(c.R_solve,H);B=5/R
        # The working budget accounts for a fixed intended centered ball. Keep the
        # actual height and pole positions in the normal-ball readings.
        pwork=pp.copy();pwork[:,0]=np.maximum(pwork[:,0],.2)
        pwork[:,2]=np.clip(pwork[:,2],-.999*B**2*pwork[:,0],.999*B**2*pwork[:,0])
        vals=location_metrics(X,pwork,R,self.b.sign)
        for name,val in self.hard_rims(y,pp).items():vals[name]=np.array([val])
        hardrows=c.hard_rows(y)
        for key,arow in hardrows.items():vals['Bernstein_'+key]=arow
        balls,balljac,ballinfo=mirror_cloud(X,J if with_jac else None,H,c.R_solve,self.stride,c.Hcol)
        vals['signed_ball_subset']=balls
        end=X[-1]-self.target-y[c.Hcol]*self.target_z
        pg=pp[-1,:2]-np.array([c.p1,c.v1])
        return X,J,pp,vals,np.r_[end,pg],ballinfo

def location_metrics(X,p,H,sign):
    B=5/H;q=p.copy();q[:,0]=np.maximum(q[:,0],.2)
    q[:,2]=np.clip(q[:,2],-.999*B**2*q[:,0],.999*B**2*q[:,0])
    vals=move.body_metrics(X,q,sign,H)
    p,v,a=q.T;K=-a/p;h=p*(B+K/B)/2;d=p*(B-K/B)/2
    speed=np.hypot(v,h);odd=2*np.rint((speed-1)/2)+1
    vals['positive_whole_spin']=np.where((K>0)&(sign!=0),abs(speed-odd)-d,-1.)
    return vals


def summary(grid,y):
    X,J,pp,vals,end,balls=grid.physical(y)
    detail={k:dict(maximum=float(v.max()),index=int(v.argmax())) for k,v in vals.items()}
    geom=np.array([r['maximum'] for k,r in detail.items() if not k.startswith('Bernstein_')])
    hard=max([0.,*map(abs,end),*[r['maximum'] for k,r in detail.items() if k.startswith('Bernstein_')]])
    return dict(physical_peak=float(geom.max()),positive_norm=float(np.linalg.norm(np.maximum(geom,0.))),
        hard_error=float(hard),families=detail,end_differences=end.tolist(),ball_pairs=balls,
        samples=len(X),length=grid.model.L0+y[-2],height=grid.model.H0+y[-1])


def linears(grid,y):
    c=grid.model;X,J,p,values,end,_=grid.physical(y,True);nz=c.n
    Bheight=max(c.R_solve,c.H0+y[-1]);eps=2.e-6
    loc=location_metrics(X,p,Bheight,grid.b.sign);parts=[]
    for k in range(10):
        Xp=X.copy();Xm=Xp.copy();pp=p.copy();pm=p.copy();hp=Bheight;hm=Bheight
        if k<6:Xp[:,k]+=eps;Xm[:,k]-=eps
        elif k<9:pp[:,k-6]+=eps;pm[:,k-6]-=eps
        else:hp=max(c.R_solve,c.H0+y[-1]+eps);hm=max(c.R_solve,c.H0+y[-1]-eps)
        a=location_metrics(Xp,pp,hp,grid.b.sign);b=location_metrics(Xm,pm,hm,grid.b.sign)
        parts.append({key:(a[key]-b[key])/(2*eps) for key in loc})
    t=1+y[c.Lcol]/c.L0;p0,v0=c.p0,c.v0
    mat=np.zeros((len(p),3,nz))
    for k,f in enumerate(grid.profile_matrices):mat[:,k,c.rad]=(t**(2-k))*f[:,1:]
    aa=np.r_[1.,y[c.rad]]
    mat[:,0,c.Lcol]=(v0*grid.b.ss+2*t*(grid.profile_matrices[0]@aa))/c.L0
    mat[:,1,c.Lcol]=(grid.profile_matrices[1]@aa)/c.L0
    rows={};rhs={}
    for key,v in loc.items():
        ids=np.unique(np.r_[np.argsort(v)[-18:],np.flatnonzero(v>-.006)[::3]])
        g=np.stack([f[key][ids] for f in parts],axis=1)
        rows[key]=np.einsum('ij,ijk->ik',g[:,:6],J[ids])+np.einsum('ij,ijk->ik',g[:,6:9],mat[ids])
        rows[key][:,c.Hcol]+=g[:,9];rhs[key]=v[ids]
    # Exact affine-in-coefficients Bernstein representation, with a genuine bilinear
    # radius times b. The derivative is taken at this geometry and actually rechecked after closure.
    gh=c.hard_rows(y);jm={k:np.zeros((len(w),nz)) for k,w in gh.items()}
    rr=grid.hard_rims(y,p);jr={k:np.zeros((1,nz)) for k in rr}
    for k in range(nz):
        h=eps if k>=c.n-2 else 1e-5
        z=np.zeros(nz);z[k]=h
        ap=c.hard_rows(y+z);am=c.hard_rows(y-z)
        for key in gh:jm[key][:,k]=(ap[key]-am[key])/(2*h)
        if k>=c.g.n:
            ap=grid.hard_rims(y+z,grid.profiles(y+z));am=grid.hard_rims(y-z,grid.profiles(y-z))
            for key in rr:jr[key][:,k]=(ap[key]-am[key])/(2*h)
    for key,val in gh.items():
        # Keep every structural sign and positivity row, including equalities at fixed zeros.
        rows['hard_'+key]=jm[key];rhs['hard_'+key]=val
    for key,val in rr.items():rows[key]=jr[key];rhs[key]=np.array([val])
    bv,bj,_=mirror_cloud(X,J,c.H0+y[c.Hcol],c.R_solve,grid.stride,c.Hcol)
    # Freeze only the actual point-pair identities on the provisional row.
    # Both true poles, the signed radius and its chord normalization have their physical variations.
    rows['hard_ball']=bj;rhs['hard_ball']=bv
    E=np.vstack((J[-1],mat[-1,:2]))
    E[:6,c.Hcol]-=grid.target_z
    return rows,rhs,E,end


def step(grid,y,settings):
    c=grid.model;rows,vals,E,err=linears(grid,y)
    A=[];rhs=[]
    for key,mat in rows.items():
        elastic=0. if key.startswith('hard_') and key!='hard_ball' else -1.
        A.extend(np.column_stack((mat,np.full(len(mat),elastic))))
        rhs.extend(-vals[key])
    eq=np.column_stack((E,np.zeros(8)));bounds=[]
    for k,(low,high,trust) in enumerate(zip(*settings,strict=True)):
        bounds.append((max(low-y[k],-trust),min(high-y[k],trust)))
    ans=linprog(np.r_[np.zeros(c.n),1.],A_ub=np.asarray(A),b_ub=np.asarray(rhs),
        A_eq=eq,b_eq=-err,bounds=bounds+[(0.,None)],method='highs')
    return (ans.x[:-1] if ans.success else None),dict(success=bool(ans.success),message=ans.message,
        rows=len(rhs),unknowns=c.n,objective=(float(ans.fun) if ans.success else None))


def score(reports):
    return max(r['physical_peak'] for r in reports)+.035*max(r['positive_norm'] for r in reports)


def allowed(reports):
    return all(r['hard_error']<1.e-8 and max(map(abs,r['end_differences']))<1.e-10 for r in reports)


def find(model,opt,checkpoint):
    work=Grid(model,*opt['work']);select=Grid(model,*opt['selection'])
    y=np.zeros(model.n);geom=model.g.n
    def show(q):return [summary(z,q) for z in (work,select)]
    old=show(y);history=[]
    for i,(yb,ra,dl,dh) in enumerate(opt['joint_trusts']):
        limits=(np.r_[np.full(geom,-.74),np.full(model.na,-opt['radius_control_cap']),opt['length_interval'][0]-model.L0,opt['height_interval'][0]-model.H0],
                np.r_[np.full(geom,1.8),np.full(model.na,opt['radius_control_cap']),opt['length_interval'][1]-model.L0,opt['height_interval'][1]-model.H0],
                np.r_[np.full(geom,yb),np.full(model.na,ra),dl,dh])
        dy,rec=step(work,y,limits);rec['trials']=[];history.append(rec);checkpoint(y,history,old)
        if dy is None:continue
        best=(score(old),y.copy(),old,0.)
        for frac in opt['fractions']:
            q=work.close(y+frac*dy)
            if q is None or np.any(q<limits[0]-1.e-8) or np.any(q>limits[1]+1.e-8):
                rec['trials'].append(dict(scale=frac,closure_or_box=False));continue
            rs=show(q);merit=score(rs);ok=allowed(rs)
            rec['trials'].append(dict(scale=frac,score=merit,admitted=ok,maxima=[r['physical_peak'] for r in rs],
                hard=[r['hard_error'] for r in rs],ends=[r['end_differences'] for r in rs]))
            if ok and merit<best[0]-1e-8:best=(merit,q,rs,frac)
            checkpoint(y,history,old)
        _,y,old,rec['accepted']=best
        checkpoint(y,history,old)
        if allowed(old) and max(r['physical_peak'] for r in old)<opt['stop_at']:break
    return y,history,old

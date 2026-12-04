"""Construct positive continuous turning densities from the saved angular-mass relaxation and measure the resulting physical meridians."""
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq,linprog
import r938_close_the_two_polar_meridians_and_their_shared_metric_with_the_actual_diameter_and_ordered_ball_constraints as joint

frames=joint.frames
plain=joint.plain


def psi(y):
    return .5*y*(3-y*y)


def dpsi(y):
    return 1.5*(1-y*y)


def partition(primal,n,op):
    mass=primal[2:].reshape(2,n);ys=list(np.linspace(0,1,op['standard_break_count']))
    for m in mass:
        for j in np.flatnonzero(m>op['active_mass_floor']):
            y=brentq(lambda v:psi(v)-(j+.5)/n,0.,1.)
            ys.extend(y+d for d in op['source_support_offsets'] if 0<y+d<1)
    knots=[0.]
    for y in sorted(ys):
        if y-knots[-1]>op['minimum_break_spacing'] and 1-y>op['minimum_break_spacing']:knots.append(y)
    return np.array([*knots,1.])


class Integrals:
    def __init__(self,breaks,theta):
        self.breaks=breaks;self.angles=np.asarray(theta)
        self.t=np.r_[np.zeros(3),breaks,np.ones(3)];self.n=len(self.t)-4
        self.bas=BSpline(self.t,np.eye(self.n),3,axis=0)
        self.int=self.bas.antiderivative()
    def mass(self,y):
        return self.int(y)-self.int(0.)
    def moments(self,axis,requested,order):
        y=np.unique(np.r_[0.,self.breaks,requested,1.])
        t,w=frames.gauss(order);width=np.diff(y)
        s=y[:-1,None]+width[:,None]*t
        b=self.bas(s)*((width[:,None]*w)[:,:,None])
        th=self.angles[axis]*psi(s)
        def primitive(u):return np.vstack((np.zeros(self.n),np.cumsum(np.einsum('ijk,ij->ik',b,u),axis=0)))
        idx=np.searchsorted(y,requested)
        return primitive(np.cos(th))[idx],primitive(np.sin(th))[idx]


class Physical:
    def __init__(self,sh,defs,hard,op,grid):
        self.shape=sh;self.op=op;self.n=sh.n;self.dim=2+2*sh.n+1
        self.theta=np.asarray(defs['angles']);self.ell=np.asarray(defs['ell'])
        self.P=float(defs['Pj']);self.v=float(defs['vj'])
        self.end=np.column_stack((defs['D'][:,0],float(defs['H'])-defs['D'][:,1]))
        self.delta=op['mandatory_turn_reserve']
        self.y=np.unique(np.r_[sh.breaks,grid])
        self.hard=hard
        # Full affine coordinates in units of the unknown world radius r.
        self.X,self.N=self.maps(self.y,14)
        self.upper=[]
        for j in range(2):
            for sign in (-1,1):
                x=self.X[j].copy();n=self.N[j].copy();x[:,j]*=sign;n[:,j]*=sign
                self.upper.append((x,n,j))
        xp=np.zeros((len(hard[0]),3,self.dim+1));xp[:,:,1]=hard[0]
        self.upper.append((xp,hard[1],2))
        self.cloud=np.concatenate([x for x,n,tag in self.upper])
        self.normals=np.concatenate([n for x,n,tag in self.upper])
        self.tags=np.concatenate([np.full(len(n),tag) for x,n,tag in self.upper])
        self.A=[];self.b=[];self.E=[];self.d=[]
        rr=lambda:np.zeros(self.dim+1)
        for i in range(2):
            j=2+i*self.n
            for dim,which in ((i,0),(2,1)):
                a=self.X[i][-1,dim].copy();a[1]-=self.end[i,which];self.eq(a)
            a=rr();a[j]=1.;a[j+1]=-1.;self.eq(a)
        a=rr();a[-1]=(1+self.delta)*(self.theta[0]-self.theta[1])
        a[2:2+self.n]=sh.mass(1.);a[2+self.n:2+2*self.n]=-sh.mass(1.);self.eq(a)
        a=rr();a[2+self.n-1]=-np.sqrt(self.theta[1]*self.ell[1]/(self.theta[0]*self.ell[0]));a[2+2*self.n-1]=1.;self.eq(a)
        # Work in an inscribed polygon. Its boundary is inside the true radius-five disk.
        directions=op['radial_polygon_sides'];radius=op['normalized_radius']*np.cos(np.pi/directions)-op['polygon_reserve']
        for i in range(2):
            for angle in np.arange(directions)*(2*np.pi/directions):
                a=np.cos(angle)*self.X[i][:,i]+np.sin(angle)*self.X[i][:,2]
                a[:,-1]-=radius;self.rows(a)
        a=rr();a[1]=np.max(np.linalg.norm(hard[0],axis=1));a[-1]=-op['normalized_radius'];self.le(a)
        # An upper bound on excess density relative to angular speed permits a distinct, smoother physical solution.
        for i in range(2):
            for j,y in enumerate(self.y):
                a=rr();a[2+i*self.n:2+(i+1)*self.n]=sh.bas(y)
                a[-2]=-(self.theta[i]*dpsi(y)+op['tip_weight_floor']);self.le(a)
        self.bounds=[(0.,5.),(op['inverse_radius_minimum'],op['inverse_radius_maximum'])]+[(0.,None)]*(2*self.n)+[(0.,None)]
        for i in range(2):
            self.bounds[2+(i+1)*self.n-1]=(op['terminal_center_speed_minimum'],None)

    def maps(self,y,order):
        X=[];N=[]
        for i in range(2):
            c,s=self.shape.moments(i,y,order);a=self.theta[i]*psi(y)
            x=np.zeros((len(y),3,self.dim+1));n=np.zeros((len(y),3))
            sl=slice(2+i*self.n,2+(i+1)*self.n)
            n[:,i]=np.sin(a);n[:,2]=np.cos(a)
            x[:,i,sl]=c;x[:,2,sl]=-s;x[:,2,0]=1.
            x[:,i,-1]=(1+self.delta)*n[:,i];x[:,2,-1]=(1+self.delta)*(n[:,2]-1)
            X.append(x);N.append(n)
        return X,N

    def le(self,v):
        self.A.append(v[:-1]);self.b.append(-v[-1])
    def rows(self,a):
        self.A.extend(a[:,:-1]);self.b.extend(-a[:,-1])
    def eq(self,v):
        self.E.append(v[:-1]);self.d.append(-v[-1])

    def contact_support(self,candidate,number):
        v=np.r_[candidate,1.]
        X=np.einsum('ijk,k->ij',self.cloud,v);C=X-self.normals
        worst=[]
        for i in range(len(X)):
            # Upper-cap contracted-center supports are sufficient for both normal ball signs.
            # Fixed rim against itself and each individual plane curve are measured separately.
            which=np.flatnonzero(self.tags!=self.tags[i])
            gaps=(C[which]-C[i])@self.normals[i]
            for j in np.argsort(gaps)[-2:]:
                if gaps[j]>self.op['support_stop']:worst.append((float(gaps[j]),i,int(which[j])))
        worst.sort(reverse=True)
        return worst[:number]

    def solve(self,objective,extra=()):
        a=list(self.A);b=list(self.b)
        for row,r in extra:a.append(row);b.append(r)
        return linprog(objective,A_ub=np.stack(a),b_ub=np.array(b),A_eq=np.stack(self.E),b_eq=np.array(self.d),bounds=self.bounds,method='highs')

    def local_weight(self,y,i,coeff,zeta):
        return ((1+self.delta)*self.theta[i]*psi(y)+self.shape.mass(y)@coeff)/zeta

    def sample(self,var,x,order):
        h,zeta=var[:2];H=h/zeta;r=1/zeta
        cs=np.stack([var[2+i*self.n:2+(i+1)*self.n] for i in range(2)])
        lengths=[self.local_weight(1.,i,cs[i],zeta) for i in range(2)]
        R=float(np.mean(lengths));allpos=[];allt=[];alln=[];ally=[]
        for i,c in enumerate(cs):
            # The recovered density gives a strictly increasing physical arclength, including both endpoint limits.
            length=lengths[i]
            y=np.array([0. if u==0 else (1. if u==1 else brentq(
                lambda t:self.local_weight(t,i,c,zeta)-u*length,0.,1.,xtol=1e-14)) for u in x])
            th=self.theta[i]*psi(y);dy=self.theta[i]*dpsi(y)
            a,b=self.shape.moments(i,y,order)
            rr=((1+self.delta)*np.sin(th)+a@c)/zeta
            drop=((1+self.delta)*(1-np.cos(th))+b@c)/zeta
            n=zeta*dy/((1+self.delta)*dy+self.shape.bas(y)@c)
            allpos.append(np.stack((rr,drop),axis=1));allt.append(th);alln.append(n);ally.append(y)
        return dict(H=H,r=r,R=R,coeff=cs,lengths=lengths,n=np.stack(alln,axis=1),
                    angle=np.stack(allt,axis=1),pos=np.stack(allpos,axis=1),y=np.stack(ally,axis=1))

    def clock(self,t,x):
        R=t['R'];r=t['r'];n=t['n'];K0=np.prod(n[0])
        # Linear physical mu, with the pole product and the two curvature limits of these actual densities.
        tail=min(.0001,.015*r*min(t['coeff'][:,-1]**2)/(max(self.theta)*R))
        knots=np.unique(np.r_[[0,.0001,.0007,.004],np.linspace(.012,.988,self.op['clock_knots']),[.996,.9993,1-tail,1.]])
        H,I,II=joint.tables(knots,x);eH,eI,eII=joint.tables(knots,[1.])
        A=[];b=[]
        for i in range(2):
            A.append(r*H+(n[:,i,None]*R**2)*II);b.append(n[:,i]*R*x)
        A=np.vstack(A);b=np.concatenate(b)
        # The slack has physical curvature units after normalization by P n, with a positive near-tip floor.
        scale=np.maximum(.03,abs(b))
        eq=[R*eI[0],R*R*eII[0]];d=[1+self.v,R-self.P]
        bounds=[(0.,None)]*len(knots)
        for k,val in [(0,0.),(1,K0*R*knots[1]),(-2,3*self.theta[0]*self.ell[0]*self.P/
                    (r*t['coeff'][0,-1])**2 * R*(1-knots[-2])),(-1,0.)]:
            bounds[k]=(val,val)
        prog=linprog(np.r_[np.zeros(len(knots)),1.],A_ub=np.column_stack((A,-scale)),b_ub=b,
            A_eq=np.column_stack((np.array(eq),np.zeros(2))),b_eq=d,bounds=bounds+[(-.02,None)],method='highs')
        if not prog.success:return None,dict(success=False,message=str(prog.message))
        mu=prog.x[:-1];P=R*x-R*R*II@mu;v=1-R*I@mu;K=np.r_[K0,(H@mu)[1:]/P[1:]]
        return (knots,mu),dict(success=True,linear_shape_epigraph=float(prog.x[-1]),terminal_moments=[float(P[-1]-self.P),float(v[-1]+self.v)])

    def read(self,var,x,order,clock,hard):
        t=self.sample(var,x,order);R,r,H=t['R'],t['r'],t['H'];pos,theta,n=t['pos'],t['angle'],t['n']
        ended=pos[-1]-np.column_stack((self.end[:,0],H-self.end[:,1]))
        allx=[];alln=[]
        for i in range(2):
            for a in (-1.,1.):
                X=np.zeros((len(x),3));N=np.zeros_like(X)
                X[:,i]=a*pos[:,i,0];X[:,2]=H-pos[:,i,1];N[:,i]=a*np.sin(theta[:,i]);N[:,2]=np.cos(theta[:,i])
                allx.append(X);alln.append(N)
        X=np.vstack((*allx,hard[0]));N=np.vstack((*alln,hard[1]));flip=np.array([1.,1.,-1.]);X=np.vstack((X,X*flip));N=np.vstack((N,N*flip))
        max_norm=float(np.linalg.norm(X,axis=1).max());bpos=bneg=-np.inf
        for i in range(0,len(X),48):
            D=X[None,:,:]-X[i:i+48,None,:]
            d2=np.einsum('ijk,ijk->ij',D,D);proj=np.einsum('ik,ijk->ij',N[i:i+48],D)
            den=np.maximum(d2,.06**2);ok=d2>1e-18
            bpos=max(bpos,np.max(np.where(ok,(2*r*proj-d2)/den,-np.inf)))
            bneg=max(bneg,np.max(np.where(ok,(-2*r*proj-d2)/den,-np.inf)))
        delta=R*(x[None,:]-x[:,None]);need=2*(max_norm/5)*np.sin(np.minimum(np.sqrt(1-1e-6)*np.maximum(delta,0)/(2*max_norm/5),np.pi/2))
        lengths=np.linalg.norm(pos[None,:,:,:]-pos[:,None,:,:],axis=-1)
        cg=np.where(delta[:,:,None]>.035,need[:,:,None]-lengths,-np.inf)
        rep=dict(H=H,R=R,r=r,end_position_error=ended,maximum_end_error=float(np.max(abs(ended))),
            length_difference=float(t['lengths'][0]-t['lengths'][1]),largest_n=n.max(axis=0),
            largest_origin_radius=max_norm,diameter_cloud_upper=2*max_norm,
            normal_ball_signed_maxima=[bneg,bpos],radius_over_5r=max_norm/(5*r)-1,true_radial_chord_defect=float(np.max(cg)))
        field=dict(x=x,rho=R*x,theta=theta,n=n,pos=pos,y=t['y'])
        if clock is not None:
            k,mu=clock
            B,M,Z=joint.tables(k,x);P=R*x-R*R*Z@mu;v=1-R*M@mu;K=np.r_[np.prod(n[0]),(B@mu)[1:]/P[1:]]
            ell=np.vstack((n[0,::-1],K[1:-1,None]/n[1:-1],self.ell*self.P/P[-1]))
            q=frames.quarter(x,P,v,K,theta,pos,1/r)
            rep.update(maximum_transverse=ell.max(axis=0),transverse_limit=1/r,quarter_max=np.max(q,axis=1),min_P_over_x=min(P[1:]/x[1:]))
            field.update(P=P,P_rho=v,K=K,ell=ell,quarter=q)
        return rep,field


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();op=cfg['operator'];doc=dict(status='entered',solves=[],worlds=[],previous_measure_solves=0,old_nonlinear_meridian_fits=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,q):print(tag,json.dumps(plain(q),allow_nan=False),flush=True)
    def read(k):
        v=cfg['input_objects'][k];p=tmp/v['name']
        with p.open('rb') as f:assert p.stat().st_size==v['bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==v['sha256']
        if p.suffix=='.json':return json.loads(p.read_text())
        with np.load(p,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
    def archive(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    try:
        save()
        primal=np.array(read('primal')['relaxed_primal']);n=(len(primal)-2)//2
        if n!=192:raise ValueError('Missing unaltered fine relaxation')
        defs=read('definition');native=read('native');ruling=joint.sp.NativeRuling.restore(read('state'))
        def hard(n):
            u=np.unique(np.r_[np.arange(n)*2*np.pi/n,0.,np.pi/2])
            X=[native['X'][::max(1,len(native['X'])//n)]];N=[native['N'][::max(1,len(native['N'])//n)]]
            for s in op['hard_collar']:
                w=ruling.rectangle(s,u)[0];a=np.cross(w[0,1],w[1,0]);a/=np.linalg.norm(a,axis=1)[:,None]
                X.append(w[0,0]);N.append(a)
            return np.vstack(X),np.vstack(N)
        sh=Integrals(partition(primal,n,op),defs['angles'])
        cloud=hard(op['work_angles']);work=None
        for radius_cap in op['radius_trials']:
            oo=dict(op,normalized_radius=radius_cap)
            attempt=Physical(sh,defs,cloud,oo,np.linspace(0.,1.,op['working_stations']))
            objective=np.zeros(attempt.dim);objective[1]=-1.
            first=attempt.solve(objective)
            doc['solves'].append(dict(stage='physical_radius',normalized_radius=radius_cap,success=bool(first.success),message=str(first.message)))
            if first.success:work=attempt;break
        if work is None:raise RuntimeError('No closed member of the chosen physical density space at the tested radii')
        zeta=np.zeros(work.dim);zeta[1]=-1.
        smooth=np.zeros(work.dim);smooth[-1]=1.
        worlds=[];reserved=[];seen=set();cuts=set()
        def keep(name,y,what):
            if any(max(abs(y[:2+2*sh.n]-v[:2+2*sh.n]))<1e-8 for _,v in worlds):return
            worlds.append((name,y.copy()));doc['solves'].append(dict(stage=name,physical=True,inverse_radius=y[1],peak_density=y[-1],**what));save()
        for step in range(op['support_steps']+1):
            sol=first if step==0 else work.solve(zeta)
            if not sol.success:
                doc['solves'].append(dict(stage='contracted_support',iteration=step,physical=False,message=str(sol.message)));save();break
            if step==0:
                keep('minimum_diameter_without_cap_support_cuts',sol.x,dict(added=0))
                ss=work.solve(smooth,[(zeta.copy(),-(sol.x[1]-op['initial_inverse_radius_loss']))])
                if ss.success:keep('balanced_moving_axes_before_support_exchange',ss.x,dict(added=0))
            contacts=work.contact_support(sol.x,op['supports_per_step'])
            added=0
            for gap,i,j in contacts:
                if (i,j) in cuts:continue
                cuts.add((i,j));nr=work.normals[i]
                row=nr@(work.cloud[j]-work.cloud[i])
                row[-1]+=1-nr@work.normals[j]
                work.le(row);added+=1
            doc['solves'].append(dict(stage='contracted_support',iteration=step,added=added,largest=contacts[0][0] if contacts else 0.))
            if not added or step==op['support_steps']:
                keep('minimum_diameter_with_active_cap_supports',sol.x,dict(added=len(cuts)))
                for loss in op['allowed_inverse_radius_losses']:
                    outrow=zeta.copy()
                    ssol=work.solve(smooth,[(outrow,-(sol.x[1]-loss))])
                    if ssol.success:keep('density_balance_at_inverse_radius_loss_'+str(loss),ssol.x,dict(added=len(cuts)))
                    else:doc['solves'].append(dict(stage='density_balance',loss=loss,physical=False,message=str(ssol.message)))
                break
            if step+1==op['support_steps']:keep('last_preliminary_supported_world',sol.x,dict(added=len(cuts)))
        if not worlds:raise RuntimeError('No density in the common closed-position family met the finite radius supports')
        tests=[hard(a) for m,p,order,a in op['held']]
        for i,(name,y) in enumerate(worlds):
            x=np.unique(np.r_[0.,.0001,.0007,np.linspace(.002,.998,op['clock_tests']),.9993,.9999,1.])
            tg=work.sample(y,x,18);clock,cr=work.clock(tg,x)
            rec=dict(name=name,clock=cr,selected=y,normalized_radius_used=work.op['normalized_radius'],hard_joint=work.contact_support(y,3),held=[])
            df=dict(breaks=sh.breaks,density=tg['coeff'],parameters=y,delta=work.delta,theta=work.theta,
                    Pj=work.P,vj=work.v,ell=work.ell,H=tg['H'],R=tg['R'],r=tg['r'],positions=work.end)
            if clock is not None:df.update(mu_knots=clock[0],mu=clock[1])
            rec['definition']=archive('physical-positive-turn-meridian-densities-%d.npz'%i,**df)
            doc['worlds'].append(rec);save()
            for j,((m,phase,order,a),fixed) in enumerate(zip(op['held'],tests)):
                xx=np.unique(np.r_[0.,.00013,(np.arange(m)+phase)/m,.99991,1.])
                rep,fields=work.read(y,xx,order,clock,fixed)
                rep['archive']=archive('real-integrated-angular-densities-%d-on-layout-%d.npz'%(i,j),**fields)
                rec['held'].append(rep);save()
            emit('POSITIVE_DENSITY_ACTUAL_MERIDIANS',dict(name=name,clock=cr,checks=rec['held'],definition=rec['definition']));save()
        doc['status']='complete';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('POSITIVE_DENSITY_MERIDIANS_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns'],error=doc.get('error')))
if __name__=='__main__':main()

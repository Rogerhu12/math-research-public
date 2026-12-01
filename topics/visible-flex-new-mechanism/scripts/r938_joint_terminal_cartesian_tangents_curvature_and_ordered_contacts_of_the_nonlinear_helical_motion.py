"""Endpoint and adjacent nonlinear helical arcs with the same material Cartesian addition on every integral path."""
import numpy as np
from scipy.optimize import linprog
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import R,chart
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import functions
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import interval_time,physical_time_for
from r938_nonlinear_helical_time_with_two_exact_endpoint_fields import position
from r938_fit_the_true_twisted_helical_position_at_its_measured_contact_and_metric_extrema import stages
from r938_complete_spatial_jets_and_integrated_contacts_of_the_nonlinear_helical_time_edges import SegmentField


def frames(labels):
    out=[]
    for c in chart(labels):
        e=c[1]/np.linalg.norm(c[1]);f=c[2]-(c[2]@e)*e
        out.append((c[0],e,f/np.linalg.norm(f)))
    return out

def choose_centers(donor,number):
    rows=donor['current_observations']
    terminal=[row for row in rows if row['geometric_time']==1.]
    tail=[row for row in rows if row['geometric_time']>.91]
    if not terminal:raise ValueError('terminal observers missing')
    keys=[]
    for group in (terminal,tail):
        for fn,col in ((lambda r:r['operator'],'gram_peak'),(lambda r:r['curvature'][0],'curvature'),
                       (lambda r:r['balls'][0],'balls'),(lambda r:-r['minimum'][1],'minimum')):
            for row in sorted(group,key=fn,reverse=True)[:4]:
                v=row[col]
                keys.extend(v[1:3] if col=='balls' else [v[1] if col=='curvature' else v[0]])
    result=[];points=[]
    for lab in keys:
        p=chart([lab])[0,0]
        if all(np.linalg.norm(p-v)>.023 for v in points):
            points.append(p);result.append(tuple(lab))
        if len(result)==number:break
    return result

def columns(M,F,r):
    one=np.zeros_like(M[:,:,:1]);one[:,0]=1.
    return np.concatenate((one,M/np.array((.5,R,R)),functions(M,F,r)),axis=2)

def weight(t,start):
    z=np.clip((t-start)/(1.-start),0.,1.)
    return float(z**3*(10.-15*z+6*z*z))

class Moments:
    def __init__(self,value):self.value=value
    def moments(self,*args):return self.value[:,0],self.value[:,1],self.value[:,2]

class TerminalArc(SegmentField):
    def configure(self,flow,poses,centers,radius):
        self.flow=flow;self.poses=poses;self.fresh=frames(centers)
        self.B=columns(self.mesh.material,self.fresh,radius)
        self.Bshort=[base.reduce(columns(base.raw,self.fresh,radius)) for base,_ in self.short]
        self.prepared_values={}

    def at(self,e,h):
        key=(e,h)
        if key in self.prepared_values:return self.prepared_values[key]
        mesh=self.mesh;a,qa=self.fetch_node(e);b,qb=self.fetch_node(e+1)
        if h==0.:Y=a;small=qa
        elif h==1.:Y=b;small=qb
        elif not np.any(self.flow[e]):
            Y=(1.-h)*a+h*b;small=[(1.-h)*p+h*q for p,q in zip(qa,qb,strict=True)]
        else:
            g=self.poses[str(e)]
            p,c=stages(self.flow[e],np.asarray(g['pivot']),g['width'])
            Y=position(a,b,mesh.material,h,p,c)
            small=[]
            for (_,chunks),x,y in zip(self.short,qa,qb,strict=True):
                u=0;parts=[]
                for M,_ in chunks:
                    v=u+len(M);parts.append(position(x[u:v],y[u:v],M,h,p,c));u=v
                small.append(np.concatenate(parts))
        moments=[base.reduce(x) for (base,_),x in zip(self.short,small,strict=True)]
        t=float(self.nodes[e] if h==0. else self.nodes[e+1] if h==1. else interval_time(self.nodes[e],self.nodes[e+1],h))
        phys=float(physical_time_for(self.nodes,t))
        self.prepared_values[key]=(t,phys,Y,moments)
        return self.prepared_values[key]

    def read(self,e,h,coeff,start,derivatives=False):
        t,phys,Y,base=self.at(e,h);w=weight(phys,start);mesh=self.mesh
        extra=w*coeff
        actual=Y+self.B@extra
        ms=[x+B@extra for x,B in zip(base,self.Bshort,strict=True)]
        old=mesh.short.tables
        try:
            mesh.phase=t;mesh.fields={(t,mesh.seed):actual};mesh.primitives={t:actual}
            mesh.actual_key=None;mesh.derivative_key=None;mesh.cache=None
            mesh.frenet_key=None;mesh.registration_key=None;mesh.short.tables=[Moments(x) for x in ms]
            row,packet=mesh.sample(self.zero,1.,self.radius_for_observation)
            row=dict(row,geometric_time=t,physical_time=phys,edge=e,fraction=h)
            if t==1.:row['both_parities']=mesh.parity(packet)
            rows=self.cuts(packet,row,ms,w) if derivatives else []
            return row,rows
        finally:
            mesh.short.tables=old;mesh.phase=None;mesh.actual_key=None;mesh.derivative_key=None
            mesh.cache=None;mesh.frenet_key=None;mesh.registration_key=None

    def cuts(self,packet,row,moments,w):
        Y,N=packet[:2];P=Y[:,0];T=Y[:,1:3];metric=T@T.transpose(0,2,1)
        m=self.mesh;B=self.B;tau=self.radius_for_observation
        whiten=m.W@T;vv,d=np.linalg.eigh(whiten@whiten.transpose(0,2,1))
        inv=np.linalg.inv(np.linalg.cholesky(metric))
        S=np.einsum('nkd,nd->nk',Y[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        curv,ax=np.linalg.eigh(inv@S@inv.transpose(0,2,1));ax=inv.transpose(0,2,1)@ax
        rows=[]
        for j in (0,1):
            error=vv[:,j]-1.
            for i in np.argsort(-abs(error))[:6]:
                a=d[i,:,j]@m.W[i]
                J=2.*np.outer(a@B[i,1:3],a@T[i])
                rows.append((0,abs(error[i]),w*np.sign(error[i])*J))
            for i in np.argsort(-abs(curv[:,j]))[:5]:
                a=ax[i,:,j];a2=np.array((a[0]**2,2*a[0]*a[1],a[1]**2))
                v=curv[i,j];cov=Y[i,3:]@np.linalg.solve(metric[i],T[i]).T
                J=np.outer(a2@(B[i,3:]-cov@B[i,1:3]),N[i])-2*v*np.outer(a@B[i,1:3],a@T[i])
                rows.append((1,tau*abs(v),w*tau*np.sign(v)*J))
        ids={tuple(v):i for i,v in enumerate(m.labels)}
        u,v=[ids[tuple(k)] for k in row['balls'][1:3]]
        for i,j in ((u,v),(v,u)):
            if (i,j) in m.short.same or (j,i) in m.short.same:continue
            if (i,j) in m.short.index:
                idx,side=m.short.index[i,j]
                chord=moments[-1][idx,0];target=moments[-1][idx,side]
                dc=self.Bshort[-1][idx,0];dt=self.Bshort[-1][idx,side]
            else:
                chord=target=P[j]-P[i];dc=dt=B[j,0]-B[i,0]
            sq=chord@chord
            if sq<=0.:continue
            vcoeff=np.linalg.solve(metric[i],T[i]@target)
            val=2*tau*(N[i]@target)/sq
            J=(2*tau*np.outer(dt-vcoeff@B[i,1:3],N[i])-2*val*np.outer(dc,chord))/sq
            rows.append((2,abs(val),w*np.sign(val)*J))
        if row['geometric_time']==1.:
            i,j=row['chord_record']['indices']
            delta=P[j]-P[i];new=np.linalg.norm(delta);old=np.linalg.norm(m.f[j,0]-m.f[i,0])
            if new>0. and new!=old:
                rows.append((3,.5*abs(new-old),.5*np.sign(new-old)*np.outer(B[j,0]-B[i,0],delta/new)))
        return rows

def direction(rows,peaks,trust,kind,material_floor):
    count=rows[0][2].shape[0];n=count*3
    A=[];rhs=[]
    for fam,value,J in rows:
        a=np.zeros(n+3)
        if fam==3:
            if value<material_floor:continue
            a[:n]=-J.ravel();limit=value-material_floor
        else:
            a[:n]=J.ravel()/peaks[fam];a[n+fam]=-1.;limit=-value/peaks[fam]
        A.append(a);rhs.append(limit)
    A=np.array(A)
    norm=np.maximum(1.,abs(A[:,:n]).max(axis=0));A[:,:n]/=norm
    costs=np.array(([1.,.40,.40],[.55,1.,.40],[.55,.40,1.])[kind%3])
    sol=linprog(np.r_[np.zeros(n),costs],A_ub=A,b_ub=rhs,
                bounds=[(-trust,trust)]*n+[(0.,1.015)]*3,method='highs')
    meta=dict(status=int(sol.status),message=sol.message,rows=len(rhs))
    if not sol.success:return None,meta
    step=(sol.x[:n]/norm).reshape(-1,3)
    meta.update(maximum=float(abs(step).max()),predicted=(sol.x[n:]*peaks).tolist())
    return step,meta

"""Material-dependent positive time denominators on the true cubic sphere and its integral paths."""
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from scipy.optimize import linprog

from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import compose,prod
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import functions
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import (
    frames, Moments, TerminalArc)
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter,bracket,physical_time_for
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,stack,total,linear
from r938_full_time_relative_gram_spectra_of_the_implicit_chord_area_motion import (
    AreaGram,bisect_poly,control_range,dot,eigenvalues)
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import world


class MaterialPoles:
    def __init__(self,M,sites,width):
        self.n=len(M);self.blocks=[];self.spec=sites
        for item,(c,e,f) in zip(sites,frames([x['label'] for x in sites]),strict=True):
            r=float(width)
            d=M[:,0]-c
            ii=np.flatnonzero(np.einsum('ij,ij->i',d,d)<r*r)
            field=M[ii]
            B=functions(field,[(c,e,f)],r)
            diff=field.copy();diff[:,0]-=c
            x=(diff@e)/r
            self.blocks.append((ii,B,x,parameter(item['time']),item['width']))

    @staticmethod
    def columns(block,s):
        ii,B,x,focus,width=block
        u=x.copy();u[:,0]+=s
        v=u[:,0];den=1.+v*v
        inv=compose(u,1./den,-2.*v/den**2,(6.*v*v-2.)/den**3)
        gain=s/(1.+((s-focus)/width)**2)
        return gain*np.stack([prod(inv,b) for b in np.moveaxis(B,2,0)],axis=2)

    def jet(self,s,amplitudes):
        value=np.zeros((self.n,6,3))
        for data,A in zip(self.blocks,amplitudes,strict=True):
            if len(data[0]) and np.any(A):
                value[data[0]]+=self.columns(data,s)@A
        return value

    def basis(self,s,table=None):
        # Only six columns are allocated on the raw Gauss samples at once.
        result=[]
        for data in self.blocks:
            x=np.zeros((self.n,6,6))
            if len(data[0]):x[data[0]]=self.columns(data,s)
            result.append(x if table is None else table.reduce(x))
        return np.concatenate(result,axis=2)

    def white_derivative(self,S,amplitudes,W):
        lo=np.zeros((self.n,2,3));hi=lo.copy()
        for (ii,B,x,focus,width),A in zip(self.blocks,amplitudes,strict=True):
            if not np.any(A) or not len(ii):continue
            u=Box(x[:,0])+S;den=1.+u.sq()
            clock=S/(1.+((S-focus)/width).sq())
            f=clock/den;df=-2.*u*clock/den.sq()
            # Native jets and the whitening matrix here are fixed binary inputs.
            J=(f[:,None,None]*Box(B[:,1:3])+df[:,None,None]*Box(x[:,1:3,None])*Box(B[:,None,0,:]))
            native=linear(J,A)
            white=stack([total(Box(W[ii,i,:,None])*native,axis=1) for i in range(2)],axis=1)
            X=Box(lo[ii],hi[ii])+white;lo[ii]=X.lo;hi[ii]=X.hi
        return Box(lo,hi)


class RealPosition:
    def __init__(self,sh,op,sites,radius):
        self.sh=sh;self.op=op;self.poles=MaterialPoles(sh.mesh.material,sites,radius)
        self.gauss=[MaterialPoles(tab.base.raw,sites,radius) for tab in sh.mesh.short.tables]
        self.zero=np.zeros((2,sh.mesh.nvar,3))

    def area(self,A,rule,t):
        sh=self.sh;m=sh.mesh;m.select(t);coeff=self.op.coefficients(sh,t)
        added=self.poles.jet(parameter(t),A)
        Y=(m.primitives[t]+m.b@coeff+added)[rule.ids]
        value=float(rule.w@np.linalg.norm(np.cross(Y[:,1],Y[:,2]),axis=1))
        return dict(geometric_time=t,applied_area=value,reference_area=rule.area,relative_area=value/rule.area)

    def read(self,t,A,differentials=False):
        m=self.sh.mesh;m.select(t);s=parameter(t);q=self.op.coefficients(self.sh,t)
        if np.any(q[-6:]):raise ValueError('unexpected nonlinear angular parameter in received cubic')
        actual=m.primitives[t]+m.b@q+self.poles.jet(s,A)
        tables=m.short.tables;mom=[]
        for tab,pol in zip(tables,self.gauss,strict=True):
            base=np.stack(tab.moments(t,m.seed,q[-6:].ravel(),q[:-6]),axis=1)
            mom.append(base+tab.base.reduce(pol.jet(s,A)))
        try:
            m.phase=t;m.fields={(t,m.seed):actual};m.primitives={t:actual}
            m.actual_key=m.derivative_key=m.cache=m.frenet_key=m.registration_key=None
            m.short.tables=[Moments(V) for V in mom]
            row,packet=m.sample(self.zero,1.,self.sh.tau)
            e,h=bracket(self.sh.nodes,t);row=dict(row,geometric_time=t,physical_time=physical_time_for(self.sh.nodes,t),edge=e,fraction=h)
            if t==1.:row['both_parities']=m.parity(packet)
            if not differentials:return row
            B=self.poles.basis(s)
            small=[pol.basis(s,tab.base) for pol,tab in zip(self.gauss,tables,strict=True)]
            info=SimpleNamespace(mesh=m,B=B,Bshort=small,radius_for_observation=self.sh.tau)
            cuts=[v for v in TerminalArc.cuts(info,packet,row,mom,1.) if v[0] in (0,1,2)]
            for i in range(len(mom)-1):
                tmp=SimpleNamespace(mesh=m,B=B,Bshort=[small[i]],radius_for_observation=self.sh.tau)
                cuts.extend(v for v in TerminalArc.cuts(tmp,packet,row,[mom[i]],1.) if v[0]==2)
            tangents=m.W@packet[0][:,1:3]
            ev,vec=np.linalg.eigh(tangents@tangents.swapaxes(1,2))
            for i in np.argsort(ev[:,0])[:5]:
                a=vec[i,:,0]@m.W[i]
                cuts.append((3,float(1.-ev[i,0]),-2.*np.outer(a@B[i,1:3],a@packet[0][i,1:3])))
            return row,cuts
        finally:
            m.short.tables=tables;m.phase=None
            m.actual_key=m.derivative_key=m.cache=m.frenet_key=m.registration_key=None


def change(readers,A,times,current,trust):
    cuts=[cut for rd in readers for t in times for cut in rd.read(t,A,True)[1]]
    k=np.array([v[0] for v in cuts],int)
    V=np.array([v[1] for v in cuts])/current[k]
    J=np.stack([v[2].ravel() for v in cuts])/current[k,None]
    n=J.shape[1];H=np.column_stack((J,np.zeros((len(k),4))))
    H[np.arange(len(k)),n+k]=-1.
    lim=np.maximum(1.,abs(J).max(axis=0))**.65
    box=[(-trust/z,trust/z) for z in lim]
    sol=linprog(np.r_[np.zeros(n),[1.,.085,.11,.045]],A_ub=H,b_ub=-V,
                bounds=box+[(0.,1.00005),(0.,1.004),(0.,1.004),(0.,1.003)],method='highs')
    meta=dict(number_of_source_rows=len(k),variables=n,times=times,status=int(sol.status),message=sol.message)
    if not sol.success:return None,meta
    return sol.x[:n].reshape(A.shape),dict(meta,predicted=(sol.x[n:]*current).tolist())


def endpoint_drift(sites,A):
    # Treat the generated binary center and frame components as the fixed
    # spatial design coefficients. On |M-c|<radius, each projected coordinate
    # has absolute value at most the rational L1 norm of its frame vector.
    fee=Q(0)
    for row,v,(_,e,f) in zip(sites,A,frames([x['label'] for x in sites]),strict=True):
        width=Q(float(row['width']));focus=Q(float(parameter(row['time'])))
        gain=1/(1+((1-focus)/width)**2)
        x=sum(abs(Q(float(z))) for z in e);y=sum(abs(Q(float(z))) for z in f)
        terms=(1,x,y,x*x/2,x*y,y*y/2)
        fee+=gain*sum(m*sum(abs(Q(float(z))) for z in vector) for m,vector in zip(terms,v,strict=True))
    return fee


class FiniteTimeCover:
    def __init__(self,reader,table,base_cover,depth):
        sh=reader.sh;op=reader.op;m=sh.mesh;self.reader=reader;self.cells=[]
        full=sh.original.copy();full[:,sh.old_n:sh.old_n+sh.B.shape[2]]=table
        ag=AreaGram(op.chord,op.rule.w,op.cubic[0][0],op.gain)
        projection=stack([ag.d[i]*ag.d/ag.d2 for i in range(3)],axis=0)
        perp=Box(np.eye(3))-projection
        for e,source in enumerate(op.cubic):
            W=Box(m.W@world(m,sh.nodes,full,e)[:,:,1:3])
            _,_,par,ortho=ag.prepared(source,W)
            t0,t1=map(parameter,sh.nodes[e:e+2])
            saved=base_cover['arcs'][e]
            if saved['depth']!=depth or saved['unresolved_cells']:raise ValueError('lost time-root cover of the actual ancestor')
            multiplier={j:Box(l,h) for j,l,h in saved['cell_area_multiplier_ranges']}
            pending=[(0,0,W,par,ortho)]
            while pending:
                d,j,w,p,o=pending.pop()
                if d<depth:
                    for side,parts in enumerate(zip(bisect_poly(w),bisect_poly(p),bisect_poly(o),strict=True)):
                        pending.append((d+1,2*j+side,*parts))
                    continue
                lam=multiplier[j];lin=projection+lam*perp
                X=control_range(w)
                XT=stack([total(X*lin[:,k],axis=-1) for k in range(3)])
                low=p+Box(lam.lo).sq()*o;high=p+Box(lam.hi).sq()*o
                s=Box(t0)+(Box(t1)-t0)*Box(j/2**depth,(j+1)/2**depth)
                self.cells.append((e,j,s,XT,low,high))

    def read(self,A):
        lo=np.inf;hi=-np.inf;i0=i1=None
        m=self.reader.sh.mesh
        for e,j,s,X,l,h in self.cells:
            D=self.reader.poles.white_derivative(s,A,m.W)
            mixed=stack([dot(X[:,i],D[:,k])+dot(D[:,i],X[:,k])+dot(D[:,i],D[:,k]) for i,k in ((0,0),(0,1),(1,1))])
            a,_=eigenvalues(l+mixed);_,b=eigenvalues(h+mixed)
            i=np.unravel_index(a.lo.argmin(),a.lo.shape);k=np.unravel_index(b.hi.argmax(),b.hi.shape)
            if a.lo[i]<lo:lo=float(a.lo[i]);i0=[e,j,int(i[0]),m.label(int(i[1]))]
            if b.hi[k]>hi:hi=float(b.hi[k]);i1=[e,j,int(k[0]),m.label(int(k[1]))]
        return dict(all_time_finite_material_covered=True,lower=lo,upper=hi,source_labels=[i0,i1],
                    roundoff_to_native_observers_included=False,
                    scope='frozen binary material jets and old whitened Bernstein inputs with directed rational and shared area intervals')

"""Fit an area-preserving whole physical family to a shared density whose
entire intrinsic curvature has been certified. All reported physical values
are independent finite integrations of the defining area normalization."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.ndimage import map_coordinates
from complete_registered_tensor import Base,Controls,spatial
from registered_joint_three_metric_rows_and_harmonic_character import tanh_jet,measured_intrinsic
from coupled_broad_physical_world_and_density import broad_patch
from moving_quadratic_world_recovery import Slice,frame,bowl
from registered_period_return import chart,mix,lift_inverse
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from physical_ridge_work import signed

RADIUS=2632816509409/10**13
CAP=2.632816509409
class AreaGauge(Slice):
    def eval(self,c,A0,active=False,return_active_indices=False):
        W=self.value(c);X=W[:,0];T=W[:,1:3];N,rho,g,k,U=frame(W)
        ar=rho[:self.n].mean();s=np.sqrt(A0/ar);F=k*RADIUS/s
        S=self.Q@T;eut,vec=np.linalg.eigh(S@S.transpose(0,2,1));mg=eut*s*s
        tree=cKDTree(X);ball=[];pairs=[]
        for sign in (-1,1):
            _,near=tree.query(X+sign*RADIUS/s*N,k=18)
            d=X[near]-X[:,None];d2=np.sum(d*d,axis=2)
            val=sign*2*np.sum(d*N[:,None],axis=2)/np.maximum(d2,1e-21)*RADIUS/s
            val[d2<1e-11]=-np.inf;j=np.argmax(val,axis=1);ball.append(val[np.arange(len(X)),j]);pairs.append(near[np.arange(len(X)),j])
        ball=np.stack(ball,axis=1);pairs=np.stack(pairs,axis=1)
        met=float(np.max(abs(mg-1)));stats=[s,met,float(np.max(abs(F))),float(np.max(ball))]
        im=np.unravel_index(np.argmax(abs(F)),F.shape);ib=np.unravel_index(np.argmax(ball),ball.shape)
        feet=[*self.q[im[0]],*self.q[ib[0]],*self.q[pairs[ib]]]
        if not active:return stats,s*X[self.mark_ids],feet
        rows=[];types=[];values=[];dof=len(c)
        for branch,sg in ((0,-1),(1,1)):
            for kind,v in (('focal',sg*F[:,branch]),('ball',ball[:,branch]),('metric',sg*(mg[:,branch]-1))):
                ids=np.argsort(v)[-8:]
                rows.extend(zip([kind]*len(ids),ids,[branch]*len(ids),[sg]*len(ids)))
                types.extend([kind]*len(ids));values.extend(v[ids])
        part=np.zeros((len(rows),dof));allids=np.asarray([r[1] for r in rows]);alljs=np.array([pairs[i,k] if v=='ball' else i for v,i,k,sg in rows])
        keep=np.unique(np.r_[allids,alljs]);pos={k:j for j,k in enumerate(keep)}
        iv=np.linalg.inv(g);dual=iv@T
        for l,(ids,f,n) in enumerate(self.dr):
            ii=ids[ids<self.n];ff=f[ids<self.n]
            radial=(np.einsum('nik,k->ni',dual[ii],n)*ff[:,1:3]).sum(axis=1)
            ds=-.5*np.sum(rho[ii]*radial)/(self.n*ar)
            dW=np.zeros((len(keep),6,3));a,si,sj=np.intersect1d(keep,ids,return_indices=True)
            dW[si]=f[sj,:,None]*n
            for j,(kind,i,k0,sg) in enumerate(rows):
                dW0=dW[pos[i]];dT=dW0[1:3];dN=-(dT@N[i])@dual[i]
                if kind=='focal':
                    v=U[i,:,k0];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    dcur=h@(dW0[3:]@N[i]+W[i,3:]@dN)-k[i,k0]*2*((v@dT)@(v@T[i]))
                    part[j,l]=sg*RADIUS/s*dcur-values[j]*ds
                elif kind=='ball':
                    j0=pairs[i,k0];dx=X[j0]-X[i];dy=dW[pos[j0],0]-dW0[0];d2=dx@dx
                    kval=2*(N[i]@dx)/d2
                    part[j,l]=sg*2*RADIUS/(s*d2)*(dN@dx+N[i]@dy-kval*(dx@dy))-values[j]*ds
                else:
                    v=vec[i,:,k0]@self.Q[i]
                    part[j,l]=sg*(2*s*s*((v@dT)@(v@T[i]))+2*mg[i,k0]*ds)
        answer=(stats,s*X[self.mark_ids],feet,part,np.asarray(values),np.asarray(types))
        return (*answer,rows) if return_active_indices else answer

def patches_at(W,c,spec):
    Y=W.copy();tree=cKDTree(W[:,0])
    for k,(kind,center,normal,axis,width,j) in enumerate(spec):
        if not c[k]:continue
        if kind==0:
            ix=np.arange(len(W));v=tanh_jet(W,j)
        else:
            ix=np.array(tree.query_ball_point(center,width),int)
            v=broad_patch(W[ix],center,width) if kind==1 else bowl(W[ix],center,axis,width)
        Y[ix]+=c[k]*v[:,:,None]*normal
    return Y

class Whole:
    def __init__(self,p):
        self.w=Base(p);reg=np.load(p/'complete_three_component_common_field_and_positive_two_coordinate_registration_with_exact_terminal_anchor_elimination.npz')
        self.w.extra_scale=float(reg['extra_physical_scale'])
        self.cs=Controls(self.w.at['anchors'],tuple(reg['material_shape']),tuple(reg['target_shape']),len(reg['time']))
        self.C,self.lastP=self.cs.fields(reg['free_coefficients'])
        f=np.load(p/'bounded_ambient_world_and_the_complete_common_tensor_after_registered_material_elimination.npz')
        self.time,self.world=f['knots'],f['world'];self.spec=list(zip(*(f[k] for k in ('kind','center','direction','quadratic_axis','width','axis'))))
        feet=np.load(p/'actual_independent_harmonic_character_periods_and_focal_normal_feet_after_the_registered_joint_world_step.npz')['feet']
        self.extra=np.unique(np.round(np.vstack((feet[:,1:3],feet[:,3:5],feet[:,5:7]))%1,11),axis=0)
        prop=json.loads((p/'full-positive-harmonic-targets-with-directed-gauss-and-positive-curvature-tests.json').read_text())
        if 'cases' not in prop:raise ArithmeticError(('intrinsic audit format',list(prop)))
        candidates=[v for v in prop['cases'] if v.get('entire_intrinsic_certificate',{}).get('success') and
                    v['entire_intrinsic_certificate']['chosen_radius_curvature_pass'] and v['entire_intrinsic_certificate']['necessary_positive_integral_pass']]
        if not candidates:raise ArithmeticError('no globally curvature-admissible target')
        best=min(candidates,key=lambda a:a['ordinary_error']);self.tshape=tuple(best['shape'])
        bank=np.load(p/'curvature_and_signed_gauss_compatible_registered_harmonic_targets.npz')
        self.log=bank['%dx%d'%self.tshape];self.B=self.w.B;self.cert=best['entire_intrinsic_certificate'];self.reference_binary_area=float(bank['normalized_area'])
        self.areaR=[]
        for shape,offset in (((113,127),.364),((177,189),.717),((247,259),.281)):
            q=material(shape,offset);a0=np.linalg.norm(np.cross(*self.raw(0.,q)[:,1:3].transpose(1,0,2)),axis=1).mean()
            ah=np.sqrt(np.linalg.det(self.B))*np.exp(self.logval(q)).mean()
            self.areaR.append((shape,offset,float(a0),float(ah)))
        self.A0=self.areaR[-1][2];self.Ah=self.areaR[-1][3]
    def signed17(self,ends):
        x,y=ends
        return np.array([signed(x,y,rec)[0]/CAP for rec in self.w.f.sign])
    def logval(self,p):
        return map_coordinates(self.log,p.T*np.asarray(self.tshape)[:,None],order=5,mode='grid-wrap',prefilter=False)
    def raw(self,t,q):
        X=self.w.raw(t,q)*self.w.scale(t)
        return patches_at(X,mix(t,self.time,self.world),self.spec)
    def target(self,t,q):
        w=self.w;u,J0=chart(q,mix(t,w.f.tp,w.f.R));u=(u-mix(t,w.f.tp,w.f.offset))%1
        V,Vx,Vy=spatial(u,self.cs.shape);C=mix(t,self.cs.tem,self.C);z=(u+V@C)%1
        J=(np.eye(2)+np.stack((Vx@C,Vy@C),axis=-1))@J0
        return (J.transpose(0,2,1)@self.B@J)*(self.A0/self.Ah*np.exp(self.logval(z)))[:,None,None]
    def choose(self):
        scan=[];base=material((53,61),.224);q=np.vstack((base,self.extra))
        for t in np.unique(np.r_[np.linspace(0,1,21),(.64+np.arange(33))/33]):
            W=self.raw(float(t),q);N,rho,G,k,v=frame(W);sc=np.sqrt(self.A0/rho[:len(base)].mean())
            for i in np.argsort(-abs(k).max(axis=1))[:12]:
                j=np.argmax(abs(k[i]));d=v[i,:,j]@W[i,1:3];d/=np.linalg.norm(d)
                scan.append((float(abs(k[i,j])*RADIUS/sc),float(t),q[i],W[i,0],N[i],d))
        centers=[];spec=[];times=[]
        for val,t,q,c,n,d in sorted(scan,key=lambda a:-a[0]):
            if any(np.linalg.norm(c-b)<.085 for b in centers):continue
            centers.append(c);times.append(t)
            for h,e in ((.14,d),(.23,d),(.26,np.cross(n,d))):spec.append((2,c,n,e,h,0))
            if len(centers)>=20:break
        # Conformal and angular metric debt needs physical directions broader
        # than the localized quadratic repairs. These bounded displacements
        # also have exact two-jets on their support boundaries.
        for t in (0.,.72):
            q=material((3,5),.721)[::2];W=self.raw(t,q);N=frame(W)[0]
            for a,b in zip(W[:,0],N):spec.append((1,a,b,np.zeros(3),.71,0))
        self.pc=spec;self.kt=np.unique(np.r_[np.linspace(0.,1.,10),times[:3]])
        return scan

class Node(AreaGauge):
    def __init__(self,f,t,shape,offset,extra):
        self.t=float(t);self.shape=shape;base=material(shape,offset);self.n=len(base)
        w=f.w;B=mix(t,w.f.tp,w.f.R);off=mix(t,w.f.tp,w.f.offset)
        marks=lift_inverse(w.at['anchors']+off,B)[0] if t==0 or t==1 else np.empty((0,2))
        self.q=np.vstack((base,extra,marks));self.mark_ids=np.arange(len(self.q)-len(marks),len(self.q))
        self.W=f.raw(self.t,self.q);self.Q=np.linalg.inv(np.linalg.cholesky(f.target(self.t,self.q)))
        kd=cKDTree(self.W[:,0]);self.dr=[]
        for k,c,n,e,h,axis in f.pc:
            ix=np.array(kd.query_ball_point(c,h),int)
            v=broad_patch(self.W[ix],c,h) if k==1 else bowl(self.W[ix],c,e,h)
            self.dr.append((ix,v,n))

class Bank:
    def __init__(self,f,t,shape,offset,extra):
        self.f=f;self.nodes=[Node(f,v,shape,offset,extra) for v in t]
    def price(self,C,grad=False,geom=False,cap=None,full=False):
        A0=self.f.A0;values=[];feet=[];ends=[];I=[];D=[];rhs=[];n=C.shape[1]
        for j,st in enumerate(self.nodes):
            i,h=time_pair(st.t,self.f.kt);c=(1-h)*C[i]+h*C[i+1]
            a=st.eval(c,A0,grad);values.append([st.t,*a[0]]);feet.append([st.t,*a[2]])
            if st.t==0 or st.t==1:ends.append(a[1])
            if full and (j%5==0 or j+1==len(self.nodes)):
                w=st.value(c);I.append([st.t,*measured_intrinsic(w[:st.n,1:3]*a[0][0],st.shape,st.dr,False)])
            if not grad:continue
            d,v,k=a[3:];M=np.zeros((len(v),C.size+1));M[:,n*i:n*(i+1)]=(1-h)*d;M[:,n*(i+1):n*(i+2)]=h*d
            if geom:M[k!='metric',-1]=-1;rhs.extend(np.where(k=='metric',cap,0.)-v)
            else:M[k=='metric',-1]=-1;rhs.extend(np.where(k=='metric',0.,.99994)-v)
            D.extend(M)
        return np.asarray(values),np.asarray(feet),ends,np.asarray(I),np.asarray(D),np.asarray(rhs)

def maxima(a):return a[0][:,2:].max(axis=0)
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Whole(p);seed=f.choose()
    C=np.zeros((len(f.kt),len(f.pc)))
    ts=np.unique(np.r_[np.linspace(0.,1.,23),(np.arange(15)+.441)/15,f.kt])
    work=Bank(f,ts,(39,47),.387,f.extra);start=work.price(C);ft=start[1]
    ex=np.unique(np.round(np.vstack((f.extra,ft[:,1:3],ft[:,3:5],ft[:,5:7]))%1,11),axis=0)
    hold=Bank(f,np.unique(np.r_[0,1,(np.arange(41)+.255)/41]),(53,61),.728,ex);hs=hold.price(C)
    M0=max(maxima(start)[0],maxima(hs)[0]);trust=.85;history=[]
    for it in range(8):
        a=work.price(C);b=hold.price(C);old=maxima(a);eye=maxima(b)
        geom=max(old[1:].max(),eye[1:].max())>=.99996;mc=max(M0,old[0],eye[0])+.0015
        a=work.price(C,True,geom,mc);b=hold.price(C,True,geom,mc);M=np.vstack((a[4],b[4]));rhs=np.r_[a[5],b[5]]
        T=csr_matrix(M[:,:-1]);A=hstack((T,-T,csr_matrix(M[:,-1:])));n=C.shape[1];reg=np.tile([.00001 if k==2 else .001 for k,c,n,e,h,j in f.pc],len(f.kt))
        lim=trust*np.tile([.12 if k==2 else .012 for k,c,n,e,h,j in f.pc],len(f.kt));lim[:n]=0
        z=linprog(np.r_[reg,reg,1.],A_ub=A,b_ub=rhs,bounds=[(0,v) for v in np.r_[lim,lim]]+[(.98,1.08) if geom else (0.,2.)],method='highs')
        if not z.success:history.append(dict(step=it,geometry=bool(geom),status=z.message));break
        dc=z.x[:C.size]-z.x[C.size:-1];hit=False;trials=[]
        for h in (1.,.5,.25,.125,.0625,.03125,.015625):
            cand=np.rint((C+h*dc.reshape(C.shape))*2**40)/2**40;a=work.price(cand);b=hold.price(cand);aw=maxima(a);bh=maxima(b)
            signs=f.signed17(a[2]);sg=f.signed17(b[2]);trials.append([h,*aw,*bh,*signs,*sg])
            if min(*signs,*sg)<.30035:continue
            if geom:
                if max(aw[0],bh[0])<=mc and max(aw[1:].max(),bh[1:].max())<max(old[1:].max(),eye[1:].max())-5e-7:hit=True
            else:
                if aw[0]<old[0]-5e-7 and bh[0]<eye[0]-5e-7 and max(aw[1:].max(),bh[1:].max())<1:hit=True
            if hit:C=cand;break
        history.append(dict(step=it,geometry=bool(geom),accepted=hit,trials=trials))
        if not hit:trust*=.42
        if trust<.04:break
    w=work.price(C);e=hold.price(C);ft=np.vstack((w[1],e[1]));del work,hold
    final=Bank(f,np.unique(np.r_[0,1,(np.arange(64)+.684)/64]),(71,79),.451,np.vstack((ex,ft[:,1:3],ft[:,3:5],ft[:,5:7])))
    b=final.price(C*0,full=True);c=final.price(C,full=True);A=c[3]
    spec={k:np.asarray(v) for k,v in zip(('kind','center','direction','quadratic_axis','width','axis'),zip(*f.pc))}
    np.savez_compressed(out/'real_area_normalized_bounded_torus_with_fixed_curvature_compatible_intrinsic_tensor.npz',time=f.kt,control=C,
        target=f.log,reference_B=f.B,independent=c[0],feet=c[1],period_and_character=A,full_zero=b[0],**spec)
    result=dict(target_shape=f.tshape,binary_reference_target_curvature_certificate=f.cert,binary_reference_area=f.reference_binary_area,
        target_curvature_transfer='multiply reference Gaussian curvature by reference_binary_area/true_A0 for the exact-area target',reference_area_inspections=f.areaR,steps=history,
        working_parent=maxima(start).tolist(),held_parent=maxima(hs).tolist(),independent_parent=maxima(b).tolist(),independent_final=maxima(c).tolist(),
        independent_area_normalizing_factors=[float(c[0][:,1].min()),float(c[0][:,1].max()),float(c[0][-1,1])],
        measured_signed_at_terminal=f.signed17(c[2]).tolist(),registered_initial_diameter=CAP,measured_period_character_area_spread=np.ptp(A[:,1:],axis=0).tolist(),
        true_area_law='Y_t=sqrt(A_0/A_raw,t) X_raw,t, h=(A_0/area(h_raw)) h_raw; numerical fields use separately measured area factors',
        finite_independent_sites=len(final.nodes[0].q),finite_independent_times=len(c[0]))
    report(out,'simultaneous_normalized_area_target_tube_period_and_full_registered_metric_return.json',result)
    print('entire area-normalized world and curvature-compatible target',result,flush=True)
if __name__=='__main__':main()

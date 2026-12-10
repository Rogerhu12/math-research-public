"""Change the real marked periods in material regions with room in the fixed complete tensor."""
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum,shape
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,distances,period_record,report,digest
from whole_common_field_with_measured_rotations import actual_parent
from true_fixed_tensor_on_compact_contact_material_charts import cache_world,required_marks,d2,wrap
from common_global_load_rotation import FourierField
from integrable_rotating_cylinder_world import RotationTable,quaternion_matrix
DEN=2**32

def install(p):
    B,parent,saved=actual_parent(p);err=cache_world(B)
    full=json.loads((p/'common_material_world_field_with_time_rotations_selected_from_the_complete_torus_stresses.json').read_text())
    cf=np.load(p/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
    if full['raw_parent']!=digest(B.K) or not np.array_equal(cf['parent_disks'],saved['selected']) or full['frozen_tensor']!=B.oldref.sha or int(cf['denominator'])!=DEN:raise ArithmeticError('different selected moving world')
    i=full['physically_selected']
    if i:
        a,b=cf['choices'][i];q=cf['quaternion_ticks'][int(a)];rot=RotationTable(cf['orientation_knots'],np.stack([quaternion_matrix(c) for c in q]));rot.q=q.copy()
        field=FourierField();C=cf['ticks'][i]/DEN;old=B.jets
        B.jets=lambda t,x:old(t,x)+(field.jets(x)@C)@rot.at(t).T
    B.endpoint=full['bounds'][i];B.cap=arb(B.endpoint['initial_diameter']).upper();return B,parent,saved,full,err

def jets(q,centers,r):
    d=wrap(q[:,None]-centers[None]);f=np.maximum(0.,1.-np.sum(d*d,axis=2)/(r*r));x,y=np.moveaxis(d,2,0)
    h=48*f**2/r**4;a=-8*f**3/r**2
    return np.stack((f**4,a*x,a*y,a+h*x*x,h*x*y,a+h*y*y),axis=1)

def velocity(phi,vec):
    return phi@vec

def hcoord(h):
    return np.array([np.log(h[0,0]),h[0,1]/h[0,0]])

def contraction(h,center):
    S=np.linalg.cholesky(h);I=np.linalg.inv(S);lam,Q=np.linalg.eigh(I@center@I.T)
    d=S@((Q*np.log(lam))@Q.T)@S.T
    return np.array([d[0,0]/h[0,0],(d[0,1]-h[0,1]*d[0,0]/h[0,0])/h[0,0]])


def harmonic(Y,phi,normals,grid):
    T=Y[:,1:3];n=len(T);P=Periods(T.reshape(*grid,2,3));inv=P.inverse.reshape(n,2,2)
    rho=P.density.reshape(n);c=np.array([[1.,0.],[0.,1.],[1/np.sqrt(2.),1/np.sqrt(2.)]])
    al=np.einsum('pij,kj->pki',P.D.reshape(n,2,2),c);vec=np.einsum('pij,pkj->pki',inv,al)
    power=(vec*al).sum(2);A=.5*power[:,:,None,None]*inv[:,None]-vec[:,:,:,None]*vec[:,:,None,:]
    load=2*(A@T[:,None])*rho[:,None,None,None]/n
    rows=np.einsum('pkia,pij,ja->kj',load,phi[:,1:3],normals,optimize=True)
    h=P.H;H1=rows[0]/h[0,0];H2=(rows[2]-.5*(rows[0]+rows[1])-h[0,1]*H1)/h[0,0]
    ag=(inv@T)*(rho/rho.sum())[:,None,None]
    H3=np.einsum('pia,pij,ja->j',ag,phi[:,1:3],normals,optimize=True)
    return h,rho.mean(),np.stack((H1,H2,H3))

def signed_rows(W,phi,normals,fun,r,count):
    z,aux=shape(W,fun,r);G,n,k,v,ids,d,l2,e=aux;T=W[:,1:3]
    idx=np.argsort(z.ravel())[-count:];out=[]
    for h in idx:
        p,j=divmod(int(h),4);a=j%2;sg=2*a-1;nd=n[p]@normals.T
        if j<2:
            u=v[p,:,a];uu=np.array([u[0]**2,2*u[0]*u[1],u[1]**2]);x=uu@W[p,3:];b=np.linalg.solve(G[p],T[p]@x)
            row=nd*(uu@phi[p,3:]-b@phi[p,1:3])-2*k[p,a]*((u@T[p])@normals.T)*(u@phi[p,1:3])
        else:
            l=ids[p,a];delta=d[p,a];b=np.linalg.solve(G[p],T[p]@delta)
            row=2*((n[p]-e[p,a]*delta)@normals.T*(phi[l,0]-phi[p,0])-nd*(b@phi[p,1:3]))/max(l2[p,a],1e-24)
        out.append(sg*r*row)
    return z.ravel()[idx],np.stack(out)

def program(B,t,centers,r,H0,q,phi,H,hq,hp,grid,gq,gp,marks,mode):
    Y=B.jets(t,q);ss,L,U,V=spectrum(Y[:,1:3],H);mask=np.ones(len(centers),bool)
    C=B.jets(t,centers);normal=np.cross(C[:,1],C[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    peak=ss.max();hot=np.flatnonzero(ss.max(1)>max(.975*peak,.332))
    if mode<2 and len(hot):mask&=~(phi[hot,0,:]>0).any(0)
    if t==0 or t==1:
        for i,z in enumerate(centers):
            c=tuple(Fraction(float(a)) for a in z)
            if any(d2(c,a)<=Fraction(float(r))**2 for a in marks):mask[i]=False
    j=np.flatnonzero(mask);yarea=B.jets(t,hq);mat,area,J=harmonic(yarea,hp,normal,grid)
    goal=contraction(mat,H0);distance=np.linalg.norm(goal)
    if t==0 or len(j)<4:return np.zeros_like(normal),[len(j),0.,float(distance),0.,0.,0.]
    if distance<1e-9:return np.zeros_like(normal),[len(j),0.,distance,0.,0.,0.]
    kg,jg=signed_rows(B.jets(t,gq),gp,normal,B.g['fun'],float(B.cap)/10,80)
    # Each individual contact can improve, and can move as far as its own available gap.
    geo_room=np.maximum(1e-7,np.maximum(.9993,kg+1e-7)-kg)
    ind=np.argsort(ss.ravel())[-100:];pp,aa=np.unravel_index(ind,ss.shape)
    dirs=V[pp,:,aa];a=np.einsum('pi,pia->pa',dirs,U[pp]);l=np.einsum('pi,pij->pj',dirs,L[pp])
    jg2=2*(2*aa[:,None]-1)*(a@normal.T)*np.einsum('pi,pij->pj',l,phi[pp,1:3])
    gram_room=np.maximum(1e-7,max(peak,.336)-ss.ravel()[ind])
    amps=(.006 if mode==0 else .016)*np.ones(len(j))
    normalq=np.cross(Y[:,1],Y[:,2]);normalq/=np.linalg.norm(normalq,axis=1)[:,None]
    II=(Y[:,3:]@normalq[:,:,None])[:,:,0];ray=np.stack((l[:,0]**2,2*l[:,0]*l[:,1],l[:,1]**2),axis=1)
    signed=(2*aa-1)*np.sum(ray*II[pp],axis=1)
    conflict=sum(int(np.min(signed[pp==u])*np.max(signed[pp==u])<=0) for u in np.unique(pp))
    pressure=np.zeros(len(kg)+len(pp))
    if mode==2:
        pressure[len(kg):]=.008*np.exp(28*(ss.ravel()[ind]-peak))
    A=np.vstack((jg[:,j],jg2[:,j]))*amps
    E=np.hstack((J[:,j]*amps,-np.r_[goal,0.][:,None]));c=np.r_[np.zeros(len(j)),-1.]
    sol=linprog(c,A_ub=np.column_stack((A,pressure)),b_ub=np.r_[geo_room,gram_room],A_eq=E,b_eq=np.zeros(3),
        bounds=[(-1.,1.)]*len(j)+[(0.,1.)],method='highs')
    if not sol.success:return np.zeros_like(normal),[len(j),0.,distance,float(sol.status),0.,0.]
    # Minimum squared perturbation avoids choosing unnecessary saturated null modes.
    from scipy.optimize import minimize
    target=.965*sol.x[-1]
    if target<1e-9:return np.zeros_like(normal),[len(j),0.,distance,0.,0.,0.]
    rhs=np.r_[goal,0]*target;eq=J[:,j]*amps
    mini=minimize(lambda x:.5*(x@x),sol.x[:-1]*.965,jac=lambda x:x,method='SLSQP',
        constraints=[dict(type='eq',fun=lambda x:eq@x-rhs,jac=lambda x:eq),dict(type='ineq',fun=lambda x:np.r_[geo_room,gram_room]-pressure*target-A@x,jac=lambda x:-A)],
        bounds=[(-1.,1.)]*len(j),options=dict(maxiter=100,ftol=4e-14))
    x=mini.x if mini.success else .965*sol.x[:-1]
    v=np.zeros_like(normal);v[j]=(amps*x)[:,None]*normal[j]
    return v,[len(j),float(target),float(distance),float(np.linalg.norm(eq@x-rhs)),float(np.min(abs(signed))),int(conflict)]

def curve(bank,t,clock):
    i=int(np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2));s=(t-clock[i])/(clock[i+1]-clock[i]);s=s*s*(3-2*s)
    return ((1-s)*bank[i]+s*bank[i+1])/DEN

def terminal_budget(bank,centers,radius):
    # Integer square-grid support cover. Each point belongs to at least one of these closed cells.
    from math import isqrt
    scale=128;sub=32
    c=np.rint(centers*scale).astype(np.int64);r=int(radius*scale)
    if not np.array_equal(c/scale,centers) or r/scale!=radius:raise ArithmeticError('support grid')
    mid=np.stack(np.meshgrid(2+4*np.arange(sub),2+4*np.arange(sub),indexing='ij'),axis=-1).reshape(-1,2)
    d=abs((mid[:,None]-c[None]+scale//2)%scale-scale//2)
    d=np.maximum(0,d-2);a=np.maximum(0,r*r-(d*d).sum(2))
    # Each scalar bump supremum is rounded up to a dyadic weight before the exact amplitude sum.
    weights=np.asarray((a.astype(object)**4*(2**22)+r**8-1)//(r**8),np.int64)
    n=[]
    for row in bank:
        h=sum(int(x)**2 for x in row);k=isqrt(h);n.append(k+int(k*k<h))
    v=weights.astype(object)@np.asarray(n,dtype=object)
    return (arb(int(max(v)))/(DEN*2**22)).upper()


def main():
    ctx.prec=178;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    B,parent,saved,prior,cache_error=install(p);marks=required_marks(B)
    centers=points((8,8),.5);radius=[9/64,13/64,11/64]
    clock=np.unique(np.r_[B.ts[::9],B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,-1]],(np.arange(31)+.549)/31]);q=unique_rows(np.vstack((points((37,43),.519),saved['material_sites'][::5])));hg=(35,39);hq=points(hg)
    gq=unique_rows(np.vstack((points((41,49),.391),B.g['q'][::3],sample_disks(B.patches,25))));H=B.oldref.at(q)
    hc=Periods(B.jets(0.,hq)[:,1:3].reshape(*hg,2,3)).H;bank=[];records=[]
    # Reprice both marked period coordinates and log area on a genuine simultaneous normal perturbation.
    zz=B.jets(.431,hq);center_world=B.jets(.431,centers);nn=np.cross(center_world[:,1],center_world[:,2]);nn/=np.linalg.norm(nn,axis=1)[:,None]
    ph=jets(hq,centers,radius[0]);_,_,jac=harmonic(zz,ph,nn,hg);v=np.cos(np.arange(len(centers))*.691);v/=np.linalg.norm(v)
    Y=ph@(nn*v[:,None])
    def price_h(W):
        P=Periods(W[:,1:3].reshape(*hg,2,3));return np.r_[hcoord(P.H),np.log(P.density.mean())]
    step=1e-6;fd=float(np.max(abs((price_h(zz+step*Y)-price_h(zz-step*Y))/(2*step)-jac@v)))
    if fd>3e-6:raise ArithmeticError(('marked physical derivative',fd))
    for mode,r in enumerate(radius):
        ph,hp,gp=[jets(x,centers,r) for x in (q,hq,gq)];rows=[];stats=[]
        for t in clock:
            v,info=program(B,t,centers,r,hc,q,ph,H,hq,hp,hg,gq,gp,marks,mode)
            rows.append(np.rint(DEN*v).astype(np.int64));stats.append(info)
        ticks=np.stack(rows);bank.append(ticks);records.append(stats)
        if ticks[0].any():raise ArithmeticError('moved initial geometry')
        for j,center in enumerate(centers):
            if ticks[-1,j].any() and any(d2(tuple(Fraction(float(a)) for a in center),z)<=Fraction(float(r))**2 for z in marks):raise ArithmeticError('terminal macro support')
    # Give all nonstationary knots the same achieved hyperbolic contraction when their measured rows allow it.
    common=[]
    for i,z in enumerate(records):
        z=np.asarray(z);live=z[:,2]>1e-9
        common.append(float(np.min(z[live,1])) if np.any(live) else 0.)
    sync=None;profile_labels=['masked_narrow','masked_broad','signed_normal_peak']
    if max(common)>1e-7:
        i=int(np.argmax(common));z=np.asarray(records[i]);frac=np.zeros(len(clock));live=z[:,1]>0
        frac[live]=np.minimum(1.,common[i]/z[live,1])
        bank.append(np.rint(bank[i]*frac[:,None,None]).astype(np.int64));radius.append(radius[i])
        profile_labels.append('uniform_contraction_of_profile_'+str(i));sync=[i,common[i]]
    np.savez_compressed(out/'complete_integer_world_fields_in_tensor_slack_and_their_measured_marked_period_controls.npz',
        controls=bank,clock=clock,material_centers=centers,radius=radius,denominator=DEN,static_target=B.oldref.sha)
    print('measured period progress at the actual physical knots',[(np.asarray(z)[:,1].max(),np.median(np.asarray(z)[:,1])) for z in records],flush=True)
    choices=[(-1,0)]+[(mode,g) for mode in range(len(radius)) for g in (1.,.5,.25,.125,.0625)]
    endpoint=[]
    for k,g in choices:
        loss=arb(0) if k<0 else terminal_budget(bank[k][-1],centers,radius[k])*arb(g)
        endpoint.append(str((arb(B.endpoint['image'])-loss).lower()))
    def physical(B,t,x,shell):
        V=B.jets(t,x)
        return [V if k<0 else V+g*velocity(shell[k],curve(bank[k],t,clock)) for k,g in choices]
    ht=np.unique(np.r_[saved['period_times'],clock,(np.arange(43)+.472)/43]);grid=(47,53);hh=points(grid)
    bl=[jets(hh,centers,r) for r in radius];h=[[] for _ in choices];areas=[[] for _ in choices]
    for t in ht:
        for i,W in enumerate(physical(B,t,hh,bl)):
            P=Periods(W[:,1:3].reshape(*grid,2,3));h[i].append(P.H);areas[i].append(P.density.mean())
    href=B.oldref.period(grid);cost=[[float(distances(np.array(Ht),href).max()),*period_record(np.array(Ht),ht,B.ts),float(np.log(max(aa)/min(aa)))] for Ht,aa in zip(h,areas)]
    ids=[i for i in range(1,len(choices)) if cost[i][1]<cost[0][1]-1e-7 and cost[i][0]<=cost[0][0]+1e-8 and arb(endpoint[i])>0]
    # Complete simultaneous spectral evaluation on the same material grid for every improving harmonic candidate.
    tt=np.unique(np.r_[saved['reference_times'],clock,(np.arange(45)+.396)/45]);sites=unique_rows(np.vstack((saved['material_sites'],points((47,53),.617))));H=B.oldref.at(sites)
    bl=[jets(sites,centers,r) for r in radius];peaks={i:np.zeros(2) for i in [0,*ids]}
    for t in tt:
        Y=B.jets(t,sites)
        for i in peaks:
            k,g=choices[i];T=Y[:,1:3] if k<0 else Y[:,1:3]+g*(bl[k][:,1:3]@curve(bank[k],t,clock))
            peaks[i]=np.maximum(peaks[i],spectrum(T,H)[0].max(0))
    eligible=[i for i in ids if peaks[i].max()<=peaks[0].max()+8e-9]
    G=unique_rows(np.vstack((gq,points((53,61),.713),sample_disks(B.patches,41))));gg=[jets(G,centers,r) for r in radius]
    gt=np.unique(np.r_[B.ts,ht,(np.arange(61)+.419)/61]);bounds={i:np.zeros(4) for i in [0,*eligible]};failed={};where={i:np.zeros((4,3)) for i in bounds}
    if eligible:
        for t in gt:
            Y=B.jets(t,G)
            for i in bounds:
                if i in failed:continue
                k,g=choices[i];W=Y if k<0 else Y+g*(gg[k]@curve(bank[k],t,clock))
                try:z=shape(W,B.g['fun'],float(B.cap)/10)[0]
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    if i==0:raise
                    failed[i]=[float(t),str(exc)];continue
                if not np.isfinite(z).all():raise ArithmeticError('nonfinite contact')
                for a in range(4):
                    j=int(z[:,a].argmax())
                    if z[j,a]>bounds[i][a]:bounds[i][a]=z[j,a];where[i][a]=[t,*G[j]]
                if i and bounds[i].max()>=1:failed[i]=[float(t),float(bounds[i].max())]
    ok=[i for i in eligible if i not in failed and bounds[i].max()<1];selected=min(ok,key=lambda i:cost[i][1]) if ok else 0
    rec=dict(parent_broad_choice=prior['physically_selected'],fixed_tensor=B.oldref.sha,incoming_endpoint=B.endpoint,unchanged_initial_diameter=str(B.cap),
        cache_error=cache_error,physical_period_derivative_error=fd,marks=len(marks),knot_records=records,profiles=profile_labels,knot_contraction_minima=common,synchronized_profile=sync,modes=choices,lower_image=endpoint,
        tested=[len(ht),len(tt),len(sites),len(gt) if eligible else 0,len(G) if eligible else 0],harmonic_area=cost,
        peaks={str(i):v.tolist() for i,v in peaks.items()},geometry={str(i):v.tolist() for i,v in bounds.items()} if eligible else {},
        where={str(i):v.tolist() for i,v in where.items()} if eligible else {},failed=failed,eligible=eligible,qualified=ok,selected=selected)
    report(out,'actual_period_motion_while_protecting_fixed_tensor_peaks_and_paying_the_full_normal_geometry.json',rec)
    print('actual protected-peak physical period motion verdict',rec,flush=True)

if __name__=='__main__':main()

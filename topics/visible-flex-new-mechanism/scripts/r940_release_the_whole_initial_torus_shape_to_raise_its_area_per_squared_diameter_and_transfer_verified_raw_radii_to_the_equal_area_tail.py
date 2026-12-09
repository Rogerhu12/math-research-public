"""Change the initial physical shape to restore the exactly equal-area tail.

Only the first eight true time intervals change raw controls. All later
raw slabs come directly from the rigorous full-step rolling-ball cover.
Every radius transfer uses the new initial control diameter, new directed
initial area, and the previous true quadratic enclosure of that slab's area.
"""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,distance
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from joint_true_area_material_torus import area_and_gradient
from full_physical_mixture_simplex import AXES
from eight_actual_world_and_one_full_tensor import Stage,TARGET,control_decay
from world_covector_harmonic_torus import covectors
from certify_dynamic_full_step import scale_lower
from certify_complete_areas_and_material_motion import gauss10,moments,positive_area_every_time
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report
from forward_bounds import I

def controls(P):
    q=points(SH);B=Basis(q,*SH,2);W=B.jets(P);T=W[:,1:3];N=np.cross(T[:,0],T[:,1])
    N/=np.linalg.norm(N,axis=1)[:,None]
    modes=[(P@z.T) for z in AXES]
    for x in range(11):
        for y in range(13):
            c=np.array([x/11,y/13]);v=np.sin(np.pi*(q-c))/np.pi
            h=np.exp(-.5*np.sum(v*v,axis=1)/.055**2)
            modes.append((h[:,None]*N).reshape(*SH,3))
    return np.array(modes)

def surface_stage(P,D,bb,q,fun):
    W=bb.jets(P);T=W[:,1:3];ref=T@T.swapaxes(1,2)
    return Stage(W,None,q,q,ref,np.zeros((*TARGET,3)),D/10,fun)

def extreme_pairs(X,limit=100):
    ind=ConvexHull(X).vertices;d=distance.cdist(X[ind],X[ind]);ii=np.triu_indices(len(ind),1);v=d[ii]
    cut=min(limit,len(v));idx=np.argpartition(v,-cut)[-cut:]
    return ind[ii[0][idx]],ind[ii[1][idx]],float(v.max())
def deterministic_upper(a,b,c):
    a,b,c=map(lambda x:Fraction(float(x)),(a,b,c))
    v=[a,c];k=a-2*b+c
    if k<0:
        t=(a-b)/k
        if 0<t<1:v.append((1-t)**2*a+2*t*(1-t)*b+t*t*c)
    return max(v)
def arb_F(x):return arb(x.numerator)/x.denominator
def main():
    ctx.prec=180;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    c=np.load(p/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz')
    ar=np.load(p/'equal_area_continuous_time_scalings_from_true_material_area_vectors.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    oldpr=json.loads((p/'directed_full_step_dynamic_slabs_of_the_harmonic_material_torus.json').read_text())
    if oldpr['remaining_focal'] or oldpr['remaining_pairs'] or len(oldpr['windows'])!=325:raise ArithmeticError('incomplete parent')
    K=f['world']+v['world_increment'];ts=f['time'];prefix=8
    Aall=np.asarray(ar['area']);lim=np.array([float(deterministic_upper(*r[2::2])) for r in Aall])
    scaleq=np.array([scale_lower(x,y,c['scale_time'],c['squared_scale']) for x,y in zip(ts[:-1],ts[1:])],dtype=np.int64)
    oldnum,oldden=f['D'].astype(int);Dc=oldnum/oldden
    target=np.min(Dc*2**32/(scaleq[prefix:]*np.sqrt(lim[prefix:])))
    orig=K[0].astype(float)/DEN;P=orig.copy();nw=148
    q=np.unique(np.vstack((points((49,57),.307),v['feet'][-1,0].reshape(-1,2))),axis=0)
    bb=Basis(q,*SH,2);BA=Basis(points((71,81),.433),*SH,1);fun=compiled()
    qs=points((25,29));BI=Basis(qs+f['registered_shift'][0],*SH,0);BT=Basis(qs+f['registered_shift'][-1],*SH,0)
    Yraw=BT.jets(K[-1]/DEN)[:,0];Ae=area_and_gradient(K[-1]/DEN,BA)
    saved=[K[0].copy()];history=[]
    for it in range(5):
        D0=direct_diameter(np.rint(P*DEN).astype(np.int64));D=D0[0]/D0[1]
        A,DA=area_and_gradient(P,BA,True);m=controls(P);flat=m.reshape(nw,-1)
        dal=flat@DA.reshape(-1);S=surface_stage(P,D,bb,q,fun)
        R,base,kind,_,_=covectors(S,bb,18);sel=kind!=0
        jac=R[sel].reshape(sel.sum(),-1)@flat.T
        rows=[];rhs=[]
        def append(w,y,dcoef=0.,ec=0.):
            rows.append(np.r_[w,dcoef,ec]);rhs.append(y)
        for row,y in zip(jac,base[sel]):append(row,.992-y,y/D,-1.)
        X=BI.jets(P)[:,0];Y=np.sqrt(A/Ae)*Yraw
        om=np.array([BI.jets(z)[:,0] for z in m])
        for sig,rw in zip((1.,-1.),old['motion_weights']):
            val,gr,gy=control_decay(X,Y,rw,sig)
            dm=np.einsum('ni,ani->a',gr,om)+.5*np.sum(gy*Y)*dal
            append(-dm,val-.306*D,.306)
        C=P.reshape(-1,3);F=m.reshape(nw,-1,3);active=set()
        def exchange(W):
            trial=C+np.tensordot(W,F,axes=1)
            l,r,upper=extreme_pairs(trial,180);added=0
            for i,k in zip(l,r):
                disp=trial[i]-trial[k];z=disp/np.linalg.norm(disp)
                tag=(int(i),int(k),*np.rint(4096*z).astype(int))
                if tag in active:continue
                grad=(F[:,i]-F[:,k])@z
                append(grad,D-z@(C[i]-C[k]),-1.);added+=1;active.add(tag)
            return upper,added
        exchange(np.zeros(nw));trust=.022
        objective=np.r_[-.5*dal,1./D,18.]
        bounds=[(-.018,.018)]*5+[(-trust,trust)]*(nw-5)+[(-.10,.06),(0.,None)]
        for k in range(8):
            sol=linprog(objective,A_ub=rows,b_ub=rhs,bounds=bounds,method='highs-ipm',options={'time_limit':80})
            if not sol.success:raise ArithmeticError('initial shape '+str(sol.message))
            upper,new=exchange(sol.x[:nw])
            if upper<=D+sol.x[-2]+.00003 or not new:break
        update=np.tensordot(sol.x[:nw],m,axes=1);prices=[]
        for a in (0.,.125,.25,.5,1.):
            kk=np.rint((P+a*update)*DEN).astype(np.int64)
            nn,dd=direct_diameter(kk);d0=nn/dd;raw=kk/DEN
            ar0=area_and_gradient(raw,BA);st=surface_stage(raw,d0,bb,q,fun)
            X=BI.jets(raw)[:,0];Y=np.sqrt(ar0/Ae)*Yraw
            mc=min(control_decay(X,Y,rw,sg)[0]/d0 for rw,sg in zip(old['motion_weights'],(1.,-1.)))
            val=d0/np.sqrt(ar0);geo=st.price[2:].max()
            prices.append([val/max(target,1e-9)+15*max(0.,geo-.996)+35*max(0.,.304-mc),a,val,geo,mc,nn])
        ii=int(np.argmin(np.asarray(prices)[:,0]));history.append(prices)
        print('true replacement initial efficiency geometry and motion',it,prices[ii],target,flush=True)
        if ii==0:break
        P=np.rint((P+prices[ii][1]*update)*DEN)/DEN;saved.append(np.rint(P*DEN).astype(np.int64))
    gs=gauss10();Aend=moments(I(K[-1]/DEN),gs,2);records=[];held=Basis(points((73,83),.291),*SH,2)
    for ix,ic in enumerate(saved):
        n,d=direct_diameter(ic);ar0=moments(I(ic/DEN),gs,2);lo=(ar0[0]/Aend[1]).sqrt().lower();hi=(ar0[1]/Aend[0]).sqrt().upper()
        change=(ic-K[0]);fac=1-np.minimum(ts[:prefix+1]/ts[prefix],1.)**2*(3-2*np.minimum(ts[:prefix+1]/ts[prefix],1.))
        prefix_K=K[:prefix+1]+np.rint(fac[:,None,None,None]*change).astype(np.int64)
        if np.any(prefix_K[-1]!=K[prefix]):raise ArithmeticError('altered tail')
        positive=positive_area_every_time(dict(controls=prefix_K,denominator=DEN))
        mac=motion_interval(np.stack((ic,K[-1])),old['motion_weights'],f['registered_shift'][-1],lo,hi,arb(n)/d)
        transfer=[];ratios=[]
        for j in range(prefix,len(ts)-1):
            s2=arb_F(deterministic_upper(*Aall[j,2::2]))
            ratio=(arb(int(n))*int(oldden)*int(scaleq[j])/(int(d)*int(oldnum)*2**32))**2*s2/ar0[0]
            ratios.append(float(ratio.sqrt().upper()))
            if ratio<1:transfer.append(j)
        qh=points((73,83),.291);st=surface_stage(ic/DEN,n/d,held,qh,fun)
        rec=dict(initial_diameter_upper=[int(n),int(d)],initial_area=list(map(str,ar0)),early_area_positive=str(positive),
            motion=mac,transferred_tail=len(transfer),tail_requirement=float(max(ratios)),tested_initial_contact=st.price[2:].tolist(),
            untransferred_tail=sorted(set(range(prefix,len(ts)-1))-set(transfer)))
        records.append(rec);print('directed new initial efficiency carrier',ix,n,d,len(transfer),max(ratios),rec['tested_initial_contact'],mac,flush=True)
    np.savez_compressed(out/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz',
        initial=np.array(saved),time=ts,prefix=prefix)
    report(out,'directed_tail_radius_transfers_after_changed_initial_efficiency.json',dict(records=records,history=history,threshold=float(target)))
if __name__=='__main__':main()

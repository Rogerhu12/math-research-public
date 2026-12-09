"""A different physical path starts exactly on its fixed section metric.

A true projected chord extension cannot be produced by any ambient rigid
motion. Each accepted knot solves for periodic Cartesian displacements,
including the quadratic metric change. Surface curvature and two-foot
loads enter the same normal equations. All sampled rates are measured
after returning the predictor to the actual high-resolution world spline.
"""
from pathlib import Path
import numpy as np
from scipy.sparse import hstack,vstack,eye,csr_matrix
from scipy.sparse.linalg import splu
from scipy.ndimage import spline_filter
from scipy.optimize import minimize
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points
from reprice_specific_failed_trial_contacts_and_area import known
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from certify_complete_areas_and_material_motion import at
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report
from actual_between_site_two_contacts import dlower,directed,foc,pair

CS=(11,29)
def stackv(U):return U.transpose(2,0,1).ravel()
def unpack(x):return x.reshape(3,*CS).transpose(1,2,0)
def prolong(v):
    q=points(SH);raw=Basis(q,*CS,0).jets(unpack(v))[:,0].reshape(*SH,3)
    return np.stack([spline_filter(raw[...,j],order=5,mode='grid-wrap') for j in range(3)],axis=2)
def mat(W,inv,D):
    T=inv@W[:,1:3];out=[]
    for i,j in ((0,0),(0,1),(1,1)):
        factor=np.sqrt(2) if i!=j else 1.
        out.append(hstack([factor*(D[j].multiply(T[:,i,k,None])+D[i].multiply(T[:,j,k,None])) for k in range(3)],format='csr'))
    return vstack(out,format='csr')/np.sqrt(len(W))
def residual(W,inv):
    T=inv@W[:,1:3];G=T@T.swapaxes(-1,-2)-np.eye(2)
    return np.r_[G[:,0,0],np.sqrt(2)*G[:,0,1],G[:,1,1]]/np.sqrt(len(W))
def contactrows(st,B,safety):
    n=len(st.q);L=[];val=[]
    def rw(i,b,weights):
        return hstack([sum((weights[k][l]*B.b[k].getrow(i) for k in range(len(weights))),csr_matrix((1,np.prod(CS)))) for l in range(3)],format='csr')*b
    for col,sg in ((0,-1.),(1,1.)):
        for typ,values in ((1,sg*st.r*st.k[:,col]),(2,sg*st.r*st.edge[:,col])):
            ids=np.argsort(-values)[:35];ids=ids[values[ids]>.84]
            for i in ids:
                N=st.N[i];T=st.T[i]
                if typ==1:
                    e=st.d[i,:,col];k=st.k[i,col];te=e@T
                    vv=np.array([e[0]**2,2*e[0]*e[1],e[1]**2]);Z=vv@st.W[i,3:];eta=np.linalg.solve(T@T.T,T@Z)
                    A=rw(i,sg*st.r,[np.zeros(3),-eta[0]*N-2*k*e[0]*te,-eta[1]*N-2*k*e[1]*te,*[t*N for t in vv]])
                else:
                    j=st.ids[i,col];d=st.X[j]-st.X[i];dd=d@d
                    if dd<1.e-12:continue
                    k=st.edge[i,col];a=2*(N-k*d)/dd;z=2*np.linalg.solve(T@T.T,T@d)/dd
                    A=rw(i,sg*st.r,[-a,-z[0]*N,-z[1]*N])+rw(j,sg*st.r,[a])
                L.append(A);val.append(values[i]-safety)
    if not L:return csr_matrix((0,3*np.prod(CS))),np.array([])
    return vstack(L,format='csr'),np.array(val)
def candidate_rows(P,nu,de):
    q=points((9,11),.207);B=Basis(q,*CS,0).b[0];X=Basis(q,*SH,0).jets(P)[:,0]
    sources=[];keys=[]
    for i in range(len(q)):
        for j in range(i):
            if (i*53+j*11)%7:continue
            d=X[i]-X[j];length=np.linalg.norm(d)
            if not .18*nu/de<length<.65*nu/de:continue
            e=d/length;Y=B.getrow(i)-B.getrow(j);sources.append(hstack([u*Y for u in e],format='csr'))
            keys.append([i,j,length])
    return vstack(sources,format='csr').toarray(),np.array(keys),q
def rigid_rows(W,B):
    x=W[:,0]-W[:,0].mean(0);n=len(x);rigid=[]
    for axis in np.eye(3):
        for V in (np.broadcast_to(axis,x.shape),np.cross(axis,x)):
            rigid.append(np.concatenate([B.b[0].T@V[:,k] for k in range(3)])/n)
    return csr_matrix(np.stack(rigid))
def state(W,G,q,r,func):
    return Stage(W,None,q,q,G,np.zeros((*TARGET,3)),r,func)
def sharp(P,st,q,lower_d):
    pairK=np.stack((P,P));out=[]
    for kind in (0,1):
        v=abs(st.k) if kind==0 else abs(st.edge)
        i,j=np.unravel_index(v.argmax(),v.shape)
        x=q[i].copy() if kind==0 else np.r_[q[i],q[st.ids[i,j]]]
        fn=foc if kind==0 else pair
        if kind and np.linalg.norm((x[:2]-x[2:]+.5)%1.-.5)<1.e-6:
            out.append('0');continue
        def objective(z):return -fn(pairK,0,np.r_[0.,z])
        opt=minimize(objective,x,method='L-BFGS-B',bounds=list(zip(x-.009,x+.009)),options={'maxiter':40})
        z=opt.x if np.isfinite(opt.fun) and opt.fun<=objective(x) else x
        val,_=directed(pairK,0,np.r_[0.,z],kind)
        out.append(str((lower_d*val/10).lower()))
    return out
def extend(K,sign,func):
    nu,de=direct_diameter(K);D=nu/de;r=D/10
    q=points((43,55),.365);qh=points((65,79),.617)
    B=Basis(q,*CS,2);F=Basis(q,*SH,2).jets(K/DEN);T=F[:,1:3];G=T@T.swapaxes(1,2);I=np.linalg.inv(np.linalg.cholesky(G))
    qf=points(SH,.189);BF=Basis(qf,*SH,2);BC=Basis(qf,*CS,2)
    dd=[(B.b[1].multiply(I[:,k,0,None])+B.b[2].multiply(I[:,k,1,None])).tocsr() for k in (0,1)]
    A=mat(F,I,dd);rig=rigid_rows(F,B)
    # Rotation and translation are zero modes of the ideal continuum
    # operator. The six integral gauges fix their representatives.
    S=A.T@A+8*(rig.T@rig)+1.e-7*eye(A.shape[1])
    lu=splu(S.tocsc());C,keys,pairs=candidate_rows(K/DEN,nu,de)
    right=lu.solve(C.T);compli=np.einsum('ij,ji->i',C,right)
    pick=int(np.argmax(compli));v=right[:,pick]/compli[pick];row=C[pick];ii,jj=int(keys[pick,0]),int(keys[pick,1]);sel=pairs[[ii,jj]]
    DV=B.jets(unpack(v))[:,1:3];Z=I@DV;zz=Z@Z.swapaxes(1,2)
    quadratic=np.r_[zz[:,0,0],np.sqrt(2)*zz[:,0,1],zz[:,1,1]]/np.sqrt(len(q))
    acc=-lu.solve(A.T@quadratic);acc-=v*(row@acc)
    H0=Basis(qh,*SH,2).jets(K/DEN);gh=H0[:,1:3]@H0[:,1:3].swapaxes(1,2)
    base=state(H0,gh,qh,r,func);DL,endpoints=dlower(K)
    initial=[*base.price,float(DL.lower()),nu,de]
    ids,raw=[],[];metrics=[]
    control=np.zeros_like(v);last=0.
    for frac in (0.,.0125,.035,.075,.14,.245,.39,.61):
        h=frac*D
        if h:
            dx=(h-last)*v+(h*h-last*last)*acc
            control+=dx
            # Preserve the linear projected chord during all corrections.
            control+=(h-row@control)*v
        for it in range(7 if h else 0):
            WW=F+B.jets(unpack(control));st=state(WW,G,q,r,func);A=mat(WW,I,dd);res=residual(WW,I)
            Cg,g0=contactrows(st,B,.995);xg=np.zeros(len(g0),bool);best=None
            for k in range(4):
                M=A.T@A+8*(rig.T@rig)+2.e-6*eye(len(v));rhs=-(A.T@res+8*(rig.T@(rig@control)))
                if xg.any():
                    act=Cg[xg];w=1.5/np.sqrt(max(1,sum(xg)))
                    M=M+w*w*(act.T@act);rhs-=w*w*(act.T@g0[xg])
                fac=splu(M.tocsc());pair=fac.solve(np.column_stack((rhs,row)))
                du=pair[:,0]-pair[:,1]*(row@pair[:,0])/(row@pair[:,1]);new=(g0+Cg@du)>0.
                if np.all(new==xg):break
                xg=new
            merit=np.sqrt(res@res)+5*max(0.,max(st.price[2:])-1.)
            for a0 in (1.,.5,.25,.125,.0625):
                u=control+a0*du;W1=F+B.jets(unpack(u));s1=state(W1,G,q,r,func)
                rr=residual(W1,I);score=np.sqrt(rr@rr)+5*max(0.,max(s1.price[2:])-1.)
                if score<merit-1e-9:best=(u,score);break
            if best is None:break
            control=best[0]
        last=h;inc=prolong(control);proof=float(abs(BF.jets(inc)-BC.jets(unpack(control))).max())
        # Nested control grids represent the same polynomial in exact
        # arithmetic. All reported prices use the rounded fine-grid object.
        if proof>3e-5:raise ArithmeticError('nested periodic spline mismatch '+str(proof))
        X=K+np.rint(inc*DEN).astype(np.int64);W=Basis(qh,*SH,2).jets(X/DEN);st=state(W,gh,qh,r,func)
        pa=np.array([at(K,u,DEN) for u in sel],object);pb=np.array([at(X,u,DEN) for u in sel],object)
        norm=lambda v:sum(w*w for w in v).sqrt()
        opening=(norm(pb[0]-pb[1])-norm(pa[0]-pa[1])).lower()
        direct=float((opening/(2*(arb(nu)/de))).lower())-1.e-12
        measured=sharp(X,st,qh,DL) if max(st.price[2:])>.98 else []
        met=max(1-st.price[0],st.price[1]-1)
        out=dict(section_index=sign,step=frac,metric=met,held=st.price.tolist(),two_label_lower=direct,
                 directed_obstruction=measured,projected_chord=float(row@control),material_points=sel.tolist(),nested_jet_error=proof,initial=initial)
        print('physical continuation from an exact section metric and directed chord',out,flush=True)
        raw.append(X);ids.append(frac);metrics.append(out)
        if any(arb(x)>1 for x in measured) or max(st.price[2:])>1.45 or st.price[0]<.01:break
    return raw,ids,metrics,dict(compliance=float(compli[pick]),first_strain_l2=float(np.linalg.norm(mat(F,I,dd)@v)),
           second_uncancelled_l2=float(np.linalg.norm(mat(F,I,dd)@acc+quadratic)),initial=initial,
           directed_initial_diameter_lower=str(DL),constraints=len(keys))
def main():
    ctx.prec=165;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda s:np.load(p/s)
    f=read('all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=read('full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=read('released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=read('all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    K0,_=known(f,v,b,a,h);ti=f['time'];j=int(np.argmin(abs(ti-float(g['section']))))
    if ti[j]!=float(g['section']):raise ArithmeticError('the chosen reference is not one stored knot')
    fun=compiled();records=[];table={};cases=[]
    for ix in (0,j):
        vv,fractions,rows,info=extend(K0[ix],ix,fun);records+=rows;cases.append(info)
        table['world_'+str(ix)]=np.array(vv);table['fractions_'+str(ix)]=fractions
    np.savez_compressed(o/'complete_raw_section_movies_designed_from_a_genuine_exact_initial_tensor_and_a_dirichlet_chord_opening.npz',**table)
    report(o,'actual_full_tensor_and_two_foot_prices_along_two_genuine_exact_metric_initial_continuations.json',
           dict(indices=[0,j],selection_time=float(g['section']),cases=cases,rows=records))
if __name__=='__main__':main()

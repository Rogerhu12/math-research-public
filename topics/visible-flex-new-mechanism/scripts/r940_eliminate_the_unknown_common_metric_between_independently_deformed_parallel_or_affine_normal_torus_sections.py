"""Target-independent relative metric obstructions for independently displaced registered sections."""
from pathlib import Path
import numpy as np
from scipy.linalg import qr
from flint import arb,arb_mat,ctx
import sparse_affine_normal_rows as fixed
from actual_offset_elimination import Source
import physical_carry
import verified_short_chords as chords
from joint_period_physical_torus_step import points,unique_rows,report

RESULT='independent_two_phase_affine_Gauss_and_parallel_torus_sections_against_every_spatial_common_metric.json'
SITES='actual_shared_material_directions_and_preconditioners_for_an_unknown_common_torus_metric.npz'


def selected_rows(A,q,ta,tb,m):
    r1=A.frame(ta,q);r2=A.frame(tb,q)
    G=r1[1]@r1[1].swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(G))
    ang=np.arange(9)*np.pi/9
    unit=np.column_stack((np.cos(ang),np.sin(ang)))
    v=unit@L;vec=v.reshape(-1,2)
    def matrix(r):
        x=(v@r[1]).reshape(-1,3);y=(A.r*v@r[3]).reshape(-1,3)
        return fixed.columns(x,y,m)
    a=matrix(r1);b=matrix(r2);scale=np.maximum(np.linalg.norm(a,axis=1)+np.linalg.norm(b,axis=1),1e-30)
    a/=scale[:,None];b/=scale[:,None]
    U,sv,_=np.linalg.svd(a,full_matrices=False);V,tw,_=np.linalg.svd(b,full_matrices=False)
    if min(sv[-1]/sv[0],tw[-1]/tw[0])<1e-12:return [],None
    R=float(np.clip(np.linalg.svd(U.T@V,compute_uv=False)[0],0.,1.));sv=np.linalg.svd(np.column_stack((U,-V)),compute_uv=False)
    est=sv[-1]/np.sqrt(1+R)
    if sv[-1]<1e-12:return [float(est),float(sv[-1])],None
    D=np.column_stack((a,-b));S=np.column_stack((a,b));Q=np.linalg.qr(D,mode='reduced')[0]
    _,_,ix=qr(Q.T,pivoting=True,mode='economic');idx=ix[:2*m]
    C=np.linalg.inv(D[idx]);B=abs(S[idx]@C)
    v0=np.ones(len(C))
    for _ in range(80):
        v0=B@v0+.05*v0;v0/=v0.max();v0=np.maximum(v0,1e-12)
    return [float(est),float(sv[-1])],(np.repeat(q,len(unit),axis=0)[idx],vec[idx],scale[idx],C,1/v0)


def actual_box(raw,vec,k,m,r,eps):
    v=list(map(fixed.exact_float,vec[k]))
    def row(X):return [sum((v[i]*fixed.interval(X[k,i,j],eps) for i in range(2)),arb(0)) for j in range(3)]
    x=row(raw[1]);y=[fixed.exact_float(r)*a for a in row(raw[3])]
    if m==3:return [sum(a*a for a in x),2*sum(a*b for a,b in zip(x,y)),sum(a*a for a in y)]
    z=x if m==6 else x+y;d=len(z)
    return [z[i]*z[j]*(1 if i==j else 2) for i in range(d) for j in range(i,d)]


def certify(A,ta,tb,saved,m):
    q,v,scale,C,w=saved;R0=A.frame(ta,q);R1=A.frame(tb,q);n=2*m
    C=arb_mat([[fixed.exact_float(a) for a in row] for row in C])
    w=list(map(fixed.exact_float,w));scale=list(map(fixed.exact_float,scale))
    cert=[]
    for err in ('0','1e-10','1e-8','1e-7','1e-6','1e-5','1e-4','1e-3'):
        eps=arb(err);d=[];s=[]
        for i in range(n):
            a=[z/scale[i] for z in actual_box(R0,v,i,m,A.r,eps)]
            b=[z/scale[i] for z in actual_box(R1,v,i,m,A.r,eps)]
            d.append(a+[-x for x in b]);s.append(a+b)
        Q=arb_mat(d)*C;R=arb_mat(s)*C;er=[];en=[]
        for i in range(n):
            er.append(sum((abs((Q[i,j]-int(i==j))*w[i]/w[j]) for j in range(n)),arb(0)).upper())
            en.append(sum((abs(R[i,j]*w[i]/w[j]) for j in range(n)),arb(0)).upper())
        qmax=max(er);smax=max(en)
        if not qmax<1 or not smax>0:break
        lower=((1-qmax)/smax).lower();cert.append([err,str(lower),str(qmax),str(smax)])
        if not lower>arb('.000001'):break
    return cert


def canonical_data(a,b):
    U,s,P=np.linalg.svd(a,full_matrices=False)
    V,r,Q=np.linalg.svd(b,full_matrices=False)
    l,h,k=np.linalg.svd(U.T@V,full_matrices=False)
    if min(s[-1]/s[0],r[-1]/r[0])<1e-12:return None
    return h,U@l[:,0],V@k[0],Q.T@(k[0]/r)


def canonical_world_pressure(A,ta,tb,bank,m):
    """Shape derivative of the largest correlation at a simple canonical pair on the saved rows."""
    q,V,scale,_,_=bank
    X,T,n,N=A.frame(tb,q);x=np.einsum('pi,pij->pj',V,T);dn=np.einsum('pi,pij->pj',V,N);y=A.r*dn
    _,T0,_,N0=A.frame(ta,q)
    a=fixed.columns(np.einsum('pi,pij->pj',V,T0),A.r*np.einsum('pi,pij->pj',V,N0),m)/scale[:,None]
    b=fixed.columns(x,y,m)/scale[:,None];can=canonical_data(a,b)
    if can is None:return {'rank_deficient':True},None
    sv,u,v,coeff=can
    if sv[0]-sv[1]<1e-10:return {'correlations':sv[:3].tolist(),'unresolved_top_cluster':True},None
    if m==3:
        I=np.eye(3);P=np.block([[coeff[0]*I,coeff[1]*I],[coeff[1]*I,coeff[2]*I]])
    else:
        P=np.zeros((6,6));P[np.triu_indices(6)]=coeff;P+=np.triu(P,1).T
    gamma=(u-sv[0]*v)/scale
    G=(2*np.column_stack((x,y))@P)*gamma[:,None];gx=G[:,:3];gy=G[:,3:]
    dot=lambda l,r:np.einsum('pi,pi->p',l,r)
    outer=lambda l,r:np.einsum('pi,pj->pij',l,r)
    t=gy-dot(gy,n)[:,None]*n
    J=outer(gx,x)+A.r*(-outer(dn,t)+outer(n,dot(gy,n)[:,None]*dn+dot(gy,dn)[:,None]*n))
    H=-.5*A.r*n[:,:,None,None]*(outer(x,t)+outer(t,x))[:,None,:,:]
    sites,ix=np.unique(q,axis=0,return_inverse=True)
    ampJ=np.zeros((len(sites),3,3));ampH=np.zeros((len(sites),3,3,3))
    np.add.at(ampJ,ix,J);np.add.at(ampH,ix,H)
    length=float(A.r);gain=float(np.sum(ampJ**2)+np.sum(ampH**2)/length**2)
    norm=max(np.linalg.norm(ampJ.reshape(len(sites),-1),axis=1).max(),
             np.linalg.norm(ampH.reshape(len(sites),-1),axis=1).max()/length,1e-30)
    ampJ/=norm;ampH/=length**2*norm;gain/=norm
    def finite(step):
        B=np.eye(3)+step*ampJ[ix]
        U=T@B.swapaxes(1,2);n1=np.linalg.solve(B.swapaxes(1,2),n[...,None])[...,0]
        n1/=np.linalg.norm(n1,axis=1)[:,None]
        curv=-.5*(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))
        C=curv*dot(n1,np.einsum('pij,pj->pi',B,n))[:,None,None]
        C+=step*np.einsum('po,pojf,pij,pkf->pik',n1,ampH[ix],T,T,optimize=True)
        n_der=-C@np.linalg.solve(U@U.swapaxes(1,2),U)
        b=fixed.columns(np.einsum('pi,pij->pj',V,U),A.r*np.einsum('pi,pij->pj',V,n_der),m)/scale[:,None]
        return float(canonical_data(a,b)[0][0])
    fd=[]
    for step in (1e-4,2e-5,4e-6,8e-7):
        try:fd.append((step,(finite(step)-finite(-step))/(2*step)))
        except np.linalg.LinAlgError:pass
    return dict(correlations=sv[:3].tolist(),prediction=gain,centered_finite_checks=fd), (sites,ampJ,ampH)


def main():
    ctx.prec=300;path=Path('previous');o=Path('world');A=Source(path);fixed.main(A)
    ctx.prec=256
    q=unique_rows(np.vstack((A.missed[:,1:],np.asarray(A.A.source)[:,1:],A.A.raw.qh[::9],points((29,35),.368))))
    pairs=[(0.,1.),(0.,float(A.A.raw.ts[164])),(0.,.673),(.371,1.)]
    params={};records=[];errors=[];anchors={m:chords.choose_anchors(A,m) for m in (6,21)}
    def checkpoint():
        report(o,RESULT,dict(source=A.world,records=records,auxiliary_errors=errors))
        np.savez_compressed(o/SITES,source=A.world,pairs=pairs,**params)
    for i,(ta,tb) in enumerate(pairs):
        for m in (3,6,21):
            if m==6 and i>1:continue
            estimate,bank=selected_rows(A,q,ta,tb,m)
            rec=dict(phases=[ta,tb],width=m,full_bank_estimate=estimate,sites=9*len(q),enclosures=[]);records.append(rec)
            if bank is None:
                checkpoint()
                continue
            rec['enclosures']=certify(A,ta,tb,bank,m)
            for k,x in enumerate(bank):params['rows_'+str(i)+'_'+str(m)+'_'+str(k)]=x
            checkpoint()
            if i==0 or (i==1 and m==3):
                try:
                    rec['short_chord_and_reach_bounds'],data=chords.run(A,ta,tb,bank,m,anchors[6 if m==6 else 21])
                    for key,x in data.items():params['chords_'+str(i)+'_'+str(m)+'_'+key]=x
                except Exception as exc:
                    import traceback
                    errors.append(['short_chords',i,m,repr(exc),traceback.format_exc()])
                checkpoint()
            if i==0 and m!=6:
                try:
                    rec['actual_terminal_world_derivative'],loads=canonical_world_pressure(A,ta,tb,bank,m)
                    if loads is not None:
                        for k,x in enumerate(loads):params['terminal_pressure_'+str(m)+'_'+str(k)]=x
                        checkpoint()
                        rec['physical_extension'],physical=physical_carry.price(A,loads)
                        for k,x in enumerate(physical):params['compact_world_'+str(m)+'_'+str(k)]=x
                except Exception as exc:
                    import traceback
                    errors.append([i,m,repr(exc),traceback.format_exc()])
                checkpoint()
    checkpoint()
    print('independent parallel and affine-normal worlds with a completely free common metric',dict(source=A.world,
          records=[(v['phases'],v['width'],v['full_bank_estimate'],v['enclosures']) for v in records],physical=[v.get('physical_extension') for v in records if 'physical_extension' in v],short_chords=[(v['width'],v['short_chord_and_reach_bounds']) for v in records if 'short_chord_and_reach_bounds' in v],errors=errors),flush=True)


if __name__=='__main__':main()

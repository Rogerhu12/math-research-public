"""Evaluate the smooth meromorphic seed and its two new regular correctors on the complete 26-step sphere."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import splu

from moving_whole_parent import Surface, triangles
from refined_whole_parent import harmonics


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def dot(a, b):
    return np.sum(a * b, axis=-1)


def record(key, **values):
    print(key, json.dumps(values, allow_nan=False), flush=True)


def homogeneous(q, conjugate, vertical):
    sign = np.where(vertical*q[..., 1] >= 0, 1., -1.)
    az = q[..., 0] + 1j*conjugate*q[..., 2]
    return (np.where(sign > 0, az, 1-vertical*q[..., 1]),
            np.where(sign > 0, 1+vertical*q[..., 1], np.conj(az)), sign)


def source_pair(q, param):
    cc, vv, zz, sigma = param
    a, b, sign = homogeneous(q, cc, vv)
    return .5j*sigma*(a+zz*b), a-zz*b


def derive(q, dq, param):
    cc, vv, zz, sigma = param
    a, b, sign = homogeneous(q, cc, vv)
    daz = dq[:, 0] + 1j*cc*dq[:, 2]
    da = np.where(sign > 0, daz, -vv*dq[:, 1])
    db = np.where(sign > 0, vv*dq[:, 1], np.conj(daz))
    return -1j*sigma*zz*(da*b-a*db)/(a-zz*b)**2


def prepare_seed(w, q, n, hard, S, nr, na):
    sigma=2*np.pi/S.period
    s=np.resize(S.s, nr*na); y=w[:nr*na, 0, 1]; flat=hard[:nr*na]
    target=np.exp(1j*sigma*(s[flat]-S.src)-sigma*y[flat])
    best=None
    for cc in [-1, 1]:
        for vv in [-1, 1]:
            a,b,_=homogeneous(q[:nr*na,0][flat],cc,vv)
            z=a/b
            phase=np.mean(z/target);phase/=abs(phase)
            error=float(np.max(abs(z-phase*target)))
            if best is None or error<best[0]:best=(error,cc,vv,phase)
    er,cc,vv,zz=best
    record('TRUE_WAIST_STEREOGRAPHIC_CLOCK',max_error=er,conjugate=cc,vertical=vv,
           phase_real=float(zz.real),phase_imag=float(zz.imag),period=S.period)
    if er>1e-8:raise ArithmeticError(('actual hard clock',er))
    pars=(cc,vv,zz,sigma)
    t1=unit(w[:,1])
    sign=np.sign(np.median(np.cross(n[hard],t1[hard])[:,1]))
    n=n*sign
    t2=np.cross(n,t1); ls=np.linalg.norm(w[:,1],axis=1)
    a=dot(w[:,2],t1);b=dot(w[:,2],t2)
    if np.min(abs(b))<1e-14:raise ArithmeticError(('raw rank',abs(b).min()))
    far=np.ones(len(w),dtype=bool)
    far[:nr*na]=(~flat)|(abs(s-S.src)>.3)|(abs(y)>.3)
    dzs=derive(q[far,0],q[far,1],pars); dzv=derive(q[far,0],q[far,2],pars)
    d1=dzs/ls[far];d2=(dzv-a[far]*d1)/b[far]
    R=np.zeros(len(w),complex);R[far]=d1+1j*d2
    hardjet=float(np.max(abs(R[hard])))
    if hardjet>2e-8:raise ArithmeticError(('flat holomorphicity',hardjet))
    R[hard]=0
    A=R[:,None]*(t1-1j*t2)
    record('TRUE_RAW_SIX_JET_MEROMORPHIC_RESIDUAL',waist_jet=hardjet,
           max_soft=float(np.max(abs(R))),positive_material_orientation=float(sign))
    return pars,n,A,R


def average_disks(S, E, w, nr, na, radius, nrad, nang):
    # In the protected cylinder every true row has one common physical y.
    grid=E[:-2].reshape(nr,na)
    y=w[:nr*na,0,1].reshape(nr,na)[:,0]
    ids=np.where(S.flat[:-2].reshape(nr,na)[:,0])[0]
    ids=ids[np.argsort(y[ids])]
    ids=ids[np.r_[True,np.diff(y[ids])>1e-10]]
    if y[ids[0]]>=-radius or y[ids[-1]]<=radius:raise ArithmeticError('anchor disk outside flat rows')
    a,wg=np.polynomial.legendre.leggauss(nrad)
    r=np.sqrt((a+1)/2)*radius
    ang=2*np.pi*(np.arange(nang)+.5)/nang
    dx=r[:,None]*np.cos(ang);dy=r[:,None]*np.sin(ang)
    k=np.searchsorted(y[ids],dy)-1
    braw=(dy-y[ids[k]])/(y[ids[k+1]]-y[ids[k]])
    vals=[]
    for i in range(3):
        az=np.mod((i*S.period/4+dx-S.s[0])*na/S.period,na)
        j=np.floor(az).astype(int);u=az-j;j1=(j+1)%na
        k0,k1=ids[k],ids[k+1]
        if np.any(abs(k1-k0)!=1):raise ArithmeticError('discontinuous hard material rows')
        b=np.where(k0<k1,braw,1-braw);k0,k1=np.minimum(k0,k1),np.maximum(k0,k1)
        low=(u+b<=1)
        v0=(1-u-b)*grid[k0,j]+u*grid[k0,j1]+b*grid[k1,j]
        v1=(1-b)*grid[k0,j1]+(u+b-1)*grid[k1,j1]+(1-u)*grid[k1,j]
        vals.append(np.sum(.5*wg*np.mean(np.where(low,v0,v1),axis=1)))
    return np.array(vals)


def rotate(v, a, b):
    # The shortest proper rotation taking each actual vertex normal a to a face normal b.
    k=np.cross(a,b)
    c=dot(a,b)
    if np.min(c)<.35:raise ArithmeticError(('normal alignment',float(c.min())))
    xx=np.cross(k,v);return v+xx+np.cross(k,xx)/(1+c)[:,None]


def corrections(S,n,A,R):
    rhs=np.zeros(len(n),complex);load=np.zeros(len(S.f),complex)
    face_area=S.area;integrals=np.zeros(4)
    maxh=0.;low=1.;maxratio=1.;weighted=0.;n_bad=0
    for st in range(0,len(S.f),32768):
        sl=slice(st,st+32768);f=S.f[sl];p=S.v[f];e=p[:,1]-p[:,0];nf=unit(np.cross(e,p[:,2]-p[:,0]))
        # Triangle storage is coherent. Match it to complex orientation on the complete sphere.
        nf*=np.sign(np.median(dot(nf,n[f[:,0]])))
        u=unit(e);v=np.cross(nf,u)
        vals=np.stack([dot(rotate(A[f[:,j]],n[f[:,j]],nf),u) for j in range(3)],axis=1)
        mu=vals.mean(axis=1);load[sl]=mu
        square=(np.sum(abs(vals)**2,axis=1)+abs(vals.sum(axis=1))**2)/12.
        ar=face_area[sl];integrals+=np.array([np.dot(ar,square),np.dot(ar,abs(mu)**2),
                                              np.dot(ar,np.mean(abs(R[f])**2,axis=1)),ar.sum()])
        # D_j = grad lambda_j expressed in the complex frame, including the absolute face orientation.
        geo=unit(np.cross(e,p[:,2]-p[:,0]))
        grad=np.cross(geo[:,None,:],np.roll(p,-2,axis=1)-np.roll(p,-1,axis=1))/(2*ar[:,None,None])
        for j in range(3):
            dj=dot(grad[:,j],u)+1j*dot(grad[:,j],v)
            np.add.at(rhs,f[:,j],-ar*mu*np.conj(dj))
        # Conditional smooth closest projection geometry on soft triangles, given true reach rwork.
        lengths=np.linalg.norm(np.roll(p,-1,axis=1)-p,axis=2)
        h=lengths.max(axis=1);rwork=.9420393299315571
        sd=rwork-np.sqrt(np.maximum(0.,rwork**2-h*h/3))
        theta=np.min(np.arccos(np.clip(np.sum(nf[:,None,:]*n[f],axis=2),-1,1)),axis=1)
        theta+=2*np.arcsin(np.minimum(1.,(h+sd)/(2*rwork)))
        c=np.cos(theta);ok=(h<rwork)&(c>0);n_bad+=int((~ok).sum())
        rat=np.where(ok,(1+sd/rwork)/(1-sd/rwork)/np.maximum(c,1e-30),1e30)
        maxh=max(maxh,float(h.max()));low=min(low,float(c.min()));maxratio=max(maxratio,float(rat.max()))
        weighted+=np.dot(ar*(rat-1),square)
    before=abs(rhs.sum());rhs[-1]-=rhs.sum()
    lu=splu(S.stiff[:-1,:-1].tocsc())
    h=lu.solve(np.stack([rhs[:-1].real,rhs[:-1].imag],axis=1))
    E=np.r_[h[:,0]+1j*h[:,1],0j];work=float(np.vdot(E,rhs).real)
    rec=dict(seed_integral=float(integrals[0]),face_mean=float(integrals[1]),nodal_quadrature=float(integrals[2]),
             area=float(integrals[3]),ritz_work=work,predicted_remaining=float(integrals[0]-work),
             rhs_sum=float(before),linear_equation_error=float(np.linalg.norm((S.stiff@E-rhs)[:-1])),
             max_h=maxh,min_conditional_projected_cos=low,max_conditional_energy_distortion=maxratio,
             conditional_matrix_bad=n_bad,conditional_seed_weighted_distortion=float(weighted))
    record('FULL_NEW_REGULAR_HODGE_ENERGY',**rec)
    return E,rec
def moments_and_maps(S, q, E, param, av, L):
    sigma=param[-1]
    A=av[1]
    B=sigma/2+av[0]-av[1]
    if abs(B)<1e-10:raise ArithmeticError('two physical area means coincide')
    # At p0,p1,p2 the analytic seed is respectively sigma/2,0,-sigma/2.
    fourth=(-sigma/2+av[2]-A)/B
    quadrature=[(np.ones(3)/3,.225)]
    for a,b,wt in [(.059715871789770,.470142064105115,.132394152788506),(.797426985353087,.101286507323456,.125939180544827)]:
        for j in range(3):
            v=np.full(3,b);v[j]=a;quadrature.append((v,wt))
    def mapped(qpoint,e):
        n,d=source_pair(qpoint,param);n+=d*(e-A);d*=B
        x=n-1j*d;y=d-1j*n;total=abs(x)**2+abs(y)**2
        z=x*np.conj(y)
        return np.stack([2*z.real,2*z.imag,abs(x)**2-abs(y)**2],axis=1)/total[:,None]
    X=mapped(q,E);det_min=1;bad=0;degree=0.;coeff=np.zeros((L+1)**2)
    for st in range(0,len(S.f),12000):
        sl=slice(st,st+12000);f=S.f[sl];v=X[f]
        det=dot(v[:,0],np.cross(v[:,1],v[:,2]))
        den=1+dot(v[:,0],v[:,1])+dot(v[:,1],v[:,2])+dot(v[:,2],v[:,0])
        if st==0:orient=np.sign(np.median(det))
        det_min=min(det_min,float((orient*det).min()));bad+=int(np.sum(orient*det<=0))
        degree+=float(np.sum(2*np.arctan2(det,den))/(4*np.pi))
        for bc,wt in quadrature:
            v=mapped(unit(np.einsum('j,ijk->ik',bc,q[f])),E[f]@bc)
            for i,Y,_ in harmonics(v,L,False):coeff[i]+=wt*np.dot(S.area[sl],Y)
    ww=np.array([np.exp(-.09*l*l)/(1+l)**2*(m!=0) for l in range(L+1) for m in range(-l,l+1)])
    rec=dict(J=float(.5*coeff@(ww*coeff)),vertex_chord_face_reversals=bad,vertex_chord_min_det=det_min,
             vertex_chord_degree=degree,den_real=float(B.real),den_imag=float(B.imag),fourth_anchor_error=float(abs(fourth+1)))
    return coeff,X,rec


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        w=z['world_six_global_rows'];Q=z['Q_six_global_rows'];pole=z['pole_six'];qp=z['Q_pole_six']
        s=z['material_s'].ravel();P=float(z['period']);ns=z['world_normal']
    nr,na=w.shape[:2];rows=np.arange(nr);angs=np.arange(na)
    with np.load(next(root.rglob('fixed-physical-grid-and-Galerkin-test-stride-1.npz'))) as z:
        names=['world_gradient','parent_flat_ids','material_rows','material_angle_ids','physical_vertices','moments']
        files={key:z[key] for key in names}
        files['whole_degree6_score']=z['price']
        # No forward or reverse work is needed to deliver the exact 26-parent third load.
        np.savez_compressed(out/'full-26-polar-world-load-and-exact-material-scatter-2.npz',**files)
        ids=files['parent_flat_ids'];del files
    S=Surface(w,pole,s,P,2,rows,angs)
    W=np.concatenate([w.reshape(-1,6,3),pole])[ids]
    q=np.concatenate([Q.reshape(-1,6,3),qp])[ids];del Q
    if not np.array_equal(W[:,0],S.v):raise ArithmeticError('physical input order')
    n=np.empty_like(S.v);n[:-2]=ns.reshape(-1,3)
    cross=unit(np.cross(W[-2:,1],W[-2:,2]))
    pole_target=np.stack([n[:na].mean(axis=0),n[-2-na:-2].mean(axis=0)])
    n[-2:]=cross*np.sign(dot(cross,pole_target))[:,None]
    hard=S.flat.copy()
    pars,orient,A,R=prepare_seed(W,q,n,hard,S,nr,na)
    e,energy=corrections(S,orient,A,R)
    h=1.08;sg=pars[-1]
    rec=dict(two_disks_area=float(2*np.pi*(sg/(2*np.sinh(sg*h)))**2),
             conditional_seed_bound_if_continuous_parent_log_spectrum=float(2*np.pi*(sg/(2*np.sinh(sg*h)))**2*(2*np.cosh(.24808720228633505)-2)))
    record('SPHERICAL_SEED_FREE_IMAGE',**rec)
    arr={}; reports=[]
    for name,field in [('actual-smooth-seed',np.zeros_like(e)),('two-Ritz-correctors',e)]:
        av=average_disks(S,field,W,nr,na,.52,24,480)
        av2=average_disks(S,field,W,nr,na,.52,48,960)
        m,u,d=moments_and_maps(S,q[:,0],field,pars,av2,6)
        d.update(field=name,anchor_mean_refinement_difference=float(np.max(abs(av-av2))))
        record('THREE_MIRROR_REAL_FLAT_MEAN_GAUGE',**d);reports.append(d)
        arr[name+'_moments']=m
    np.savez_compressed(out/'physical-26-smooth-meromorphic-seed-enriched-regular-part-and-actual-error-load.npz',
            full_parent_ids=ids,regular_correction=e,three_true_chart_params=np.array([pars[0],pars[1],pars[2],pars[3]]),
            nodal_smooth_complex_residual=R,orientation=orient,**arr)
    (out/'smooth-physical-seed-and-enriched-Hodge-price.json').write_text(json.dumps(dict(energy=energy,analytic=rec,regular=reports),indent=2)+'\n')


if __name__=='__main__':main()

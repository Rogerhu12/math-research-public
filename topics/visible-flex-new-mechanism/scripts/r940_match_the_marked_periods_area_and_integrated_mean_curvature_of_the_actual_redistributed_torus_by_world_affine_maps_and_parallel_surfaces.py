"""Use full physical six-jets to equalize area and integrated mean curvature by
a parallel displacement and a dilation. Before that correction, vary the
actual three-dimensional linear shape to match the two marked period moduli."""
import json
import pathlib
import numpy as np
from scipy.sparse.linalg import splu
from scipy.sparse import coo_matrix
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist
import r940_continue_the_eleventh_regular_torus_with_two_moving_normal_ball_rows_and_interior_time_extrema as movie
import r940_evaluate_the_marked_period_and_harmonic_registration_of_the_complete_eleventh_nonplanar_torus as periods

pa = movie.pa
prev = movie.prev
I = np.eye(3)
directions = np.array([np.diag([1.,-1.,0.]), np.diag([1.,1.,-2.]),
                       [[0,1,0],[1,0,0],[0,0,0]], [[0,0,1],[0,0,0],[1,0,0]],
                       [[0,0,0],[0,0,1],[0,1,0]]])
directions /= np.linalg.norm(directions,axis=(1,2))[:,None,None]

def oracle(model,j,coeff,q):
    """Evaluate one fixed material coordinate chart at arbitrary Gauss points."""
    model.s, model.u = q[:,0]*model.L, q[:,1]*pa.TAU
    model.B = prev.moments(model.s,model.u,model.L)
    w=model.six(j,coeff,np.arange(len(q)))
    w[:,1] *= model.L
    w[:,2] *= pa.TAU
    w[:,3] *= model.L**2
    w[:,4] *= model.L*pa.TAU
    w[:,5] *= pa.TAU**2
    x=w[:,0]; t=w[:,1:3]
    cross=np.cross(t[:,1],t[:,0]); area=np.linalg.norm(cross,axis=1)
    n=cross/area[:,None]
    h=np.einsum('nij,nj->ni',w[:,3:],n)
    ii=h[:,[0,1,1,2]].reshape(-1,2,2)
    return x,t,n,ii

def shape(raw,b):
    x,t,n,ii=raw
    m=I+np.einsum('i,ijk->jk',b,directions)
    if np.linalg.eigvalsh(m).min()<.5:raise ValueError('singular affine proposal')
    y=x@m.T;t=t@m.T;nn=n@np.linalg.inv(m);dn=np.linalg.norm(nn,axis=1)
    nn/=dn[:,None];ii=ii/dn[:,None,None]
    g=t@t.swapaxes(1,2)
    area=np.sqrt(np.linalg.det(g));s=np.linalg.solve(g,ii)
    curv=.5*np.trace(s,axis1=1,axis2=2);gauss=np.linalg.det(s)
    return y,nn,g,ii,s,area,curv,gauss

def integral(f):
    return float(f.mean())

def correct(field,ref,depth):
    x,n,g,ii,s,a,H,K=field
    A=integral(a);J=integral(H*a)
    if ref is None:ref=(A,J)
    ar,jr=ref
    scale=jr/J
    d=(A-(ar-2*depth*jr)/scale**2)/(2*J)
    P=np.eye(2)[None]-d*s
    gg=scale**2*(P.swapaxes(1,2)@g@P)
    den=scale**2*a*np.linalg.det(P)
    bound=np.min(1-d*np.stack((H-np.sqrt(np.maximum(0,H**2-K)),H+np.sqrt(np.maximum(0,H**2-K))),axis=1))
    if bound<=0:raise ValueError('parallel focal crossing')
    jc=scale*integral((H-d*K)*a)
    return gg,den,dict(scale=scale,d=d,area=A,J=J,K=integral(K*a),area_after=integral(den),J_after=jc,min_factor=float(bound))

def period(mesh,gg,den):
    # All three quadrature stations use their true inverse physical tensors.
    size=len(mesh.points);weights=(den[:,None,None]*np.linalg.inv(gg)).reshape(3,size,2,2).mean(0)/size
    L=mesh.grad@weights
    K=coo_matrix(((L@mesh.grad.swapaxes(-1,-2)).ravel(),mesh.sparse),shape=(mesh.n*mesh.m,)*2).tocsc()
    rhs=np.zeros((mesh.n*mesh.m,2));np.add.at(rhs,mesh.ids.ravel(),-L.reshape(-1,2))
    phi=np.zeros_like(rhs);phi[1:]=splu(K[1:,1:]).solve(rhs[1:])
    J=np.eye(2)[None]+phi[mesh.ids].swapaxes(1,2)@mesh.grad
    E=(J@weights@J.swapaxes(1,2)).sum(0)
    mod=E/np.sqrt(np.linalg.det(E))
    return E,np.array([np.log(mod[0,0]),mod[0,1]]),float(np.linalg.det(J).min())

def quad(mesh):
    return np.concatenate([np.einsum('i,pij->pj',b,mesh.points) for b in
                       ((2/3,1/6,1/6),(1/6,2/3,1/6),(1/6,1/6,2/3))])

def solve_section(raw,mesh,ref,target,start):
    def evaluate(z):
        G,d,ir=correct(shape(raw,z),ref,0.)
        H,v,md=period(mesh,G,d)
        return v,ir,H,md
    z=start.copy();base=evaluate(z); v=base[0];records=[]
    for step in range(6):
        miss=target-v
        if abs(miss).max()<1.e-9:break
        deriv=np.column_stack([(evaluate(z+2.e-5*d)[0]-evaluate(z-2.e-5*d)[0])/4.e-5 for d in np.eye(5)])
        # Remain in a small Euclidean neighborhood of identity at each new time.
        b=np.linalg.lstsq(deriv,miss+deriv@z,rcond=2e-6)[0]
        accepted=False
        for frac in (1.,.5,.25,.1,.04):
            zz=z+frac*(b-z)
            if np.linalg.norm(zz)>.24:continue
            p=evaluate(zz)
            if np.linalg.norm(p[0]-target)<np.linalg.norm(miss):
                accepted=True;z=zz;v=p[0];break
        records.append([float(np.linalg.norm(miss)),np.linalg.svd(deriv,compute_uv=False).tolist(),accepted])
        if not accepted:break
    out,ir,H,md=evaluate(z)
    return z,dict(steps=records,mod_error=(out-target).tolist(),H=H.tolist(),jac=md,**ir)

def measure(raw,b,tag,radius,ns,nu):
    x,n,g,ii,s,a,H,K=shape(raw,b);l=tag['scale'];d=tag['d']
    A=np.eye(2)[None]-d*s
    G=l*l*(A.swapaxes(1,2)@g@A)
    Y=l*(x+d*n)
    k=np.stack((H-np.sqrt(np.maximum(0,H*H-K)),H+np.sqrt(np.maximum(0,H*H-K))),axis=1)
    k=k/(l*(1-d*k))
    tree=cKDTree(Y);plus=Y+radius*n;minus=Y-radius*n
    margins=[float(tree.query(plus)[0].min()-radius),float(tree.query(minus)[0].min()-radius),
             float(cKDTree(plus).query(minus)[0].min()-2*radius)]
    mark=float(np.linalg.norm(Y[ns//8*nu]-Y[5*ns//8*nu]))
    return Y,G[:,(0,0,1),(0,1,1)],dict(kappa=float(abs(k).max()),mark=mark,balls=margins)

def main():
    book=np.load(next(pathlib.Path('.').rglob('actual-torus-after-interior-time-and-normal-contact-exchange.npz')))
    coeff=book['final'];P=pa.bsh.prep(384,12288);hs=np.linspace(0,.7,29)
    oo=[pa.RegularOracle(P,h,-.495*h,6) for h in hs]
    model=movie.PeriodicMovie(oo,24,12,P[3]);mesh=periods.Mesh(48,32);q=quad(mesh)
    fine=periods.Mesh(112,72);qfine=quad(fine)
    ns,nu=192,64;phys=np.stack(np.meshgrid(np.arange(ns)/ns,np.arange(nu)/nu,indexing='ij'),axis=-1).reshape(-1,2)
    ref=None;fine_ref=None;target=None;z=np.zeros(5);ws=[];rows=[];GG=[[],[],[]];geom=[[],[],[]];diam=[[],[],[]];refs=[];signed=[]
    for j,h in enumerate(hs):
        raw=oracle(model,j,coeff,q);rf=oracle(model,j,coeff,qfine)
        Z=np.zeros(5)
        if ref is None:
            f=shape(raw,Z);G,den,cur=correct(f,None,0.);ref=(cur['area'],cur['J'])
            target=period(mesh,G,den)[1]
            _,_,cur=correct(shape(rf,Z),None,0.);fine_ref=(cur['area'],cur['J'])
        z,rec=solve_section(raw,mesh,ref,target,z);ws.append(z.copy())
        pt=oracle(model,j,coeff,phys);signed.append([])
        for k,(v,with_parallel) in enumerate([(Z,False),(Z,True),(z,True)]):
            f=shape(rf,v);G,den,ir=correct(f,fine_ref,0.)
            if not with_parallel:
                G=f[2];den=f[5];ir.update(scale=1.,d=0.,area_after=ir['area'],J_after=ir['J'])
            H,m,md=period(fine,G,den);ir.update(H=H.tolist(),mod=m.tolist(),jac=md)
            Y,g,ge=measure(pt,v,ir,.95,ns,nu)
            GG[k].append(g);geom[k].append(ge);signed[-1].append(ir)
            if j in (0,len(hs)-1):
                diam[k].append(float(pdist(Y[ConvexHull(Y).vertices]).max()))
        rows.append(rec)
        print('SECTION',j,rec['mod_error'],rec['scale'],rec['d'],flush=True)
    summaries=[]
    for k in range(3):
        rr=[z[k] for z in signed];periods_H=np.array([r['H'] for r in rr])
        pack=np.stack([periods_H[:,0,0],periods_H[:,0,1],periods_H[:,1,1]],axis=1)[:,None,:]
        shapes=geom[k];areas=[r['area_after'] for r in rr];means=[r['J_after'] for r in rr]
        summaries.append(dict(pair_log=pa.am.eigpair(np.asarray(GG[k]))[0],period_log=pa.am.eigpair(pack)[0],
            mod_component_span=np.ptp(np.array([r['mod'] for r in rr]),axis=0).tolist(),
            areas=[min(areas),max(areas)],J=[min(means),max(means)],max_GB=max(abs(r['K']) for r in rr),
            minimum_chart_jac=min(r['jac'] for r in rr),depth=[min(r['d'] for r in rr),max(r['d'] for r in rr)],
            scales=[min(r['scale'] for r in rr),max(r['scale'] for r in rr)],diam=diam[k],
            kappa=max(a['kappa'] for a in shapes),balls=np.min([a['balls'] for a in shapes],axis=0).tolist(),
            macro=abs(shapes[-1]['mark']-shapes[0]['mark'])/2))
    with open('actual-torus-affine-parallel-period-area-and-mean-curvature.json','w') as f:
        json.dump(dict(phase=hs.tolist(),fit=rows,true_grid=signed,measure=geom,summary=summaries),f)
    np.savez_compressed('actual-torus-affine-and-parallel-coefficients.npz',phase=hs,affine=np.asarray(ws),held_shape_grams=np.asarray(GG),directions=directions)
    print('RESULT '+json.dumps(summaries,separators=(',',':')))
if __name__=='__main__': main()

"""The original R628 field and the separately corrected northern mixed Hessian."""
import argparse,gzip,hashlib,json
from pathlib import Path
import numpy as np
from r633_const_dirichlet import coefficients,refine
from r633_exterior_comparison import reprice_elliptic_cell
from r633_full_critical_source import GEOMETRY,verified
from r633_original_material_moment_data import LD,UP,SM,FREQ,REAL_JET,TO_UNIFORM,one
from r633_wiener_radial_products import BASE,PULSE,TR,bank_prices

CELL=4116
PAIRED='b6a9292744d499a51b3c225840173a3270866474a2889817c425d642b1980254'
POINT='95bc015fca47849c7df9536c73fa1e92447a3660e452700affef9c3023d7fa8e'
OLD='73ec8f197d9491c1934866b0250b5207a29396f286223b2ed8555fe2c598c94a'

def fixed(root,name,sha):
    path=one(root,name)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:raise ValueError(name)
    return path

def run(root,observations):
    i=CELL
    prior=json.loads(fixed(observations,'physical-two-northern-dipoles.json',OLD).read_bytes())[0]
    if prior['cell']!=i:raise ValueError('different baseline')
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        edges=f['nodes'][i:i+2];baseline=f['heldOriginal'][i].astype(LD)
    if not np.array_equal(edges,geo['nodes'][i:i+2]):raise ValueError('original grid')
    if edges[1]>=geo['nodes'][-1]-2**-16:raise ValueError('end platform')
    row=reprice_elliptic_cell(geo['rows'][i],False);g=row['G'];b=row['B']
    if g['chi'] or g['shell'] or g['active']:raise ValueError('unexpected metric or typed compact support')
    xi=LD('1.503783e-9');base=LD('4.79154e-10');h=LD(edges[1])-LD(edges[0])
    with np.load(fixed(observations,f'six-full-material-observations-{i}.npz',PAIRED)) as f:
        if int(f['cell'])!=i or not np.array_equal(f['nodes'],edges):raise ValueError('different paired observations')
        rho=f['floor'].astype(LD); room=f['gauge'].astype(LD)
        if np.any(room<=0) or np.any((rho!=float(base))&(rho!=float(LD('2.43e-10')))):raise ValueError('invalid tested reserve')
        gs=f['source'].astype(LD)
        # These stored thirteen positive factors are literal numerical normalizations of
        # the saved two-face covariance, not observation bounds for the old baseline.
        current=(LD('6.035906e-14')*np.sqrt(base/rho)+LD('2.242e-20')/np.sqrt(room))*UP
        ratio=current/gs*LD('1.000000000005')
        tab=(f['radii'].astype(LD)*ratio[:,None,None])*UP+SM
    with np.load(fixed(observations,f'thirteen-real-point-prices-{i}.npz',POINT)) as f:
        if f['pairedInput'].item()!=PAIRED or not np.array_equal(edges,f['nodes']):raise ValueError('inconsistent real covariance')
        points=(f['radii'].astype(LD)*ratio[:,None])*UP+SM
    points=np.minimum(points,np.min(tab*TO_UNIFORM[None,:,None],axis=1))*UP+SM
    with np.load(one(root/'16226792050','actual-seven-shape-trial.npz')) as f:
        if not np.array_equal(edges,f['nodes'][i:i+2]):raise ValueError('incorrect physical pulse')
        l2=f['l2'][i,[0,6]].astype(LD)*UP/LD('1.349704e-8')
        sup=f['sup'][i,[0,6],0].astype(LD)*UP/LD('1.349704e-8')
        sup=np.minimum(sup,np.min(l2*TO_UNIFORM[None,:,None],axis=1))*UP+SM
        ep=l2[:,0,:]
    boundary=(tab[[0,6],0,:]+2*FREQ*BASE+xi*np.minimum(ep,2*FREQ*PULSE))*UP+SM
    supends=(points[[0,6]]+2*TR*BASE+xi*np.minimum(sup,2*TR*PULSE))*UP+SM
    dip=(tab[7,0,:]+np.sqrt(h)*BASE*FREQ+xi*np.minimum(np.sum(ep,axis=0),np.sqrt(h)*PULSE*FREQ))*UP+SM
    dsup=(points[7]+np.sqrt(h)*BASE*REAL_JET+xi*np.minimum(np.sum(sup,axis=0),np.sqrt(h)*PULSE*REAL_JET))*UP+SM
    amin,A,E,D,inv=bank_prices(root,edges,g)
    m=dict(elliptic=coefficients(root,edges,g),spatial=True)
    w,iw,u,J,K=[LD(g[k])*UP for k in ('w','iw','u','J','K')]
    W=LD(g['W'])/UP;peak=LD(row['F'][1])*UP;jl=J*(2*K+3*peak/W)
    # Outside the support g' and g'' vanish. Keep the metric amplitude and kappa.
    gam=LD('6.177084e-15')*LD(g['g'])*UP
    C=LD(b['C'])*UP+LD('.00001001');X=LD(b['X'])*UP+LD('.010301')
    pure=2*gam*w*w*J*(X+C+2*K*LD('2.23'))+w*w*J*gam*(1+6*LD('2.23')/W)*peak
    pure+=LD('1.155323e-15')*min(66,2*(LD(b['w'])*UP)**2*LD(b['J'])*UP)
    seed=baseline*UP+SM
    tau=min(w*seed[1],w*w*seed[6])*UP+SM;theta=min(w*seed[2],w*w*seed[7])*UP+SM
    v=np.array([seed[0],theta,(w*w*seed[5]+u*tau)*UP+SM])
    dt=np.array([tau,(w*w*seed[4]+u*theta)*UP+SM,LD(0)])
    v,vi,dt,di=refine(m,row,h,True,amin,A,E,D,w,iw,u,J,jl,pure*UP+SM,LD(0),w*w*J*UP,
                        v.copy(),v.copy(),dt.copy(),dt.copy(),boundary,supends,dip,dsup)
    # Remove the finite q Hessian in the entire local equation. Both possible
    # sign conventions give the same bounds after subtracting the signed q.
    if row['split'][3]!=0:raise ValueError('unexpected infinite projected cap tail')
    qv,qp,qa,qss,qst,qtt=np.asarray(row['jets'],dtype=LD)*UP+SM
    wb=LD(b['w'])*UP;ub=LD(b['u'])*UP
    qdt=wb*qp;qdtheta=wb*qa
    qtv=(wb*wb*qst+ub*qdtheta)*UP+SM
    qvv=(wb*wb*qtt+ub*qdt)*UP+SM
    qheight=np.array([qv,qdtheta,qvv])*UP+SM
    qder=np.array([qdt,qtv,1062*qtv])*UP+SM
    # The following mixed and angular Hessians are in the true, changed metric.
    ast=(1+LD(g['ds'])*UP)*(qst+LD(g['du'])*UP*max(iw,LD(b['iw'])*UP)*qa)*UP+SM
    att=(1+LD(g['ds'])*UP)*(qtt+LD(g['du'])*UP*max(iw,LD(b['iw'])*UP)*qp)*UP+SM
    qjet=jl*(LD('1.54')*iw*qdt+LD('.72')*iw*qdtheta+qv)
    extra=w*w*(J*LD(row['split'][1])+2*E*ast+D*att+qjet)*UP+SM
    v2,vi2,dt2,di2=refine(m,row,h,False,amin,A,E,D,w,iw,u,J,jl,
        (pure+extra)*UP+SM,LD(0),LD(0),
        (v+qheight)*UP,(vi+qheight)*UP,(dt+qder)*UP,(di+qder)*UP,
        (boundary+qheight)*UP,(supends+qheight)*UP,(dip+h*qder)*UP,(dsup+h*qder)*UP)
    shifted=ast+iw*iw*min(di2[1]+u*vi2[1],REAL_JET[0]*(dt2[1]+u*v2[1]))*UP+SM
    baseline_price=min(shifted,LD(baseline[4])*UP,iw*iw*min(di[1]+u*vi[1],REAL_JET[0]*(dt[1]+u*v[1]))*UP+SM)
    # Every original oldPlusChange branch explicitly added the same stored old[4], then
    # inflated by UP. Remove that literal summand, retaining the entire new response.
    old_sum=LD(prior['oldPlusChange'][4]);change=max(LD(0),old_sum-baseline[4])+LD('8e-15')*(old_sum+baseline[4])+SM
    final=float(min(LD(prior['physical'][4]),(baseline_price+change)*UP+SM))
    return dict(cell=i,old=float(baseline[4]),recoveredOriginalHst=float(baseline_price*UP),
                other=float(change*UP),Hst=final,passed=final<.001,originalSource=float(LD('6.035906e-14')*UP))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('observations',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    result=run(a.root,a.observations)
    text=json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n'
    a.out.write_text(text);print('NORTHERN_ORIGINAL_MIXED',text,hashlib.sha256(a.out.read_bytes()).hexdigest(),flush=True)

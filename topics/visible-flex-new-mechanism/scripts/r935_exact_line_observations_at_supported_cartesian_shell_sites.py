"""Select true finite Cartesian step fractions on the same marked curvature and ordered-contact samples."""
from fractions import Fraction
import numpy as np
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,closest_signed
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import curvature_line,ball_line,sign_table


def contact_rows(shell,direct,diameters,count):
    marks=[]
    for j,D in zip(direct,diameters,strict=True):
        for beta in j.grid.phases:
            frame=Phase(shell,j.grid,beta)
            for sign,targets,error in closest_signed(frame.base,D):
                sources=np.argsort(error)[-count:]
                marks.append((j.grid.observer.id,frame,float(D),sign,sources,targets[sources]))
    return marks


def delta(frame,basis,co,indices):
    val=np.zeros((len(indices),3,3))
    mask=frame.iy[indices]>=0
    if mask.any():
        v=indices[mask]
        y=frame.y[frame.iy[v]];p=frame.p[frame.ip[v]]+frame.beta
        d=rotate(basis.value(y,p,co),frame.beta)[:,:3].copy()
        d[:,:,2]*=frame.sign[v,None]
        val[mask]=d
    return val


def curvature(z):
    tang=z[:,1:3];metric=tang@tang.swapaxes(1,2)
    cross=np.cross(tang[:,0],tang[:,1]);area=np.linalg.norm(cross,axis=1)
    if area.min()<=0:raise ArithmeticError('singular physical surface along proposed displacement')
    n=cross/area[:,None]
    ii=np.einsum('nai,ni->na',z[:,3:6],n)[:,[0,1,1,2]].reshape(-1,2,2)
    a=np.linalg.inv(np.linalg.cholesky(metric))
    return np.max(abs(np.linalg.eigvalsh(a@ii@a.swapaxes(1,2))),axis=1)


def profile(direct,diameters,marks,basis,co,settings):
    swing=float(np.max(np.linalg.norm(co,axis=1)))
    curved=[];ordered=[]
    for j,D in zip(direct,diameters,strict=True):
        peak=np.max(abs(j.curv),axis=1)
        ix=np.argsort(peak)[-settings['line_curvature_sites']:]
        ds=np.stack([a[ix]@co for a in j.h],axis=1)
        curved.append((j.grid,j.six[ix],ds,float(D),ix))
    for g,fr,D,sign,i,k in marks:
        a,b=delta(fr,basis,co,i),delta(fr,basis,co,k)
        ordered.append((g,fr.beta,fr.base[i],a,fr.base[k,0],b[:,0],D,sign,i,k))
    measures=[]
    for t in settings['line_grid']:
        km=-np.inf;ball=-np.inf;eta=0.
        for j in direct:
            eig=np.linalg.eigvalsh(j.gram(t*co));eta=max(eta,float(np.max(abs(eig-1))))
        ki=bi=None
        for m,(_g,src,ds,D,_ix) in enumerate(curved):
            k=curvature(src+t*ds)*(.03*(D+2*t*swing))
            if k.max()>km:km=float(k.max());ki=(m,int(k.argmax()))
        for m,(_g,_beta,src,ds,target,dt,D,_sg,_i,_k) in enumerate(ordered):
            z=src+t*ds;v=target+t*dt-z[:,0];d2=np.sum(v*v,axis=1)
            n=np.cross(z[:,1],z[:,2]);length=np.linalg.norm(n,axis=1)
            if length.min()<=0:raise ArithmeticError('singular ordered ball source')
            # Every stored ordered pair is checked with both signs even when only one sign originally selected it.
            tau=.03*(D+2*t*swing)
            h=2*tau*abs(np.sum(n*v,axis=1))/length-d2
            if h.max()>ball:ball=float(h.max());bi=(m,int(h.argmax()))
        measures.append(dict(step=t,metric=eta,curvature=km,ordered_squared_ball_violation=ball,
                             curvature_index=ki,ball_index=bi))
    initial=measures[0]
    compatible=[s for s in measures[1:] if s['metric']<initial['metric'] and
                s['curvature']<=max(1.,initial['curvature'])+1e-9 and
                s['ordered_squared_ball_violation']<=max(0.,initial['ordered_squared_ball_violation'])+1e-12]
    if compatible:choice=min(compatible,key=lambda s:s['metric'])
    else:
        def merit(s):
            return max(s['metric']/max(1e-9,initial['metric']),
                       s['curvature']/max(1.,initial['curvature']),
                       1.+settings['line_contact_weight']*(s['ordered_squared_ball_violation']-
                            max(0.,initial['ordered_squared_ball_violation'])))
        choice=min(measures[1:],key=lambda s:(merit(s),s['metric']))
    t=choice['step'];m,k=choice['curvature_index'];grid,src,ds,D,ix=curved[m];i=ix[k]
    Q=Fraction.from_float
    def rad(d):return Fraction(3,100)*(Q(d)+2*Q(t)*Q(swing))
    ctab=curvature_line(src[k],ds[k],1/rad(D))
    u,v=choice['ball_index'];g,beta,base,dd,target,dt,d,sg,rows,partners=ordered[u]
    btab=ball_line(base[v],dd[v],target[v],dt[v],rad(d),1)
    def certify(table):return sign_table(table,Q(t),Q(t),0)[0]
    return dict(measures=measures,step=t,model_feasible_among_list=bool(compatible),
                curvature_witness=dict(grid=grid.observer.id,material=[grid.y[i],grid.p[i]],bound=str(1/rad(D)),
                                       exact_finite_line_point=certify(ctab)),
                ball_witness=dict(grid=g,beta=beta,source=int(rows[v]),target=int(partners[v]),discovery_sign=sg,
                                 bound=str(rad(d)),exact_finite_line_point=certify(btab)),
                scope='same sampled center jets and finite direction coefficients interpreted as exact binary data; physical replay checks all sampled pairs independently')

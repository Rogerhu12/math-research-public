"""Follow original measured vertices and the original ordered ball partner through actual spatial changes."""
import numpy as np

from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Mesh
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid
from r935_common_material_witness_and_both_rolling_ball_center_sets import extent


def measured(surface,prior,gradient,*,mesh_type=Mesh):
    kindset=('metric','curvature','ball','macro')
    records={k:prior[k][1] for k in kindset}
    initial=records['metric']['grid'];g=grid(surface.base,initial[1:],initial[0])
    clouds={}
    def cloud(beta):
        beta=float(beta)
        if beta not in clouds:clouds[beta]=mesh_type(surface,g,beta)
        return clouds[beta]
    def vertex(C,rec):
        if rec['grid']!=initial:raise ValueError('historical points occupy different grids')
        i=int(rec['vertex']);now=C.labels(i)
        if any(rec[k]!=now[k] for k in ('phase','vertex','core','side','y','phi')):
            raise ValueError('original physical material labels changed')
        return i
    D,pair,dD=extent(cloud(0.),gradient);tau=.1*D
    rows=[];out={}
    for name,loc in records.items():
        C=cloud(loc['phase']);i=vertex(C,loc);y=C.Y[i];T=y[1:3]
        if gradient:J=C.columns([i])[0]
        if name=='metric':
            L=np.linalg.cholesky(np.asarray(loc['fixed_M']));Li=np.linalg.inv(L)
            new=surface.base.reference(np.array([loc['y']]))['M'][0]
            if not np.allclose(new,loc['fixed_M'],rtol=1e-13,atol=1e-13):raise ValueError('different historical fixed metric')
            ev,U=np.linalg.eigh(Li@(T@T.T)@Li.T)
            j=np.argmax(abs(ev-1));v=Li.T@U[:,j];val=abs(ev[j]-1)
            if gradient:dx=2*np.sign(ev[j]-1)*np.einsum('kna,n,a->k',J[:,1:3],v,v@T)
            out[name]=dict(source=loc,spectrum=ev.tolist(),actual_gram=(T@T.T).tolist(),row=float(val))
        elif name=='curvature':
            n=C.normal[i];H=(y[3:]@n)[[0,1,1,2]].reshape(2,2);L=np.linalg.cholesky(T@T.T);Li=np.linalg.inv(L)
            k,E=np.linalg.eigh(Li@H@Li.T);j=np.argmax(abs(k));v=Li.T@E[:,j];s,t=v
            w=np.array([s*s,2*s*t,t*t]);val=tau*abs(k[j])-1.
            if gradient:
                dn=C.normal_jac(np.array([i]),J[None])[0]
                dk=np.einsum('n,kna,a->k',w,J[:,3:],n)+dn@(w@y[3:])-2*k[j]*np.einsum('n,kna,a->k',v,J[:,1:3],v@T)
                dx=tau*np.sign(k[j])*dk+.1*abs(k[j])*dD
            out[name]=dict(source=loc,principal=k.tolist(),row=float(val))
        elif name=='ball':
            j=vertex(C,loc['target']);d=C.Y[j,0]-y[0];n=C.normal[i];sign=loc['sign']
            nd=float(n@d);dd=float(d@d);val=2*sign*nd/tau-dd/tau**2
            if gradient:
                dv=C.columns([j])[0,:,0]-J[:,0];dn=C.normal_jac(np.array([i]),J[None])[0]
                dx=2*sign*(dn@d+dv@n)/tau-2*(dv@d)/tau**2+.1*dD*(-2*sign*nd/tau**2+2*dd/tau**3)
            out[name]=dict(source=loc,difference=d.tolist(),squared_clearance=float(-val*tau**2),row=float(val))
        else:
            beta=loc.get('comparison_phase',np.pi) if loc['direction']==0 else 0.;other=cloud(beta)
            f=other.faces[loc['target_face']];b=np.asarray(loc['barycentric'])
            d=y[0]-b@other.Y[f,0];ds=np.linalg.norm(d);val=1-ds/(.3*D)
            if gradient and ds>1e-13:
                dx=-(J[:,0]-np.einsum('n,nka->ka',b,other.columns(f)[:,:,0]))@(d/ds)/(.3*D)+ds*dD/(.3*D**2)
            out[name]=dict(source=loc,target_vertices=f.tolist(),fixed_barycentric_distance=float(ds),row=float(val),
                  interpretation='named point to the same actual opposite-phase triangle partner; whole PL distances are checked separately')
            continue
        if gradient:rows.append((name,float(val),dx))
    return dict(grid=initial,phase0_D=D,phase0_diameter_pair=pair,followed=out),rows

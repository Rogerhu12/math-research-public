"""Independent signed replays of all normalized material, shape, curvature and fixed-pair contact rows."""
import numpy as np
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
from r935_bounded_signed_contact_rows_and_close_material_pairs import C
from r935_whole_core_sparse_cartesian_spline_differential import Surface
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import Projected,make_projection,B


def target_angles(W,y,theta):
    ik=1j*np.arange(1,W.tables['modes']+1)
    h=W.angle*W.tables['chart'](y)
    q=theta+2*np.real(np.einsum('nm,nm->n',h,np.expm1(theta[:,None]*ik)))
    hard=(y==0.)|(y==1.)
    if W.settings.get('exact_flat'):hard|=y>=B
    return np.where(hard,theta,q)


def raw_geometry(W,y,theta):
    # Independent formula at fixed raw theta. These are spatial derivatives before angular composition.
    f=W.tables;c,cy,cyy=[f['centroid'](y,nu=j) for j in range(3)]
    l,ly,lyy=[W.scale*f['scale'](y,nu=j) for j in range(3)]
    hard=(y==0.)|(y==1.)
    if W.settings.get('exact_flat'):hard|=y>=B
    l[hard]=ly[hard]=lyy[hard]=0.
    a=np.exp(l)[:,None];ay=a*ly[:,None];ayy=a*(ly*ly+lyy)[:,None]
    six=W.parent.orbit(y,theta,0.)['six'];x,t,p,tt,tp,pp=six.swapaxes(0,1)
    out=np.stack((c+a*(x-c),cy+a*(t-cy)+ay*(x-c),a*p,
        cyy+a*(tt-cyy)+2*ay*(t-cy)+ayy*(x-c),a*tp+ay*p,a*pp),axis=1)
    out[hard]=six[hard]
    return out


def evaluate(W,grids,meta):
    cache={}
    def phase(i,b):
        if (i,b) not in cache:cache[i,b]=Phase(W,grids[i],b)
        return cache[i,b].base
    mrows=[];krows=[];phys=[];diam=[];switch=[]
    for i,g in enumerate(grids):
        zero=phase(i,0.)[:,0];a,b=meta['diameter_pairs'][i];D=np.linalg.norm(zero[a]-zero[b]);diam.append(D)
        switch.append(float(diameter_pair(zero)[0]-D))
        theta=meta['fixed_raw_angles'][i]
        for q in (g.p,target_angles(W,g.y,theta)):
            Y=W.orbit(g.y,q,0.)['six'];T=np.linalg.solve(g.L,Y[:,1:3]);M=T@T.swapaxes(1,2)
            mrows.append((meta['weights'][i][:,None]*np.column_stack((M[:,0,0]-1,
                          np.sqrt(2.)*M[:,0,1],M[:,1,1]-1))).ravel())
        six=raw_geometry(W,g.y,theta);v=meta['raw_directions'][i]
        tangent=six[:,1:3];N=np.cross(tangent[:,0],tangent[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        vals=[]
        for j in (0,1):
            e=v[:,j];w=np.column_stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2))
            num=np.einsum('nh,nhc,nc->n',w,six[:,3:],N);tv=np.einsum('ni,nic->nc',e,tangent)
            vals.append(.03*D*num/np.einsum('nc,nc->n',tv,tv))
        krows.append(np.stack(vals,axis=1).ravel()[meta['curved_nodes'][i]])
    for e in meta['hold']:
        i=e['grid'];p=phase(i,e['source_phase'])[e['source'],0];z=phase(i,e['target_phase'])[e['face'],0]
        phys.append(.30*diam[i]-np.linalg.norm(p-np.asarray(e['weights'])@z))
    for e in meta['contact']:
        i=e['grid'];p=phase(i,e['beta']);a=e['source'];b=e['target'];t=p[a,1:3]
        n=np.cross(t[0],t[1]);n/=np.linalg.norm(n);d=p[b,0]-p[a,0];dd=d@d;tau=.03*diam[i]
        phys.append((2*e['sign']*tau*(n@d)-dd)/(dd+C*tau*tau))
    return [np.concatenate(mrows),np.concatenate(krows),np.asarray(phys)],switch


def trial(W,basis,q):
    S=Surface(W.parent,basis,q);settings=W.settings
    table=make_projection(S,settings)
    if not np.array_equal(W.tables['knots'],table['knots']):
        raise ValueError('shape perturbation changed shared radial Hermite partition')
    return Projected(S,table,W.angle,W.scale,settings)


def check(W,basis,grids,mats,meta,seed,eps):
    rng=np.random.default_rng(seed)
    co=rng.normal(size=(basis.size,3));co/=np.linalg.norm(co)
    evals=[];switch=[]
    for sk in (1,-1):
        e,s=evaluate(trial(W,basis,sk*eps*co),grids,meta);evals.append(e);switch+=s
    stats=[]
    for mat,a,b in zip(mats,evals[0],evals[1],strict=True):
        actual=(a-b)/(2*eps);pred=mat@co.T.ravel();diff=actual-pred
        stats.append(dict(relative=float(np.linalg.norm(diff)/max(1.,np.linalg.norm(actual))),
                          max_debit=float(np.max(abs(diff),initial=0.)),rows=len(diff)))
    return dict(seed=seed,eps=eps,blocks=stats,diameter_switch=float(max(switch,default=0.)))

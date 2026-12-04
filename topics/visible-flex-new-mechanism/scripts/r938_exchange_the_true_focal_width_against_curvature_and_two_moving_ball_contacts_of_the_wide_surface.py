"""Exchange actual physical curvature and rolling-ball contacts against the differential of the registered geodesic fan."""
import numpy as np
from scipy.optimize import linprog
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
from r938_differentiate_the_entire_registered_wide_normal_geodesic_and_its_jacobi_field_under_a_physical_shape_change import LinearFan,Physical

def residual(table,n,steps,shift,dist):
    rep,raw,hist=table.fan(n,steps,shift,dist)
    if rep['height_guard_stops'] or min(hist['state'][-1,:,2])<=dist[-1]:raise ValueError('Incomplete common physical march')
    start=n*len(dist)
    return np.r_[raw[:start],raw[start:start+n]*.8/.65,raw[start+n:start+2*n]*.7/.55,raw[start+2*n:start+3*n]],rep,hist

def measurements(world,graph,fan,dist,derivative):
    n,steps,nang,shift=fan
    if derivative:
        table=LinearFan(world,nang);v,J,hist=table.integrate(n,steps,shift,dist)
        report,linear=graph.read(world,True)
        R=hist['state'];brief=dict(rays=n,focal=int(np.sum(np.any(R[:,:,3]<=0,axis=0))),min_j=float(R[:,:,3].min()),max_angular=float(abs(v[n*len(dist):n*(len(dist)+1)]).max()/.8))
    else:
        table=Physical(world,nang);v,raw,hist=residual(table,n,steps,shift,dist)
        J=None;report=graph.read(world,False);linear=None
        brief=dict(rays=n,focal=raw['focal'],min_j=raw['minimum_signed_jacobi'],max_angular=raw['angular'])
    brief.update(maximum=float(np.abs(v).max()),rms=float(np.sqrt(np.mean(v*v))))
    return dict(world=report,fan=brief),v,J,linear

def merit(result,weight):
    f=result['fan'];g=result['world']['terms']
    return float(np.dot(weight,[f['maximum']+.2*f['rms'],*g]))

def trust_rows(f,columns,limits,count):
    # All six traces share the actual tangent metric and its Levi-Civita connection.
    idx=np.unique(np.linspace(0,f.shape[1]-1,count,dtype=int));z=f[:,idx];cols=columns[:,:,idx]
    C,gamma=fit.tangent_frame(z)
    t=cols[:,1:3].transpose(0,2,1,3)
    H=cols[:,3:][:,[0,1,1,2]].reshape(len(cols),2,2,len(idx),3).transpose(0,3,1,2,4)
    H=H-np.einsum('nija,knab->knijb',gamma,t)
    D=np.einsum('nai,knic->knac',C,t)
    cov=np.einsum('nai,knijc,nbj->knabc',C,H,C)
    blocks=[cols[:,0],D,cov[:,:,[0,0,1],[0,1,1],:]]
    # Cartesian component bounds imply the indicated three-dimensional vector bounds.
    A=np.vstack([part.reshape(len(cols),-1).T*(np.sqrt(3)/lim) for part,lim in zip(blocks,limits)])
    return A

def direction(world,d,v,J,step,weight,o):
    f,cols,groups=d;n=len(world.v);A=[];b=[];count=[]
    def ep(val,G,j):
        mat=np.zeros((len(val),n+5));mat[:,:n]=G;mat[:,n+j]=-1;A.append(mat);b.append(-np.asarray(val))
    ep(v,J,0);ep(-v,-J,0);count.append(2*len(v))
    for j,rows in enumerate(groups,1):
        if rows:
            y,grad=zip(*rows);ep(y,np.stack(grad),j)
        count.append(len(rows))
    tr=trust_rows(f,cols,o['tangent_trust'],o['trust_sites'])
    pad=np.pad(tr,((0,0),(0,5)));A.extend((pad,-pad));b.extend((np.ones(len(pad)),np.ones(len(pad))))
    caps=np.full(n,step);parent=world.family.reference.size
    caps[parent-2]=2.5*step;caps[parent-1]=7*step
    lo=-caps;hi=caps.copy()
    lo[parent-2]=max(lo[parent-2],-.045-world.v[parent-2]);hi[parent-2]=min(hi[parent-2],.14-world.v[parent-2])
    lo[parent-1]=max(lo[parent-1],-world.v[parent-1]);hi[parent-1]=min(hi[parent-1],1.-world.v[parent-1])
    lp=linprog(np.r_[np.zeros(n),weight],A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=list(zip(lo,hi))+[(0,None),(0,None)]+[(1,None)]*3,method='highs')
    if not lp.success:raise ValueError(lp.message)
    delta=lp.x[:n];jet,scale=fit.trust(f,np.tensordot(delta,cols,axes=1),o['tangent_trust'])
    return delta*scale,dict(success=True,shape_columns=n,family_rows=count,trust_rows=2*len(tr),linear_maxima=lp.x[n:].tolist(),
                            full_step_jet=jet,full_step_scale=scale,work_objective=float(lp.fun))

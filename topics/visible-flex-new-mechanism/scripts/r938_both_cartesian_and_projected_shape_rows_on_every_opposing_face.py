"""Exchange all opposing triangle supports and full diameter cuts for actual XY-changing 62-column proposals."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r859_material_two_jets_with_variations import Jet
from r938_one_warped_projection_across_both_complete_physical_shoulders import (
    Registered,evaluate,NCTRL,EXTENSION,RING_END,L1,L2)
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_all_opposing_triangle_swept_plane_supports_for_spatial_columns import (
    witness,variations,options,check_at,args,rotate)
from r938_variable_horizontal_and_cartesian_columns_at_all_attained_contacts import physical_rows


def directions(port,job):
    if port.active_space=='Cartesian':
        t=np.array(job['coordinate_trust'],float)
        if t.shape!=(3,) or not np.all(t>0):raise ValueError('three positive actual Cartesian trust widths required')
        trust=np.tile(t,port.ncolumns//3)
        return trust,list(zip(-trust,trust,strict=True))
    trust=np.tile([job['polar_trust']]*20+[job['height_trust']]*10+[job['blend_trust']],2)
    bounds=list(zip(-trust,trust,strict=True))
    for i in (30,61):
        x=port.polar.ravel()[i]
        bounds[i]=(max(-trust[i],-x),min(trust[i],1.-x))
    return trust,bounds


def vertex_columns(port,z,grid):
    q,amp0,_=unpack(z);amp=port.amplitude(q,amp0,0.);v=port.split(q)[-1]
    t=np.asarray(grid['t']);p=np.asarray(grid['phi']);labels=np.asarray(grid['piece']);P=grid['vertices']
    ix=np.flatnonzero(labels==1)
    if len(ix)!=len(t)*len(p) or not np.array_equal(ix,np.arange(ix[0],ix[-1]+1)):
        raise ValueError('different registered material incidence order')
    lookup=ix.reshape(len(t),len(p));B=np.zeros((len(P),3,port.ncolumns))
    for j in range(0,len(t),4):
        take=slice(j,min(j+4,len(t)))
        tt=t[take]
        if port.active_space=='Cartesian':
            J=port.position_columns(tt,p)
            if not np.isfinite(J).all():raise ValueError('nonfinite registered Cartesian position columns')
            B[lookup[take].ravel()]=J.reshape(-1,3,port.ncolumns)
            continue
        raw=Registered.meridians(port,tt,p,amp,v)['six'][0]
        Y=np.asarray(raw,dtype=float).copy()
        J=np.zeros((*Y.shape,port.polar.size))
        # Vertices need only the parameter derivative of position. Freeze the
        # material coordinates before evaluating the same Cartesian formula.
        # The support curvature rows use the full mixed jet in physical_rows.
        s=np.asarray(port.clock.at(Jet(tt[:,None])).value,float).reshape(len(tt))
        for arm,origin,length in ((0,float(EXTENSION),float(L1)),(1,float(RING_END),float(L2))):
            hit=np.flatnonzero((s>=origin)&(s<=origin+length))
            if not len(hit):continue
            six=np.zeros((6,len(hit),len(p)));six[0]=Y[hit,:,2]
            yy,jj,_=evaluate(arm,Jet(s[hit,None,None]),Jet(p[None,:,None]),port.polar[arm],six,None,port.conic(amp),True)
            Y[hit]=yy[0]
            J[hit,:,:,arm*NCTRL:(arm+1)*NCTRL]=jj[0]
        if np.any(port.cart):Y+=port.scalar_basis(tt,p,False)[0]@port.cart.reshape(-1,3)
        if not np.allclose(P[lookup[take]],Y,rtol=0,atol=3.e-12):raise ValueError('Cartesian columns refer to different vertices')
        if J.shape!=(*Y.shape,port.polar.size) or not np.isfinite(J).all():raise ValueError('incomplete moving vertex columns')
        B[lookup[take].ravel()]=J.reshape(-1,3,port.polar.size)
    return B


def largest(x,ids):
    v=x[ids];sq=-1;pair=None
    for start in range(0,len(v),96):
        d=v[start:start+96,None,:]-v[None,:,:]
        ds=np.einsum('ijk,ijk->ij',d,d)
        i,j=np.unravel_index(np.argmax(ds),ds.shape)
        if float(ds[i,j])>sq:sq=float(ds[i,j]);pair=int(ids[start+i]),int(ids[j])
    return pair,float(np.sqrt(sq))


def polyhedral_proposal(grids,supports,physical,port,job,cap_factor,physical_weight):
    n=port.ncolumns;I=np.eye(n);zero=np.zeros(n)
    caps=[float(Fraction(g['stats']['reference_PL_D_upper']))*cap_factor for g in grids]
    ca=list(np.c_[I,np.zeros((n,2)),-I]);ca+=list(np.c_[-I,np.zeros((n,2)),-I]);rhs=[0.]*(2*n)
    used=set();logs=[];incident=[np.unique(g['faces']) for g in grids]
    def add(dc,ratio,pg,k):
        ca.append(np.r_[dc,ratio,pg,zero]);rhs.append(float(k))
    for group in physical.values():
        for b,row in group:add(row,0.,-1.,-b)
    def face(k,i,j):
        key=('f',k,int(i),int(j))
        if key in used:return 0
        used.add(key);w=supports[k]
        grad=variations(w,np.array([w['faces'][i,j]]),np.array([i]))[0]
        add(-grad,caps[k],0.,w['offset'][i,j])
        return 1
    def pair(k,ij,delta):
        i,j=sorted(ij);P=grids[k]['vertices'];B=supports[k]['basis'];dx=P[i]-P[j];dB=B[i]-B[j]
        vec=dx+dB@delta;r=np.linalg.norm(vec)
        if not r>0:raise ArithmeticError('the alleged diameter is zero')
        direction=vec/r;key=('d',k,i,j,direction.tobytes())
        if key in used:return 0
        used.add(key);add(direction@dB,0.,0.,caps[k]-direction@dx)
        return 1
    for k,w in enumerate(supports):
        for loc in np.argsort(w['offset'].ravel())[:12]:
            i,j=np.unravel_index(int(loc),w['offset'].shape);face(k,int(i),int(j))
        pair(k,grids[k]['stats']['diameter_vertices'],zero)
    trust,bounds=directions(port,job)
    bounds+= [(0.,.5),(0.,None)]+[(0.,s) for s in trust]
    objective=np.r_[zero,-1.,physical_weight,np.full(n,job['absolute_weight'])];last=None
    for it in range(job['exchange_rounds']):
        res=linprog(objective,A_ub=np.asarray(ca),b_ub=np.asarray(rhs),bounds=bounds,method='highs')
        if not res.success:return None,dict(status=int(res.status),error=res.message,trace=logs)
        d=res.x[:n];ratio=float(res.x[n]);opened=0;obs=[]
        for k,w in enumerate(supports):
            B=w['basis'];pos=grids[k]['vertices']+B@d
            source=pos[w['index']];target=pos[w['faces']].copy()
            if w['order']=='forward':source=rotate(source,w['yaw'])
            else:target[w['moving']]=rotate(target[w['moving']],w['yaw'])
            distances=np.einsum('fc,fjc->fj',w['normal'],source-target)
            limit=ratio*caps[k]
            for loc in np.argsort(distances.ravel())[:18]:
                i,j=np.unravel_index(int(loc),distances.shape)
                if distances[i,j]>=limit-1.e-9:break
                opened+=face(k,int(i),int(j))
            edge,D=largest(pos,incident[k])
            if D>caps[k]+1.e-9:opened+=pair(k,edge,d)
            obs.append(dict(order=w['order'],source=w['index'],min_face_plane=float(distances.min()),
                            diameter=D,diameter_pair=edge,diameter_excess=float(max(0.,D-caps[k])),
                            support_deficit=float(max(0.,limit-distances.min()))))
        logs.append(dict(round=it,ratio=ratio,physical_epigraph=float(res.x[n+1]),observations=obs,new_cuts=opened))
        last=d
        if not opened:break
    return last,dict(caps=caps,trace=logs,rows=len(ca),orders=[args(w) for w in supports])


def proposals(port,z,marks,job,tau,meshes):
    phys,scale,summary=physical_rows(port,z,marks,job,tau)
    B=[vertex_columns(port,z,g) for g in meshes]
    trust,_=directions(port,job)
    bank=[options(g,b,job['witness_options'],job['yaw_seeds'],trust) for g,b in zip(meshes,B,strict=True)]
    truth=[check_at(g,ws) for g,ws in zip(meshes,bank,strict=True)]
    axes=[];rec=[]
    for a,b,fac,w in job['macro_profiles']:
        ws=[bank[0][a%len(bank[0])],bank[1][b%len(bank[1])]]
        d,r=polyhedral_proposal(meshes,ws,phys,port,job,fac,w)
        r.update(profile=[a,b,fac,w]);rec.append(r)
        if d is not None and np.max(abs(d))>1.e-10 and not any(np.array_equal(d,v['d']) for v in axes):
            axes.append(dict(d=d.tolist(),weights=[a,b,fac,w],witnesses=[args(v) for v in ws]))
    return dict(axes=axes,models=rec,reference=scale,critical=summary,actual_baseline_witnesses=truth,
                directional_counts={k:len(v) for k,v in phys.items()})


def verify_actual(old,new,choice):
    checks=[]
    for g,x,sel in zip(old,new,choice['witnesses'],strict=True):
        if not np.array_equal(g['faces'],x['faces']) or not np.array_equal(g['piece'],x['piece']):
            raise ValueError('different opposing material surface')
        w=witness(g,None,sel['index'],sel['yaw'],sel['order'])
        checks.append(check_at(x,[w])[0])
    return checks

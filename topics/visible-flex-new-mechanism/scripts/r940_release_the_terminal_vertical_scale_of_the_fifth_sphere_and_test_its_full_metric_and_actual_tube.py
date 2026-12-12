"""Keep both horizontal terminal waist witnesses while fitting the full finite spectrum and normal supports."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r940_choose_a_positive_middle_scale_for_the_actual_fifth_sphere_using_all_material_eigenvalues_and_cylinder_heights as middle

import r940_test_every_spatial_layer_axis_on_the_attained_fifth_sphere_by_the_unchanged_lengths_of_all_level_tangents as layers

secants=middle.secants


def restore(world,first,scale,score):
    obj=json.loads(Path(scale).read_text())
    base,old=middle.restore(world,first,score,obj['parent_case'])
    if not obj['independent'] or not obj['clock']:raise ValueError('the true returned scaling movie is required')
    nc=len(obj['independent'][0]['models'])
    choices=[]
    for i in range(nc):
        vals=[row['models'][i] for row in obj['independent']]
        err=max(t['gram'] for t in vals);geo=max(t['geometry'] for t in vals)
        choices.append((err+1.6*max(0.,geo-1.)+3*max(0.,max(t['all_angle_deficit'] for t in vals)),i-1))
    _,pick=min(choices)
    if pick<0:return base,obj,old,pick
    clk=obj['clock'][pick]
    def shape(t,q):
        a=np.exp(np.interp(float(t),clk['knots'],clk['log_scale']))
        return base(t,q)*a
    return shape,obj,old,pick


def normalized_load(z,G0):
    T=z[:,1:3];wh=np.linalg.inv(np.linalg.cholesky(G0));horizontal=(wh@T)[:,:,:2];height=(wh@T)[:,:,2:]
    H=horizontal@horizontal.swapaxes(1,2);V=height@height.swapaxes(1,2)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=np.einsum('pij,pj->pi',z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    B=wh@II@wh.swapaxes(1,2)
    return H,V,B,N


def aim(H,V,B,N,q,z,r,pk,aux,t,shape,cap,axend):
    # E multiplies the old horizontal squared coframe, F the vertical one.
    G=np.array([H,V]);ez=N[:,2]**2;n2=np.stack((1.-ez,ez),axis=1);T=z[:,:3];X=z[:,0]
    ordinary=aux['dscore'];j=aux['endpoint'];idx=np.flatnonzero(ordinary>.64)
    y=X[j[idx]%len(X)].copy();y[j[idx]>=len(X),2]*=-1
    d=y-X[idx];l=np.einsum('ij,ij->i',d,d);weight=np.divide(d[:,2]**2,l,out=np.zeros(len(idx)),where=l>0)
    vq=q[j[idx]%len(X)]-q[idx];vq[:,1]=np.where(vq[:,1]>.5,vq[:,1]-1.,np.where(vq[:,1]<-.5,vq[:,1]+1.,vq[:,1]))
    near=(j[idx]<len(X))&(np.linalg.norm(vq,axis=1)<3.e-5)&(np.linalg.norm(vq,axis=1)>0)
    if near.any():
        _,vel=secants.integrated(shape,t,q[idx[near]],vq[near],N[idx[near]],r,8)
        weight[near]=vel[:,2]**2/np.sum(vel*vel,axis=1)
    cd=ordinary[idx]/cap
    # At the old metric, u(N) and its tangent agree. This affine upper bound holds
    # globally on positive horizontal and vertical scales.
    L=np.c_[1-weight,weight]-.5*cd[:,None]*n2[idx]
    A=list(np.c_[-L,np.zeros(len(L))]);rhs=list(-.5*cd)
    bounds=[(1.,1.) if axend or t==0. else (.64,1.62),(1.,1.) if t==0. else (.64,1.62),(0.,None)]
    co=np.array([1.,1.,float(pk[0])+1.e-7])
    def append(M,u,kind):
        cols=G[:,u];vec=M[u];ab=np.einsum('pi,apij,pj->pa',vec,cols,vec)
        if kind=='upper':
            A.extend(np.c_[ab,-np.ones(len(u))]);rhs.extend(np.ones(len(u)))
        elif kind=='lower':
            A.extend(np.c_[-ab,-np.ones(len(u))]);rhs.extend(-np.ones(len(u)))
        else:
            val=kind*r*np.einsum('pi,pij,pj->p',vec,B[u],vec)/cap
            zc=ab-.5*val[:,None]*n2[u]
            A.extend(np.c_[-zc,np.zeros(len(u))]);rhs.extend(-.5*val)
    def picks(val):
        return np.argpartition(val,-min(11,len(val)))[-min(11,len(val)):]
    for it in range(28):
        a,b,e=co;cur=a*H+b*V
        ev,ve=np.linalg.eigh(cur);bad=max(float(ev[:,-1].max()-1-e),float(1-ev[:,0].min()-e))
        append(ve[:,:,1],picks(ev[:,1]),'upper');append(ve[:,:,0],picks(-ev[:,0]),'lower')
        scale=(1+n2[:,0]*a+n2[:,1]*b)/2
        for sign in (1,-1):
            val,dir=np.linalg.eigh(cur-sign*r/cap*scale[:,None,None]*B)
            bad=max(bad,float(-val[:,0].min()));append(dir[:,:,0],picks(-val[:,0]),sign)
        if it and bad<2e-8:break
        result=linprog([0.,0.,1.],A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
        if not result.success:return None
        co=result.x.copy()
    return co.tolist()


def vertical_floor(H,V,q):
    """The pointwise floor and uniform scalar window when the horizontal projection is fixed."""
    val,vec=np.linalg.eigh(V)
    u=vec[:,:,0];w=vec[:,:,1];R=H-np.eye(2)
    x=np.einsum('pi,pij,pj->p',u,R,u);y=np.einsum('pi,pij,pj->p',u,R,w);z=np.einsum('pi,pij,pj->p',w,R,w)
    k=val[:,1];trace_gain=np.zeros(len(q));good=k>0.
    trace_gain[good]=np.maximum(0.,(-x[good]-z[good])/k[good])
    adjusted=R+trace_gain[:,None,None]*V
    bounds=np.max(abs(np.linalg.eigvalsh(adjusted)),axis=1)
    bounds[~good]=np.max(abs(np.linalg.eigvalsh(R[~good])),axis=1)
    def interval(e):
        if np.any(abs(x)>e) or np.any((~good)&(bounds>e)):return None
        lower=0.;upper=np.inf
        for sig in (-1.,1.):
            d=e-sig*x
            if np.any((d<=0)&(y!=0)):return None
            corr=np.divide(y*y,d,out=np.zeros_like(d),where=d>0.)
            if sig==1:
                if good.any():upper=min(upper,float(np.min((e-z-corr)[good]/k[good])))
            elif good.any():lower=max(lower,float(np.max((-e-z+corr)[good]/k[good])))
        return [lower,upper] if lower<=upper else None
    lo=float(bounds.max());hi=max(lo,float(np.max(abs(np.linalg.eigvalsh(R+V)))))+1e-6
    for _ in range(44):
        m=(hi+lo)/2
        if interval(m) is None:lo=m
        else:hi=m
    i=int(np.argmax(bounds))
    return dict(free_pointwise_profile=float(bounds[i]),worst_material=q[i].tolist(),attaining_scale_square=float(trace_gain[i]),
                uniform_vertical_floor=[lo,hi],uniform_squared_scale_window=interval(hi+1e-8))


def waist_verified(shape):
    # Verify which material feet use the terminal short and long axes. The witness
    # lengths are wholly horizontal on their own time slice and hence remain literal.
    q=np.c_[np.zeros(4),np.arange(4)/4]
    delta=[]
    for t in (0.,1.):
        X=shape(t,q)[:,0]
        if np.ptp(X[:,2])>3e-10:raise ArithmeticError('marked waist height is not constant')
        delta.append([float(np.linalg.norm(X[j]-X[(j+2)%4])) for j in (0,1)])
    return delta


def run(world,first,scale,grid,cylinder,contact,r,folder,times,score):
    secants.check_on_unit_sphere()
    shape,parent,germ,pick=restore(world,first,scale,score);folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    dest=folder/'positive-horizontal-and-free-terminal-vertical-scales-of-the-fifth-sphere.json'
    u=sorted(parent['work'],key=lambda x:x['t']);peaks=[max(u,key=lambda x:x[k])['t'] for k in ('m','M','focal','ordinary','geometry')]
    tk=np.unique(np.r_[times,peaks]);feet=np.unique(np.array([p for x in parent['independent'] for p in x['sites']]),axis=0)
    q=secants.canonical(grid(18,39,.351,feet.tolist()));ref=shape(0.,q);G0=ref[:,1:3]@ref[:,1:3].swapaxes(1,2)
    info=dict(parent_clock=pick,parent_case=germ['case'],horizontal_waist_chords=waist_verified(shape),times=tk.tolist(),control=[],independent=[])
    def save():
        tmp=dest.with_suffix('.partial');tmp.write_text(json.dumps(info,separators=(',',':')));tmp.replace(dest)
    caps=(1.,1.06,1.18,1.55,2.10);states=[[] for _ in caps]
    for t in tk:
        z=ref if t==0. else shape(t,q)
        pk,aux=secants.contact(z,ref,r,cylinder(float(t),q),q,t,shape,contact)
        H,V,B,N=normalized_load(z,G0)
        if t==1.:
            info['terminal_vertical_profile_floor']=vertical_floor(H,V,q)
            info['all_terminal_layer_axes']=layers.run(z,ref,q);save()
            print('EVERY FIFTH LAYER AXIS ON THE TRUE TERMINAL WORLD',[(u['epsilon'],u.get('margin'),u['certified_margin']) for u in info['all_terminal_layer_axes']['thresholds']],flush=True)
            print('FULL-REGISTERED FIFTH TERMINAL VERTICAL PROFILE FLOOR',info['terminal_vertical_profile_floor'],flush=True)
        for c,limit in enumerate(caps):
            co=aim(H,V,B,N,q,z,r,pk,aux,t,shape,limit,t==1.)
            states[c].append(co)
        info['control'].append(dict(t=float(t),coefficients=[s[-1] for s in states],source=pk.tolist()));save()
    candidates=[(None,np.ones((len(tk),2)))]
    for limit,rows in zip(caps,states):
        if all(x is not None for x in rows):candidates.append((limit,np.asarray(rows)[:,:2]))
    # Preserve a real nonzero local solution in intervals where the chosen focal
    # limit is feasible. Fixed endpoints and all fallback choices are recorded.
    for k,rows in enumerate(states):
        if any(x is None for x in rows) and any(x is not None and max(abs(np.asarray(x[:2])-1))>1e-6 for x in rows):
            candidates.append((-caps[k],np.array([[1.,1.] if x is None else x[:2] for x in rows])))
    q=secants.canonical(grid(27,53,.665,feet.tolist()))
    rim=np.c_[np.zeros(512),np.arange(512)/512]
    tt=np.unique(np.r_[tk,.30*tk[:-1]+.70*tk[1:],.72*tk[:-1]+.28*tk[1:]])
    chosen=[]
    for label,co in candidates:
        if not any(np.max(abs(co-w))<1.e-8 for _,w in chosen):chosen.append((label,co))
    info['independent']=[dict(work_focal_cap=label,knots=tk.tolist(),squared_scales=co.tolist(),rows=[]) for label,co in chosen]
    base=shape(0.,q)
    for t in tt:
        cache={}
        def actual(p):
            key=(p.shape,np.ascontiguousarray(p).tobytes())
            if key not in cache:cache[key]=shape(float(t),p)
            return cache[key]
        for item,(label,co) in zip(info['independent'],chosen):
            a,b=[np.interp(float(t),tk,col) for col in co.T];factor=np.sqrt(np.array([a,a,b]))
            def transformed(t0,p):
                if abs(t-t0)>1e-13:raise ValueError('a time cache was used on another actual section')
                return actual(p)*factor
            z=transformed(t,q);wa=middle.perimeter(transformed(t,rim))
            zero=lambda zz:(0.,{'material':[0.,0.]})
            pk,aux=secants.contact(z,base,r,zero,q,t,transformed,contact)
            geom,foot=middle.cylinder_ratio(z[:,0],aux['N'],wa,r)
            deficit,fc,k0=middle.cylinder_test(z,aux['N'],wa,r)
            j=int(np.argmax(aux['dscore']));k=int(aux['endpoint'][j]);n=len(q)
            row=dict(t=float(t),squared_scales=[a,b],gram=float(pk[0]),focal=float(pk[1]),ordinary=float(pk[2]),
                     cylinder=geom,all_angle_deficit=deficit,hard_focal=k0,secants=aux['secants'],
                     material_feet=[q[np.argmax(aux['gram_error'])].tolist(),q[np.argmax(aux['focal'])].tolist(),
                                    q[j].tolist(),q[k%n].tolist(),bool(k>=n),q[foot].tolist(),[q[u].tolist() for u in fc]])
            item['rows'].append(row)
        save()
    for item in info['independent']:
        rows=item['rows']
        print('INDEPENDENT AXIAL FIFTH WORLD WITH BOTH HORIZONTAL WITNESSES',item['work_focal_cap'],item['squared_scales'][-1],
              {k:max(v[k] for v in rows) for k in ('gram','focal','ordinary','cylinder','all_angle_deficit','hard_focal')},flush=True)
    return info

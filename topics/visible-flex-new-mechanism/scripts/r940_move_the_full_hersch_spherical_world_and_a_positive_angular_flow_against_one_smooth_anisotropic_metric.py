"""Move the physical reciprocal sphere and a globally positive material postmap at intermediate clocks."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize_scalar
from scipy.sparse import csr_matrix
from scipy.spatial.transform import Rotation

import r940_join_the_five_physical_spherical_area_charts_with_certified_positive_material_maps_and_price_the_complete_movie as joined
import r940_build_a_positive_det_one_spin_two_reference_on_the_centered_physical_spherical_movie as spin

core, base, joint, smooth, free = joined.core, joined.base, joined.joint, joined.smooth, joined.free


def clock(t):
    m = 4*t*(1-t)
    return np.array([1-t, t, m, m*(2*t-1), m*m])


def features(y, jac):
    """Six first and ten second spherical gradient/rotation fields, with actual raw derivatives."""
    values, derivatives = [], []
    for rotation, matrix in [(False, False), (True, False), (False, True), (True, True)]:
        for C in (spin.COEFFICIENTS if matrix else np.eye(3)):
            f = y @ C if matrix else np.broadcast_to(C, y.shape)
            df = C @ jac if matrix else np.zeros_like(jac)
            if rotation:
                v = np.cross(y, f)
                dv = (np.cross(jac.transpose(0,2,1), f[:,None,:])
                      + np.cross(y[:,None,:], df.transpose(0,2,1))).transpose(0,2,1)
            else:
                factor = np.sum(y*f, axis=1)
                dot = np.einsum('nij,ni->nj', jac, f) + np.einsum('ni,nij->nj', y, df)
                v = f - y*factor[:,None]
                dv = df-jac*factor[:,None,None]-y[:,:,None]*dot[:,None,:]
            values.append(v)
            derivatives.append(dv)
    return np.asarray(values), np.asarray(derivatives)


def postmap(y, jac, cs, derivatives=False):
    W, dW = features(y, jac)
    f = y+np.einsum('k,kni->ni', cs, W)
    L = np.linalg.norm(f, axis=1)
    z = f/L[:,None]
    direct = jac+np.einsum('k,knij->nij', cs, dW)
    proj = np.eye(3)-z[:,:,None]*z[:,None,:]
    J = (proj @ direct)/L[:,None,None]
    if not derivatives:
        return z, J
    dz = np.einsum('nij,knj->kni', proj, W)/L[None,:,None]
    zd = np.einsum('ni,nij->nj', z, direct)
    zdW = np.einsum('ni,kni->kn', z, W)
    mixed = (np.einsum('nab,knbc->knac', proj, dW)
             -dz[:,:,:,None]*zd[None,:,None,:]
             -z[None,:,:,None]*np.einsum('kni,nij->knj',dz,direct)[:,:,None,:]
             -J[None]*zdW[:,:,None,None])/L[None,:,None,None]
    return z, J, dz, mixed


def post_bounds(coefficients):
    a, b = 0., 0.
    for c in coefficients:
        A,B=np.linalg.norm(c[:3]),np.linalg.norm(c[3:6])
        C,D=[np.linalg.norm(np.einsum('i,iab->ab', row, spin.COEFFICIENTS),2)
             for row in (c[6:11],c[11:])]
        a+=A+B+C+D
        b+=2*A+B+4*C+2*D
    return a,b


def site_radii(design,world):
    u,g,h,a,b,c=(design@world.c).T
    x=g/u;y=h/u;w=1+x*x+y*y
    tr=(a+c-(a*x*x+2*b*x*y+c*y*y)/w)/np.sqrt(w)
    diff=np.sqrt(np.maximum(0.,tr*tr-4*(a*c-b*b)/(w*w)))
    a0=world.s/np.maximum(.01,(tr+diff)/2)+world.d
    a1=world.s/np.maximum(.01,(diff-tr)/2)-world.d
    support=world.s/(u*np.sqrt(w))+world.d
    return np.stack((a0,a1,support),axis=1)


def improve_weights(X,Y,sign,seed,steps):
    """Optimize the true signed witness, reusing the selected weights and exact 3x3 line moments."""
    w=np.array(seed,copy=True);w/=w.sum()
    for _ in range(steps):
        value,dist=free.motion(X,Y,w,sign);i=int(np.argmax(dist))
        if dist[i]<=value*value+2e-6:break
        x=X-w@X;y=Y-w@Y
        A=(x*w[:,None]).T@y
        variance=w@(np.sum(x*x,axis=1)+np.sum(y*y,axis=1))
        spike=np.outer(x[i],y[i]);v2=x[i]@x[i]+y[i]@y[i]
        def negative_variance(p):
            U,d,V=np.linalg.svd(A+p*spike)
            cross=d[0]+d[1]+sign*np.linalg.det(U@V)*d[2]
            return -(1-p)*(variance+p*v2-2*cross)
        line=minimize_scalar(negative_variance,bounds=(0.,.7),method='bounded',options={'xatol':1e-7})
        if -line.fun<=value*value+2e-8:break
        w*=1-line.x;w[i]+=line.x
    return w/w.sum()


class Material:
    inverse = base.Coordinates.inverse

    def __init__(self, raw, coefficients, method=postmap):
        self.raw, self.coefficients, self.anchor = raw, coefficients, raw.anchor
        self.method = method

    def jets(self, n):
        return self.method(*self.raw.jets(n), self.coefficients)


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    root, out = Path(sys.argv[2]), Path(sys.argv[3])
    out.mkdir(exist_ok=True, parents=True)
    def read(name):
        return np.load(next(root.rglob(name)))
    old = read('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal = read('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    arc = read('all-time-parametrizations-and-new-physical-mark-witnesses.npz')
    tensor = read('global-spin-two-tensor-and-its-complete-independent-clock-prices.npz')
    global_update=cfg.get('start_from_actual_postmap',False)
    fresh_contacts=bool(cfg.get('candidate_contact_exchange'))
    if global_update:
        import r940_compose_an_exact_projective_boost_and_five_area_preserving_latitude_twists_for_the_spherical_material_graph as global_layer
        print('EXACT SPHERICAL LAYER DIFFERENCE AND INVERSE',global_layer.check(),flush=True)
        before=read('new-quartic-world-and-positive-postmap-on-the-joined-hersch-sphere.npz')
        historical=before['layers'] if 'layers' in before else before['material'][None]
        kinds=before['layer_kinds'] if 'layer_kinds' in before else np.array([0])
        assert np.array_equal(arc['axes'],before['axes']) and np.array_equal(arc['raw'],before['raw'])
        new_method=global_layer.flow
    else:
        historical=np.zeros((0,4,16));kinds=np.zeros(0,dtype=int);new_method=postmap
    axes = arc['axes']
    P = np.zeros((5,49)); P[:3] = arc['physical']
    C = np.zeros((4,16))
    beta = tensor['beta'].copy(); anis = tensor['anisotropy'].copy()
    if global_update:P=before['physical'].copy();beta=before['beta'].copy();anis=before['anisotropy'].copy()
    # The four new degree-eight Bernstein terms vanish at both material endpoints.
    # The previous quartic physical field is embedded by four literal zero rows.
    additional=cfg.get('physical_bernstein_indices',[])
    def physical_clock(t):
        extra=[]
        for p in additional:
            mode=p/8.
            extra.append((t/mode)**p*((1-t)/(1-mode))**(8-p))
        return np.r_[clock(t),extra]
    if additional:
        if len(P)==5:P=np.vstack((P,np.zeros((len(additional),49))))
        assert len(P)==5+len(additional)
        times_for_check=np.linspace(0.,1.,len(P))
        assert np.linalg.matrix_rank(np.array([physical_clock(t) for t in times_for_check]))==len(P)
    assert len(P)==len(cfg['shape_columns'])
    raw, boost = arc['raw'], arc['boost']
    rot = Rotation.from_quat(arc['quaternions'])
    level = int(np.sqrt(len(raw[0])))-1
    density = int(np.sqrt(len(beta)))-1
    anchors = smooth.gauss(49,103)[0]
    def basechart(t):
        j=min(3,int(4*t)); v=4*t-j; s=v*v*(3-2*v)
        ch=base.Coordinates.__new__(base.Coordinates)
        ch.L, ch.anchor = level, anchors
        ch.c=(1-s)*raw[j]+s*raw[j+1]; ch.a=(1-s)*boost[j]+s*boost[j+1]
        ch.phase=(rot[j]*Rotation.from_rotvec(s*(rot[j].inv()*rot[j+1]).as_rotvec())).as_matrix()
        for old_kind,old_coeff in zip(kinds,historical):
            ch=Material(ch,clock(t)[1:]@old_coeff,postmap if old_kind==0 else global_layer.flow)
        return ch
    model=joint.Model(6)
    model.centers=list(np.split(axes,np.cumsum([2*l+1 for l in range(6)])))
    qn, qw=joint.quad(cfg['quad']); tab=model.tab(qn)
    B=free.first.last.RawGeometry(axes,qn).B; donor=old['donor']; v=B@old['coeff'][0]
    _,_,ar,mr,_=free.geo.moments(v,np.zeros_like(v),B@donor,qw,0.,0.,True)
    def section(c):
        return free.prev.Section(model,c,float(bal['offset']),tab,qw,donor,[mr,mr*mr-4*np.pi*ar])
    times=np.linspace(0,1,cfg['times'])
    rays=joint.sphere(cfg['work'])[0]@Rotation.from_rotvec([-.067,.034,.027]).as_matrix()
    if cfg.get('exchange_clocks',0):
        scan=joint.sphere(4)[0]@Rotation.from_rotvec([.023,.079,-.045]).as_matrix()
        extra=[]; worst=[]
        for t in np.linspace(0,1,65):
            data=spin.section_data(section(physical_clock(t)@P),basechart(t),scan,density)
            val=spin.section_prices(data,beta,anis)
            worst.append((np.max(abs(val)),t))
            for j in range(2):
                extra.extend([np.argmin(val[:,j]),np.argmax(val[:,j])])
        selected=[]
        for _,t in sorted(worst,reverse=True):
            if min(abs(t-z) for z in list(times)+selected) >= 1/64-1e-10:
                selected.append(t)
            if len(selected)>=cfg['exchange_clocks']:break
        times=np.unique(np.r_[times,selected])
        rays=np.vstack((rays,scan[np.unique(extra)]))
        print('ADDED REAL WORST CLOCKS AND ANGULAR ADDRESSES',selected,len(np.unique(extra)),flush=True)
    if fresh_contacts:times=np.unique(np.r_[times,cfg['retained_clocks']])
    mat=np.array([physical_clock(t) for t in times]); charts=[basechart(t) for t in times]
    geomr=joint.sphere(4)[0]@Rotation.from_rotvec([.031,-.027,.049]).as_matrix()
    if fresh_contacts:
        geomr=np.vstack((geomr,core.normalize(np.array(cfg['retained_rays']))))
    rawgeom=free.first.last.RawGeometry(axes,geomr)
    focal_design=np.moveaxis(rawgeom.B,0,1)
    frame=core.frames(rays); coords=[ch.jets(rays) for ch in charts]
    initial_state=before if global_update else arc
    marks=initial_state['rays']; terminal=initial_state['terminal'].copy(); weights=initial_state['weights']
    witness_bank=[[weights[0].copy()],[weights[1].copy()]]
    target=charts[0].jets(marks)[0]; D=joined.parent.prev.movie.Diameter(model,joint.sphere(3)[0])
    guards=[core.ContactBank(axes) for _ in times]
    def local(world,sites,fr):
        return fr.transpose(0,2,1)@core.physical(world,sites)[0]@fr
    def metric(world,c,bs,an,source,sites,fr,deriv=False):
        n,J,*loads=new_method(*source,c,derivatives=deriv)
        H,hp,hq=smooth.basis(n,density)
        G=local(world,sites,fr)
        E,pack=spin.spectrum(n,J,G,H@bs,an)
        if not deriv:
            return E
        dy, dJ=loads; z=pack[-2]
        grad=(core.frames(n)@np.stack((hp@bs,hq@bs),axis=1)[:,:,None])[:,:,0]
        zero=np.zeros_like(G)
        ch=np.stack([spin.shape_response(pack,n,delta,djac@z,zero,grad)
                     for delta,djac in zip(dy,dJ)],axis=-1)
        ref=np.concatenate((np.broadcast_to(H[:,None,:],(len(H),2,len(bs))),spin.comparison_response(pack,n)),axis=2)
        return E, ch, ref, z
    def geometry(ws, need, separate):
        excess=0.
        for g,world in zip(guards,ws):
            if separate:g.separate(world,need)
            limits=min(np.min(g.fields(g.small.B,world,need)),np.min(g.fields(rawgeom.B,world,need)))
            excess=max(excess,-float(limits))
            if fresh_contacts:excess=max(excess,need-float(np.min(site_radii(focal_design,world))))
        return excess
    def endpoints(ws, C, separate):
        nonlocal terminal
        if separate:D.exchange(ws[0])
        diam=float(np.max(D.values(ws[0])))
        ch=Material(charts[-1],C[0],new_method)
        dest,err=ch.inverse(target,terminal)
        if not np.isfinite(err) or err>2e-8:raise ArithmeticError('terminal inverse '+str(err))
        X=core.physical(ws[0],marks)[1];Y=core.physical(ws[-1],dest)[1]
        chosen=weights
        if fresh_contacts:
            best=[]
            for bank,sgn in zip(witness_bank,(1,-1)):
                measures=[core.smooth_motion(X,Y,w,sgn)[0] for w in bank]
                idx=int(np.argmax(measures));w=bank[idx]
                if separate:
                    new=improve_weights(X,Y,sgn,w,cfg['reweight_steps'])
                    if core.smooth_motion(X,Y,new,sgn)[0]>measures[idx]+1e-8:
                        bank.append(new);w=new
                best.append(w)
            chosen=np.stack(best)
        amps=np.array([core.smooth_motion(X,Y,w,s)[0] for w,s in zip(chosen,(1,-1))])
        return diam,amps,dest,chosen
    def audit(P,C,beta,anis):
        vector=[.101,-.047,.083] if global_update else [.023,.079,-.045]
        n=joint.sphere(cfg['audit'])[0]@Rotation.from_rotvec(vector).as_matrix()
        fr=core.frames(n); rows=[]
        for t in np.linspace(0,1,cfg['audit_times']):
            w=physical_clock(t); sc=section(w@P)
            E=metric(sc,w[1:5]@C,beta,anis,basechart(t).jets(n),n,fr)
            rows.append([t,E.min(),E.max()])
        return np.asarray(rows)
    counts=cfg['shape_columns']; cuts=np.cumsum([0,*counts])
    nP=cuts[-1];nC=nP+64;nRef=nC+len(beta)+10
    nD=nRef;slack=nD+1;geomslack=slack+1;markslack=geomslack+1
    nx=markslack+1 if fresh_contacts else (geomslack+1 if global_update else slack+1)
    states=[];tries=[];h=3e-6
    def local_shapes(c):
        result=[]
        for j in range(max(counts)):
            d=np.zeros_like(c);d[j+1]=h
            result.append((section(c-d),section(c+d)))
        return result
    def shape_columns(changes, fn):
        return np.stack([(fn(b)-fn(a))/(2*h) for a,b in changes],axis=-1)
    def assembly(w, shape, mapload, ref):
        out=np.zeros((*shape.shape[:-1],nx))
        for j,k in enumerate(counts):
            out[...,cuts[j]:cuts[j+1]]=w[j]*shape[...,:k]
        if mapload is not None:
            out[...,nP:nC]=(w[1:5,None]*mapload[...,None,:]).reshape(*shape.shape[:-1],64)
        if ref is not None:out[...,nC:nRef]=ref
        return out
    def scores(P,C,beta,anis,separate=False):
        ws=[section(c) for c in mat@P];d,a,dest,chosen=endpoints(ws,C,separate)
        need=.1*d+cfg['radius_slack'];violation=geometry(ws,need,separate)
        E=np.array([metric(sc,w[1:5]@C,beta,anis,co,rays,frame) for sc,w,co in zip(ws,mat,coords)])
        peak=float(np.max(abs(E)))
        return (peak+cfg['geometry_weight']*violation+cfg['motion_weight']*max(0.,.3*d+cfg['motion_slack']-min(a)),
                peak,violation,d,a,dest,ws,E,chosen)
    old_audit=None;fdcheck=[];oracle_trials=[];refreshes=0
    for step in range(cfg['steps']+1):
        price,peak,viol,diam,amp,dest,ws,E,weights=scores(P,C,beta,anis,True)
        terminal=dest.copy()
        a,b=(global_layer.bounds(C) if global_update else post_bounds(C))
        independent=audit(P,C,beta,anis) if step==0 or step==cfg['steps'] else None
        if independent is not None:old_audit=independent
        row=[step,price,peak,viol,diam,*amp,a,b]
        states.append(row)
        print('GENUINE PHYSICAL AND POSTCOMPOSED MATERIAL WORLD',row,flush=True)
        if independent is not None:print('INDEPENDENT CLOCK AND MATERIAL SPECTRAL EXTREMA',independent[:,1].min(),independent[:,2].max(),flush=True)
        def save(audit_rows):
            np.savez_compressed(out/'new-quartic-world-and-positive-postmap-on-the-joined-hersch-sphere.npz',
                                physical=P,physical_bernstein_indices=np.array(additional,dtype=int),material=C,layers=np.concatenate((historical,C[None])),
                                layer_kinds=np.r_[kinds,int(global_update)],beta=beta,anisotropy=anis,raw=raw,boost=boost,
                                quaternions=arc['quaternions'],axes=axes,rays=marks,terminal=terminal,
                                weights=weights,history=states,tries=tries,metrics=E,audit=audit_rows,
                                derivative_check=fdcheck,oracle_trials=oracle_trials)
        save(old_audit)
        if step==cfg['steps']:break
        need=.1*diam+cfg['radius_slack'];rows=[];rhs=[];changes=[]
        def add(A,d):
            rows.append(np.atleast_2d(A));rhs.extend(np.atleast_1d(d))
        for i,(w,sc,co,g) in enumerate(zip(mat,ws,coords,guards)):
            probe=local_shapes(w@P)
            if i in (0,len(times)-1):changes.append(probe)
            ec,dm,dr,z=metric(sc,w[1:5]@C,beta,anis,co,rays,frame,True)
            dg=shape_columns(probe,lambda obj:local(obj,rays,frame))
            ds=-np.einsum('nap,nabk,nbp->npk',z,dg,z,optimize=True)
            deriv=assembly(w,ds,dm,dr)
            if step==0 and i in (len(times)//2,len(times)-2):
                rng=np.random.default_rng(1443+i)
                shp=rng.normal(size=max(counts));shp/=np.linalg.norm(shp)
                mdir=rng.normal(size=16);mdir/=np.linalg.norm(mdir)
                bt=rng.normal(size=len(beta));bt/=np.linalg.norm(bt)
                qt=rng.normal(size=10);qt/=np.linalg.norm(qt)
                dcoeff=np.zeros(49);dcoeff[1:1+len(shp)]=shp
                predicted=ds@shp+dm@mdir+dr@np.r_[bt,qt]
                def evaluation(delta):
                    return metric(section(w@P+delta*dcoeff),w[1:5]@C+delta*mdir,beta+delta*bt,
                                  anis+delta*qt,co,rays,frame)
                differ=(evaluation(h)-evaluation(-h))/(2*h)
                good=abs(ec[:,1]-ec[:,0])>1e-4
                discrepancy=np.max(abs(differ[good]-predicted[good]))
                print('INDEPENDENT PHYSICAL MATERIAL AND REFERENCE DIFFERENCE',times[i],discrepancy,int(good.sum()),flush=True)
                assert discrepancy<.002,discrepancy
                fdcheck.append([times[i],discrepancy])
            for sign in (-1,1):
                for k in range(2):
                    ids=np.argsort(sign*ec[:,k])[-cfg['active']:]
                    A=sign*deriv[ids,k];A[:,slack]=-1
                    add(A,-sign*ec[ids,k])
            if fresh_contacts:
                all_radius=site_radii(focal_design,sc)
                hit=np.unique(np.argsort(all_radius,axis=0)[:25].ravel())
                bank=focal_design[hit]
                r0=site_radii(bank,sc)
                df=shape_columns(probe,lambda obj:site_radii(bank,obj))
                A=assembly(w,df,None,None)
                A[:,:,nD]=-.1;A[:,:,geomslack]=1
                close=r0<max(2*need,need+.3)
                if close.any():add(-A[close],r0[close]-need)
            gv=g.fields(rawgeom.B,sc,need)
            ids=np.unique(np.argsort(gv,axis=0)[:12].ravel())
            banks=[g.small.B,free.first.last.RawGeometry(axes,geomr[ids]).B]
            for bank in banks:
                f0=g.fields(bank,sc,need)
                fj=shape_columns(probe,lambda obj:g.fields(bank,obj,need))
                A=assembly(w,fj,None,None)
                A[:,:,nD]=.1*(g.fields(bank,sc,need+.00005)-f0)/.00005
                if global_update:
                    G=-A.reshape(-1,nx);G[:,geomslack]=-1
                    add(G,f0.ravel())
                else:add(-A.reshape(-1,nx),f0.ravel()+viol)
        oldD=D.values(ws[0])
        dD=shape_columns(changes[0][:counts[0]],D.values)
        A=np.zeros((len(oldD),nx));A[:,:counts[0]]=dD;A[:,nD]=-1
        add(A,diam-oldD)
        X=core.physical(ws[0],marks)[1];Y=core.physical(ws[-1],terminal)[1]
        dX=shape_columns(changes[0][:counts[0]],lambda x:core.physical(x,marks)[1])
        dY=shape_columns(changes[1][:counts[1]],lambda x:core.physical(x,terminal)[1])
        fr=core.frames(terminal)
        y,J,dz,_=new_method(*charts[-1].jets(terminal),C[0],derivatives=True)
        dSpace=np.stack([(core.physical(ws[-1],core.normalize(terminal+h*fr[:,:,k]))[1]
                          -core.physical(ws[-1],core.normalize(terminal-h*fr[:,:,k]))[1])/(2*h)
                         for k in (0,1)],axis=-1)
        trans=dSpace@np.linalg.solve(J.transpose(0,2,1)@J,J.transpose(0,2,1))
        dMap=-trans@dz.transpose(1,2,0)
        for j,sign in enumerate((1,-1)):
            grad0=core.smooth_motion(Y,X,weights[j],sign)[1]
            grad1=core.smooth_motion(X,Y,weights[j],sign)[1]
            A=np.zeros(nx)
            A[:cuts[1]]=np.einsum('ni,nik->k',grad0,dX)
            A[cuts[1]:cuts[2]]=np.einsum('ni,nik->k',grad1,dY)
            A[nP:nP+16]=np.einsum('ni,nik->k',grad1,dMap)
            A[nD]=-.3
            if fresh_contacts:A[markslack]=1
            add(-A,amp[j]-.3*diam-cfg['motion_slack'])
        bounds=([(-cfg['shape_step'],cfg['shape_step'])]*nP
                +[(-cfg['chart_step'],cfg['chart_step'])]*64
                +[(-.1,.1)]*(len(beta)+10)+[(None,None),(0,None)])
        objective=np.zeros(nx);objective[slack]=1
        if global_update:
            objective[geomslack]=cfg['geometry_weight'];bounds.append((0,None))
        if fresh_contacts:objective[markslack]=cfg['motion_weight'];bounds.append((0,None))
        res=linprog(objective,A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,bounds=bounds,method='highs')
        if not res.success:
            print('FINITE MODEL STATUS',res.status,res.message,flush=True)
            break
        accepted=False;retested=False
        for rate in .5**np.arange(10):
            move=rate*res.x;newP=P.copy()
            for j,k in enumerate(counts):
                newP[j,1:1+k]+=move[cuts[j]:cuts[j+1]]
            newC=C+move[nP:nC].reshape(4,16)
            av,bv=(global_layer.bounds(newC) if global_update else post_bounds(newC))
            if not global_update and bv*np.sqrt(1+av*av)>.92:continue
            newB=beta+move[nC:nRef-10];newQ=anis+move[nRef-10:nRef]
            try:trial=scores(newP,newC,newB,newQ,False)
            except (ArithmeticError,np.linalg.LinAlgError):continue
            tries.append([step,rate,*trial[:4],*trial[4],av,bv])
            accept=(trial[0]<price-1e-6 and trial[2]<=viol+2e-6
                    and min(trial[4])>.3*trial[3]+.1*cfg['motion_slack'])
            if fresh_contacts:
                deficit=lambda x:max(0.,.3*x[3]+cfg['motion_slack']-min(x[4]))
                if trial[0]>=price+max(.025,cfg['motion_weight']*.0005) and rate<.125:continue
                # Enrich the diameter contacts, local focal minima, and both signed weight banks
                # on the proposed true world before pricing it for acceptance.
                try:
                    trial=scores(newP,newC,newB,newQ,True)
                    base_price=scores(P,C,beta,anis,False)
                except (ArithmeticError,np.linalg.LinAlgError):continue
                retested=True
                oracle_trials.append([step,rate,base_price[0],trial[0],base_price[2],trial[2],
                                      base_price[3],trial[3],min(base_price[4]),min(trial[4])])
                accept=(trial[0]<base_price[0]-1e-6 and trial[2]<=base_price[2]+2e-6
                        and deficit(trial)<=deficit(base_price)+2e-6)
            if accept:
                P,C,beta,anis=newP,newC,newB,newQ
                terminal=trial[5];accepted=True
                break
        if not accepted and fresh_contacts and retested and refreshes<2:
            refreshes+=1
            print('REASSEMBLE AT THE SAME WORLD WITH EXCHANGED CANDIDATE CONTACTS',step,flush=True)
            continue
        if not accepted:
            print('NO ACCEPTED JOINT MODEL TRIAL',step,flush=True)
            break
    final=audit(P,C,beta,anis)
    print('FINAL INDEPENDENT LOG STRAIN',final[:,1].min(),final[:,2].max(),flush=True)
    rf=free.first.last.RawGeometry(axes,geomr)
    radius=[]
    for t in np.linspace(0,1,cfg['audit_times']):
        radius.append([t,float(np.min(rf.budget(section(physical_clock(t)@P))))])
    print('ACTUAL NORMAL RADIUS ON THE INDEPENDENT SPACETIME GRID',min(radius,key=lambda row:row[1]),flush=True)
    np.savez_compressed(out/'independent-normal-radius-by-clock.npz',table=radius)
    save(final)


if __name__ == '__main__':
    main()

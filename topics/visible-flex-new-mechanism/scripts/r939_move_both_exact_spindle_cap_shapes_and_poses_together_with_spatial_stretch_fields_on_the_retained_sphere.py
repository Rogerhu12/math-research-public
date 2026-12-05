"""Move two spherical-metric caps and true Cartesian stretch fields against a moving induced midpoint."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r939_form_all_five_integrable_strain_components_and_separate_extremal_bands_on_the_explicit_spindle_sphere as five

prev = five.prior
base = prev.shape.base
multiply = prev.shape.multiply


def transpose(x):
    return x.swapaxes(-1, -2)


def tangent(j):
    return j[1:3].transpose(1, 2, 0)


def radial(w, ws, wss, j):
    return base.cap.radial_product(w, ws, wss, j[:, :, None, :])[:, :, 0]


def gates(X, s, lo, hi):
    theta = (X.pole - abs(s)) / X.S
    value, slope, accel = base.gate((theta - lo) / (hi - lo))
    fac = -np.sign(s) / (X.S * (hi - lo))
    return value, slope * fac, accel * fac**2


def cap(X, p, t, theta, u, dh=0.):
    h, k, yaw = p.params(t)
    rot = Rotation.from_quat(base.unit(p.quats(t))).as_matrix() @ base.rz(k + yaw)
    c = base.cap.spindle_six(X.S, float(h + dh), theta, p.side * u - k) @ rot.T
    c[0] += p.C(t)
    c[1:3] *= p.side
    return c


def extend(X, j, s, u, t, cut):
    y = j.copy()
    if cut is None:
        return y
    a, b = cut
    theta = (X.pole - abs(s)) / X.S
    for p in X.polar:
        i = np.flatnonzero((p.side * s >= 0) & (theta < b))
        if len(i):
            c = cap(X, p, t, theta[i], u[i])
            y[:, i] = c + radial(*gates(X, s[i], a, b), j[:, i] - c)
    return y


def local_field(X, j, t, s, anchor):
    ct, cx, cy, cz, vx, vy, vz, radius = anchor
    axis = np.array([vx, vy, vz])
    q = j.copy()
    q[0] -= [cx, cy, cz]
    dot = np.einsum('knd,d->kn', q, axis)
    ss = sum(multiply(q[:, :, k], q[:, :, k]) for k in range(3))
    f = -ss / radius**2
    f[0] += 1
    u = np.maximum(f[0], 0.)
    v, a, b, aa, ab, bb = f
    p = np.stack((u**4, 4*u**3*a, 4*u**3*b,
                  12*u**2*a*a+4*u**3*aa, 12*u**2*a*b+4*u**3*ab, 12*u**2*b*b+4*u**3*bb))
    z = multiply(dot, p)[:, :, None] * axis
    time_weight = max(0., 1-((t-ct)/.43)**2)**4
    return time_weight * radial(*gates(X, s, 1.19, 1.72), z)


def deformation(X, J, s, u, t, anchors, x, cut, columns=False):
    # All local Cartesian fields use the extended parent as their common input.
    # The two caps have disjoint support. The rotations pivot about the actual pole.
    y = extend(X, J, s, u, t, cut)
    result = y.copy()
    T = np.array([(1-t)**2, 2*t*(1-t), t*t])
    theta = (X.pole - abs(s)) / X.S
    jets = []
    for k, p in enumerate(X.polar):
        block = (x[12*k:12*(k+1)].reshape(3, 4) * T[:, None]).sum(axis=0)
        i = np.flatnonzero((p.side*s >= 0) & (theta < 2.75))
        ih = np.flatnonzero((p.side*s >= 0) & (theta < 1.16))
        if not len(i):
            if columns: jets.extend([np.zeros_like(y) for _ in range(12)])
            continue
        allj = []
        wg = gates(X, s[i], 1.25, 2.75)
        wrot = (1-wg[0], -wg[1], -wg[2])
        wh = gates(X, s[ih], X.inner if cut is None else cut[0], 1.16)
        wh = (1-wh[0], -wh[1], -wh[2])
        ycap = y[:, i].copy()
        at = np.searchsorted(i, ih)
        if columns:
            z = ycap.copy()
            z[0] -= p.C(t)
            for axis in np.eye(3):
                a = np.zeros_like(y)
                a[:, i] = radial(*wrot, np.cross(axis, z))
                allj.append(a)
            a = np.zeros_like(y)
            if len(ih):
                hp = cap(X, p, t, theta[ih], u[ih], 2**-15)
                hm = cap(X, p, t, theta[ih], u[ih], -2**-15)
                a[:, ih] = radial(*wh, (hp-hm) * 2**14)
            allj.append(a)
            jets.extend([tt*v for tt in T for v in allj])
        else:
            if len(ih) and block[3] != 0.:
                along = cap(X, p, t, theta[ih], u[ih], block[3])-cap(X, p, t, theta[ih], u[ih])
                ycap[:, at] += radial(*wh, along)
            z = ycap.copy()
            z[0] -= p.C(t)
            rot = Rotation.from_rotvec(block[:3]).as_matrix()
            result[:, i] = ycap + radial(*wrot, z @ (rot-np.eye(3)).T)
    for k, anchor in enumerate(anchors):
        dz = local_field(X, y, t, s, anchor)
        if columns:
            jets.append(dz)
        else:
            result += x[24+k]*dz
    return np.stack(jets) if columns else result


def metric_info(j, g):
    p = tangent(j)
    inv = np.linalg.inv(np.linalg.cholesky(g))
    a = p @ transpose(inv)
    val, vec = np.linalg.eigh(transpose(a) @ a)
    return val, transpose(inv) @ vec


def metric(j):
    p = tangent(j)
    return transpose(p) @ p


def select_anchors(X, z, count):
    s,u,times = z['s'], z['u'], z['times']
    points = []
    for it,t in enumerate(times):
        j=z['world'][it]
        val,vec=metric_info(j, z['reference'])
        for e in (0,1):
            err=abs(val[:,e]-1)
            for k in np.argsort(err)[-24:]:
                d=tangent(j)[k] @ vec[k,:,e]
                points.append((float(err[k]), t, j[0,k], d/np.linalg.norm(d), s[k], u[k], float(val[k,e])))
    points.sort(key=lambda p:-p[0])
    anchors=[];records=[]
    for err,t,p,d,s,u,v in points:
        if (X.pole-abs(s))/X.S < 1.22:
            continue
        if any(abs(t-row[0])<.29 and np.linalg.norm(p-row[1:4])<.79 for row in anchors):
            continue
        anchors.append([t,*p,*d,1.48])
        records.append([err,t,s,u,v,*p])
        if len(anchors)==count:break
    return np.array(anchors).reshape(-1,8),records


def worst(X, z, J, G):
    records=[]
    for i,t in enumerate(z['times']):
        vals,_=metric_info(J[i],G)
        k,p=np.unravel_index(np.argmax(abs(vals-1)),vals.shape)
        s,u=z['s'][k],z['u'][k]
        records.append([float(abs(vals[k,p]-1)),float(t),float(s),float(u),float((X.pole-abs(s))/X.S),float(vals[k,p])])
    return sorted(records,reverse=True)[:6]


def designs(X,z,cuts,cap_limit):
    rec=[]
    # Compare entire physical fields and the corresponding single induced midpoint.
    for cut in cuts:
        ids=sorted(set([0,len(z['times'])//4,len(z['times'])//2,3*len(z['times'])//4,len(z['times'])-1]))
        mid=len(z['times'])//2
        g=metric(extend(X,z['world'][mid],z['s'],z['u'],.5,cut))
        peak=0.;curv=0.
        for it in ids:
            j=extend(X,z['world'][it],z['s'],z['u'],z['times'][it],cut)
            peak=max(peak,float(abs(metric_info(j,g)[0]-1).max()))
            curv=max(curv,float(abs(prev.shape.principal(j)[0]).max()))
        rec.append(dict(cut=cut,metric=peak,bending=curv))
    candidates=[r for r in rec if r['bending']<cap_limit and r['cut'] is not None]
    return rec,min(candidates,key=lambda r:r['metric'])['cut'] if candidates else None

def assemble(X, zz, anchors, cut, nv, cfg):
    constraints=[]; rhs=[];normal=np.zeros((nv,nv)); linear=np.zeros(nv)
    zero=np.zeros(nv)
    cap_limit=cfg['curvature_design']
    for z in zz:
        tm=z['times'];mid=int(np.flatnonzero(tm==.5)[0]);s=z['s'];u=z['u']
        jm=extend(X,z['world'][mid],s,u,.5,cut);g=metric(jm)
        for it in sorted(set([*range(0,len(tm),3),mid,len(tm)-1])):
            if it==mid:continue
            t=float(tm[it]);j=extend(X,z['world'][it],s,u,t,cut)
            val,vec=metric_info(j,g);ks,kv,P,I,n=prev.shape.principal(j)
            ids=np.unique(np.r_[np.argsort(1-val[:,0])[-30:],np.argsort(val[:,1]-1)[-30:],
                                 np.argsort(-ks[:,0])[-12:],np.argsort(ks[:,1])[-12:],np.arange(3,len(s),max(1,len(s)//60))])
            dy=deformation(X,z['world'][it][:,ids],s[ids],u[ids],t,anchors,zero,cut,True)
            dm=deformation(X,z['world'][mid][:,ids],s[ids],u[ids],.5,anchors,zero,cut,True)
            for ind,sign in [(0,-1),(1,1)]:
                v=vec[ids,:,ind];L=val[ids,ind]
                pv=np.einsum('nci,ni->nc',P[ids],v);pm=np.einsum('nci,ni->nc',tangent(jm)[ids],v)
                Dv=np.einsum('kinj,ni->knj',dy[:,1:3],v)
                Dm=np.einsum('kinj,ni->knj',dm[:,1:3],v)
                deriv=2*(np.einsum('knj,nj->nk',Dv,pv)-L[:,None]*np.einsum('knj,nj->nk',Dm,pm))
                err=L-1
                normal+=deriv.T@deriv;linear+=deriv.T@err
                constraints.append(np.column_stack((sign*deriv,-np.ones(len(ids)))))
                rhs.append(-sign*err)
                sel=np.argsort(sign*ks[ids,ind])[-12:]
                si=ids[sel];v=kv[si,:,ind]
                b=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
                acc=np.einsum('inj,ni->nj',j[3:,si],b)
                gamma=np.linalg.solve(I[si],(transpose(P[si])@acc[:,:,None]))[:,:,0]
                pv=np.einsum('nci,ni->nc',P[si],v)
                Dv=np.einsum('kinj,ni->knj',dy[:,1:3,sel],v)
                cov=np.einsum('kinj,ni->knj',dy[:,3:,sel],b)-np.einsum('kinj,ni->knj',dy[:,1:3,sel],gamma)
                dr=np.einsum('knj,nj->nk',cov,n[si])-2*ks[si,ind,None]*np.einsum('knj,nj->nk',Dv,pv)
                constraints.append(np.column_stack((sign*dr,np.zeros(len(si)))))
                rhs.append(cap_limit-sign*ks[si,ind])
    bounds=np.r_[np.tile(np.r_[[.004]*3,.002,[.048]*3,.047,[.055]*3,.04],2),np.full(nv-24,.072)]
    A=np.concatenate(constraints);b=np.concatenate(rhs)
    res=linprog(np.r_[np.zeros(nv),1.],A_ub=A,b_ub=b,bounds=[(-v,v) for v in bounds]+[(0,None)],method='highs')
    scale=np.maximum(np.diag(normal).sum()/nv*.0006,1e-5)
    least=np.linalg.solve(normal+np.diag(scale/(bounds*bounds)), -linear)
    least/=max(1.,np.max(abs(least)/bounds))
    directions={'regularized':least}
    if res.success:
        directions['peak']=res.x[:-1]
        directions['mixed']=(least+res.x[:-1])/2
    return directions,dict(rows=len(A),variables=nv,solver=res.message,
                           linear_peak=float(res.fun) if res.success else None,normal_rank=int(np.linalg.matrix_rank(normal)))


def finite(X,z,anchors,x,cut,indices,keep,r):
    values=[];allj=[]
    times=z['times'];s=z['s'];u=z['u'];mid=int(np.flatnonzero(times==.5)[0])
    g=metric(deformation(X,z['world'][mid],s,u,.5,anchors,x,cut))
    for it in indices:
        t=float(times[it]);j=deformation(X,z['world'][it],s,u,t,anchors,x,cut)
        vals,_=metric_info(j,g)
        k=float(abs(prev.shape.principal(j)[0]).max())
        # The cap's pole and its outward normal follow the same true rigid rotation.
        pn=z['pole_normals'][it].copy()
        T=np.array([(1-t)**2,2*t*(1-t),t*t])
        for index,pol in enumerate(X.polar):
            mate=0 if pol.side==-1 else 1
            omega=T@x[12*index:12*(index+1)].reshape(3,4)[:,:3]
            pn[mate]=Rotation.from_rotvec(omega).apply(pn[mate])
        gap=prev.prev.pair_gap(j,z['poles'][it],pn,r)
        values.append([float(abs(vals-1).max()),k,gap])
        if keep:allj.append((j,pn))
    if keep:
        fields=dict(z,world=np.stack([w[0] for w in allj]),pole_normals=np.stack([w[1] for w in allj]),reference=g)
        return np.max(values,axis=0).tolist(),fields
    return np.max(values,axis=0).tolist(),None


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    prev.mod.native.fit.f.wide.setup(.048)
    X=base.Movie.load('input/movie-0.npz')
    zz=[prev.loadz(f'retained/final-six-{i}.npz') for i in range(4)]
    records=dict(parent=cfg['source_run'],original_peaks=[],families=[])
    def save():
        (out/'summary.json').write_text(json.dumps(records,indent=2,default=lambda a:a.item())+'\n')
    for z in zz:records['original_peaks'].append(worst(X,z,z['world'],z['reference']))
    anchors,rec=select_anchors(X,zz[0],cfg['centers'])
    records['centers']=rec
    np.savez_compressed(out/'true-world-anchors.npz',anchors=anchors)
    save();print('CAP_PARENT_LOCATIONS',json.dumps(records['original_peaks']),flush=True)
    audit,other=designs(X,zz[0],cfg['cuts'],cfg['curvature_design'])
    records['new_cap_extent_trials']=audit
    print('CAP_EXTENT',json.dumps(audit),flush=True);save()
    nv=24+len(anchors)
    for f,cut in enumerate([None]+([other] if other else [])):
        directions,rec=assemble(X,zz[:2],anchors,cut,nv,cfg)
        entry=dict(cut=cut,assembly=rec,tests=[],accepted=None)
        records['families'].append(entry);save()
        idx=[np.unique(np.r_[np.arange(0,len(z['times']),4),len(z['times'])-1]) for z in zz[:2]]
        parent=[finite(X,z,anchors,np.zeros(nv),cut,ii,False,cfg['target_reach'])[0] for z,ii in zip(zz[:2],idx)]
        best=max(row[0] for row in parent);winner=np.zeros(nv);entry['parent']=parent
        for name,d in directions.items():
            np.savez_compressed(out/f'family-{f}-{name}-direction.npz',coefficients=d)
            for amp in [1.,.48,.2,.07]:
                x=amp*d
                values=[finite(X,z,anchors,x,cut,ii,False,cfg['target_reach'])[0] for z,ii in zip(zz[:2],idx)]
                e,k,gap=np.max(values,axis=0)
                entry['tests'].append(dict(direction=name,amplitude=amp,fields=values))
                if e < best-1e-8 and k < cfg['curvature_gate'] and gap<2e-8:
                    best=e;winner=x.copy();entry['accepted']=[name,amp]
                save()
        np.savez_compressed(out/f'family-{f}-controls.npz',anchors=anchors,coefficients=winner,cut=np.array(cut or []))
        entry['complete']=[]
        for i,z in enumerate(zz):
            value,fields=finite(X,z,anchors,winner,cut,range(len(z['times'])),True,cfg['target_reach'])
            block=prev.prev.field.Block(fields,cfg,1)
            report=block.evaluate((fields['world'],fields['poles'],fields['pole_normals']),.5)
            data=dict(summary=value,physical=report,locations=worst(X,fields,fields['world'],fields['reference']))
            entry['complete'].append(data)
            np.savez_compressed(out/f'family-{f}-six-{i}.npz',**fields)
            save();print('CAP_MOVED_COMPLETE',f,i,json.dumps(data),flush=True)

if __name__=='__main__':
    main()

"""Independent geometry of one attained fiber world, with recoverable material-time sections."""
import hashlib
import json
import os
from pathlib import Path

import numpy as np

from r940_move_the_shared_initial_metric_and_true_moving_caps_by_horizontal_contractions_toward_multiple_actual_reflected_vertical_fibers import (
    FiberAudit, FiberRoutes, FiberWorld, ReturnedPaths, TIMES, WaistContacts,
    at, bank, boundary_path_envelope, tensor)


def write_json(path, value):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value))
    tmp.replace(path)


def release(world):
    world.cache.clear()
    world.parent.cache.clear()
    world.parent.base.cache.clear()
    world.parent.base.shared_height_reference.clear()


def grid_jets(world, t, xy):
    jets=[]
    inverse=[]
    for start in range(0,len(xy),864):
        tile=xy[start:start+864]
        q=world.point(t,tile[:,0],tile[:,1])
        jets.append(q.z)
        inverse.append(q.inv)
        release(world)
    return np.concatenate(jets),np.concatenate(inverse)


def measure_section(world, polar, xy, extra, t):
    z,iv=grid_jets(world,t,xy)
    G,_,normal,curvature,_=tensor(z)
    spec=np.linalg.eigvalsh(iv@G@iv.swapaxes(-1,-2))
    strain=abs(spec-1.).max(axis=1)
    focal=bank.RNEW*abs(curvature).max(axis=1)
    gi,ki=np.argmax(strain),np.argmax(focal)
    pg,pk=polar.polar(t)
    row=dict(t=t,gram=max(float(strain[gi]),pg),focus=max(float(focal[ki]),pk),
             gram_site=xy[gi].tolist() if strain[gi]>=pg else [1.,0.],
             focal_site=xy[ki].tolist() if focal[ki]>=pk else [1.,0.],
             mirror=float(np.min(z[:,0,2]-bank.RNEW*abs(normal[:,2]))),
             actual_new_pole=[pg,pk])
    # This signed-contact routine processes each input independently. The global
    # reduction includes time zero as its own complete section.
    contacts=bank.price(np.stack((z,z)),bank.RNEW,True)[0]['held_ordinary_and_opposite']
    row.update(ordinary=max(q[0] for q in contacts),opposite=min(q[1] for q in contacts))
    # Retain the old seed and independently refine it in every time section.
    marks=set(extra)
    marks.update([tuple(xy[gi]),tuple(xy[ki])])
    seed=xy[ki].copy()
    directions=np.array([(i,j) for i in (-1,0,1) for j in (-1,0,1)])
    for level in range(3):
        q=seed+directions*np.array([.0041,.0023])*.53**level
        q[:,0]=np.clip(q[:,0],.0001,.9999994);q[:,1]%=1.
        p=world.point(t,*q.T)
        seed=q[np.abs(tensor(p.z)[3]).max(axis=1).argmax()]
    marks.add(tuple(seed))
    y,v=np.meshgrid(np.unique(np.r_[.0005,.007,.017,.053,.119,.179,.31,.47,.699,.89,.979,.997,(np.arange(64)+.39)/64]),
                    (np.arange(193)+.273)/193,indexing='ij')
    mat=np.vstack((np.c_[y.ravel(),v.ravel()],np.asarray(sorted(marks)).reshape(-1,2)))
    fitter=WaistContacts(world,t,[],world.sigma,387,tensor,bank.RNEW)
    highest=-np.inf;worst=None;hot=[]
    for start in range(0,len(mat),578):
        tile=mat[start:start+578];p=world.point(t,*tile.T)
        hi,lo,*_=fitter.price(p.z,np.zeros((*p.z.shape,0)))
        ix=np.unravel_index(np.argmax(hi),hi.shape)
        if hi[ix]>highest:
            highest=float(hi[ix]);worst=[t,(-1,1)[ix[0]],tile[ix[1]].tolist(),highest,float(lo[ix])]
        peaks=hi.max(axis=0)
        hot.extend((float(peaks[i]),tuple(tile[i])) for i in np.argsort(peaks)[-3:])
        release(world)
    marks.update(x[1] for x in sorted(hot,reverse=True)[:3])
    sites=np.array(sorted(marks)).reshape(-1,2)
    spot=world.point(t,*sites.T).values(np.zeros((bank.M,3)))
    return dict(section=row,spot=spot,cylinder=worst,material=sites.tolist())


def checkpoint_fiber(parent,field,coef,rim,table,world_coef,kept,record,aux,out,data,save):
    world=FiberWorld(parent,field,coef)
    sample=np.array([[.07,.309],[.271,.473],[.386,.921],[.632,.173],[.904,.633]])
    for time in (0.,.513,1.):
        old,base,db,dz=world.pair(time,*sample.T)
        old.z=old.z+np.einsum('nijk,k->nij',dz,at(time,coef))
        T=base+np.einsum('nijk,k->nij',db,coef[0])
        q=world.point(time,*sample.T)
        if np.max(abs(old.z-q.z))>2.e-11 or np.max(abs(q.inv@(T@T.swapaxes(-1,-2))@q.inv.swapaxes(-1,-2)-np.eye(2)))>4.e-10:
            raise ArithmeticError('the streamed material frame differs from the retained coefficient evaluation')
    tag=hashlib.sha256(json.dumps([record[k] for k in ('coef','world_coefficients','angular_controls','initial_height_controls','anchor_points','collar_height')],separators=(',',':')).encode()).hexdigest()
    times=sorted(set(map(float,np.r_[TIMES,np.linspace(0.,1.,35),table['time']])))
    ordered=[times[0],times[-1],*times[1:-1]]
    selection=os.environ.get('FIFTH_CAP_PHASE_BLOCK','all')
    if selection not in ('all','finish','0','1','2','3','4','5','6','7'):
        raise ValueError('invalid physical time block')
    block_id=selection if selection!='finish' else 'all'
    name='fifth-sphere-held-fiber-independent-time-block-'
    existing={}
    for folder in (aux,out):
        for path in sorted(Path(folder).rglob(name+'*.json')):
            obj=json.loads(path.read_text())
            if obj.get('world')!=tag or obj.get('times')!=ordered:
                raise ValueError('incompatible independent material time block')
            for key,row in obj['rows'].items():
                if key in existing and existing[key]!=row:
                    raise ValueError('disagreeing results for the same physical time')
                existing[key]=row
    own={}
    if selection!='finish':
        polar=FiberAudit(world,64,193,.363)
        xy=np.c_[polar.g.y,polar.g.v]
        indices=[i for i,t in enumerate(ordered) if (selection=='all' or i%8==int(selection)) and str(t) not in existing]
        for i in indices:
            t=ordered[i]
            row=measure_section(world,polar,xy,kept.get(t,set()),t)
            own[str(t)]=row;existing[str(t)]=row
            write_json(out/(name+block_id+'.json'),dict(world=tag,times=ordered,rows=own))
            print('HELD FIBER TRUE PHYSICAL TIME',t,row['section']['gram'],row['section']['focus'],row['section']['ordinary'],row['cylinder'][3],flush=True)
        if selection!='all':
            all_owned={str(t):existing[str(t)] for i,t in enumerate(ordered) if i%8==int(selection)}
            write_json(out/(name+block_id+'.json'),dict(world=tag,times=ordered,rows=all_owned))
            return None
    if set(existing)!=set(map(str,ordered)):
        raise ValueError('the independently sampled time set is incomplete')
    rows=[existing[str(t)]['section'] for t in sorted(times)]
    spots=[existing[str(t)]['spot'] for t in sorted(times)]
    for t in sorted(times):
        kept.setdefault(t,set()).update(map(tuple,existing[str(t)]['material']))
    for t,sites in kept.items():
        if t not in times:
            pts=np.asarray(sorted(sites)).reshape(-1,2)
            spots.append(world.point(t,*pts.T).values(np.zeros((bank.M,3))))
            release(world)
    highest=max((existing[str(t)]['cylinder'] for t in times),key=lambda x:x[3])
    g=max(p['gram'] for p in rows+spots);k=max(p['focus'] for p in rows+spots)
    contact=max(0.,highest[3],-min(p['mirror'] for p in rows),max(p['ordinary'] for p in rows)-1.,
                1.-min(p['opposite'] for p in rows))
    print('COMPLETE HELD FIBER SPATIAL AND FOCAL ROWS',len(rows),g,k,contact,flush=True)
    parent.returned_paths=ReturnedPaths(parent,field,aux)
    route=FiberRoutes(parent,field,data,18);graph=route.graph(world,data)
    energy=bank.MatrixEnergy(world,27,71);pol=np.unique(np.r_[TIMES,np.linspace(0.,1.,9)])
    zero=np.zeros_like(world_coef)
    edges=[graph.price(float(t),at(float(t),zero)) for t in pol]
    beta=max(0.,max(x['upper'] for x in edges)-1.,1.-min(x['lower'] for x in edges))
    em=[float(bank.mag(energy.at(float(t),at(float(t),zero),False))) for t in pol]
    val=dict(rows=rows,spots=spots,gram=g,focus=k,contact=contact,all_cylinder=highest,
             worst_focal=max(rows+spots,key=lambda x:x['focus']),network=edges,network_peak=beta,
             energy_frobenius=em,energy_peak=max(em),
             score=g+3*max(0.,k-.993)+1.5*contact+2.4*beta+.65*max(em))
    route.returned_paths.record(val,coef[0])
    record.update(independent=val,diameter_certificate=field.proof(coef),all_waist_paths=boundary_path_envelope(graph,rim,world))
    save()
    print('INDEPENDENT ACTUAL INDUCED INITIAL METRIC WITH A CONVEX HULL DIAMETER BOUND',len(record['steps']),g,k,contact,val['network_peak'],val['energy_peak'],flush=True)
    return record

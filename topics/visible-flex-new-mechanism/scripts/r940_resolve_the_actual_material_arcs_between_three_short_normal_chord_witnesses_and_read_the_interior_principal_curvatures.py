"""Resolve between-sample normal curvature on three measured material arcs of the full physical spindle."""
from pathlib import Path
import json, math, sys, time
import numpy as np
import r940_recover_the_whole_positive_speed_spindle_with_two_area_constrained_spline_speeds_at_the_corrected_middle_material_times as saved


def read(movie, t, coordinates):
    F=movie.eval(t,coordinates[:,0],coordinates[:,1]%(2*np.pi),True)
    return saved.initial.axial.parent.pack(F),F


def locate(movie,t,targets,guesses):
    coordinates=np.array(guesses,float,copy=True)
    for k in range(18):
        W,F=read(movie,t,coordinates)
        residual=targets-W[0]
        errors=np.linalg.norm(residual,axis=1)
        if errors.max()<4e-12:
            return coordinates,k,float(errors.max())
        T=W[1:3].transpose(1,0,2)
        delta=np.linalg.solve(T@T.transpose(0,2,1),(T@residual[...,None]))[...,0]
        # Retain the original connected lift of the two marked material coordinates.
        limiter=np.maximum(1.,np.maximum(abs(delta[:,0])/.10,abs(delta[:,1])/.8))
        coordinates+=delta/limiter[:,None]
        coordinates[:,0]=np.clip(coordinates[:,0],0,1)
    raise ArithmeticError(("Failed to identify both measured physical endpoints",errors,coordinates))


def arc(movie,t,q,sign,witness,idx,out,tag,validate):
    diff=q[1]-q[0]
    diff[1]=(diff[1]+np.pi)%(2*np.pi)-np.pi
    gauss,weights=np.polynomial.legendre.leggauss(16)
    halves=[4,12,28]
    all_q=[]; indexes=[]; ws=[]
    for n in halves:
        v=(np.arange(n)[:,None]+(gauss[None,:]+1)/2)/n
        start=len(all_q)
        all_q.extend(v.ravel());indexes.append(slice(start,len(all_q)))
        ws.append(np.tile(weights/(2*n),n))
    start=len(all_q);all_q.extend(np.linspace(0,1,257))
    v=np.asarray(all_q);coords=q[:1]+v[:,None]*diff
    W,F=read(movie,t,coords)
    N=F['N']; x0=W[0,start];x1=W[0,-1];D=x1-x0;d=np.linalg.norm(D)
    flip=np.array([1.,1.,-1.]) if witness['source']['address'][2] else np.ones(3)
    orientation=1 if np.dot(N[start],np.asarray(witness['N'])*flip)>0 else -1
    N=N*orientation
    II=F['II']*orientation
    K=np.sort(F['K']*orientation,axis=1)
    T=diff[0]*W[1]+diff[1]*W[2]
    acc=diff[0]**2*W[3]+2*diff[0]*diff[1]*W[4]+diff[1]**2*W[5]
    speed=np.linalg.norm(T,axis=1)
    normal_k=-sign*np.einsum('i,nij,j->n',diff,II,diff)/speed**2
    if np.max(abs(np.einsum('ni,ni->n',acc,N)*sign/speed**2-normal_k))>1e-9:
        raise ArithmeticError("Directional curvature and the actual second fundamental form disagree")
    value=2*sign*(N[start]@D)/d**2
    linear=2*sign*(N[start]@T[start])/d**2
    integral=[float(linear+2*sign*np.sum(w*(1-v[sel])*(acc[sel]@N[start]))/d**2) for sel,w in zip(indexes,ws)]
    if validate and abs(value-witness['signed'])>4e-7:
        raise ArithmeticError(("Endpoint identification failed",value,witness['signed']))
    peak=int(np.argmax(abs(K).max(axis=1)));npk=int(np.argmax(normal_k))
    np.savez_compressed(out/('signed-arc-%s-%s.npz'%(idx,tag)),coordinate=coords,v=v,W=W,N=N,K=K,II=II,G=F['G'] if 'G' in F else F['I'],signed_direction=normal_k)
    return dict(label=tag,source=coords[start].tolist(),target=coords[-1].tolist(),signed_chord=float(value),length=float(d),signed_second_derivative_integrals=integral,
                linear_term=float(linear),curvature_range=[float(K.min()),float(K.max())],
                abs_peak=dict(material=coords[peak].tolist(),W=W[0,peak].tolist(),eigenvalues=K[peak].tolist(),v=float(v[peak])),
                direction_peak=dict(material=coords[npk].tolist(),value=float(normal_k[npk]),v=float(v[npk])),
                evaluations=len(v))


def main(cfg,src,out):
    t0=time.perf_counter();parent=json.loads((Path(__file__).resolve().parents[1]/cfg['parent_path']).read_bytes())
    movie=saved.Movie(parent,src)
    rows=json.loads((src/'all-true-signed-chord-endpoints-and-directional-curvatures.json').read_text())
    answer=[]
    for row in rows:
        j=row['index'];t=movie.ts[j]
        case=max((s for s in row['details'] if s['bucket']!='far'),key=lambda s:s['signed'])
        flip=np.array([1,1,-1.]) if case['source']['address'][2] else np.ones(3)
        if case['source']['address'][2]!=case['target']['address'][2]:
            raise ValueError("A reflected cap boundary crosses the chosen local arc")
        targets=np.array([case['P'],case['Q']])*flip
        labels=[case[k]['address'][3:] for k in ('source','target')]
        base=movie.parent if j==8 else movie
        q,iters,err=locate(base,t,targets,labels)
        record=dict(index=j,inverse_iterations=iters,inverse_residual=err,known_layout_labels=labels)
        record['measured']=arc(base,t,q,case['sign'],case,j,out,'measured',True)
        if j==8:
            record['post_area']=arc(movie,t,q,case['sign'],case,j,out,'post-area',False)
        answer.append(record);print('REGISTERED_TRUE_INTERIOR_ARC',json.dumps(record),flush=True)
    report=dict(seconds=time.perf_counter()-t0,arcs=answer)
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    # The full input had many sequential, independently hashed archives. Retain only
    # their extracted defining members in one portable artifact for subsequent new fields.
    definitions=out/'physical-definitions';definitions.mkdir()
    files=[]
    import hashlib,shutil
    for v in sorted(src.iterdir()):
        if v.name.startswith('all-true-signed-chord-endpoints-') or not v.is_file():continue
        shutil.copyfile(v,definitions/v.name)
        data=v.read_bytes();files.append(dict(name=v.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
    (out/'physical-definition-manifest.json').write_text(json.dumps(files,separators=(',',':')))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]),Path(sys.argv[3]))

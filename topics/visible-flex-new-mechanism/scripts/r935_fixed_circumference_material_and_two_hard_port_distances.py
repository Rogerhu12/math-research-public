"""Actual hard-port distances and endpoint turning budgets on the single frozen circumference material."""
import argparse,json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from r885_complete_named_scientific_operands import raw,sha,put
from r935_circumference_protected_reference_on_the_true_open_wings import fixed_pair
from r935_direct_public_search_on_the_shared_open_wings import PublicRun
from r935_area_on_the_shared_r937_open_wings import core_nodes


def radial(F,order,kvals):
    cuts=np.unique(np.r_[F.prepared().n.cuts,core_nodes(2)])
    z,w=leggauss(order);nodes=[];weights=[]
    for lo,hi in zip(cuts[:-1],cuts[1:],strict=True):
        nodes.extend((lo+hi)/2+(hi-lo)*z/2);weights.extend((hi-lo)*w/2)
    t=np.asarray(nodes);w=np.asarray(weights)
    # Keep fixed 96-angle physical jets while avoiding a single oversized raw tensor.
    blocks=[F.reference(t[i:i+32]) for i in range(0,len(t),32)]
    d,f,m=[np.concatenate([b[key] for b in blocks]) for key in ('material_radius','F','m')]
    result=[]
    for k in kvals:
        if abs(k)>=F.desc['minimum_radius']:raise ValueError('trial is not monotone on the proved whole interval')
        v=np.sqrt(d*d-k*k)
        result.append(dict(k=k,length=float(w@(m/v)),drift=float(w@(m*k/(d*d*v)-f/(d*d)))))
    return result


def hard(F,y,p,k):
    y=np.full(p.shape,y,float);q=F.orbit(y,p,0.)['six'];M=F.reference(np.array([y[0]]))
    d,f,m=[float(M[key][0]) for key in ('material_radius','F','m')]
    U=(q[:,1]-f/d**2*q[:,2])*(d/m);T=q[:,2]/d
    tangent=np.sqrt(1-(k/d)**2)*U+(k/d)*T
    return q[:,0],tangent,np.max(abs(np.linalg.norm(tangent,axis=1)-1.))


def compare(F,row,count,offset,tau,eta):
    k,L,b=row['k'],row['length'],row['drift'];p=2*np.pi*(np.arange(count)+offset)/count
    A,W,ea=hard(F,0.,p,k);B,V,eb=hard(F,1.,p+b,k)
    if max(ea,eb)>1e-7:raise ValueError('reconstructed hard tangent disagrees with the specified metric')
    diff=B-A;c=np.linalg.norm(diff,axis=1);j=int(np.argmax(c))
    unit=diff/np.maximum(c[:,None],1e-100)
    candidates=[unit,unit-.12*W,unit-.12*V,unit-.12*(W+V),
                np.broadcast_to([0.,0.,1.],unit.shape)]
    best=None
    for e in candidates:
        e=e/np.linalg.norm(e,axis=1)[:,None]
        a=np.arccos(np.clip(np.sum(W*e,axis=1),-1.,1.));b1=np.arccos(np.clip(np.sum(V*e,axis=1),-1.,1.))
        valid=tau*(a+b1)<=L
        h=np.sum(e*diff,axis=1)+tau*(a+b1-np.sin(a)-np.sin(b1))-L
        h=np.where(valid,h,-np.inf)
        jj=int(np.argmax(h))
        if np.isfinite(h[jj]) and (best is None or h[jj]>best['exact_excess']):
            best=dict(exact_excess=float(h[jj]),start_angle=float(p[jj]),end_angle=float(p[jj]+row['drift']),
                      P0=A[jj].tolist(),P1=B[jj].tolist(),T0=W[jj].tolist(),T1=V[jj].tolist(),
                      e=e[jj].tolist(),endpoint_angles=[float(a[jj]),float(b1[jj])])
    return dict(**row,angles=count,offset=offset,chord=float(c[j]),relative_lower_if_exact_numbers=float((c[j]/L)**2-1),
                tolerance_chord_excess=float(c[j]-np.sqrt(1.+eta)*L),material=[float(p[j]),float(p[j]+row['drift'])],
                P0=A[j].tolist(),P1=B[j].tolist(),hard_unit_debit=float(max(ea,eb)),exact_turning=best)


def run(cfg):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);W,F=fixed_pair(book,cfg)
    st=dict(frozen_sha256=sha(raw(F.desc)),readings=[],directed=False,strict_exclusion=False)
    for rad,ang,offset in cfg['checks']:
        r=radial(F,rad,cfg['k'])
        rec=[compare(F,x,ang,offset,cfg['minimum_reach'],cfg['eta']) for x in r]
        st['readings'].append(dict(radial_order=rad,witnesses=rec))
        put(out/'summary.json',st)
        z=max(rec,key=lambda x:x['tolerance_chord_excess'])
        v=max((x['exact_turning'] for x in rec if x['exact_turning']),key=lambda x:x['exact_excess'],default=None)
        print('hard-port',rad,ang,z,v,flush=True)
    st['exclusive_ns']=dict(book.work);put(out/'summary.json',st)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',required=True,type=Path)
    run(json.loads(p.parse_args().config.read_bytes()))

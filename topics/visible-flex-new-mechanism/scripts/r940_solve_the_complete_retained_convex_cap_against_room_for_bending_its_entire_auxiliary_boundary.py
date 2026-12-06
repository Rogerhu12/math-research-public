"""Reconstruct a fixed upper polyhedral metric using bent, convex auxiliary disks.

The entire original upper true material mesh is restored from an accepted
reconstruction. Every auxiliary rim edge has exactly the same length ds by
construction. Two symmetric pairs of physical rim heights vary independently
of the projected polygon shape and the upper hull interior. The embedded
sphere solver never receives coordinates as a metric substitute.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from math import comb
import argparse, itertools, json, subprocess, sys
import numpy as np
from scipy.spatial import ConvexHull
import r940_develop_a_flat_auxiliary_stadium_disk_with_a_quality_selected_convex_upper_mesh_and_scale_invariant_lengths as previous

def curved_disk(n,ds,base,amplitude,phase,height,ridge):
    N=64
    angles=np.linspace(0.,np.pi,32769)
    radius=base+(n*ds/(2*np.pi)-base)/(comb(N,N//2)/2**N)*np.cos(angles)**N
    lengths=np.r_[0.,np.cumsum((radius[1:]+radius[:-1])*np.pi/(2*(len(angles)-1)))]
    theta=np.interp((np.arange(n//2)+.5)*ds,lengths,angles)
    theta=np.r_[theta,theta+np.pi]
    alpha=amplitude*np.sin(4*np.pi*(np.arange(n)+.5)/n+phase)
    tang=np.c_[np.cos(alpha)*np.cos(theta),np.sin(alpha),np.cos(alpha)*np.sin(theta)]
    if np.max(np.abs(tang.sum(axis=0)))>1e-10:raise ValueError('nonclosed discrete polygon')
    rim=ds*np.vstack((np.zeros(3),np.cumsum(tang[:-1],axis=0)))
    rim-=rim.mean(axis=0)
    top=rim[:,1].max()+height
    points=rim.copy()
    if height>=0:
        # An axial pair allows unequal horizontal curvatures in the two
        # directions. A single central apex gives the ridge=0 comparison.
        if ridge==0:points=np.vstack((points,[[0,top,0]]))
        else:
            extent=max(abs(rim[:,0]))*ridge
            points=np.vstack((points,[[-extent,top,0],[extent,top,0]]))
    hull=ConvexHull(points)
    mask=hull.equations[:,1]>1e-10
    f=hull.simplices[mask].copy();normal=hull.equations[mask,:3]
    cr=np.cross(points[f[:,1]]-points[f[:,0]],points[f[:,2]]-points[f[:,0]])
    flip=(cr*normal).sum(axis=1)<0;f[flip]=f[flip][:,[0,2,1]]
    seen=np.unique(f)
    if len(seen)<n or not np.array_equal(seen[:n],np.arange(n)):raise ValueError('missing convex-rim vertex')
    remap=np.full(len(points),-1,int);remap[seen]=np.arange(len(seen))
    f=remap[f];points=points[seen]
    edge,ct=np.unique(np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1),return_counts=True,axis=0)
    bd={tuple(e) for e in edge[ct==1]}
    if bd!={tuple(sorted((j,(j+1)%n))) for j in range(n)}:raise ValueError('wrong open rim')
    return points,f[:,[0,2,1]]

def make_reference(inp,n):
    candidates=list(inp.rglob(f'original-hull-n{n}-*-s{n//4}-h0-source.npz'))
    if len(candidates)!=1:raise ValueError(('cannot find actual reference',n,candidates))
    with np.load(candidates[0]) as d:
        p=d['upper_xyz'];count=len(d['faces'])-(2*len(d['lower_xyz'])-n-2)
        return p,d['faces'][:count],d['reference_xyz'],d['upper_tags']

def metrics(f,points,idx,edges):
    for tri in f:
        for i,j in zip(tri,np.roll(tri,-1)):
            key=tuple(sorted((int(idx[i]),int(idx[j]))))
            target=float(np.linalg.norm(points[i]-points[j]))
            if key in edges and abs(edges[key]-target)>2e-10:raise ValueError('mismatched actual material lengths')
            edges[key]=target

def assemble(dst,ref,n,q,auxfaces,offset):
    p,f,orig,tags=ref;m=len(p)
    lower=np.arange(len(q))+m-n;lower[:n]=(np.arange(n)-offset)%n
    faces=np.vstack((f,lower[auxfaces]));edges={}
    directed={}
    for tri in faces:
        for i,j in zip(tri,np.roll(tri,-1)):
            key=tuple(sorted((int(i),int(j))))
            directed[key]=directed.get(key,0)+(1 if i<j else -1)
    if any(directed.values()):raise ValueError('inconsistent orientation across the actual seam')
    metrics(f,p,np.arange(m),edges);metrics(auxfaces,q,lower,edges)
    angles=np.full(m+len(q)-n,2*np.pi)
    for tri in faces:
        e=np.array([edges[tuple(sorted((int(i),int(j))))] for i,j in zip(np.roll(tri,-1),np.roll(tri,-2))],dtype=np.longdouble)
        t=e.sum()
        four_area=np.sqrt(t*(t-2*e).prod())
        if not np.isfinite(four_area) or four_area<=0:raise ValueError('degenerate source triangle')
        for j in range(3):angles[tri[j]]-=np.arctan2(four_area,e[(j+1)%3]**2+e[(j+2)%3]**2-e[j]**2)
    if min(angles)<-2e-11:raise ValueError(f'negative cone deficit {min(angles):.12g}')
    units=1/min(edges.values())
    with open(str(dst)+'.input','w') as fp:
        print(len(angles),len(faces),len(edges),file=fp);np.savetxt(fp,faces,fmt='%d')
        for (i,j),v in edges.items():print(i,j,format(v*units,'.17g'),file=fp)
    np.savez_compressed(str(dst)+'-source.npz',upper_xyz=p,reference_xyz=orig,upper_tags=tags,faces=faces,
        lower_xyz=q,lower_mapping=lower,physical_edges=np.array(tuple(edges)),physical_lengths=np.array(tuple(edges.values())),
        units=units,cone_defect=angles,rim=n,shift=offset)
    return units

def width(q):
    vec=[np.cross(q[j]-q[i],q[k]-q[i]) for i,j,k in itertools.combinations(range(4),3)]
    for j,k,l in [(1,2,3),(2,1,3),(3,1,2)]:vec.append(np.cross(q[j]-q[0],q[k]-q[l]))
    return min(np.ptp(q@(v/np.linalg.norm(v))) for v in vec if np.linalg.norm(v)>1e-14)

def run(ref,n,case,exe,out):
    tag,base,a,phi,h,ridge,shift=case
    dst=out/f'bent-auxiliary-n{n}-case{tag}'
    data=dict(n=n,tag=tag,base=base,amplitude=a,phase=phi,height=h,ridge=ridge,turn=shift)
    try:
        q,f=curved_disk(n,np.linalg.norm(ref[0][0]-ref[0][1]),base,a,phi,h,ridge)
        stage=assemble(dst,ref,n,q,f,int(round(n*shift)))
        pr=subprocess.run([exe,str(dst)+'.input',str(dst)],capture_output=True,text=True,timeout=120)
        if not Path(str(dst)+'.final-edges').exists():raise ValueError(('no reconstructed metric',(pr.stdout+pr.stderr)[-200:]))
        data.update(previous.audit(dst,n,stage))
        if data['max_support']>1e-5 or data['max_relative_edge_error']>1e-5:raise ValueError('failed metric or convexity')
        with np.load(str(dst)+'-world.npz') as z:four=z['xyz'][np.arange(4)*n//4]
        data['width']=width(four)
        data['merit']=max(6.655675-data['Dz'],data['Dx']-4.563,data['width']-.486)
        data['four_xyz']=four.tolist()
    except Exception as err:data['failure']=repr(err)
    return data

def main(args):
    args.out.mkdir(exist_ok=True,parents=True)
    cases=[]
    for base,a in itertools.product((.8,1.35,2.,2.6),(-.94,-.63,-.31,.31,.63,.94)):
        for h,ridge in [(-1.,0.),(.30,0.),(1.5,.55)]:
            cases.append((len(cases),base,a,0.,h,ridge,.25))
    # Off-axis bending supplies actual skew auxiliary frames.
    for a,phi in itertools.product((-.75,.75),(-.785398163397,.785398163397)):
        for shift in (.1875,.25):
            cases.append((len(cases),1.35,a,phi,.4,.55,shift))
    rows=[];selected=cases
    for n in (16,32,64):
        ref=make_reference(args.input,n)
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs=[pool.submit(run,ref,n,c,args.exe,args.out) for c in selected]
            these=[]
            for fut in as_completed(jobs):
                r=fut.result();rows.append(r);these.append(r)
                if 'merit' in r:
                    print('BENT_AUX',r['n'],r['tag'],r['Dz'],r['Dx'],r['width'],r['merit'],flush=True)
                (args.out/'bent-auxiliary-complete-caps.json').write_text(json.dumps(rows,indent=2))
        ok=sorted((r for r in these if 'merit' in r),key=lambda r:r['merit'])
        print('SUMMARY',n,len(ok),len(these),'best',ok[:1],flush=True)
        selected=[cases[r['tag']] for r in ok[:(8 if n==16 else 3)]]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--exe',required=True);main(p.parse_args())

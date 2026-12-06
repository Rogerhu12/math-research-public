"""Convex Alexandrov sphere with a flat polygonal auxiliary disk.

Only existing upper material vertices are used. The auxiliary disk has no
interior vertex with zero cone defect. Backend length units are rescaled so
the fixed 0.001 Newton radial-triangle guard is meaningful for the given mesh.
"""
import argparse, json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,Delaunay
from concurrent.futures import ThreadPoolExecutor,as_completed

def cap(old,n,tol):
    source=old['source_xyz']; ref=old['true_smooth_source_xyz']; tags=old['source_alpha_s']
    selected=list(range(n))+[int(np.argmax(source[:,1]))]
    for step in range(180):
        hull=ConvexHull(source[selected])
        env=np.max(source@hull.equations[:,:3].T+hull.equations[:,3],axis=1)
        gap=float(np.max(env))
        if gap<=tol:break
        j=int(np.argmax(env))
        if j in selected:raise ValueError('hull stalled')
        selected.append(j)
    pts=source[selected];f=hull.simplices[hull.equations[:,1]>-.9999999].copy()
    eq=hull.equations[hull.equations[:,1]>-.9999999,:3]
    cr=np.cross(pts[f[:,1]]-pts[f[:,0]],pts[f[:,2]]-pts[f[:,0]])
    flip=np.einsum('ij,ij->i',cr,eq)<0;f[flip]=f[flip][:,[0,2,1]]
    used=np.unique(f);assert np.array_equal(used[:n],np.arange(n))
    mp=np.full(len(pts),-1,int);mp[used]=np.arange(len(used));sel=np.asarray(selected)[used]
    return source[sel],mp[f],ref[sel],tags[sel],gap

def capsule_polygon(n,ds):
    from math import comb
    mean=n*ds/(2*np.pi);co=comb(256,128)/2**256
    amp=(mean-1.34)/co
    th=np.linspace(0.,np.pi,65537)
    rho=1.34+amp*np.cos(th)**256
    arc=np.r_[0.,np.cumsum((rho[:-1]+rho[1:])*np.pi/(2*(len(th)-1)))]
    ang=np.interp((np.arange(n//2)+.5)*ds,arc,th)
    half=ds*np.column_stack((np.cos(ang),np.sin(ang)))
    increments=np.vstack((half,-half))
    points=np.vstack((np.zeros(2),np.cumsum(increments[:-1],axis=0)))-np.sum(half,axis=0)/2
    return np.c_[points[:,0],np.zeros(n),points[:,1]]

def mesh_input(old,n,tol,turn,height,dst,profile):
    p,f,ref,tags,gap=cap(old,n,tol);m=len(p)
    # Positive orientation of the auxiliary top faces is reversed on gluing.
    # In XYZ coordinates positive Y means the XZ signed triangle area is negative.
    base=p[:n].copy() if profile=='original' else capsule_polygon(n,np.linalg.norm(p[1]-p[0]))
    poly=base[:,[0,2]]
    if height==0:
        nei=Delaunay(poly).simplices.copy()
        q=base.copy()
    else:
        q=np.vstack((base,np.array([[0.,height,0.]])))
        nei=np.stack((np.arange(n),(np.arange(n)+1)%n,np.full(n,n)),axis=1)
    cr=np.cross(q[nei[:,1]]-q[nei[:,0]],q[nei[:,2]]-q[nei[:,0]])
    if not np.all(cr[:,1]<0) and not np.all(cr[:,1]>0):raise ValueError('mixed planar orientation')
    if cr[0,1]>0:nei=nei[:,[0,2,1]]
    aux=np.arange(len(q))+m-n;aux[:n]=(np.arange(n)-turn)%n
    faces=np.vstack((f,aux[nei]));edges={}
    for ff,points,idx in [(f,p,np.arange(m)),(nei,q,aux)]:
        for tri in ff:
            for a,b in zip(tri,np.roll(tri,-1)):
                key=tuple(sorted((int(idx[a]),int(idx[b]))))
                length=float(np.linalg.norm(points[a]-points[b]))
                if key in edges and abs(edges[key]-length)>2e-11:raise ValueError('different shared seam edges')
                edges[key]=length
    nvert=m+len(q)-n
    defect=np.full(nvert,2*np.longdouble(str(np.pi)))
    minqual=1.e9;minslack=1.e9
    for t in faces:
        l=[np.longdouble(edges[tuple(sorted((int(a),int(b))))]) for a,b in zip(np.roll(t,-1),np.roll(t,-2))]
        area4=np.sqrt((sum(l))*(-l[0]+l[1]+l[2])*(l[0]-l[1]+l[2])*(l[0]+l[1]-l[2]))
        for i in range(3):
            a,b,c=l[i],l[(i+1)%3],l[(i+2)%3]
            defect[t[i]]-=np.arctan2(area4,b*b+c*c-a*a)
        minqual=min(minqual,float(area4/max(l)**2));minslack=min(minslack,float(sum(l)-2*max(l)))
    if defect.min()<-2e-11:raise ValueError(('nonconvex metric',defect.min()))
    scale=1/min(edges.values())
    with open(str(dst)+'.input','w') as stream:
        print(nvert,len(faces),len(edges),file=stream)
        np.savetxt(stream,faces,fmt='%d')
        for (i,j),L in edges.items():print(i,j,format(L*scale,'.17g'),file=stream)
    np.savez_compressed(str(dst)+'-source.npz',upper_xyz=p,reference_xyz=ref,upper_tags=tags,
        faces=faces,lower_xyz=q,lower_mapping=aux,physical_edges=np.array(tuple(edges)),physical_lengths=np.array(tuple(edges.values())),
        units=scale,cone_defect=np.asarray(defect,float),rim=n,shift=turn)
    return dict(n=n,turn=turn,height=height,auxiliary_profile=profile,units=scale,min_physical_edge=1/scale,upper_vertices=m,
        min_cone_defect=float(min(defect)),max_cone_defect=float(max(defect)),
        area_quality=minqual,triangle_slack=minslack,remaining_hull_plane_violation=gap,
        original_upper_vertex_model_error=float(np.linalg.norm(p-ref,axis=1).max()))

def audit(dst,n,scale):
    ls=Path(str(dst)+'.mesh').read_text().splitlines()
    nv,nf=map(int,ls[0].split());rr=np.loadtxt(ls[1:nv+1],ndmin=2)
    x=np.empty((nv,3));ids=rr[:,0].astype(int);assert np.array_equal(np.sort(ids),np.arange(nv))
    x[ids]=rr[:,1:]/scale
    f=np.loadtxt(ls[1+nv:],dtype=int,ndmin=2);ea=np.loadtxt(str(dst)+'.final-edges',ndmin=2)
    ij=ea[:,:2].astype(int);ll=ea[:,2]/scale;er=np.linalg.norm(x[ij[:,0]]-x[ij[:,1]],axis=1)-ll
    cr=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]])
    if np.einsum('ij,ij->',cr,x[f[:,0]])<0:cr=-cr;f=f[:,[0,2,1]]
    v=cr/np.maximum(np.linalg.norm(cr,axis=1),1e-30)[:,None]
    sup=np.max(v@x.T,axis=1)-np.sum(v*x[f[:,0]],axis=1)
    dz=np.linalg.norm(x[0]-x[n//2]);dx=np.linalg.norm(x[n//4]-x[3*n//4])
    np.savez_compressed(str(dst)+'-world.npz',xyz=x,face=f,normal=v,violation=sup,
        final_edges=ij,lengths=ll,error=er,Dz=dz,Dx=dx)
    return dict(Dz=dz,Dx=dx,expansion_margin=dz-6.65567,contraction_margin=4.563-dx,
                max_edge_error=float(np.max(abs(er))),max_relative_edge_error=float(np.max(abs(er)/ll)),
                max_support=float(sup.max()),support99=float(np.quantile(sup,.99)))

def run(task,orig,out,exe):
    n,tol,shift,height,profile=task
    source=orig/f'convex-dynamic-n{n}-s{n//4}-h20-material.npz'
    dst=out/f'{profile}-hull-n{n}-p{round(tol*10000)}-s{shift}-h{round(height*100)}'
    row=dict(n=n,tolerance=tol,shift=shift,height=height)
    try:
        with np.load(source) as old:row.update(mesh_input(old,n,tol,shift,height,dst,profile))
        ret=subprocess.run([exe,str(dst)+'.input',str(dst)],capture_output=True,text=True,timeout=220)
        row.update(returncode=ret.returncode,output=(ret.stdout+ret.stderr)[-750:])
        st=Path(str(dst)+'.status')
        if st.exists():row['status']=st.read_text()
        if Path(str(dst)+'.final-edges').exists():row.update(audit(dst,n,row['units']))
    except Exception as e:row['failure']=repr(e)
    return row

def main(args):
    args.out.mkdir(parents=True,exist_ok=True)
    tasks=[(n,t,sh,h,'original') for n,t in [(16,.075),(32,.04),(64,.018)] for sh,h in [(0,0.),(n//4,0.),(n//4,.23)]]
    tasks.extend((n,t,n//4,0.,'radius134') for n,t in [(16,.075),(32,.04),(64,.018)])
    rows=[]
    with ThreadPoolExecutor(max_workers=2) as pool:
        fs=[pool.submit(run,t,args.original,args.out,args.exe) for t in tasks]
        for f in as_completed(fs):
            row=f.result();rows.append(row);print('PLANE_AUXILIARY_CAP',json.dumps(row),flush=True)
            (args.out/'plane-auxiliary-results.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--original',type=Path,required=True)
    pa.add_argument('--out',type=Path,required=True);pa.add_argument('--exe',required=True)
    main(pa.parse_args())

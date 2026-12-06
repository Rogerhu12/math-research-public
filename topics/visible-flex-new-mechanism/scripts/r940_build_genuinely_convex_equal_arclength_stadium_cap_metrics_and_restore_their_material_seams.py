"""Construct two honest convex disk metrics with an equal-arclength polygon rim.

Each disk is the upper surface of its own three-dimensional convex hull. The
two arcs being identified have the same polygonal edge lengths by construction.
Only then is the intrinsic sphere handed to the dynamic convex embedder.
"""
from pathlib import Path
import argparse,importlib.util,json,subprocess
import numpy as np
from scipy.spatial import ConvexHull

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod);return mod

def cap(m,old,n,nr):
    ds=m.PERIOD/n;s=np.arange(n)*ds
    x,z,ct,st,*_=m.circle(s+ds/2,0.)
    increments=ds*np.column_stack((ct,st))
    prefix=np.vstack((np.zeros(2),np.cumsum(increments[:-1],axis=0)))
    rim=prefix-.5*prefix[n//2]
    edges=np.roll(rim,-1,axis=0)-rim
    no=np.column_stack((edges[:,1],-edges[:,0]))/ds
    supports=(rim*no).sum(axis=1)
    sources=np.c_[rim[:,0],np.zeros(n),rim[:,1]];material=np.c_[np.full(n,m.SEAM),s]
    raw0=m.cap_jets(np.full(n,m.SEAM),s,0.)['jets'][:,0]
    delta=np.linalg.norm(rim-raw0[:,[0,2]],axis=1).max()
    old_xyz=[np.c_[raw0[:,0],raw0[:,1]-m.WALL_END,raw0[:,2]]]
    tags=[material];pts=[sources]
    for clock in (0.,.31):
        paras=(s+clock*ds)%m.PERIOD
        p,_,alph=old.sample_cap(m,paras,nr)
        q=p[2:].reshape(-1,3).copy();q[:,1]-=m.WALL_END
        aa=alph[2:].ravel();ss=np.broadcast_to(paras,alph[2:].shape).ravel()
        orig=q.copy();xh=q[:,[0,2]];products=xh@no.T
        maximum=np.max(products/supports,axis=1)
        shrink=np.minimum(1.,1/np.maximum(maximum,1e-10)) * (1-.002*q[:,1]/3.376)
        q[:,0]*=shrink;q[:,2]*=shrink
        pts.append(q);tags.append(np.column_stack((aa,ss)));old_xyz.append(orig)
    points=np.vstack(pts);tags=np.vstack(tags);ref=np.vstack(old_xyz)
    ch=ConvexHull(points)
    take=ch.equations[:,1]>-0.9999999
    faces=ch.simplices[take].copy()
    normal=np.cross(points[faces[:,1]]-points[faces[:,0]],points[faces[:,2]]-points[faces[:,0]])
    neg=(normal*ch.equations[take,:3]).sum(axis=1)<0
    faces[neg]=faces[neg][:,[0,2,1]]
    used=np.unique(faces);assert np.array_equal(used[:n],np.arange(n))
    remap=np.full(len(points),-1);remap[used]=np.arange(len(used))
    err=np.linalg.norm(ref[used]-points[used],axis=1)
    return points[used],remap[faces],tags[used],ref[used],float(delta),float(err.max())

def make(m,n,upper,shift,scale,stem):
    p,f,tags,ref,rim_err,sample_err=upper
    nv=len(p);lo=np.arange(nv)+nv-n;lo[:n]=(np.arange(n)-shift)%n
    f0=f;f1=lo[f[:,[0,2,1]]];faces=np.vstack((f0,f1));edges={}
    orig=np.r_[p,p[n:]].copy()
    q=p.copy();q[:,1]*=-scale
    minor=0.
    for pts,ind in ((p,np.arange(nv)),(q,lo)):
        for tri in f:
            for a,b in zip(tri,np.roll(tri,-1)):
                i,j=int(ind[a]),int(ind[b]);key=tuple(sorted((i,j)))
                val=float(np.linalg.norm(pts[a]-pts[b]))
                if key in edges:minor=max(minor,abs(val-edges[key]))
                else:edges[key]=val
    if minor>2e-12:raise ValueError(('unequal physical shared edge',minor))
    kk=np.zeros(2*nv-n)
    for tri in faces:
        ar=[edges[tuple(sorted((int(b),int(c))))] for b,c in zip(np.roll(tri,-1),np.roll(tri,-2))]
        for i in range(3):
            a,b,c=ar[i],ar[(i+1)%3],ar[(i+2)%3]
            kk[tri[i]]+=np.arccos(np.clip((b*b+c*c-a*a)/(2*b*c),-1,1))
    defects=2*np.pi-kk
    if defects.min() < -2e-8:raise ValueError(('input cone defect',defects.min()))
    with open(str(stem)+'.input','w') as w:
        print(len(kk),len(faces),len(edges),file=w);np.savetxt(w,faces,fmt='%d')
        for (i,j),v in edges.items():print(i,j,format(v,'.17g'),file=w)
    np.savez_compressed(str(stem)+'-material.npz',input_faces=faces,upper_count=nv,
        source_xyz=p,source_alpha_s=tags,true_smooth_source_xyz=ref,lower_mapping=lo,
        shift=shift,scale=scale,cone_defects=defects,rim_count=n,rim_gap=minor)
    return dict(rim_count=n,vertices=len(kk),faces=len(faces),min_defect=float(defects.min()),
                max_defect=float(defects.max()),all_cone_sum=float(defects.sum()),rim_mismatch=minor,
                rim_vs_true=rim_err,sampled_cap_vs_true=sample_err,rim_shift=shift)

def recover(stem,n,upper):
    lines=Path(str(stem)+'.mesh').read_text().splitlines()
    nv,nf=map(int,lines[0].split());x=np.array([list(map(float,a.split()[1:])) for a in lines[1:nv+1]])
    f=np.array([list(map(int,a.split())) for a in lines[nv+1:]],int)
    cr=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]])
    if np.einsum('ij,ij->',x[f[:,0]],cr)<0:cr=-cr;f=f[:,[0,2,1]]
    norms=np.linalg.norm(cr,axis=1);normal=cr/np.maximum(norms,1e-15)[:,None]
    vn=np.zeros_like(x);links=[set() for v in x]
    for i in range(3):np.add.at(vn,f[:,i],cr)
    for a,b,c in f:
        links[a].update((b,c));links[b].update((a,c));links[c].update((a,b))
    vn/=np.maximum(np.linalg.norm(vn,axis=1),1e-15)[:,None]
    kk=[]
    for i,nb in enumerate(links):
        nb=np.array(list(nb));e=x[nb]-x[i];u=e[np.argmax(np.linalg.norm(e,axis=1))]
        u=u-(u@vn[i])*vn[i];u/=max(1e-14,np.linalg.norm(u));v=np.cross(vn[i],u)
        M=np.c_[e@u,e@v];dn=vn[nb]-vn[i];S=np.linalg.lstsq(M,np.c_[dn@u,dn@v],rcond=None)[0]
        kk.append(np.linalg.eigvalsh((S+S.T)/2))
    maxsup=max(float(np.max(np.max(normal[j:j+128]@x.T,axis=1)-(normal[j:j+128]*x[f[j:j+128,0]]).sum(axis=1)))
               for j in range(0,nf,128))
    xz=upper[0][:n][:,[0,2]]
    ref=np.linalg.norm(xz[:n//2]-xz[n//2:],axis=1)
    chords=np.linalg.norm(x[:n//2]-x[n//2:n],axis=1)
    np.savez_compressed(str(stem)+'-physical.npz',xyz=x,N=vn,principal_discrete=np.array(kk),faces=f,
                        source_antipodal=ref,current_antipodal=chords,support_defect=maxsup)
    return dict(upper_strong_initial=float(ref[n//4]),upper_strong=float(chords[n//4]),
        upper_weak=float(chords[0]),max_rim_chord_change=float(abs(ref-chords).max()),
        fractional_cover_curvature=list(map(float,[np.percentile(kk,1),np.percentile(kk,99)])),
        max_vertex_abs_k=float(np.max(np.abs(kk))),max_face_support_defect=maxsup)

def main(root,out,exe):
    out.mkdir(parents=True,exist_ok=True)
    old=load(root/'r940_recover_the_complete_asymmetric_stadium_cap_at_nonzero_auxiliary_convex_seam_shifts.py','old')
    m=old.module(root);result=[]
    for n,nr in ((16,6),(32,9),(64,13)):
        upper=cap(m,old,n,nr)
        for shift,scale in ((0,1.),(1,1.),(n//4,1.),(n//4,.2),(n//4,.05)):
            stem=out/f'convex-dynamic-n{n}-s{shift}-h{round(100*scale)}'
            row=make(m,n,upper,shift,scale,stem)
            try:
                ret=subprocess.run([exe,str(stem)+'.input',str(stem)],capture_output=True,text=True,timeout=110)
                row['code']=ret.returncode;row['algorithm_tail']=(ret.stdout+ret.stderr)[-900:]
                sp=Path(str(stem)+'.status');row['status']=sp.read_text() if sp.exists() else ''
                if Path(str(stem)+'.mesh').exists():row.update(recover(stem,n,upper))
            except subprocess.TimeoutExpired:
                row['status']='time budget exceeded in this mesh'
            row['scale']=scale;result.append(row)
            print('CONVEX_DYNAMIC_SEAM',json.dumps(row),flush=True)
            (out/'dynamic-convex-realizations.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--root',type=Path,required=True);pa.add_argument('--out',type=Path,required=True)
    pa.add_argument('--exe',required=True);a=pa.parse_args();main(a.root,a.out,a.exe)

"""Re-use saved convex disk inputs, retaining the two physically labelled diameter pairs."""
from pathlib import Path
import argparse, json, shutil, subprocess, sys
import numpy as np

def own_diagnostics(stem):
    data=np.load(str(stem)+'-material.npz')
    lines=Path(str(stem)+'.mesh').read_text().splitlines()
    nv,nf=map(int,lines[0].split())
    vertices=np.loadtxt(lines[1:1+nv],ndmin=2)
    ids=vertices[:,0].astype(int)
    if not np.array_equal(np.sort(ids),np.arange(nv)): raise ValueError('missing or duplicate vertex')
    x=np.empty((nv,3));x[ids]=vertices[:,1:]
    f=np.loadtxt(lines[1+nv:],dtype=int,ndmin=2)
    ed=np.loadtxt(str(stem)+'.final-edges',ndmin=2);ends=ed[:,:2].astype(int);true=ed[:,2]
    actual=np.linalg.norm(x[ends[:,0]]-x[ends[:,1]],axis=1)
    err=abs(actual-true);rel=err/true
    n=int(data['rim_count']); dz=np.linalg.norm(x[0]-x[n//2]); dx=np.linalg.norm(x[n//4]-x[3*n//4])
    out=dict(upper_z=float(dz),upper_x=float(dx),z_window_margin=float(dz-5.981),
             x_window_margin=float(5.220-dx),max_edge_error=float(err.max()),max_relative_edge_error=float(rel.max()))
    cross=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]])
    if np.einsum('ij,ij->',x[f[:,0]],cross)<0: cross=-cross
    ar=np.linalg.norm(cross,axis=1); v=cross/np.maximum(ar[:,None],1.e-100)
    supp=np.empty(len(f))
    for j in range(0,len(f),96):
        normals=v[j:j+96]; supp[j:j+96]=np.max(normals@x.T,axis=1)-np.sum(normals*x[f[j:j+96,0]],axis=1)
    out.update(support_defect=float(supp.max()),support_99=float(np.quantile(supp,.99)),min_doubled_area=float(ar.min()))
    np.savez_compressed(str(stem)+'-edge-audit.npz',xyz=x,faces=f,normals=v,area2=ar,
        support_violation=supp,edge_vertices=ends,intrinsic_length=true,physical_length=actual,
        upper_z=dz,upper_x=dx)
    return out

def main(orig,out,exe):
    out.mkdir(exist_ok=True,parents=True)
    rows=[]
    # Record every prior branch, including failures, before selecting exact saved inputs.
    manifest=json.loads((orig/'dynamic-convex-realizations.json').read_text())
    for a in sorted(manifest,key=lambda v:(v['rim_count'],abs(v['scale']-.2),-v['rim_shift'])):
        n,t,ratio=a['rim_count'],a['rim_shift'],a['scale']
        if n==16 and ratio==1: continue
        stem_name=f'convex-dynamic-n{n}-s{t}-h{round(ratio*100)}'
        ref=orig/stem_name;dest=out/stem_name
        for ext in ['.input','-material.npz']:
            shutil.copyfile(str(ref)+ext,str(dest)+ext)
        item=dict(n=n,shift=t,scale=ratio,old_status=a['status'])
        try:
            run=subprocess.run([exe,str(ref)+'.input',str(dest)],capture_output=True,timeout=200,text=True)
            item.update(code=run.returncode,tail=(run.stdout+run.stderr)[-700:])
            status=Path(str(dest)+'.status')
            if status.exists():item['status']=status.read_text()
            if Path(str(dest)+'.final-edges').exists():item.update(own_diagnostics(dest))
        except Exception as e: item['failure']=repr(e)
        rows.append(item)
        print('EXACT_INPUT_TWO_CHORDS',json.dumps(item),flush=True)
        (out/'exact-input-convex-caps.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--archive',type=Path,required=True)
    pa.add_argument('--out',type=Path,required=True);pa.add_argument('--exe',required=True)
    a=pa.parse_args();main(a.archive,a.out,a.exe)

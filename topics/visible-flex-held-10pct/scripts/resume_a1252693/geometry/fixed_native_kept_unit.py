"""Resume the real M48 unforced Newton solve at the original heights after its funded eleven accepted corrections."""
import hashlib,json
from pathlib import Path
import numpy as np
from annulus_lobatto import assemble
from fixed_native_reduced_annulus import system,step


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def write(p,z):p.write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
def norm(z):return float(np.max(abs(z)))


def solve(model,t,paid,out,field,geometry,metric,cut,complete,H,tol):
    m=model.M;k=2*m+1;assert m==48 and model.n==512
    old=paid/'last-unforced-iterate.npz';hist_path=paid/'direct-unit-newton.json';prev=read(hist_path);src=read(paid/'source.json')
    assert all(q.get('damping',0)>0 for q in prev[:-1]) and len(prev)==12
    assert src['field']==sha(field) and src['metric']==metric and src['native_cut']==sha(cut) and src['complete_native']==sha(complete)
    assert src['prescribed_H_hex']==[float(h).hex() for h in H] and np.array_equal(H,model.H)
    with np.load(old) as z:
        assert np.array_equal(z['x'],t) and z['metric'].item()==metric and z['native_cut'].item()==sha(cut)
        assert z['kind'].item()=='unit Newton trial' and float(z['tau'])==1.
        y=z['y'].T;v_old=z['dy'].T
    zero=np.zeros((len(t),2*k));out.mkdir(parents=True,exist_ok=False)
    f,dd=assemble(model,t,np.c_[y,v_old],1.);start=norm(f)
    assert dd>0 and abs(start-prev[-1]['retained_original'])<max(1e-12,1e-9*start)
    write(out/'source.json',dict(paid_unforced_state=sha(old),paid_newton_history=sha(hist_path),paid_source=sha(paid/'source.json'),
         old_corrections=len(prev)-1,starting_all_original_rows=start,fixed_metric=metric,field=sha(field),geometry=sha(geometry),
         fixed_complete_native=sha(complete),fixed_cut=sha(cut),fixed_H_hex=[float(h).hex() for h in H]))
    v,res,dom,node=system(model,t,y,1.,zero);hist=[]
    while True:
        full,D=assemble(model,t,np.c_[y,v],1.);peak=norm(full);assert D>0 and max(node,norm(res))<=peak+1e-12
        row=dict(new_iteration=len(hist),starting_after_paid_corrections=len(prev)-1,original_bvp=peak,retained=norm(res),node=node,domain=D)
        hist.append(row);write(out/'history.json',hist)
        if peak<tol:return np.c_[y,v]
        dx,dt,diag=step(model,t,y,v,1.,zero,zero,1.,0.);assert abs(dt)<3e-9
        merit=float(np.sum(res*res));row['original_linear_recheck']=diag
        for back in range(15):
            amp=2.**-back;zy=y-amp*dx[:,:k]
            try:zv,zr,zd,zn=system(model,t,zy,1.,zero)
            except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError):continue
            if zd>0 and float(np.sum(zr*zr))<(1-1e-5*amp)*merit:
                y,v,res,dom,node=zy,zv,zr,zd,zn;row['damping']=amp;break
        else:
            row['stop']='all fifteen original positive-domain line searches failed';write(out/'history.json',hist)
            raise ArithmeticError('Fixed outer height resumed Newton reached its actual line-search stop')
        write(out/'history.json',hist)
        np.savez_compressed(out/'latest.npz',x=t,y=y.T,dy=v.T,Hphysical=H,geometry=metric,
                            native_cut=sha(cut),source_field=sha(field),new_corrections=len(hist))

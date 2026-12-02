"""Solve one newly refined original radial Hermite BVP at unchanged physical metric, outer heights and high native cut."""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from annulus_lobatto import assemble,physical,interpolated
from fixed_native_reduced_annulus import step,system


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()
def write(p,z):p.write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
def peak(z):return float(np.max(abs(z)))


def prepare(model,t0,paid,grid_file,level,out,field,geometry,metric,cut,complete,H):
    m=model.M;k=2*m+1;src=read(paid/'source.json');info=read(grid_file.with_suffix('.json'));reg=info['states'][str(m)]
    old=paid/'last-unforced-iterate.npz';assert level in ('level1','level2')
    assert info['source']==sha(Path(__file__).with_name('fixed_native_phase_grid.py'))
    assert info['field']==src['field']==sha(field) and info['geometry']==sha(geometry) and info['metric']==src['metric']==metric
    assert reg['state']==sha(old) and reg['source']==sha(paid/'source.json') and sha(grid_file)==info['npz']
    assert src['native_cut']==reg['cut']==sha(cut) and src['complete_native']==sha(complete)
    assert reg['original_H']==src['prescribed_H_hex']==[float(z).hex() for z in H] and np.array_equal(model.H,H)
    with np.load(grid_file) as packet:
        original=packet['original'];one=packet['level1'];two=packet['level2'];t=packet[level]
    assert word(original)==info['old_word_hash']==word(t0) and len(original)==977
    assert word(one)==info['levels']['level1']['sha256'] and word(two)==info['levels']['level2']['sha256']
    assert np.all(np.diff(t)>0) and np.array_equal(two[np.searchsorted(two,one)],one)
    original_rows=np.searchsorted(t,t0);assert np.array_equal(t[original_rows],t0)
    with np.load(old) as z:
        assert word(z['x'])==word(t0) and z['metric'].item()==metric and z['native_cut'].item()==sha(cut)
        assert float(z['tau'])==1. and z['kind'].item()=='unit Newton trial'
        oldy=z['y'].T;oldv=z['dy'].T
    pp=CubicHermiteSpline(t0,oldy,oldv);y=pp(t);v=pp(t,1)
    # Retain all old state and derivative words at the original abscissas.
    y[original_rows]=oldy;v[original_rows]=oldv
    assert word(y[original_rows])==word(oldy) and word(v[original_rows])==word(oldv)
    oldF,oldD=assemble(model,t0,np.c_[oldy,oldv],1.)
    assert oldD>0 and abs(peak(oldF)-read(paid/'direct-unit-newton.json')[-1]['retained_original'])<1e-11
    raw,D=assemble(model,t,np.c_[y,v],1.);raw=raw.reshape(len(t),2*k)
    assert D>0 and len(t)==info['levels'][level]['nodes']
    added=np.ones(len(t),bool);added[original_rows]=False
    out.mkdir(exist_ok=False,parents=True)
    binding=dict(order=m,level=level,metric=metric,field=sha(field),geometry=sha(geometry),
           paid_improved_unit=sha(old),paid_source=sha(paid/'source.json'),fixed_cut=sha(cut),fixed_native_complete=sha(complete),
           original_normalized_slope_matrix=word(model.J0),fixed_H_hex=[float(z).hex() for z in H],
           grid_receipt=sha(grid_file.with_suffix('.json')),grid_file=sha(grid_file),grid_words=word(t),old_grid_words=word(t0),
           original_knots=len(original),new_total_knots=len(t),added_knots=int(np.sum(added)),
           new_original_rows=int(raw.size),old_original_rows=int(oldF.size),exact_heritage_y=word(y[original_rows]),
           exact_heritage_v=word(v[original_rows]),new_unforced_initial_rows_sha256=word(raw),old_unforced_initial_rows_sha256=word(oldF),
           original_old_peak=peak(oldF),new_all_original_initial_peak=peak(raw),added_node_initial_peak=peak(raw[added,:k]),
           new_midpoint_initial_peak=peak(raw[:-1,k:]),original_initial_end=peak(raw[-1,k:]),domain=D)
    write(out/'source.json',binding)
    return t,y,v,binding


def solve(model,t0,paid,grid_file,level,out,field,geometry,metric,cut,complete,H,tol):
    t,y,rawv,bind=prepare(model,t0,paid,grid_file,level,out,field,geometry,metric,cut,complete,H)
    m=model.M;k=2*m+1;zero=np.zeros((len(t),2*k));hist=[]
    v,res,dom,node=system(model,t,y,1.,zero)
    p=out/'latest.npz'
    def save(its):
        np.savez_compressed(p,x=t,y=y.T,dy=v.T,Hphysical=H,geometry=metric,fixed_cut=sha(cut),source=sha(out/'source.json'),accepted_updates=its)
    save(0)
    while True:
        full,D=assemble(model,t,np.c_[y,v],1.);maximum=peak(full);blocks=full.reshape(len(t),2*k)
        assert D>0 and abs(maximum-max(node,peak(res)))<max(1e-11,1e-10*maximum)
        row=dict(iteration=len(hist),original_all_rows=maximum,nodes=peak(blocks[:,:k]),midpoints=peak(blocks[:-1,k:]),
                 boundary=peak(blocks[-1,k:]),domain=D,squared_original_retained_norm=float(np.sum(res*res)))
        hist.append(row);write(out/'history.json',hist)
        if maximum<tol:
            # Audit the same physical model between its actual collocation sites.
            h=np.diff(t);audit=[]
            for frac in (.125,.25,.375,.5,.625,.75,.875):
                yy,vv=interpolated(y,v,h,frac);x=t[:-1]+frac*h;F,guards=physical(model,x,yy,vv)
                audit.append(dict(fraction=frac,original_projected=peak(F),sample_S=guards[0],sample_D=guards[1]))
            write(out/'unit-replay.json',dict(original_all_rows=maximum,all_original_words=word(full),domain=D,
                  nodes=len(t),angular_samples=model.n,original_field_state=word(y),original_field_derivative=word(v),
                  actual_subcell_audit=audit,initial_fixed_H=bind['fixed_H_hex'],source=sha(out/'source.json')))
            return t,y,v,dict(level=level,grid_words=word(t),source_sha256=sha(out/'source.json'),unit=sha(out/'unit-replay.json'))
        try:dx,dt,diag=step(model,t,y,v,1.,zero,zero,1.,0.)
        except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
            row['stop']='original variational solve or row reinsertion failed';row['detail']=str(exc);write(out/'history.json',hist);raise
        assert abs(dt)<3e-9;row['original_linear_recheck']=diag;merit=float(np.sum(res*res))
        for j in range(15):
            amp=2.**-j;trial=y-amp*dx[:,:k]
            try:tv,tr,td,tn=system(model,t,trial,1.,zero)
            except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError):continue
            if td>0 and float(np.sum(tr*tr))<(1-1e-5*amp)*merit:
                y,v,res,dom,node=trial,tv,tr,td,tn;row['damping']=amp;break
        else:
            row['stop']='all fifteen original positive-domain line-search trials failed';write(out/'history.json',hist)
            raise ArithmeticError('The new radial mesh did not meet the unforced BVP unit tolerance')
        write(out/'history.json',hist);save(len(hist))

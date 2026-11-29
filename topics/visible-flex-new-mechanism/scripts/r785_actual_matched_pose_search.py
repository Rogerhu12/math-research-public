"""Recover the completed central surface once and keep each new typed scientific array."""
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r773_true_double_valley_height_space import Prepared,Space
from r773_single_actual_material_surface import MaterialSurface


def finite_json(value):
    if isinstance(value,dict):return {str(k):finite_json(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [finite_json(v) for v in value]
    if isinstance(value,np.ndarray):return finite_json(value.tolist())
    if isinstance(value,np.generic):return finite_json(value.item())
    if isinstance(value,float) and not np.isfinite(value):raise FloatingPointError('Nonfinite actual physical value.')
    return value


def arrays(book,key,fn):
    fname='a_'+hashlib.sha256(key.encode()).hexdigest()+'.npz';path=book.root/fname
    def calc():
        d=fn()
        if not isinstance(d,dict) or any(np.asarray(v).dtype.hasobject for v in d.values()):
            raise ValueError('Expected actual named scientific arrays without object serialization.')
        tmp=path.with_suffix('.writing')
        with tmp.open('wb') as out:np.savez_compressed(out,**d)
        os.replace(tmp,path)
        return {'kind':'npz','name':fname,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    rec=book.once(key,calc)
    if rec['name']!=fname or rec['bytes']!=path.stat().st_size or rec['sha256']!=hashlib.sha256(path.read_bytes()).hexdigest():
        raise ValueError('Original archived scientific bytes unavailable '+key)
    with np.load(path,allow_pickle=False) as arg:return {k:arg[k] for k in arg.files}


def get_shell(book,donor,x,amplitudes,unused):
    if unused!=0 or len(x)!=501:raise ValueError('Only the single original 501-parameter central physical input is used.')
    def prepare():
        key='prepared_8_32_6_2_9';p=Prepared.__new__(Prepared);vars(p).update(donor.load(key));p.space=Space(32,8)
        # One new native read of the paid accepted shape in the angular/radial coordinate needed for R792.
        phi=np.arange(257)*(2*np.pi/257);ctx=p.evaluate(x,phi)
        surface=MaterialSurface(p.r,phi,ctx['u'],ctx['E'],ctx['Ep'],x[0],ctx['center'],(.105,.175))
        result=surface.read(p.r,ctx['u'],ctx['E'],ctx['Ep']);return dict(r=p.r,phi=phi,x=x,
           six=np.stack(result['actual_six']),center=ctx['center'],zerr=np.array(ctx['source_z_quadrature_error_bound']))
    d=arrays(book,'r792_original_501_state_new_257_angle_central_six',prepare)
    def donor_projection():
        r=d['r'][:,None,None];v=d['six'];n=len(d['phi']);K=8
        k=np.fft.rfftfreq(n,1/n)[None,:,None]
        def low(a,j=0):
            z=np.fft.rfft(a,axis=1);z[:,K+1:]=0
            return np.fft.irfft(z*(1j*k)**j,n=n,axis=1)
        projected=np.stack([low(v[0]),low(v[1]),low(v[0],1)/r,low(v[3]),low(v[1],1)/r,low(v[0],2)/r**2])
        return dict(r=d['r'],phi=d['phi'],actual_old_full_six=v,actual_projected_full_six=projected,difference=v-projected)
    pr=arrays(book,'r792_original_501_257_to_eight_full_six_difference',donor_projection)
    diff=np.max(abs(pr['difference']),axis=(1,2,3)).tolist()
    return SimpleNamespace(r=d['r'],base=d['six'],center=d['center'],x=d['x'],ctx={'source_z_quadrature_error_bound':float(d['zerr'])},
           base_info={'original_dimension':501,'source_prepared':'prepared_8_32_6_2_9','new_actual_source_angle_count':len(d['phi']),
                      'new_actual_source_radius_count':len(d['r']),'actual_typed_projection_difference_six':diff,
                      'joined_finest_material_labels':'prepared_8_32_7_4_13','source_amplitudes':amplitudes,'zero_old_J_replayed':True})

"""Return the independently signed full M48 height design on the original unforced 4693-cell-node model."""
import argparse,hashlib,json,shutil
from pathlib import Path
from types import SimpleNamespace
import numpy as np

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def put(p,z):p.write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
def word(x):return hashlib.sha256(np.ascontiguousarray(x,dtype='<f8').tobytes()).hexdigest()
def peak(x):return float(np.max(abs(x)))

def target(path):
    t=read(path/'target.json');d=read(path/'design.json')
    assert sha(path/'target.json')=='b66712d5c731767174f32106ef5160fbfc50fb3bfc9da20ddd74ef4a2fd1b10e'
    assert sha(path/'design.json')==t['design']=='b51b2c6b95f70b02984ea956ca2e83c813c384a5db750abd17d235c068c19d1a'
    assert sha(path/'linear-trial.npz')==t['trial']=='6706543133961dfcc4704cb9c618861716c0ddd2d2214ae56c2b413c35af27a5'
    assert d['selected_fraction']==.125 and d['all_49_slope_rows']==d['all_49_second_rows']==49
    assert d['native']==t['parent_native'] and d['Gmin']==t['support_floor'] and d['metric']==t['metric'] and d['field']==t['parent_field']
    assert d['true_port_J']=='b085184f309b508952b79e5dcce36fe260f9e8d0fdfc6ff29b66f9ae06e5e055'
    H=np.array(list(map(float.fromhex,t['target_height_hex'])))
    with np.load(path/'linear-trial.npz') as z:
        assert word(z['Hphysical'])==word(H) and z['source'].item()==t['design'] and z['metric'].item()==t['metric']
    return t,d,H

def solve(a):
    from annulus_lobatto import R,W,assemble
    from fixed_native_annulus_multiplier import exact,metric_bounds
    from fixed_native_reduced_annulus import system,step
    from radial_true_outer_columns import model_at
    from radial_positive_lift import screen
    from radial_regular_roots import run as certify
    t,d,H=target(a.design);model,x,y0,v0,sl,ss,b=model_at(a.ring,a.native)
    assert b['field']==t['parent_field'] and b['native']==t['parent_native'] and b['true_port_J']==d['true_port_J'] and b['metric']==t['metric']
    old=read(a.ring/'final.json');orig=a.ring/old['field'];geom=a.ring/old['geometry'];H0=model.H.copy()
    assert word(H0+np.asarray(d['proposal'])*.125)==word(H) and model.M==48 and (len(x),b['unforced_rows'])==(4693,910442)
    with np.load(a.design/'linear-trial.npz') as z:
        assert word(z['x'])==word(x);yt,vt=z['y'].T,z['dy'].T
    model.H[:]=H;F,D=assemble(model,x,np.c_[yt,vt],1.);chosen=d['possible_fractions'][-1]
    assert chosen['fraction']==.125 and D>0 and abs(peak(F)-chosen['trial_original_residual'])<2e-12
    upp=np.array([float(q) for q in metric_bounds(read(geom),x,exact(model.ri))]);s0=screen(x,yt,vt,upp)
    assert s0[0]>0 and peak(np.asarray(s0)-chosen['trial_S_screen'])<2e-12
    a.out.mkdir(parents=True,exist_ok=False);put(a.out/'start.json',dict(target=sha(a.design/'target.json'),parent=b,trial_rows=len(F),trial_F=peak(F),trial_D=D,trial_S=s0,H=word(H)))
    if a.preflight:return
    history=[];f0=0.;y=y0.copy();v=v0.copy();inc=1.;k=y.shape[1];B=np.zeros((len(x),2*k));dy=yt-y0
    def save(name,f,y,v):
        p=a.out/(name+'.npz');tmp=p.with_suffix('.part.npz');np.savez_compressed(tmp,x=x,y=y.T,dy=v.T,fraction=f,Htarget=H,target=sha(a.design/'target.json'));tmp.replace(p)
    save('last-accepted',0.,y,v)
    while f0<1.:
        f=min(1.,f0+inc);assert f>f0
        model.H[:]=H if f==1. else H0+f*(H-H0)
        trial=yt.copy() if f0==0. and f==1. else y+(f-f0)*dy
        row=dict(start=f0,goal=f,H=word(model.H),newton=[]);history.append(row)
        ok=False
        for guess in (trial,y):
            try:v1,F1,D1,N1=system(model,x,guess,1.,B);s=screen(x,guess,v1,upp)
            except (FloatingPointError,np.linalg.LinAlgError):continue
            if D1>0 and s[0]>0:trial=guess.copy();break
        else:
            row['stop']='predictor and base outside positive chart';inc=(f-f0)/2;put(a.out/'history.json',history);continue
        while True:
            merit=float(np.sum(F1*F1));item=dict(F=max(peak(F1),N1),merit=merit,D=D1,S=s);row['newton'].append(item);put(a.out/'history.json',history)
            if item['F']<1e-9:
                raw,dd=assemble(model,x,np.c_[trial,v1],1.)
                if dd<=0 or peak(raw)>=2e-9:raise ArithmeticError('failed original unforced return')
                row.update(actual_original_rows=len(raw),actual_original_F=peak(raw),all_row_words=word(raw),D=dd)
                dy=(trial-y)/(f-f0);y,v=trial,v1;inc=min(1.,(f-f0)*(1.5 if len(row['newton'])<=5 else 1.));f0=f;ok=True
                save('last-accepted',f,y,v);break
            try:z,dt,audit=step(model,x,trial,v1,1.,B,B,1.,0.)
            except (np.linalg.LinAlgError,FloatingPointError,ArithmeticError) as err:row['stop']=str(err);break
            assert abs(dt)<3e-9;item['original_direction']=audit
            for j in range(17):
                scale=2.**-j;c=trial-scale*z[:,:k]
                try:vv,rr,dd,nn=system(model,x,c,1.,B)
                except (FloatingPointError,np.linalg.LinAlgError):continue
                if dd<=0 or float(np.sum(rr*rr))>=(1-1e-5*scale)*merit:continue
                sc=screen(x,c,vv,upp)
                if sc[0]<=0:continue
                item['accepted_step']=scale;trial,v1,F1,D1,N1,s=c,vv,rr,dd,nn,sc;save('last-iterate',f,trial,v1);break
            else:row['stop']='no admissible original merit descent';break
        put(a.out/'history.json',history)
        if not ok:inc=(f-f0)/2
    assert word(model.H)==word(H);root=a.out/'unforced';root.mkdir();geo=root/'geometry-000.json';shutil.copyfile(geom,geo)
    with np.load(orig) as z:extra={key:z[key] for key in ('coefficients','scale','base_field','geometry','R','W','fraction')}
    A=model.background(x[-1:])[2][0];field=root/'field-000.npz';m=model.M
    np.savez_compressed(field,x=x,y=y.T,dy=v.T,Hphysical=H,slope=W*y[-1,m:],second=W/R*(v[-1,m:]+A*y[-1,m:]),**extra)
    assert word(H)==word(R*W*y[-1,:m]) or peak(R*W*y[-1,:m]-H)<2e-14
    F,D=assemble(model,x,np.c_[y,v],1.);assert len(F)==910442 and D>0 and peak(F)<2e-9
    rowfile=root/'original-all-rows.npz'
    np.savez_compressed(rowfile,all_original_F=F.reshape(len(x),2*k),x=x,target=sha(a.design/'target.json'),field=sha(field))
    rec=dict(accepted=True,original_row_archive=sha(rowfile),theta_modes=48,radial_nodes=len(x),levels_radial='level1',metric=t['metric'],fixed_full_geometry=t['metric'],
            field=field.name,field_sha256=sha(field),geometry=geo.name,geometry_file_sha256=sha(geo),target=sha(a.design/'target.json'),
            target_height_hex=t['target_height_hex'],actual_U=word(y[0,:m]),new_U_distance=peak(y[0,:m]-model.U0),
            latest_nonlinear_anchor=b,original_node_mid_boundary_residual=peak(F),original_D=D,all_original_rows=F.size,
            all_original_words=word(F),anchor_affine_at_new_U=True,new_native_at_return_U=False,history=sha(a.out/'history.json'))
    put(root/'final.json',rec);certify(SimpleNamespace(ring=root,field=sha(field),out=a.out/'all-angle-regular.json'))
    proof=read(a.out/'all-angle-regular.json');assert proof['all_S_lower']['display']>0 and proof['all_D_lower']['display']>0
    put(a.out/'returned.json',dict(target=rec['target'],unforced=sha(root/'final.json'),regular=sha(a.out/'all-angle-regular.json'),
        field=sha(field),actual_U=rec['actual_U'],mode_count=m,support_requires_separate_shoulder=True,actual_native_at_U_pending=True))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('ring','native','design','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--preflight',action='store_true');solve(p.parse_args())

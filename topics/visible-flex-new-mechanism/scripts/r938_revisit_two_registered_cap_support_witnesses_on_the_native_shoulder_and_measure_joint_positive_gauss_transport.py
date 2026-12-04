"""Check the actual two positive-cap support witnesses and the joint Gauss transports on new native shoulder resolutions."""
import sys,json,hashlib,time,traceback
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling,TAU
from r938_interpolate_the_actual_ruled_and_polar_gauss_heights_by_nested_smooth_longitude_envelopes import recover_clock
from r938_compare_the_two_spatial_boundary_moments_to_the_gauss_area_distribution_of_the_positive_polar_annulus import projected_transport

ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]


def info(file):
    with open(file,'rb') as f:d=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=Path(file).name,bytes=Path(file).stat().st_size,sha256=d)


def core(c,h,H,u):
    a,b=.46,.77;S=1/np.sqrt(4*a*b);angle=2*np.arctan(np.sqrt(c*b/a));sn,cs=np.sin(angle),np.cos(angle)
    cu,su=np.cos(u),np.sin(u);z=sn*su;D=np.sqrt(1-z*z);psi=np.arctan2(sn*cu,cs)/h
    si,co=np.sin(psi),np.cos(psi);v=np.sqrt(1-h*h*z*z)/D
    X=np.stack((S*h*D*si,S*ellipeinc(np.arcsin(z),h*h),H+S*h*(D*co-1)),axis=-1)
    def rate(dz,ph):
        dd=-z*dz/D
        return S*np.stack((h*(dd*si+D*co*ph),v*dz,h*(dd*co-D*si*ph)),axis=-1)
    return np.stack((X,-rate(cs*su,cu/(h*D**2))/S,rate(sn*cu,-cs*sn*su/(h*D**2))))


def normal(Y):
    n=np.cross(Y[2],Y[1]);return n/np.linalg.norm(n,axis=-1)[:,None]


def physical(Y,p):
    V=Y[1];U=Y[2]/p;n=normal(Y)
    a=np.sum(V*V,axis=1);b=np.sum(V*U,axis=1);c=np.sum(U*U,axis=1)
    l=np.sum(Y[3]*n,axis=1);m=np.sum(Y[4]*n,axis=1)/p;d=np.sum(Y[5]*n,axis=1)/p**2
    den=a*c-b*b;K=(l*d-m*m)/den;H=(l*c+d*a-2*b*m)/(2*den)
    return dict(gram=float(max(abs((a+c)/2-1)+np.hypot((a-c)/2,b))),K=float(max(abs(K))),
                curvature=float(max(abs(H)+np.sqrt(np.maximum(0.,H**2-K)))))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['native'];start=time.perf_counter_ns();doc=dict(status='restore',old_complete_shoulder_evolutions=0,
            old_uniform_material_tapers=0,old_radius_programs=0,old_support_pair_scans=0,levels=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'temp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        fs={k:inp/v['name'] for k,v in cfg['input_objects'].items()}
        for k,p in fs.items():
            if info(p)!=cfg['input_objects'][k]:raise ValueError('Changed input source '+k)
        with np.load(fs['field'],allow_pickle=False) as f:
            co=f['shoulder_primary_coefficients'][-1];rho=f['rho'];rt=f['rho_theta'];station=float(f['s'][-1]);u0=f['material_u']
        with np.load(fs['reference'],allow_pickle=False) as f:C=recover_clock(f)
        with np.load(fs['ports'],allow_pickle=False) as f:raw={k:f[k] for k in ['u','independent_u','left','independent_left']}
        if co.shape!=(3,16385,3) or len(rho)!=32768 or station!=.24:raise ValueError('The archived complete turning spectrum changed')
        dist=C.start-C.taper;witness=o['witness'];su=np.array([v[0] for v in witness]);held=raw['independent_u']
        doc['inputs']=cfg['input_objects'];doc['ruling_distance']=dist;doc['mean_rho_error']=float(rho.mean()-1)
        last=None;save()
        for n,steps in o['levels']:
            row=dict(count=n,steps=steps);doc['levels'].append(row);save()
            D=NativeRuling(C,co,rho,rt,n,steps)
            row.update(entry=D.entry,angular_equations=D.angular_error,
                       material_offset_from_archived_label=float(max(abs(D.ugrid-u0[::32768//n]))))
            test,err=D.rectangle(dist,su);ww=np.stack([test[i,j] for i,j in ORD]);N=normal(ww)
            row['hard_support']=[]
            for k,(_,c,h,ur) in enumerate(witness):
                X=core(c,h,1.14,np.array([ur]))[0,0];delta=X-ww[0,k];exc=float(delta@N[k])
                row['hard_support'].append(dict(material_angle=float(su[k]),core_c=c,core_h=h,core_angle=ur,receiver=X.tolist(),
                    shoulder=ww[0,k].tolist(),outward=N[k].tolist(),r0_excess=exc,necessary_height=1.14-exc/N[k,2]))
            row['witness_rectangle_implicit_residual']=err
            state=out/('native-taper-state-%d.npz'%n);np.savez_compressed(state,state=D.Q,rho=D.rho,p0=D.p0,v=D.v,
                    original=cfg['input_objects']['field']['sha256'],taper=C.taper,distance=dist);row['state']=info(state);save()
            q,err=D.rectangle(dist,held);Y=np.stack([q[i,j] for i,j in ORD])
            row['independent_left_interface']=physical(Y,C.pf);row['rectangular_implicit_residual']=err
            row['delta_from_old_photo']=np.max(np.linalg.norm(Y-raw['independent_left'],axis=-1),axis=1).tolist()
            if last is not None:row['independent_refinement']=np.max(np.linalg.norm(Y-last,axis=-1),axis=1).tolist()
            last=Y;save()
            if n==o['levels'][-1][0]:
                fine,_=D.rectangle(dist,raw['u']);fn=out/'native-ruled-left-rim-nine-jets.npz'
                np.savez_compressed(fn,u=raw['u'],independent_u=held,left=fine,independent_left=q,
                       native_state=row['state']['sha256'],P=C.pf,flat_distance=dist)
                row['rim_file']=info(fn);row['native_left_interface']=physical(np.stack([fine[i,j] for i,j in ORD]),C.pf)
                doc['transport']=[]
                if row['hard_support'][0]['r0_excess']>0:
                    doc['transport_deferral']='The existing .075 support pair still violates the positive-cap gate on this new native field. Reserve the first transport for a compatible receiving core.'
                    save();continue
                dirs=[(float(np.cos(t)),float(np.sin(t))) for t in np.arange(o['directions'])*TAU/o['directions']]
                for bins,nrad,na in o['transport_levels']:
                    y=np.stack([fine[i,j] for i,j in ORD]);yr=core(.075,.95,1.14,raw['u'])
                    try:
                        res,arr=projected_transport(C,y,yr,bins,nrad,na,dirs,1.14/5)
                        fn=out/('positive-gauss-transport-%d.npz'%bins);np.savez_compressed(fn,**arr,directions=dirs,raw_area=res['A'],raw_mean=res['M'])
                        res['file']=info(fn);doc['transport'].append(res)
                    except ValueError as ex:doc['transport'].append(dict(bins=bins,rejected_input=str(ex)))
                    save()
        doc.update(status='complete',scope='Full archived original-angle coefficients are used before the new finite taper. Both old violating pairs are evaluated on each new continuous native ruler with no search for new pair locations. The angular positions and their nine derivatives come from one function. Ordinary quadrature, spectral truncation, floating arithmetic and the finite boundary data remain numerical. Transport values pertain to the unchanged .075 core and use sampled angular Gauss bins; no rigorous exclusion is inferred from a numeric gap alone.')
        save()
    except BaseException as ex:doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise
    finally:
        print('NATIVE_RULED_SUPPORT_AND_MOMENTS',json.dumps({k:v for k,v in doc.items() if k!='transport'}),flush=True)
        for r in doc.get('transport',[]):print('POSITIVE_GAUSS_TRANSPORT',json.dumps(r),flush=True)


if __name__=='__main__':main()

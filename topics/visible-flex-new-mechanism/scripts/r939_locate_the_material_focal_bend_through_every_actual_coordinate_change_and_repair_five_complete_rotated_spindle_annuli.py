"""Diagnose the narrow focal bend through the entire saved material map, then rebuild the physical annuli."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_fit_shape_changes_and_a_nonzero_rotation_of_the_true_upper_cap_on_four_registered_spheres_with_a_fixed_initial_metric as previous
import r939_rebuild_the_lower_focal_layer_from_the_true_extended_negative_shoulder_and_a_positive_blend_of_complete_horizontal_sections as blend
p=previous.parent;phys=previous.phys

def curv(T,A,N):
    I=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(I))
    return np.linalg.eigvalsh(L@(-np.einsum('nijk,nk->nij',A,N))@L.transpose(0,2,1))

def geom_fd(function,v,w,hs):
    out=[]
    for h in hs:
        A=function(v+h,w);B=function(v-h,w);C=function(v,w+h);D=function(v,w-h)
        F=function(v,w);tt=np.stack(((A['X']-B['X'])/(2*h),(C['X']-D['X'])/(2*h)),axis=1)
        dn=np.stack(((A['N']-B['N'])/(2*h),(C['N']-D['N'])/(2*h)),axis=1)
        I=tt@tt.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(I));II=tt@dn.transpose(0,2,1)
        out.append(dict(h=h,K=np.linalg.eigvalsh(L@((II+II.transpose(0,2,1))/2)@L.transpose(0,2,1))[0],
                        skew=float(np.max(abs(II-II.transpose(0,2,1))))))
    return out

def located(body,layers,x,u):
    top=p.compose(body,layers,x,u,True);qq,aa=top['q'],top['a'];F=body.eval(qq,aa,True)
    y,b,_=body.f.read(qq,aa);S=body.s.eval(y,b,True);M=body.s.map.read(y,b)
    xx,uu,_=body.s.previous.read(M[0],b);B=body.s.inner.eval(xx,uu,True)
    full=[]
    for label,read,T in [('physical_height_bearing',B,B['frame']),('meridian_transport',S,S['frame']),
                         ('previous_registration',F,F['frame']),('three_new_layers',top,top['T'])]:
        full.append(dict(chart=label,K_from_tensor=curv(T,read['acc'],read['N'])[0],
                         K_from_support=read['K'][0],normal_tangent=np.max(abs(T@read['N'][:,:,None]))))
    z,phi=B['Z'],B['phi'];w=body.s.w;direct=lambda z,a:blend.spatial(w.support(z,a),z,a)
    def material(q,a):
        X=p.compose(body,layers,q,a,False);return X
    return dict(input=[x[0],u[0]],height_normal=[z[0],phi[0]],base_material=[xx[0],uu[0]],
         hard_height=w.p.lo,physical_support=B['H'][:,0],four_stages=full,
         physical_fd=geom_fd(direct,z,phi,[.0004,.0001,.000025,.00000625]),
         material_fd=geom_fd(material,x,u,[.0004,.0001,.000025,.00000625]))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    o=cfg['shoulder_repair'];po=cfg['physical_yaw'];start=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));s=json.dumps(book,default=p.scalar,allow_nan=False)
        (out/'summary.tmp').write_text(s);(out/'summary.tmp').replace(out/'summary.json')
        print('TRUE_SHOULDER_REPAIR',k,json.dumps(row,default=p.scalar,allow_nan=False),flush=True)
    bodies,definitions=p.restore(cfg,src,emit);height=phys.Height(po['lo'],po['hi'],po['knots'])
    with np.load(src/'five-frame-material-family.npz') as m:mc=m['coeff'];kn=m['knots'];na=int(m['angular']);ent=float(m['entry_bound'])
    with np.load(src/'five-rotated-polar-worlds.npz') as m:controls=m['controls'];base_phase=float(m['phase_schedule'])
    G={};extent=[]
    for i,body in enumerate(bodies):
        layers=[]
        if i:
            for c in mc[i]:
                lay=p.Layer(kn,na,ent);lay.c[:]=c;layers.append(lay)
        t=i/4;yaw=base_phase*np.sin(np.pi*t/2);c=controls[i];w=body.s.w
        with np.load(src/f'independent-1-{i}.npz') as m:
            K=curv(m['T'],m['acc'],m['N']);i0=np.argmax(np.max(abs(K),axis=1));ix=[i0]
            report=located(body,layers,m['x'][ix],m['u'][ix]);emit('same_point',dict(time=t,**report))
        join=blend.ShoulderJoin(w,o['left'],o['right'],o['knots'])
        data=blend.tables(join,*o['fit']);tab=height.table(data[0])
        raw=phys.move(blend.spatial(data[2],data[0],data[1]),tab,c,yaw)
        before=np.max(abs(raw['K']));hist=blend.fit(join,data,height,c,yaw,o)
        Y,H=blend.from_data(data,join.c,tab,c,yaw)
        emit('real_fit',dict(time=t,old_peak=before,new_peak=np.max(abs(Y['K'])),positive_rho=np.min(H[5]),steps=hist))
        dense=blend.tables(join,*o['dense']);tab=height.table(dense[0])
        V,H=blend.from_data(dense,join.c,tab,c,yaw);peak=np.max(abs(V['K']),axis=1);j=np.argmax(peak)
        raw=phys.move(blend.spatial(dense[2],dense[0],dense[1]),tab,c,yaw)
        emit('nearby_independent',dict(time=t,old_peak=np.max(abs(raw['K'])),new_peak=peak[j],site=[dense[0][j],dense[1][j]],
                  min_rho=float(H[5].min()),peak_radius=np.max(np.linalg.norm(V['X'],axis=1)),
                  min_h=float(H[0].min()),max_support_shift=np.max(abs(H[0]-dense[2][0]))))
        np.savez_compressed(out/f'corrected-native-collar-{i}.npz',time=t,knots=join.b.t,control=join.c,
                original_six=dense[2],true_native_six=dense[3],height=dense[0],angle=dense[1],repaired_six=H,
                corrected_principal=V['K'],source_principal=raw['K'],spatial_yaw=controls[i],yaw=yaw,materials=mc[i])
        # All material calls below see the same repaired height support, including its new actual initial metric.
        w.support=join.support
        with np.load(src/cfg['hard_inputs'][i]['name']) as m:
            hard=p.model.parent.hard_cloud(w.p,(m['hardX'],m['hardN']))
        h=phys.hard_transform(hard.hardX,hard.hardN,height,c,yaw)
        for l,layout in enumerate(o['held']):
            x,u=p.old.compare.old.layout(*layout);pieces=[]
            for k in range(0,len(x),800):
                a=slice(k,k+800);pieces.append(p.compose(body,layers,x[a],u[a],True))
            F={k:np.concatenate([v[k] for v in pieces]) for k in ('X','T','acc','N')}
            Y=phys.move(F,height.table(F['X'][:,2]),c,yaw)
            if not i:G[l]=Y['I']
            F.update(reference_I=G[l],x=x,u=u);measure=previous.reads(F,Y);cloud=phys.cloud(Y['X'],Y['N'],h,po['r'])
            xi=np.argmax(abs(Y['K']).max(axis=1))
            emit('whole',dict(time=t,id=l,metric=measure,cloud=cloud,peak_z=Y['X'][xi,2],
                            minimum_density=np.sqrt(np.linalg.det(Y['I'])).min()))
            np.savez_compressed(out/f'repaired-physical-material-{i}-{l}.npz',x=x,u=u,initial=G[l],**Y)
        extent.append(join.c)
    np.savez_compressed(out/'complete-five-repaired-collars.npz',control=extent,knots=join.b.t,lo=join.lo,hi=join.hi,
          physical_controls=controls,phase=base_phase,previous_material_controls=mc)
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
                sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()

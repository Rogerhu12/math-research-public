"""Verify the finite integrated normal-chord law on actual endpoint pairs and physical shape controls."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import brentq
import r940_transport_the_two_signed_normal_chord_tests_through_arbitrary_overlapping_compact_quadratics_by_integrated_directional_hessians as stable
import r940_repair_the_remaining_polar_focal_peak_by_an_ellipsoidal_quadratic_compressed_toward_the_true_cap_with_every_short_and_long_ordered_chord as change
import r940_move_a_positive_physical_spindle_speed_on_the_measured_area_level_using_all_signed_curvature_and_ordered_chord_differentials as height

def direct(P,Q,N,sg):
    dx=Q.astype(np.longdouble)-P.astype(np.longdouble)
    return np.asarray(2*sg*np.sum(dx*N.astype(np.longdouble),axis=1)/np.sum(dx*dx,axis=1),float)

def neighborhood(record):
    P,Q,N,sign,label=stable.witness_arrays(record)
    # Also measure the reverse endpoint with its own actual registered normal.
    rev=[]
    for g in record['near']:
        rev.extend([w['target_N'] for w in g['signed'] if w is not None])
    rev.extend([g['witness']['target_N'] for g in record['far'] if g['witness'] is not None])
    return np.r_[P,Q],np.r_[Q,P],np.r_[N,np.asarray(rev)],np.r_[sign,sign],label+[s+'-reverse' for s in label]

def axis_check(src,cfg):
    result=[]
    for case in cfg['height_tests']:
        comp=json.loads((src/case['chords']).read_text())
        record=comp[0]
        P,Q,N,sg,labels=neighborhood(record)
        lo,hi=case['band'];co=case['coefficient']
        class Profile:
            grid=np.array([lo,hi]);root_band=(lo,hi)
            def read(self,z):
                b,bp,f=height.axial.profile(z,lo,hi)
                return b[:,None],bp[:,None],f[:,None]
        speed=Profile()
        def inverse(z):
            def value(x):return float(x+co*height.axial.profile(np.array([x]),lo,hi)[2][0]-z)
            return brentq(value,z-.08,z+.08,xtol=1e-15,rtol=2e-15)
        zp=np.array([inverse(z) for z in P[:,2]]);zq=np.array([inverse(z) for z in Q[:,2]])
        BP,_,FP=speed.read(zp);_,_,FQ=speed.read(zq)
        reference=stable.axial_columns(speed,np.array([co]),zp,zq,P,Q,N,sg)
        steps=[]
        def moved(delta):
            x=P.copy();y=Q.copy()
            x[:,2]+=FP[:,0]*delta;y[:,2]+=FQ[:,0]*delta
            normal=N.copy()
            normal[:,2]*=(1+co*BP[:,0])/(1+(co+delta)*BP[:,0])
            normal/=np.linalg.norm(normal,axis=1)[:,None]
            return direct(x,y,normal,sg)
        for delta in [-co,.5*co]:
            predicted=stable.axial_finite(reference,np.array([delta]))
            errors=abs(moved(delta)-predicted)
            steps.append(dict(coefficient_change=delta,error=float(errors.max()),where=labels[np.argmax(errors)]))
        eps=1e-4
        fd=(stable.axial_finite(reference,np.array([eps]))-stable.axial_finite(reference,np.array([-eps])))/(2*eps)
        fe=float(abs(fd-reference['derivative'][:,0]).max())
        base_err=float(abs(stable.axial_finite(reference,np.zeros(1))-reference['k']).max())
        if max(t['error'] for t in steps)>8e-6 or fe>3e-6 or base_err>2e-10:
            raise ArithmeticError(("Actual positive-height normal-chord mismatch",case['index'],steps,fe,base_err))
        result.append(dict(index=case['index'],pairs=len(P),minimum_chord=float(reference['d'].min()),comparisons=steps,
                           derivative_error=fe,identity_error=base_err,original_signed_max=float(reference['k'].max())))
    return result

def fields(rec):
    fs=[]
    axes=rec['cap_axis'] if 'cap_axis' in rec else np.zeros_like(rec['center'])
    compression=rec['compression'] if 'compression' in rec else np.ones(len(axes))
    for kind,C,n,v,R,Z,S,a,gamma in zip(rec['kinds'],rec['center'],rec['normal'],rec['tangent'],rec['radius'],rec['vertical_radius'],rec['source'],axes,compression):
        if kind=='oblique':f=change.Oblique(C,n,v,R,a,gamma)
        elif kind=='chord':f=change.original.chord.PairQuadratic(C,n,v,R,S)
        else:f=change.Carrier(C,n,v,R,str(kind),Z)
        fs.append(f)
    return fs

def moved_points(P,fs,co):
    p=P.astype(np.longdouble)
    out=p.copy()
    for f,c in zip(fs,co):
        for flip in (np.ones(3),stable.FLIP):
            val=f.read(P*flip,0)[0]
            out+=np.longdouble(c)*val.astype(np.longdouble)[:,None]*(f.e*flip)[None,:].astype(np.longdouble)
    return out

def witnesses(rec):
    return [w for a in rec['near'] for w in a['signed'] if w is not None]+[g['witness'] for g in rec['far'] if g['witness'] is not None]


def lookup(worlds,hard,tag):
    layout,i,lower=tag;flip=stable.FLIP if lower else np.ones(3)
    if layout<0:
        return dict(X=hard['X'][i]*flip,N=hard['N'][i]*flip,address=['hard',int(i)])
    w=worlds[layout]
    col=w['x']<=min(w['x'])+1.e-10
    orient=np.sign(np.sum(w['W'][0,col,:2]*w['N'][col,:2]))
    X=w['W'][0,i]*flip;N=w['N'][i]*flip*orient
    T=w['W'][1:3,i]*flip;G=T@T.T
    S=w['II'][i]*orient
    return dict(X=X,N=N,T=T,G=G,II=S,K=(np.sort(orient*w['K'][i])).tolist(),
                address=[int(layout),int(i),int(lower),float(w['x'][i]),float(w['u'][i])])


def load_geometry(src,op):
    def read(name):
        with np.load(src/name) as data:return {k:data[k] for k in data.files if k in ('x','u','W','N','II','K','X')}
    return [read(name) for name in op['world']],read(op['hard'])


def addresses(src,cfg):
    rows=[]
    for op in cfg.get('clouds',[]):
        world,hard=load_geometry(src,op)
        full=json.loads((src/op['record']).read_text());record=full[-1] if isinstance(full,list) else full
        tags,signs=[],[]
        for c in record['near']:
            for sg,w in zip((-1,1),c['signed']):
                if w is not None:tags.append(c['interval']);signs.append(sg)
        for b in record['far']:
            if b['witness'] is not None:tags.append('far');signs.append(b['sign'])
        details=[]
        for w,bucket,sg in zip(witnesses(record),tags,signs):
            left=lookup(world,hard,w['source']);right=lookup(world,hard,w['target'])
            # Some archived hard caps have undergone the common axial rigid translation;
            # the signed derivatives and the world coordinates of these endpoints come
            # directly from the recorded cloud, also for mixed-label pairs.
            P=np.asarray(w['P']);Q=np.asarray(w['Q']);n=np.asarray(w['N']);nq=np.asarray(w['target_N'])
            D=Q-P;length=np.linalg.norm(D);u=D/length
            def at(o,normal,index):
                if 'T' not in o:return dict(address=o['address'])
                if np.linalg.norm(o['X']-(P if index==0 else Q))>3e-10 or np.dot(o['N'],normal)<.999999:
                    raise ArithmeticError("The saved physical field does not match this mixed-order endpoint")
                v=np.linalg.solve(o['G'],o['T']@u)
                kn=float((v@o['II']@v)/(v@o['G']@v))
                return dict(address=o['address'],K=o['K'],signed_plane_limit=-sg*kn)
            details.append(dict(bucket=bucket,sign=sg,length=float(length),signed=float(w['reciprocal_radius']),
                           source=at(left,n,0),target=at(right,nq,1),P=P.tolist(),Q=Q.tolist(),N=n.tolist(),
                           normal_slope=float(np.linalg.norm(nq-n)/length),squared_ball_excess=w['squared_ball_excess']))
        rows.append(dict(index=op['index'],total=record['union_nodes'],subresolution=record['subresolution_nonzero_pairs'],
                         counts=[g['unordered_pairs'] for g in record['near']],details=details))
    return rows


def physical_check(src,cfg):
    result=[]
    for op in cfg.get('physical_tests',[]):
        current=json.loads((src/op['chords']).read_text())
        P,Q,N,sg,labels=neighborhood(current)
        final_values=direct(P,Q,N,sg)
        if 'world' in op:
            world,hard=load_geometry(src,op)
            ws=witnesses(current);l=[lookup(world,hard,w['source']) for w in ws];b=[lookup(world,hard,w['target']) for w in ws]
            P=np.array([o['X'] for o in l+b]);Q=np.array([o['X'] for o in b+l]);N=np.array([o['N'] for o in l+b])
        with np.load(src/op['control']) as r:
            fs=fields(r);c=r['coeff']
        record=stable.columns(P,Q,N,sg,fs)
        J=record['jac'];A=np.eye(3)[None]+np.einsum('nmij,m->nij',J,c)
        n=np.linalg.solve(A.transpose(0,2,1),N[...,None])[...,0];n/=np.linalg.norm(n,axis=1)[:,None]
        direct_value=direct(moved_points(P,fs,c),moved_points(Q,fs,c),n,sg)
        pred=stable.finite(record,c)
        err=abs(pred-direct_value)
        # Compare every active column against centered differentiation of the entire finite formula.
        diffs=[]
        for j in range(len(fs)):
            if not np.any(J[:,j]) and not np.any(record['remainder'][:,j]):continue
            step=np.zeros(len(fs));step[j]=1e-5
            diff=(stable.finite(record,step)-stable.finite(record,-step))/(2e-5)
            diffs.append(float(abs(diff-record['derivative'][:,j]).max()))
        actual_error=float(abs(pred-final_values).max()) if 'world' in op else 0.
        if err.max()>8e-6 or actual_error>1e-5 or max(diffs,default=0.)>3e-6:
            raise ArithmeticError(("Actual ellipsoid normal-chord mismatch",op,err.max(),max(diffs,default=0.)))
        result.append(dict(step=op['step'],pairs=len(P),active_columns=len(diffs),fields=len(fs),
                           finite_error=float(err.max()),independent_physical_error=actual_error,worst=labels[np.argmax(err)],derivative_error=max(diffs,default=0.)))
    return result


def main(cfg,src,out):
    start=time.perf_counter()
    locations=addresses(src,cfg)
    (out/'all-true-signed-chord-endpoints-and-directional-curvatures.json').write_text(json.dumps(locations,allow_nan=False))
    for v in locations:
        w=max((w for w in v['details'] if w['bucket']!='far'),key=lambda w:w['signed'])
        print('REGISTERED_ACTUAL_NEAREST_PEAK',json.dumps(dict(index=v['index'],**w),allow_nan=False),flush=True)
    h=axis_check(src,cfg);q=physical_check(src,cfg)
    s=dict(seconds=time.perf_counter()-start,height=h,physical=q,new_surface_calls=0,new_linear_solves=0)
    (out/'summary.json').write_text(json.dumps(s,allow_nan=False));print('REGISTERED_STABLE_CHORDS',json.dumps(s,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

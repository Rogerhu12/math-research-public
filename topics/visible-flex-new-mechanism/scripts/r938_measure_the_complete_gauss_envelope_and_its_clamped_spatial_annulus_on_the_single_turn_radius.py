"""Select a whole smooth envelope on the new radial profile and evaluate the corresponding finite Cartesian annuli."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from r938_interpolate_the_actual_ruled_and_polar_gauss_heights_by_nested_smooth_longitude_envelopes import Envelope,recover_clock,geometry,TAU,dot,norm
from r938_build_a_single_clamped_cartesian_annulus_between_the_ruled_port_and_the_registered_positive_core import SpatialAnnulus


def info(path):
    raw=Path(path).read_bytes()
    return dict(name=Path(path).name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def error(a,b):return np.max(norm(a-b),axis=-1).tolist()


def inspect_env(E,raw,points,order,old_pole):
    G,W=np.polynomial.legendre.leggauss(order)
    # Full material quadrature: each original longitude source cell contributes with du=j dTheta.
    # Restrict expensive world arrays to a single radial station throughout.
    A=E.x[:-1];D=np.diff(E.x);theta=(A[:,None]+D[:,None]*(1+G)/2).ravel()
    weights=(D[:,None]*W[None,:]/(2*TAU)).ravel()
    cuts=E.nodes;ts=np.unique(np.r_[cuts,np.linspace(E.a,E.b,points),E.a+E.L*np.geomspace(1e-8,.25,14),E.b-E.L*np.geomspace(1e-8,.25,14)])
    measured={};rms=[];H=[];rays=[]
    stat={'j_min':(np.inf,None),'normal':(-1,None),'curl':(-1,None),'period':(-1,None),'Z_abs':(-1,None)}
    cl=-1.;jl=1e8
    for x in ts:
        h,j,*_=E.weights(x);jb=E.bc@j;zb=E.bc@h
        jl=min(jl,float(jb.min()));cl=max(cl,float(abs(zb).max()))
        if jl<=0 or cl>=1:raise ValueError('A full angular polynomial section fails j>0 or |Z|<1')
        q=E.reading(x,theta,True);v=q['Nu']/q['p'];w=q['Ns']
        a=dot(v,v);b=dot(v,w);d=dot(w,w);direction=np.sqrt((a+d)/2+np.hypot((a-d)/2,b))
        mass=weights*q['j'];om=q['omega'];period=np.einsum('u,ud->d',mass,q['e'])
        values=[q['j'],direction,abs(om),np.array([norm(period)]),abs(q['z'])]
        pack={}
        for k,val in zip(stat,values,strict=True):
            idx=np.argmin(val) if k=='j_min' else np.argmax(val);new=float(val[idx])
            if (k=='j_min' and new<stat[k][0]) or (k!='j_min' and new>stat[k][0]):stat[k]=(new,[float(x),float(theta[idx]),float(q['u'][idx]%TAU)])
            pack[k]=new
        rms.append(float(np.dot(mass,om**2)))
        H.append(np.einsum('u,ud->d',mass,q['T']));rays.append([float(x),pack['normal'],pack['curl'],pack['j_min']])
    hel=raw['independent_u'];hard=[]
    for side,x in [('left',E.a),('right',E.b)]:
        p,v,_=E.C.field([x])[:,0];meas=geometry(raw['independent_'+side],hel,p,v);q=E.reading(x,hel)
        hard.append({k:float(np.max(norm(q[k]-wanted))) for k,wanted in [('N',meas['N']),('Ns',meas['Ny']/p),('Nu',meas['Nu']),('e',meas['e']),('T',meas['T'])]})
    preferred=np.mean(raw['left'][0],axis=0)+np.trapezoid(H,ts,axis=0)-np.mean(raw['right'][0]-old_pole,axis=0)
    return dict(full_angular_bernstein_sections=len(ts),longitude_cells=len(A),quadrature_order=order,extrema=stat,
                angular_density_lower_on_sections=jl,spherical_height_absolute_upper_on_sections=cl,
                rms_curl=float(np.sqrt(np.trapezoid(rms,ts)/E.L)),preferred_pole=preferred.tolist(),
                independent_hard_boundary_errors=hard,radial_extrema=rays,
                endpoint_angular_mean_errors=(E.means[[0,E.n]]-E.end[:,3]).tolist(),
                added_density_mean_errors=E.means[E.n+1:].tolist(),phase_bump=float(E.phase_bump),
                clipped_slope_width=float(E.slope_width),envelope_difference=E.min_difference)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    opt=cfg['new_annulus'];start=time.perf_counter_ns()
    doc=dict(status='restore',old_tapers=0,old_radius_programs=0,old_gauss_fields=0,old_space_programs=0,envelopes=[],worlds=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;q=out/'partial.json';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        fs={k:inp/v['name'] for k,v in cfg['input_objects'].items()}
        for k,path in fs.items():
            if info(path)!=cfg['input_objects'][k]:raise ValueError('Unexpected '+k)
        old_pole=np.array(json.loads(fs['pose'].read_text())['pose']['pole'])
        with np.load(fs['ports'],allow_pickle=False) as src:raw={k:src[k] for k in src}
        with np.load(fs['reference'],allow_pickle=False) as ref:
            if str(ref['selected_ports'])!=cfg['input_objects']['ports']['sha256']:raise ValueError('The selected physical ports changed')
            C=recover_clock(ref);height=float(ref['pole_height'])
        doc['inputs']=cfg['input_objects'];doc['old_pole']=old_pole.tolist()
        doc['reference']=dict(length=C.length,left=C.start,right=C.length,height=height,flat_radius=C.pf,
                                   left_angles=len(raw['u']),independent_angles=len(raw['independent_u']));save()
        def make(tt):
            return Envelope(C,raw,*tt,opt['bank_angles'])
        choice=None;best_score=None
        for i,tt in enumerate(opt['envelopes']):
            row=dict(case=i,settings=tt);doc['envelopes'].append(row);save()
            try:
                E=make(tt);me=inspect_env(E,raw,opt['radial_sections'],opt['angle_order'],old_pole)
                value=me['extrema']['normal'][0]+.1*me['rms_curl']+.5*abs(me['preferred_pole'][2]-height)
                row.update(status='measured',score=value,measurement=me)
                if best_score is None or value<best_score:
                    choice=E;best_score=value;doc['selected_envelope']=i
            except (ValueError,ArithmeticError,FloatingPointError) as e:row.update(status='ineligible',reason=str(e))
            save()
        if choice is not None:
            E=choice;fp=out/'whole-single-turn-gauss-envelope.npz'
            np.savez_compressed(fp,angle_knots=E.x,power_coefficients=E.basis,angular_means=E.mean,end_register=E.end,
                nodes=E.nodes,prefix_integrals=E.pref,phase_bump=E.phase_bump,degree=E.n,slope_width=E.slope_width,collar=E.collar,
                case=doc['selected_envelope'],reference=cfg['input_objects']['reference']['sha256'],ports=cfg['input_objects']['ports']['sha256'])
            doc['envelope_file']=info(fp);save()
        # Every physical candidate uses both actual complete functions at its hard collars.
        # Test a full Cartesian seed even when the specific Gauss longitude chart is inadmissible.
        best=None
        for support in opt['mode_widths']:
            X=SpatialAnnulus(C,raw,height,old_pole,opt['maximum'],support,opt['radial_basis'],opt['modes'])
            rec=dict(support=support,measurements=[]);doc['worlds'].append(rec);save()
            fitted=False
            if choice is not None:
                try:
                    rec['spatial_fit']=X.fit(choice,opt['fit_rows'],opt['fit_angles'],opt['ridge']);fitted=True
                except (ValueError,ArithmeticError,FloatingPointError) as e:
                    rec['fit_error']=str(e);X.coef.fill(0.)
            amp=opt['amplitudes'] if fitted else [0.]
            S=X.stations(opt['work_rows']);u=TAU*(np.arange(opt['work_angles'])+.173)/opt['work_angles']
            Z=X.components(S,u);V=X.correction(S,u);ball=.25
            rows=[]
            for s in amp:
                me=X.measure(S,u,Z+s*V,ball)
                val=me['gram']['value']+me['curvature']['value']/4+8*max(0.,*me['normal_ball_penetration'])
                row=dict(amplitude=s,physical=me,score=val);rec['measurements'].append(row);save();rows.append((val,s))
            val,amp0=min(rows)
            if best is None or val<best[0]:best=(val,support,amp0,X)
        _,supp,amplitude,X=best;X.coef*=amplitude
        fp=out/'whole-single-turn-registered-cartesian-annulus.npz'
        np.savez_compressed(fp,coefficients=X.coef,knots=X.knots,modes=X.m,maximum=X.K,support=supp,radial=opt['radial_basis'],
            old_pole=old_pole,height=height,reference=cfg['input_objects']['reference']['sha256'],
            ports=cfg['input_objects']['ports']['sha256'],fit_amplitude=amplitude,
            order=np.array([[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]]))
        doc['selected_world']=dict(support=supp,amplitude=amplitude,definition=info(fp));save()
        doc['held']=[]
        for n,m,offset in opt['held']:
            S=X.stations(n,offset/3)
            u=TAU*(np.arange(m)+offset)/m;Z=X.components(S,u)+X.correction(S,u)
            doc['held'].append(X.measure(S,u,Z,.25));save()
        doc['hard_jets']={}
        for label,u in [('native',raw['u']),('independent',raw['independent_u'])]:
            W=X.components([X.a,X.b],u)+X.correction([X.a,X.b],u)
            pairs=[]
            for i,k in enumerate(('left','right')):
                expected=raw[('' if label=='native' else 'independent_')+k].copy()
                if i:expected[0]+=np.array([0.,0.,height])-old_pole
                pairs.append(error(W[:,i],expected))
            doc['hard_jets'][label]=pairs
        doc.update(status='complete',scope='One position from the six-jet finite rim functions and one frozen arclength metric. The Gauss longitude field has separate finite normal diagnostics. All curvature, Gram, chord and signed ball measurements are sampled on the selected Cartesian annulus, its mirror and the poles. The exact analytic hard-donor error and the whole closed-sphere tube remain open.')
        save()
    except BaseException as e:doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:
        print('SINGLE_TURN_ENVELOPE_AND_WORLD',json.dumps({k:v for k,v in doc.items() if k!='envelopes'}),flush=True)
        for e in doc['envelopes']:
            print('ONE_POSITIVE_ENVELOPE',json.dumps({**e,'measurement':{k:v for k,v in e.get('measurement',{}).items() if k!='radial_extrema'}}),flush=True)


if __name__=='__main__':main()

"""Reconstruct a true nine-layer spherical registration, six marks, both rigid signs and a four-layer tube."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb, acb, arb_mat, acb_mat, ctx

import r940_certify_the_new_initial_diameter_both_geometric_marks_and_three_layer_bridge_by_propagating_the_actual_parent_mesh as core
import r940_register_the_entire_changed_spherical_movie_by_smooth_landmark_fields_and_positive_maps_fixing_the_three_true_marks as register

cert=core.cert;cal=core.cal;tube=core.tube;dy=core.dy
angular=cert.certified.parent.angular
dot=cert.dot;unit=cert.unit;length=cert.length


def sphere_project(M,p):
    x,y,z=p
    # Use a nonvanishing homogeneous pair in each hemisphere.
    a,b=(acb(1+z),acb(x,-y)) if z>0 else (acb(x,y),acb(1-z))
    a,b=M[0,0]*a+M[0,1]*b,M[1,0]*a+M[1,1]*b
    c=a*b.conjugate();na=a.real*a.real+a.imag*a.imag;nb=b.real*b.real+b.imag*b.imag
    return [2*c.real/(na+nb),2*c.imag/(na+nb),(na-nb)/(na+nb)]


def clock_fields(saved):
    marks=[unit(cert.vdy(x)) for x in saved['terminal_marks']]
    sites=[unit(cert.vdy(x)) for x in saved['sites']]
    rate=dy(float(saved['rate']))
    def kernel(q,p):return (rate*(dot(q,p)-1)).exp()
    K=arb_mat([[kernel(a,b) for b in marks] for a in marks])
    R=K.inv()*arb_mat([[kernel(a,b) for b in sites] for a in marks])
    fields=[];bounds=[]
    for raw in saved['controls']:
        A=arb_mat([[dy(float(v)) for v in row] for row in raw]);B=R*A
        coeff=[cert.vdy(z) for z in raw]+[[-B[i,j] for j in range(3)] for i in range(len(marks))]
        mass=sum(length(z).upper() for z in coeff);lip=(rate/arb(1).exp()).sqrt()*mass
        if not mass<1 or not lip*lip < 1-mass*mass:raise ArithmeticError(('positive clock',str(mass),str(lip)))
        fields.append((sites+marks,coeff));bounds.append([cal.upper(mass),cal.upper(lip)])
    def cb(M):return acb_mat([[acb(dy(float(x.real)),dy(float(x.imag))) for x in row] for row in M])
    M=cb(saved['matrix']);L=cb(saved['logarithm']);res=(-L).exp()*M-acb_mat([[1,0],[0,1]])
    error=sum(abs(res[i,j]).upper()**2 for i in range(2) for j in range(2)).sqrt()
    if not error<arb('1e-8'):raise ArithmeticError('continuous projective endpoint repair')
    def apply(p):
        p=sphere_project(M,p)
        for centers,coeff in fields:
            w=[arb(0) for _ in range(3)]
            for c,a in zip(centers,coeff):w=cert.plus(w,a,kernel(p,c))
            p=unit(cert.plus(p,w))
        return p
    return apply,bounds,cal.upper(error)


def material_chart(model,i):
    raw=model.model.rawfield;extra=model.model.mat;weights=register.select.bank.old.lat.loop.clock(float(i))[1:]
    if not np.all(np.isin(weights,[0.,1.])):raise ArithmeticError(('unexpected exact end polynomial',weights))
    rows=[]
    for j,z in enumerate(raw[i]):
        a=cert.vdy(z)
        if j<extra.shape[1]:
            for h,k in enumerate(weights):
                if k:a=cert.plus(a,cert.vdy(extra[h,j]))
        rows.append(a)
    bank=angular.polynomials(int(np.sqrt(len(rows)))-1)
    return lambda p:angular.mapped(p,rows,bank)


def transferred_chart(model,frozen,record):
    raw=model.model.rawfield;mat=model.model.mat;old=frozen['field']
    if len(mat) not in (2,4):raise ArithmeticError(('unrecognized polynomial time basis',mat.shape))
    count=max(5,len(raw),len(old));harm=max(raw.shape[1],mat.shape[1],old.shape[1])
    clock_weights=np.zeros((count,len(mat)),dtype=int)
    clock_weights[1,0]=1;clock_weights[2,1]=4
    if len(mat)==4:
        clock_weights[2,3]=2;clock_weights[3,2]=4;clock_weights[4,3]=-2
    actual=[];rounded=np.zeros((count,harm,3));ref=np.zeros_like(rounded);ref[:len(old),:old.shape[1]]=old
    for l in range(count):
        row=[]
        for j in range(harm):
            v=cert.vdy(raw[l,j]) if l<len(raw) and j<raw.shape[1] else [arb(0) for _ in range(3)]
            if j<mat.shape[1]:
                for m,w in enumerate(clock_weights[l]):
                    if w:v=cert.plus(v,cert.vdy(mat[m,j]),int(w))
            row.append(v);rounded[l,j]=[float(x.mid()) for x in v]
        actual.append(row)
    def loss_for(other):
        M=arb(0);D=arb(0);em=arb(0);ed=arb(0)
        for l,row in enumerate(actual):
            oldrow=[cert.vdy(v) for v in other[l]];diff=[cert.plus(x,y,-1) for x,y in zip(row,oldrow)]
            for k in range(int(np.sqrt(harm))):
                ii=slice(k*k,(k+1)**2);t=arb(1) if l<2 else arb(1)/4
                scale=t*arb(2*k+1).sqrt();dscale=scale*(arb(k*(k+1))/2).sqrt()
                rv=sum(cert.dot(x,x) for x in oldrow[ii]).sqrt();dv=sum(cert.dot(x,x) for x in diff[ii]).sqrt()
                M+=scale*rv;D+=dscale*rv;em+=scale*dv;ed+=dscale*dv
        return em*(D+ed)**2+M*ed*(2*D+ed)
    loss=loss_for(ref);lower=dy(float(record['chart'][-1][4]))-loss
    if not lower>0:
        chart=cert.certified.parent.chart;L=int(np.sqrt(harm))-1
        co,ks,delta,ms=chart.all_frequencies(rounded,L);loss=loss_for(rounded)
        for nt,n in ((64,64),(128,128),(192,256),(256,512)):
            checked=chart.certify(co,ks,delta,ms,nt,n);lower=dy(float(checked[4]))-loss
            if lower>0:break
    if not lower>0:raise ArithmeticError(('original material chart',str(lower),str(loss)))
    return cal.lower(lower),cal.upper(loss)


def all_time_radius(stages,peak,profiles,R):
    history=[]
    for j,col in enumerate([6,8,10,4]):
        pair=[a[j] for a in stages]
        if j==2:mass=sum(dy(float(h)).abs_upper()*length(cert.vdy(v)).upper() for h,v in zip(peak['scalars'],peak['directions']))
        else:mass=max(z[0].mass.upper() for z in pair)
        var=pair[0][0].var;lip=(-arb(1)/2).exp()*mass/var.sqrt();hes=mass/var
        if not lip<1:raise ArithmeticError('ambient orientation')
        raw=(1-lip)**2/((1+lip)/R+hes);q=max(dy(x).abs_upper() for x in profiles[:,col+1]);s=min(dy(x).lower() for x in profiles[:,col])
        if not raw>q:raise ArithmeticError('parallel must remain within the raw tube')
        R=s*(raw-q);history.append(cal.lower(R))
    return R,history


def physical_stages(first,last,route,peak,fourth):
    stages=core.current_stages((first,last,route,peak));profiles=fourth['profiles']
    if not np.array_equal(profiles[:,0],np.linspace(0,1,len(profiles))):raise ArithmeticError('time nodes')
    split=int(fourth['split']);coeff=fourth['scalars'][:,None]*fourth['directions']
    for i,sel in enumerate((slice(None,split),slice(split,None))):
        vals=profiles[-1 if i else 0]
        # Each binary normalization was saved at this physical endpoint on the same integration order.
        stages[i]=[(g,dy(vals[6+2*j]),dy(vals[7+2*j])) for j,(g,_,__) in enumerate(stages[i])]
        # Products of two stored dyadics are taken exactly, including their rounding error in the numerical proposer.
        field=cert.Gaussian(fourth['centers'][sel],coeff[sel],float(fourth['width']))
        field.a=[cert.scaled(cert.vdy(v),dy(h)) for h,v in zip(fourth['scalars'][sel],fourth['directions'][sel])]
        field.mass=sum(length(a).upper() for a in field.a)
        field.lip=(-arb(1)/2).exp()*field.mass/field.var.sqrt();field.hess=field.mass/field.var
        stages[i].append((field,dy(vals[4]),dy(vals[5])))
    return stages,profiles


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    def get(name):return np.load(next(root.rglob(name)))
    first=get('physical-shortcut-and-chord-correction.npz');last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    route=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
    fourth=get('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')
    clock=get('genuine-positive-registration-of-the-entire-landmark-matched-spherical-movie.npz')
    model=core.fit.bank.old.Actual(root,cfg);base=core.make_base(root,model)
    old_record=json.loads((root/'original-six-step-geometry'/'directed-two-ends-and-the-positive-polynomial-material-map.json').read_text())
    old_chart=transferred_chart(model,get('frozen-full-tensor-parallel-physical-and-material-movie.npz'),old_record)
    stages,profiles=physical_stages(first,last,route,peak,fourth)
    apply,bounds,proj_error=clock_fields(clock)
    charts=[material_chart(model,j) for j in (0,1)]
    points=[[],[]];err=arb(0)
    for raw,proposal in zip(clock['witness_initial'],clock['witness_terminal']):
        a=unit(cert.vdy(raw));b=apply(a)
        err=max(err,length(cert.plus(b,unit(cert.vdy(proposal)),-1)).upper())
        for i,v in enumerate((a,b)):
            ray=charts[i](v)
            # Compare the interval harmonic convention against the numerical material chart before accepting.
            ref=model.model.site(float(i),np.array([[float(z.mid()) for z in v]]))[1][0]
            if max(abs(float(ray[k].mid())-ref[k]) for k in range(3))>1e-9:raise ArithmeticError('harmonic chart convention')
            points[i].append(cert.endpoint(base[i],ray,stages[i]))
    amps=[tube.initial.price.signed(points[0],points[1],clock['witness_weights'],sg) for sg in (1,-1)]
    R=arb('0.70997645');newR,hist=all_time_radius(stages,peak,profiles,R)
    world=register.Physical(root,cfg,fourth)
    q=register.select.bank.old.lat.loop.joint.sphere(4)[0];chord=[]
    for i in (0,1):
        X=world(float(i),q);a,b=core.fit.farthest(X)
        pt=[cert.endpoint(base[i],charts[i](unit(cert.vdy(v))),stages[i]) for v in q[[a,b]]]
        chord.append(length(cert.plus(pt[0],pt[1],-1)))
    rep=dict(signed=[cal.lower(a) for a in amps],radius=cal.lower(newR),stage_radii=hist,clock_bounds=bounds,
             exact_clock_to_saved_chord=cal.upper(err),projective_endpoint_repair=proj_error,original_positive_chart_lower_and_rounding_loss=old_chart,
             diameter_chords=[cal.lower(z) for z in chord],audits=[])
    print('DIRECTED SIX TRUE MATERIAL MARKS AND ALL NINE CLOCKS',json.dumps(rep),flush=True)
    for level in cfg['levels']:
        D,rec=core.exactly_cover(base[0],stages[0],level,cfg['direction_net'],R)
        rec['unmarked_lower']=cal.lower((chord[1]-D)/2);rec['signed_margins']=[cal.lower(a-3*D/10) for a in amps]
        rep['audits'].append(rec)
        (out/'directed-six-true-marks-and-the-four-layer-closed-spherical-bridge.json').write_text(json.dumps(rep,indent=2)+'\n')
        print('DIRECTED FOURTH-LAYER WHOLE INITIAL DIAMETER',json.dumps(rec),flush=True)
        if rec['unmarked_lower']>0 and min(rec['signed_margins'])>0 and cal.upper(D)<cfg.get('diameter_goal',1e20):break
if __name__=='__main__':main()

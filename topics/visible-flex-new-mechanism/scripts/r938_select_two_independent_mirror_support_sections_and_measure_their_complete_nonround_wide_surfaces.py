"""Choose a new polar disk on the actual wide shoulder and measure complete spatial assemblies with both open donor collars."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from fractions import Fraction as Q
from flint import arb,ctx
import r938_recover_both_true_transverse_wide_collars_on_the_uncut_new_rolling_support_without_a_material_interpolation as paid
import r938_build_the_full_wide_rolling_world_from_a_true_round_cap_with_a_positive_meridian_radius_taper as shape
import r938_replace_a_true_round_polar_donor_by_an_explicit_nonround_isometric_spindle_on_the_same_complete_wide_assembly as perturb
import r938_lengthen_each_registered_wide_mirror_by_support_centers_in_its_own_spatial_plane as bank
import r938_match_both_wide_mirror_lengths_using_the_actual_open_donor_graphs_and_each_running_spatial_support as arcfit
import r938_add_oblique_wide_support_sections_and_choose_their_weight_against_five_registered_distance_offsets as fan
pose=shape.port
geom=paid.geom
P=paid.proof
physical=paid.physical

def norm_bounds(v):
    low=[];hi=[]
    for z in v:
        low.append(max(arb(0),abs(z).lower()))
        hi.append(abs(z).upper())
    return sum(a*a for a in low).sqrt().lower(),sum(a*a for a in hi).sqrt().upper()

def upper(v,t):
    rlo,rhi=norm_bounds(v)
    if v[2]<rlo*t.cos():
        return norm_bounds(v[:2])[1]*t.sin()+v[2]*t.cos()
    return rhi

def hard_proof(co,sel,o):
    ctx.prec=128
    ar=lambda x:P.old.ar(Q.from_float(float(x)))
    s,h,a=[ar(sel[k]) for k in ('S','H','cut')];r=ar(o['auxiliary_radius']);w=ar(o['polar_taper']);b=s-r
    result=[]
    for n in o['whole_plane_cells']:
        floors=[Q(10),Q(10)];ok=True;distance_four=True
        for X,T,U in P.grid(co,n):
            nn=P.cross(U,T);s0,s1=norm_bounds(nn);length=arb((s0+s1)/2,((s1-s0)/2).upper())
            if not length>0:ok=False;break
            nn=[v/length for v in nn];C=[x-r*y for x,y in zip(X,nn)]
            # The taper is a positive average of spherical caps truncated at
            # turning angles between a+w/3 and a+w, by integration by parts.
            distance_four &= bool(norm_bounds(C)[1]+abs(h-s)+b<4)
            lo=P.dot(nn,X)-r-(h-s)*nn[2]-b*upper(nn,a+w)
            C[2]-=h-s;hi=b-upper(C,a+w/3)
            if not lo.is_finite() or not hi.is_finite():
                ok=False;break
            for j,m in enumerate((lo,hi)):
                if not m>P.old.ar(floors[j]):floors[j]=min(floors[j],P.old.outward(m,-1))
        report=dict(cells=n,regular=ok,contracted_distance_less_than_four=distance_four,minimum_margin=[str(v) for v in floors],pass_gate=bool(ok and min(floors)>Q.from_float(o['round_smooth_width'])))
        result.append(report)
        if report['pass_gate']:break
    return result

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring wide lower shoulder',worlds=[],old_center_fits=0,old_material_cutoffs=0,old_Cauchy_evolutions=0)
    def save():d['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',d)
    def load(g,k):
        i=cfg[g][k];p=a.input/g/i['name'];b=p.read_bytes()
        assert len(b)==i['bytes'] and hashlib.sha256(b).hexdigest()==i['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as f:return {k:f[k] for k in f.files}
    def field(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        D=load('port','selected');parent,oldr=physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        before=parent.world.world.world;left=D['rim'][0];st=[load('compact',v) for v in ('work','held')]
        receipt=load('screen','summary');table=load('screen','table')
        if receipt['survey_table']!=cfg['screen']['table'] or receipt['survey_count']!=924 or len(table['table'])!=89:
            raise ValueError('The two selected paid scales and original screening changed')
        prev=load('recent','summary')
        if prev['new_survey_count'] or len(prev['worlds'])!=2 or not prev['worlds'][1]['nonround'][0]['hard_analytic']['both_signed_contracted_supports']:
            raise ValueError('The two complete parent families or the second certified receiving disk changed')
        sv=pose.Survey(left,o);allrows=bank.select(sv,table['table'],o);chosen=[]
        if allrows:
            chosen.append(allrows[0])
            best=next((v for v in allrows if all(abs(v['parameters'][k]-prev['survey_selection'][1][k])<1.e-10 for k in ('S','H','cut'))),None)
            if best is None or best['paid_survivor']==chosen[0]['paid_survivor']:
                best=next((v for v in allrows if sum(abs(v['parameters'][k]-chosen[0]['parameters'][k]) for k in ('S','H','cut'))>.18),None)
            if best is not None:chosen.append(best)
        d.update(status='read both orthogonal center sections at all previously admitted poses',
           paid_survey_count=924,paid_retained_donors=89,new_survey_count=0,new_bank_candidates=len(allrows),
           candidate_sections=field('wide-supported-mirror-feasible-sections.npz',table=np.array([[v['paid_survivor'],*v['reachable_maximum_estimates'],*v['estimates'],v['score']] for v in allrows])),
           selected_sections=chosen)
        save();L=o['material_length'];r=o['design_reach'];rr=o['auxiliary_radius'];core=8e-6;extent=.0104
        for idx,row in enumerate(chosen):
            v=row['parameters']
            H,S,cut=[v[k] for k in ('H','S','cut')];rec=dict(parameters=v,status='proving the new registered support inequalities',material=[],physical=[],open_collars=[])
            d['worlds'].append(rec);save()
            try:
                try:
                    origin=next((w for w in prev['worlds'] if all(abs(w['parameters'][j]-v[j])<1.e-12 for j in ('S','H','cut'))),None)
                    rec['directed_hard_supports']=origin['directed_hard_supports'] if origin is not None else hard_proof(left,v,o)
                    rec['reused_hard_support']=origin is not None
                except (ArithmeticError,ValueError) as err:
                    rec['directed_hard_supports']=[dict(regular=False,contracted_distance_less_than_four=False,minimum_margin=['0','0'],pass_gate=False,error=repr(err),trace=traceback.format_exc())]
                save()
                rims=np.stack((left,pose.sphere_co(H,S,np.array([cut]),modes=left.shape[1])[0]))
                tp=pose.Taper(S,H,cut,rr,o['polar_taper']);raw=shape.RoundWorld(before,rims,tp,o)
                hard=[oldr[0].hard,shape.SphereHard(H,S,cut,L)]
                o['donor_physical_extents']=[oldr[0].extent,S*o['polar_taper']/3]
                morph=perturb.Spindle(S,H,cut,o['spindle_h'][0],o['polar_taper'])
                measure=arcfit.Integrals(raw,hard,L,morph,o,o['arc_work_order'])
                rec['actual_length_fit']=measure.root(row);save()
                weights=measure.weights
                if np.max(weights)<1e-8:
                    rec.update(status='no different physical field',reason='The full new center sections left the starting field selected')
                    save();continue
                points=np.array([c for b in row['banks'] for c in b['centers']])
                if len(points):
                    maxdepth=1+int(np.ceil(np.log2(max(1,max(len(b['centers']) for b in row['banks'])))))
                    allow=Q.from_float(o['mirror_outer_width'])+Q(35,256)*maxdepth*Q.from_float(o['mirror_bank_width'])
                    rec['source_plane_margin']=P.certify(left,points,Q.from_float(rr),allow,o['whole_plane_cells'])
                    aa=lambda x:P.old.ar(Q.from_float(float(x)))
                    alpha=aa(cut)+aa(o['polar_taper'])/3;upgap=[]
                    for c in points:
                        vc=P.vec(c);vc[2]-=aa(H)-aa(S)
                        upgap.append(aa(S)-aa(rr)-upper(vc,alpha)-P.old.ar(allow))
                    rec['new_centers_upper_cap_margin']=str(min(P.old.outward(m,-1) for m in upgap))
                raw=bank.Joined(raw,row,weights,o)
                ob=fan.oblique(sv,row,o)
                if len(ob):
                    raw_d=fan.select_paths(raw,row,ob,morph,hard,L,o);rec['five_offset_spatial_search']=raw_d;dw=raw_d['selected']['weight']
                    rec['oblique_controls']=field('wide-oblique-center-section-'+str(idx)+'.npz',points=ob,weight=dw)
                    if dw:
                        dd=2+int(np.ceil(np.log2(max(1,len(ob)))))
                        allow=Q.from_float(o['mirror_outer_width'])+Q(35,256)*dd*Q.from_float(o['mirror_bank_width'])
                        rec['oblique_source_planes']=P.certify(left,ob,Q.from_float(rr),allow,o['whole_plane_cells'])
                        upper_gaps=[]
                        for center in ob:
                            vc=P.vec(center);vc[2]-=aa(H)-aa(S)
                            upper_gaps.append(aa(S)-aa(rr)-upper(vc,alpha)-P.old.ar(allow))
                        rec['oblique_receiving_rim_margin']=str(min(P.old.outward(m,-1) for m in upper_gaps))
                        raw=fan.Whole(raw,ob,dw,o)
                independent=arcfit.Integrals(raw,hard,L,morph,o,o['arc_independent_order'])
                rec['direct_independent_mirror_lengths']=[float(d0['caps']+d0['weight']@np.linalg.norm(morph.map(d0['f'])[1],axis=1)) for d0 in independent.data]
                rec['direct_mirror_chart_join_errors']=[d0['joinerr'] for d0 in independent.data];save()
                ph=[physical.F.PhysicalRim(hard[i],raw,i,L,[oldr[0].extent,S*o['polar_taper']/3][i]) for i in range(2)]
                patch=[paid.compact.MomentReturn(k,core,extent) for k in ph]
                world=shape.jets.Registered(raw,rims,L,o['register_angles'])
                def read(x,u):
                    f=world.geometry(x,u)[2]
                    for i,arc in enumerate(patch):
                        hit=np.flatnonzero((x-i)*(1-2*i)<o['material_chart_extent'])
                        for j in range(0,len(hit),48):
                            jj=hit[j:j+48];f[:,jj]=arc.registered(x[jj],u[jj],f[:,jj])
                    return f
                arc=np.linspace(0,cut,40);fixed=geom.cloud(dict(rim=rims,arc=S*arc,disk_nodes=pose.sphere_co(H,S,arc,False),height=H),o['hard_angles'])
                X=[];N=[];kap=0.;ballR=0.;fields=[];sections=[]
                def account(f,x,u,n=0):
                    nonlocal kap,ballR
                    a=paid.old.stats(f,x,u,r,n);P0,N0,*_=paid.old.measures(f);X.append(P0);N.append(N0)
                    kap=max(kap,a['peak_curvature']);ballR=max(ballR,a['maximum_radius'])
                    return a
                q=2*np.pi*(np.arange(o['uncut_probe_angles'])+.331)/o['uncut_probe_angles']
                for i,k in enumerate(patch):
                    levels=np.unique(np.r_[core*np.array(o['core_transverse_levels']),extent*np.array(o['outer_transverse_levels'])])
                    y,u=np.meshgrid((1-2*i)*levels,q,indexing='ij');y=y.ravel();u=u.ravel()
                    f=paid.physical_read(k,y,u);rec['physical'].append(account(f,y,u));sections.append((y,u,f));save()
                for z in st:
                    xx,uu=np.meshgrid(z['fraction'],z['u'],indexing='ij');x=xx.ravel();u=uu.ravel();f=read(x,u)
                    rec['material'].append(account(f,x,u,len(z['u'])));fields.append(f.reshape(z['six'].shape));save()
                for i,k in enumerate(ph):
                    sign=1-2*i
                    t=i+sign*o['material_chart_extent']+np.zeros(len(q));y,_=k.project(world.geometry(t,q)[2],q)
                    x,u=np.meshgrid(i+sign*core/L*np.array([0,.009,.022,.029,.038,.049,.054,.082,.16,.27,.58,1.08]),q,indexing='ij');x=x.ravel();u=u.ravel()
                    f=read(x,u);g=account(f,x,u);d0=3*len(q);g.update(minimum_signed_transverse_at_cut=float(min(sign*y[0])),max_literal_six=np.max(abs(f[:,:d0]-hard[i](x[:d0],u[:d0])),axis=(1,2)).tolist())
                    rec['open_collars'].append(g)
                    if g['minimum_signed_transverse_at_cut']<=extent:raise ValueError('Material chart transition truncates its physical return')
                ix=np.unique(np.r_[np.linspace(.025,.975,71),.07,.13,.87,.93]);ua=(np.arange(117)+.346)*2*np.pi/117
                t,u=np.meshgrid(ix,ua,indexing='ij');rec['independent_world']=account(read(t.ravel(),u.ravel()),t.ravel(),u.ravel(),len(ua))
                pts=np.concatenate(X);normal=np.concatenate(N)
                rec.update(status='read',peak_curvature=kap,origin_radius=ballR,flow=geom.flow(pts,normal,r),
                    balls=paid.old.paid.probe.test_contacts(pts,normal,fixed,[r,rr]),hard_fits=[p.report for p in ph],
                    controls=field('wide-round-polar-controls-'+str(idx)+'.npz',rim=rims,pose=[H,S,cut],banks_x=np.array(row['banks'][0]['centers']),banks_y=np.array(row['banks'][1]['centers']),weights=weights,core=core,extent=extent))
                rec['fields']=[field('wide-round-material-'+str(idx)+'-'+str(j)+'.npz',fraction=z['fraction'],u=z['u'],six=f) for j,(z,f) in enumerate(zip(st,fields))]
                rec['sections']=[field('wide-round-transverse-'+str(idx)+'-'+str(j)+'.npz',y=y,q=q,six=f) for j,(y,q,f) in enumerate(sections)]
                save()
                rec['nonround']=[]
                for nh in o['spindle_h']:
                    m=perturb.Spindle(S,H,cut,nh,o['polar_taper'])
                    guide=m.hard_errors(rec['directed_hard_supports'],rr,o['polar_taper'])
                    if not rec['directed_hard_supports'][-1]['contracted_distance_less_than_four']:guide['both_signed_contracted_supports']=False
                    Fm=[];pp=[];nn=[];kg=0.;rb=0.
                    def check(f):
                        nonlocal kg,rb
                        y=m.map(f);p0,n0,k0,*_=paid.old.measures(y);pp.append(p0);nn.append(n0)
                        kg=max(kg,float(np.max(abs(k0))));rb=max(rb,float(np.max(np.linalg.norm(p0,axis=1))))
                        return y
                    for z,f in zip(st,fields):Fm.append(check(f.reshape(6,-1,3)).reshape(f.shape))
                    for y,q0,f in sections:check(f)
                    check(read(t.ravel(),u.ravel()))
                    for i,pr in enumerate(ph):
                        ss=1-2*i;xx,uu=np.meshgrid(i+ss*core/L*np.array([0.,.011,.021,.031,.05,.11,.27,.67,1.12]),q,indexing='ij')
                        check(read(xx.ravel(),uu.ravel()))
                    PA=np.concatenate(pp);NA=np.concatenate(nn);Hc=m.points(*fixed);bc=paid.old.paid.probe.test_contacts(PA,NA,Hc,[r,rr])
                    ng=128;ang=np.arange(ng)*2*np.pi/ng
                    f0=hard[0](np.zeros(ng),ang);f1=m.map(hard[1](np.ones(ng),ang));n0=shape.original.figure.combine(f0)[0];n1=shape.original.figure.combine(f1)[0]
                    geomB=10/max(2*H,2*float(max(abs(f0[0,:,0]))))
                    offsets=[0,8,19,30,43];hard_lowers=[]
                    for off in offsets:
                        _,bound=pose.turns(f0[0],np.roll(f1[0],-off,axis=0),n0,np.roll(n1,-off,axis=0),geomB);hard_lowers.append(float(max(bound)))
                    z=st[1];xx=z['fraction'];ix=np.unique([np.argmin(abs(xx-s)) for s in np.linspace(.025,.975,39)])
                    nodes=[[int(i),int(j)] for i in ix for j in range(0,len(z['u']),2)];wf=Fm[1][0]
                    network=paid.prior.cert.Network(np.vstack((f0[0],f1[0],np.array([wf[i,j] for i,j in nodes]))),nodes,ng,1/geomB,.50,2)
                    history=network.read(0.,offsets);upper_costs=[v['upper'] for v in history]
                    members=[field('wide-nonround-'+str(idx)+'-'+str(nh)+'-'+str(j)+'.npz',fraction=z['fraction'],u=z['u'],six=ff) for j,(z,ff) in enumerate(zip(st,Fm))]
                    rec['nonround'].append(dict(h=nh,hard_analytic=guide,peak_curvature=kg,origin_radius=rb,flow=geom.flow(PA,NA,r),balls=bc,
                       hard_offset_lowers=hard_lowers,short_chain_uppers=upper_costs,conditional_relative_metric_gaps=[(lo*lo-hi*hi)/(lo*lo+hi*hi) for lo,hi in zip(hard_lowers,upper_costs)],fields=members,
                       disk_pole_principal_curvatures=[nh/S,1/(nh*S)],literal_collar='Each open collar is composed with the same ambient map. The upper donor is the analytic nonround spindle on its entire disk and an open collar.'))
                    save()

            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec.update(status='unresolved',error=repr(e),trace=traceback.format_exc())
            save()
        d.update(status='complete',scope='The interior center sections act on the world position in two distinct mirror planes. Both resulting mirror lengths are read independently on the actual two transverse donor charts and the complete intervening physical support. The threshold comparisons and bank polygons are finite unless explicitly identified as directed hard support bounds. The all-angle support certificate concerns its analytic cap and the lower finite Fourier record. A physical moment return restores the two open hard collars. The shoulder-to-cap assembly reads and the preliminary mirror length comparisons are finite evaluations. The spherical and nonround donors are distinct hard positions on the same polar metric. Unique angular Cauchy continuation with nonzero circumferential curvature from the round cap would preserve rotations. The nonround spindle has unequal pole curvatures and supplies distinct angular Cauchy data. No common whole metric or certified whole reach is inferred.');save()
    except BaseException as e:d.update(status='failure',error=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()

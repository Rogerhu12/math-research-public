"""Choose a new polar disk on the actual wide shoulder and measure complete spatial assemblies with both open donor collars."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from fractions import Fraction as Q
from flint import arb
import r938_recover_both_true_transverse_wide_collars_on_the_uncut_new_rolling_support_without_a_material_interpolation as paid
import r938_build_the_full_wide_rolling_world_from_a_true_round_cap_with_a_positive_meridian_radius_taper as shape
pose=shape.port
geom=paid.geom
P=paid.proof
physical=paid.physical

def upper(v,t):
    rr=P.dot(v,v).sqrt()
    if v[2]<rr*t.cos():
        return (v[0]**2+v[1]**2).sqrt()*t.sin()+v[2]*t.cos()
    return rr

def hard_proof(co,sel,o):
    ar=lambda x:P.old.ar(Q.from_float(float(x)))
    s,h,a=[ar(sel[k]) for k in ('S','H','cut')];r=ar(o['auxiliary_radius']);w=ar(o['polar_taper']);b=s-r
    result=[]
    for n in o['whole_plane_cells']:
        floors=[Q(10),Q(10)];ok=True
        for X,T,U in P.grid(co,n):
            nn=P.cross(U,T);length=P.dot(nn,nn).sqrt()
            if not length>0:ok=False;break
            nn=[v/length for v in nn];C=[x-r*y for x,y in zip(X,nn)]
            # The taper is a positive average of spherical caps truncated at
            # turning angles between a+w/3 and a+w, by integration by parts.
            lo=P.dot(nn,X)-r-(h-s)*nn[2]-b*upper(nn,a+w)
            C[2]-=h-s;hi=b-upper(C,a+w/3)
            for j,m in enumerate((lo,hi)):
                if not m>P.old.ar(floors[j]):floors[j]=min(floors[j],P.old.outward(m,-1))
        report=dict(cells=n,regular=ok,minimum_margin=[str(v) for v in floors],pass_gate=bool(ok and min(floors)>Q.from_float(o['round_smooth_width'])))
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
        before=parent.world.world.world;left=D['rim'][0];st=[load('compact',v) for v in ('work','held')];sv=pose.Survey(left,o);rows=[]
        for H in o['polar_heights']:
            for S in o['polar_radii']:
                for cut in o['polar_cuts']:
                    z=sv.candidate(S,H,cut)
                    if z is not None:rows.append(z)
        rows.sort(key=lambda v:v['screening_score']);chosen=[]
        for z in rows:
            if all(abs(z['S']-v['S'])+abs(z['cut']-v['cut'])+abs(z['H']-v['H'])>o['distinct_pose_distance'] for v in chosen):
                chosen.append(z)
            if len(chosen)==o['full_round_worlds']:break
        d.update(survey_count=len(o['polar_heights'])*len(o['polar_cuts'])*len(o['polar_radii']),survey_passed=len(rows),
                 survey_selection=chosen,survey_table=field('wide-round-polar-survey.npz',columns=['H','S','cut','upper_radius','L0','L1','necessary_lower','score','support_margin'],
                 table=np.array([[v['H'],v['S'],v['cut'],v['circumference_radius'],*v['approx_mirror_lengths'],v['reach_conditional_hard_lower'],v['screening_score'],v['hard_support_slack']] for v in rows])))
        save();L=o['material_length'];r=o['design_reach'];rr=o['auxiliary_radius'];core=8e-6;extent=.0104
        for idx,v in enumerate(chosen):
            H,S,cut=[v[k] for k in ('H','S','cut')];rec=dict(parameters=v,status='proving the new registered support inequalities',material=[],physical=[],open_collars=[])
            d['worlds'].append(rec);save()
            try:
                rec['directed_hard_supports']=hard_proof(left,v,o);save()
                rims=np.stack((left,pose.sphere_co(H,S,np.array([cut]),modes=left.shape[1])[0]))
                tp=pose.Taper(S,H,cut,rr,o['polar_taper']);raw=shape.RoundWorld(before,rims,tp,o)
                hard=[oldr[0].hard,shape.SphereHard(H,S,cut,L)]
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
                    controls=field('wide-round-polar-controls-'+str(idx)+'.npz',rim=rims,pose=[H,S,cut],core=core,extent=extent))
                rec['fields']=[field('wide-round-material-'+str(idx)+'-'+str(j)+'.npz',fraction=z['fraction'],u=z['u'],six=f) for j,(z,f) in enumerate(zip(st,fields))]
                rec['sections']=[field('wide-round-transverse-'+str(idx)+'-'+str(j)+'.npz',y=y,q=q,six=f) for j,(y,q,f) in enumerate(sections)]
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec.update(status='unresolved',error=repr(e))
            save()
        d.update(status='complete',scope='The current spherical donor is a different true physical input. The all-angle support certificate concerns its analytic cap and the lower finite Fourier record. A physical moment return restores the two open hard collars. The shoulder-to-cap assembly reads and the preliminary mirror length comparisons are finite evaluations. No earlier full world or center fit was repeated.');save()
    except BaseException as e:d.update(status='failure',error=repr(e));save();raise
if __name__=='__main__':main()

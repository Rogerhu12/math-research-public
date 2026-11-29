"""Resumable, directed, complete angular sectors at both hard ports of the known annulus."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval
from r897_repaired_outward_polar_cover_and_two_physical_six_jet_ports import (
    PolarCover,ZERO,validate,small_wave,cmul,fq)
from r897_two_unfilled_wings_and_shared_endpoint_material_jets import geometry_controls

def encode(state):
    d,r=state;return [fq(d),[fq(x) for x in r]]

def box(x):return I(Q(x[0]),Q(x[1]))
def decode(data):return box(data[0]),tuple(box(x) for x in data[1])

def load_cover(book,params,n):
    vx,vy,coef=geometry_controls(params)
    controls=validate((Q.from_float(float(vx)),Q.from_float(float(vy)),
                       [(j,Q.from_float(float(a)),Q.from_float(float(b))) for j,a,b in coef]))
    token=[str(controls[0]),str(controls[1]),[[j,str(a),str(b)] for j,a,b in controls[2]]]
    pc=PolarCover.__new__(PolarCover);pc.parts=n;pc.controls=controls;pc.prefix=[(ZERO,(ZERO,ZERO))]
    for j in range(0,n,16):
        first=pc.prefix[-1];end=min(n,j+16)
        def calculate():
            z=first;rows=[]
            for k in range(j,end):
                z=pc.integrate(Q(k,n),Q(k+1,n),*z);rows.append(encode(z))
            return rows
        rows=book.unit('outward_shared_primitive_of_cone_deck_motion',[token,n,j,end],calculate)
        pc.prefix.extend(decode(z) for z in rows)
    delta,v=pc.prefix[-1];pc.Gamma=2*PI-delta
    c,s=small_wave(delta/2);pc.center=cmul(v,(interval(Q(1,2)),-c/(2*s)))
    return pc,token

def sectors(book,params,cfg,prior,save):
    n=cfg['certified_panels'];m=cfg['certified_sectors']
    pc,token=load_cover(book,params,n)
    for port in (Q(477,1000),Q(503,1000)):
        def bracket(t):
            return book.unit('actual_outward_root_on_each_material_port',[token,n,str(port),str(t)],
                             lambda:[str(v) for v in pc.bracket(port,t,28)])
        for j in range(m):
            k=str(port)+'/'+str(j)
            if k in prior:continue
            l=Q(bracket(Q(j,m))[0]);r=Q(bracket(Q(j+1,m))[1])
            points=[l]+[Q(i,n) for i in range(int(l*n//1)+1,int(r*n//1)+1) if l<Q(i,n)<r]+[r]
            pp=[];fail=[]
            for a,b in zip(points[:-1],points[1:],strict=True):
                def part():
                    try:z=pc.panel(port,Q(j,m),a,b)
                    except (ValueError,ArithmeticError) as e:return dict(unresolved=str(e))
                    return dict(six=[[fq(v) for v in row] for row in z['six']],outward=[fq(v) for v in z['outward']],
                                base_f=fq(z['base_progress']),bend=fq(z['second_form_scalar']),
                                target=[fq(z[s]) for s in ('radial_gram','mixed_gram','angular_gram')])
                y=book.unit('whole_angle_pair_of_terminal_port_surface_jet_panels',[token,n,m,str(port),j,str(a),str(b)],part)
                if 'unresolved' in y:fail.append([str(a),str(b),y['unresolved']])
                else:pp.append(y)
            def reduce():
                if fail:return dict(rho=str(port),turn=[str(Q(j,m)),str(Q(j+1,m))],pending=fail)
                def span(r):return [str(min(Q(v[0]) for v in r)),str(max(Q(v[1]) for v in r))]
                return dict(rho=str(port),turn=[str(Q(j,m)),str(Q(j+1,m))],raw_turn=[str(l),str(r)],
                        six=[[span([v['six'][a][b] for v in pp]) for b in range(3)] for a in range(6)],
                        normal=[span([v['outward'][b] for v in pp]) for b in range(3)],
                        base_f=span([v['base_f'] for v in pp]),bend=span([v['bend'] for v in pp]),
                        target=pp[0]['target'],center=[fq(z) for z in pc.center],Gamma=fq(pc.Gamma),
                        guaranteed_for_whole_turn_sector=True,floating_spline_not_certified_here=True)
            z=book.unit('each_complete_contiguous_true_port_sector',[token,n,m,str(port),j],reduce)
            prior[k]=dict(covered='pending' not in z,turn=z['turn'],pending=z.get('pending',[]))
            save()
    return prior

def compare_registered_points(W,params,cfg,prior,save):
    import numpy as np
    n=cfg['certified_panels'];count=cfg['certificate_point_angles']
    pc,token=load_cover(W.book,params,n)
    for rr in (Q(477,1000),Q(503,1000)):
        p=2*np.pi*np.arange(count)/count;rad=np.full(p.shape,float(rr))
        F=W.read(params,rad,p,'band')['six']
        for j in range(count):
            key=str(rr)+'/'+str(j)+'/'+str(count)
            if key in prior:continue
            t=Q(j,count)
            def run():
                try:return pc.marked(rr,t,32)
                except (ArithmeticError,ValueError) as err:return dict(unresolved=str(err))
            row=W.book.unit('outward_six_jets_at_a_literal_rational_marked_port',[token,n,str(rr),str(t)],run)
            if 'unresolved' in row:prior[key]=row;save();continue
            def compare():
                bounds=[]
                for k,each in enumerate(row['six']):
                    area=[]
                    for c,(aa,bb) in enumerate(each):
                        q=Q.from_float(float(F[j,k,c]));lo=Q(aa);hi=Q(bb)
                        area.append([str(max(lo-q,q-hi,0)),str(max(abs(lo-q),abs(hi-q)))])
                    bounds.append(area)
                return dict(actual_float=F[j],absolute_debit=bounds,
                            target_is_exact_rational_rho_and_turn=[str(rr),str(t)])
            out=W.book.unit('true_vs_floating_same_port_label_and_all_six_three_components',
                            [W.tag(params),n,str(rr),str(t)],compare)
            prior[key]=dict(max_upper=str(max(Q(v[1]) for z in out['absolute_debit'] for v in z)))
            save()

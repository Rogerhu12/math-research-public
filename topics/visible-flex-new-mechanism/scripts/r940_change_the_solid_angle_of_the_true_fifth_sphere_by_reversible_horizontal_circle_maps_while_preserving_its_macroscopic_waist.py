"""Change the material solid angle of a retained closed fifth sphere by exact horizontal circle maps."""
from pathlib import Path
from fractions import Fraction
from math import comb
import json,sys
import numpy as np
from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import (
    Jmul,Jfun,Jinv,RadialFields,RadialAudit,FiberWorld,FiberRoutes,AnchorField,PhysicalHeight,HeightProfile,
    DiskWorld,make_fields,restore,bank,at,TIMES,TAU,tensor,WaistContacts,boundary_path_envelope,
    ReturnedPaths,joint_direction,sphere_angle_integrals)
from r940_correct_the_attained_radial_world_by_both_finite_squared_radius_metric_blocks_and_test_the_real_closed_cap import (
    SquaredField,SquareWorld,FixedRoutes,ZeroField)

def power(a,n):
    b=np.zeros_like(a);b[:,0]=1.
    for _ in range(n):b=Jmul(b,a)
    return b

def bernstein(a,n):
    b=-a.copy();b[:,0]+=1.
    return [comb(n,i)*Jmul(power(a,i),power(b,n-i)) for i in range(n+1)]

class Circles:
    def __init__(self,L,outer,h,narrow):
        self.L=(float(L),float(outer));self.h=float(h);self.top=self.h+narrow;self.m=12;self.n=4*self.m
    def basis(self,Z):
        X,Y,H=[Z[:,:,j] for j in range(3)]
        ss=Jmul(X,X)+Jmul(Y,Y);zz=Jmul(H,H);rr=ss+zz;out=np.zeros((len(Z),6,2*self.m))
        for k,L in enumerate(self.L):
            keep=(rr[:,0]<L*L)&(zz[:,0]>self.h**2)
            if not np.any(keep):continue
            aa=ss[keep]/(L*L);b=rr[keep]/(L*L);h=zz[keep]/(L*L)
            u=zz[keep].copy();u[:,0]-=self.h**2;u/=self.top**2-self.h**2
            t=u[:,0].clip(0.,1.)
            zcut=Jfun(u,t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t))
            t=1-b[:,0];rcut=Jfun(b,t**3,-3*t*t,6*t)
            factor=Jmul(zcut,rcut)/L;F=bernstein(aa,3);G=bernstein(h,2)
            for i in range(4):
                for j in range(3):out[keep,:,k*self.m+3*i+j]=Jmul(factor,Jmul(F[i],G[j]))
        return out
    def columns(self,Z):
        W=self.basis(Z);x=Z[:,:,0];y=Z[:,:,1];xx=Jmul(x,x);yy=Jmul(y,y);xy=Jmul(x,y)
        vals=np.zeros((*Z.shape,self.n))
        vals[:,:,0,::2]=2*Jmul(yy[:,:,None],W);vals[:,:,1,::2]=-2*Jmul(xy[:,:,None],W)
        vals[:,:,0,1::2]=-2*Jmul(xy[:,:,None],W);vals[:,:,1,1::2]=2*Jmul(xx[:,:,None],W)
        return vals
    def transform(self,Z,c):
        W=self.basis(Z);a=W@c[::2];b=W@c[1::2]
        x=Z[:,:,0];y=Z[:,:,1];ss=Jmul(x,x)+Jmul(y,y)
        U=Jmul(a,x)+Jmul(b,y);U[:,0]+=1.;V=Jmul(a,y)-Jmul(b,x)
        vx=x+Jmul(ss,a);vy=y+Jmul(ss,b)
        inv=Jinv(Jmul(U,U)+Jmul(V,V));xx=Jmul(Jmul(vx,U)+Jmul(vy,V),inv)
        yy=Jmul(Jmul(vy,U)-Jmul(vx,V),inv)
        return np.stack((xx,yy,Z[:,:,2]),axis=2)
    def proof(self,c):
        # Positive Bernstein weights sum to at most one in each radial layer.
        def normup(pair):
            a,b=(Fraction.from_float(float(x)) for x in pair)
            return abs(a)+abs(b)
        bound=max(sum(max(normup(pair) for pair in layer) for layer in row.reshape(2,self.m,2)) for row in c)
        return dict(admissible=bool(bound<1 and np.all(c[0,2*self.m:]==0.)),
                    all_times_horizontal_circle_parameter_upper=str(bound),
                    orientation_derivative_lower=str((1-bound)/(1+bound)) if bound<1 else None)

class ClosedCircleAudit(RadialAudit):
    def pole_jet(self,t):return self.W.actual_pole(float(t))

def attach(V,field,coeff):
    new=SquareWorld(V,field,coeff)
    new.actual_pole=lambda t:field.transform(V.actual_pole(t)[None],at(t,coeff))[0]
    return new

def main(root,aux,out):
    from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import support_center
    def read(name):return json.loads(next(aux.rglob(name)).read_text())
    initial,rim,_,tab,_=restore(root,aux)
    h=read('one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json')
    f=read('initial_convex_fibers_and_true_two_sided_control_of_every_relative_gram.json')
    r=read('angular_radial_actual_fifth_waist_world_and_its_induced_initial_metric.json')
    s=read('squared_radius_correction_of_the_attained_actual_fifth_sphere.json')
    if any('independent' not in item for item in (h,f,r)):raise ValueError('missing attained independent physical input')
    co=np.array(h['world_coefficients']);ext=make_fields(initial,rim,np.array(h['angular_controls']),h['waist_extension_order'])[0]
    base=DiskWorld(initial,co,ext,h['waist_extension_sigma'])
    shape=PhysicalHeight(base,HeightProfile(np.array(h['height_breaks']),h['degree']),np.array(h['coef']))
    anchors=AnchorField(lambda xy:shape.any(0.,xy).z,f['collar_height'],np.asarray(f['anchor_material']))
    fibers=FiberWorld(shape,anchors,np.asarray(f['coef']))
    low,high=r['physical_height_windows'][-1];pr=r['proof'];cap=Fraction(pr['diameter_upper'])
    if not pr['admissible']:raise ArithmeticError('inward initial ball is uncertified')
    bank.RNEW=max(bank.RNEW,np.nextafter(float(cap/10),np.inf))
    rad=RadialFields(r['support_radii'][0],r['protected_height'],Fraction(pr['initial_radius_upper']),cap,(low,high-low,r['near_waist_focal_witness']))
    rad.windows=tuple(tuple(v) for v in r['physical_height_windows']);rad.amplitude=tuple(r['amplitudes'])
    rad.angular_rate=tuple(r['angular_rates']);rad.e=np.asarray(r['angular_directions'])
    c=np.asarray(r['coef'])
    if rad.proof(c)!=pr:raise ArithmeticError('mismatched radial coordinates')
    chosen='radial';parent=FiberWorld(fibers,rad,c);reference=r['independent'];start_kept=r['kept']
    if s.get('independent_successor'):
        d=np.asarray(s['direction']);gamma=np.asarray(s['time_amplitudes']);F=SquaredField(rad)
        if not np.array_equal(c,np.asarray(s['real_raw_coefficients'])) or not F.certificate(c,d,gamma)['admissible']:raise ArithmeticError('mismatched attained squared-radius coordinates')
        parent=SquareWorld(fibers,F,np.c_[c,gamma[:,None]*d]);reference=s['independent'];start_kept=s['kept'];chosen='independently accepted squared radius'
    A0=RadialAudit(parent,5,11,.441);parent.actual_pole=A0.pole_jet
    hidden_h=min(v[0] for v in rad.windows);iniL=float(Fraction(pr['inner_support_radius']))
    field=Circles(iniL,rad.L[-1],hidden_h,max(.018,high-low))
    zero=np.zeros((len(TIMES),field.n));kept={}
    for t,y,v in start_kept:
        if y<1:kept.setdefault(t,set()).add((y,v))
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    out.mkdir(exist_ok=True);file=out/'actual_solid_angle_changes_from_reversible_horizontal_circle_maps_on_the_complete_fifth_sphere.json'
    rec=dict(actual_parent=chosen,inherited_relative_metric_and_geometry=reference,waist_dead_height=hidden_h,
             transition_top=field.top,active_radii=field.L,diameter_upper=str(cap),layers=[],trials=[])
    def save():
        rec['kept']=[[t,*p] for t,v in kept.items() for p in sorted(v)]
        file.write_text(json.dumps(rec))
    save()
    rng=np.random.default_rng(387714);p=np.c_[rng.uniform(.003,.998,97),rng.random(97)];v=rng.uniform(-.13,.13,field.n)
    old=parent.any(.619,p).z;new=field.transform(old,v);back=field.transform(new,-v)
    norm=lambda z:sum(Jmul(z[:,:,i],z[:,:,i]) for i in (0,1))
    rev=float(np.max(abs(back-old)/(1+abs(old))));invar=float(np.max(abs(norm(new)-norm(old))/(1+abs(norm(old)))))
    dc=field.columns(old)@v;step=3e-6
    measured=(field.transform(old,step*v)-field.transform(old,-step*v))/(2*step)
    jac=float(np.max(abs(measured-dc)/(1+abs(dc))))
    rec['actual_world_jet_inverse_invariant_and_derivative_errors']=[rev,invar,jac]
    if not np.all(np.isfinite([rev,invar,jac])) or max(rev,invar)>4e-10 or jac>6e-7 or np.max(abs(dc[:,0]))<1e-7:
        raise ArithmeticError(('actual horizontal circle jets, inverse, or displacement',rev,invar,jac))
    save()
    def audit(V,nr,nu,ns,order,es,foot):
        route=FixedRoutes(V,ZeroField(),data,order);graph=route.graph(V,data)
        A=ClosedCircleAudit(V,nr,nu,.441);E=bank.MatrixEnergy(V,*es)
        times=np.unique(np.r_[TIMES,np.linspace(0.,1.,ns),tab['time']])
        q=A.aggregate(np.zeros_like(co),times,graph,E,kept,True,foot)
        y,v=np.meshgrid(np.unique(np.r_[.0005,.007,.017,.053,.119,.179,.31,.47,.699,.89,.979,.997,(np.arange(nr)+.39)/nr]),(np.arange(nu)+.273)/nu,indexing='ij')
        xy0=np.c_[y.ravel(),v.ravel()];centers=[];worst=-np.inf;all_cyl=None
        for t in times:
            t=float(t);ad=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((xy0,ad[ad[:,0]<1.]))
            z=V.any(t,xy).z;wc=WaistContacts(V,t,[],V.sigma,2*nu+1,tensor,bank.RNEW)
            val,lower,*_=wc.price(z,np.zeros((*z.shape,0)));idx=np.unravel_index(np.argmax(val),val.shape)
            if val[idx]>worst:worst=float(val[idx]);all_cyl=[t,(-1,1)[idx[0]],xy[idx[1]].tolist(),worst,float(lower[idx])]
            sc=support_center(V,A,t,z,xy,nu);sc['time']=t;centers.append(sc)
            S=kept.setdefault(t,set())
            if sc.get('worst_cap_material') is not None:S.add(tuple(sc['worst_cap_material']))
            for j in np.argsort(val.max(axis=0))[-3:]:S.add(tuple(xy[j]))
            for body in (V,V.parent,shape,base):body.cache.clear()
        before=q['contact'];q['contact']=max(before,worst);q['score']+=1.5*(q['contact']-before)
        q['sampled_support_centers']=centers;q['all_cylinder']=all_cyl
        ReturnedPaths(V,ZeroField(),aux).record(q,np.zeros(1))
        return q,graph
    cur,_=audit(parent,31,93,15,10,(16,39),7);rec['matched_working_parent']=cur;save()
    for j in range(3):
        parent.returned_paths=ReturnedPaths(parent,field,aux)
        route=FiberRoutes(parent,field,data,10);lo=np.full_like(zero,-.2);hi=-lo;lo[0,2*field.m:]=0.;hi[0,2*field.m:]=0.
        proposal,guide=joint_direction(parent,field,zero,route,data,kept,max(.003,.82*cur['gram']),.17,(lo,hi),cur['sampled_support_centers'])
        rec['last_full_world_linearization']=guide;save()
        if proposal is None or np.max(abs(proposal))<=1e-11:break
        improved=False
        for factor in (1.,.5,.25,.125,.0625):
            cnew=factor*proposal;proof=field.proof(cnew)
            if not proof['admissible']:continue
            V=attach(parent,field,cnew);q,P=audit(V,31,93,15,10,(16,39),7)
            row=dict(iteration=j,factor=factor,coef=cnew.tolist(),gram=q['gram'],focus=q['focus'],contact=q['contact'],
                     network=q['network_peak'],energy=q['energy_peak'],score=q['score'],worst_focal=q['worst_focal'],circle_certificate=proof)
            rec['trials'].append(row);save()
            if q['score']<cur['score']-2e-6 and q['gram']<cur['gram']-1e-7 and q['focus']<=cur['focus']+.0003 and q['contact']<=cur['contact']+.0003:
                cur=q;parent=V;rec['layers'].append(row);rec['current_working_world']=q;save();improved=True;break
        if not improved:break
    if not rec['layers']:
        rec['unresolved']='no changed angular world passed the complete operating gates';save();return
    q,P=audit(parent,63,195,35,18,(27,71),21);rec['independent']=q;save()
    rec['independent_successor']=bool(q['score']<reference['score']-2e-6 and q['gram']<reference['gram']-1e-7 and q['focus']<=reference['focus']+.0003 and q['contact']<=reference['contact']+.0003)
    rec['all_waist_paths']=boundary_path_envelope(P,rim,parent)
    try:rec['full_solid_angle_integrals']=sphere_angle_integrals(parent)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:rec['full_solid_angle_integrals']={'unresolved':str(exc)}
    save()
    print('ATTAINED CIRCLE LAYERS AND INDEPENDENT FULL RAY WORLD',len(rec['layers']),q['gram'],q['focus'],q['contact'],q['network_peak'],q['energy_peak'],flush=True)

if __name__=='__main__':main(*(Path(p) for p in sys.argv[1:4]))

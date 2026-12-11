"""Enclose the normal projection of the actual analytic parallel spheres before comparing their marked periods."""
import itertools,math,json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_certify_the_complete_time_tube_and_the_new_material_clock_of_three_analytic_reciprocal_spheres import ThreeWorlds,unit,vec,frame,cross,dot,norm,dy
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import evalc
from r940_enclose_the_two_admissible_period_forms_on_the_literal_marked_polyhedral_spheres import matrix


def sub(a,b):return [x-y for x,y in zip(a,b)]
def triple(a,b,c):return dot(a,cross(b,c))
def unit_normal(face):return unit(cross(sub(face[1],face[0]),sub(face[2],face[0])))


def projection(world,data,ctrl,phase,path,param,r):
    z=np.load(path);f=z['sphere_faces'];nh=z['spherical_vertices'];yhat=[vec(v) for v in z['sphere_positions']]
    directions=[unit(vec(a)) for a in nh]
    for i,j in zip(z['ordered_mark_vertices'],param['indices']):directions[i]=unit(vec(data[phase]['marks'][j]))
    j=max(0,phase-1);th=arb.pi() if phase==0 else arb(0)
    pars=[]
    for name,k in [('scale',2),('offset',3)]:
        v=evalc([dy(t) for t in ctrl[f'{name}_{j}']],th);err=dy(ctrl[f'errors_{j}'][k]);pars.append((v-err).union(v+err))
    s,d=pars if phase else [arb(1),arb(0)]
    d=d+arb('-.133');x=[];N=[]
    for p in directions:
        i=min(range(3),key=lambda k:abs(float(p[k].mid())));E,F=frame(p,i);a,b,c,*_=world.eval(p,i)[phase]
        w=(a*a+b*b+c*c).sqrt()
        x.append([k/a for k in p]);N.append([(a*k+b*e+c*z)/w for k,e,z in zip(p,E,F)])
    K=arb(1);H=arb(0);degree=0;worst=None
    ray=vec([1.,.12345678,.24681234])
    for it,ids in enumerate(f):
        i0,i1,i2=ids;hats=[yhat[i] for i in ids];nor=unit_normal(hats);lo=[]
        for j0,j1 in [(i0,i1),(i0,i2),(i1,i2)]:
            lo.append([s*(a-b)+d*(c-e) for a,b,c,e in zip(x[j1],x[j0],N[j1],N[j0])])
        hh=max(norm(edge).upper() for edge in lo);H=max(H,hh)
        if not hh<r: return None,dict(failure='edge',face=it,h=str(hh))
        vv=sub(hats[1],hats[0]);ww=sub(hats[2],hats[0]);sig=norm(cross(vv,ww))/(dot(vv,vv)+dot(ww,ww)).sqrt()
        err=sum(abs(q).upper()**2 for v in (sub(lo[0],vv),sub(lo[1],ww)) for q in v).sqrt()
        zeta=err/sig
        if not zeta<arb('.4'):return None,dict(failure='relative face jet',face=it,zeta=str(zeta))
        md=r-(r*r-hh*hh/3).sqrt();theta=arb(0)
        for a in ids:
            assert dot(nor,N[a])>0
            angle=norm(cross(nor,N[a]))
            theta=max(theta,angle.asin().upper())
        theta+=(zeta/(1-zeta)).asin()+2*((hh/arb(3).sqrt()+md)/(2*r)).asin()
        if not theta<arb.pi()/2: return None,dict(failure='normal angle',face=it,theta=str(theta))
        k=(1+md/r)/((1-md/r)*theta.cos())*(1+zeta)/(1-zeta)
        if k.upper()>K:K=k.upper();worst=it
        # Validate true degree one of the parameter-direction triangulation on an actual generic ray.
        P=[directions[a] for a in ids];assert triple(*P)>0
        inside=[triple(P[a],P[(a+1)%3],ray) for a in range(3)]
        if all(z>0 for z in inside):degree+=1
        else:assert any(z<0 for z in inside)
        # Every physical triangle is radially homotopic to this parameter triangle, and away from the center even after projection.
        for a in ids:
            for b in ids:assert s*dot(x[a],directions[b])+d*dot(N[a],directions[b])>md
    assert degree==1
    return K,dict(faces=len(f),max_edge=str(H),projection_dilatation=str(K),index=worst,degree=degree)


def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    data=[np.load(next(root.rglob(f'analytic-reciprocal-sphere-6-{j}.npz'))) for j in range(3)]
    ctr=np.load(next(root.rglob('all-time-area-mean-scale-offset-cosine-polynomials.npz')));world=ThreeWorlds(data,6)
    D=json.loads(next(root.rglob('directed-registered-paths.json')).read_text())
    # The physical object in question has delta=-.133. Its own initial diameter is enclosed upstream.
    r=arb(q['conditional_radius']);assert arb(D['diameters'][0]).lower()/10>r
    reps=[];Hs=[];Ks=[];files=sorted(root.rglob('balanced-sphere-periods-phase-*.npz'))
    assert len(files)==2
    for path in files:
        phase=int(path.stem.split('-')[-1]);params=np.load(next(root.rglob(f'actual-linear-period-loads-{phase}.npz')))
        H,rep=matrix(path);K,k=projection(world,data,ctr,phase,path,params,r)
        print('TRUE SMOOTH TRIANGULAR TRANSFER',phase,k,flush=True)
        if K is None:
            (out/'unresolved-projection.json').write_text(json.dumps(k));return
        Hs.append(H);Ks.append(K);reps.append(dict(period=rep,projection=k))
    A,B,C=Hs[0];D,E,F=Hs[1];det=D*F-E*E;prod=Ks[0]*Ks[1]
    def excludes(c):
        b=c*prod*det
        num=math.ceil(float((b*max(A,C)*(D+F)/det).sqrt().upper())+1e-8)
        maxnorm=(num+1)**2*det/(D+F);assert maxnorm>b*max(A,C)
        cols=list(itertools.product(range(-num,num+1),repeat=2))
        bank=[]
        for v in cols:
            a,k=v;z=a*a*D+2*a*k*E+k*k*F
            if z.lower()<=max(b*A,b*C).upper():bank.append((a,k,z))
        for a,k,qa in bank:
            for l,d,qb in bank:
                if abs(a*d-l*k)!=1:continue
                h=b*A-qa;j=b*C-qb
                if h<0 or j<0:continue
                g=b*B-(a*l*D+(a*d+k*l)*E+k*d*F)
                if not h*j-g*g<0:return False
        return True
    den=1000000;lo=den;hi=den+1
    if excludes(arb(1)):
        hi=2*den
        while excludes(arb(hi)/den):hi*=2
        while hi-lo>1:
            m=(lo+hi)//2
            if excludes(arb(m)/den):lo=m
            else:hi=m
    c=arb(lo)/den
    result=dict(reports=reps,conditional_radius=str(r),forbidden_lambda=(str(c) if lo>den else None),epsilon_floor=str((c-1)/(c+1)))
    print('SMOOTH FOUR LABEL COMMON METRIC TEST',json.dumps(result),flush=True)
    (out/'directed-smooth-four-mark-energy-test.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()

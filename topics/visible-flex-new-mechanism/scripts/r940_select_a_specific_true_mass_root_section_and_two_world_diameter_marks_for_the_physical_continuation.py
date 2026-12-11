"""Select a literal time on the earlier root path and enclose its actual diameter and both chosen marks."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist
from scipy.optimize import minimize
from flint import arb,ctx
import r940_test_the_full_tube_of_the_actual_terminal_spherical_shape_changes_over_their_complete_interpolation as full
import r940_enclose_the_two_endpoint_diameters_and_signed_rigid_witnesses_for_the_new_595_segment_thick_spherical_motion as price
first=full.first;e=price.e;mass=full.mass;dy=mass.dy

def refine(model,c,n):
    x=n/(model.tab(n)[0]@c)[:,None]
    i=np.argmax(np.linalg.norm(x-x[0],axis=1))
    for k in range(5):j=np.argmax(np.linalg.norm(x-x[i],axis=1));i,j=j,i
    a,b=n[i],n[j];E,F=first.joint.local_frame(n[[i,j]])
    def nodes(v):
        z=np.array([a+E@v[:2],b+F@v[2:]]);return z/np.linalg.norm(z,axis=1)[:,None]
    def fun(v):
        z=nodes(v);v0=model.tab(z)[0]@c;return -np.linalg.norm(z[0]/v0[0]-z[1]/v0[1])
    sol=minimize(fun,np.zeros(4),method='L-BFGS-B',bounds=[(-.22,.22)]*4,options=dict(maxiter=48,ftol=1e-15))
    return -sol.fun,nodes(sol.x)
def point(v,C,axes,s,d):
    z=e.unit([dy(x) for x in v]);u,g=e.sphere_field(z,axes,C);w=(u*u+sum(y*y for y in g)).sqrt()
    return [s*x/u+d*(u*x+y)/w for x,y in zip(z,g)]
def moment_window(X,V,low,high):
    """Interpolate seven independently enclosed real integrals in the small actual beta window."""
    mid=(low+high)/2;half=(high-low)/2
    assert half>0
    center=X+mid*V;um,W,Ma=price.m.limits(center,96);_,Wv,Av=price.m.limits(V,96)
    eta=arb(64);e0=dy(half)*33*dy(Wv);am=dy(Ma)+dy(half)*33*dy(Av)
    low_u=dy(um)-e0;den=dy(um)**2-2*dy(W)*e0-e0**2
    assert low_u>0 and den>0
    w=dy(W)+e0;maj=[4*arb.pi()*w/low_u**3,2*arb.pi()*am*(2+w*w/den)/low_u**2]
    values=[];T=[]
    for k in range(7):
        th=arb.pi()*(2*k+1)/14;bt=dy(mid)+dy(half)*th.cos();b=float(bt.mid())
        vals,_,_=price.true_moments(X+b*V)
        # The physical beta sample is rounded once. Cauchy's estimate on a disk of radius half around each real node covers this.
        vals=[z+arb(0,1)*(maj[j]*abs(bt-dy(b))/dy(half)+arb('2e-7')) for j,z in enumerate(vals)]
        values.append(vals);T.append([(th*l).cos() for l in range(7)])
    cf=[[sum(values[k][j]*T[k][l] for k in range(7))*(1 if l==0 else 2)/7 for l in range(7)] for j in range(2)]
    er=[4*m*eta**(-7)/(1-1/eta)+arb('1e-7') for m in maj]
    def result(B):
        t=(B-dy(mid))/dy(half)
        # Our evaluation interval can exceed the node mapping by rounding at its endpoint. The interpolation tail is bounded on a slightly larger ellipse as well.
        return [e.ceval(c,t)+arb(0,1)*2*z for c,z in zip(cf,er)]
    return result

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=160
    get=lambda name:np.load(next(root.rglob(name)))
    cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ar=get('analytic-reciprocal-sphere-6-0.npz')['axes'];ax=[[dy(x) for x in row] for row in ar];v=cur['donor'];cc=cur['coeff']
    st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    m=first.joint.Model(6);m.centers=list(np.split(ar,np.cumsum([2*j+1 for j in range(6)])))
    a,w=first.joint.quad(64);rg=first.last.RawGeometry(ar,a);X=rg.B@cc[0];_,_,A,M,_=first.geo.moments(X,np.zeros_like(X),rg.B@v,w,0.,0.,True)
    refnum=[M,M*M-4*np.pi*A];raw=first.joint.sphere(3)[0];G=m.tab(raw)[0];delta=float(bal['offset'])
    seed=[];pool=[]
    for ii,row in enumerate(st):
        j=int(row[0]);t=row[1];base=(1-t)*cc[j]+t*cc[min(j+1,len(cc)-1)];c0=base+row[2]*v;X=rg.B@c0
        _,_,A,M,_=first.geo.moments(X,np.zeros_like(X),rg.B@v,w,0.,0.,True)
        s=np.sqrt(refnum[1]/(M*M-4*np.pi*A));d=delta+(refnum[0]-s*M)/(4*np.pi)
        dist=pdist(raw/(G@c0)[:,None]).max();D=s*dist+2*d
        pool.append([abs(D-q['target']+.012),ii,j,t,s,d,D])
    for _,ii,j,t,s,d,D in sorted(pool)[:48]:
        row=st[ii];c0=(1-t)*cc[j]+t*cc[min(j+1,len(cc)-1)]+row[2]*v;D,z=refine(m,c0,raw);D=s*D+2*d
        seed.append([abs(D-q['target']),ii,j,t,D,z])
    inp=mass.build_samples(ar,np.vstack((cc,v)));fun,ref,_,_,_,_,_=e.endpoint(inp,0,st[0,3:5],1536,32)
    trial=[];chosen=None
    for _,ii,j,t,D,z in sorted(seed,key=lambda x:x[0])[:q['attempts']]:
        row=st[ii];B=dy(float(row[3])).union(dy(float(row[4])));mid=float(B.mid())
        # All source polynomial coefficients at the raster are affine in t at the two saved knots.
        C=[(1-dy(t))*dy(x)+dy(t)*dy(y)+B*dy(k) for x,y,k in zip(cc[j],cc[min(j+1,len(cc)-1)],v)]
        X=(1-t)*inp[:,:,j]+t*inp[:,:,min(j+1,len(cc)-1)];Vs=inp[:,:,-1]
        fun=moment_window(X,Vs,float(row[3])-3e-12,float(row[4])+3e-12)
        di,H=price.raw_diam(X+mid*Vs,q['diameter_n'])
        ul=price.m.limits(X+mid*Vs,96)[0];dv=price.m.limits(Vs,96)[1];db=max(abs(B.lower()-dy(mid)),abs(B.upper()-dy(mid)))
        dep=2*db*dy(dv)/(dy(ul)*(dy(ul)-db*dy(dv)))+arb('2e-8')
        di=di+arb(0,1)*dep;si=[];dd=[];dias=[]
        for l,h in zip(np.linspace(row[3],row[4],129)[:-1],np.linspace(row[3],row[4],129)[1:]):
            aa,mm=fun(e.box(l-1e-12,h+1e-12));s=(ref[1]/(mm*mm-4*arb.pi()*aa)).sqrt();d=dy(delta)+(ref[0]-s*mm)/(4*arb.pi())
            si.append(s);dd.append(d);dias.append(s*di+2*d)
        band=lambda arr:min(x.lower() for x in arr).union(max(x.upper() for x in arr))
        Diam=band(dias);S=band(si);Doff=band(dd)
        p0=point(z[0],C,ax,S,Doff);p1=point(z[1],C,ax,S,Doff)
        lo,hi=first.fixed.chord(p0,p1);terminal=arb('3.219369981008139622');signed=(lo-terminal)/2;img=(Diam.lower()-arb('7.739208'))/2
        ok=Diam.upper()<arb('8.08') and signed>arb('.3')*Diam.upper() and img>0
        result=dict(station=int(ii),interval=int(j),local_time=float(t),diameter=str(Diam),initial_chord=str(lo),delta=str(signed),image_gap=str(img),delta_over_initial_upper=str(signed/Diam.upper()),signed_margin=str(signed-arb('.3')*Diam.upper()),accepted=bool(ok),initial_directions=z.tolist(),beta=[float(row[3]),float(row[4])],s=str(S),d=str(Doff),coordinates=[[str(y) for y in s] for s in (p0,p1)])
        trial.append(result);print('DIRECTED TRUE INITIAL STATION AND BOTH PHYSICAL INITIAL MARKS',ii,j,t,str(Diam),str(lo),str(signed),str(img),bool(ok),flush=True)
        if ok:chosen=result;break
    (out/'a-concrete-initial-mass-station-and-two-physical-macro-marks.json').write_text(json.dumps(dict(chosen=chosen,trials=trial)))
if __name__=='__main__':main()

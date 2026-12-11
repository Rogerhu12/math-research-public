"""Enclose actual focal witnesses and the complete tube on a new physical edge between the two-integral endpoints."""
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb, ctx
import r940_restore_the_exact_area_and_mean_curvature_through_the_forty_two_physical_sphere_changes as restored

initial = restored.initial
full = initial.full
mass = full.mass
dy = mass.dy


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return [x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]


def section_values(ray, coefficients, axes, scale, offset):
    """One literal normalized ray. The Legendre value and both derivatives refer to the same enclosed argument."""
    n = initial.e.unit([dy(v) for v in ray])
    seed = [arb(0), arb(1), arb(0)] if abs(ray[2]) > .8 else [arb(0), arb(0), arb(1)]
    e = initial.e.unit(cross(seed,n)); f = cross(n,e)
    u,g,h,a,b,c = [arb(0) for _ in range(6)]
    for i, (weight, axis) in enumerate(zip(coefficients, axes)):
        degree = int(np.sqrt(i))
        t = dot(n,axis); x=dot(e,axis); y=dot(f,axis)
        old=(arb(1),arb(0),arb(0)); cur=(t,arb(1),arb(0))
        if degree==0:
            z,d,dd=old
        else:
            for k in range(1,degree):
                p,v,vv=cur
                ans=(((2*k+1)*t*p-k*old[0])/(k+1),
                     ((2*k+1)*(p+t*v)-k*old[1])/(k+1),
                     ((2*k+1)*(2*v+t*vv)-k*old[2])/(k+1))
                old,cur=cur,ans
            z,d,dd=cur
        q=z-t*d
        u+=weight*z;g+=weight*d*x;h+=weight*d*y
        a+=weight*(q+dd*x*x);b+=weight*dd*x*y;c+=weight*(q+dd*y*y)
    x=g/u;y=h/u;v=1+x*x+y*y
    tr=(a+c-(a*x*x+2*b*x*y+c*y*y)/v)/v.sqrt()
    gap2=tr*tr-4*(a*c-b*b)/v**2
    if not gap2>0:return None
    gap=gap2.sqrt();kp=(tr+gap)/2;km=(gap-tr)/2
    return [scale/kp+offset if kp>0 else None,scale/km-offset if km>0 else None,scale/(u*v.sqrt())+offset]


def certify_region(V, L, H, levels, cap, rules):
    probe=mass.WorldGrid.axes(None,192,False,False)
    ms=np.max([mass.bounds(mass.grid(field,probe),96) for field in V],axis=0)+1e-7
    n=levels[0];cells=np.arange(2*n*n);records=[]
    for level,n in enumerate(levels):
        if not len(cells):break
        if level:
            a=2*(cells//n);b=2*(cells%n)
            cells=np.stack([(a+k)*2*n+b+l for k in (0,1) for l in (0,1)],axis=1).ravel()
        if n not in rules:rules[n]=mass.WorldGrid.axes(None,2*n,False,False)
        a=cells//(2*n);b=cells%(2*n)
        ids=np.stack([(a+k)*2*n+(b+l)%(2*n) for k in (0,1) for l in (0,1)],axis=1)
        vs,inv=np.unique(ids.ravel(),return_inverse=True)
        arr=np.array([full.cert.sample.sparse_grid(rules[n],vs,v,n) for v in V])
        bad,gaps=full.region(arr,inv.reshape(-1,4),ms,L,H,n)
        records.append([n,len(cells),len(bad),*map(float,gaps)]);cells=cells[bad]
        if n>=768 and len(cells)>cap:break
    return records,cells,n


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda name:np.load(next(root.rglob(name)))
    old=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz')
    obj=np.load(next((root/'object').rglob('actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz')))
    contacts=np.load(next((root/'object').rglob('actual-physical-curvature-contact-addresses.npz')))['points']
    ini=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    axes=obj['axes'];assert np.array_equal(axes,old['axes'])
    Xold=mass.build_samples(axes,np.vstack((ini['coeff'],ini['donor'])))
    _,ref,_,_,_,_,_=initial.e.endpoint(Xold,0,st[0,3:5],1536,32)
    baseoff=dy(float(bal['offset']))
    def parameters(A,M):
        s=(ref[1]/(M*M-4*arb.pi()*A)).sqrt()
        return s,baseoff+(ref[0]-s*M)/(4*arb.pi())
    # Directly connect the certified endpoint of the old forty-two-edge path to the literal new endpoint.
    # The optimization iterates are not treated as a certified physical movie.
    raw0=old['coeff'][-1];raw1=obj['physical'][-1];basis=mass.build_samples(axes,np.stack((raw0,raw1,obj['physical'][0])))
    fields=[basis[:,:,i] for i in range(3)];axis=[[dy(q) for q in row] for row in axes]
    done=[];leaves=[];rules={};radius=arb('0.80762')
    for label,c,F in [('four-step parent',obj['physical'][0],fields[2]),('new endpoint',raw1,fields[1])]:
        (A,M),n,err=initial.price.true_moments(F);s,d=parameters(A,M)
        vals=[section_values(ray,[dy(t) for t in c],axis,s,d) for ray in contacts]
        small=[min(((float(row[j].upper()),i,str(row[j])) for i,row in enumerate(vals) if row is not None and row[j] is not None),default=(1e9,-1,'')) for j in range(3)]
        print('DIRECTED ACTUAL CONTACTS',label,small,flush=True)
        done.append(dict(label=label,contact=small,scale=str(s),offset=str(d)))
    def solve_cell(tag,lo,hi,s,d):
        L=float(((d-radius)/s).lower())-1e-9;H=float(((d+radius)/s).upper())+1e-9
        V=[(1-x)*fields[0]+x*fields[1] for x in (lo,hi)]
        records,cells,n=certify_region(V,L,H,cfg['levels'],cfg['cap'],rules)
        done.append(dict(cell=tag,time=[lo,hi],scale=str(s),offset=str(d),records=records))
        if len(cells):
            f=np.r_[0,np.flatnonzero(np.diff(cells)!=1)+1];e=np.r_[f[1:],len(cells)]
            leaves.extend((tag,n,int(cells[i]),int(k-i)) for i,k in zip(f,e))
        print('WHOLE NEW PHYSICAL CELL',tag,lo,hi,n,len(cells),records[-1][3:],flush=True)
        np.savez_compressed(out/'new-physical-bridge-and-all-unresolved-cells.npz',start=raw0,end=raw1,axes=axes,contacts=contacts,leaves=np.array(leaves))
        (out/'directed-endpoint-and-bridge.json').write_text(json.dumps(done))
    # A global endpoint pass is independent of the selected bridge, including all six angles of the raw jet.
    (A,M),_,_=initial.price.true_moments(fields[1]);s,d=parameters(A,M)
    solve_cell(-1,1.,1.,s,d)
    N=cfg['pieces'];K=cfg['boxes']
    for j in range(N):
        a=j/N;b=(j+1)/N;X=(1-a)*fields[0]+a*fields[1];D=(b-a)*(fields[1]-fields[0])
        window,_,_,_=restored.moment_series(X,D)
        for k in range(K):
            t=(arb(k)/K).union(arb(k+1)/K);s,d=parameters(*window(t))
            solve_cell(j*K+k,(j+k/K)/N,(j+(k+1)/K)/N,s,d)
if __name__=='__main__':main()

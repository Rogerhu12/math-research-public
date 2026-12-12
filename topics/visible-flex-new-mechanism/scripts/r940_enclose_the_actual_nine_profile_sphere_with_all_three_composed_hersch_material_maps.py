"""Directed terminal inverse after normalized, projective, boost, and twist layers on a closed sphere."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_the_true_inverse_material_witnesses_and_the_physical_tube_of_the_joined_five_hersch_spheres as proof
import r940_certify_the_material_postmap_and_test_the_actual_quartic_hersch_sphere_for_a_true_interior_focal_obstruction as extra

dot,cross,unit,dy=proof.dot,proof.cross,proof.unit,proof.dy
evaluated,harmonic_bounds,physical_jet_bounds=proof.evaluated,proof.harmonic_bounds,proof.physical_jet_bounds
tube,parent,initial,angular,mass=proof.tube,proof.parent,proof.initial,proof.angular,proof.mass

def mat(A,B):
    return [[dot(row,col) for col in zip(*B)] for row in A]
def ident():
    return [[arb(int(i==j)) for j in range(3)] for i in range(3)]

def expm3(orig):
    A=orig;squarings=0
    while max(float(sum(abs(x) for x in row).upper()) for row in A)>.5:
        A=[[v/2 for v in row] for row in A];squarings+=1
    I=ident();out=ident()
    for k in range(1,49):
        I=[[z/k for z in row] for row in mat(I,A)]
        out=[[x+y for x,y in zip(row,row2)] for row,row2 in zip(out,I)]
    out=[[x+arb(0,'1e-60') for x in row] for row in out]
    for _ in range(squarings):out=mat(out,out)
    return out

def flow_bounds(layers):
    det=arb(1);inv=arb(1)
    for kind,C in layers:
        if kind==0:
            d,b=extra.post_bounds(C)
        else:
            assert kind==1
            s=b0=arb(0);k=[arb(0) for _ in range(5)]
            for row in C:
                row=[dy(x) for x in row]
                s+=extra.spectral(extra.tensor(row[6:11]))
                b0+=dot(row[:3],row[:3]).sqrt()
                k=[a+abs(v) for a,v in zip(k,row[11:])]
            rapid=b0.asinh()
            d=(-3*s-2*rapid).exp();b=(2*s+rapid+sum((v/2).asinh() for v in k)).exp()
        det*=d;inv*=b
    return det,inv

def endpoint_map(kind,row):
    if kind==0:
        st=extra.post_row(row)
        return lambda y:extra.post_value(y,st)
    c=[dy(x) for x in row];U=extra.tensor(c[6:11]);x,y,z=c[3:6]
    skew=[[0,-z,y],[z,0,-x],[-y,x,0]];M=expm3([[U[i][j]+skew[i][j] for j in range(3)] for i in range(3)])
    a=[v/(1+(1+dot(c[:3],c[:3])).sqrt()) for v in c[:3]];aa=dot(a,a)
    axes=[unit([arb(v) for v in w]) for w in ((1,0,0),(0,1,0),(1,1,0),(1,0,1),(0,1,1))]
    def once(y):
        y=unit([dot(r,y) for r in M]);ay=dot(a,y);den=1+aa+2*ay
        y=[((1-aa)*v+2*(1+ay)*w)/den for v,w in zip(y,a)]
        for axis,k in zip(axes,c[11:]):
            tau=k*dot(y,axis);w=cross(axis,y);v=cross(axis,w)
            y=[x+tau.sin()*b+2*(tau/2).sin()**2*d for x,b,d in zip(y,w,v)]
        return y
    return once

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    ctx.prec=192
    base=get('all-time-parametrizations-and-new-physical-mark-witnesses.npz')
    st=get('new-quartic-world-and-positive-postmap-on-the-joined-hersch-sphere.npz')
    for key in ('axes','raw','boost','quaternions'):assert np.array_equal(st[key],base[key])
    kinds=st['layer_kinds'].tolist();assert kinds==[0,1,1]
    detpost,invpost=flow_bounds(zip(kinds,st['layers']))
    endpoint_layers=[endpoint_map(k,C[0]) for k,C in zip(kinds,st['layers'])]
    print('ALL THREE TRUE SPHERICAL LAYERS',kinds,str(detpost),str(invpost),flush=True)
    raw=st['raw'];boost=st['boost'];quats=st['quaternions']
    charts=json.loads(next(root.rglob('the-four-directed-time-and-space-material-intervals.json')).read_text())
    assert len(charts)==4 and all(q[-1][2]>0 for q in charts)
    P=st['physical'];axes=st['axes'];weights=st['weights'];use=np.flatnonzero(weights.max(axis=0)>0)
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    F=mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])));Fa,Fb,Fm=[F[:,:,i] for i in range(3)];F0=F[:,:,-1]
    (A0,M0),_,_=initial.price.true_moments(F0);E0=M0*M0-4*arb.pi()*A0;off=dy(float(bal['offset']))
    scales=[];diams=[];volumes=[]
    for U in (Fa,Fb):
        (A,M),_,_=initial.price.true_moments(U);sc=(E0/(M*M-4*arb.pi()*A)).sqrt();d=off+(M0-sc*M)/(4*arb.pi())
        lower=min(0.,float((d/sc).lower()))-1e-7;upper=max(0.,float((d/sc).upper()))+1e-7
        rec,unresolved,_=tube.bridge.certify_region([U],lower,upper,cfg['spatial'],30000,{})
        assert not len(unresolved),('endpoint parallel transfer',rec[-1])
        size,_=initial.price.raw_diam(U,cfg['diameter_grid']);diams.append(sc*size+2*d);scales.append([sc,d]);volumes.append(parent.volume(U,sc,d,A,M))
    radius=diams[0].upper()/10+arb('1e-7')
    c0,c1=[[[dy(x) for x in row] for row in raw[j]] for j in (0,4)]
    a0,a1=[[dy(x) for x in boost[j]] for j in (0,4)];q0,q1=[unit([dy(x) for x in quats[j]]) for j in (0,4)]
    M,D=harmonic_bounds(c1);a=dot(a1,a1).sqrt()
    inverse=invpost*M*M*D*(1+a)/(1-a)/dy(charts[-1][-1][2]);assert inverse.is_finite()
    n=96;rule=mass.WorldGrid.axes(None,2*n,False,False);G=mass.grid(Fb,rule)
    low,gd,A=physical_jet_bounds(G,mass.bounds(G,n),n);assert low>0
    sc,d=scales[1];world=abs(sc)*(1/dy(low)+dy(gd)/dy(low)**2)+abs(d)*dy(A)/dy(low)
    bank=angular.polynomials(int(len(c1)**.5)-1);axis=[[dy(x) for x in v] for v in axes]
    ph0,ph1=[[dy(v) for v in row] for row in P[:2]];xx=[];yy=[];err=arb(0)
    for i in use:
        n0=unit([dy(x) for x in st['rays'][i]]);n1=unit([dy(x) for x in st['terminal'][i]])
        v=evaluated(n0,c0,a0,q0,bank);w=evaluated(n1,c1,a1,q1,bank)
        for transform in endpoint_layers:w=transform(w)
        chord=sum((v-w)**2 for v,w in zip(v,w)).sqrt()
        err=max(err,chord.upper())
        xx.append(angular.exact_position(n0,ph0,axis,*scales[0]))
        yy.append(angular.exact_position(n1,ph1,axis,*scales[1]))
    assert err<.01
    cost=2*(err/2).asin()*inverse*world
    values=[initial.price.signed(xx,yy,w[use],k)-cost for k,w in zip((1,-1),weights)]
    passes=[bool(x>.3*diams[0].upper()+arb('1e-14')) for x in values]
    print('DIRECTED TRUE INVERSE WITNESSES',len(use),str(err),str(inverse),str(world),str(cost),[str(x) for x in values],flush=True)
    print('DIRECTED PHYSICAL DIAMETERS VOLUMES AND COMPLETE CHARTS',[str(x) for x in diams],[str(x) for x in volumes],str(radius),passes,flush=True)
    ep=dict(diameter=[str(x) for x in diams],volumes=[str(x) for x in volumes],signed=[str(x) for x in values],radius=str(radius),chart=charts,
            inverse_error=str(err),visible_error=str(cost),world_lipschitz=str(world),inverse_lipschitz=str(inverse))
    ep.update(post_jacobian=str(detpost),post_inverse=str(invpost))
    (out/'directed-full-composed-endpoints-of-the-nine-profile-hersch-sphere.json').write_text(json.dumps(ep))
    # All nine physical profiles contribute to the candidate focal addresses. At interior times the floating moment array is a screening calculation.
    extra_indices=st['physical_bernstein_indices'].tolist();assert extra_indices==[1,3,5,7] and len(P)==9
    fields=np.moveaxis(F[:,:,:len(P)],2,0)
    def clock(t):
        m=4*t*(1-t)
        return [1-t,t,m,m*(2*t-1),m*m]+[(t/(k/8))**k*((1-t)/(1-k/8))**(8-k) for k in extra_indices]
    n=cfg['focal_grid'];rule=mass.WorldGrid.axes(None,2*n,False,False);ids=np.arange(2*n*n,dtype=np.int64)
    table=np.stack([extra.prior.full.cert.sample.sparse_grid(rule,ids,q,n) for q in fields])
    candidates=[[] for _ in range(3)];scales={}
    for t in np.linspace(0,1,cfg['focal_times']):
        w=clock(t);fld=np.einsum('i,iabc->abc',w,fields)
        (A,M),_,_=initial.price.true_moments(fld);sc=(E0/(M*M-4*arb.pi()*A)).sqrt();d=off+(M0-sc*M)/(4*arb.pi())
        scales[t]=(sc,d)
        q=extra.prior.ratemode(np.einsum('i,ijc->jc',w,table),float(sc.mid()),float(d.mid()))
        for k in range(3):
            for j in np.argsort(q[:,k])[:5]:
                th=(j//(2*n))*np.pi/n;ph=(j%(2*n))*np.pi/n
                candidates[k].append((float(q[j,k]),float(t),[np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]))
    record=[];failed=False
    for k,rows in enumerate(candidates):
        used=[]
        for val,t,y in sorted(rows):
            if any(abs(z-t)<.025 and np.dot(y,p)>.992 for z,p in used):continue
            w=clock(dy(t));c=[sum(h*dy(z) for h,z in zip(w,v)) for v in P.T]
            test=extra.prior.bridge.section_values(y,c,axis,*scales[t])
            if test is None or test[k] is None:continue
            rad=test[k];used.append((t,y));record.append([k,t,y,str(rad)])
            if k<2 and rad>0 and rad<diams[0].lower()/10:failed=True
            if len(used)==cfg['focal_witness_count']:break
    print('NINE-PROFILE FOCAL ADDRESSES USING FLOATING MOMENT INPUTS',record,'candidate obstruction',failed,flush=True)
    (out/'nine-profile-focal-addresses-before-directed-time-composition.json').write_text(json.dumps(dict(candidate_obstruction=failed,addresses=record)))

if __name__=='__main__':main()

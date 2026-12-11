"""One material sphere for all times of the physical movie fitted to five recentered area profiles."""
import itertools,json,sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_move_the_five_recentered_spheres_against_their_common_angular_area_moments_and_the_same_inverse_chart_marks as parent
import r940_certify_the_changed_material_map_of_the_full_gram_spherical_endpoint_and_its_two_signed_physical_displacements as angular
base=parent.base;core=parent.core;smooth=parent.smooth;joint=parent.joint;free=parent.free
cert=angular.cert;mass=cert.mass


def complete_pair(X,Y,L,n,sub):
    nodes=X.shape[0];ks=np.arange(-3*L,3*L+1)
    assert 2*3*L<nodes and X.shape==Y.shape==(nodes,nodes,9)
    peak=max(abs(X).max(),abs(Y).max())+1e-11
    def roots(k):
        phase=[2*arb.pi()*i/k for i in range(k)]
        return np.array([complex(mass.sm(x.cos()),mass.sm(x.sin())) for x in phase])
    D=roots(nodes)[(-ks[:,None]*np.arange(nodes))%nodes]/nodes
    T=roots(2*n)[(np.arange(2*n)[:,None]*ks)%(2*n)]
    low=1e100;Mmax=0.
    for j in range(sub):
        u,v=j/sub,(j+1)/sub
        assert sub & (sub-1)==0
        B=angular.bernstein_values((1-u)*X+u*Y,(1-v)*X+v*Y)
        amp=np.max(abs(B))+1.
        c=np.einsum('gi,ijv->gjv',D,B,optimize=True)
        c=np.einsum('pj,gjv->gpv',D,c,optimize=True)
        eps=1.12e-16
        # Binary node fields are correctly rounded Arb polynomial jets. All four
        # controls are convex averages of signed 3-by-3 determinants.
        delta=128*eps*(1+peak)**3+2*nodes*24*eps*amp+1e-11
        mag=abs(c)+delta
        D2=np.sum(mag*(ks[:,None]**2+ks[None,:]**2)[:,:,None],axis=(0,1))*(1+2e-10)+1e-8
        l1=np.sum(mag,axis=(0,1))*(1+2e-10)+1e-8
        q=np.einsum('bj,ajv->abv',T,c,optimize=True)
        cell=np.einsum('ia,ajv->ijv',T[:n+1],q,optimize=True).real
        err=delta*len(ks)**2+2*len(ks)*24*eps*l1+1e-8
        lower=cell.min(axis=(0,1))-np.pi**2*D2/(8*n*n)*(1+2e-12)-err
        low=min(low,float(lower.min()));Mmax=max(Mmax,float(D2.max()))
    return [n,sub,low,Mmax]


def cubical_rotations():
    maps=[]
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((-1,1),repeat=3):
            T=np.eye(3)[:,perm]*np.array(signs)
            if np.linalg.det(T)>0:maps.append(T)
    return maps


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    read=lambda n:np.load(next(root.rglob(n)))
    st=read(cfg.get('physical_sections_member','different-real-spheres-from-common-area-moments-and-the-same-material-correspondence.npz'))
    P=st['physical'];axes=st['axes'];scalar=st['scalar'];Lscalar=int(np.sqrt(len(scalar)))-1
    charts=[];raw=[];boost=[];rot=[]
    for j in range(5):
        snap=read(f'jointly-centered-and-rotated-physical-section-{j}.npz')
        c=snap['harmonic'];a=snap['boost'];q=snap['gauge']
        sign=np.sign(np.linalg.det(q));D=np.diag([1.,1.,sign])
        H=c@D
        if raw:
            S=min(cubical_rotations(),key=lambda T:np.linalg.norm(H@T-raw[-1]))
        else:S=np.eye(3)
        raw.append(H@S);boost.append(a@D@S)
        original=S.T@D@q;rigid=Rotation.from_matrix(original)
        assert np.max(abs(rigid.as_matrix()-original))<1e-12
        rot.append(rigid)
    assert max(float(np.linalg.norm(a)) for a in boost)<.999
    L=int(np.sqrt(len(raw[0])))-1;assert all(len(w)==(L+1)**2 for w in raw)
    anchor=smooth.gauss(49,103)[0]
    def chart(j,u):
        # Smoothstep gives zero velocity at each joining time. Only depends on
        # u through its image [0,1], as used by the exact determinant bound.
        s=u*u*(3-2*u)
        w=base.Coordinates.__new__(base.Coordinates);w.L=L;w.anchor=anchor
        w.c=(1-s)*raw[j]+s*raw[j+1];w.a=(1-s)*boost[j]+s*boost[j+1]
        rv=(rot[j].inv()*rot[j+1]).as_rotvec()
        w.phase=(rot[j]*Rotation.from_rotvec(s*rv)).as_matrix()
        return w
    archived=read('complete-three-integral-contact-corrected-spherical-motion.npz');bal=read('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*l+1 for l in range(6)])))
    n,w=joint.quad(cfg['quad']);tb=model.tab(n);B=free.first.last.RawGeometry(axes,n).B;don=archived['donor']
    ref=B@archived['coeff'][0];_,_,Ar,Mr,_=free.geo.moments(ref,np.zeros_like(ref),B@don,w,0.,0.,True)
    def section(t):
        co=(1-t)*P[0]+t*P[1]+4*t*(1-t)*P[2]
        return free.prev.Section(model,co,float(bal['offset']),tb,w,don,[Mr,Mr*Mr-4*np.pi*Ar])
    def at(t):
        j=min(3,int(t*4));return chart(j,4*t-j)
    scan=joint.sphere(cfg['audit'])[0]@Rotation.from_rotvec([.023,.079,-.045]).as_matrix()
    train=joint.sphere(cfg['work'])[0]@Rotation.from_rotvec([-.067,.034,.027]).as_matrix()
    diag=[];materials=[]
    for t in np.linspace(0,1,cfg['fit_times']):
        sc,ch=section(t),at(t);materials.append(base.prices(sc,ch,train,Lscalar))
    fitted=base.fit_scalar(materials,Lscalar)
    for t in np.linspace(0,1,cfg['times']):
        sc,ch=section(t),at(t);eig,H,_=base.prices(sc,ch,scan,Lscalar)
        Z,J=ch.jets(scan);jac=np.einsum('ni,ni->n',Z,np.cross(J[:,:,0],J[:,:,1]))
        diag.append([t,np.max(abs(eig+(H@scalar)[:,None])),np.max(abs(eig+(H@fitted)[:,None])),jac.min(),jac.max()])
    diag=np.array(diag)
    print('ALL ACTUAL CLOCKS WITH ONE FIXED SCALAR OR THE FIVE-SECTION SCALAR',diag[:,1:].min(axis=0),diag[:,1:].max(axis=0),flush=True)
    if cfg.get('spin_two_comparison'):
        import r940_build_a_positive_det_one_spin_two_reference_on_the_centered_physical_spherical_movie as spin
        print('TANGENTIAL TENSOR ADVECTION DIFFERENCE THROUGH THE TWO POLES',spin.check(scan),flush=True)
        train_data=[spin.section_data(section(t),at(t),train,Lscalar) for t in np.linspace(0,1,cfg['fit_times'])]
        beta,q,history=spin.fit(train_data,fitted,iterations=cfg['spin_steps'])
        verdict=[]
        for t in np.linspace(0,1,cfg['times']):
            data=spin.section_data(section(t),at(t),scan,Lscalar)
            val=spin.section_prices(data,beta,q)
            verdict.append([t,val.min(),val.max()])
        verdict=np.asarray(verdict)
        print('ACTUAL COMPLETE MATERIAL CLOCKS ONE DET-ONE ANISOTROPY AND ONE SCALAR',history,
              float(np.max(abs(verdict[:,1:]))),verdict[:,1:].min(axis=0),verdict[:,1:].max(axis=0),flush=True)
        np.savez_compressed(out/'global-spin-two-tensor-and-its-complete-independent-clock-prices.npz',
                            beta=beta,anisotropy=q,history=history,verdict=verdict,times=np.linspace(0,1,cfg['fit_times']))
    init,fin=at(0.),at(1.);s0,s1=section(0.),section(1.)
    saved=st['initial'];dense=joint.sphere(cfg['marks'])[0]@Rotation.from_rotvec([.037,-.053,.077]).as_matrix()
    rays=np.vstack([saved,dense]);target=init.jets(rays)[0];seeds=joint.sphere(5)[0]@Rotation.from_rotvec([.063,-.017,.049]).as_matrix()
    nearest=cKDTree(fin.jets(seeds)[0]).query(target)[1];ends=[];err=0.
    for b in range(0,len(target),96):
        sl=slice(b,b+96);v,er=fin.inverse(target[sl],seeds[nearest[sl]])
        assert np.isfinite(er) and er<1e-8
        ends.append(v);err=max(err,er)
    matched=np.vstack(ends);X=core.physical(s0,rays)[1];Y=core.physical(s1,matched)[1]
    wt=np.stack([free.weights(X,Y,k,cfg['mark_steps']) for k in (1,-1)])
    amp=[core.smooth_motion(X,Y,w0,k)[0] for w0,k in zip(wt,(1,-1))]
    D=parent.prev.movie.Diameter(model,joint.sphere(3)[0]);D.exchange(s0);diam=max(D.values(s0))
    print('BOTH SIGNS ON THE SAME TWO INVERSE CHARTS WITH LARGER MATERIAL SET',len(rays),amp,diam,err,flush=True)
    np.savez_compressed(out/'all-time-parametrizations-and-new-physical-mark-witnesses.npz',raw=raw,boost=boost,quaternions=[q.as_quat() for q in rot],physical=P,axes=axes,rays=rays,terminal=matched,weights=wt,peaks=diag,scalar=fitted,diameter=diam,macro=amp)
    nodes=2**int(np.ceil(np.log2(6*L+1)))
    fields=[cert.table(L,q,nodes) for q in raw];result=[]
    for j in range(4):
        records=[]
        for n,sub in cfg['directed']:
            row=complete_pair(fields[j],fields[j+1],L,n,sub);records.append(row)
            print('ENTIRE MATERIAL CHART TIME INTERVAL',j,row,flush=True)
            if row[2]>0:break
        result.append(records)
        (out/'the-four-directed-time-and-space-material-intervals.json').write_text(json.dumps(result))
    print('STRICT CHARTS THROUGHOUT THE FOUR INTERVALS',[a[-1][2]>0 for a in result],flush=True)
if __name__=='__main__':main()

"""Directed temporal Chebyshev integration on a new quadratic reciprocal-radius movie and its actual spherical marks."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial.transform import Rotation

import r940_enclose_the_changed_spherical_endpoint_and_interpolate_its_two_steiner_moments_on_a_new_physical_bridge as bridge
import r940_certify_the_changed_material_map_of_the_full_gram_spherical_endpoint_and_its_two_signed_physical_displacements as angular
import r940_change_both_physical_spheres_and_the_interior_of_their_direct_two_integral_movie_against_one_fixed_reference as movie

initial=bridge.initial;mass=bridge.mass;dy=mass.dy;core=movie.core


def time_moments(a,b,cm):
    # cm is the middle Bezier control, not the middle physical value.
    far=[initial.price.m.limits(y,96) for y in (a,cm,b)]
    lo=min(row[0] for row in far);W=max(row[1] for row in far);H=max(row[2] for row in far)
    A1=(b-a)/2;A2=(b+a-2*cm)/8
    _,V1,B1=initial.price.m.limits(A1,96);_,V2,B2=initial.price.m.limits(A2,96)
    choices=[]
    for h in np.arange(.25,4,.125):
        eta=dy(h);real=dy(V1)*(eta.cosh()-1)+dy(V2)*((2*eta).cosh()-1)
        im=dy(V1)*eta.sinh()+dy(V2)*(2*eta).sinh()
        low=dy(lo)-real;den=low*low-im*im
        if not low>0 or not den>0:continue
        amp=dy(W)+real+im;second=dy(H)+dy(B1)*(eta.exp()-1)+dy(B2)*((2*eta).exp()-1)
        bound=4*arb.pi()*max(amp/low**3,second*(2+amp*amp/den)/(2*low**2))
        N=max(7,int(np.ceil(np.log(4*float(bound.upper())/(1-np.exp(-h))/2e-7)/h)))
        choices.append((N,float(bound.upper()),h))
    assert choices
    N,B,h=min(choices)
    assert N<=56
    eta=dy(h);B=dy(B)*(1+arb('1e-12'))+arb('1e-10')
    tail=4*B*(-N*eta).exp()/(1-(-eta).exp())
    vals=[];nodes=[];err=arb('2e-7')+B*arb('2e-14')/(eta.cosh()-1)
    for i in range(N):
        phase=arb.pi()*(2*i+1)/(2*N);x=(1+phase.cos())/2;t=float(x.mid())
        X=(1-t)**2*a+2*t*(1-t)*cm+t*t*b
        v,_,_=initial.price.true_moments(X)
        vals.append([z+arb(0,1)*err for z in v]);nodes.append(phase)
    co=[[sum(vals[i][j]*(k*nodes[i]).cos() for i in range(N))*((1 if k==0 else 2)/arb(N)) for k in range(N)] for j in range(2)]
    def eval_window(l,h):
        mid=dy(l+h-1);rad=dy(h-l)
        return [initial.e.ceval(z,mid)+arb(0,1)*(tail+rad*sum(i*i*abs(q) for i,q in enumerate(z))) for z in co]
    return eval_window,[N,h,str(tail)]


def volume(X,s,d,A,M):
    lo,W,_=initial.price.m.limits(X,96);n=1024;eta=arb('.028')
    ul=dy(lo)-dy(W)*((6*eta).cosh()-1);assert ul>0
    limit=4*arb.pi()*8/(3*ul**3)*(-n*eta).exp()/(1-(-eta).exp())
    G=initial.price.m.fields(X,n);wt=initial.price.m.fejer(n)
    raw=4*np.pi/3*(wt@np.mean(1/G[0]**3,axis=1))
    er=limit+4*arb.pi()*(arb('3e-12')/dy(lo)**4+arb('3e-10')/dy(lo)**3)+arb('1e-8')
    V=dy(raw)+arb(0,1)*er
    return s**3*V+d*s*s*A+d*d*s*M+4*arb.pi()*d**3/3


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda k:np.load(next(root.rglob(k)))
    st=get('both-physical-ends-interior-and-the-complete-material-path.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    axes=st['axes'];ca,cb,cc=[st[k] for k in ('initial','terminal','middle')]
    samples=mass.build_samples(axes,np.stack((ca,cb,cc,old['coeff'][0])))
    Fa,Fb,Fc,Fref=[samples[:,:,i] for i in range(4)]
    (a0,m0),_,_=initial.price.true_moments(Fref);eref=m0*m0-4*arb.pi()*a0;off=dy(float(bal['offset']))
    def pars(A,M):
        s=(eref/(M*M-4*arb.pi()*A)).sqrt()
        return s,off+(m0-s*M)/(4*arb.pi())
    def field(t):return (1-t)*Fa+t*Fb+4*t*(1-t)*Fc
    ds=[];vols=[];ends=[]
    for X in (Fa,Fb):
        (A,M),n,er=initial.price.true_moments(X);s,d=pars(A,M);ends.append((s,d))
        di,H=initial.price.raw_diam(X,cfg['diameter_grid']);ds.append(s*di+2*d);vols.append(volume(X,s,d,A,M))
    radius=ds[0].upper()/10+arb('3e-7')
    assert all(abs(d)<radius for s,d in ends)
    print('TRUE ENDPOINT STEINER RADII DIAMETERS AND SIGNED VOLUMES',[str(z) for z in ds],[str(z) for z in vols],str(radius),flush=True)
    # The literal last map is frozen as binary spherical coefficients and the initial map is the identity.
    coef=st['chart']@st['rotation']+st['material_end'];L=int(np.sqrt(len(coef)))-1
    low=np.zeros_like(coef);low[1:4]=coef[1:4]
    mat=np.array([-low[2],-low[3],low[1]]);mat=[[dy(z) for z in row] for row in mat]
    dg=sum(mat[0][i]*(mat[1][(i+1)%3]*mat[2][(i+2)%3]-mat[1][(i+2)%3]*mat[2][(i+1)%3]) for i in range(3));assert dg>0
    b0,b1=angular.cert.table(L,low),angular.cert.table(L,coef);isot=[]
    for n,k in ((128,1),(256,2),(512,4)):
        row=[n,k,angular.complete(b0,b1,L,n,k)];isot.append(row)
        if row[-1]>0:break
    print('ACTUAL COMPLETE DIRECT-END MATERIAL ISOTOPY',str(dg),isot,flush=True)
    # Select weights in floating point, then reevaluate positions on just those true normalized material rays with Arb.
    m=core.joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*i+1 for i in range(6)])))
    qv,w=core.joint.quad(96);tab=m.tab(qv)
    secs=[core.free.prev.Section(m,c,float(bal['offset']),tab,w,old['donor'],[float(m0.mid()),float(eref.mid())]) for c in (ca,cb)]
    for sec,(s,d) in zip(secs,ends):sec.s=float(s.mid());sec.d=float(d.mid())
    parts=[]
    for lev,rot in ((4,[-.051,.093,.017]),(4,[.131,-.037,.181]),(3,[.026,.055,.079])):
        parts.append(core.joint.sphere(lev)[0]@Rotation.from_rotvec(rot).as_matrix())
    dirs=np.vstack(parts);where=core.normalize(core.smooth.basis(dirs,L)[0]@coef)
    xx,yy=core.physical(secs[0],dirs)[1],core.physical(secs[1],where)[1]
    weights=[core.free.weights(xx,yy,k,800) for k in (1,-1)]
    keep=np.unique(np.concatenate([np.argsort(w)[-180:] for w in weights]))
    new_weights=[core.free.weights(xx[keep],yy[keep],k,1100) for k in (1,-1)]
    axis=[[dy(z) for z in row] for row in axes];ca0=[dy(z) for z in ca];cb0=[dy(z) for z in cb]
    rays=[initial.e.unit([dy(z) for z in v]) for v in dirs[keep]]
    bank=angular.polynomials(L);coeff=[[dy(z) for z in row] for row in coef]
    xx=[angular.exact_position(v,ca0,axis,*ends[0]) for v in rays]
    yy=[angular.exact_position(angular.mapped(v,coeff,bank),cb0,axis,*ends[1]) for v in rays]
    signed=[initial.price.signed(xx,yy,w,k) for w,k in zip(new_weights,(1,-1))]
    print('ACTUAL TWO-SIGNED MATERIAL DISPLACEMENT AND INITIAL SCALE',[str(z) for z in signed],str(3*ds[0].upper()/10),flush=True)
    endpoint=dict(diameter=[str(z) for z in ds],volumes=[str(z) for z in vols],isotopy=isot,signed=[str(z) for z in signed],radius=str(radius))
    (out/'physical-endpoints-marks-and-volumes.json').write_text(json.dumps(endpoint))
    np.savez_compressed(out/'literal-physical-movie-and-its-registered-ends.npz',initial=ca,terminal=cb,middle=cc,axes=axes,angular=coef,directions=dirs[keep],weights=new_weights)
    rules={};leaves=[];hist=[];N=cfg['pieces'];K=cfg['boxes']
    def certify(tag,l,h,A,M):
        sc,d=pars(A,M);low=(off+(m0/(4*arb.pi()))-radius)/sc-M/(4*arb.pi())
        high=(off+(m0/(4*arb.pi()))+radius)/sc-M/(4*arb.pi())
        L=float(low.lower())-2e-8;H=float(high.upper())+2e-8
        v0=field(l);v1=field(h);middle=(v0+v1)/2+2*(h-l)**2*Fc
        rec,cells,n=bridge.certify_region([v0,middle,v1],L,H,cfg['levels'],cfg['cap'],rules)
        hist.append([tag,l,h,L,H,n,len(cells),*rec[-1][3:]])
        if len(cells):
            cells=np.sort(cells);start=np.r_[0,np.flatnonzero(np.diff(cells)!=1)+1];end=np.r_[start[1:],len(cells)]
            leaves.extend([tag,n,int(cells[i]),int(k-i)] for i,k in zip(start,end))
        print('CONTINUOUS TRUE QUADRATIC PHYSICAL MOVIE CELL',hist[-1],flush=True)
        np.savez_compressed(out/'every-time-and-angle-focal-cell-of-the-direct-spherical-movie.npz',history=hist,remaining=leaves)
    for j in (0,1):
        X=field(j);(aa,mm),_,_=initial.price.true_moments(X);certify(-2+j,j,j,aa,mm)
    for j in range(N):
        lo=j/N;hi=(j+1)/N;v0=field(lo);v1=field(hi);v2=(v0+v1)/2+2*(hi-lo)**2*Fc
        fn,meta=time_moments(v0,v1,v2);print('COMPLETE QUADRATIC TIME MOMENTS',j,meta,flush=True)
        for k in range(K):
            A,M=fn(k/K,(k+1)/K);certify(j*K+k,(j+k/K)/N,(j+(k+1)/K)/N,A,M)
if __name__=='__main__':main()

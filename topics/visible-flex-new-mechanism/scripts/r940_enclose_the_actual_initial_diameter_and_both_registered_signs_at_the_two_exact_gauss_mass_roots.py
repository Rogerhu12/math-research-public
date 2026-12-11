"""Pay for the two true endpoint diameters and signed marked amplitudes on the continuous Gauss mass sphere."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
import r940_validate_both_steiner_moments_over_the_continuous_positive_mass_root_of_the_192_step_sphere as mom
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import sm,dy,fejer,directed_dct
from r940_check_the_actual_balanced_parallel_normal_tube_and_both_diameters_by_continuous_cell_enclosures import diam_grid
import r940_move_the_initial_terminal_and_three_quarter_spheres_using_their_actual_unmarked_shape_spectra as jointpath
joint=jointpath.joint

def ab(x):return float(abs(x).upper())+1e-12
def box(lo,hi):return dy(float(lo)).union(dy(float(hi)))
def unit(x):
    w=sum(t*t for t in x).sqrt();return [t/w for t in x]
def sphere_field(n,axes,cs):
    u=arb(0);g=[arb(0) for _ in range(3)];j=0
    for l in range(7):
        for _ in range(2*l+1):
            e=axes[j];z=sum(a*b for a,b in zip(n,e));val,der,_=mass.legendre(l,z);u+=cs[j]*val
            for i in range(3):g[i]+=cs[j]*der*e[i]
            j+=1
    s=sum(a*b for a,b in zip(g,n));return u,[g[i]-s*n[i] for i in range(3)]

def ceval(p,x):
    y=arb(0);z=arb(0)
    for a in reversed(p[1:]):y,z=a+2*x*y-z,y
    return p[0]+x*y-z

def endpoint(z,j,window,n,nd):
    lo=min(window[0],0)-1e-7;hi=max(window[1],0)+1e-7;m=(lo+hi)/2;B=(hi-lo)/2
    X=z[:,:,j];V=z[:,:,-1];limits=[mom.limits(X+b*V,96) for b in (lo,hi)];low=min(c[0] for c in limits);W=max(c[1] for c in limits);A=max(c[2] for c in limits);v=mom.limits(V,96)
    assert low>.17 and W<.83 and A<2.15
    rho=arb('.024');width=dy(W);rad=width*((6*rho).cosh()-1);imag=width*(6*rho).sinh()
    def hol(rad,imag,asize):
        real=dy(low)-rad;den=real**2-imag**2;assert real>0 and den>0
        q=width+rad+imag;return max(q/real**3,asize*(2+q*q/den)/(2*real**2))
    ang=4*arb.pi()*8*hol(rad,imag,dy(A)*(6*rho).exp())*(-n*rho).exp()/(1-(-rho).exp())+arb('3e-6')
    eta=arb(4);K=7;de=dy(B)*dy(v[1]);ae=dy(B)*dy(v[2])
    berr=4*arb.pi()*4*hol(de*(eta.cosh()-1),de*eta.sinh(),dy(A)+ae*(eta.exp()-1))*(-K*eta).exp()/(1-(-eta).exp())
    G=mom.fields(X,n);H=mom.fields(V,n);nodes=np.array([sm(dy(m)+dy(B)*(arb.pi()*(2*k+1)/(2*K)).cos()) for k in range(K)])
    res=mom.integrate(G,np.zeros((6,n,n)),H,np.array([0.]),nodes,fejer(n))[0];del G,H;P=[];err=[]
    for a in res.T:
        c,e=directed_dct(a,ang,K-1);P.append(c);err.append(e+berr)
    def values(b):
        x=(b-dy(m))/dy(B);return [ceval(c,x)+arb(0,1)*e for c,e in zip(P,err)]
    ref=values(arb(0));ref=[ref[1],ref[1]**2-4*arb.pi()*ref[0]]
    mid=(window[0]+window[1])/2;I=mass.WorldGrid.axes(None,2*nd,False,False);U=mass.grid(X+mid*V,I)[0,:nd+1];ts=[arb.pi()*k/nd for k in range(2*nd)]
    st=np.array([sm(x.sin()) for x in ts]);ct=np.array([sm(x.cos()) for x in ts])
    world=np.stack(np.broadcast_arrays(st[:nd+1,None]*ct[None],st[:nd+1,None]*st[None],ct[:nd+1,None]+np.zeros((1,2*nd))),axis=-1)/U[:,:,None]
    high,lower,_,_=diam_grid(world.reshape(-1,3))
    # At either true supporting foot the first derivative of e.X vanishes. The two net errors sum to Hess * distance^2.
    Hess=1/low+(2*W+A+W)/low**2+2*W**2/low**3
    errD=dy(v[1])*dy(window[1]-window[0]+2e-10)/dy(low)**2+arb('8e-8')
    diameter=(lower-errD).union(high+errD+dy(Hess+1e-7)*arb.pi()**2/(2*nd**2))
    return values,ref,diameter,low,W,A,err

def mapped_material(par,cur,bal,n):
    # Define real motion using the polar rotation of the stored near-orthogonal matrix and normalized input directions.
    a=par['axis']/np.linalg.norm(par['axis']);beta=float(par['boost']);R=par['rotation'];e0=np.linalg.norm(R.T@R-np.eye(3))
    assert e0<2e-12 and np.linalg.det(R)>.99 and abs(np.linalg.norm(par['axis'])-1)<1e-12 and abs(beta)<2
    p=(n+((np.cosh(beta)-1)*(n@a)+np.sinh(beta))[:,None]*a)/(np.cosh(beta)+np.sinh(beta)*(n@a))[:,None];p=p@R.T
    p/=np.linalg.norm(p,axis=1)[:,None];err=np.full(len(p),1e-10)
    # Bring each material error forward in the spherical distance using the local tangent derivative.
    for C,steps in ((par['centers'],par['end']),(cur['centers'],cur['layer_16']),(bal['centers'],bal['steps'])):
        assert len(C)<=700 and np.max(np.linalg.norm(C,axis=1))<1+2e-12
        for step in steps:
            ns=max(1,int(np.ceil((2+3/.85)*np.abs(step).sum()/.19)));coef=step/ns
            assert np.abs(coef).sum()<.035
            for _ in range(ns):
                E=joint.local_frame(p);V,J=joint.velocity(p,E,C);q=p+np.einsum('nki,k->ni',V,coef);D=E+np.einsum('nkil,k->nil',J,coef)
                w=np.linalg.norm(q,axis=1);assert w.min()>1-1e-12;pp=q/w[:,None];A=(D-pp[:,:,None]*np.einsum('ni,nil->nl',pp,D)[:,None])/w[:,None,None]
                G=A.transpose(0,2,1)@A;lip=np.sqrt((G[:,0,0]+G[:,1,1]+np.hypot(G[:,0,0]-G[:,1,1],2*G[:,0,1]))/2)+2e-9
                # On unit great circles the unnormalized first derivative is <1.21 and second <2.6.
                # Differentiating normalization twice, and polarization, give covariant Hessian norm <20.
                err=(lip+30*err)*err+2e-11;p=pp
                assert np.max(err)<2e-4
    return p,err

def marked_lower(X,Y,wt,sg):
    ids=np.flatnonzero(wt);w=[dy(wt[i]) for i in ids];ss=sum(w);w=[x/ss for x in w];xs=[];ys=[];errs=[]
    for P,z in ((X,xs),(Y,ys)):
        r=arb(0)
        for wi,i in zip(w,ids):
            c=[dy(float(x.mid())) for x in P[i]];r+=wi*sum((x-a)**2 for x,a in zip(P[i],c));z.append(c)
        errs.append(max(arb(0),r.upper()).sqrt())
    if sg<0:
        for y in ys:y[0]=-y[0]
    mx=[sum(wi*x[k] for wi,x in zip(w,xs)) for k in range(3)];my=[sum(wi*y[k] for wi,y in zip(w,ys)) for k in range(3)]
    C=[[sum(wi*(x[i]-mx[i])*(y[j]-my[j]) for wi,x,y in zip(w,xs,ys)) for j in range(3)] for i in range(3)]
    en=sum(wi*(sum((xi-a)**2 for xi,a in zip(x,mx))+sum((yi-a)**2 for yi,a in zip(y,my))) for wi,x,y in zip(w,xs,ys))
    tr=sum(C[i][i] for i in range(3));zz=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    K=[[tr]+zz]+[[zz[i]]+[C[i][j]+C[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    _,vec=np.linalg.eigh([[float(a.mid()) for a in row] for row in K]);v=[[dy(x) for x in row] for row in vec]
    B=[[sum(v[k][i]*K[k][l]*v[l][j] for k in range(4) for l in range(4)) for j in range(4)] for i in range(4)]
    loss=sum(abs(sum(v[k][i]*v[k][j] for k in range(4))-int(i==j)) for i in range(4) for j in range(4))
    top=max(row[i].upper()+sum(abs(row[j]).upper() for j in range(4) if j!=i) for i,row in enumerate(B))/(1-loss)
    return (en-2*top).sqrt()-sum(errs),errs

def audit_brackets(root,stations,target):
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text())
    new=json.loads(next(root.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    tubes=[(z[0],z[1],z[2],0.,0.,old['halfwidth'],-z[5]) for z in old['proved']]
    tubes.extend((z[0],z[1],z[2],z[3],z[4],new['new_halfwidth'],-z[5]) for z in new['proved'])
    windows=[]
    for row in stations:
        j,t,b,L,H,pl,pu=row[:7]
        tt=[(o+d*(t-(a+c)/2),w,k) for J,a,c,o,d,w,k in tubes if J==j and a<=t<=c]
        low=max(x-w-1e-12 for x,w,k in tt);high=min(x+w+1e-12 for x,w,k in tt)
        scores=[k for x,w,k in tt if abs(b-x)+1e-12<w]
        if scores:
            k=max(scores);low=max(low,b+min(0.,pl-target)/k-1e-8);high=min(high,b+max(0.,pu-target)/k+1e-8)
        assert low<=high;windows.append([low,high])
    arr=np.array(windows);print('INDEPENDENT TUBE MEMBERSHIP AT ALL MEASURED STATIONS',arr[[0,-1]].tolist(),float(np.max(arr[:,1]-arr[:,0])),flush=True)
    return arr

def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda x:np.load(next(root.rglob(x)));cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    par=get('changed-complete-registered-three-integral-movie.npz');data=get('analytic-reciprocal-sphere-6-0.npz');edge=get('high-order-gauss-boundary-integrals-and-enclosed-physical-roots.npz')['stations']
    checked=audit_brackets(root,edge,float(cur['target']))
    edge[:,3:5]=checked
    coeff=cur['coeff'];v=cur['donor'];inp=mass.build_samples(data['axes'],np.vstack((coeff,v)));axes=[[dy(x) for x in row] for row in data['axes']]
    delta=dy(float(bal['offset']));weights=bal['weights'];ids=np.flatnonzero(np.max(weights,axis=0)>cfg['weight_cut']);weights=weights[:,ids];n=bal['material'][ids].copy();n/=np.linalg.norm(n,axis=1)[:,None]
    pp,err=mapped_material(par,cur,bal,n)
    parent=jointpath.maps(par,cur,bal,n,1.)[0]
    print('TERMINAL REGISTRATION AGAINST THE ORIGINAL COMPOSITION',np.max(np.linalg.norm(parent-pp,axis=1)),flush=True)
    assert np.max(np.linalg.norm(parent-pp,axis=1))<5e-9
    ends=[];diam=[];args=[];er=[]
    for j,station,dirs,unc in ((0,edge[0],n,np.full(len(n),2e-12)),(16,edge[-1],pp,err)):
        win=station[3:5];fun,rr,di,u,W,A,e=endpoint(inp,j,win,cfg['angular'],cfg['diameter']);mesh=[]
        if j==0:ref=rr
        scales=[];offsets=[];ds=[];bd=np.linspace(*win,129)
        for a,b in zip(bd,bd[1:]):
            ar,m=fun(box(a-1e-12,b+1e-12));s=(ref[1]/(m*m-4*arb.pi()*ar)).sqrt();d=(ref[0]-s*m)/(4*arb.pi())+delta
            assert s>0 and s-abs(d)*dy(A)>0 and s/dy(W)+d>0
            scales.append(s);offsets.append(d);ds.append(s*di+2*d)
        s=min(x.lower() for x in scales).union(max(x.upper() for x in scales));d=min(x.lower() for x in offsets).union(max(x.upper() for x in offsets));D=min(x.lower() for x in ds).union(max(x.upper() for x in ds));diam.append(D)
        ub=box(*win);cs=[dy(x) for x in coeff[j]];vb=[dy(x) for x in v]
        for point,rad in zip(dirs,unc):
            base=unit([dy(x) for x in point]);abc=[x+arb(0,1)*dy(float(rad)+2e-12) for x in base]
            a,g=sphere_field(abc,axes,cs);da,dg=sphere_field(abc,axes,vb);a+=ub*da;g=[x+ub*y for x,y in zip(g,dg)]
            W0=(a*a+sum(x*x for x in g)).sqrt();mesh.append([s*abc[i]/a+d*(a*abc[i]+g[i])/W0 for i in range(3)])
        ends.append(mesh);args.append([str(x) for x in (s,d,D,*e)]);er.append(float(np.max(unc)))
    plus,ea=marked_lower(*ends,weights[0],1);minus,eb=marked_lower(*ends,weights[1],-1)
    print('DIRECTED TRUE IMPLICIT ENDPOINT SHAPES AND SIGNED MARKS',json.dumps(dict(points=len(ids),bounds=args,map_error=er,plus=str(plus),minus=str(minus),Ehausdorff=str((diam[0].lower()-diam[1].upper())/2),required=str(3*diam[0].upper()/10),witness_errors=[str(x) for x in ea+eb])),flush=True)
    np.savez_compressed(out/'actual-true-mass-level-registered-diameter-and-signed-mark-interval-data.npz',material=n,terminal=pp,terminal_direction_error=err,weights=weights)
if __name__=='__main__':main()

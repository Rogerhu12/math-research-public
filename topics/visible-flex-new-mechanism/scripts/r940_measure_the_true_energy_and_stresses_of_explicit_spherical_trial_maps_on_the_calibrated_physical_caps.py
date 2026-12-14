"""Price explicit global maps of the sphere, including the auxiliary round cap.

The unknown conformal development is absent from the measurements. The
transform uses spherical gradients and rotated gradients. Every Gram and
energy uses the derivative of the actual normalized three-vector.
"""
from r940_divergence_free_round_tensor_moments_and_real_angular_corrections_on_the_complete_calibrated_caps import *
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq


def sphere_rule(m):
    z,w=leggauss(max(72,4*m+4));th,wh=leggauss(max(64,3*m+4))
    angle=(th+1)*np.pi/4
    zz,theta=np.broadcast_arrays(z[:,None],angle[None,:])
    return dict(z=zz,c=np.sqrt(1-zz*zz),phi=theta,weight=w[:,None]*wh[None,:]/4)


def physical_rule(Q,D):
    v=D.N.v;theta=D.N.phi
    gap=np.diff(np.r_[v,1.]);dv=(gap+np.r_[0.,gap[:-1]])/2
    dt=np.gradient(theta);dt[[0,-1]]*=.5
    a,b,c,d=Q['fw']
    Q['weight']=abs(a*d-b*c)*D.N.L*D.lam*dv[:,None]*dt[None,:]/np.pi
    return Q


def modes(Q,limit):
    rho=Q['c'];z=Q['z']
    for l,m,A,D,D2,X,Y in harmonics(Q,limit):
        if l<2:continue
        k=l*(l+1)
        W=-m*m*A/rho**2-z*D/rho;cross=m*(D+z*A/rho)/rho
        yield (l,m,0),k*(k-2),(D*X,-m*A/rho*Y,D2*X,-cross*Y,-cross*Y,W*X)
        if m:
            yield (l,m,1),k*(k-2),(-m*A/rho*X,D*Y,-cross*X,D2*Y,-W*Y,cross*X)


def moments(Q,T,limit):
    # T is trace free, so trace subtraction in the symmetric derivative is implicit.
    w=Q['weight'];out=[]
    for key,den,M in modes(Q,limit):
        _,_,a,b,c,d=M
        out.append(float(np.sum(w*(T[0]*(a-d)+T[1]*(b+c))))/den)
    return np.asarray(out)


def evaluated(Q,limit,x):
    zero=np.zeros((6,*Q['z'].shape))
    for v,(_,_,M) in zip(x,modes(Q,limit)):
        for i in range(6):zero[i]+=v*M[i]
    u,v,a,b,c,d=zero
    k=1+u*u+v*v
    # Dot products of X=(n+V), X_a and X_b in the moving orthonormal frame (n,e_a,e_b).
    re=u*a+v*b;im=u*c+v*d
    aa=(u*u+(1+a)**2+b*b-re*re/k)/k
    bb=(u*v+(1+a)*c+b*(1+d)-re*im/k)/k
    cc=(v*v+c*c+(1+d)**2-im*im/k)/k
    orient=((1+a)*(1+d)-b*c+
            u*(u*(1+d)-b*v)+v*((1+a)*v-u*c))/k**1.5
    return np.array([aa,bb,cc]),(Q['z']+Q['c']*u)/np.sqrt(k),orient


def normalized(h):
    den=(h[0]+h[2])/2
    return np.array([(h[0]-h[2])/(2*den),h[1]/den])


def energy(P,H):
    e,f,g=H;sk=f/e;h=g-sk*f
    a=P[0]/e;b=(P[1]-sk*P[0])/np.sqrt(e*h)
    c=(P[2]-2*sk*P[1]+sk*sk*P[0])/h
    jac=np.sqrt(np.maximum(0.,a*c-b*b))
    excess=.5*((a-c)**2+4*b*b)/(a+c+2*jac)
    return excess*(e*h)**.5,np.maximum(abs((a+c)/2-1)+np.hypot((a-c)/2,b),0.)


def run(Y,model,D,limit):
    Q=physical_rule(round_data(Y,model,D),D);S=sphere_rule(limit)
    H=Q['delta'].copy();H[0]+=1.;H[2]+=1.
    def ident(q):
        zero=q['z']*0
        return np.array([zero+1,zero,zero+1])
    I=ident(S);J=ident(Q);dH=np.sqrt(H[0]*H[2]-H[1]**2)
    T=normalized(H);fixed=moments(Q,T,limit);x=fixed*0;states=[]
    for it in range(3):
        ps,zs,js=evaluated(S,limit,x);pq,zq,jq=evaluated(Q,limit,x)
        def tilt(t):
            return np.sum(S['weight']*(zs+t)/(1+t*zs))+np.sum(Q['weight']*(dH-1)*(zq+t)/(1+t*zq))
        t=brentq(tilt,-.7,.7,xtol=2e-15)
        ps*=((1-t*t)/(1+t*zs)**2)[None]
        pq*=((1-t*t)/(1+t*zq)**2)[None]
        es,_=energy(ps,I);eq,price=energy(pq,H);e0,_=energy(pq,J)
        excess=np.sum(S['weight']*es)+np.sum(Q['weight']*(eq-e0))
        mm=[]
        def measured(q,tensor):
            w=q['weight'];out=[]
            for l,m,A,D1,D2,X,Y1 in harmonics(q,min(10,limit)):
                if l==1:continue
                lam=l*(l+1);rho=q['c'];z=q['z']
                if l==0:integrand=(tensor[0]+tensor[2])*.25
                else:
                    h00=D2*X;h11=(-m*m*A/rho**2-z*D1/rho)*X
                    h01=-m*(D1+z*A/rho)*Y1/rho;v=(lam-1)*A*X
                    integrand=((h00+v)*tensor[0]+2*h01*tensor[1]+(h11+v)*tensor[2])/(2*(lam-2))
                out.append(float(np.sum(w*integrand)))
            return np.asarray(out)
        mm=measured(Q,H-J)+measured(S,I-ps)
        row=dict(iteration=it,degree=limit,energy=float(excess),energy_sqrt_ppm=float(1e6*np.sqrt(max(0.,excess))),
                 ppm_angular_metric=float(1e6*price.max()),stress_through_10_l2_ppm=float(1e6*np.linalg.norm(mm)),
                 stress_constant_ppm=float(1e6*mm[0]),centering=float(tilt(t)),mobius_z=float(t),
                 orientation_min=float(min(js.min(),jq.min())),cap_fraction=float(Q['weight'].sum()),
                 cap_boundary_area=float(np.trapezoid(1-Q['z'][0],Q['phi'][0])/np.pi))
        states.append(row)
        # All target anisotropy is inside the physical cap; the explicit
        # trial's anisotropy is integrated over the entire round sphere.
        x+=fixed-moments(S,normalized(ps),limit)
    return states


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((a+b)//2) for a,b in zip(ids,ids[1:]) if b-a>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    m=int(sys.argv[6]);D=Domain(setup,setup.sites,160,4);V=basis(D,old,False);positions={}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in (0,71,115,142):positions[j]=Y.copy()
    middle=positions[142].copy();_,f=calibrated(middle,positions[0],D);middle*=f['scale']
    Y0,_=calibrated(positions[142],middle,D);model=raw_model(Y0,D);out=[]
    for j in (0,71,115,142):
        Y,_=calibrated(positions[j],middle,D);rows=run(Y,model,D,m)
        for row in rows:
            row['pose']=j;print('TRUE_TRIAL',json.dumps(row),flush=True)
        out.extend(rows)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(out))
if __name__=='__main__':main()

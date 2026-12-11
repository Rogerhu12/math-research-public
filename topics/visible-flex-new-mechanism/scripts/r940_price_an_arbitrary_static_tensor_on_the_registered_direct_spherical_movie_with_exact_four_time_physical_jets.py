"""Evaluate the unrestricted static tensor obstruction at actual material points and times with directed physical jets."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
import r940_enclose_the_joint_time_and_angle_jacobian_of_the_spherical_movie_with_its_two_certified_marked_ends as prev

movie=prev.movie;core=movie.core;joint=core.joint;free=core.free
bridge=prev.parent;angular=prev.angular;dy=prev.dy;initial=bridge.initial


def dot(x,y):return sum(q*w for q,w in zip(x,y))


def normalized(x):
    m=dot(x,x).sqrt()
    assert m>0
    return [j/m for j in x]


def material(field,t,n,vec,bank,changed):
    cs=[arb(1),2*t-1]
    while len(cs)<len(field)-2:cs.append(2*(2*t-1)*cs[-1]-cs[-2])
    ct=[1-t,t]+[t*(1-t)*j for j in cs]
    x,y,z=n;re=[arb(1)];im=[arb(0)]
    for _ in range(max(j[0] for j in bank)):
        a,b=re[-1],im[-1];re.append(a*x-b*y);im.append(a*y+b*x)
    value=[arb(0) for _ in range(3)];dvalue=[[arb(0) for _ in range(3)] for j in vec];k=0
    for m,co,scale in bank:
        f=arb(0);df=arb(0)
        for a in co[::-1]:df=df*z+f;f=f*z+a
        for h in range(1+int(m!=0)):
            w=(re,im)[h][m];u=[sum(ct[i]*dy(field[i,k,j]) for i in range(len(ct))) for j in range(3)]
            if changed is not None and k<len(changed[0]):
                u=[u[j]+t*dy(changed[0][k,j])+4*t*(1-t)*dy(changed[1][k,j]) for j in range(3)]
            for j in range(3):value[j]+=scale*f*w*u[j]
            for i,v in enumerate(vec):
                a,b=v[:2];dw=0
                if m:
                    dw=m*(re[m-1]*a-im[m-1]*b if h==0 else im[m-1]*a+re[m-1]*b)
                q=scale*(df*v[2]*w+f*dw)
                for j in range(3):dvalue[i][j]+=q*u[j]
            k+=1
    ray=normalized(value);length=dot(value,value).sqrt()
    return ray,[[(v-dot(ray,row)*a)/length for v,a in zip(row,ray)] for row in dvalue]


def physical_gram(c,axes,n,v,s,d):
    u=arb(0);a=[arb(0) for j in range(3)];b=[[arb(0) for j in a] for i in a]
    for i,(co,axis) in enumerate(zip(c,axes)):
        z=dot(axis,n);p=(arb(1),arb(0),arb(0));q=(z,arb(1),arb(0));l=int(np.sqrt(i))
        for k in range(1,l):
            f,g,h=q
            q,p=(((2*k+1)*z*f-k*p[0])/(k+1),((2*k+1)*(f+z*g)-k*p[1])/(k+1),((2*k+1)*(2*g+z*h)-k*p[2])/(k+1)),q
        f,g,h=q if l else p
        u+=co*f
        for j in range(3):
            a[j]+=co*g*axis[j]
            for k in range(3):b[j][k]+=co*h*axis[j]*axis[k]
    assert u>0
    z=u-dot(a,n);w=[z*x+y for x,y in zip(n,a)];mag=dot(w,w).sqrt();N=[x/mag for x in w];X=[]
    for h in v:
        y=[dot(row,h) for row in b];y=[z*h[j]+y[j]-n[j]*dot(n,y) for j in range(3)]
        X.append([s*(h[j]/u-n[j]*dot(a,h)/u**2)+d*(y[j]-N[j]*dot(N,y))/mag for j in range(3)])
    return [dot(X[0],X[0]),dot(X[0],X[1]),dot(X[1],X[1])]


def direction_grid(m):
    return [[r,2*np.pi*j/m] for r in [0.,.4,.75,.94,1.] for j in range(1 if r==0 else m)]


def price(H,r,phi):
    p=(1+r*np.cos(phi))/2;q=r*np.sin(phi)/2;k=(1-r*np.cos(phi))/2
    tr=H[:,0]*p+2*H[:,1]*q+H[:,2]*k
    diff=H[:,None]-H[None,:];delta=(tr[:,None]-tr[None,:])**2-(1-r*r)*(diff[:,:,0]*diff[:,:,2]-diff[:,:,1]**2)
    gap=np.sqrt(np.maximum(0.,delta));base=tr[:,None]+tr[None,:]
    plus=base+gap;minus=base-gap
    ij=np.unravel_index(np.argmax(plus),plus.shape);kl=np.unravel_index(np.argmin(minus),minus.shape)
    u=plus[ij];v=minus[kl]
    return (u-v)/(u+v),[*map(int,ij),*map(int,kl)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda f:np.load(next(root.rglob(f)))
    st=get('both-physical-ends-interior-and-the-complete-material-path.npz');old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    field=get('all-time-smooth-material-volume-map-with-the-two-strict-endpoints.npz')['field'].copy()
    ca,cb,cm=[st[k].copy() for k in ('initial','terminal','middle')]
    # An optional later true world has its own physical coefficients and signed material corrections.
    changed=None
    if cfg.get('changed_world'):
        latest=get('global-spherical-tensor-and-real-joint-physical-movie.npz');ca,cb,cm=latest['physical'].copy()
        changed=latest['material'].copy()
    axes=st['axes'];model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    raw=bridge.mass.build_samples(axes,np.stack((ca,cb,cm,old['coeff'][0])))
    Fa,Fb,Fm,F0=[raw[:,:,i] for i in range(4)]
    (Aref,Mref),_,_=initial.price.true_moments(F0);Eref=Mref**2-4*arb.pi()*Aref
    off=dy(float(bal['offset']));pts,ws=joint.quad(80);tab=model.tab(pts);ratio=[float(Mref.mid()),float(Eref.mid())]
    ts=np.linspace(0,1,cfg['times']);L=int(np.sqrt(field.shape[1]))-1;bank=angular.polynomials(L)
    def angular_clock(t):
        table=(1-t)*field[0]+t*field[1]+t*(1-t)*np.einsum('i,ijk->jk',np.cos(np.arange(len(field)-2)*np.arccos(2*t-1)),field[2:])
        if changed is not None:table[:len(changed[0])]+=t*changed[0]+4*t*(1-t)*changed[1]
        return table
    def world(t):return free.prev.Section(model,(1-t)*ca+t*cb+4*t*(1-t)*cm,float(bal['offset']),tab,ws,old['donor'],ratio)
    nodes=joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.071,.084,-.045]).as_matrix()
    g=core.Grid(nodes,world(0.),L);_,g.A,g.B=core.smooth.basis(nodes,L);H=[]
    for t in ts:
        ev=g.evaluate(angular_clock(t),world(t));T=ev[-1][3];G=ev[-1][2];S=T.transpose(0,2,1)@G@T
        H.append(np.stack((S[:,0,0],S[:,0,1],S[:,1,1]),axis=1))
    H=np.stack(H,axis=1)
    # A positive/either-sign dual can use the same direction twice. First identify
    # high-valued locations with such rank-one tests without making any claim of optimality.
    angles=np.arange(48)*np.pi/48;xx=np.cos(angles);yy=np.sin(angles)
    values=H[:,:,0,None]*xx**2+2*H[:,:,1,None]*xx*yy+H[:,:,2,None]*yy**2
    hi=values.max(axis=1);lo=values.min(axis=1);top=((hi-lo)/(hi+lo)).max(axis=1)
    pick=list(np.argsort(top)[-cfg['retain']:]);candidates=[]
    for i in pick:
        h=H[i];choices=sorted([(price(h,r,phi)[0],r,phi) for r,phi in direction_grid(18)],reverse=True)
        initial_params=(choices[0][1],choices[0][2])
        best=minimize(lambda v:-price(h,v[0],v[1])[0],initial_params,method='Nelder-Mead',bounds=[(0,1),(-2*np.pi,4*np.pi)],options=dict(maxiter=180,xatol=1e-10,fatol=1e-12))
        score,ids=price(h,*best.x);candidates.append((score,int(i),best.x.tolist(),ids))
    candidates.sort(reverse=True);ax=[[dy(z) for z in row] for row in axes];vs=[[dy(x) for x in row] for row in (ca,cb,cm)]
    moments={};rows=[];proof=[]
    for estimate,i,(r,phi),ids in candidates[:cfg['proof']]:
        n=normalized([dy(x) for x in nodes[i]]);rho=(n[0]**2+n[1]**2).sqrt()
        frame=[[n[2]*n[0]/rho,n[2]*n[1]/rho,-rho],[-n[1]/rho,n[0]/rho,arb(0)]]
        # Stored binary r, phi with directed trig determine an exactly positive semidefinite trace-one P.
        r,phi=dy(r),dy(phi);assert r>=0 and r<=1
        p=(1+r*phi.cos())/2;q=r*phi.sin()/2;k=(1-r*phi.cos())/2
        metric={}
        for j in set(ids):
            t=ts[j];tt=arb(j)/(len(ts)-1)
            assert abs(float(tt.mid())-t)<1e-15
            if j not in moments:
                (A,M),_,_=initial.price.true_moments((1-t)*Fa+t*Fb+4*t*(1-t)*Fm);ss=(Eref/(M*M-4*arb.pi()*A)).sqrt()
                moments[j]=(ss,off+(Mref-ss*M)/(4*arb.pi()))
            coeff=[(1-tt)*a+tt*b+4*tt*(1-tt)*m for a,b,m in zip(*vs)]
            ray,du=material(field,tt,n,frame,bank,changed)
            metric[j]=physical_gram(coeff,ax,ray,du,*moments[j])
        def frame_value(j,h,sgn):
            A,B=metric[j],metric[h];tr=lambda a:p*a[0]+2*q*a[1]+k*a[2]
            if j==h:return tr(A)
            diff=[x-y for x,y in zip(A,B)];disc=tr(diff)**2-(1-r**2)*(diff[0]*diff[2]-diff[1]**2)
            assert disc.upper()>=0
            z=disc.sqrt() if disc>=0 else arb(0).union(disc.upper().sqrt())
            return (tr(A)+tr(B)+sgn*z)/2
        U=frame_value(*ids[:2],1);V=frame_value(*ids[2:],-1);assert V>0 and U+V>0
        ans=(U-V)/(U+V);rows.append([int(i),[float(x) for x in nodes[i]],float(r.mid()),float(phi.mid()),ids,str(ans),estimate])
        proof.append(dict(material=[str(z) for z in n],common_frame=[str(z) for z in [p,q,k]],metric={str(j):[str(z) for z in Ht] for j,Ht in metric.items()},plus=str(U),minus=str(V),lower=str(ans.lower())))
        print('TRUE FOUR TIME FULL TENSOR WITNESS',i,ids,estimate,str(ans),flush=True)
    (out/'directed-free-tensor-physical-witnesses-and-real-material-jets.json').write_text(json.dumps(dict(clocks=len(ts),rows=rows,proof=proof)))
    np.savez_compressed(out/'actual-four-time-tensor-sites-for-the-next-physical-step.npz',rays=nodes[[c[1] for c in candidates]],frames=[c[2] for c in candidates],ids=[c[3] for c in candidates],times=ts,estimated=[c[0] for c in candidates])
if __name__=='__main__':main()

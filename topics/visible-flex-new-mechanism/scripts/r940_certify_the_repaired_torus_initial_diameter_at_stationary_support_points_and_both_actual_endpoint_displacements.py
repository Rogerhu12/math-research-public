"""Use quadratic rather than first-order entire-surface support error on the
repaired initial torus. Integer face-cone widths and marked Bishop frames."""
import json,math,pathlib
from fractions import Fraction
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import r940_enclose_the_actual_endpoint_bishop_frames_and_both_macroscopic_displacements_of_the_new_displaced_torus as mark
import r940_enclose_the_material_jacobian_of_the_displaced_torus_over_its_entire_three_dimensional_domain as geom
pa=mark.pa;mov=mark.mov;A=mark.A;pi=mark.pi;Q=mark.CART
def sup_width(P):
    vh=ConvexHull(P).vertices;d=squareform(pdist(P[vh]));ix=np.unravel_index(np.argmax(d),d.shape)
    delta=P[vh[ix[0]]]-P[vh[ix[1]]];lower=int(delta@delta);target=math.isqrt(lower)+int(.00012*Q)+2
    cells=[(k,i,j) for k in range(3) for i in range(4) for j in range(4)]
    upp=Fraction(lower,1);history=[]
    for d in range(2,12):
        M=2**d;new=[];closed=0
        for off in range(0,len(cells),32):
            block=cells[off:off+32];dirs=[]
            for k,i,j in block:
                dr=[-M+2*i+1,-M+2*j+1];dr.insert(k,M);dirs.append(dr)
            dirs=np.array(dirs,dtype=np.int64)
            assert int(abs(P).max())*M*3<2**61
            widths=np.ptp(P@dirs.T,axis=0)
            for (k,i,j),dire,w in zip(block,dirs,widths):
                # Every unit chord is in a positive cube face up to a sign.
                # Its angle to the face center has sine bounded by sqrt(2)/M.
                ub=Fraction(int(w)**2*M*M,int(dire@dire)*(M*M-2))
                if ub<=target**2 or d==11:upp=max(upp,ub);closed+=1
                else:new.extend((k,2*i+a,2*j+b) for a in (0,1) for b in (0,1))
        history.append([M,len(cells),closed,len(new)]);cells=new
        if not cells:break
    assert not cells
    return (A(upp.numerator)/upp.denominator).sqrt()/Q,A(lower).sqrt()/Q,history
def true_diameter(o,cf,n,m):
    rows=[];err=0;w=A(21)/10;S=A(20)/7;a=A(3)/10
    angles=[((2*pi*j/m).cos(),(2*pi*j/m).sin()) for j in range(m)]
    for i in range(n):
        t=2*pi*i/n;P=[S*(t.cos()+a*(3*t).cos()),S*(t.sin()-a*(3*t).sin()),2*S*a.sqrt()*(2*t).sin()]
        T=mark.normalized([-t.sin()-3*a*(3*t).sin(),t.cos()-3*a*(3*t).cos(),4*a.sqrt()*(2*t).cos()])
        axis=min(range(3),key=lambda j:abs(float(T[j].mid())))
        e=mark.normalized(mark.cross(T,[A(int(j==axis)) for j in range(3)]));f=mark.cross(T,e)
        for co,si in angles:
            pt=o.linear([p+co*b+si*c for p,b,c in zip(P,e,f)],cf)
            box=[mark.proof.endpoints(x,Q) for x in pt];center=[(l+h)//2 for l,h in box]
            err=max(err,1+math.isqrt(sum(max(c-l,h-c)**2 for (l,h),c in zip(box,center))));rows.append(center)
    # Gaussian slope and Hessian are bounded over all of R^3.
    total=sum(geom.magnitudes(cf[3*i:3*i+3]) for i in range(3,13))
    lip=1+geom.magnitudes(cf[:9])+total*(-A(1)/2).exp()/w
    hess=total/w**2
    eps2=((1+A(1)/2)*(A(25)/3)*pi/n)**2+(pi/m)**2
    # On the undeformed initial unit tube ||II||<=1 since ||kappa_axis||<1/2.
    # Every direction's support maximum is stationary on this closed surface.
    # Along an initial unit geodesic the second derivative after Phi is <=H+Lip.
    hi,lo,tree=sup_width(np.asarray(rows,dtype=np.int64))
    return hi+(hess+lip)*eps2+2*A(err)/Q,lo-2*A(err)/Q,dict(squared_intrinsic_cover=mark.show(eps2),
        representative_error=err,cone_tree=tree,center_width=mark.show(hi),hessian_plus_lip=mark.show(hess+lip),ns=n,nu=m)
def Hphi(x):return [A(1),x,4*x*(1-x),4*x*(1-x)*(2*x-1),16*x**2*(1-x)**2]
def main():
    src=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    v=src['parent'];blend=mark.r(src['blend']);scale=[mark.r(x) for x in src['scale']]
    P=pa.bsh.prep(384,12288);L=P[3];os=[pa.RegularOracle(P,h,-.495*h,6) for h in (0,.7)]
    model=mov.PeriodicMovie(os,256,80,L)
    def l(x):return sum(t*b for t,b in zip(Hphi(x),scale))
    def coeff(x):
        c=geom.polynomial(model,v,x);e=1-blend*(1-x)**2
        return [b*e if i<39 else b for i,b in enumerate(c)]
    ambient=[]
    for j in range(128):
        x=mark.bx(j,j+1,128);sl=l(x);assert sl>0
        ab=geom.ambient(coeff(x));lr=lambda j:mark.bx(*ab[j],mark.Q)
        ambient.append([mark.show(lr(0)*sl),mark.show(lr(1)*sl),mark.show(lr(2)*sl),mark.show(lr(3)*sl)])
    cc=[coeff(A(i)) for i in (0,1)]
    # Choose actual terminal points on the covering geometry, independently of material labels.
    cf=np.array([float(a.mid()) for a in cc[1][:39]]).reshape(13,3)
    X=model.M[1][0];phi,_=pa.physbasis(X,model.anchors[1]);Y=X+phi@cf
    hull=ConvexHull(Y).vertices;dist=squareform(pdist(Y[hull]));pair=hull[np.unravel_index(np.argmax(dist),dist.shape)[0]],hull[np.unravel_index(np.argmax(dist),dist.shape)[1]]
    samples=[(Fraction(int(i)//80,256),Fraction(int(i)%80,80)) for i in pair]
    done=[]
    for n,m,arc in ((512,112,8192),(768,160,16384)):
        b0=mark.Boundary(A(0),arc);b1=mark.Boundary(A(7)/10,arc);d,lo,details=true_diameter(b0,cc[0],n,m)
        du=A(mark.show(d*l(A(0)))[1])/mark.Q;dl=A(mark.show(lo*l(A(0)))[0])/mark.Q
        chord=[]
        for j,bank in enumerate((b0,b1)):
            pp=[bank.marked(Fraction(s,8),0,cc[j]) for s in (1,5)]
            chord.append(l(A(j))*mark.length([a-b for a,b in zip(*pp)]))
        ds=[b1.linear(b1.point(A(s.numerator)/s.denominator,2*pi*u.numerator/u.denominator),cc[1]) for s,u in samples]
        final_d=l(A(1))*mark.length([a-b for a,b in zip(*ds)])
        macro=abs(chord[1]-chord[0])/2;image=(final_d-du)/2
        done.append(dict(upper=mark.show(du)[1],lower=mark.show(dl)[0],material=mark.show(macro),image=mark.show(image),terminal=mark.show(final_d),details=details))
        if du<A(19)/2 and macro>3*du/10 and image>0:break
    body=dict(units=mark.Q,levels=done,ambient=ambient,reach_lower=min(t[3][0] for t in ambient),min_world=min(t[0][0] for t in ambient),material_jacobian_from_parent=True)
    with open('directed-repaired-torus-stationary-support-diameter-and-macroscopic-witnesses.json','w') as f:json.dump(body,f)
    print('RESULT '+json.dumps({k:t for k,t in body.items() if k!='ambient'},separators=(',',':')))
if __name__=='__main__':main()

"""Prove curvature, support, held-frame movement and distinct endpoint volume for a fitted packet."""
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import argparse, hashlib, importlib.util,json
import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('child',HERE/'3f95_strong_packet_successor_gram.py')
J=importlib.util.module_from_spec(sp);sp.loader.exec_module(J)
C=J.C;P=J.P

def bernstein_inverse():
    n=5
    aug=[]
    for i in range(n+1):
        t=Q(i,n)
        aug.append([comb(n,j)*t**j*(1-t)**(n-j) for j in range(n+1)]+[Q(i==j) for j in range(n+1)])
    for j in range(n+1):
        f=aug[j][j];aug[j]=[v/f for v in aug[j]]
        for i in range(n+1):
            if i!=j:
                f=aug[i][j];aug[i]=[a-f*b for a,b in zip(aug[i],aug[j])]
    inv=np.array([[float(v) for v in row[6:]] for row in aug])
    if max(sum(abs(v) for v in row[6:]) for row in aug)>40:raise ValueError('interpolation norm')
    return inv

def subnodes(edges,q):
    return [a+(b-a)*Q(5*i+j,5*q) for a,b in zip(edges,edges[1:]) for i in range(q) for j in range(6)]

def scalar_cap(z,sub,nt):
    c=z['C'];m=int(z['modes']);tx,ty=map(J.qs,(z['tx'],z['ty']))
    ph=J.phase_nodes(nt,max(m,1))[:,:2*m+1]
    ps=C.pieces();total=C.integrals(Q(0),ps)
    ey=sorted(set(ty)|{sgn*(j+s)*C.W for j in range(3) for a,l,v in ps for s in (a,a+l) for sgn in (-1,1)})
    f=Q(27,250);L=Q(133,500);ex=sorted(set(tx)|{f+s*L for s in (0,Q(1,25),Q(23,50),Q(27,50),Q(24,25),1)})
    xs=subnodes(ex,sub);ys=subnodes(ey,sub)
    inv=bernstein_inverse()
    def bt(mat):
        a=mat.reshape(-1,6,*mat.shape[1:])
        return np.einsum('lr,br...->bl...',inv,a,optimize=True).reshape(mat.shape)
    XX=bt(J.design(tx,xs,0).toarray());YY=bt(J.design(ty,ys,2).toarray())
    ax=bt(np.array([J.xterms(x)[0] for x in xs]))
    vy=bt(np.array([J.yterms(y,ps,total)[6:8] for y in ys]))
    # The true acceleration and p_y are continuous across all pulse/spline joins.
    ac,bb=J.derivative_controls(c,tx,ty,0,2)
    if max(bb)>4 or np.max(abs(XX))>2 or np.max(abs(YY))>2:raise ValueError('control bounds')
    q=XX@ac[:,:,:,2].reshape(ac.shape[0],-1)
    q=q.reshape(len(xs),ac.shape[1],2*m+1)
    if max(abs(vy).max(),abs(ax).max())>12:raise ValueError('source size')
    peak=0.
    for j in range(0,len(ys),40):
        block=q.transpose(0,2,1)@YY[j:j+40].T
        block=block.transpose(0,2,1)
        block[:,:,1]+=ax[:,None]*vy[j:j+40,0]
        block[:,:,2]-=ax[:,None]*vy[j:j+40,1]
        for h in range(0,len(ph),32):
            peak=max(peak,float(np.max(abs(block@ph[h:h+32].T))))
    # Polynomial degree <=5 in each spatial variable. The transformed rows
    # are its tensor Bernstein controls. A sample of each control in time is
    # extended by the Bernstein second-derivative estimate in the phase angle.
    eps=Q(1,10**7)
    return (Q.from_float(peak)+eps)/(1-Q(m*m,2*nt*nt)),[len(xs)//6,len(ys)//6,len(ph)],peak

def proof(path,receipt,sub,nt):
    rep=json.loads(receipt.read_text())
    if rep['field']!=J.filehash(path):raise ValueError('Gram report belongs to a different physical field')
    gram=Q(rep['whole_upper_num'],rep['unit'])
    if gram>Q(1,10000):raise ValueError('explicit positive rank gate')
    with np.load(path,allow_pickle=False) as z:
        c=z['C'];tx,ty=map(J.qs,(z['tx'],z['ty']))
        cap,coverage,peak=scalar_cap(z,sub,nt)
        bounds={}
        for key in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            _,vv=J.derivative_controls(c,tx,ty,*key);bounds[key]=list(map(Q.from_float,vv))
    r=J.R.bounds();theta=C.TH;ca=1-theta**2/2;ay=Q(8);ayy=Q(62)
    b,b1,b2=r['b'],r['b1'],r['b2'];A=1+b
    y1,z1,y2,z2=(r[k] for k in ('y1','z1','y2','z2'))
    xp,yp,zp=bounds[0,0];V,U,aa,bb,cc=[bounds[key] for key in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    tail=Q(1,10**20)
    mindet=(1-r['dx']-V[0])*(ca-U[1])-(r['dy']+U[0])*(ay*y1+V[1])
    if mindet<=0:raise ArithmeticError('projection')
    # xi,eta are slopes of the new Cartesian height graph (n=(-xi,-eta,1)/norm).
    xi=((ay*z1+V[2])*(A+U[1])+(A*theta+U[2])*(ay*y1+V[1]))/mindet
    eta=(A*theta+U[2]+xi*(r['dy']+U[0]))/(ca-U[1])
    eta_tan=(U[2]+theta/ca*U[1]+xi*(r['dy']+U[0]))/(ca-U[1])
    slope=Q(1)/(Q(47,100)*Q(24,25)*C.W)
    cy=b1+A*theta**2;cz=(b1+A)*theta
    qy=A*(y1+theta*z1);qay=A*(y2+theta*z2)+y1*cy+z1*cz
    qyy=A*b1+4*b*slope*(y1+theta*z1)+A*theta*slope*(theta*y1+z1)
    # Previous six-packet integer certificate gives |X_xx|<.07 (checked below).
    # Check from scratch using the third a-derivative in the first integral.
    n3=Q(3,8)*theta**4*r['m'][1] if 'm' in r else Q(3,8)*theta**4*Q(53,100)
    D0=r['qlo']*ca
    d12=theta**2/(2*ca);d3=Q(3,8)*theta**4/ca
    b3=n3/D0+(3*b2+3*b1)*d12+b*d3
    y3=3*C.W*(b3+3*(b2+b1)*theta**2+A*theta**4)
    z3=3*C.W*((b3+3*b2)*theta+(3*b1+A)*theta**3)
    cy2=b2+(2*b1+A)*theta**2;cz2=(b2+2*b1)*theta+A*theta**3
    qaay=A*(y3+theta*z3)+2*(y2*cy+z2*cz)+y1*cy2+z1*cz2
    xxx=8657*r['U']+3*ay*ayy*r['Ua']+ay**3*3*C.W*qaay
    hxx=xi*(xxx+aa[0])+eta*(ayy*y1+ay**2*y2+aa[1])+ayy*z1+ay**2*z2+aa[2]
    hxy=xi*(ayy*qy+ay**2*qay+bb[0])+eta*(ay*cy+bb[1])+ay*cz+bb[2]
    # Use eta=tan(phi)+small to bound the directional rotation between the
    # native turning normal and the new graph normal. The large term and the
    # literal physical delta P_yy,z were combined in scalar_cap.
    normal_mismatch=U[2]+eta*U[1]+xi*(r['dy']+U[0])
    hyy=cap+(b/ca+(1/ca-1)+A*eta_tan*theta)*theta*slope+4*b*slope*normal_mismatch+xi*(ay*qyy+cc[0])+eta*cc[1]
    # Actual metric >= (1-eps)g in all material directions, and original g>=lo.
    low=(1-gram)*r['lo'];k=Q(1000,107);wall=k*low
    if min(wall-hxx,wall-hyy)<=0 or (wall-hxx)*(wall-hyy)<=hxy*hxy:
        raise ValueError(('curvature wall',*[float(v) for v in (hxx,hxy,hyy,cap,wall)],coverage))
    # A quantitative endpoint volume comparison accommodates the new real corrections.
    rad=Q('1.060342026')+2*max(xp+yp+zp,Q(0))
    z0=Q('.001495288')+zp
    # Radius .107 is admissible through old outer wall and shifted support.
    supp=(1-(xi**2+eta**2)/2)*(Q('.11394034610710')-z0)-Q('.38')*xi-Q('.04')*eta
    if max(float(xp),float(yp),float(zp))>3e-6 or not (xi<Q('.0024') and eta<Q('.044') and supp>Q('.107') and Q('.107')>rad/10):raise ValueError('global support/diameter gate')
    held=Q('.05376372415') # unchanged H and exterior supporting bottom plane
    grip=Q('.2159998')
    if not (held>rad/20 and grip>rad/5):raise ValueError('movement/holding')
    volume=Q('.216')*Q('.02')*ca*C.W*theta*Q(53,100)/2*(1-theta**2/24)
    volume_loss=Q('.75')*Q('.061')*(zp+Q('.043')*(xp+yp))
    if volume<=volume_loss:raise ValueError('volume ambiguity')
    return dict(field=rep['field'],coverage=coverage,correlated_yy_sample=peak,yy_upper=float(cap),
                height_slope=[float(xi),float(eta)],min_horizontal_det=float(mindet),
                form_entry_bounds=list(map(float,(hxx,hxy,hyy))),wall=float(wall),minimum_support=float(supp),
                whole_curvature_below_1000_over_107=True,whole_reach_lower='.107',diameter_upper=float(rad),
                held_lower=float(held),fixed_open_diameter_lower=float(grip),
                endpoint_volume_gap_lower=float(2*(volume-volume_loss)))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('position',type=Path);p.add_argument('gram',type=Path)
    p.add_argument('--split',type=int,default=3);p.add_argument('--phase',type=int,default=72)
    o=p.parse_args();print(json.dumps(proof(o.position,o.gram,o.split,o.phase)))


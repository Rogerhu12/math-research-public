"""Enclose every material point and each signed offset of a tilted minimal annulus and an asymmetric opening."""
from pathlib import Path
import json
import math
import sys

import numpy as np
from flint import arb, ctx
from r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles import S, approx, binary, norm_floor

A = arb
SHELL_R = A(101)/100
PX, PZ = A(18)/5, -A(13)/5
DW, SW = A(13)/200, A(1)/200


def box(x,y):
    return min(x.lower(),y.lower()).union(max(x.upper(),y.upper()))


def clipped(x,low,high):
    if x.upper()<low or x.lower()>high:
        return None
    return max(x.lower(),low).union(min(x.upper(),high))


def safe_root(x):
    # Taking a square root after forming [0,b] can include a negative rounding ulp.
    lo=max(A(0),x.lower()).sqrt()
    hi=max(A(0),x.upper()).sqrt()
    return box(lo,hi)


def fixed(x):
    return int((x.lower()*S).floor().unique_fmpz()),int((x.upper()*S).ceil().unique_fmpz())


def point_box(x,z):
    xl,xh=fixed(x)
    zl,zh=fixed(z)
    return (xl,xh,zl,zh)


def cube(q):
    a,b,c=q
    return np.column_stack((a,b,c))


def rho_floor(x,y):
    return norm_floor(x*x+y*y)


class Cloud:
    """Keep outward integer boxes in disjoint groups. Every reject uses an exact integer distance."""
    def __init__(self, xs, zs, rad, out, label):
        unit=256
        group=32768
        tag=np.stack((xs//unit,zs//unit),axis=1)
        unique=np.unique(tag,axis=0)
        ix=unique[:,0];iz=unique[:,1]
        gids, gi=np.unique(np.stack((ix*unit//group,iz*unit//group),axis=1),axis=0,return_inverse=True)
        order=np.argsort(gi)
        counts=np.bincount(gi)
        off=np.r_[0,np.cumsum(counts)]
        self.data=np.stack((ix*unit-rad,(ix+1)*unit+rad,iz*unit-rad,(iz+1)*unit+rad),axis=1)[order]
        self.off=off
        self.groups=np.stack((np.minimum.reduceat(self.data[:,0],off[:-1]),np.maximum.reduceat(self.data[:,1],off[:-1]),
                              np.minimum.reduceat(self.data[:,2],off[:-1]),np.maximum.reduceat(self.data[:,3],off[:-1])),axis=1)
        np.savez_compressed(out/(label+'.npz'),groups=self.groups,offsets=off,leaves=self.data)
        self.n=len(unique)

    @staticmethod
    def d2(a,b):
        dx=np.maximum(0,np.maximum(a[:,0]-b[1],b[0]-a[:,1]))
        dz=np.maximum(0,np.maximum(a[:,2]-b[3],b[2]-a[:,3]))
        return dx*dx+dz*dz

    def clear(self,b):
        cand=np.nonzero(self.d2(self.groups,b)<=S*S)[0]
        for c in cand:
            if np.any(self.d2(self.data[self.off[c]:self.off[c+1]],b)<=S*S):
                return False
        return True


def rotation(Q):
    # The true pose is the Cayley rotation of these three binary64 coefficients.
    a=[binary((Q[2,1]-Q[1,2])/(1+np.trace(Q))),
       binary((Q[0,2]-Q[2,0])/(1+np.trace(Q))),
       binary((Q[1,0]-Q[0,1])/(1+np.trace(Q)))]
    den=1+sum(v*v for v in a)
    x,y,z=a
    return [[1-2*(y*y+z*z)/den,2*(x*y-z)/den,2*(x*z+y)/den],
            [2*(x*y+z)/den,1-2*(x*x+z*z)/den,2*(y*z-x)/den],
            [2*(x*z-y)/den,2*(y*z+x)/den,1-2*(x*x+y*y)/den]],a


def middle(cfg,out):
    na,nq=cfg['az'],cfg['radial']
    Q,a=rotation(np.asarray(cfg['Q']))
    D=np.array([approx(binary(v),2) for v in cfg['d']],dtype=np.int64)
    M=np.array([[approx(v,2) for v in row] for row in Q],dtype=np.int64)
    freq=(1,5,6,11)
    trig={}
    for f in freq:
        az=[2*A.pi()*f*j/na for j in range(na)]
        trig[f]=[np.array([approx(k.cos(),2) for k in az],dtype=np.int64),
                 np.array([approx(k.sin(),2) for k in az],dtype=np.int64)]
    r0=A(167)/50
    c=2*r0*(A(1)/11)**(A(1)/12)/(1+A(1)/11)
    targets={(ax,sg):[[],[]] for ax in ('inner','outer') for sg in (0,-1,1)}
    maximum=[0,0,0,0]
    for k in range(nq):
        q=A(1)/100+A(15)*(2*k+1)/(200*nq)
        t=(1-q)/(11+q)
        rr=t**(A(1)/12)
        am=c/(2*rr);bm=am*t/11;cm=c*rr**5/5;hm=2*t.sqrt()/(1+t);vm=(t-1)/(1+t)
        am,bm,cm,hm,vm=[approx(v,2) for v in (am,bm,cm,hm,vm)]
        for sg in (0,-1,1):
            x=(-am*trig[1][0]-bm*trig[11][0]+sg*hm*trig[6][0])//S
            y=(-am*trig[1][1]-bm*trig[11][1]+sg*hm*trig[6][1])//S
            z=cm*trig[5][0]//S+sg*vm
            W=cube((x,y,z))@M.T//S+D
            xo,yo,zo=W.T
            rho=rho_floor(xo,yo)
            vx=xo-round(.32*S);vz=zo-round(3.04*S)
            rad=rho_floor(yo,vz)
            targets['inner',sg][0].append(vx);targets['inner',sg][1].append(rad)
            targets['outer',sg][0].append(rho);targets['outer',sg][1].append(zo)
            if not sg:
                maximum=[max(maximum[0],int(np.max(abs(xo)))),max(maximum[1],int(np.max(rho))),
                         max(maximum[2],int(np.max(abs(zo)))),max(maximum[3],int(np.max(rad)))]
    # |X_q|=R/J <.362, |X_u|=R<3.35; both signed derivatives are at most twice these bounds.
    # Integer angular/coefficient/3x3 pose rounding costs less than 100 units per projected component.
    Rhi=r0*((A(1)-A(16)/100)**-1*(11/(11+A(16)/100))**11)**(A(1)/12)
    Jlo=(1-A(16)/100)*(11+A(16)/100)
    assert Rhi<A(335)/100 and Rhi/Jlo<A(362)/1000
    ans={}
    for (ax,sg),(xx,zz) in targets.items():
        rad=int(((1+abs(sg))*(Rhi*A.pi()/na+Rhi/Jlo*A(15)/(200*nq))*S).upper().ceil().unique_fmpz())+110
        ans[ax,sg]=Cloud(np.concatenate(xx),np.concatenate(zz),rad,out,'middle-'+ax+'-'+str(sg))
    return ans,maximum,[str(v) for v in a]


def g(t):
    e=binary(.024);L=A.pi()/(1-e)
    def primitive(w):
        return w**3*(1-w/2)
    if t.upper()<e.lower():
        return L*e*primitive(t/e)
    if t.lower()>(1-e).upper():
        return A.pi()-L*e*primitive((1-t)/e)
    return L*(t-e/2)


def oldroll(O,j,l,h):
    # l,h are dyadic fractions within original primitive interval j.
    n=384
    low=(j+l)/n;high=(j+h)/n
    gamma=box(g(low),g(high))
    sn,cn=gamma.sin(),gamma.cos()
    prev=box(g(A(j)/n),g(high))
    # The stored anchors of the original b=3.65 roll have <=32 integer units of error.
    radius=A(int(O[0,j]))/S+(A(39)/10-binary(3.65))+A(0,A(32)/S)
    z=A(int(O[1,j]))/S+A(0,A(32)/S)
    step=binary(1.035)*A.pi()/(1-binary(.024))*box(l,h)/n
    return radius+step*prev.cos(),z-step*prev.sin(),sn,cn


def clipped_unit(q):
    if q.upper()<=0:return A(0)
    if q.lower()>=1:return A(1)
    return max(A(0),q.lower()).union(min(A(1),q.upper()))


def wt(v):
    def w(x):return x**3*(10-15*x+6*x**2)
    def tail(x):return (1-x)**3*(A(1)/2+3*x/2+3*x**2+5*x**3)
    return box(w(v.lower()),w(v.upper())),box(tail(v.lower()),tail(v.upper()))


def shellbox(O,j,l,h,aa,ab,sg,branch):
    ro,z,sn,cn=oldroll(O,j,l,h)
    de=A(3)/10;sh=A(37)/100
    w,t=wt(clipped_unit((sh*sn+de*cn)/DW))
    ro=ro-(1-w)*sh+DW*t*sn;z=z-(1-w)*de+DW*t*cn
    v=ro*sn+(z-PZ)*cn-SHELL_R
    hor=PX*sn
    if branch=='center':
        if (v+hor).upper()<SW.lower():return None
        return point_box(abs(ro+sg*sn),z+sg*cn)
    if branch=='ball':
        if (v-hor).lower()>0:return None
        if hor.lower()<=0:
            ca=A(-1).union(A(1))
        else:
            lo=(v/hor).lower()
            if lo>1:return None
            ca=max(lo,A(-1)).union(A(1))
        k=SHELL_R+SW/2+sg
        delta=k*sn
        r2=PX**2+delta**2+2*PX*delta*ca
        return point_box(safe_root(r2),PZ+k*cn)
    if (v+hor).upper()<0 or (v-hor).lower()>SW.upper():return None
    arg=box(aa,ab)
    if hor.lower()<=0:ca=A(-1).union(A(1))
    else:
        ca=clipped((v-SW*arg)/hor,A(-1),A(1))
        if ca is None:return None
    g0,t0=wt(arg);k=(1-g0)*SHELL_R+SW*t0+sg
    pc=(1-g0)*PX;m=g0*ro+k*sn
    # m can be slightly negative on a wide interval. Use the full bilinear expansion.
    r2=pc**2+m**2+2*pc*m*ca
    return point_box(safe_root(r2),g0*z+(1-g0)*PZ+k*cn)


def test_shell(O,oracle,sg,label,cfg):
    counts={};openings=[]
    for branch in ('center','ball','mixed'):
        ends=rem=0
        stack=[(j,0,0,0,0) for j in range(384)]
        while stack:
            j,a,da,b,db=stack.pop()
            l=A(a)/(1<<da);h=A(a+1)/(1<<da)
            ab=A(b)/(1<<db);ac=A(b+1)/(1<<db)
            rect=shellbox(O,j,l,h,ab,ac,sg,branch)
            if rect is None or oracle.clear(rect):
                ends+=1;continue
            # a dyadic subdivision of the support CDF coordinate resolves the true small angular transition.
            if da>=cfg['meridian_refinements'] and (branch!='mixed' or db>=cfg['support_refinements']):
                rem+=1
                if len(openings)<24:openings.append([label,branch,j,a,da,b,db,rect])
                if rem>=cfg['open_leaf_limit']:break
                continue
            if branch=='mixed' and db<cfg['support_refinements'] and (db<da+8 or da>=cfg['meridian_refinements']):
                stack.extend([(j,a,da,2*b+i,db+1) for i in range(2)])
            else:
                stack.extend([(j,2*a+i,da+1,b,db) for i in range(2)])
        counts[branch]=dict(clear=ends,remaining=rem,unvisited=len(stack))
    return counts,openings


def inner_profile_test(I,oracle,offset):
    x,p,nx,nr=I
    xx=x+offset*nx;pp=p+offset*nr
    # Each offset meridian remains increasing in x and decreasing in transverse radius;
    # the shoulder and the nose have positive parallel tangent multiplier at both signs.
    gaps=[]
    for i in range(len(x)-1):
        a,b=sorted((int(xx[i]),int(xx[i+1])))
        c,d=sorted((int(pp[i]),int(pp[i+1])))
        if not oracle.clear((a-35,b+35,max(0,c-35),d+35)):
            gaps.append(i)
    return gaps


def size(I,O,maximum):
    x,p=I[:2]
    # Node-wise coordinate upper bounds for each complete monotone segment.
    s=np.maximum(x[:-1],x[1:])+math.ceil(.32*S)+35
    y=np.maximum(p[:-1],p[1:])+35
    r_orig=np.maximum(O[0,:384],O[0,1:385])+34
    zlo=np.minimum(O[1,:384],O[1,1:385])-34
    zhi=np.maximum(O[1,:384],O[1,1:385])+34
    rat=lambda x: math.ceil(x*S)+2
    sets=[(r_orig+rat(.25),zlo,zhi,0),
          (r_orig-rat(.12)+6,zlo-rat(.30),zhi-rat(.30)+4,rat(.065))]
    # The original input opening is b=3.65; the true new two openings are 3.90 and 3.53.
    sq=lambda x:x*x
    up=lambda v:norm_floor(v)+1
    H=rat(3.04)
    icap=0
    for rr,lo,hi,fee in sets:
        for r,z in zip(rr,lo):
            h=H-z
            small=up(sq(s+r)+sq(h+y))
            full=up(sq(s)+sq(y))+up(sq(r)+sq(h))
            d=np.where(h*s<=y*r,full,small)
            icap=max(icap,int(d.max()+fee))
    caps=0
    for aa in sets:
        for bb in sets:
            for rad,lo,hi in zip(*aa[:3]):
                d=up(sq(rad+bb[0])+sq(np.maximum(abs(lo-bb[2]),abs(hi-bb[1]))))
                caps=max(caps,int(d.max()+aa[3]+bb[3]))
    # Inner self, distance to the central origin and to the additional asymmetric ball.
    ixlo=np.minimum(x[:-1],x[1:])-35;ixhi=np.maximum(x[:-1],x[1:])+35
    own=max(int(up(sq(np.maximum(abs(lo-ixhi),abs(hi-ixlo)))+sq(rad+y)).max())
            for lo,hi,rad in zip(ixlo,ixhi,y))
    iorigin=int(up(sq(s)+sq(H+y)).max())
    pxi=np.maximum(abs(ixlo+round(.32*S)-round(3.6*S)),abs(ixhi+round(.32*S)-round(3.6*S)))+3
    ipoint=int(up(sq(pxi)+sq(rat(5.64)+y)).max())+rat(1.015)
    opoint=0;oorigin=0
    for rr,lo,hi,fee in sets:
        zabs=np.maximum(abs(lo),abs(hi))
        zdist=np.maximum(abs(lo+round(2.6*S)),abs(hi+round(2.6*S)))+3
        opoint=max(opoint,int(up(sq(rr+rat(3.6))+sq(zdist)).max()+fee+rat(1.015)))
        oorigin=max(oorigin,int(up(sq(rr)+sq(zabs)).max()+fee))
    oorigin=max(oorigin,rat(4.441)+rat(1.015))
    # Every middle point within .002 in each projected component of some center (including quantization).
    maxr,maxz=maximum[1]+rat(.002),maximum[2]+rat(.002)
    mrad=int(up(sq(np.array(maxr,dtype=np.int64))+sq(np.array(maxz,dtype=np.int64))))
    out=dict(inner_roll=icap,rolls=caps,inner_self=own,inner_P=ipoint,rolls_P=opoint,
             middle_other=mrad+max(iorigin,oorigin,mrad),new_ball_self=rat(2.03))
    return {k:v/S for k,v in out.items()}


def run(cfg,out):
    ctx.prec=132
    out.mkdir(parents=True,exist_ok=True)
    src=np.load(cfg['original'])
    assert int(src['scale'])==S
    I,O=src['inner'],src['outer']
    assert O.shape==(4,769)
    if 'resume' in cfg:
        receipt=json.loads(Path(cfg['resume']).read_text())
        assert receipt['source_run']==47604353583 and not any(receipt['inner'].values())
        assert receipt['original_artifact']==cfg['original_artifact']
        path=out/'continuation.json'
        path.write_text(json.dumps(receipt,indent=2))
        for mid_sg,other_sg in ((0,-1),(-1,0),(0,1),(1,0)):
            key=str((mid_sg,other_sg))
            if key in receipt['outer']:continue
            supplied=np.load(Path(cfg['resume']).parent/('middle-outer-'+str(mid_sg)+'.npz'))
            oracle=Cloud.__new__(Cloud)
            oracle.data=supplied['leaves'];oracle.groups=supplied['groups'];oracle.off=supplied['offsets']
            assert oracle.off[-1]==len(oracle.data)
            counts,addresses=test_shell(O,oracle,other_sg,key,cfg)
            receipt['outer'][key]=counts
            receipt['unfinished']+=addresses
            path.write_text(json.dumps(receipt,indent=2))
            print('RESUMED_WHOLE_OUTER_PAIR',key,json.dumps(counts),'remaining',json.dumps(addresses[:2]),flush=True)
        return
    oracles,maxima,a=middle(cfg,out)
    receipt=dict(exact_pose_Cayley=a,diameter_upper=size(I,O,maxima),original_artifact=cfg['original_artifact'],
                 source_run=47604353583,inner={},outer={},unfinished=[])
    path=out/'continuation.json'
    def save():path.write_text(json.dumps(receipt,indent=2))
    save()
    print('DIRECT_ALL_DIAMETERS',json.dumps(receipt['diameter_upper']),flush=True)
    for mid_sg,other_sg in ((0,-1),(-1,0),(0,1),(1,0)):
        key=str((mid_sg,other_sg))
        a=inner_profile_test(I,oracles['inner',mid_sg],other_sg)
        receipt['inner'][key]=a;save()
        print('INNER_WHOLE_PAIR',key,'remaining',a[:25],'count',len(a),flush=True)
    for mid_sg,other_sg in ((0,-1),(-1,0),(0,1),(1,0)):
        key=str((mid_sg,other_sg))
        counts,openings=test_shell(O,oracles['outer',mid_sg],other_sg,key,cfg)
        receipt['outer'][key]=counts;receipt['unfinished']+=openings;save()
        print('OUTER_WHOLE_PAIR',key,json.dumps(counts), 'sample_remaining',json.dumps(openings[:1]),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

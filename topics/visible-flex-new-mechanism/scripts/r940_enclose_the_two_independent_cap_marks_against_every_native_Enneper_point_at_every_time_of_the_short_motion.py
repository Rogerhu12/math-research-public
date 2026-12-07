"""Directed rational endpoint brackets and all-radius, all-angle, all-time signed ball tests."""
import json,math,subprocess,time
from fractions import Fraction as Rat
from functools import lru_cache
from math import isqrt
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=112
Q=25*2**18
G=10**7
DP,DU,DS=32768,131072,8192
R=Rat(87,200)
q=Rat(43,40)+Rat(1,10**9)


def av(v):
    if isinstance(v,Rat):return arb(v.numerator)/v.denominator
    return arb(str(v))


def norm(v):
    return sum(a*a for a in v).sqrt()


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def up(n):
    x=isqrt(n)
    return x+(x*x<n)


def ceiling(x):
    return -(-x.numerator//x.denominator)


def rounded(t):
    i=round(float(t.mid())*G)
    if not abs(t*G-i)<1:raise ArithmeticError("node coordinate rounding failed")
    return i


def normed(v):
    d=norm(v)
    return [a/d for a in v]


def rational_upper(x,unit=10000000):
    n=math.ceil(float(x.upper())*unit)+1
    if not x<av(Rat(n,unit)):raise ArithmeticError("scalar upper round failed")
    return Rat(n,unit)


@lru_cache(maxsize=None)
def angular(j):
    u=2*arb.pi()*j/DU
    return (u.cos(),u.sin(),(2*u).cos(),(3*u).cos(),(3*u).sin())


@lru_cache(maxsize=None)
def hard(i,j):
    p=av(q)*i/DP;c,s,c2,c3,s3=angular(j%DU)
    z=[p*c-p**3*c3/3,p*s+p**3*s3/3,p*p*c2]
    w=1+p*p;n=[-2*p*c/w,2*p*s/w,(1-p*p)/w]
    return tuple(tuple(rounded(a+sg*av(R)*b) for a,b in zip(z,n)) for sg in (-1,0,1))


def shape_of(high):
    return (high[0]**2+high[1]**2+high[2]**2)


def make_segment(x0,n0,x1,n1,t0,t1,e0,nerr):
    x0=[av(a) for a in x0];x1=[av(a) for a in x1];n0=normed([av(a) for a in n0]);n1=normed([av(a) for a in n1])
    dt=av(t1)-av(t0);a=norm([p-q for p,q in zip(n0,n1)])
    m=((1+dot(n0,n1))/2).sqrt()
    if not m>av(nerr):raise ArithmeticError('uncertain normalization of free normals')
    yprime=norm([p-q for p,q in zip(x0,x1)])
    ymax=max(float(norm(x0).upper()),float(norm(x1).upper()))+.001
    if not (norm(x0)<av(ymax) and norm(x1)<av(ymax)):raise ArithmeticError('bad endpoint norm upper')
    D2=[rational_upper(dt*dt*(av(ymax)+sg*av(R))+2*dt*(yprime+sg*av(R)*a/m)+sg*3*av(R)*(a/m)**2) for sg in (0,1)]
    perturb=[e0,e0+rational_upper(2*av(R)*av(nerr)/(m-av(nerr)))]
    speed=rational_upper(dt*(av(ymax)+av(R))+yprime+av(R)*a/m)
    @lru_cache(maxsize=None)
    def pos(k):
        s=arb(k)/DS;t=av(t0)+s*dt;c=t.cos();si=t.sin()
        x=[(1-s)*a+s*b for a,b in zip(x0,x1)]
        n=normed([(1-s)*a+s*b for a,b in zip(n0,n1)])
        res=[]
        for sg in (-1,0,1):
            v=[a+sg*av(R)*b for a,b in zip(x,n)]
            res.append(tuple(rounded(b) for b in (c*v[0]-si*v[1],si*v[0]+c*v[1],v[2])))
        return tuple(res)
    return pos,D2,perturb,speed


# Both ordinary directions and both orders of opposite centers.
PAIRS=((1,0,R),(1,2,R),(0,1,R),(2,1,R),(0,2,2*R),(2,0,2*R))


def project_pass(A,H,r,err):
    c=tuple(2*sum(a[k] for a in A)-sum(v[k] for v in H) for k in range(3))
    # A has two corners and H has four. This axis is four times the
    # difference of their centroids. The exact low projection tests every vertex.
    scale=up(shape_of(c))
    if scale==0:return False
    low=min(dot(c,x) for x in A)-max(dot(c,x) for x in H)
    return low>(ceiling(r*G)+err)*scale


def certify(mark):
    pos,D2,perturb,speed=mark
    todo=[(p,p+DP//4,u,u+DU//16,s,s+DS//4,63) for p in range(0,DP,DP//4)
          for u in range(0,DU,DU//16) for s in range(0,DS,DS//4)]
    visited=0;leaves=0
    while todo:
        p,P,u,U,s,S,mask=todo.pop();visited+=1
        hs=[hard(i,j) for i in (p,P) for j in (u,U)]
        aa=[pos(s),pos(S)]
        dp=q*Rat(P-p,DP)
        du=Rat(710,113)*Rat(U-u,DU)
        dt=Rat(S-s,DS)
        # True signed hard position differs from bilinear interpolation
        # by at most (5 dp²+10 du²)/8. Endpoint position rounding adds 2/G.
        eh=(5*dp*dp+10*du*du)/8
        rem=0
        for k,(ix,jx,threshold) in enumerate(PAIRS):
            if not mask&(1<<k):continue
            sg=int(ix!=1)
            ef=D2[sg]*dt*dt/8+perturb[sg]*(1-Rat(s,DS))
            err=4+ceiling(G*(eh+ef))
            if not project_pass([a[ix] for a in aa],[h[jx] for h in hs],threshold,err):rem|=1<<k
        if not rem:
            leaves+=1;continue
        mid=(p+P)//2,(u+U)//2,(s+S)//2
        if visited>300000 or (P-p<=1 and U-u<=1 and S-s<=1):
            return dict(ok=False,visited=visited,leaves=leaves,box=[p,P,u,U,s,S],mask=rem,reason='unresolved')
        if visited%24==0 or max(float(dp),float(du),float(dt))<.0003:
            hh=hard(mid[0],mid[1]);a=pos(mid[2])
            for k,(ix,jx,threshold) in enumerate(PAIRS):
                if rem&(1<<k):
                    # A negative value with room for all input uncertainty is a
                    # real obstruction to this specific interpolated mark track.
                    d=tuple(h-v for h,v in zip(hh[jx],a[ix]))
                    e=4+ceiling(G*perturb[int(ix!=1)]*(1-Rat(mid[2],DS)))
                    if up(shape_of(d))+e<math.floor(G*threshold):
                        return dict(ok=False,visited=visited,leaves=leaves,point=mid,order=k,reason='true penetration')
        widths=[float(dp)*3 if P-p>1 else -1,float(du)*3.3 if U-u>1 else -1,
                float(dt*speed) if S-s>1 else -1]
        ix=int(np.argmax(widths))
        if ix==0:todo.extend([(p,mid[0],u,U,s,S,rem),(mid[0],P,u,U,s,S,rem)])
        elif ix==1:todo.extend([(p,P,u,mid[1],s,S,rem),(p,P,mid[1],U,s,S,rem)])
        else:todo.extend([(p,P,u,U,s,mid[2],rem),(p,P,u,U,mid[2],S,rem)])
    return dict(ok=True,visited=visited,leaves=leaves)


def compare_free(m1,m2):
    a,A,ep1,_=m1;b,B,ep2,_=m2
    stack=[(0,DS,63)];visited=0
    while stack:
        s,S,mask=stack.pop();visited+=1;rem=0
        for k,(ix,jx,rr) in enumerate(PAIRS):
            if not mask&(1<<k):continue
            va=[a(s)[ix],a(S)[ix]];vb=[b(s)[jx],b(S)[jx]]
            dt=Rat(S-s,DS)
            err=4+ceiling(G*(dt**2*(A[int(ix!=1)]+B[int(jx!=1)])/8+
                               (ep1[int(ix!=1)]+ep2[int(jx!=1)])*(1-Rat(s,DS))))
            if not project_pass(va,[*vb,*vb],rr,err):rem|=1<<k
        if rem:
            if S-s<=1:return dict(ok=False,visited=visited,s=s,S=S,mask=rem)
            k=(s+S)//2;stack.extend([(s,k,rem),(k,S,rem)])
    return dict(ok=True,visited=visited)


def main():
    out=Path('out');out.mkdir(exist_ok=True);tic=time.perf_counter()
    source=np.load(next(Path('physical').rglob('true-new-physical-source-integers.npz')))
    data=json.loads(next(Path('marks').rglob('two-free-mark-work.json')).read_text())
    selected=data['summary']['best_normal']
    exact=source['A'];nh=int(source['nh']);e=int(source['e']);v=int(source['v']);eta=int(source['eta'])
    with open('sites-and-uncertainty.txt','w') as f:
        f.write(f'{len(exact)} {nh} {Q} {Q//2} {e} {v} {eta}\n');np.savetxt(f,exact,fmt='%d')
    with open('reference-marks.txt','w') as f:
        f.write('4\n')
        for item in selected:
            for id,p in zip(item['pair'],item['track'][0]['positions']):
                f.write(str(id)+' '+' '.join(str(round(z*Q)) for z in p)+'\n')
    subprocess.run(['./bracket','sites-and-uncertainty.txt','reference-marks.txt',str(out/'initial-four-directed-brackets.txt')],check=True)
    initial={}
    for row in np.loadtxt(out/'initial-four-directed-brackets.txt',dtype=np.int64):
        id,*row=list(map(int,row));initial[id]=row
    answers=[]
    group=int(json.loads(Path('input.json').read_text())['group'])
    item=selected[group];tra=item['track']
    for j in range(6):
        segments=[];recs=[]
        for i,id in enumerate(item['pair']):
            row=initial[id];x0=[Rat(z,Q) for z in row[:3]] if j==0 else tra[j]['positions'][i]
            n0=row[3:6] if j==0 else tra[j]['normals'][i]
            # Allow an additional 3e-6 position and unit normal error for relative
            # smoothings. The source bracket is unique on the stated transverse ray.
            e0=Rat(row[9],Q)+Rat(3,10**6) if j==0 else Rat(0)
            nerr=Rat(2*row[10],row[11])+Rat(3,10**6) if j==0 else Rat(0)
            seg=make_segment(x0,n0,tra[j+1]['positions'][i],tra[j+1]['normals'][i],
                             Rat(j,20),Rat(j+1,20),e0,nerr)
            segments.append(seg);rec=certify(seg);recs.append(rec)
        geo=compare_free(*segments)
        ans=dict(segment=j,hard_free=recs,free_free=geo);answers.append(ans)
        print('DIRECTED_ALL_DISK_MARK_TRACK',group,j,json.dumps(ans),flush=True)
        (out/f'all-time-track-{group}.json').write_text(json.dumps(answers,indent=2))
    row1,row2=[initial[id] for id in item['pair']]
    x1=[av(Rat(v,Q)) for v in row1[:3]];x2=[av(Rat(v,Q)) for v in row2[:3]]
    final=tra[-1]['positions']
    length0=norm([a-b for a,b in zip(x1,x2)])-av(Rat(row1[9]+row2[9],Q))-av(Rat(6,10**6))
    length1=norm([av(a)-av(b) for a,b in zip(*final)])
    amp=(length0-length1)/2
    ok=all(v['free_free']['ok'] and all(w['ok'] for w in v['hard_free']) for v in answers)
    result=dict(ok=ok,group=group,initial_chord_lower=str(length0),terminal_chord=str(length1),marked_lower=str(amp),
                initial=initial,segments=answers,seconds=time.perf_counter()-tic)
    (out/f'complete-geometric-tracks-{group}.json').write_text(json.dumps(result,indent=2))
    print('WHOLE_TUBE_FOR_FREE_TRACK',group,ok,str(amp),result['seconds'],flush=True)


if __name__=='__main__':main()

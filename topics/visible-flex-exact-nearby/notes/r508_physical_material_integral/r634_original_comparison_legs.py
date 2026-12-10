"""Same closed Cauchy solution, compared to the original scalar on its actual metric."""
import hashlib
import io
import json
import sys
from pathlib import Path
import numpy as np
from r634_rational_two_physical_cauchy_legs import Q,lo,hi,up,down,divu,sl,su,eu,fp

STATE='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'
GRID='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8'

def data(root):
    records=[]
    for path in root.rglob('bare-r497-material-*.json'):
        p=json.loads(path.read_bytes())
        assert (p['state'],p['clock'])==(STATE,GRID)
        rows=p['rows']
        assert [r[0] for r in rows]==list(range(p['first'],p['end']))
        h=p['head']
        raw=path.with_name(h['file']).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==h['sha256']
        assert (h['angularHead'],h['timeHead'])==(32,3)
        head=np.frombuffer(raw,'<f8').reshape(len(rows),4,65)
        assert np.isfinite(head).all()
        weighted=np.sum(np.abs(head)*np.abs(np.arange(-32,33)),axis=(1,2))
        for r,w in zip(rows,weighted):
            v=min(hi(r[3]),hi('1.886e-9'))
            # Bernstein in the native real Mobius angle, after subtracting its literal constant.
            grad=min(194*v,194*hi(r[5]),hi(w*1.000000001+1e-95)+194*hi(r[7]))
            records.append((r[0],r[1],r[2],v,up(hi('7.527'),grad)))
    records.sort()
    assert [r[0] for r in records]==list(range(11906))
    assert all(a[2]==b[1] and a[1]<a[2] for a,b in zip(records,records[1:]))
    return records

def norm(x):return hi(str(x))
def charge(row,v,bare,term,shell):
    # a,b,c are |exp(-2gamma)-1|, |gamma'/w_b^2| and |gamma''/w_b^2|.
    rad=lo(float(v['w'][0]))-hi('1e-8')
    r2=down(rad,rad)
    e=hi('1.000000000007')
    eta=hi('8.449e-13');xi=hi('1.699863e-7') if shell else 0
    a=up(hi('2.00000000002'),up(hi('1.236'),eta)+up(hi('.000011682511'),xi))
    b=divu(up(hi('24.2'),eta)+up(hi('.003417969'),xi),r2)
    c=min(up(hi('2502'),eta)+divu(xi,r2),divu(hi(term),lo('4.427')))
    ub=hi('.392');cd=hi(row[22])+hi('.000020');md=hi(row[23])+hi('.000020')
    K=divu(max(hi(abs(z)) for z in v['q']),r2)+hi('2e-6')
    X,C,M,p,ang=map(hi,['8.206','7.61','1.145','2.65','1.224'])
    # p and ang are literal coordinate derivatives, w_b<=1.727.
    wtop=hi(float(v['w'][1]))+hi('1e-8')
    wh=up(wtop,wtop)
    pt=up(wh,M)+up(ub,ang)
    at=up(wh,C+Q)+up(ub,p)
    wt=2*(up(p,M)+up(ang,C))
    fd,ft=bare
    xt=min(up(hi('7.527'),96*X),divu(2*up(M,md)+up(K,wt)+ft+up(X,cd),lo('.3859')))
    A=X+C+8*K
    At=xt+cd+2*up(K,ang)
    B=up(p,X+C)+2*up(ang,M)
    Bt=up(pt,X+C)+up(p,xt+cd)+2*(up(at,M)+up(ang,md))
    G=up(p,p)+up(ang,ang)
    Gt=2*(up(p,pt)+up(ang,at))
    f=up(up(e,e),fd)+up(up(e,a),A)+up(up(up(e,e),b),B)+up(a,a)+up(up(up(e,b),up(e,b)),G)+up(up(e,c),hi('4.4271'))
    ftheta=up(up(e,e),ft)+up(up(e,a),At)+up(up(up(e,e),b),Bt)+up(up(up(e,b),up(e,b)),Gt)+up(up(e,c),up(e,wt)+2*up(a,ang))
    return f,ftheta

def run(root):
    def read(name,sha):
        paths=list(root.rglob(name));assert len(paths)==1,paths
        raw=paths[0].read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
        return raw
    a=np.load(io.BytesIO(read('physical-slopes.npy','ff832e0317f504dbe70be15e72a8cfee4f73340f649110204bb67a5406d7586c')))
    clock=json.loads(read('r607-wave-clock.json','c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'))
    with np.load(io.BytesIO(read('negative-gauss-time-budgets.npz','2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'))) as g:
        gl,gr,term=g['left'],g['right'],g['terms'][0,:,5]
    rows=data(root)
    intervals=[(a[:,0],a[:,1]),([v['l'] for v in clock],[v['r'] for v in clock]),(gl,gr),([r[1] for r in rows],[r[2] for r in rows])]
    mid=5.45176731631273
    nodes=np.unique(np.concatenate([np.asarray(v) for group in intervals for v in group]+[[6.2157,6.23,mid]]))
    nodes=nodes[(nodes>=a[0,0])&(nodes<=a[-1,1])]
    x,y=nodes[:-1],nodes[1:]
    idx=[]
    for left,right in intervals:
        left,right=np.asarray(left),np.asarray(right)
        k=np.searchsorted(left,x,side='right')-1
        assert np.all(k>=0) and np.all(left[k]<=x) and np.all(y<=right[k])
        idx.append(k)
    answer=[]
    for sg,ii in [(-1,np.nonzero(y<=mid)[0][::-1]),(1,np.nonzero(x>=mid)[0])]:
        E=hi('1.40e-7');Z=hi('7.5e-7');V=hi('.00000191');intF=intFt=cost=0
        for i in ii:
            j0,j1,j2,j3=(k[i] for k in idx)
            row=a[j0];v=clock[j1]
            h=hi(float(y[i]))-lo(float(x[i]));u=hi(v['u'][1]);k0=lo(v['q'][0]);k1=hi(v['q'][1])
            dqt=hi(v['qt'][1]) if sg==1 else hi(-v['qt'][0])
            mix=max(0,(u if sg==1 else hi(-v['u'][0]))+divu(dqt,2*(k1 if dqt<0 else k0)))
            m=hi(max(row[2:4]))+hi('5e-7');cap=E+hi('.00005')
            f,ft=charge(row,v,rows[j3][3:],term[j2],(x[i]<6.23 and y[i]>6.2157))
            force=up(up(hi('1.00001'),hi(row[14]))+hi('.00030'),f)+up(up(hi('1.000001'),hi(row[15])),ft)
            g=max(0,hi(row[12 if sg==1 else 13])+hi('.035')+mix)+up(u,up(cap,3*m+cap))
            E=up(E+up(h,force),eu(up(h,g)))
            assert E<cap
            W=hi(v['w'][1]);rs=lo(row[9])-hi('3e-8')
            da=lo(row[8])-hi('1e-7');ca=hi(row[20])+hi('1e-7')
            bd=divu(up(W,f),down(sl(rs),lo('.3859')))
            m0=su(max(0,k1))+divu(ca,da)
            omega=up(E,su(up(m0,m0)+divu(Q,down(da,da))))+bd
            Z+=up(up(hi('2.701'),h),omega)
            V+=up(h,up(W,up(su(Q+up(ca+E,ca+E)),Z)))
            intF+=up(h,f);intFt+=up(h,ft);cost+=up(h,force)
        answer.append(dict(leg=sg,integratedResidual=fp(intF),integratedAngularDerivative=fp(intFt),
                           integratedSpeedSource=fp(cost),speedAgainstOriginal=fp(E),
                           supportFrameAgainstOriginal=fp(Z),heightAgainstOriginal=fp(V),
                           coordinateGradientOverOriginalW=fp(up(hi('1.000000000004'),Z)),
                           EagainstR607=fp(E+hi('5e-7')),ZagainstR607=fp(Z+hi('3.5e-8'))))
    return answer
if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2))

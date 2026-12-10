"""Physical input change: centered low-tilt positive spindles carry anisotropic
true axis labels. Retain the actual spherical disk, signed normal aperture,
a fixed convex asymmetric backing, and one absolutely registered flat rim.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.stats import qmc
from spindle_low_p import disk,tilt,ring,directions

def evaluate(w,k=8):
    e,b,sc,R,bs,bl,H,dx,ang,off,psi,aw=w
    xmax=np.cos(e)*np.sin(sc)-np.sin(e)*abs(np.cos(sc))
    if xmax<=0 or b*np.pi<=np.arcsin(np.sin(e)/np.sin(sc))+.005:
        return dict(slack=-30,w=list(w),bad='longitude')
    N,Q={8:(4,16),16:(9,32),32:(20,64),48:(30,96)}[k]
    P,nn,M,rho=disk(e,b,sc,N,Q);rot=tilt(ang)
    P=P@rot.T+[dx,0,H];nn=nn@rot.T;M=M@rot.T+[dx,0,H]
    wr=R+bs*(1+np.pi/40);zr=wr-R
    floor=-bl*(1+np.pi/20)
    if wr+floor<off:return dict(w=list(w),slack=-30,bad='lower disk')
    # The axis itself meets the true open stationary lower planar disk.
    base=np.array([[0.,0.,floor]])
    best=0.;cfg=None
    for shift in [2,4]:
        ph=-np.pi*shift/4;co=np.cos(ph);si=np.sin(ph)
        O=np.array([[co,-si,0],[si,co,0],[0.,0.,1.]])
        for label,ids,sider,aw0 in [(0,[0,2,4,6],False,aw),(1,[0,2,4,6],False,.985),
                                     (2,list(range(8)),True,aw),(3,[0,2,4,6],True,aw)]:
            A=M[ids];B=np.roll(M,-shift,axis=0)[ids]@O.T
            if sider:
                A=np.r_[A,wr*ring,base];B=np.r_[B,wr*ring,base]
                W=np.r_[np.full(len(ids),aw0/len(ids)),np.full(8,.2*(1-aw0)/8),.8*(1-aw0)]
            else:
                A=np.r_[A,base];B=np.r_[B,base];W=np.r_[np.full(len(ids),aw0/len(ids)),1-aw0]
            A=A-W@A;B=B-W@B
            ss=W@np.sum(A*A+B*B,axis=1)-2*np.linalg.svd((A*W[:,None]).T@B,compute_uv=False).sum()
            lo=float(np.sqrt(max(ss,0.)))
            if lo>best:best=lo;cfg=[shift,label,aw0]
    gap=float(P[:,2].min()-zr);radius=min(rho,bs*1.05,bl*1.10-2*off)
    D=min(5*best,10*radius,5*gap)
    if D<=0:return dict(w=list(w),slack=-30,bad='gap')
    dirs=directions(k);xy=np.hypot(dirs[:,0],dirs[:,1]);z=dirs[:,2]
    fixed=np.where(z>=0,R*xy+bs+bs*np.pi/40*(xy+z),(wr-bl)*xy+bl+bl*np.pi/20*(-z)+off*xy)
    supports=np.maximum(fixed,np.max((P-D*nn/10)@dirs.T,axis=0)+D/10).reshape(k//2+1,k)
    width=float(np.max(supports+np.roll(supports[::-1],k//2,axis=1)))
    return dict(w=list(w),slack=float(D-max(2.5*R,2*wr,width)),D=float(D),width=width,
                curvatureRadius=float(rho),radius=float(radius),mark=best,config=cfg,gap=gap,p=float(np.cos(e)),poleZ=H-zr)
def main():
    sob=qmc.Sobol(12,scramble=True,seed=124511).random_base2(14)
    E=np.linspace(.63,1.01,6);B=np.linspace(.31,.67,7);SC=[0.,.045,-.07]
    pools=[[],[],[]];valid=0;positive=0
    for x in sob:
        e=E[min(int(x[0]*len(E)),len(E)-1)];b=B[min(int(x[1]*len(B)),len(B)-1)]
        sc=np.pi/2+SC[min(int(x[2]*3),2)];R=.98+.55*x[3]
        w=(e,b,sc,R,.325+.205*x[4],.34+.36*x[5],1.5+.98*x[6],-.28+.56*x[7],.36*x[8],.0015+.025*x[9],.2+2.6*x[10],.88+.113*x[11])
        s=evaluate(w);valid+=not s.get('bad',False) if 'bad' not in s else 0;positive+=s['slack']>0
        group=min(int(x[8]*3),2);pool=pools[group]
        if len(pool)<12 or s['slack']>pool[0]['slack']:pools[group]=sorted(pool+[s],key=lambda a:a['slack'])[-12:]
    finer=[sorted((evaluate(y['w'],16) for y in p),key=lambda y:-y['slack']) for p in pools]
    test=[]
    for g,rows in enumerate(finer):
        for row in rows[:2]:
            w=row['w'];upper=[1.55,.60,.75,2.63,.36,.12*(g+1),.026,2.8,.998]
            lower=[.94,.30,.32,1.46,-.36,0 if g==0 else .12*g,.001,.2,.85]
            z=minimize(lambda a:-evaluate(w[:3]+list(a),16)['slack'],w[3:],method='SLSQP',bounds=list(zip(lower,upper)),
                       options={'maxiter':42,'ftol':1e-7,'eps':1e-6})
            o=evaluate(w[:3]+list(z.x),32);o.update(nit=int(z.nit),status=int(z.status));test.append(o)
    final=[evaluate(max(test[2*j:2*j+2],key=lambda r:r['slack'])['w'],48) for j in range(3)]
    data=dict(count=len(sob),valid=int(valid),positive=int(positive),finerPass=sum(v['slack']>0 for p in finer for v in p),
              all36=finer,refined=test,final=final)
    print('LOW_TILT_STRONG_SPINDLE '+json.dumps({k:v for k,v in data.items() if k!='all36'}),flush=True)
    Path('full_low_tilt_strong_spindles.json').write_text(json.dumps(data))
if __name__=='__main__':main()
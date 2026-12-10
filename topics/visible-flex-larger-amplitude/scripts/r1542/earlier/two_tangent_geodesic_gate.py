"""Refine the same-material distance bound by launching real initial-surface
geodesics from both hard pieces. Inputs are the retained signed-disk trials.
"""
import json
import numpy as np
from five_mark_cylindrical_hardware import cap,collar,low,sw


def run_one(o,tau,Q=96):
    R,b,bl,de,psi=o[1:6];q=np.arange(Q)*2*np.pi/Q
    side,sn,w,zr=collar(R,b,1,12,Q)
    Y,Yn,cl,tip=low(w,de,psi,16,Q,bl)
    Y=Y[::9];Yn=Yn[::9]
    B=np.vstack((R*sw(q)+[0,0,zr],w*sw(q),Y,tip))
    nB=np.vstack((np.tile([0,0,1.],(Q,1)),sw(q),Yn,[0,0,-1.]))
    # q symmetrically places the known circular cuff and equator. All lower
    # points have their normal from the original actual fixed receiver data.
    worst=0.; witness=None
    for rr in (.35,.55,.75,.90,1.):
        X,N=cap(np.array([rr]),q,o)
        X,N=X[0],N[0]
        for j in range(0,Q,6):
            h=q-q[j]
            def rotate(M):
                return np.c_[np.cos(h)*M[:,0]+np.sin(h)*M[:,1],
                             -np.sin(h)*M[:,0]+np.cos(h)*M[:,1],M[:,2]]
            P=rotate(X);nP=rotate(N)
            D=P[:,None]-B;lenD=np.linalg.norm(D,axis=2);far=lenD.max(axis=0)
            # Test every near phase, retaining even when the initial chord is
            # above 2 tau but becomes short after a small geodesic extension.
            sh,bb=np.nonzero(lenD<2.7*tau)
            if not len(sh):continue
            dv=D[sh,bb];ld=lenD[sh,bb];u=dv/np.maximum(1e-20,ld)[:,None]
            a=nP[sh];bVec=nB[bb]
            v1=-(u-a*np.sum(a*u,axis=1)[:,None])
            v2=u-bVec*np.sum(bVec*u,axis=1)[:,None]
            s1=np.linalg.norm(v1,axis=1);s2=np.linalg.norm(v2,axis=1)
            for tm in (0.,.08,.16,.26,.40,.56,.72):
                t=tau*tm
                bound=np.linalg.norm(dv+t*(v1-v2),axis=1)+t*t*(s1*s1+s2*s2)/(2*tau)
                near=bound<2*tau
                if not np.any(near):continue
                k=np.flatnonzero(near)
                up=t*(s1[k]+s2[k])+2*tau*np.arcsin(bound[k]/(2*tau))
                far2=far[bb[k]]**2
                costs=(far2-up**2)/(far2+up**2)
                ii=int(np.argmax(costs));m=k[ii]
                if costs[ii]>worst:
                    worst=float(costs[ii]);witness=dict(r=rr,qIndex=j,atIndex=int(sh[m]),fixedIndex=int(bb[m]),farIndex=int(np.argmax(lenD[:,bb[m]])),s=t,Dinitial=ld[m],afterUpper=bound[m],far=far[bb[m]],intrinsicUpper=up[ii])
    return dict(operatorCost=worst,witness=witness)


def main():
    doc=json.load(open('five_cylinders_all.json'))
    tested=[]
    for label,batch in doc.items():
        rows=[r for r in batch['allFine'] if r['tag']=='pass']
        for i,r in enumerate(rows):
            tested.append(dict(label=label,rank=i,o=r['o'],**run_one(r['o'],.1*r['Dnecessary'])))
    json.dump(tested,open('five_cylinders_geodesic_gates.json','w'))
    print('FIVE_GEODESIC '+json.dumps(dict(n=len(tested),passing=sum(x['operatorCost']<=1e-6 for x in tested),
          groups={l:sum(x['label']==l and x['operatorCost']<=1e-6 for x in tested) for l in doc},
          maxCost=max([z['operatorCost'] for z in tested] or [0]),firstSurviving=[z['o'] for z in tested if z['operatorCost']<=1e-6][:4])),flush=True)


if __name__=='__main__':main()

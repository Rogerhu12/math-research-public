"""Directed inverse feet and the two signed weighted Euclidean motion witnesses on the complete physical endpoints."""
from pathlib import Path
import json
import numpy as np
from forward_bounds import I,Map,Spline,up,down,isum,stack,normlast,radius


def trig(a):
    pi=I(np.pi,up(np.pi));mid=(a.l+a.h)/2
    m=np.rint(mid/(np.pi/2)).astype(int);z=a-I(m)*pi/2
    if np.any(z.mag()>.80):raise ArithmeticError('trigonometric quadrant reduction')
    C=I(np.ones_like(z.l));S=I(np.zeros_like(z.l));term=C
    for k in range(1,26):
        term=term*z/k
        if k%2:S=S+(-term if k%4==3 else term)
        else:C=C+(-term if k%4==2 else term)
    tail=(I(term.mag())*I(z.mag())/26).h
    C=C.expand(tail);S=S.expand(tail)
    choose=lambda options:I(np.choose(m%4,[v.l for v in options]),np.choose(m%4,[v.h for v in options]))
    return choose([S,C,-S,-C]),choose([C,-S,-C,S])


def shear(points,controls):
    pi=I(np.pi,up(np.pi));q=I(points)
    freqs=[(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)];low=[]
    for d in range(2):
        c=I(controls[d]);v=c[0];der=I(0.)
        for j,k in enumerate(freqs):
            w=I(down(np.sqrt(k[0]**2+k[1]**2)),up(np.sqrt(k[0]**2+k[1]**2)))
            a=2*pi*(q[:,0]*k[0]+q[:,1]*k[1]);s,co=trig(a)
            v=v+(s*c[1+2*j]+co*c[2+2*j])/(2*pi*w)
            der=der+(I(c[1+2*j].mag())+I(c[2+2*j].mag()))*abs(k[d])/w
        low.append(float((I(1)-der).l));q=stack([q[:,j]+v if j==d else q[:,j] for j in range(2)])
    if min(low)<=0:raise ArithmeticError('material shear has an unresolved determinant factor')
    return q,low


def inverse_points(obj,target,chart_lower):
    disp=obj.disp
    D=[Spline(disp.first[i],(4,5) if i==0 else (5,4)) for i in range(2)]
    goal=.5*(target.l+target.h);x=goal-.5*(obj.shift.l+obj.shift.h)
    for it in range(18):
        s=disp.at(I(x))
        res=x+.5*(s.l+s.h)+obj.shift.l-goal
        if np.max(abs(res))<2e-13:break
        J=np.stack([.5*(v.l+v.h) for v in (D[0].at(I(x)),D[1].at(I(x)))],axis=2)+np.eye(2)
        x-=np.linalg.solve(J,res[...,None])[...,0]
    residual=I(x)+disp.at(I(x))+obj.shift-target
    Jbound=isum(I(obj.qfirst[i,j]).sq() for i in range(2) for j in range(2))
    Linv=I(up(np.sqrt(Jbound.h)))/chart_lower
    dx=Linv*I(normlast(residual).h)
    feet=I(x).expand(dx[:,None])
    return obj.at(feet),float(np.max(dx.h)),float(Linv.h)


def upper_eigen(M):
    mid=(M.l+M.h)/2;mid=.5*(mid+mid.T)
    nom=float(np.linalg.eigvalsh(mid)[-1])
    for extra in (1e-11,1e-10,1e-9,1e-8,1e-7,1e-6,.0001):
        v=float(up(nom+extra));A=I(np.eye(4)*v)-M
        L=[[I(0.) for _ in range(4)] for _ in range(4)]
        positive=True
        for i in range(4):
            L[i][i]=I(1.)
            piv=A[i,i]
            for k in range(i):piv=piv-L[i][k].sq()*p[k]
            if piv.l<=0:positive=False;break
            if i==0:p=[piv]
            else:p.append(piv)
            for j in range(i+1,4):
                tmp=A[j,i]
                for k in range(i):tmp=tmp-L[i][k]*L[j][k]*p[k]
                L[j][i]=tmp/piv
        if positive:return v
    raise ArithmeticError('quaternion maximum has no directed positive-definite majorant')


def signed_lower(X,Y,w,orientation):
    w=I(w)
    if np.min(w.l)<0:raise ArithmeticError('negative witness mass')
    w=w/isum(w[i] for i in range(len(w.l)))
    # Reflection of one physical cloud identifies both determinant components with rotations.
    Y=Y*I(np.array([1.,1.,float(orientation)]))
    X=X-isum(w[i]*X[i] for i in range(len(w.l)))
    Y=Y-isum(w[i]*Y[i] for i in range(len(w.l)))
    c=[[isum(w[i]*X[i,a]*Y[i,b] for i in range(len(w.l))) for b in range(3)] for a in range(3)]
    t=isum(c[i][i] for i in range(3));v=[c[1][2]-c[2][1],c[2][0]-c[0][2],c[0][1]-c[1][0]]
    S=[[t,*v]]
    for i in range(3):S.append([v[i],*[c[i][j]+c[j][i]-(t if i==j else I(0.)) for j in range(3)]])
    K=stack([stack(r) for r in S],axis=0);m=upper_eigen(K)
    E=isum(w[i]*isum(X[i,d].sq()+Y[i,d].sq() for d in range(3)) for i in range(len(w.l)))
    a=E-2*I(m)
    if a.l<=0:raise ArithmeticError('signed marked motion bound is empty')
    return float(down(np.sqrt(a.l))),m


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    geometry=json.loads((p/'entire-corrected-torus-forward-chart-diameter-and-unmarked-image-motion.json').read_text())
    desc=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    tags=np.array(desc['material_sites']);d=np.load(p/'actual-continuous-canonical-torus-world-increment.npz')
    control=d['material'][[0,-1]].reshape(2,2,13)/16
    X=[];data=[]
    for i in (0,1):
        m=Map(dict(np.load(p/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{i}.npz')))
        target,positive=shear(tags,control[i])
        Y,err,lip=inverse_points(m,target,geometry['raw_global_charts'][i]['minimum_lower'])
        X.append(Y);data.append(dict(time=i,positive_shear_factor=positive,maximum_material_inverse_error=err,
                                   global_raw_inverse_Lipschitz=lip,maximum_world_position_radius=float(np.max((Y.h-Y.l)/2))))
    bounds=[]
    for w in desc['measures']:
        ids=np.array(w['labels'],int);sign=int(w['sign'])
        val,eig=signed_lower(X[0][ids],X[1][ids],w['weights'],sign)
        bounds.append(dict(sign=sign,labels=len(ids),weighted_midpoint_rms_lower=val,
                      ratio_to_true_initial_diameter_lower=float((I(val)/geometry['initial_diameter_upper']).l),
                      quaternion_eigen_upper=eig))
    if {r['sign'] for r in bounds}!={-1,1} or min(r['ratio_to_true_initial_diameter_lower'] for r in bounds)<=.30:
        raise ArithmeticError(('the two true rigid-motion components do not both have the required margin',bounds))
    result=dict(material_labels=len(tags),true_initial_diameter_upper=geometry['initial_diameter_upper'],
                physical_image_motion_lower=geometry['unmarked_Hausdorff_motion_lower'],true_material_foot_bounds=data,signs=bounds)
    (out/'rigorous-full-rigid-group-marked-amplitude-on-the-actual-corrected-torus-endpoints.json').write_text(json.dumps(result))
    print('directed two material motion bounds and unmarked image motion at the same actual terminal phase',result,flush=True)


if __name__=='__main__':main()

"""Advance a genuinely different mixed-sign cap interior from the same analytic parabolic mouth."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.integrate import solve_ivp
from r940_change_the_complete_one_seat_cap_mouth_to_a_constant_geodesic_curvature_analytic_curve_with_zero_total_torsion import jets,unit,geometry,normal

def dot(x,y):
    return np.einsum('ij,ij->i',x,y)
def D(a,h):
    return (np.roll(a,-3,0)-np.roll(a,3,0)-9*(np.roll(a,-2,0)-np.roll(a,2,0))+45*(np.roll(a,-1,0)-np.roll(a,1,0)))/(60*h)
def FD(a):
    n=len(a);j=np.fft.fftfreq(n)*n
    return np.fft.ifft(1j*j.reshape((n,)+(1,)*(a.ndim-1))*np.fft.fft(a,axis=0),axis=0).real
def initial(q,n):
    c=q['base']+float(q['approximate_lambda'])*q['control'];f=jets(c,n,3);X,d,d2,d3=f
    sp,T,B,U,kap,tau=geometry(*f);kg=float(q['geodesic_curvature']);b=kg/kap;a=np.sqrt(1-b*b)
    N=-a[:,None]*U+b[:,None]*B;V=np.cross(N,T);cp=np.cross(d,d2);cpd=np.cross(d,d3)
    k=kap*a;lk=dot(cp,cpd)/dot(cp,cp)-3*dot(d,d2)/dot(d,d)
    m=-tau/sp-b*lk/(sp*a)
    return np.column_stack([k,m,X,T,V,N]),sp,kg
def price(z,sp,J,j,K,r):
    k,m=z[:,:2].T;X,T,V,N=np.split(z[:,2:],4,axis=1)
    U=FD(X);UU=FD(U);UV=FD(V);normal=unit(np.cross(U,V))
    g=dot(U,U);b=dot(U,V);cc=dot(V,V);gg=g*cc-b*b
    t11=-dot(UU,normal);t12=-dot(UV,normal);t22=(K+m*m)/k*dot(N,normal)
    tr=(t11*cc+t22*g-2*t12*b)/gg;det=(t11*t22-t12*t12)/gg
    kap=.5*(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*det)))
    err0=g/(J*sp)**2-1;err1=b/(J*sp);err2=cc-1
    C=sp.mean()*J;cp=sp.mean()*j;omega=C*(k[:,None]*V-m[:,None]*T)-cp*N
    tau=C*T-np.cross(omega,X);six=np.column_stack([omega,tau])/C
    mat=(np.pi/len(z))*(six.T@FD(six)-FD(six).T@six);S=.5*np.trace(mat[:3,3:]);A=-mat[3,4]
    yy=(X-r*N)*np.array([1,1,.025]);support=dot(yy,N)
    W=np.array([-mat[1,2],mat[0,2],-mat[0,1]])
    foot=X[np.argmin(X[:,2])];at=1.474
    translated=A-at*S+foot@(at*W+mat[2,3:]-np.array([0,0,S]))
    return dict(lowest_foot_room=float(-translated),lowest_foot=foot.tolist(),S=float(S),A=float(A),height=float(A/S) if S>0 else 1e5,area_room=float(1.474*S-A),
                rim_diameter=float(2*np.linalg.norm(X,axis=1).max()),focal=float(r*kap.max()),flow=float(support.min()),
                gram=float(np.max(.5*(abs(err0+err2)+np.hypot(err0-err2,2*err1)))),
                derivative=float(np.max(np.linalg.norm(U-J*sp[:,None]*T,axis=1))),kmin=float(k.min()),
                vertical=float(X[:,2].max()),angular_speed=float(np.max(abs(m)/k)))
def advance(q,n,L,d,cfg):
    z,sp,kg=initial(q,n);du=2*np.pi/n;r=cfg['r'];b=cfg['positive_width'];a=cfg['initial_K_slope']
    def curvature(s):
        if s<=b:return a*s*(1-s/b)**4
        x=min(1,max(0,(s-b)/L));start=(1-(1-min(x/.15,1.))**3)**2;end=1-(max(0,x-.88)/.12)**2
        return -d*d*start*max(0,end)
    cuts=[b,b+.15*L,b+.88*L,b+L];Jsol=[];iv=[1.,-kg];st=0.
    for en in cuts:
        sol=solve_ivp(lambda u,j:[j[1],-curvature(u)*j[0]],[st,en],iv,dense_output=True,rtol=3e-12,atol=1e-14,method='DOP853')
        Jsol.append(sol.sol);iv=sol.y[:,-1];st=en
    first=price(z,sp,1,-kg,0,r);peak=dict(focal=first['focal'],rim_diameter=first['rim_diameter'],gram=first['gram'])
    low=first['flow'];s=0.;count=0;last=first
    for end,sol in zip(cuts,Jsol):
        def rhs(s,Z):
            J,j=sol(s);K=curvature(s);k,m=Z[:,:2].T;T,V,N=np.split(Z[:,5:],3,axis=1);nn=(K+m*m)/k
            derivatives=D(np.column_stack([m,nn]),du)/(J*sp[:,None])
            return np.column_stack([derivatives[:,0]+j/J*(nn-k),derivatives[:,1]-2*j/J*m,V,-m[:,None]*N,-nn[:,None]*N,m[:,None]*T+nn[:,None]*V])
        while s<end-1e-14:
            k,m=z[:,:2].T
            if k.min()<.012 or np.max(abs(z))>50 or not np.isfinite(z).all():
                return dict(n=n,L=L,d=d,complete=False,reached=s,peak=peak),None
            J,j=sol(s);K=curvature(s);speed=np.max((abs(m)+np.sqrt(max(abs(K),.005)))/(J*sp*k))
            h=min(end-s,.48*du/max(speed,.1),.0016, b/12 if end==b else .005)
            aa=rhs(s,z);bb=rhs(s+h/2,z+h*aa/2);cc=rhs(s+h/2,z+h*bb/2);dd=rhs(s+h,z+h*cc)
            z+=h*(aa+2*bb+2*cc+dd)/6;s+=h;count+=1
            if count%12==0 or s>=end-1e-14:
                JJ,jj=sol(s);last=price(z,sp,JJ,jj,curvature(s),r)
                for key in peak:peak[key]=max(peak[key],last[key])
                low=min(low,last['flow'])
    rec=dict(n=n,L=L,d=d,complete=True,steps=count,initial=first,end=last,peak=peak,minimum_flow=low)
    return rec,dict(z=z,sp=sp,J=iv[0],Jp=iv[1],L=L,d=d)
def score(q):
    if not q['complete']:return 1e7
    p=q['peak'];e=q['end']
    return max(0,-e['lowest_foot_room'])+max(0,.02-e['S'])+16*max(0,p['focal']-.99)+15*max(0,p['rim_diameter']-2.941)+20*max(0,-q['minimum_flow'])+10*p['gram']
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    q=np.load(f);rows=[];pairs=[(L,d) for L in cfg['negative_lengths'] for d in cfg['negative_scales']]
    for n in cfg['thresholds']:
        rr=[];pool=[]
        for L,d in pairs:
            row,z=advance(q,n,L,d,cfg);rows.append(row);rr.append(row)
            if z is not None:pool.append((score(row),z))
        if not pool:break
        ids=sorted([x for x in rr if x['complete']],key=score)[:4];pairs=[(v['L'],v['d']) for v in ids]
        if n==cfg['thresholds'][-1]:
            z=min(pool,key=lambda x:x[0])[1];ff=out/'true-second-saddle-and-the-next-parabolic-mouth.npz';np.savez_compressed(ff,**z)
            mem=hashlib.sha256(ff.read_bytes()).hexdigest()
        else:mem=None
    ans=dict(rows=rows,member=mem if 'mem' in locals() else None);(out/'every-new-physical-saddle-and-its-height-budget.json').write_text(json.dumps(ans))
    print(json.dumps(dict(count=len(rows),finest=sorted(rr,key=score)[:4],member=ans['member'])),flush=True)
if __name__=='__main__':main()

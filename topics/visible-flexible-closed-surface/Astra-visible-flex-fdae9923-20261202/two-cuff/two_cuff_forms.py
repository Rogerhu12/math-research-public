"""True free radial Gram, signed Gauss, incompatibility, and focal-radius rows."""
import numpy as np

def terms(model,x,jac=False,kcap=2.6,weights=(.09,4.,1.),moments=None,oriented=None):
    X,v,w,vv,vw,ww=model.fields(x)
    dot=lambda a,b:np.sum(a*b,axis=2)
    avg=lambda a:a.mean(1,keepdims=True)
    lift=lambda a:a[...,None]
    raw=np.cross(v,w);det=dot(raw,raw);area=np.sqrt(det);n=raw/area[:,:,None]
    E,F,G=dot(v,v),dot(v,w),dot(w,w)
    A,B,C=[dot(n,a) for a in (vv,vw,ww)]
    K=(A*C-B*B)/det
    e,g,ep,gp,gpp=[avg(a) for a in (E,G,2*dot(v,vv),2*dot(w,vw),2*(dot(vw,vw)-dot(ww,vv)))]
    if moments is not None:e,g,ep,gp,gpp=moments[0]
    kg0=-gpp/(2*e*g);kg1=gp*gp/(4*e*g*g);kg2=ep*gp/(4*e*e*g);kg=kg0+kg1+kg2
    SA=E/e-1;SB=F/np.sqrt(e*g);SC=G/g-1
    L00=1/np.sqrt(E);L10=-F/np.sqrt(E*det);L11=np.sqrt(E/det)
    mat=np.empty(E.shape+(2,2))
    mat[:,:,0,0]=L00*L00*A
    mat[:,:,0,1]=mat[:,:,1,0]=L00*(L10*A+L11*B)
    mat[:,:,1,1]=L10*L10*A+2*L10*L11*B+L11*L11*C
    kappa,vec=np.linalg.eigh(mat)
    debt=np.maximum(0,np.minimum(kg,-K))
    vals=[SA,np.sqrt(2)*SB,SC,weights[0]*(K-kg),weights[1]*debt,
          weights[2]*np.maximum(0,abs(kappa[:,:,0])/kcap-1),weights[2]*np.maximum(0,abs(kappa[:,:,1])/kcap-1)]
    if oriented is not None:
        sig,multiplier=oriented
        for i in range(2):vals.append(multiplier*np.maximum(0,np.minimum(kg,-sig*kappa[:,:,i])))
    r=np.stack(vals,axis=2).ravel()
    spectral=np.abs(SA+SC)/2+np.hypot((SA-SC)/2,SB)
    bad=((A.min(1)<-.0001)&(A.max(1)>.0001))|((C.min(1)<-.0001)&(C.max(1)>.0001))|(A.max(1)*C.max(1)<-.00001)
    summary=(spectral.max(),abs(K-kg).max(),debt.max(),(kg[:,0]>.0001).sum(),((kg[:,0]>.0001)&bad).sum(),abs(kappa).max(),2*np.linalg.norm(X,axis=-1).max())
    if oriented is not None:
        summary+=(float(max(np.max(vals[-2]),np.max(vals[-1]))/multiplier),)
    if not jac:return r,np.array(summary)
    _,dv,dw,dvv,dvw,dww=model.J
    de0=2*dot(lift(v),dv); dg0=2*dot(lift(w),dw)
    dF=dot(lift(v),dw)+dot(lift(w),dv)
    de=avg(de0);dg=avg(dg0)
    dep=2*avg(dot(lift(v),dvv)+dot(lift(vv),dv))
    dgp=2*avg(dot(lift(w),dvw)+dot(lift(vw),dw))
    dgpp=2*avg(2*dot(lift(vw),dvw)-dot(lift(ww),dvv)-dot(lift(vv),dww))
    if moments is not None:de,dg,dep,dgp,dgpp=moments[1]
    darea=np.cross(dv,lift(w),axisa=2,axisb=2,axisc=2)+np.cross(lift(v),dw,axisa=2,axisb=2,axisc=2)
    nd=dot(lift(n),darea);dn=(darea-lift(n)*nd[:,:,None,:])/area[:,:,None,None]
    da,db,dc=[dot(dn,lift(a))+dot(lift(n),d) for a,d in zip((vv,vw,ww),(dvv,dvw,dww))]
    dK=(lift(C)*da+lift(A)*dc-2*lift(B)*db)/lift(det)-lift(2*K/area)*nd
    dkg=-dgpp/lift(2*e*g)+lift(gp/(2*e*g*g))*dgp+lift(gp/(4*e*e*g))*dep+lift(ep/(4*e*e*g))*dgp
    dkg-=lift(kg0+kg1+2*kg2)*de/lift(e)+lift(kg0+2*kg1+kg2)*dg/lift(g)
    dsa=de0/lift(e)-lift(E/e**2)*de
    dsb=dF/lift(np.sqrt(e*g))-.5*lift(SB)*(de/lift(e)+dg/lift(g))
    dsc=dg0/lift(g)-lift(G/g**2)*dg
    ddeb=lift((kg>0)&(K<0))*np.where(lift(kg< -K),dkg,-dK)
    rows=[dsa,np.sqrt(2)*dsb,dsc,weights[0]*(dK-dkg),weights[1]*ddeb]
    shape_der=[]
    for i in range(2):
        lam=lift(kappa[:,:,i])
        s=lift(L00*vec[:,:,0,i]+L10*vec[:,:,1,i]);t=lift(L11*vec[:,:,1,i])
        deriv=s*s*(da-lam*de0)+2*s*t*(db-lam*dF)+t*t*(dc-lam*dg0)
        shape_der.append(deriv)
        rows.append(weights[2]*deriv*np.sign(lam)*(abs(lam)>kcap)/kcap)
    if oriented is not None:
        for i,deriv in enumerate(shape_der):
            wrong=-sig*kappa[:,:,i]
            active=lift((kg>0)&(wrong>0))
            rows.append(multiplier*active*np.where(lift(kg<wrong),dkg,-lift(sig)*deriv))
    return r,np.stack(rows,axis=2).reshape(-1,len(x)),np.array(summary)

if __name__=='__main__':
    from two_cuff_physical import Shell
    rng=np.random.default_rng(127)
    model=Shell(5,3,(np.arange(12)+.37)/12,(np.arange(23)+.19)*np.pi/23)
    x=.001*rng.normal(size=len(model.keys));d=rng.normal(size=len(x));d/=np.linalg.norm(d)
    _,J,obs=terms(model,x,True)
    fd=(terms(model,x+1e-7*d)[0]-terms(model,x-1e-7*d)[0])/(2e-7)
    q=J@d
    print('rows and columns',J.shape,'relative JVP',np.linalg.norm(q-fd)/np.linalg.norm(fd),'summary',obs.tolist())

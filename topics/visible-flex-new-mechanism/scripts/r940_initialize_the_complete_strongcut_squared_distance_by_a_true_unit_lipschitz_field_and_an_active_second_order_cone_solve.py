"""Use a true unit-gradient slack variable on the complete material charts.

The unknown psi=sqrt(2f-rho^2) has |dpsi|<=1 exactly when the desired
radial support has magnitude at least rho. Actual original hard traces,
both cap charts and all recorded interface samples enter the exchange.
"""
from pathlib import Path
import sys,json
import numpy as np
import cvxpy as cp
import squared as p
from squared import cap,dot
RHO=.955
original_product=p.scalar_product
core_chunk=p.Chunk

def psi_product(J):
    u=original_product(J);v=np.sqrt(2*u[:,0]-RHO**2);d=u[:,1:3]/v[:,None]
    return np.column_stack((v,d,(u[:,3:]-d[:,[0,0,1]]*d[:,[0,1,1]])/v[:,None]))
p.scalar_product=psi_product

def cutoff(x,l,h):
    z=np.clip((x-l)/(h-l),0,1);d=h-l
    return 1-z**3*(10-15*z+6*z*z),-30*z*z*(1-z)**2/d,-60*z*(1-z)*(1-2*z)/d**2
def encode(J,N,y,s,ret,hard):
    V=psi_product(J);W=np.zeros_like(V);W[:,0]=1
    # Carry the actual boundary radius along the entire return and onto the
    # cap. A broad cutoff in physical height dies before the regular pole.
    s=getattr(hard,'angular_input',None) if s is None else s
    if s is not None:
        u=hard.func[0](s);us=hard.func[0](s,nu=1);uss=hard.func[0](s,nu=2)
        h,h1,h2=cutoff(J[:,0,1],1.52,4.2)
        y1=J[:,1,1];y2=J[:,2,1];hs=h1*y2;hy=h1*y1
        V[:,0]+=h*u;V[:,1]+=hy*u;V[:,2]+=hs*u+h*us
        V[:,3]+=(h2*y1*y1+h1*J[:,3,1])*u
        V[:,4]+=(h2*y1*y2+h1*J[:,4,1])*u+hy*us
        V[:,5]+=(h2*y2*y2+h1*J[:,5,1])*u+2*hs*us+h*uss
    elif J[:,0,1].min()<4.2:
        raise ValueError('active cap radius trace needs its original material label')
    if ret:
        w,wp,wpp=cutoff(y,.30,.73);W[:,0]=1-w;W[:,1]=-wp;W[:,3]=-wpp
        # Only the remaining two transverse traces fade close to the lower edge.
        x=y-.30;ch,cp_,cpp=cutoff(y,.33,.78)
        for i in (1,2):
            poly=x if i==1 else x*x/2
            pp=1+0*x if i==1 else x;ppp=0*x if i==1 else 1+0*x
            b=ch*poly;by=cp_*poly+ch*pp;byy=cpp*poly+2*cp_*pp+ch*ppp
            d=hard.func[i](s);ds=hard.func[i](s,nu=1);dss=hard.func[i](s,nu=2)
            V+=np.column_stack((b*d,by*d,b*ds,byy*d,by*ds,b*dss))
    E,b,F=p.covariant(J,N,V);_,_,g=p.covariant(J,N,W)
    return np.concatenate((J[:,0],E.reshape(-1,6),N,b,F,g),axis=1)
p.encode=encode

def physical_data(ref,t):
    y,s,j=p.as_radial_rings(t);ref.y=y;ref.s=s;ref.raw=j;ref.hard=p.Hard(t,j[0]);tables=[];tags=[];masks=[]
    def add(table,tag,mask):
        tables.append(table);tags.extend([tag]*len(table));masks.extend(mask.ravel())
    i,u=np.indices(j.shape[:2]);raw=j.reshape(-1,6,3)
    add(encode(raw,p.unpack(raw),y[i].ravel(),s[u].ravel(),True,ref.hard),0,(i%5==0)&(u%4==0))
    for k,name in enumerate(('rectangular','actual-transitions','pole'),1):
        a=np.load('cap/cut-cap-0-'+name+'.npz');j=a['jets'];sh=j.shape[:-2];raw=j.reshape(-1,6,3)
        if k==1:
            ref.alpha=a['alpha'];ref.caps=a['s'];ref.capjet=j;i,u=np.indices(sh)
            labels=ref.caps[u].ravel();mask=(i%4==0)&(u%3==0)
        elif k==2:labels=a['s'].ravel();mask=np.arange(len(raw))%6==0
        else:labels=None;i,u=np.indices(sh);mask=(i%3==0)&(u%3==0)
        add(encode(raw,a['N'].reshape(-1,3),None,labels,False,ref.hard),k,mask)
    ref.table=np.concatenate(tables);ref.labels=np.asarray(tags);ref.mask=np.array(masks)
old_rows=p.rows_precompute
def rows(J,N,r,s,ret,model):
    model.ref.hard.angular_input=s.ravel()
    try:return old_rows(J,N,r,s,ret,model)
    finally:model.ref.hard.angular_input=None
p.rows_precompute=rows

class PsiChunk(core_chunk):
    def raw(self,c):return self.IC.T+self.ops@c
    def solve(self,c,jac=False):
        psi,x,y,xx,xy,yy=self.raw(c)
        f=(RHO**2+psi**2)/2;dp=psi*x;dq=psi*y
        H11=psi*xx+x*x-1;H12=psi*xy+x*y;H22=psi*yy+y*y-1
        w2=RHO**2+psi**2*(1-x*x-y*y)
        if min(w2)<RHO**2-1.e-9 or min(psi)<.01:raise ValueError(('working support',float(min(w2)),float(min(psi))))
        w=np.sqrt(w2);r=np.sqrt(2*f);a=H11/w;b=H12/w;d=H22/w
        det=a*d-b*b;defect=det-self.K;weighted=(r/w)*defect
        mean=(a+d)/2;gap=np.hypot((a-d)/2,b);eig=np.column_stack((mean-gap,mean+gap))
        excess=np.sign(eig)*np.maximum(abs(eig)-1.047,0.)
        residual=np.concatenate((weighted,.30*excess[:,0],.30*excess[:,1]))
        V=self.E[:,0]*dp[:,None]+self.E[:,1]*dq[:,None]+self.N*w[:,None]
        if not jac:return residual,dict(f=f,w=w,V=V,h=np.column_stack((a,b,d)),curv=eig,gauss=defect,weight=weighted)
        O,X,Y,U,S,T=self.ops
        dw=(psi*(1-x*x-y*y)/w)[:,None]*O-(psi**2/w)[:,None]*(x[:,None]*X+y[:,None]*Y)
        h11=(xx[:,None]*O+psi[:,None]*U+2*x[:,None]*X-a[:,None]*dw)/w[:,None]
        h12=(xy[:,None]*O+psi[:,None]*S+x[:,None]*Y+y[:,None]*X-b[:,None]*dw)/w[:,None]
        h22=(yy[:,None]*O+psi[:,None]*T+2*y[:,None]*Y-d[:,None]*dw)/w[:,None]
        dg=d[:,None]*h11+a[:,None]*h22-2*b[:,None]*h12
        row=(r/w)[:,None]*dg+defect[:,None]*((psi/(r*w))[:,None]*O-(r/w**2)[:,None]*dw)
        avg=(h11+h22)/2;dd=(((a-d)/2)[:,None]*(h11-h22)/2+b[:,None]*h12)/np.maximum(gap,1.e-13)[:,None]
        return residual,np.concatenate((row,.30*(avg-dd)*(excess[:,0]!=0)[:,None],.30*(avg+dd)*(excess[:,1]!=0)[:,None]))
p.Chunk=PsiChunk

def support_price(fit,c):
    active=[];maxv=-100.;minq=100.;raw=[];wmin=1.e20;point=None
    for ids,ch in fit.held:
        v,x,y,*_=ch.raw(c);grad=np.hypot(x,y)
        score=np.maximum(grad-.99997,.03-v);wmin=min(wmin,float(np.min(RHO**2+v*v*(1-grad**2))))
        minq=min(minq,float(np.min(v)))
        for k in np.unique(fit.ref.labels[ids]):
            loc=np.where(fit.ref.labels[ids]==k)[0]
            bins=np.digitize(ch.x[loc,1],[.34,.6,.88,.97,1.17,1.34,1.9,2.8,3.6,4.4])*12
            bins+=np.floor(((np.arctan2(ch.x[loc,2],ch.x[loc,0])+np.pi)/(2*np.pi)) * 11.999999).astype(int)
            for q in np.unique(bins):
                sel=loc[bins==q];j=sel[np.argmax(score[sel])]
                if score[j]>-2.e-4:active.append((float(score[j]),int(ids[j])))
        j=int(np.argmax(score))
        if score[j]>maxv:maxv=float(score[j]);point=ch.x[j].tolist()+[int(fit.ref.labels[ids[j]])]
    return dict(max_violation=maxv,min_psi=minq,min_support_square=wmin,worst_world_and_part=point),active
def feasible(fit):
    m=len(fit.coef);c=fit.coef.copy();working=set();history=[]
    for iteration in range(16):
        row,items=support_price(fit,c);history.append(row)
        print('CONCAVE_SUPPORT_EXCHANGE',iteration,json.dumps(row),flush=True)
        if row['max_violation']<=0:fit.coef=c;return True,history
        for v,i in sorted(items,reverse=True)[:360]:working.add(i)
        ids=np.array(sorted(working),dtype=int)
        model=PsiChunk(fit.ref.table[ids],fit.centers,fit.scales);O,X,Y=model.ops[:3]
        seed,x0,y0=model.IC[:,:3].T;z=cp.Variable(m);slack=cp.Variable(nonneg=True)
        cones=cp.SOC(np.ones(len(ids))*(.99994+slack),cp.vstack((x0+X@z,y0+Y@z)),axis=0)
        formulation=cp.Problem(cp.Minimize(slack+2.e-7*cp.sum_squares(z)+1.e-7*cp.sum_squares(z-c)),
                               [cones,seed+O@z>=.0301-slack])
        formulation.solve(solver=cp.CLARABEL,max_iter=180,tol_gap_abs=2.e-9,tol_feas=2.e-9)
        if z.value is None:row.update(status=str(formulation.status));break
        c=np.asarray(z.value);row.update(status=str(formulation.status),active=len(ids),solver_slack=float(slack.value),coeff_norm=float(np.linalg.norm(c)))
        np.savez_compressed('out/psi-exchange-'+str(iteration)+'.npz',c=c,active=ids,centers=fit.centers,scales=fit.scales)
        if iteration>=3 and slack.value>1.e-4 and len(items) and all(i in working for v,i in sorted(items,reverse=True)[:360]) and len(history)>3 and abs(history[-2]['max_violation']-row['max_violation'])<2.e-7:break
    fit.coef=c;return False,history
def main(t):
    from types import SimpleNamespace
    d=Path('out');d.mkdir(exist_ok=True);ref=SimpleNamespace();physical_data(ref,t);m=p.Fit(ref,130)
    ok,hist=feasible(m);report=dict(phase=t,finite_sites=len(ref.table),feasible=ok,exchange=hist)
    (d/'psi-report.json').write_text(json.dumps(report,indent=2))
    if not ok:return
    report['initial']=m.check(m.coef);report['fit']=m.optimize();report['final']=m.check(m.coef)
    print('PHYSICAL_PSI_DARBOUX',json.dumps(dict(initial=report['initial'],final=report['final'])),flush=True)
    (d/'psi-report.json').write_text(json.dumps(report,indent=2))
    for o in (1,2):
        a=p.develop(m,t,'developed-admissible-psi-'+str(o),o);report['world'+str(o)]=a
        (d/'psi-report.json').write_text(json.dumps(report,indent=2))
        print('ADMISSIBLE_PSI_WORLD',json.dumps(dict(phase=t,layout=o,world=a)),flush=True)
if __name__=='__main__':main(float(sys.argv[1]))

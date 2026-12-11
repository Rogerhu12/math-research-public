"""Change the spatial turning of whole closed Hu latitudes while retaining their complete speed."""
from pathlib import Path
import sys,json,importlib.util
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack

def module(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def arc_pressure(M,A,r,phi,c,der=False,fixed=None,identify=False):
    ans=A.W.ring(r,c,der);z,B=ans if der else (ans,None)
    (s,l,dr),H,Wo=A.data(r,phi);_,_,sr,_,su,*_=A.W.ring_base(r)
    h=Wo-dr;T=z[2]/s[:,None];Tu=(z[5]-su[:,None]*T)/s[:,None]
    k=np.linalg.norm(Tu,axis=1);n=len(s);dx=2*np.pi/n
    i=np.arange(n)[:,None];j=i+np.arange(1,n+1)[None,:]
    def primitive(x):
        q=.5*dx*(np.roll(x,-1,axis=0)+x);return np.concatenate((np.zeros_like(x[:1]),np.cumsum(np.concatenate((q,q)),axis=0)))
    srP=primitive(sr);KP=primitive(np.sqrt(H)*k);L=KP[j]-KP[i]
    Q=abs(h[j%n]-h[i]-srP[j]+srP[i]);C=np.sqrt(H)[i]+np.sqrt(H)[j%n]
    x=2*(Q+C)/(L+np.sqrt(L*L+4*C*(Q+C)));error=np.maximum(0.,x*x-1)
    if identify:return np.unravel_index(np.argmax(error),error.shape)
    if not der:return float(error.max()) if fixed is None else float(x[fixed]**2-1)
    bu=(B[5]-su[:,None,None]*B[2]/s[:,None,None])/s[:,None,None]
    dK=np.einsum('ni,nij->nj',Tu,bu)/np.maximum(k[:,None],1e-13);G=primitive(np.sqrt(H)[:,None]*dK)
    rows=[]
    indexes=np.argsort(-error,axis=None)[:6] if fixed is None else [np.ravel_multi_index(fixed,error.shape)]
    for k0 in indexes:
        p,q=np.unravel_index(k0,error.shape);u=int(j[p,q])
        dxL=-x[p,q]/(C[p,q]+L[p,q]/(2*x[p,q]))
        rows.append((error[p,q],dxL*(G[u]-G[p]) if fixed is not None or error[p,q]>0 else np.zeros(len(c))))
    return rows

def main(args):
    Fsrc,Psrc,Csrc,Bsrc,Dsrc,Msrc,Chsrc,Medsrc,initial,physical,radial,out=map(Path,args)
    F,P,C,B,D,M,Ch,Med=[module(f,n) for f,n in zip((Fsrc,Psrc,Csrc,Bsrc,Dsrc,Msrc,Chsrc,Medsrc),'FPCBDMAC')]
    cl=next(initial.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    cz=json.loads(cl.read_text());coef=np.load(cl.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(cz['records'])))['coefficient']
    parent=next(physical.rglob('whole-hu-sphere-with-one-frozen-initial-form-and-changing-physical-caps.json'))
    cc=json.loads(parent.read_text());steps=len(cc['changed_knots'])
    if steps!=16:raise ValueError(('incomplete physical time movie',steps))
    prev=np.load(parent.parent/('time-varying-hu-disk-tangent-fields-%02d.npz'%steps))
    audit=json.loads((parent.parent/'independent-time-grid-of-the-nonplanar-tangent-hu-movie.json').read_text())
    prevt=prev['times'];data=prev['coef'];phase=np.asarray(cc['phases'])
    rad=D.reference(F,P,C,B,radial);world=Ch.instrument(F)
    def model(n):
        w=Med.Circles(world,F,rad,coef,n)
        w.tags=[(k,t,p,j) for k in range(1,8) for t in range(3) for p in range(2) for j in range(7)]
        w.angular=len(w.tags);w.num=w.angular+21
        return w,Med.Price(w,rad,.2774474)
    W,A=model(83);U,AU=model(149);out.mkdir(parents=True,exist_ok=True)
    peak=np.max(np.array([[row[1][0],row[2][0]] for row in audit]),axis=1)
    off=np.array([i for i,r in enumerate(audit) if min(abs(prevt-r[0]))>1e-10])
    new_times=[float(audit[i][0]) for i in off[np.argsort(-peak[off])[:3]]]
    times=np.unique(np.r_[prevt,new_times]);co=np.zeros((len(times),2,W.num))
    for j,t in enumerate(times):
        k=min(len(prevt)-2,np.searchsorted(prevt,t,side='right')-1);x=(t-prevt[k])/(prevt[k+1]-prevt[k])
        v=(1-x)*data[k]+x*data[k+1];co[j,:,:168]=v[:,:168];co[j,:,-21:]=v[:,-21:]
    cover=np.unique(np.r_[.01,.07,.121,.44,.75,.963,.997,rad.breaks,np.linspace(.078,.985,27)])
    fine=np.unique(np.r_[.0017,.068,.1229,.291,.442,.615,.7508,.9633,1.058,rad.breaks,np.linspace(.078,.985,56)])
    fine_arc=np.unique(np.r_[.12,.291,.442,.615,.7508,.9633,np.linspace(.08,.98,31)])
    records=[];last=[]
    def prices(c,p):
        v,w0=AU.several(c,p,fine);a=np.array([arc_pressure(Med,AU,r,p,c) for r in fine_arc])
        return v,w0,float(a.max()),float(fine_arc[a.argmax()])
    def pack(vals):return [dict(metric=float(v[0][0]),focus=float(v[0][1]),projection=float(v[0][2]),
          bottom=float(v[0][3]),projected_radius=float(v[0][4]),arc=v[2],arc_r=v[3],metric_focal_r=v[1].tolist()) for v in vals]
    def save():
        np.savez_compressed(out/('complete-time-turning-of-the-initial-hu-sphere-%02d.npz'%len(records)),coefficient=co,times=times)
        (out/'the-attained-two-sided-fixed-speed-hu-movie-and-its-turning-coefficients.json').write_text(json.dumps(
            dict(previous_physical_steps=steps,records=records,phases=phase.tolist(),history=last),separators=(',',':')))
    # Confirm that no coefficient of the real five-time physical movie changed on transfer.
    r=.442;t=.75;j=np.argmin(abs(times-t));k=np.argmin(abs(prevt-t))
    U0=Med.Circles(world,F,rad,coef,149)
    err=np.max(abs(U0.ring(r,data[k,0],False)-U.ring(r,co[j,0],False)))
    if err>4e-12:raise ArithmeticError(('nested physical world',err))
    # Select a genuinely active arc, then check its fixed-angle interval derivative.
    probes=[(arc_pressure(Med,A,float(rr),phase[side],co[-1,side]),side,float(rr)) for side in range(2) for rr in fine_arc]
    _,sd,rr=max(probes);ang=phase[sd];cc=co[-1,sd];index=arc_pressure(Med,A,rr,ang,cc,identify=True)
    g0=arc_pressure(Med,A,rr,ang,cc,True,fixed=index)[0][1];dirn=np.sin(np.arange(W.num)*.579+.1);dirn/=np.linalg.norm(dirn);eps=8e-7
    fd=(arc_pressure(Med,A,rr,ang,cc+eps*dirn,fixed=index)-arc_pressure(Med,A,rr,ang,cc-eps*dirn,fixed=index))/(2*eps)
    fd_err=abs(fd-g0@dirn)/(1+abs(fd))
    if fd_err>2.e-7:raise ArithmeticError(('real arc and true turning variation',fd_err))
    print('SIGNED ARC PRESSURE DERIVATIVE AND ENDPOINTS',fd_err,index,flush=True)
    print('INHERITED PHYSICAL KNOTS AND ACTIVE TEMPORAL EXTREMA',times.tolist(),float(err),flush=True)
    save()
    for ep in range(6):
        order=sorted(range(1,len(times)),key=lambda j:-max(prices(c,times[j]*ph)[0][0] for c,ph in zip(co[j],phase)))
        for j in order:
            t=times[j];old=co[j].copy();ph=t*phase
            init=[prices(c,p) for c,p in zip(old,ph)];old_metric=max(y[0][0] for y in init);old_arc=max(y[2] for y in init)
            marks=AU.marks(old,ph,M) if t==1 else {};rs=np.unique(np.r_[cover,*[x[1] for x in init],*[x[3] for x in init]])
            n=W.num;d=2*n;sparse=[];bnd=[];work_arc=[]
            for side,(c,p) in enumerate(zip(old,ph)):
                for r in rs:
                    _,er,fr=A.ring(float(r),p,c,True);ar=arc_pressure(Med,A,float(r),p,c,True)
                    for typ,rows in enumerate((er,fr,ar)):
                        for value,grad in rows:
                            if typ==2 and value<=0:continue
                            row=np.zeros(d+2);row[n*side:n*(side+1)]=grad
                            if typ==0:row[d]=-1
                            if typ==2:row[d+1]=-1;work_arc.append((value,r,side))
                            sparse.append(row);bnd.append(-value if typ!=1 else max(.9965,max(z[0][1] for z in init)-.00008)-value)
            g=np.zeros(d)
            if marks:
                measure,g=A.marks(old,ph,M,True);sparse.append(np.r_[-g,0,0]);bnd.append(.00015*min(measure.values()))
            H=csr_matrix(np.stack(sparse));rows=hstack((H,csr_matrix((len(bnd),d))))
            I=eye(d);zz=csr_matrix((d,2));rows=vstack((rows,hstack((I,zz,-I)),hstack((-I,zz,-I)))).tocsr()
            cost=np.r_[-(.6 if marks else 0)*g,1.,.45,np.full(d,.004)]
            raw_bounds=([(-.022,.022)]*(n-21)+[(-.014,.014)]*21)*2
            sol=linprog(cost,A_ub=rows,b_ub=np.r_[bnd,np.zeros(2*d)],
                bounds=raw_bounds+[(0,None),(0,None)]+[(0,None)]*d,method='highs')
            if not sol.success:last.append([float(t),'lp',sol.message]);continue
            for pw in range(9):
                gain=2.**-pw;new=old+gain*sol.x[:d].reshape(2,n)
                amp=np.linalg.norm(np.max(abs(new[:,:-21].reshape(2,7,3,2,7)),axis=-1).sum((1,3)),axis=1)
                if max(amp)>.65:continue
                truth=[prices(c,p) for c,p in zip(new,ph)];metric=max(y[0][0] for y in truth);arc=max(y[2] for y in truth)
                if metric+.45*arc>=old_metric+.45*old_arc-1e-5 or metric>old_metric+.0001 or arc>old_arc+.00015:continue
                if max(y[0][1] for y in truth)>max(1.,max(y[0][1] for y in init))+.000006:continue
                if min(y[0][2] for y in truth)<.04 or min(y[0][3] for y in truth)<.278 or max(y[0][4] for y in truth)>1.06000001:continue
                newmark=AU.marks(new,ph,M) if marks else {}
                if marks and min(newmark.values())<min(marks.values())-.000012:continue
                co[j]=new;records.append(dict(t=float(t),gain=gain,old=[old_metric,old_arc],actual=pack(truth),signed=newmark))
                print('ATTAINED TWO SPATIAL TURNING FIELDS',len(records),float(t),metric,arc,max(y[0][1] for y in truth),newmark,flush=True)
                save();break
            else:last.append([float(t),'no accepted increment',old_metric,old_arc])
    measured=[];hold=np.unique(np.r_[times,(times[:-1]+times[1:])/2,.075,.347,.472,.681,.891,.981])
    for t in hold:
        j=min(len(times)-2,np.searchsorted(times,t,side='right')-1);s=(t-times[j])/(times[j+1]-times[j])
        cc=(1-s)*co[j]+s*co[j+1];measured.append(dict(time=float(t),actual=pack([prices(c,t*p) for c,p in zip(cc,phase)])))
    save();(out/'fresh-time-grid-with-the-whole-latitude-turning-budget.json').write_text(json.dumps(measured))
    print('INDEPENDENT TWO-CAP MOVIE',max(b['metric'] for a in measured for b in a['actual']),
        max(b['arc'] for a in measured for b in a['actual']),max(b['focus'] for a in measured for b in a['actual']),flush=True)
if __name__=='__main__':main(sys.argv[1:])

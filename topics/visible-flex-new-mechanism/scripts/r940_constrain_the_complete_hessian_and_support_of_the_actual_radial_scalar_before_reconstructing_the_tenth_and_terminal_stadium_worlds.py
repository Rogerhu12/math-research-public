"""Convex support and Hessian constraints for one squared radial distance on the actual initial sphere.

For an orthonormal frame A=Hess f-I and w^2=2f-|df|^2. The pointwise
scalar lift t permits the full bound on the virtual shape operator and a
Gauss-cone relaxation on every strictly elliptic material component.
All physical checks differentiate a single spherical position field.
"""
from pathlib import Path
import sys,json
import cvxpy as cp
import numpy as np
from scipy import sparse as sp
import harmonic as h
from harmonic import surf

RHO=.955
B=1/RHO

def exact_price(J,k,sgn):
    f,p,q,xx,xz,zz=J.T;w2=2*f-p*p-q*q;w=np.sqrt(np.maximum(w2,0.))
    tr=xx+zz-2;gap=np.hypot(xx-zz,2*xz);op=(abs(tr)+gap)/2
    t=np.maximum.reduce((np.full(len(k),RHO),op/B,abs(tr)/np.maximum(B+k/B,1.e-10),
                         gap/np.maximum(B-k/B,1.e-10)));elliptic=k>1.e-10
    ell=np.where(elliptic,(np.hypot(gap,2*np.sqrt(np.maximum(k,0))*t)-sgn*tr)/2,0)
    err=np.maximum.reduce((t-w,ell,-w2))
    return err,dict(peak_residual=float(np.max(err)),support_square=float(np.min(w2)),
        virtual_curvature=float(np.max(op/np.maximum(w,1.e-10))),positive_K_shape_price=float(np.max(ell)),
        upper_support_price=float(np.max(t-w)))
def solve(ref,xi,field,mask,b,area,out):
    ops=h.Basis(xi,mask,.115,b);M=ops.dim;V=ops.op
    b0=ref.table[:,12:15];k=b0[:,0]*b0[:,2]-b0[:,1]**2;sg=np.sign(b0[:,0]+b0[:,2])
    x,z=xi[:,0].T
    groups=ref.labels*16000+np.floor(24*(x+1)).astype(int)*60+np.floor(24*(z+1)).astype(int)
    order=np.argsort(groups,kind='stable');parts=np.split(order,np.flatnonzero(np.diff(groups[order]))+1)
    sums=area/max(sum(area),1.e-10);gauge=1.e-4*sp.eye(M,format='csr')
    for v,c in zip(V,(1.,.2,.2,.035,.07,.035)):
        gauge+=v.T@v.multiply((c*sums)[:,None])
    mat=np.linalg.cholesky(gauge.toarray()).T;active=set();hist=[];c=np.zeros(M);best=None
    for i in range(15):
        J=field+ops.apply(c);price,info=exact_price(J,k,sg);idsort=np.argsort(price)[::-1]
        sel=int(idsort[0]);info.update(i=i,part=int(ref.labels[sel]),X0=ref.table[sel,:3].tolist())
        hist.append(info);print('FULL_SCALAR_HESSIAN_PRICE',json.dumps(info),flush=True)
        if info['support_square']>0 and (best is None or info['peak_residual']<best[0]):
            best=(info['peak_residual'],i,c.copy(),J)
        np.savez_compressed(out/('accepted-scalar-trial-'+str(i)+'.npz'),c=c,centers=ops.cen)
        if i and (info['peak_residual']<1.e-5 or (i>4 and abs(hist[-2]['peak_residual']-info['peak_residual'])<3.e-6)):break
        at=[int(p[np.argmax(price[p])]) for p in parts]
        active.update(sorted(at,key=lambda j:price[j],reverse=True)[:290])
        if i==0:
            for tag in range(4):
                indices=np.flatnonzero(ref.labels==tag)
                active.update(indices[np.linspace(0,len(indices)-1,min(46,len(indices))).astype(int)])
        ids=np.array(sorted(active));count=len(ids);coef=cp.Variable(M);t=cp.Variable(count);e=cp.Variable(nonneg=True)
        f,p,q,a,m,d=[field[ids,j]+V[j][ids]@coef for j in range(6)]
        tr=a+d-2;difference=a-d
        cons=[t>=RHO,cp.SOC(2*f+e+1,cp.vstack((2*t,2*p,2*q,2*f+e-1)),axis=0)]
        cons+=[cp.SOC(2*B*t+e+ss*tr,cp.vstack((difference,2*m)),axis=0) for ss in (-1,1)]
        cons.extend((cp.abs(tr)<=cp.multiply(B+k[ids]/B,t)+e,
                     cp.SOC(cp.multiply(B-k[ids]/B,t)+e,cp.vstack((difference,2*m)),axis=0)))
        positive=np.flatnonzero(k[ids]>1.e-10)
        if len(positive):
            ii=ids[positive];cons.append(cp.SOC(cp.multiply(sg[ii],tr[positive])+e,cp.vstack((difference[positive],
                2*m[positive],cp.multiply(2*np.sqrt(k[ii]),t[positive]))),axis=0))
        prob=cp.Problem(cp.Minimize(e+1.5e-6*cp.sum_squares(mat@coef)),cons)
        try:prob.solve(solver=cp.CLARABEL,max_iter=180,tol_feas=2.e-8,tol_gap_abs=2.e-8)
        except cp.error.SolverError:
            prob.solve(solver=cp.SCS,max_iters=14000,eps=1.e-5,verbose=False)
        info.update(solver=str(prob.status),active=count)
        if coef.value is None:break
        delta=np.array(coef.value)-c;trial=None
        for step in [1.,.75,.5,.25,.125,.0625,.03125,.015625]:
            cc=c+step*delta;F=field+ops.apply(cc);er,pr=exact_price(F,k,sg)
            if pr['support_square']<RHO**2-3.e-5:continue
            if trial is None or pr['peak_residual']<trial[0]:trial=(pr['peak_residual'],step,cc)
        info['cone_slack']=float(e.value)
        if trial is None:break
        info['permitted_step']=trial[1]
        if abs(trial[0]-info['peak_residual'])<1.e-8:break
        c=trial[2]
    return best,hist

def gauss_gap(F,k,sg):
    f,p,q,a,m,d=F.T;tr=a+d-2;dev=np.column_stack((a-d,2*m));g=np.linalg.norm(dev,axis=1)
    w=np.sqrt(np.maximum(2*f-p*p-q*q,0));pos=k>=0
    # At K=0 either semicontinuous branch is allowed; its sign is chosen at
    # the current real material field and is free to change at the next step.
    sign=np.where(k>1.e-10,sg,np.where(tr>=0,1.,-1.))
    left=np.where(pos,sign*tr,g);right=np.hypot(np.where(pos,g,tr),2*np.sqrt(abs(k))*w)
    return abs(left-right)

def two_sided(ref,xi,field,mask,b,area,best,out):
    old_res,old_i,c,F=best;o=h.Basis(xi,mask,.115,b);V=o.op
    z=ref.table[:,12:15];k=z[:,0]*z[:,2]-z[:,1]**2;sg=np.sign(z[:,0]+z[:,2])
    xx,zz=xi[:,0].T;bucket=ref.labels*18000+np.floor((xx+1)*23).astype(int)*60+np.floor((zz+1)*23).astype(int)
    ord=np.argsort(bucket,kind='stable');cells=np.split(ord,np.flatnonzero(np.diff(bucket[ord]))+1)
    res=[];held=set()
    for i in range(6):
        pr,meta=exact_price(F,k,sg);gap=gauss_gap(F,k,sg);cost=pr+.65*gap
        before=float(max(cost));row=dict(i=i,before=before,true_gauss_difference=float(max(gap)),**meta);res.append(row)
        print('TWO_SIDED_DARBOUX_STEP',json.dumps(row),flush=True)
        held.update(sorted((int(g[np.argmax(cost[g])]) for g in cells),key=lambda j:cost[j],reverse=True)[:340])
        ids=np.array(sorted(held));n=len(ids);cc=cp.Variable(o.dim);t=cp.Variable(n);eps=cp.Variable(nonneg=True)
        f,p,q,a,m,d=[F[ids,j]+V[j][ids]@cc for j in range(6)]
        p0,q0=F[ids,1:3].T;w0=np.sqrt(2*F[ids,0]-p0**2-q0**2)
        W=w0+(f-F[ids,0]-cp.multiply(p0,p-p0)-cp.multiply(q0,q-q0))/w0
        tr=a+d-2.;d1=a-d;d2=2*m
        tr0=F[ids,3]+F[ids,5]-2;d10=F[ids,3]-F[ids,5];d20=2*F[ids,4]
        cons=[t>=RHO,cp.SOC(2*f+1,cp.vstack((2*t,2*p,2*q,2*f-1)),axis=0)]
        cons+= [cp.SOC(2*B*t+eps+ss*tr,cp.vstack((d1,d2)),axis=0) for ss in (-1,1)]
        for plus in (True,False):
            ii=np.flatnonzero((k[ids]>=0)==plus)
            if not len(ii):continue
            kk=2*np.sqrt(abs(k[ids[ii]]));ww=cp.multiply(kk,W[ii]);tt=cp.multiply(kk,t[ii])
            if plus:
                sign=np.where(k[ids[ii]]>1.e-10,sg[ids[ii]],np.where(tr0[ii]>=0,1.,-1.))
                L=cp.multiply(sign,tr[ii]);U=np.column_stack((d10[ii],d20[ii],kk*w0[ii]))
                U/=np.maximum(np.linalg.norm(U,axis=1),1.e-15)[:,None]
                cons.extend((cp.SOC(L+eps,cp.vstack((d1[ii],d2[ii],ww)),axis=0),
                      L<=cp.multiply(U[:,0],d1[ii])+cp.multiply(U[:,1],d2[ii])+cp.multiply(U[:,2],tt)+eps))
            else:
                v=np.column_stack((d10[ii],d20[ii]));vprev=np.column_stack((z[ids[ii],0]-z[ids[ii],2],2*z[ids[ii],1]))
                bad=np.linalg.norm(v,axis=1)<1.e-12;v[bad]=vprev[bad]
                v/=np.maximum(np.linalg.norm(v,axis=1),1.e-15)[:,None]
                U=np.column_stack((tr0[ii],kk*w0[ii]));U/=np.maximum(np.linalg.norm(U,axis=1),1.e-15)[:,None]
                low=cp.multiply(v[:,0],d1[ii])+cp.multiply(v[:,1],d2[ii])
                cons.extend((cp.SOC(low+eps,cp.vstack((tr[ii],ww)),axis=0),
                             cp.SOC(cp.multiply(U[:,0],tr[ii])+cp.multiply(U[:,1],tt)+eps,cp.vstack((d1[ii],d2[ii])),axis=0)))
        model=cp.Problem(cp.Minimize(eps+2.e-5*cp.sum_squares(cc)),cons)
        try:model.solve(solver=cp.CLARABEL,max_iter=160,tol_gap_abs=1.e-7,tol_feas=1.e-7)
        except cp.error.SolverError:break
        if cc.value is None:break
        dc=np.array(cc.value);row['model_slack']=float(eps.value);delta=o.apply(dc);chosen=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            trial=F+a*delta;actual,m=exact_price(trial,k,sg)
            if m['support_square']<RHO**2-3.e-5:continue
            g=gauss_gap(trial,k,sg);score=float(max(actual+.65*g))
            if score<before-1.e-6 and (chosen is None or score<chosen[0]):chosen=(score,a,trial,actual)
        if chosen is None:break
        after,a,F,actual=chosen;c=c+a*dc;row['step']=a;row['after']=after
        np.savez_compressed(out/('verified-two-sided-model-'+str(i)+'.npz'),coeff=c,squared_distance=F)
        best=(float(max(actual)),old_i+i+1,c,F)
    return best,res

def solid_angle(j,period):
    _,z=h.stereographic(j);v=z[:,0];vprime=z[:,2]
    density=2*(v[:,0]*vprime[:,1]-v[:,1]*vprime[:,0])/(1+np.sum(v*v,axis=1))
    return float(period*np.mean(density))
def sphere_area_test(ref,r0,r,dA):
    old=abs(solid_angle(ref.raw[0],surf.cap.PERIOD));omega=abs(solid_angle(ref.hard.j,surf.cap.PERIOD))
    x=r[:,0];l=1-np.sum(r[:,1:3]**2,axis=1);xo=r0[:,0];l0=1-np.sum(r0[:,1:3]**2,axis=1)
    refden=np.sqrt(l0)/xo**2
    def bounds(e):
        bot=np.sqrt(np.maximum(1-e,0)*np.maximum(l-e,0))/x**2
        top=np.sqrt((1+e)*(l+e))/x**2
        return [old+float(dA@(z-refden)) for z in (bot,top)]
    lo,hi=0.,8.
    if min(l)<=0:return dict(initial_solid_angle=old,boundary_solid_angle=omega,empty=True)
    at0=bounds(0);ath=bounds(hi);measurable=ath[0]<=omega<=ath[1]
    if measurable:
        for _ in range(45):
            mid=(lo+hi)/2;a,b=bounds(mid)
            if a<=omega<=b:hi=mid
            else:lo=mid
    return dict(boundary_solid_angle=omega,initial_solid_angle=old,reference_quadrature=float(dA@refden),
        scalar_area=at0[0],low_ppm=bounds(1.e-6)[0],high_ppm=bounds(1.e-6)[1],
        sampled_error_floor=hi,bracket_closes=bool(measurable),minimum_lambda=float(min(l)))

def main(t):
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(t)
    j,xi,r0,_=h.reference_fields(ref,None,'reference');b=h.Boundary(ref.raw[0],ref.hard.j)
    mask,_=b.lifts(xi,[],True);area,areas=h.weights(xi,b)
    src=np.load('retained-world.npz');r=src['radial_two_jet'];field=h.mul(r,r)/2
    if len(field)!=len(j) or not np.array_equal(src['labels'],ref.labels):raise ValueError('original material sample mismatch')
    best,hist=solve(ref,xi,field,mask,b,area,out);report=dict(phase=t,mesh=areas,history=hist,initial_solid_angle=sphere_area_test(ref,r0,r,area))
    print('MATERIAL_SOLID_ANGLE_INITIAL',json.dumps(report['initial_solid_angle']),flush=True)
    (out/'complete-scalar-cone.json').write_text(json.dumps(report,indent=2))
    if best is None:return
    best,second=two_sided(ref,xi,field,mask,b,area,best,out)
    _,i,c,F=best;report.update(selected=i,two_sided=second)
    (out/'complete-scalar-cone.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed(out/'best-whole-squared-distance.npz',coeff=c,squared_distance=F,labels=ref.labels)
    if i==0:
        print('NO_NEW_ADMISSIBLE_FIELD',flush=True);return
    r=h.root(2*F)
    report['selected_solid_angle']=sphere_area_test(ref,r0,r,area)
    print('MATERIAL_SOLID_ANGLE_SELECTED',json.dumps(report['selected_solid_angle']),flush=True)
    for hard in (False,True):
        field_tag='hessian-'+str(t)+'-'+str(int(hard))
        rec=h.harmonic(ref,j,xi,r0,r,b,area,.115,hard,field_tag,phase=t)
        field=np.load(out/('harmonic-world-'+field_tag+'.npz'))['six']
        end=len(ref.y)*len(ref.s);ring=field[end-len(ref.s):end,0];axes=ring[::len(ref.s)//4]
        rec.update(receiver_four=axes.tolist(),diameters=[float(np.linalg.norm(axes[i]-axes[i+2])) for i in (0,1)],
            receiver_vertical_width=float(np.ptp(axes[:,1])))
        report['physical-'+str(hard)]=rec;print('ACTUAL_HESSIAN_WINDOW_WORLD',json.dumps(rec),flush=True)
        (out/'complete-scalar-cone.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__': main(float(sys.argv[1]))

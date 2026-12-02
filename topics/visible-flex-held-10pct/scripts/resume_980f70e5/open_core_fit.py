"""Extend a nonaxisymmetric cubic/quadratic core across the former thirteen prescribed cells."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from angular_chart import inverse_chart_square
from rotational_core import aff,sc,add,deriv,polynomial,size,square_root_up,upper,lower,read,sha
from fixed_cuff_modes import outer_geometry
from affine_macro_cartan import field_data,fl
from affine_macro_model import SUPPORT
from geometry_f9f458c8_q20_metric_algebra import multiply

def prod(p,q):return multiply(p,q)
def msum(a,b,f=1):return add(a,sc(b,f))
def coeffs(lam,k):
    lam=F(lam);return [k*(1-v)/2 for v in (lam,1/lam)],[k*k*(1-v*v)/6 for v in (lam,1/lam)]
def spectral(l,h,field,axes,freq,odd,even,K,R):
    from geometry_f9f458c8_q20_metric_algebra import numerators,iv_column
    from interval_prefix_metric import psub,pmul
    from refined_spectral_bound import controls,halves,hull
    raw=[field.get((ax,k),[0]) for ax,k in zip(axes,freq)]
    for j,(ax,k) in enumerate(zip(axes,freq)):
        if ax<2 and k==1:raw[j]=add(raw[j],[l,h])
    width=max(map(len,raw))
    arr=[iv_column(row+[0]*(width-len(row))) for row in raw]
    pair=tuple(np.concatenate(t,axis=1) for t in zip(*arr))
    A,B,C,_=numerators(pair,iv_column([F(0)]),iv_column([l,h]),h,odd,even[1:])
    w=iv_column(aff([0,K,0,-2*K/(3*R**2),0,K/(5*R**4)],l,h));A=psub(A,pmul(w,w))
    stack=[([controls(x) for x in (A,B,C)],l,l+h,0)];v=F(0)
    while stack:
        rows,a,b,level=stack.pop()
        if level<3:
            splits=list(zip(*[halves(r) for r in rows]));c=(a+b)/2
            stack.extend([(splits[0],a,c,level+1),(splits[1],c,b,level+1)]);continue
        def l1(row):
            lo,hi=hull(row);return sum((max(abs(F(float(x))),abs(F(float(y)))) for x,y in zip(lo,hi)),F(0))
        u,t,z=map(l1,rows);v=max(v,max(u+t/a,t/a+z/a**2))
    return v
def main():
    p=argparse.ArgumentParser()
    for k in ('cap','seed','core','field','geometry','cap-proof','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--lam',default='841/1000');p.add_argument('--left',type=int,default=13);p.add_argument('--right',type=int,default=19)
    a=p.parse_args();m=read(a.cap.with_suffix('.json'));seed=read(a.seed);base=read(a.core);full=read(a.cap_proof)
    assert sha(a.cap)==m['arrays']==full['cap'] and sha(a.seed)==full['seed'] and sha(a.core)==seed['inputs']['core']
    fd,_,_,_,_,_,_=field_data(a.field,a.geometry);assert m['field']==sha(a.field) and m['geometry']==sha(a.geometry) and m['fixed_metric']==fd['geometry'].item()==seed['base_metric']
    with np.load(a.cap) as z:
        k=list(map(F,z['knots']));J=z['jets'];odd=list(map(int,z['odd']));even=[0,*map(int,z['even'])];po=F(z['pole'].item())
    r0,R=k[0],k[-1];l0,r1=k[a.left],k[a.right];assert 13<=a.left<a.right and r1<min(F(l) for _,l,h in SUPPORT)
    n=len(odd);axes=[0]*n+[1]*n+[2]*len(even);freq=odd+odd+even
    K=F(fl.K);be,aa=coeffs(F(a.lam),K);B0,A0=coeffs(F(7,8),K);b=max(map(abs,be));aa0=max(map(abs,aa))
    ## Integral of w(r) from zero in the unmodified low macro atom.
    zpoly=[0,0,K/2,0,-K/(6*R**2),0,K/(30*R**4)]
    zint=lambda v:sum(co*v**i for i,co in enumerate(zpoly))
    ref=(a.left+a.right)//2;rr=k[ref];dz=F(J[0,2*n,ref])-po+zint(rr)-zint(r0)-(be[0]+be[1])*rr**2/2
    def core(l,h):
        t2=aff([0,0,1],l,h);t3=aff([0,0,0,1],l,h)
        return {(0,1):sc(t3,3*aa[0]/4),(0,3):sc(t3,aa[0]/4),(1,1):sc(t3,3*aa[1]/4),(1,3):sc(t3,-aa[1]/4),
                (2,0):add([dz+zint(r0)],add(sc(aff(zpoly,l,h),-1),sc(t2,sum(be)/2))),(2,2):sc(t2,(be[0]-be[1])/2)}
    def bounds(rows,l,h):
        box=[[F(0)]*6 for _ in range(3)]
        for (axis,k0),v in rows.items():
            if not any(v):continue
            d=sc(deriv(v),1/h);dd=sc(deriv(d),1/h);rd=prod([l,h],d)
            terms=[size(v),size(d),k0*size(v)/l,size(dd),k0*size(msum(rd,v,-1))/l**2,size(msum(rd,v,-k0*k0))/l**2]
            for j,x in enumerate(terms):box[axis][j]+=x
        return box
    def gram(v):
        dst=K*(F(2,3)*(v/R)**2+F(1,5)*(v/R)**4)
        return 4*dst*b*v*v+9*aa0**2*v**4
    multiplier=max(1,b/max(map(abs,B0)),aa0/max(map(abs,A0)))
    ee=F(seed['compensated_domain_upper'])*multiplier**2
    d1=F(15,8)/6;d2=F(15,36);wp=F(base['true_core_curvature_upper'])
    hz=b*(2+5*d1+d2);hxy=aa0*r0*(6+7*d1+d2);ux=aa0*r0*r0*(3+d1)
    k0=(wp+hz+2*hxy)/(1-ux)**2;zabs=F(base['true_core_position_change_upper'])+b*r0*r0
    grad=(wp*r0+b*r0*(2+d1))/(1-ux);rho=r0+aa0*r0**3
    core_sup=(po+dz-zabs-rho*grad)/square_root_up(1+grad**2);core_rad=square_root_up(rho**2+(po+dz+zabs)**2)
    whole=max(ee,gram(l0));kk=k0;ss=core_sup;rad=core_rad;blend=[]
    for i in range(a.right):
        l,u=k[i:i+2];h=u-l;s=aff([0,0,0,10,-15,6],(l-l0)/(r1-l0),h/(r1-l0)) if i>=a.left else [0]
        A=core(l,h);Q={}
        if i>=a.left:
            for j,ax,f in zip(range(len(axes)),axes,freq):
                L=list(map(F,J[:,j,i]));U=list(map(F,J[:,j,i+1]))
                if ax<2 and f==1:L[0]-=l;U[0]-=u;L[1]-=1;U[1]-=1
                if ax==2 and f==0:L[0]-=po;U[0]-=po
                Diff=msum(polynomial(L,U,h),A.get((ax,f),[0]),-1)
                if any(Diff):Q[ax,f]=prod(s,Diff)
        qbox=bounds(Q,l,h);ab=bounds(A,l,h)
        hor=sum(row[1]+row[2] for row in qbox[:2]);vert=qbox[2][1]+qbox[2][2]
        oldh=1+sum(row[1]+row[2] for row in ab[:2]);oldz=ab[2][1]+ab[2][2]
        eg=gram(u)+2*(oldh*hor+oldz*vert)+hor**2+vert**2
        field={key:add(A.get(key,[0]),Q.get(key,[0])) for key in set(A)|set(Q)}
        if i>=a.left:eg=min(eg,spectral(l,h,field,axes,freq,odd,even,K,R))
        _,kappa,support,radius=outer_geometry(l,h,bounds(field,l,h),po,K*u)
        kk=max(kk,kappa);ss=min(ss,support);rad=max(rad,radius);whole=max(whole,eg)
        if i>=a.left:blend.append([i,upper(eg),upper(hor),upper(vert)])
    out=dict(source=sha(Path(__file__)),inputs={v:sha(getattr(a,v)) for v in ('cap','seed','core','field','geometry','cap_proof')},marked_metric=seed['marked_metric'],lambda_exact=a.lam,free_pole_shift=str(dz),pole_shift_interval=[lower(dz),upper(dz)],full_domain='true original fixed cuff through outer R; the nonaxisymmetric model remains active from its left ramp through and beyond all original thirteen join cells',macro_indices=[a.left,ref,a.right],anchor_radii=list(map(str,(r0,l0,rr,r1))),deep=upper(ee),first_thirteen=upper(gram(l0)),cuff_through_first_thirteen=upper(max(ee,gram(l0))),transition=blend,
             through_blend=upper(whole),unmarked_K=upper(kk),unmarked_support=lower(ss),unmarked_radius=upper(rad),whole_finite_cap=upper(max(whole,F(full['whole_continuous_cap_metric']))))
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['deep'],out['first_thirteen'],out['through_blend'],out['unmarked_K'],out['pole_shift_interval'],flush=True)
if __name__=='__main__':main()

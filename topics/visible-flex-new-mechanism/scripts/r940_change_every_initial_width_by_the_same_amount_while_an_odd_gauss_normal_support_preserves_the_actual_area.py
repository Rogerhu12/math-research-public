"""Test constant shrinkage of every initial width with an odd Gauss support.

Odd area controls are invisible to every width. The area correction is
computed on the same initial torus; its conditioning and its independent
curvature price determine whether this can make the radius budget cheaper.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from shoot_actual_periods_and_project_contact import Bank,Base
from gauss_support_on_two_period_return import Section,physical
from constant_area_parallel_repair import report
D0=2.65521983

def packet(n,dn,axes):
    Z=[];B=[];C=[]
    for e in axes:
        k=n@e;v=e-k[:,None]*n
        for m in (3,5,7):
            f=k**m/m;df=k**(m-1);dd=(m-1)*k**(m-2)
            Z.append(f[:,None]*n+df[:,None]*v)
            B.append((f-k*df)[:,None,None]*dn+(dd[:,None]*(dn@e))[:,:,None]*v[:,None,:])
            C.append(f)
    return np.stack(Z,axis=1),np.stack(B,axis=1)

def section(st,axes):
    s=object.__new__(Section);s.st=st;s.q=st.q;s.n=st.n
    s.x,s.T,s.N,s.D,s.s=physical(st,np.r_[np.zeros(5),.0114])
    z,b=packet(s.N,s.D,axes)
    n=s.n;T=s.T[:n];G=T@T.transpose(0,2,1);dual=np.linalg.solve(G,T)
    rho=np.sqrt(np.linalg.det(G))
    ell=np.einsum('i,isa,iksa->k',rho,dual,b[:n],optimize=True)
    con=np.einsum('i,isa,isa->',rho,dual,s.D[:n])
    ratio=ell/con
    # C_1=I, so its differential is dn. Linear form gives the
    # physical inward offset and cancels the exact area variation.
    s.Z=z-s.N[:,None,:]*ratio[None,:,None]
    s.B=b-s.D[:,None,:,:]*ratio[None,:,None,None]
    s.proj=np.eye(len(ratio));s.area=rho.mean()
    return s,ratio

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    base=Base(p);a=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    g=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    aa=np.arange(23);z=(aa+.5)*2/len(aa)-1;t=aa*np.pi*(3-np.sqrt(5))
    axes=np.c_[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z]
    feet=np.unique(g['feet'][::6,1].reshape(-1,2),axis=0)
    def bank(sh,offset,extra):
        return Bank(base,sh,offset,extra,float(a['common_scalar']),a['tensor'])
    work,r=section(bank((31,37),.612,feet).at(0.),axes);m=len(r)
    zero=np.zeros(m);h0=work.evaluate(zero)[0];maxlate=g['held_metrics'][g['held']>1/16,1,3:5].max()
    def price(sec,rr,c,der=False):
        d=rr@c;allz=[];J=[];v=[];kind=[];feet=[]
        for alpha in (.25,.5,.75,1.):
            row=sec.evaluate(alpha*c,der);allz.append([max(abs(row[0]-h0)),*row[2]])
            feet.append(row[6])
            if der:
                v.extend(np.r_[row[3],row[0]-h0,h0-row[0]])
                J.extend(alpha*np.vstack((row[4],row[1],-row[1])))
                kind.extend(np.r_[row[5],np.full(4,3)])
        worst=np.max(allz,axis=0)
        # Spend the diameter reduction only at the radius it actually buys.
        ratio=(D0-2*d)/D0;cost=8*max(0.,max(worst[2:].max(),maxlate)*ratio-.997)+.045*worst[1]+1.1*worst[0]-.12*d
        return cost,worst,np.array(J),np.array(v),np.array(kind,int),np.vstack(feet)
    c=zero.copy();hist=[];ab=[]
    for i in range(12):
        cost,tg,J,v,k,ff=price(work,r,c,True);ab.append(ff)
        di=r@c;factor=1-2*di/D0
        physical=(k==1)|(k==2)
        J[physical]=factor*J[physical]-2*v[physical,None]*r[None,:]/D0
        v[physical]*=factor
        aug=np.c_[-(k==0).astype(float),-physical.astype(float),-(k==3).astype(float)]
        mat=np.vstack((np.c_[J,aug],np.r_[-2*maxlate*r/D0,0.,-1.,0.],np.r_[-r,np.zeros(3)]))
        rhs=-np.r_[v,maxlate*factor,-di]
        res=linprog(np.r_[-.12*r,.045,8.,1.1],A_ub=mat,b_ub=rhs,
                       bounds=[(max(-.025,-.10-x),min(.025,.10-x)) for x in c]+[(0.,None),(.997,None),(0.,None)],method='highs')
        if not res.success:hist.append([i,False]);break
        for alpha in (1.,.5,.25,.125,.0625):
            v1=np.rint((c+alpha*res.x[:m])*2**36)/2**36
            if price(work,r,v1)[0]<cost-1.e-6:
                c=v1;hist.append([i,True,alpha,float(r@c)]);break
        else:hist.append([i,False]);break
    fine,rf=section(bank((57,67),.348,np.unique(np.vstack((feet,*ab)),axis=0)).at(0.),axes)
    dr=rf@c;D=D0-2*dr;frows=[]
    for alpha in np.linspace(0,1,27):
        x=fine.evaluate(alpha*c)
        frows.append([*x[0],*x[2],x[9]])
    frows=np.array(frows);ch=np.max(abs(frows[:,:2]-frows[0,:2]),axis=0)
    rr=dict(accepted=sum(k[1] for k in hist),rows=m,rms_odd_area=float(np.linalg.norm(rf)),
        response_gap=float(np.max(abs(rf-r))),offset_work=float(r@c),offset_held=float(dr),
        diameter_formula_evaluated_at_held_integral=float(D),new_target_radius=float(D/10),
        early_focal_ball=(D/D0*frows[:,3:5].max(axis=0)).tolist(),held_common_metric=float(frows[:,2].max()),
        early_period_drift=ch.tolist(),late_contact_if_formula_holds=float(D/D0*maxlate),
        max_control=float(abs(c).max()),history=hist)
    print('constant change of all widths using odd area supports',rr,flush=True)
    np.savez_compressed(o/'odd_gauss_support_area_return_and_all_direction_initial_width.npz',c=c,axes=axes,work=r,held=rf,price=frows)
    report(o,'odd_supports_and_the_area_neutral_all_direction_initial_diameter_response.json',rr)
if __name__=='__main__':main()

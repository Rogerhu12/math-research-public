"""Full positional and conormal updates of the actual one-eighth torus."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from physical_contact_lift import response,evaluate,check_finite_differences
from actual_integrated_conormal_change import Parent,support
from physical_conormal_world import focal
from finite_cylindrical_world_cones import spectrum
from actual_whole_ruled_torus_step import H_and_area
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,distances,period_record,report
from protect_tensor_peaks_and_move_actual_marked_periods import curve,DEN
from affine_conformal_rows import Periods


class Seed:
    def __init__(self,p):
        b=json.loads((p/'bound_complete_physical_parent.json').read_text())
        if b['run']!=48532695219 or b['sha256']!='606f2fb442a8e88dfe4db5540ae2be9c0d0500c8f2a55261d7db7d120976e658':
            raise ArithmeticError('incorrect full one-eighth parent')
        self.old=Parent(p,expected=48532695219);self.B=self.old.B;self.ts=self.old.ts
        self.rec=json.loads((p/'preserved_diameter_and_the_measured_physical_curvatures_of_the_saved_two_endpoint_odd_support_worlds.json').read_text())
        self.coeff=np.load(p/'selected_regular_odd_world_from_the_saved_two_endpoint_quarter_family.npz')
        j=self.rec['selected'];self.h=float(self.coeff['gain'])
        if (self.h!=.125 or self.rec['selected_gain']!=self.h or self.old.h>=0 or self.rec['base_raw']!='eb7f7b728a8820b0d16ac7a28a8aa47087b05d47356af06d8b4ea6f0e2d7e600'):
            raise ArithmeticError('incorrect integrated raw outer world')
        row=self.rec['support'][str(j)];D=arb(self.rec['diameter_upper'])
        if not row['regular_branch'] or not arb(row['known_reach_lower']).lower()>arb(243)/1000:
            raise ArithmeticError('original continuous geometry bounds')
        self.signed_abs=[(arb(u).lower()*D.lower()).lower() for u in row['signed']]
        self.image=arb(row['image']).lower();self.diameter_cap=D.upper()
        self.r=float(np.nextafter(float(self.diameter_cap/10),np.inf))
    def query(self,t,q):
        x,T,n,N=self.old.query(t,q);b,dt=support(n,N,self.coeff['modes'])
        w=self.h*curve(self.coeff['ticks'],t,self.coeff['clock'])
        return x+np.einsum('pma,m->pa',b,w),T+dt@w,n,N


def physical_clock(ticks,t,clock):
    j=min(max(int(np.searchsorted(clock,t,side='right'))-1,0),len(clock)-2)
    u=np.clip((t-clock[j])/(clock[j+1]-clock[j]),0.,1.)
    return ((1-u)*ticks[j]+u*ticks[j+1])/DEN


def coefficient_certificate(ticks,terms,gain):
    # All four coefficient sums are convex in each linear time segment.
    vals=[]
    for row in ticks:
        L=arb(0);d=arb(0);C=arb(0);H=arb(0)
        for tick,(_,width,k,_) in zip(row,terms):
            num,den=float(width).as_integer_ratio();w=arb(num)/den
            z=arb(abs(int(tick)))*gain/DEN;d+=z/(k-1)
            L+=2*z/((k-1)*w);C+=z/k;H+=8*z/(w*w*k*(k-1))
        vals.append((L,d,C,H))
    L,d,C,H=[max(row[j].upper() for row in vals) for j in range(4)]
    R=arb(243)/1000;C=(1+L)*C;H=H/(1-L);u=1-L-C*(1/R+H)/(1-L)
    angle=(L.asin()+2*(d/R).asin()).upper() if L<1 and d<R else arb.pi()
    return dict(L=str(L),displacement=str(d),least_stretch_lower=str(u.lower()),angle_upper=str(angle),
                embedded=bool(u.lower()>0 and angle<arb.pi()/2),
                absolute_curvature_upper=str(((1+L)*(1/R+H)/((1-L)*u)).upper()) if u.lower()>0 else None)


def columns(state,a,terms):
    return tuple(np.stack(v,axis=-1) for v in zip(*(response(*state,a,e) for e in terms)))


def positive_mass(xy,derivs=None):
    _,_,n,N=xy
    wedge=np.cross(N[:,0],N[:,1])
    density=(n*wedge).sum(axis=1)
    value=float(np.maximum(density,0).mean())
    if derivs is None:return value
    _,_,dn,dN=derivs
    ds=np.einsum('pa,pam->pm',wedge,dn)
    ds+=np.einsum('pa,pam->pm',np.cross(N[:,1],n),dN[:,0])
    ds+=np.einsum('pa,pam->pm',np.cross(n,N[:,0]),dN[:,1])
    return value,ds[density>0].sum(axis=0)/len(density)


def design(A,t,a,terms,q,gq,hq,hg,capH,H0,Hharm,mass0,capmass):
    m=len(terms)
    if t==0:return np.zeros(m),dict(t=0.)
    xy=A.query(t,q);T=xy[1];_,dT,_,_=columns(xy,a,terms)
    err,L,_,V=spectrum(T,H0);p,j=np.unravel_index(np.argsort(err.ravel())[-140:],err.shape)
    w=np.einsum('pi,pij->pj',V[p,:,j],L[p]);Tv=np.einsum('pi,pia->pa',w,T[p])
    G=2*(2*j-1)[:,None]*np.einsum('pi,piam,pa->pm',w,dT[p],Tv)
    shape=A.query(t,gq);_,Ds,_,Ns=columns(shape,a,terms)
    k,_,J=focal(shape[1],shape[3],Ds,Ns,130)
    state=A.query(t,hq);dstate=columns(state,a,terms);Dh=dstate[1]
    mass,jmass=positive_mass(state,dstate)
    P=Periods(state[1].reshape(*hg,2,3));Lh=np.linalg.inv(np.linalg.cholesky(Hharm))
    ev,U=np.linalg.eigh(Lh@P.H@Lh.T);ls=np.log(ev)
    _,_,jH=H_and_area(state[1],hg,(Lh.T@U).T,Dh)
    Aeq=[];rhs=[]
    def rows(z,tau,b):
        Aeq.append(np.column_stack((z,np.zeros_like(z),np.broadcast_to(tau,len(z)))));rhs.extend(b)
    rows(G,-1.,-err[p,j]);rows(A.r*A.r*J,0.,1-2e-5-A.r*A.r*k)
    hbound=max(capH,abs(ls).max()+1e-7) if t!=A.ts[328] else abs(ls).max()*.998
    rows(np.vstack((jH[:2],-jH[:2])),0.,np.r_[hbound-ls,hbound+ls])
    rows(np.stack((jmass,-jmass)),0.,[capmass-mass+mass0,capmass+mass-mass0])
    I=np.eye(m);Aeq.extend([np.column_stack((I,-I,np.zeros(m))),np.column_stack((-I,-I,np.zeros(m)))])
    rhs.extend(np.zeros(2*m))
    loss=np.array([1/(d-1) for _,_,d,_ in terms]); trans=np.array([2/((d-1)*w) for _,w,d,_ in terms])
    Aeq.extend([np.r_[np.zeros(m),loss,0.][None,:],np.r_[np.zeros(m),trans,0.][None,:]])
    rhs.extend([.0072 if t==1 else .076,.55])
    ans=linprog(np.r_[np.zeros(m),np.full(m,1e-6),1.],A_ub=np.vstack(Aeq),b_ub=rhs,
                bounds=[(-.085,.085)]*m+[(0.,.085)]*m+[(0.,max(1.1,err.max()+.1))],method='highs')
    return (ans.x[:m] if ans.success else np.zeros(m)),dict(t=float(t),status=ans.status,objective=float(ans.fun) if ans.success else None,
                base=float(err.max()),L=float(trans@abs(ans.x[:m])) if ans.success else 0.)


def choose_terms(A,q,clock,a,H):
    vals=[]
    for t in clock[1:]:
        x,T,n,N=A.query(t,q)
        err=spectrum(T,H)[0].max(axis=1)
        k,where=focal(T,N,limit=12)
        idx=np.argsort(err)[-12:]
        vals.extend([(float(err[i]),x[i],n[i]) for i in idx])
        vals.extend([(.82*float(A.r*r**.5),x[i],n[i]) for i,r in zip(where,k)])
    out=[]
    for _,x,n in sorted(vals,key=lambda row:-row[0]):
        z=float(np.rint((x@a)*32)/32)
        e=np.rint(n*8).astype(int);e0=e/np.linalg.norm(e)
        for width,d in ((.43,3),(.69,5)):
            if any(d==dd and abs(k-z)<.16 and abs(float(e0@(np.array(v)/np.linalg.norm(v))))>.91 for k,w,dd,v in out):continue
            out.append((z,width,d,e.tolist()))
        if len(out)>=32:break
    return out


def nearby_feet(Y,n,r):
    from scipy.spatial import cKDTree
    ytree=cKDTree(Y);best=[0.,0.]
    for sign in (-1,1):
        side=Y+sign*r*n
        for which,tree in enumerate((ytree,cKDTree(Y-sign*r*n))):
            ix=tree.query(side,k=min(6,len(Y)))[1]
            i=np.broadcast_to(np.arange(len(Y))[:,None],ix.shape);keep=i!=ix
            i=i[keep];j=ix[keep];d=Y[j]-Y[i];s=(d*d).sum(axis=1)
            if np.any(s<1e-23):raise ArithmeticError('duplicate physical points in independent grid')
            if which==0:value=2*r*abs((d*n[i]).sum(axis=1))/s
            else:
                b=abs((d*(n[i]+n[j])).sum(axis=1));h=np.linalg.norm(n[i]-n[j],axis=1)
                value=r*(b+np.hypot(b,np.sqrt(s)*h))/s
            best[which]=max(best[which],float(value.max()))
    return best


def audit(A,a,terms):
    q=points((7,9),.381)[::3];h=2**-17;t=.731
    coeff=np.cos(np.arange(len(terms))*.821)*(.035/len(terms))
    val=lambda x,b:evaluate(*A.query(t,x),a,terms,b)
    test=val(q,coeff);err=[]
    for i in range(2):
        row=np.eye(2)[i]*h;lo=val((q-row)%1,coeff);hi=val((q+row)%1,coeff)
        for j,k in ((0,1),(2,3)):
            err.append(float(abs((hi[j]-lo[j])/(2*h)-test[k][:,i]).max()/(1+abs(test[k]).max())))
    if max(err)>2e-5:raise ArithmeticError(('actual registered material differential',err))
    return err


def build(A):
    q=unique_rows(np.vstack((points((31,37),.311),A.B.qh[::9])))
    gq=unique_rows(np.vstack((points((43,49),.587),A.B.g['BG'].x[::4],[[.22961830252913165,.5311241889233471],[.8911754386,.8163442623]])))
    clock=np.unique(np.r_[A.ts[::13],A.ts[[0,1,2,3,139,140,144,164,191,193,195,227,229,230,327,328,-1]],(np.arange(17)+.39)/17])
    T0=A.query(0.,q)[1];H0=T0@T0.swapaxes(-1,-2);hg=(29,33);hq=points(hg)
    arr=[A.query(t,hq) for t in clock];H=[Periods(x[1].reshape(*hg,2,3)).H for x in arr]
    mass=np.array([positive_mass(x) for x in arr]);span=float(distances(np.stack(H),H[0]).max())
    # Shared a across all clocks permits an exact scalar conormal solve at all intermediate times.
    a=np.array([1.,-2.,1.])/np.sqrt(6.);terms=choose_terms(A,q,clock,a,H0)
    rows=[];ticks=[]
    for t in clock:
        c,s=design(A,t,a,terms,q,gq,hq,hg,span,H0,H[0],mass[0],float(abs(mass-mass[0]).max()+1e-6))
        rows.append(s);ticks.append(np.rint(DEN*c).astype(np.int64))
    return a,terms,clock,np.stack(ticks),rows,q,gq


def compare(A,a,terms,clock,ticks,q,times,gains,feet=False):
    zeros=A.query(0.,q)[1];H=zeros@zeros.swapaxes(-1,-2)
    record=np.zeros((len(gains),5));locations=np.zeros((len(gains),3,3))
    for t in times:
        state=A.query(t,q);v=physical_clock(ticks,t,clock)
        for j,beta in enumerate(gains):
            Y,T,n,N=evaluate(*state,a,terms,beta*v)
            error=spectrum(T,H)[0];p=np.argmax(error,axis=0)
            vals=list(error[p,np.arange(2)]);sites=list(p)
            k,ix=focal(T,N,limit=1);vals.append(float(A.r*np.sqrt(k[0])));sites.append(ix[0])
            for k0,val in enumerate(vals):
                if val>record[j,k0]:record[j,k0]=val;locations[j,k0]=np.r_[t,q[sites[k0]]]
            if feet:
                b=nearby_feet(Y,n,A.r);record[j,3:]=np.maximum(record[j,3:],b)
    return record,locations


def main():
    ctx.prec=176;o=Path('world');o.mkdir(exist_ok=True);A=Seed(Path('previous'))
    a,terms,clock,ticks,rows,q,gq=build(A)
    if np.any(ticks[0]):raise ArithmeticError('changed the reference initial metric')
    hard=check_finite_differences();registered=audit(A,a,terms)
    bounds=np.array([2/((d-1)*w) for _,w,d,_ in terms]);L=np.abs(ticks)@bounds/DEN
    if L.max()>=.551:raise ArithmeticError('failed conormal branch bound')
    g=[0.,1.,.5,.25,.125,.0625,.03125];D=A.diameter_cap
    loss=sum(arb(abs(int(v)))/(DEN*(t[2]-1)) for v,t in zip(ticks[-1],terms))
    signs=[[str(((u-arb(beta)*loss)/D).lower()) for u in A.signed_abs] for beta in g]
    img=[str((A.image-arb(beta)*loss).lower()) for beta in g]
    wtime=np.unique(np.r_[clock,A.ts[::4],(np.arange(29)+.391)/29]);work,wa=compare(A,a,terms,clock,ticks,q,wtime,g)
    candidates=[0]+[i for i in range(1,len(g)) if work[i,:2].max()<work[0,:2].max()-1e-8 and min(map(arb,signs[i]))>arb(3)/10 and arb(img[i])>0]
    ht=np.unique(np.r_[clock,A.ts[::2],(np.arange(31)+.607)/31]);hg=(47,51);hq=points(hg)
    har=[];mass=[];area=[]
    for t in ht:
        state=A.query(t,hq);v=physical_clock(ticks,t,clock);hrow=[];mrow=[];arow=[]
        for j in candidates:
            new=evaluate(*state,a,terms,g[j]*v);P=Periods(new[1].reshape(*hg,2,3));hrow.append(P.H);mrow.append(positive_mass(new));arow.append(float(P.density.mean()))
        har.append(hrow);mass.append(mrow);area.append(arow)
    har=np.asarray(har);mass=np.asarray(mass);area=np.asarray(area)
    stats={i:[float(distances(har[:,j],har[0,j]).max()),*period_record(har[:,j],ht,A.ts),float(abs(mass[:,j]-mass[0,j]).max()),float(abs(np.log(area[:,j]/area[0,j])).max())] for j,i in enumerate(candidates)}
    ids=[0]+sorted([i for i in candidates[1:] if stats[i][0]<=stats[0][0]+2e-7],key=lambda i:work[i,:2].max())[:3]
    hq=unique_rows(np.vstack((A.B.qh,gq,points((57,61),.771),wa.reshape(-1,3)[:,1:])))
    ht=np.unique(np.r_[A.ts,clock,(np.arange(67)+.571)/67,.0004380943670345601]);held,ha=compare(A,a,terms,clock,ticks,hq,ht,[g[i] for i in ids])
    fq=unique_rows(np.vstack((points((43,47),.421),gq[::2],ha.reshape(-1,3)[:,1:])))
    valid=[k for k in range(1,len(ids)) if held[k,:2].max()<held[0,:2].max()-1e-8 and held[k,2]<1]
    geo={}
    if valid:
        book,_=compare(A,a,terms,clock,ticks,fq,ht,[g[ids[j]] for j in valid],feet=True)
        for k,row in zip(valid,book):geo[ids[k]]=row[2:].tolist()
    ok=[k for k in valid if max(geo[ids[k]])<1.]
    selected=ids[min(ok,key=lambda k:held[k,:2].max())] if ok else 0
    np.savez_compressed(o/'physical_position_and_conormal_terms_on_the_one_eighth_integrated_torus.npz',axis=a,centers=[t[0] for t in terms],widths=[t[1] for t in terms],degrees=[t[2] for t in terms],directions=[t[3] for t in terms],ticks=ticks,clock=clock,denominator=DEN,selected=g[selected])
    rec=dict(parent=48532695219,continuous_embedding=[coefficient_certificate(ticks,terms,arb(beta)) for beta in g],actual_material_and_TN=registered,test_surface_all_columns=hard,transversality=float(L.max()),selected=selected,gains=g,terms=terms,fits=rows,work=work.tolist(),held_ids=ids,held=held.tolist(),locations=ha.tolist(),period_positive_mass_area=stats,feet=geo,loss=str(loss),signed=signs,image=img,diameter=str(D),times_and_sites=[len(ht),len(hq),len(fq)])
    report(o,'the_actual_one_eighth_world_after_a_position_dependent_change_of_the_physical_gauss_map.json',rec)
    print('accepted physical conormal change',selected,'full spectral and focal extrema',held.tolist(),'foot tests',geo,'period and positive mass',stats,'signed motions',signs,'image',img,flush=True)


if __name__=='__main__':main()

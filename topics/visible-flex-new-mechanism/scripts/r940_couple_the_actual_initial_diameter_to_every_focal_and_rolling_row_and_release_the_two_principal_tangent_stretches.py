"""Use the actual endpoint-diameter derivative in every rolling and focal row of a supported torus update."""
from inspect import getsource
import numpy as np
import r940_separate_both_finite_loewner_sides_on_the_actual_supported_torus_while_repairing_new_geometry_contacts as finite

joint=finite.joint;base=joint.base;critical=joint.critical
def set_radius(r):
    r=float(r);base.RADIUS=r;critical.R=r;joint.R=r
def coupled_direction(H,F,B,rmsg):
    text=getsource(joint.setup_direction)
    needle="    scope=dict(base.__dict__"
    extra="""    rep("    single(np.r_[np.arange(ns),nZ],np.r_[2*np.asarray(mag[0],float),D0],D_LIMIT-D0-1e-9)","    # The actual radius follows the new initial diameter.")
    rep("    single([nZ],[-D0/2],motion-3*D_LIMIT/10-1e-9)","    # Both signs of the true initial dilation enter the macro inequalities.")
    rep("lim=max(RADIUS**-2,abs(K).max()+2e-10)","lim=RADIUS**-2")
    rep("    matrices=[];values=[];ks,frac=splines(t)", 
        "    matrices=[];values=[];ks,frac=splines(t)\\n    dR=np.zeros(n);dR[:ns]=np.asarray(mag[0],float)/10;dR[nZ]=float(Fraction(ep['global_D0_upper']))/10")
    rep("sparse.csr_matrix((len(z),D.start))","sparse.csr_matrix(np.broadcast_to(2*lim*dR[:D.start]/RADIUS,(len(z),D.start)))")
    rep("        val[2*count:]-=1.", "        J[2*count:]+=(val[2*count:]/RADIUS)[:,None]*dR[None,:]\\n        val[2*count:]-=1.")
"""
    if text.count(needle)!=1:raise ValueError("shared direction assembly changed")
    scope=dict(joint.__dict__);exec(text.replace(needle,extra+needle),scope)
    return scope["setup_direction"](H,F,B,rmsg)
def add_principal_columns(w,H,z,t,q,ids):
    centers,linear,second,normal,radius,translations=q
    M=base.KNOTS;knot_ids=[int(np.argmin(abs(t-k/(M-1)))) for k in range(M)]
    chosen=ids[:6];nn=2*len(chosen);C=np.empty((M,nn,3));A=np.zeros((M,nn,3,3));B=np.zeros_like(A);N=C.copy()
    for k,ti in enumerate(knot_ids):
        Y=w[ti,chosen];T,G,n,II,_,_=base.shape(Y)
        h=H[chosen,0];ev,dirs=base.spectral(G,np.linalg.inv(np.linalg.cholesky(h)))
        for j in range(len(chosen)):
            pin=T[j].T@np.linalg.inv(G[j]);S=pin@II[j]@pin.T
            for side in range(2):
                l=2*j+side;C[k,l]=Y[j,0];N[k,l]=n[j]
                world=dirs[j,:,side]@T[j];world/=np.linalg.norm(world)
                stretch=np.clip(-.5*np.log(ev[j,side]),-.15,.15)
                a=stretch*np.outer(world,world);A[k,l]=a
                B[k,l]=a@S+S@a+.5*a@S@a
    return (np.concatenate((centers,C),axis=1),np.concatenate((linear,A),axis=1),np.concatenate((second,B),axis=1),
            np.concatenate((normal,N),axis=1),np.r_[radius,np.ones(nn)*.98],
            np.concatenate((translations,np.zeros_like(C)),axis=1))
def check_radius_differential(w,y,a,ss,mag,ep,o,x):
    r=float(joint.Q(ep["global_D0_upper"])/10)
    dr=(float(joint.Q(ep["global_D0_upper"]))*ss[0]+np.dot(np.asarray(mag[0],float),a[0]))/10
    t=len(w)//3;old=w[t];delta=y[t]
    cuts=o[t][:2]+x[t][:2];ids=np.unique([v for row in cuts for v in row[1:3]]).astype(int)
    Y=old[ids];D=delta[ids];_,_,N,_,k,V=base.shape(Y)
    dg,db=base.projection(Y,D,N)
    deriv=(dr*np.abs(k)+r*np.sign(k)*(base.contractions(db,V)-k*base.contractions(dg,V)))
    dc=critical.derivative(Y,D,N,ids,cuts)+dr*np.array([v[0] for v in cuts])/r
    def price(z):
        U=Y+z*D;T,_,n,_,k,_=base.shape(U);li={i:j for j,i in enumerate(ids)}
        r1=r+z*dr;P=U[:,0];v=[]
        for _,i,j,op in cuts:
            i,j=li[i],li[j];l=P[j]-P[i]
            v.append(r1*critical.opposite(P,n,np.array([i]),np.array([j]))[0] if op else 2*r1*abs(l@n[i])/(l@l))
        return r1*abs(k),np.array(v)
    h=2e-5;f,p=price(h);g,q=price(-h)
    mask=(np.ptp(k,axis=1)>1e-5)[:,None]&(abs(k)>1e-5)
    a=float(np.max(abs((f-g)[mask]/(2*h)-deriv[mask]))) if mask.any() else 0.
    b=float(np.max(abs((p-q)/(2*h)-dc)))
    if max(a,b)>2e-5:raise ArithmeticError(("complete physical/radius derivative",a,b,dr))
    return dict(radius_derivative=dr,finite_focal_direction_error=a,finite_rolling_directions_error=b)
def dynamic_endpoint(a,s,mag,li,ep,radii):
    out=finite.endpoint(a,s,mag,li,ep);q=joint.Q
    values=np.array([[q.from_float(float(x)) for x in row] for row in a],dtype=object)
    deltas=(mag*np.abs(values)).sum(axis=1)
    si,st=[q.from_float(float(s[i])) for i in (0,-1)]
    D=q(ep["global_D0_upper"]);E=q(ep["global_image_motion_lower"]);M=q(out["material_lower"])
    diameter_of_support=2*max(q.from_float(float(u)) for u in radii)
    # A parent chord longer than any one support diameter sees each bump at at most one of its two ends.
    if D+2*E<=diameter_of_support:raise ArithmeticError("terminal diameter witnesses might lie in one support")
    small=diameter_of_support*(1+si)+2*deltas[0]
    newD=(1+si)*D+deltas[0]
    end=(1+st)*(D+2*E)-deltas[-1];newE=(end-newD)/2
    out.update(D0_upper=str(newD),image_lower=str(newE),terminal_diameter_lower=str(end),
               initial_short_chord_upper=str(small),maximum_single_support_diameter=str(diameter_of_support))
    out["certified"]=bool(small<=newD and M>=3*newD/10 and newE>0 and q(out["ambient_Lip_upper"])<1)
    return out
def install_dynamic(w,H,F,t,q,R,bank,work,ep):
    additional,rhs=finite.support_rows(w,H,F,t,q,R,bank)
    from scipy import sparse
    from scipy.optimize import linprog
    def solve(obj,**kw):
        n=len(obj);ns=q[0].shape[1];nk=base.KNOTS;end=nk*ns
        D=float(joint.Q(ep["global_D0_upper"]));M=float(joint.Q(ep["global_material_motion_lower"]));E=float(joint.Q(ep["global_image_motion_lower"]))
        mag,_=critical.sizes(q[:6]);m0=np.asarray(mag[0],float);m1=np.asarray(mag[-1],float)
        cap=D-2*float(np.max(q[4]));C=np.zeros((4,n));C[:2,:ns]=.3*m0
        C[:2,end]=[(.3+.5)*D,(.3-.5)*D];C[:2,end+nk-1]=max(0.,D-2*M)/2
        C[2,:ns]=m0/2;C[2,(nk-1)*ns:end]=m1/2;C[2,end]=D/2;C[2,end+nk-1]=-(D+2*E)/2
        C[3,:ns]=m0;C[3,end]=-cap
        kw["A_ub"]=sparse.vstack((kw["A_ub"],additional,sparse.csr_matrix(C)),format="csr")
        kw["b_ub"]=np.r_[kw["b_ub"],rhs,M-.3*D-1e-9,M-.3*D-1e-9,E-1e-9,cap-1e-9]
        kw["bounds"]=list(kw["bounds"]);kw["bounds"][end]=(-.004,.004);kw["bounds"][end+nk-1]=(0.,.012)
        kw["options"]={**kw["options"],"time_limit":420.}
        return linprog(obj,**kw)
    work.__globals__["linprog"]=solve
    return additional,rhs
def build_stage():
    s=getsource(finite.stage)
    def sub(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError(("fixed exchange stage changed",old))
        s=s.replace(old,new)
    sub("    centers,mids,C,A,B,n,r=base.make_templates", "    radius=float(joint.Q(ep['global_D0_upper'])/10);set_radius(radius)\n    centers,mids,C,A,B,n,r=base.make_templates")
    sub("    q=(*q,w[grid,:2,0].copy())","    q=add_principal_columns(w,h,z,t,q,mids)\n    q=(*q,w[grid,:2,0].copy())")
    sub("solver=joint.setup_direction(h,F,basis,gradient)","solver=coupled_direction(h,F,basis,gradient)")
    sub("money=endpoint(aa,ss,mag,li,ep)", "money=endpoint(aa,ss,mag,li,ep,q[4])")
    sub("    for turn in range(3):","    for turn in range(3):\n        set_radius(radius)")
    sub("y=w+alpha*dW;hh=h+alpha*dH;ll,ff,oo,xx=base.extrema(y,hh)",
        "rtrial=float(joint.Q(money['D0_upper'])/10);set_radius(rtrial)\n            y=w+alpha*dW;hh=h+alpha*dH;ll,ff,oo,xx=base.extrema(y,hh)")
    sub("        dH=joint.delta_metric", "        violation=float(max(0.,-a.min()))\n        if violation>3e-8:raise ArithmeticError(('nonnegative physical cone',violation))\n        report['amplitudes_projected_to_nonnegative']=violation\n        a=np.maximum(a,0.)\n        dH=joint.delta_metric")
    sub("        rec=dict(exchange_round=turn","        report['radius_differential_audit']=check_radius_differential(w,dW,a,s,mag,ep,o,x)\n        rec=dict(exchange_round=turn")
    sub("            if alpha in (1.,.5):","            if alpha in (1.,.5):\n                set_radius(radius)")
    sub("            dv=debt(st)","            pred=radius+(float(ep['global_D0_upper_num'])*ss[0]+np.dot(np.asarray(mag[0],float),aa[0]))/10\n            if abs(pred-rtrial)>2e-13:raise ArithmeticError(('actual radius derivative',pred,rtrial))\n            dv=debt(st)")
    s=s.replace("float(ep['global_D0_upper_num'])","float(joint.Q(ep['global_D0_upper']))")
    sub("k<1/joint.R**2","k<1/rtrial**2")
    sub("trial=dict(alpha=alpha,actual=st,","trial=dict(alpha=alpha,actual=st,working_radius_upper=rtrial,")
    scope=dict(finite.__dict__,install=install_dynamic,endpoint=dynamic_endpoint,set_radius=set_radius,add_principal_columns=add_principal_columns,coupled_direction=coupled_direction,check_radius_differential=check_radius_differential)
    exec(s,scope);return scope["stage"]
def main():
    from pathlib import Path
    import json
    name="radius-coupled-two-sided-spectral-and-principal-physical-steps-on-the-actual-torus"
    parent=json.loads(base.file("parent",".json").read_text())
    if not parent["complete"]:raise ValueError("actual finite-support parent did not complete")
    if parent["accepted"]:
        with np.load(base.file("parent",".npz")) as d:w,h,z,t=[d[k] for k in ("final_six","final_common_two","material","phases")]
    else:
        with np.load(base.file("bank",".npz")) as d:
            w,h,z=[d[k] for k in ("registered_six","common_two","material")];t=d["phase_numerator_768"]/768
    ep=parent["endpoint_certificate"];r=joint.Q(ep["D0_upper"])/10
    set_radius(r);base.geometric_pairs=critical.critical_pairs;base.pair_grad=critical.derivative;base.template=joint.template
    lr,fc,o,x=base.extrema(w,h);evolve=build_stage();n=0;layers={}
    result=dict(complete=False,accepted=0,parent_accepted=parent["accepted"],initial_radius=str(r),initial=base.stats(lr,fc,o,x),history=[])
    def save():
        Path(name+".json").write_text(json.dumps(result,indent=2))
        if n:
            p=Path(name+".partial.npz");np.savez_compressed(p,final_six=w,final_common_two=h,material=z,phases=t,**layers);p.replace(name+".npz")
    save()
    for j in range(2):
        records,win=evolve(w,h,z,t,joint.data(ep),lr,fc,o,x)
        result["history"].append(dict(exchange=records,selected=None))
        if win is None:save();break
        rec,w,h,lr,fc,o,x,aux=win;ep=rec["endpoint_certificate"]
        for k,v in aux.items():layers["stage_"+str(j)+"_"+k]=v
        result["history"][-1]["selected"]=rec;n+=1;result["accepted"]=n;save()
    result.update(complete=True,final=base.stats(lr,fc,o,x),endpoint_certificate=ep,final_radius=str(joint.Q(ep["D0_upper"])/10));save()
    print("COMPLETE COUPLED ACTUAL RADIUS AND INDEPENDENT PRINCIPAL DIRECTIONS",n,result["final"],result["final_radius"],flush=True)
if __name__=="__main__":
    main()

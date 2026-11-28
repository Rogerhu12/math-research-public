#!/usr/bin/env python3
"""Actual R794 degenerate Gauss-Codazzi and spatial Gauss-Weingarten march on fixed negative cells of BOTH roll entrances."""
import numpy as np
import r794_negative_cells_and_full_central_shooting as neg
from r742_tilted_disk_two_jets import J
g=neg.g
WIDTH=.132
def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)
def frame(a,b):
    t=a/norm(a)[...,None];n=np.cross(a,b);n=n/norm(n)[...,None]
    return np.stack((t,np.cross(n,t),n),axis=-1)

def rigid(s,us,sign,model):
    ss,uu=np.meshgrid(s,us);ch="preband"+("+" if sign==1 else "-")
    j=g.chart_jet(ch,ss,uu,0.,model.o)
    start=g.chart_jet("cylinder",s,s*0+sign*g.B,0.,model.o)
    actual=model.evaluate("cylinder",s,s*0+sign*g.B)
    R=frame(actual[:,1],actual[:,2])@np.swapaxes(frame(start[:,1],start[:,2]),-1,-2)
    value=actual[:,0]+np.einsum("nij,unj->uni",R,j[:,:,0]-start[:,0])
    return j,actual,R,value

def forms(f):
    a,b=f[...,1,:],f[...,2,:];cr=np.cross(a,b);area=norm(cr);n=cr/area[...,None]
    g11,g12,g22=dot(a,a),dot(a,b),dot(b,b)
    gram=np.stack((g11,g12,g12,g22),axis=-1).reshape(g11.shape+(2,2));inv=np.linalg.inv(gram)
    ns=[];gs=[]
    for i in (3,4,5):
        d=f[...,i,:];ns.append(dot(d,n));gs.append(np.einsum("...ij,...j->...i",inv,np.stack((dot(d,a),dot(d,b)),axis=-1)))
    return n,np.stack(ns,axis=-1),np.stack(gs,axis=-2),inv,gram

def source_h(s,u,order):
    q,n=g.wall.parts(J(s,s=1.),order)
    v=np.hypot(q[0].s,q[1].s)
    k=-(q[0].ss*n[0].v+q[1].ss*n[1].v)/v**2
    hh=g.slope(q[0]).v;xx=(n[0].v-hh*n[1].v)/np.sqrt(1-hh**2)
    hnorm=xx*xx+n[1].v*n[1].v
    w=np.pi*u/g.E;si=np.sin(w);al=.005*si**3*np.cos(w);co=np.cos(al)
    quotient=.005*(np.pi/g.E)**3*np.sinc(u/g.E)**2*(3-4*si**2)
    d=g.meridians(J(u),0.,order)[1].v
    h2=-k[None,:]*v[None,:]**2*(1-d[:,None]*k[None,:])*(quotient*co)[:,None]/(co[:,None]**2*hnorm[None,:]+np.sin(al)[:,None]**2)
    if np.any(h2<=0):raise ArithmeticError("outside real negative intrinsic cell")
    return np.sqrt(h2)

def conn(w,ga,ls,lu):
    a=(w[0]+w[1])/2;b=(w[0]-w[1])/2
    f=ga[:,1,0]+(ga[:,1,1]-ga[:,0,0])*a-ga[:,0,1]*(a*a-b*b)
    j=ga[:,2,0]+(ga[:,2,1]-ga[:,1,0])*a-ga[:,1,1]*(a*a-b*b)
    return j-w*f+np.array([b*(lu-w[0]*ls),-b*(lu-w[1]*ls)])

def advance_w(w,i,s,u,h,gamma,ls,lu):
    du=u[i+1]-u[i]
    val=np.stack([np.interp(s+du*w[1-j],s,w[j]) for j in range(2)])
    out=val+du*conn(w,gamma[i],ls[i],lu[i])
    b=(val[0]-val[1])/2
    return out+np.array([b,-b])*(du/u[i])

def kg_rhs(sv,ga,inv,m,n):
    pos,a,b,unitn=np.moveaxis(sv,1,0)
    ha=ga[:,1,0,None]*a+ga[:,1,1,None]*b+m[:,None]*unitn
    hb=ga[:,2,0,None]*a+ga[:,2,1,None]*b+n[:,None]*unitn
    w=np.einsum("nij,nj->ni",inv,np.column_stack((m,n)))
    return np.stack((b,ha,hb,-w[:,0,None]*a-w[:,1,None]*b),axis=1)

def march(name,s,u,sign,model):
    f,center,R,rig=rigid(s,u,sign,model)
    n0,II,ga,inv,gram=forms(f);h=source_h(s,u,model.o)
    ls=np.gradient(np.log(h),s,axis=1,edge_order=2);lu=np.gradient(np.log(h),u,axis=0,edge_order=2)
    # All forms here use the outward meridian u, including the negative physical end.
    cent=center.copy();cent[:,2]*=sign;cent[:,4]*=sign
    n,b0,_,_,gc=forms(cent);l,m,nn=b0.T;l0=II[...,0]
    datum=float(np.max(abs(gc-gram[0])));gauss=float(np.max(abs(l*nn-m*m)))
    raw=rig.copy();record={"cell":name,"side":sign,"angular_nodes":len(s),"outward_nodes":len(u),
        "s_bounds":[s[0],s[-1]],"fixed_domain_u":[u[0],u[-1]],"initial_Gram_coordinate_max":datum,
        "initial_Gauss_det_b_max":gauss,"initial_abs_L_min":float(np.min(abs(l))),
        "initial_reference_abs_L_min":float(np.min(abs(l0))),"initial_h_min":float(np.min(h)),
        "complete_native_march":False,"domain_reached":0.,"native_error":None}
    ref=np.stack((rig,np.einsum("nij,unj->uni",R,f[:,:,1]),np.einsum("nij,unj->uni",R,f[:,:,2]),
              np.einsum("nij,unj->uni",R,n0)),axis=2)
    active=np.stack((center[:,0],cent[:,1],cent[:,2],n),axis=1)
    if np.any(l==0) or np.any(l0==0) or not np.isfinite(l).all():
        record["native_error"]="zero or nonfinite actual incoming L";return raw,record
    a0=m/l;src=h[0]/l;w=np.stack((a0,a0))
    pref=u[:,None]*h;ar=II[:,:,1]/l0;br=pref/l0
    wr=np.stack((ar+br,ar-br),axis=1);maxedge=0.;maxframe=0.;maxspeed=0.;maxcalc=0.
    current_m,current_n=m,m*m/l
    for i in range(len(u)-1):
        try:
            du=u[i+1]-u[i]
            with np.errstate(over="raise",invalid="raise",divide="raise"):
                if not i:
                    ds=np.gradient(w[0],s,edge_order=2);dsr=np.gradient(wr[0,0],s,edge_order=2)
                    v=w+du*(w*ds+conn(w,ga[0],ls[0],lu[0])+np.array([src,-src]))
                    sr=h[0]/l0[0]
                    vr=wr[0]+du*(wr[0]*dsr+conn(wr[0],ga[0],ls[0],lu[0])+np.array([sr,-sr]))
                else:
                    v=advance_w(w,i,s,u,h,ga,ls,lu);vr=advance_w(wr[i],i,s,u,h,ga,ls,lu)
                wn=wr[i+1]+(v-vr);b=(wn[0]-wn[1])/2
                if np.any(b==0.) or np.any(np.sign(b)!=np.sign(l)):
                    raise ArithmeticError("nonzero finite L continuation lost on a sampled negative cell")
                a=(wn[0]+wn[1])/2;L=pref[i+1]/b;M=a*L;N=(a*a-b*b)*L
                # Difference from the true rigid image of the initial roll cancels its discretization.
                old=kg_rhs(active,ga[i],inv[i],current_m,current_n)-kg_rhs(ref[i],ga[i],inv[i],II[i,:,1],II[i,:,2])
                pred=ref[i+1]+active-ref[i]+du*old
                nex=kg_rhs(pred,ga[i+1],inv[i+1],M,N)-kg_rhs(ref[i+1],ga[i+1],inv[i+1],II[i+1,:,1],II[i+1,:,2])
                now=ref[i+1]+active-ref[i]+du/2*(old+nex)
                if not np.isfinite(now).all():raise ArithmeticError("nonfinite spatial frame")
                if np.max(abs(now))>1e8:raise ArithmeticError("spatial reconstruction left finite numerical range 1e8")
                newg=np.stack((dot(now[:,1],now[:,1]),dot(now[:,1],now[:,2]),dot(now[:,2],now[:,2])),axis=-1)
                expected=gram[i+1][:,(0,0,1),(0,1,1)]
                maxframe=max(maxframe,float(np.max(abs(newg-expected))))
                maxedge=max(maxedge,float(np.max(abs(wn[:,[0,-1]]-wr[i+1][:,[0,-1]]))))
                maxspeed=max(maxspeed,float(np.max(abs(wn))))
                maxcalc=max(maxcalc,float(np.max(abs(np.gradient(now[:,0],s,axis=0,edge_order=2)-now[:,1]))))
                w,active,current_m,current_n=wn,now,M,N;raw[i+1]=now[:,0]
                record["domain_reached"]=u[i+1]
        except (FloatingPointError,ArithmeticError,ValueError) as exc:
            record["native_error"]=str(exc)
            # Continue returning a full registered physical meridian after the native PDE failure:
            # the last measured spatial offset is transported; the enclosing smooth blend charges it.
            raw[i+1:]+=raw[i]-rig[i]
            break
    record.update(complete_native_march=record["native_error"] is None,boundary_invariant_leak=maxedge,
         max_coordinate_Gram_frame=maxframe,max_abs_characteristic_speed=maxspeed,max_position_s_minus_frame=maxcalc)
    return raw,record

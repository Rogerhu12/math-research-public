"""Metric, both projected developments, and the unfitted true spatial gate of one frozen word."""
import numpy as np
from r1028_registered_two_height_annulus import A,B,GATE,LOG,TAU,rot_y,physical_breaks,end_chord
from r1028_two_chart_gram_inverse import Model,physical,relop


def circular_primitive(f):
    n=f.shape[1];coeff=np.fft.rfft(f,axis=1)
    freq=np.arange(coeff.shape[1]);div=np.where(freq==0,1.,freq).reshape((1,len(freq))+(1,)*(f.ndim-2))
    coeff=coeff/(1j*div);coeff[:,0]=0.
    if n%2==0:coeff[:,-1]=0.
    return np.fft.irfft(coeff,n=n,axis=1)


def extremum(values,r,q):
    i,j=np.unravel_index(np.nanargmax(values),values.shape)
    return dict(value=float(values[i,j]),r=float(r[i]),psi=float(q[j]))


def true_charts(tile,z):
    d=tile.d;j=tile.jets(z);p,pr,E=tile.profile(z)
    r=tile.r[:,None];psi=tile.q[None,:]
    result={};gate_fields={}
    for name,Q,valid in (("left",rot_y(d.theta),tile.r<=GATE*(1+1e-14)),
                         ("right",np.eye(3),tile.r>=GATE*(1-1e-14))):
        jl=j[valid]@Q;rv=r[valid];ev=E[valid,None];pv=p[valid,None];pp=pr[valid,None]
        Z,Zr,Zs,Zrr,Zrs,Zss=(jl[:,:,k,2] for k in range(6))
        eq2=rv*rv-Zs*Zs;det=ev*eq2-rv*rv*Zr**2
        record=dict(radial_nodes=int(valid.sum()),angular_nodes=len(tile.q),minimum_projected_angular_square=float(np.min(eq2)),
                    minimum_projection_determinant=float(np.min(det)),height_min=float(np.min(Z)),height_max=float(np.max(Z)))
        ag=pv*pp/ev;K=ag/(rv*ev)
        dar=((Zrr-ag*Zr)*(Zss+rv*Zr/ev)-(Zrs-Zs/rv)**2)/(ev*rv**2)-K*(1-Zr**2/ev-Zs**2/rv**2)
        record["darboux"]=extremum(abs(dar),rv[:,0],tile.q)
        if np.min(eq2)<=0 or np.min(det)<=0:
            record["status"]="actual height projection not a regular positive chart"
            result[name]=record;continue
        e=np.sqrt(eq2);aa=-Zs*Zr/e;bb=np.sqrt(det)/e
        es=-Zs*Zss/e;er=(rv-Zs*Zrs)/e
        aas=-(Zss*Zr+Zs*Zrs)/e+Zs*Zr*es/e**2
        bbs=(-Zr*Zrs-aa*aas)/bb
        os=(er-aas)/bb;orr=(aa*os-bbs)/e
        al=psi+circular_primitive(os-os.mean(axis=1,keepdims=True))
        nc=np.stack((np.cos(al),np.sin(al)),axis=-1)
        tc=np.stack((-np.sin(al),np.cos(al)),axis=-1)
        vel=e[...,None]*tc;physical_r=aa[...,None]*tc+bb[...,None]*nc
        dev=circular_primitive(vel)+jl[:,:,0,:2].mean(axis=1,keepdims=True)
        record.update(status="full physical height chart",turn_period_max=float(np.max(abs(os.mean(axis=1)-1))*TAU),
                      vector_translation_period_max=float(np.max(np.linalg.norm(vel.mean(axis=1),axis=-1))*TAU),
                      developed_position_vs_frozen=float(np.max(np.linalg.norm(dev-jl[:,:,0,:2],axis=-1))),
                      developed_radial_vs_frozen=float(np.max(np.linalg.norm(physical_r-jl[:,:,1,:2],axis=-1))),
                      developed_angular_vs_frozen=float(np.max(np.linalg.norm(vel-jl[:,:,2,:2],axis=-1))),
                      angular_connection_absmax=float(np.max(abs(os))),radial_connection_absmax=float(np.max(abs(orr))))
        ig=int(np.argmin(abs(rv[:,0]-GATE)))
        if abs(rv[ig,0]-GATE)<1e-11:
            gate_fields[name]=(jl[ig],dev[ig],physical_r[ig])
        result[name]=record
    if len(gate_fields)==2:
        l,px,vr=gate_fields["left"];h=gate_fields["right"][0]
        c,s=np.cos(d.theta),np.sin(d.theta)
        result["actual_projected_gate_height"]=float(np.max(abs(h[:,0,2]-c*l[:,0,2]-s*px[:,0])))
        result["actual_projected_gate_radial"]=float(np.max(abs(h[:,1,2]-c*l[:,1,2]-s*vr[:,0])))
        result["stored_gate_all_six_world_jets"]=np.max(np.linalg.norm(l@rot_y(d.theta).T-h,axis=-1),axis=0).tolist()
    else:result["gate_error"]="one of the actual projected charts unavailable at its cut"
    return result


def grid(d,nr,nq):
    x=np.unique(np.r_[np.linspace(0,1,int(nr)),.5,d.knots,d.spec["ramp"],1-d.spec["ramp"]])
    return d.tile(np.unique(np.r_[A*np.exp(LOG*x),physical_breaks()]),TAU*np.arange(int(nq))/int(nq))


def meridians(d,z,radial,angular,original=None):
    # Independent positive Gauss nodes between every true B-spline and profile joint.
    rr=np.unique(np.r_[radial,physical_breaks()]);v,w=np.polynomial.legendre.leggauss(7)
    half=np.diff(rr)/2
    nodes=((rr[:-1]+rr[1:])[:,None]/2+half[:,None]*v).ravel()
    weights=(half[:,None]*w).ravel()
    target=end_chord(d.theta);_,_,E=d.profile(nodes,z)
    design=float(weights@np.sqrt(E))
    def lengths(dd,zz):
        vals=[]
        for q in np.array_split(angular,max(1,(len(angular)+23)//24)):
            tile=dd.tile(nodes,q)
            fr=tile.base[...,1,:]+tile.linear(zz,(1,))[...,0,:]
            vals.extend((weights@np.linalg.norm(fr,axis=-1)).tolist())
        vals=np.asarray(vals);i=int(np.argmin(vals));ell=float(vals[i])
        return dict(minimum=ell,maximum=float(np.max(vals)),minimizing_psi=float(angular[i]),minimum_minus_required=ell-target,
                    necessary_relative_gram_lower_estimate=max(0.,(target/ell)**2-1))
    return dict(required_maximum_end_chord=target,initial=lengths(d,z),original=lengths(*original) if original is not None else None,
          rotational_design_length=design,rotational_design_minus_required=design-target,
          radial_gauss_nodes=len(nodes),angular_labels=len(angular),scope="finite quadrature evaluation; exact necessary inequality holds for the continuous lengths")


def measure(d,z,nr,nq,phases,original=None):
    t=grid(d,nr,nq);g0=physical(t.jets(z))[3];p,pr,E=t.profile(z)
    fixed_g0=g0 if original is None else physical(original[0].tile(t.r,t.q).jets(original[1]))[3]
    rr=t.r[:,None];design=np.stack(np.broadcast_arrays(E[:,None]+0*g0[...,0],0*g0[...,1],rr*rr+0*g0[...,2]),axis=-1)
    try:charts=true_charts(t,z)
    except Exception as exc:charts={"error":type(exc).__name__,"message":str(exc)}
    facts=dict(charts=charts,phase_columns=["alpha","whole_true_F0_relative_gram","annulus_principal_absmax",
          "annulus_area_ratio_min","rotation_design_relative_gram","true_rr_relative","true_rs_relative","true_ss_relative","frozen_original_F0_relative_gram"],
          phases=[],errors=[],worst=None,radial_count=len(t.r),angular_count=len(t.q))
    try:facts["all_phase_endpoint_lengths"]=meridians(d,z,t.r,t.q,original)
    except Exception as exc:facts["all_phase_endpoint_lengths"]={"error":type(exc).__name__,"message":str(exc)}
    for alpha in phases:
        try:
            j=d.tile(t.r,t.q-alpha).jets(z)
            _,area,_,g,k,_=physical(j)
            op=relop(g,g0);raw=g-g0;e=extremum(op,t.r,t.q)
            e["alpha"]=float(alpha)
            if facts["worst"] is None or e["value"]>facts["worst"]["value"]:facts["worst"]=e
            factors=np.stack((g0[...,0],np.sqrt(g0[...,0]*g0[...,2]),g0[...,2]),axis=-1)
            facts["phases"].append([float(alpha),e["value"],float(np.max(abs(k))),float(np.min(area/(rr*np.sqrt(E[:,None])))),
                      float(np.max(relop(g,design))),*np.max(abs(raw)/factors,axis=(0,1)).tolist(),float(np.max(relop(g,fixed_g0)))])
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            facts["errors"].append(dict(alpha=float(alpha),error=type(exc).__name__,message=str(exc)))
    facts["phase_count"]=len(phases);facts["successful_phases"]=len(facts["phases"])
    if facts["phases"]:
        a=np.asarray(facts["phases"])
        facts["extrema"]={name:float((np.min if i==3 else np.max)(a[:,i])) for i,name in enumerate(facts["phase_columns"]) if i}
    else:facts["extrema"]={}
    return facts

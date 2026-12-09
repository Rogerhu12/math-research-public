"""Joint pole-amplitude and six-control minimax prediction of the actual compact field.
Only full corrected candidates with an independent Cartesian gate may be accepted.
The finite radius used in the merit remains a steering proxy, not a diameter certificate.
"""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.linalg import lu_factor,lu_solve
from scipy.optimize import linprog
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import real_height_jets,independently_audit

def tensor_samples(P,z,nt=160):
    y=P.y;s=P.s;r=np.sqrt(s);m,ms=P.material(z[-1]);jet=real_height_jets(P,z,nt)
    ry=-2*y**3/r;ryy=-6*y*y/r-4*y**6/r**3
    hy=2*m;hyy=-8*m*y**3*ms
    e=ry*ry+hy*hy;ep=2*ry*ryy+2*hy*hyy
    zy=hy[:,None]+jet["uy"];zt=jet["ut"]
    Hyy=ry[:,None]**2-2*hy[:,None]*jet["uy"]-jet["uy"]**2
    Htt=s[:,None]-zt*zt;Hyt=-zy*zt
    det=Hyy*Htt-Hyt*Hyt;nu=np.sqrt(det/(e*s)[:,None])
    a=(hyy[:,None]+jet["uyy"]-ep[:,None]/(2*e[:,None])*zy)/(e[:,None]*nu)
    b=(jet["uyt"]-(ry/r)[:,None]*zt)/(np.sqrt(e*s)[:,None]*nu)
    c=(jet["utt"]+(r*ry/e)[:,None]*zy)/(s[:,None]*nu)
    gy=np.linspace(0,1,4097);gs=(1-gy)*(1+gy)*(1+gy*gy)
    gm=P.profile.mass(gy)*np.exp(z[-1]*gs*(1-gs))
    if np.iscomplexobj(gm):
        primitive=cumulative_simpson(2*gm.real,x=gy)+1j*cumulative_simpson(2*gm.imag,x=gy)
    else:
        primitive=cumulative_simpson(2*gm,x=gy)
    height=np.interp(y,gy,.025+np.r_[0.,primitive])[:,None]+jet["u"]
    return dict(S=np.stack((a,b,c),axis=-1),height=height,
                R2=s[:,None]+height*height,projection=det/(ry*ry*s)[:,None])

def scalar_price(data):
    S=data["S"];a,b,c=S[...,0],S[...,1],S[...,2]
    curvature=np.abs((a+c)/2)+np.hypot((a-c)/2,b)
    nt=curvature.shape[1];difference=data["height"][:,0]-data["height"][:,nt//4]
    wi=int(np.argmax(abs(difference)));W=abs(difference[wi]);R2=float(data["R2"].max());k=float(curvature.max())
    loc=np.unravel_index(curvature.argmax(),curvature.shape)
    return dict(score=float(np.log(k)+np.log(4*R2)-np.log(W)),curvature=k,R2=R2,
        witness=float(W),witness_row=wi,witness_sign=float(np.sign(difference[wi])),
        curvature_index=list(map(int,loc)),minimum_height=float(data["height"].min()),
        minimum_projection=float(data["projection"].min()),
        diameter_or_tube_certificate=False)

def implicit_response(problem,z):
    J=problem.physical_jacobian(z);R=problem.parameter_derivatives(z,physical=True)
    amplitude=np.zeros(len(z));amplitude[-1]=-1.
    R=np.c_[R,amplitude]
    rs=np.maximum(abs(J).max(axis=1),1e-280);A=J/rs[:,None]
    cs=np.maximum(abs(A).max(axis=0),1e-280)
    response=lu_solve(lu_factor(A/cs[None,:]),-R/rs[:,None])/cs[:,None]
    residual=float(np.linalg.norm(J@response+R)/max(1.,np.linalg.norm(R)))
    return response,residual

def prepare_model(problem,z,nr=193,nt=160):
    y=.5*(1-np.cos(np.pi*(np.arange(nr)+.423)/nr));P=problem.current_held(y)
    controls=np.r_[problem.controlled.controls.copy(),float(problem.amplitude)];response,solve_error=implicit_response(problem,z)
    base=tensor_samples(P,z,nt);price=scalar_price(base);derivatives=[]
    try:
        for j in range(len(controls)):
            t=controls.astype(complex);t[j]+=1e-25j;P.set_controls(t[:6])
            value=tensor_samples(P,z.astype(complex)+1e-25j*response[:,j],nt)
            derivatives.append({k:np.imag(value[k])/1e-25 for k in ("S","height","R2")})
    finally:P.set_controls(controls[:6])
    dS=np.stack([x["S"] for x in derivatives],axis=-1)
    dH=np.stack([x["height"] for x in derivatives],axis=-1)
    dR2=np.stack([x["R2"] for x in derivatives],axis=-1)
    direction=np.cos(.17+np.arange(len(controls))*.61);direction/=np.linalg.norm(direction)
    exact=np.r_[(dS@direction).ravel(),(dH@direction).ravel()];checks=[]
    try:
        for eps in (1e-4,1e-5):
            P.set_controls((controls+eps*direction)[:6]);plus=tensor_samples(P,z+eps*(response@direction),nt)
            P.set_controls((controls-eps*direction)[:6]);minus=tensor_samples(P,z-eps*(response@direction),nt)
            fd=np.r_[((plus["S"]-minus["S"])/(2*eps)).ravel(),((plus["height"]-minus["height"])/(2*eps)).ravel()]
            checks.append({"step":eps,"relative_error":float(np.linalg.norm(fd-exact)/max(1.,np.linalg.norm(exact)))})
    finally:P.set_controls(controls[:6])
    if min(x["relative_error"] for x in checks)>2e-6:
        raise ArithmeticError(("actual physical tensor derivative",checks))
    S=base["S"].reshape(-1,3);ds=dS.reshape(-1,3,len(controls))
    matrix=np.empty((len(S),2,2));matrix[:,0,0]=S[:,0];matrix[:,0,1]=matrix[:,1,0]=S[:,1];matrix[:,1,1]=S[:,2]
    values,vectors=np.linalg.eigh(matrix)
    derivatives=np.stack([vectors[:,0,j,None]**2*ds[:,0]+2*vectors[:,0,j,None]*vectors[:,1,j,None]*ds[:,1]+
                          vectors[:,1,j,None]**2*ds[:,2] for j in (0,1)],axis=1)
    ev=values.ravel();de=derivatives.reshape(-1,len(controls))
    k=price["curvature"];n=len(controls)
    curvature_rows=np.zeros((2*len(ev),n+2));curvature_rows[:len(ev),:n]=de/k;curvature_rows[len(ev):,:n]=-de/k
    curvature_rows[:,n]=-1;curvature_bounds=1-np.r_[ev,-ev]/k
    diameter_rows=np.zeros((base["R2"].size,n+2));diameter_rows[:,:n]=dR2.reshape(-1,n)/price["R2"]
    diameter_rows[:,n+1]=-1;diameter_bounds=1-base["R2"].ravel()/price["R2"]
    wi=price["witness_row"];dw=price["witness_sign"]*(dH[wi,0]-dH[wi,nt//4])
    objective=np.r_[-dw/price["witness"],1.,1.]
    return dict(response=response,price=price,A=np.vstack((curvature_rows,diameter_rows)),
       b=np.r_[curvature_bounds,diameter_bounds],objective=objective,controls=controls,grid=P,nt=nt,
       solve_error=solve_error,physical_tensor_gate=checks,
       baseline_curvature_location=[float(y[price["curvature_index"][0]]),2*np.pi*price["curvature_index"][1]/nt])

def optimize_joint_step(problem,z,configuration,position_gate,geometry_gate=None):
    model=prepare_model(problem,z);parameters=model["controls"];trials=[]
    record={k:model[k] for k in ("price","solve_error","physical_tensor_gate","baseline_curvature_location")}
    record["linearized_inequalities"]=len(model["b"])
    record["initial_amplitude"]=float(parameters[6]);record["initial_controls"]=parameters[:6].tolist()
    record["linear_model_scope"]="all sampled principal values and an independent pole-amplitude direction; complete nonlinear and Cartesian acceptance is mandatory"
    accepted=False;chosen=z
    for trust in configuration["control_trust_boxes"]:
        bounds=[(max(-trust,-8-parameters[j]),min(trust,8-parameters[j])) for j in range(5)]
        bounds.append((max(-trust,-.5-parameters[5]),min(trust,.5-parameters[5])))
        gain=min(configuration["amplitude_per_control_trust"]*trust,configuration["maximum_pole_amplitude"]-parameters[6])
        if gain<=0:break
        bounds.append((0.,gain))
        result=linprog(model["objective"],A_ub=model["A"],b_ub=model["b"],bounds=bounds+[(None,None),(None,None)],method="highs")
        trial=dict(trust=trust,amplitude_step_limit=gain,linear_success=bool(result.success),linear_status=str(result.message))
        trials.append(trial)
        if not result.success:continue
        step=result.x[:7];target=parameters+step
        trial.update(controls=target[:6].tolist(),amplitude=float(target[6]),predicted_log_score_change=float(result.fun))
        if result.fun>=-1e-8:continue
        problem.set_controls(target[:6]);problem.amplitude=float(target[6])
        actual,ok,history=problem.newton(z+model["response"]@step,1.,configuration["construction_tolerance"],configuration["corrector_steps"])
        trial["history"]=history;trial["closed_construction_corrector"]=ok
        if not ok:continue
        if geometry_gate is None:
            std,st=problem.standard_state(actual);full=independently_audit(std,st,1.)
        else:full=geometry_gate(problem,actual)
        trial["independent_full"]=full
        if not full["positive_horizontal_metric"] or full["physical_Gauss_absolute_defect_max"]>configuration["maximum_physical_gauss_defect"]:continue
        held=problem.current_held(model["grid"].y);data=tensor_samples(held,actual,model["nt"])
        physical=scalar_price(data);trial["physical"]=physical
        if physical["minimum_projection"]<=0 or physical["minimum_height"]<=0 or physical["score"]>=model["price"]["score"]-1e-7:continue
        spatial=position_gate(problem,actual);trial["Cartesian"]=spatial
        if spatial["literal_closed_actual"]["Gram"]>configuration["maximum_sample_cartesian_gram"]:continue
        chosen=actual;parameters=target;accepted=True;break
    problem.set_controls(parameters[:6]);problem.amplitude=float(parameters[6])
    record.update(trials=trials,accepted=accepted,controls=parameters[:6].tolist(),amplitude=float(parameters[6]))
    return chosen,record

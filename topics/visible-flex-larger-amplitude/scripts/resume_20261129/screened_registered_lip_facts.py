"""Full-domain primal/dual measurements before and after the actual two-rim registration."""
from hashlib import sha256
import numpy as np
from numpy.polynomial.legendre import leggauss
import harmonic_registered_lip_facts as original
from harmonic_lip_coordinates import TAU
from screened_lip_energy import Grid,State,MarkedProductLoads
from screened_lip_flux_bounds import compare,compare_registration,first_derivative_bounds
import safe_moment_rotating_facts as positive

def certificate(world):
    data=original.certificate(world)
    data["actual_physical_input"]=world.sp["screened_physical_input"]
    if world.sp["screened_physical_input"]=="positive-endpoint-domain":data["positive_physical_model"]=positive.certificate(world.base)
    return data
identity=original.identity
independent_prefix_and_collars=original.independent_prefix_and_collars
summarize=original.summarize
measure_flow=original.measure_flow

def signature(state,lower):
    h=sha256();n=0;blocks=[]
    for s,_,_,e in state.packets:
        for name,a in (("primal",e),("dual",lower[s])):
            data=np.ascontiguousarray(a,dtype="<f8").tobytes()
            blocks.append([name,float(s),list(a.shape)]);h.update(data);n+=len(data)
    data=np.ascontiguousarray(state.mass_response,dtype="<f8").tobytes()
    blocks.append(["zero_screening_derivative",0.,list(state.mass_response.shape)]);h.update(data);n+=len(data)
    return dict(bytes=n,sha256=h.hexdigest(),layout=blocks)

def summarize_screened(world,phases,nx,nq):
    sp=world.sp;phases=np.asarray(phases)
    nr=max(nx,sp["screened_probe_radial"]);na=max(nq,sp["screened_probe_angles"])
    r,w=leggauss(nr);angles=TAU*np.arange(na)/na
    grid=Grid((r+1)/2,angles,w/2,np.full(na,TAU/na),sp["screened_radial_degree"]+1,
               sp["screened_angular_degree"]+1,sp["screened_load_degree"],sp["screened_parameters"],dual=True)
    complete={}
    for side in (0,1):
        piece=1+2*side;local=grid.x if side==0 else 1-grid.x;sign=1-2*side
        def state(w,t):
            j=w.chart(piece,local,grid.q,t)
            a=State(grid,j,sign)
            return a,a.lower()
        records=[];errors=[];ext={};registered_count=0;physical_count=0
        def keep(key,val,t):
            if key not in ext or ext[key]["value"]<val:ext[key]=dict(value=float(val),phase=float(t))
        initial,ilo=None,None
        try:initial,ilo=state(world.base,0.)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            errors.append(dict(phase=0.,where="physical initial",type=type(e).__name__,message=str(e)))
        marks=initial_moments=None
        if initial is not None:
            try:
                marks=MarkedProductLoads(grid,world.registration(side,0.),side,sp["canonical_product_angular_degree"],sp["canonical_product_radial_degree"])
                initial_moments=marks.measured(initial)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                errors.append(dict(phase=0.,where="initial finite marked harmonic product loads",type=type(e).__name__,message=str(e)))
                marks=None
        for t in phases:
            rec=dict(phase=float(t),physical=None,registered=None,invariance_under_actual_registered_field=None)
            a,al=None,None
            try:
                a,al=(initial,ilo) if initial is not None and t==0 else state(world.base,float(t))
                physical_count+=1
                rec["physical"]=dict(area=a.area,response_matrix_identity=signature(a,al),
                        direct_zero_screening_derivative=first_derivative_bounds(a,al),
                        versus_own_frozen_initial=compare(a,initial,al,ilo) if initial is not None else None)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                errors.append(dict(phase=float(t),where="full physical energy",type=type(e).__name__,message=str(e)))
            try:
                b,bl=(a,al) if a is not None and t==0 else state(world,float(t))
                registered_count+=1
                rec["registered"]=dict(area=b.area,response_matrix_identity=signature(b,bl),
                        direct_zero_screening_derivative=first_derivative_bounds(b,bl),
                        versus_own_frozen_initial=compare(b,initial,bl,ilo) if initial is not None else None)
                if a is not None:
                    invariance=compare_registration(a,b,al,bl)
                    rec["invariance_under_actual_registered_field"]=invariance
                    keep("representation_area_change_after_registration",invariance["relative_area_difference"],t)
                    keep("zero_screening_derivative_change_after_registration",invariance["zero_screening_derivative_change"],t)
                    for mu,p in invariance["forms"].items():
                        for key,val in p.items():keep("registration_"+mu+"_"+key,val,t)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                errors.append(dict(phase=float(t),where="full registered energy",type=type(e).__name__,message=str(e)))
            if marks is not None:
                measured={}
                for name,st in (("physical",a),("registered",b if rec["registered"] is not None else None)):
                    if st is None:continue
                    try:
                        matrix=marks.measured(st);measured[name]=matrix
                        item=marks.compare(matrix,initial_moments)
                        item["complete_scaled_complex_moments_sha256"]=sha256(np.ascontiguousarray(matrix,dtype="<c16").tobytes()).hexdigest()
                        rec[name]["marked_canonical_zero_screening_products"]=item
                        keep(name+"_initial_marked_canonical_product_change",item["maximum_unit_normalized_moment_change"],t)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                        errors.append(dict(phase=float(t),where=name+" marked canonical products",type=type(e).__name__,message=str(e)))
                if len(measured)==2:
                    keep("canonical_product_change_after_registration",float(np.max(abs(measured["physical"]-measured["registered"]))),t)
            for name in ("physical","registered"):
                if rec[name] is None or rec[name]["versus_own_frozen_initial"] is None:continue
                result=rec[name]["versus_own_frozen_initial"]
                keep(name+"_actual_relative_area_change",result["relative_area_excess"],t)
                keep(name+"_zero_screening_derivative_change",result["zero_screening_derivative_change"],t)
                for mu,vals in result["screened"].items():
                    for key,val in vals.items():
                        if key!="trace_count":keep(name+"_"+mu+"_"+key,val,t)
            records.append(rec)
        complete[("outer","inner")[side]]=dict(requested_phase_count=len(phases),physical_return_count=physical_count,
            registered_return_count=registered_count,initial_available=initial is not None,
            comparison_extrema=ext,errors=errors,phase_measurements=records)
    return dict(radial_gauss_nodes=nr,angular_periodic_nodes=na,trace_harmonic_degree=sp["screened_load_degree"],
           parameters=sp["screened_parameters"],outer=complete["outer"],inner=complete["inner"],
           continuum_integral_certificate=None,
           scope="Finite response energy and dual return on both whole actual lips, before and after their true boundary-fixing diffeomorphisms. A continuum metric exclusion requires rigorous quadrature bounds. Original whole-body Gram and reach use the registered Cartesian jets independently.")

def measure(world,phases,nx,nq):
    actual=original.measure(world,phases,nx,nq)
    if world.sp["screened_physical_input"]=="positive-endpoint-domain":
        item=getattr(world,"stored_endpoint_domain",None)
        actual["positive_endpoint_domain"]=positive.endpoint_moment_domain(world.base,phases,nq) if item is None else item
    cached=getattr(world,"stored_screened_energy",None)
    actual["screened_physical_response"]=cached if cached is not None else summarize_screened(world,phases,nx,nq)
    return actual

"""One bounded conformal clock and a separate observation of the true registered R877 target."""
from fractions import Fraction as Q
import numpy as np
from r851_native_paid_book import aid
from r858_full_depth_trial_jets import lit
from r858_outer_positive_material_graph import CUT,T0
from r858_frozen_metric_and_all_material_jets import material_parameters
from r859_two_ended_periodic_angular_transport import controls
from r861_fixed_arclength_reference_and_error import encoded,upward
from r864_fixed_conformal_clock_and_radius import downward
from r879_registered_full_arclength_material import endpoints


def material_box(book,law,a,b):
    def get():
        bounds=[endpoints(v) for v in law.bound(lit(a),lit(b))]
        return [[downward(left),upward(right)] for left,right in bounds]
    return book.unit('R879_true_material_speed_and_radius_at_fixed_binary_labels',
             [law.terminal['new_material'],float(a),float(b)],get)


def reference(book,law,extra,n):
    knots=np.unique(np.r_[np.linspace(0.,1.,n+1),extra,np.asarray(law.knots,float),float(T0)])
    key=[law.terminal['new_material'],aid(knots)]
    def construct():
        bounds=[(Q(0),Q(0))];speeds=[];radii=[];area=[Q(0),Q(0)]
        for a,b in zip(knots,knots[1:]):
            M,D=material_box(book,law,float(a),float(b))
            lower=lit(M[0])/lit(D[1]);upper=lit(M[1])/lit(D[0])
            h=lit(b)-lit(a);old=bounds[-1]
            bounds.append((old[0]+h*lower,old[1]+h*upper))
            area[0]+=h*lit(M[0])*lit(D[0]);area[1]+=h*lit(M[1])*lit(D[1])
            speeds.append([downward(lower),upward(upper)]);radii.append(D)
        x=np.array([float((a+b)/2) for a,b in bounds]);h=np.diff(knots);hx=np.diff(x)
        if np.min(hx)<=0:raise ValueError('unresolved increasing conformal radial knots')
        point=np.asarray([material_box(book,law,float(t),float(t)) for t in knots])
        D=point[:,1].mean(axis=1);speed=point[:,0].mean(axis=1)/D
        t0,rb,old,I,_,_=material_parameters('R851','binary_source_lift')
        T=Q(3,4);D[[0,-1]]=[float(T*(1+T*T)),float(rb)];rout=(rb/old)*CUT/(1-t0);inner=I/T;outer=rout/rb
        hard=[[float(inner),float(-inner*inner)],[float(outer),float(-outer*outer)]]
        # The two exact endpoints determine the actual hard spatial trace. Their binary
        # evaluation and the endpoint arithmetic debt are entered separately.
        speed[[0,-1]]=[hard[0][0],hard[1][0]]
        per=hx/h
        c=2**(1/6)
        for i in range(1,len(speed)-1):
            low=min(per[i-1:i+1]);high=max(per[i-1:i+1]);z=low/high
            speed[i]=c*low/(1+z**6)**(1/6)
        dd=np.zeros(len(speed));dd[[0,-1]]=[hard[0][1],hard[1][1]]
        def rational_rows(knots,values,slopes,bends,ends):
            s=list(map(lit,slopes));d=list(map(lit,bends))
            if ends:s[0],d[0],s[-1],d[-1]=ends
            rows=[];image=[];ranges=[];debit=[]
            for i in range(len(knots)-1):
                dh=lit(knots[i+1])-lit(knots[i])
                exact=controls([lit(values[i]),s[i],d[i],lit(values[i+1]),s[i+1],d[i+1]],dh)
                floating=list(map(float,exact));image.append(floating)
                a=exact;b=list(map(lit,floating));loss=[];box=[]
                for order in range(3):
                    box.append([downward(min(min(a),min(b))),upward(max(max(a),max(b)))])
                    loss.append(upward(max(abs(i-j) for i,j in zip(a,b,strict=True))))
                    if order<2:
                        k=len(a)-1
                        a=[k*(y-x)/dh for x,y in zip(a,a[1:])]
                        b=[k*(y-x)/dh for x,y in zip(b,b[1:])]
                rows.append([encoded(v) for v in exact]);ranges.append(box);debit.append(loss)
            return np.asarray(image),rows,np.asarray(ranges),np.asarray(debit)
        bc,be,bbox,bloss=rational_rows(knots,x,speed,dd,[inner,-inner*inner,outer,-outer*outer])
        if np.min(bbox[:,1,0])<=0:raise ValueError('finite conformal radius interpolant is not increasing')
        Ds=np.diff(D)/hx;Dz=np.r_[float(T*(1+3*T*T)),(hx[1:]*Ds[:-1]+hx[:-1]*Ds[1:])/(hx[1:]+hx[:-1]),float(rb)]
        # Shared second traces are zero throughout; the comparison uses values and
        # the true conformal-radius ranges, not an assertion that second derivatives are exact.
        Rc,Re,Rbox,Rloss=rational_rows(x,D,Dz,np.zeros(len(D)),[T*(1+3*T*T),Q(0),rb,Q(0)])
        if np.min(Rbox[:,0,0])<=0:raise ValueError('finite target radius not positive')
        maxrate=Q(0);xerr=Q(0)
        for i in range(len(h)):
            xerr=max(xerr,abs(bounds[i][0]-lit(x[i+1])),abs(bounds[i+1][1]-lit(x[i])))
            maxrate=max(maxrate,*(abs(lit(z)) for z in Rbox[i,1]))
        err=[]
        for i,r in enumerate(radii):
            local=max(abs(bounds[i][0]-lit(x[i])),abs(bounds[i+1][1]-lit(x[i])))
            err.append(upward(maxrate*local+max(abs(lit(D[i])-lit(r[0])),abs(lit(D[i])-lit(r[1])))))
        relative=[]
        for i,(r,rr,vel) in enumerate(zip(radii,Rbox[:,0],speeds,strict=True)):
            # b_h is increasing, so the frozen material interval and its own
            # exact conformal spline span correspond. Compare actual finite
            # normalized metric to the true g in both principal directions.
            dl=lit(rr[0])/lit(r[1]);du=lit(rr[1])/lit(r[0])
            vl=lit(bbox[i,1,0])/lit(vel[1]);vu=lit(bbox[i,1,1])/lit(vel[0])
            relative.append([downward(min(dl,dl*vl)),upward(max(du,du*vu))])
        end_extremes=[(inner,hard[0][0]),(-inner*inner,hard[0][1]),(outer,hard[1][0]),(-outer*outer,hard[1][1])]
        return dict(t=knots,x=x,B=float(x[-1]),true_B=[encoded(z) for z in bounds[-1]],
                    true_b_enclosures=[[encoded(z) for z in p] for p in bounds],true_speed_ranges=speeds,
                    true_radius_ranges=radii,area_over_2pi_bounds=[encoded(v) for v in area],theta_clocks=bc,radius_controls=Rc,hard_conformal_derivatives=hard,
                    exact_clock_controls=be,exact_radius_controls=Re,clock_control_conversion_debits=bloss,
                    radius_control_conversion_debits=Rloss,clock_derivative_ranges=bbox[:,1],clock_second_ranges=bbox[:,2],
                    true_material_relative_length_factors_by_span=relative,
                    span_enclosures='convex hull of exact and stored-binary Bernstein controls, with both derivative nets; floating point evaluation error separate',
                    hard_conformal_exact=[[encoded(inner),encoded(-inner*inner)],[encoded(outer),encoded(-outer*outer)]],
                    hard_slope_binary_errors=[encoded(abs(a-lit(b))) for a,b in end_extremes],
                    max_clock_value_error=upward(xerr),uniform_radius_proxy_error=max(err),
                    epsilon_radius_by_cell=err,radius_lipschitz=encoded(maxrate),
                    increasing_clock_numerical_derivative_floor=float(np.min(bbox[:,1,0])))
    return book.unit('R879_complete_signed_new_metric_in_conformal_radial_coordinate',key,construct)


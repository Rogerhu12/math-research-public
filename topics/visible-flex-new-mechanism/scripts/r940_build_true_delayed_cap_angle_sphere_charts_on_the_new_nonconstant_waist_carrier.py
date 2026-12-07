"""Build new delayed cap-angle charts on the new nonconstant-strong-arc carrier.

The complete nonconvex physical carrier is restored unchanged. The flat hard
band uses sigma*s exactly; the free cap uses its actual horizontal Gauss angle,
and the polar disk uses the actual transition back to sigma*s. Every value,
first and second derivative comes from these same analytic formulas. This new
coordinate initializer does not repeat any physical optimization.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.special import expit
import joint_carrier_solve as S
from joint_rotational_metric import sphere_six,FlatCollarRadialDensity,flat_step
from joint_log_metric import JointRotationalMetric
from reference_build import named

def cap_coordinate_six(data,L,start,width):
    W=np.asarray(data["world_six_global_rows"]);m,n=W.shape[:2]
    sigma=2*np.pi/float(data["period"]);s=np.asarray(data["material_s"])
    period=float(data["period"]);quarter=period/4
    which=np.floor(np.mod(s,period)/quarter).astype(int)%4
    u=np.mod(s,period)-which*quarter;u=np.where(which%2,quarter-u,u)
    transition=.12;low=1/300;round_length=np.pi-6.2*low-transition*(1+low)
    x=np.clip((u-round_length/2)/transition,1e-9,1-1e-9)
    step=expit(1/(1-x)-1/x)
    curvature=1-(1-low)*step
    derivative=-(1-low)*step*(1-step)*(1/(1-x)**2+1/x**2)/transition
    strong_x=np.clip(u/(round_length/2),0.,1.)
    strong=u<round_length/2
    curvature=np.where(strong,1-.08*(1-strong_x**2)**5*(1-13*strong_x**2),curvature)
    derivative=np.where(strong,strong_x*(1-strong_x**2)**4*(2.88-12.48*strong_x**2)/(round_length/2),derivative)
    derivative=np.where(which%2,-derivative,derivative)
    gauss=np.asarray(data["horizontal_core_normal_angles"])
    delta=gauss-sigma*s
    xt=np.asarray(data["top_inward_radius_coordinate"])
    x0=float(data["top_core_start_radius"]);v=float(data["circular_top_halfwidth"])
    t=np.clip((v-(x0-xt)-.1)/.4,0,1)
    mix=t**3*(10-15*t+6*t*t)
    mix1=30*t*t*(1-t)**2/.4
    mix2=60*t*(1-t)*(1-2*t)/.4**2
    upper=np.concatenate([np.zeros((len(data["upper_wall_y"])+len(data["upper_core_height"]),3)),
                          np.column_stack([mix,mix1,mix2])])
    mu=np.concatenate([upper[:0:-1]*np.array([1.,-1.,1.]),upper])
    yy=W[:,0,0,1];dy=W[:,0,2,1];ddy=W[:,0,5,1]
    value,first,second=flat_step((abs(yy)-start)/width)
    dv=np.sign(yy)*dy/width;ddv=np.sign(yy)*ddy/width
    mask=np.column_stack([value,first*dv,second*dv*dv+first*ddv])
    w=mask[:,0]*(1-mu[:,0])
    w1=mask[:,1]*(1-mu[:,0])-mask[:,0]*mu[:,1]
    w2=mask[:,2]*(1-mu[:,0])-2*mask[:,1]*mu[:,1]-mask[:,0]*mu[:,2]
    angle=sigma*s+w[:,None]*delta
    a1=sigma+w[:,None]*(curvature-sigma)
    a2=w1[:,None]*delta
    a11=w[:,None]*derivative
    a12=w1[:,None]*(curvature-sigma)
    a22=w2[:,None]*delta
    c=np.cos(angle);z=np.sin(angle)
    C=np.stack([c,-z*a1,-z*a2,-c*a1*a1-z*a11,-c*a1*a2-z*a12,-c*a2*a2-z*a22],axis=2)
    D=np.stack([z,c*a1,c*a2,-z*a1*a1+c*a11,-z*a1*a2+c*a12,-z*a2*a2+c*a22],axis=2)
    A=float(data["true_waist_half_axes"][0]);strong=W[:,0]
    R=strong[:,0,0]/A;R1=strong[:,2,0]/A;R2=strong[:,5,0]/A
    def product(T):
        Z=R[:,None,None]*T
        Z[:,:,2]+=R1[:,None]*T[:,:,0]
        Z[:,:,4]+=R1[:,None]*T[:,:,1]
        Z[:,:,5]+=R2[:,None]*T[:,:,0]+2*R1[:,None]*T[:,:,2]
        return Z
    Y=np.zeros((m,n,6,3));Y[:,:,:,0]=product(C);Y[:,:,:,2]=product(D)
    y=strong[:,0,1];y1=strong[:,2,1];y2=strong[:,5,1]
    Y[:,:,0,1]=np.sinh(sigma*y)[:,None]
    Y[:,:,2,1]=(sigma*np.cosh(sigma*y)*y1)[:,None]
    Y[:,:,5,1]=(sigma*np.cosh(sigma*y)*y2+sigma*sigma*np.sinh(sigma*y)*y1*y1)[:,None]
    q=sphere_six(Y.reshape(-1,6,3))[0]
    qp=np.zeros((2,6,3));qp[:,0,1]=[-1,1]
    k=1/(A*np.sinh(sigma*float(data["physical_top_height"])))
    qp[:,1:3]=k*np.asarray(data["pole_six"])[:,1:3]
    qp[0,3,1]=qp[0,5,1]=k*k;qp[1,3,1]=qp[1,5,1]=-k*k
    return S.transform_six(np.concatenate([q,qp]),L)


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["physical_carrier_member"]))
    W,Q0,hardmask,L=S.whole_reference(data);F=np.asarray(data["F"],int)
    if S.sphere_area(Q0[:,0],F).sum()<0:F=F[:,[0,2,1]]
    V=W[:,0]
    area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2
    weights=np.zeros(len(V))
    for j in range(3):np.add.at(weights,F[:,j],area/3)
    radial=FlatCollarRadialDensity(float(data["period"]),1.08,cfg["radial_coefficients"])
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2);logG=np.linalg.slogdet(G)[1]
    sw=np.sqrt(weights/weights.sum());hard=hardmask[:,0,0]==0
    rows,angles=np.asarray(data["world_six_global_rows"]).shape[:2]
    middle=(rows-1)//2
    straight_rows=abs(np.arange(rows)-middle)<len(data["upper_wall_y"])
    straight=np.r_[np.repeat(straight_rows,angles),[False,False]]
    records=[];best=None
    for width in cfg["transition_widths"]:
        Q=cap_coordinate_six(data,L,cfg["transition_start"],float(width))
        qarea=np.einsum("ni,ni->n",Q[:,0],np.cross(Q[:,1],Q[:,2]))
        farea=S.sphere_area(Q[:,0],F)
        hd=float(np.max(abs(Q[hard]-Q0[hard])))
        sd=float(np.max(abs(Q[straight]-Q0[straight])))
        if qarea.min()<=0 or farea.min()<=0 or abs(farea.sum()/(4*np.pi)-1)>1e-8 or hd>1e-12 or sd>1e-12:
            raise ArithmeticError(("The true delayed cap chart failed whole positivity or exact straight-band agreement",width,float(qarea.min()),float(farea.min()),hd,sd))
        H=Q[:,1:3]@Q[:,1:3].swapaxes(1,2)
        ht=.5*(logG-np.linalg.slogdet(H)[1])
        base,_,design=radial.evaluate(Q[:,0,1],np.zeros(radial.count))
        coeff=np.linalg.lstsq(np.vstack([sw[:,None]*design,np.diag(.0002*(1+radial.degrees)**2)]),
            np.r_[sw*(ht-base),np.zeros(radial.count)],rcond=None)[0]
        metric=JointRotationalMetric(W,Q,radial,coeff,weights)
        row=dict(transition_start=cfg["transition_start"],physical_height_width=width,
            true_whole_sphere_degree=float(farea.sum()/(4*np.pi)),minimum_face_area=float(farea.min()),
            minimum_true_sphere_jacobian=float(qarea.min()),hard_six_jet_change=hd,
            entire_original_straight_band_six_jet_change=sd,
            metric=metric.diagnostics(),radial_coefficients=coeff.tolist())
        records.append(row);S.emit("ACTUAL_NEW_CARRIER_DELAYED_CAP_CHART",row)
        S.save(out/"all-new-delayed-cap-chart-results.json",records)
        if best is None or row["metric"]["objective"]<best["metric"]["objective"]:
            best=row
            np.savez_compressed(out/"best-actual-delayed-cap-chart-on-the-new-nonconstant-carrier.npz",
                coordinate_six=Q,physical_six=W,mask_six=hardmask,source_chart_transform=L,
                radial_coefficients=coeff,faces=F,full_material_area_weights=weights,
                period=float(data["period"]),transition_start=cfg["transition_start"],transition_width=width)
    result=dict(seconds=time.perf_counter()-began,vertices=len(W),faces=len(F),
        candidates=records,best=best,actual_physical_shape_changed=False,
        previous_physical_updates_repeated=0,old_coordinate_initializers_repeated=0,
        target_density_is_a_free_construction_variable=True,
        common_metric_proved=False,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_NEW_CARRIER_DELAYED_CHART_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

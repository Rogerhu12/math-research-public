"""A through-going cylindrical saddle, its genuine positive cap values, full tube and independent southern area knob."""
from pathlib import Path
import sys,json
from flint import arb,ctx
import numpy as np
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm
from r940_evaluate_the_explicit_convex_parallel_body_behind_two_separately_moving_planar_rim_arcs import ClosedCarrier
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import coordinate,rotating
from r940_carry_a_two_dimensional_compact_curvature_source_through_a_real_cylindrical_rolling_port_with_nonzero_outgoing_height_and_slope import moments

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def maximum(a,b):return max(a,b.upper())
def minimum(a,b):return min(a,b.lower())
def directed(cfg,ws,pg):
    ctx.prec=192
    d=Directed(Boundary(ws[pg['waist']],pg).waist)
    c=list(map(ar,cfg['center']));w,be,et=map(ar,[cfg['radius'],cfg['amplitude'],cfg['virtual_radial_halfwidth']])
    pk=ar('.9995');al=be/(2*pk);S=ar('3.52');nu=ar('.00006');rr=ar('.90')
    O=list(map(ar,pg['core_ball_center_left_frame']));R0=ar('.8848482082')
    def value(s,widen=arb(0)):
        g,a=d.at(s);a+=arb(0,widen+ar('.000021'))
        return [x+arb(0,widen) for x in g],[a.sin(),-a.cos()],[a.cos(),a.sin()]
    def waist(s):
        g,n,_=value(s)
        return [g[i]-rr*n[i] for i in range(2)]
    centers=[waist(v) for v in [-d.l,arb(0),ar('1.9')]]
    C=[sum(z[i] for z in centers)/3 for i in range(2)]
    nfacet=[ar('.41360')+arb(0,ar('.00002')),ar('.91045')+arb(0,ar('.00002'))]
    lo=arb(100);hi=arb(-100);zp=arb(-100);sph=arb(0);gate=arb(100)
    minz=arb(100);maxz=arb(-100);mx=arb(-100);mn=arb(100);maxv=arb(0);mink=arb(10)
    realf=arb(99);outcos=arb(99);xworld=arb(99);tilt=arb(99);remaining=arb(99)
    tag=ar(cfg['smooth_max_coordinate']);weight=tag**3*(10-15*tag+6*tag**2)
    primitive=tag**4*(ar('2.5')-3*tag+tag**2)
    B=-2*nu*primitive;A=B+2*nu*tag-nu
    for j in range(2048):
        pm=ar('.86')*(arb(j)+arb(1)/2)/2048
        hm=ar('.86')/4096;ph=pm+arb(0,hm)
        s=c[0]*pm.cos()-c[1]*pm.sin();yc=c[0]*ph.sin()+c[1]*ph.cos()
        ds=norm(c)*hm
        g,n,tan=value(s,ds);V=[g[i]-rr*n[i] for i in range(2)]
        lo=minimum(lo,s-ds-w);hi=maximum(hi,s+ds+w)
        assert dot(nfacet,[ph.sin(),ph.cos()])>0
        xworld=minimum(xworld,g[0]-(1+pk*et)*w-et)
        zp=maximum(zp,ar('4.421')-yc)
        sph=maximum(sph,norm([V[0]-O[0],yc,V[1]-O[2]])+ar('.704'))
        gate=minimum(gate,(ar('.24')+4*(V[0]+ar('2.795'))-abs(yc))/ar(17).sqrt()-ar('.704'))
        # The literal smooth maximum on the true inner core. The normal is the convex combination of its two gradients.
        ybase=(S*S-2*S*nu-(V[0]-O[0])**2-(V[1]-O[2])**2).sqrt()
        minz=minimum(minz,ybase-yc);maxz=maximum(maxz,ybase-yc)
        Q=[C[i]+(1+A)*(V[i]-C[i]) for i in range(2)]
        yy=(S*S+2*S*B-(Q[0]-O[0])**2-(Q[1]-O[2])**2).sqrt()
        assert (ar('.24')+4*(Q[0]+ar('2.795'))-yy)/ar(17).sqrt()>ar('.005')
        L=dot(n,[V[i]-C[i] for i in range(2)])
        grad=[weight*n[0]/L+(1-weight)*(Q[0]-O[0])/S,(1-weight)*yy/S,
              weight*n[1]/L+(1-weight)*(Q[1]-O[2])/S]
        sn=norm(grad);N=[v/sn for v in grad]
        # Subtract the cylinder rim symbolically to keep correlated radius differences narrow.
        hdiff=[A*(V[i]-C[i])+rr*(N[2*i]-n[i]) for i in range(2)]
        D=1+pk*dot(hdiff,n);U=pk*dot(hdiff,tan);assert D>0
        xx=(U/D).atan()/pk;vv=((D*D+U*U).sqrt()-1)/pk;z=yy+rr*N[1]-yc
        mx=maximum(mx,xx);mn=minimum(mn,xx);maxv=maximum(maxv,abs(vv))
        assert abs(xx)<w and abs(vv)<et and z>w and N[1]<ar('.15')
        kmin=(1-weight)/(S*sn);mink=minimum(mink,kmin/(1+rr*kmin))
        f=al*w*(arb(16)/15)*z*(1-(xx/w)**2)**(arb(5)/2)*(1-(vv/et)**2)**3
        vnorm=[(pk*xx).sin()*tan[i]+(pk*xx).cos()*n[i] for i in range(2)]
        nproj=dot(vnorm,[N[0],N[2]]);outcos=minimum(outcos,nproj);realf=minimum(realf,f*nproj)
        tilt=minimum(tilt,N[1]);remaining=minimum(remaining,z)
    assert lo>-d.l+8*d.w+ar('.00001') and hi< -d.l+17*d.w-ar('.00001')
    assert xworld>ar('-2.44') and sph<ar('3.5198') and gate>ar('.005') and zp<ar('3.2')
    # Curvature and normal change on the ambient northern tube. Source is (1-r^2/w^2)^2_+.
    Z=ar('3.2');AA=arb(16)/15;Ap=5*AA/2*(arb(3)/4)**(arb(3)/2)
    f=max((al*w*AA*Z).upper(),(al*4*w*w).upper())
    fx=al*Ap*Z;fz=al*2*w
    fxx=al*5*AA*Z/w
    # Birth Hessian bound: two derivatives of (1-u^2-v^2)^2 followed by one ruling moment.
    assert 2*(4*arb(4)/3+16)<5*AA*Z/w
    T=1/(1-pk*et);na=ar('1.72')/et;nb=6/et**2
    direct=fx*T+fz;hess=fxx*T*T+2*al*Ap*T+al+2*pk*T*T*fx
    lip=direct+f*(na+pk*T)
    hess+=2*direct*(na+pk*T)+f*(nb+3*na*pk*T+3*pk**2*T**2)
    oldcv=ar('.89996');newk=((1+lip)/oldcv+hess)/(1-lip)**2
    assert newk <1/R0
    cut=ar('1.23');radius=((1-2*f/cut)**2/(1/R0+4*lip/(1-lip)/cut+4*f/cut**2)).lower()
    assert (1+lip)*2*R0*(cut/(2*R0)).asin()<arb.pi()*R0/2
    # Global area drift. A convex patch in a rectangular prism is bounded by the area of that prism.
    a=2*(1+pk*et)*w;b=2*et+(1+pk*et)*pk*w*w/2;e=Z+w
    area=2*(a*b+a*e+b*e)
    da=(2*f/oldcv+4*lip**2)*area
    # One southern normal support has small principal radii and excludes every original concave graph.
    Q=arb(0)
    for j in range(1024):
        t=ar('.75')*(arb(j)+arb('.5','.5'))/1024;v=t+ar('.25')
        l=t**4-4*v*t**3;Q=max(Q,abs(l).upper(),abs(l+12*t*t*(1-v*v)).upper())
    shape=1/oldcv;a0=arb(81)/2**24;b0=arb(1320)/2**24
    Lcv=2*oldcv*2*arb.pi()*ar('.75')**5/5
    # World shear pulls the two tangent columns, the unit normal, and the trace of the second form.
    dn=2*a0/(1-a0);dt=2*(b0+(a0+dn)*shape)/(1-a0)**2+2*shape*((1-a0)**(-2)-1)
    J=(1+a0)**2;hs=ar('.75')**4;dh=4*ar('.75')**3
    ls=(4*arb.pi()*ar('4.421')**2)*(hs*dt*J+2*shape*dh*dn*J+2*shape*hs*(J-1))
    L=Lcv-ls;assert L>ar('.49')
    quad=2*arb.pi()*(ar('.75')**9/9+8*ar('.75')**7/7);lm=da/(L-ar('.003'))
    assert 2*quad*lm<ar('.003')
    D=ar('8.840002421')+2*f+2*lm*(hs+dh)
    full=(radius-lm*Q).lower();margin=(full-D/10).lower();assert margin>ar('.00015')
    # Registered material disk, and every further bare rolling point with a displaced seam clearance.
    def gram(R):
        M=2*w*(R+w);DU=M+arb.pi()*w*w/6;U=2*R*DU;dd=be*U
        M2=2*w*(R+dd+w);fg=norm([Ap*(R+dd+w),2*w])/(2*pk)
        J=1+be*DU;f1=M2/(2*pk)
        return be**2*(DU**2+2*pk*fg*U+2*pk*f1*(2*DU+be*DU**2)+J**2*((pk*f1)**2+fg**2)+M**2/4),dd
    ed,disp=gram(ar('.70'));elong,dd=gram(Z);assert dd<ar('.001') and elong<ar('1e-6')
    # Complete fixed chart support radius <=5.4: integrate the spin from the source foot below all rays.
    dchart=ar('8.1');Dchart=2*w*(dchart+w)+arb.pi()*w*w/6;Uchart=2*dchart*Dchart
    assert be*(Dchart+ar('1.875')*Uchart/ar('.2'))<ar('.01')
    return {s:str(v) for s,v in dict(positive_core_K_lower=mink**2,positive_sheet_normal_displacement_lower=realf,
        positive_sheet_Ny_lower=tilt,north_inner_alignment=outcos,positive_sheet_min_out=remaining,
        actual_center_seam_min=minz,actual_center_seam_max=maxz,positive_sheet_virtual_x_min=mn,
        positive_sheet_virtual_x_max=mx,positive_sheet_virtual_offset_abs=maxv,
        fixed_disk_exposure=sph,minimum_gate=gate,minimum_world_x=xworld,
        max_displacement=f,ambient_first=lip,ambient_second=hess,changed_curvature_upper=newk,
        before_south_reach=radius,southern_unit_support_Q=Q,area_absolute_change_max=da,
        southern_linear_area_lower=L,southern_amplitude_upper=lm,whole_reach=full,initial_diameter=D,
        strict_margin=margin,registered_disk_error=max(ed.upper(),ar('2.679e-9')),
        true_exposed_strip_error=elong,material_shift_bound=dd).items()}


def move_actual_shell(X,phi,base,cfg):
    w=cfg['radius'];b=cfg['amplitude'];et=cfg['virtual_radial_halfwidth']
    anchor=np.asarray(cfg['center'])[None,:]@rotating(phi).T
    C,B,k=coordinate(base,anchor);T,E,N=B[0].T;k=float(k[0])
    delta=X-C;h=k*(delta@T);v=1+k*(delta@N)
    x=np.arctan2(h,v)/k;z=delta@E;offset=(np.hypot(h,v)-1)/k
    _,m=moments(x/w,z/w,2);f=b*w*w*m*np.maximum(1-(offset/et)**2,0)**3/(2*k)
    axis=np.sin(k*x)[:,None]*T+np.cos(k*x)[:,None]*N
    return X+f[:,None]*axis


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());ws=json.loads(Path(sys.argv[2]).read_text())['waists']
    pg=load_single(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    proof=directed(cfg,ws,pg)
    print('CURVED',json.dumps(proof),flush=True);(out/'through-going-saddle-and-closed-shell.json').write_text(json.dumps(proof,indent=2))
    # Re-evaluate actual physical witnesses with the original full implicit kernel and its two shape eigenvalues.
    base=ClosedCarrier(ws[pg['waist']],pg);S=base.S;rr=base.r;c=np.array(cfg['center'])
    tag=cfg['smooth_max_coordinate'];nu=base.nu;P=tag**4*(2.5-3*tag+tag**2)
    B=-2*nu*P;A=B+2*nu*tag-nu
    bank=[]
    for ph in np.linspace(0,.86,33):
        ss,yy=rotating(ph)@c
        V,T,k=base.base(np.array([ss]));V=V[0];T=T[0];n=np.array([T[1],-T[0]])
        xy=base.C+(1+A)*(V-base.C);y=np.sqrt(S*S+2*S*B-np.sum((xy-base.O[[0,2]])**2))
        inner=np.array([xy[0],y,xy[1]])
        X,N,curv=base.ray((inner-base.C3)[None,:]);Y=move_actual_shell(X,ph,base,cfg)
        bank.append((ph,X[0],Y[0],N[0],curv[0]))
    np.savez_compressed(out/'actual-interior-positive-cap-contacts-and-moved-world.npz',phase=[x[0] for x in bank],
        old=[x[1] for x in bank],new=[x[2] for x in bank],normal=[x[3] for x in bank],curvature=[x[4] for x in bank])
    print('ACTUAL',min(np.dot(y-x,n) for _,x,y,n,k in bank),min(min(k) for _,x,y,n,k in bank),flush=True)
if __name__=='__main__':main()

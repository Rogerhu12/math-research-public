"""Directed radial cells and exact-label tests for one candidate variable-speed metric."""
from fractions import Fraction as F
from itertools import product
import numpy as np
from flint import arb
import r938_select_a_new_meridian_speed_while_preserving_the_exact_analytic_spindle_and_shoulder_metric_jets as sel
ray,mer,bend=sel.ray,sel.mer,sel.bend
ar=sel.ar


def pw(poly,x):
    z=ar(0)
    for c in reversed(poly):z=z*x+ar(c)
    return z


def clocks(M,knobs,cells):
    end=M.edges[-1];d=end*F(M.operator['endpoint_fraction'])
    edges=[end*F(k) for k in M.operator['clock_knots']]
    controls=[F(0),F(0),*map(lambda x:F(str(x)),knobs),F(0),F(0)]
    breaks=sorted(set(M.edges+edges+[d,end-d]));out=[]
    j=k=0
    for l,r in zip(breaks[:-1],breaks[1:],strict=True):
        while j+1<len(M.edges)-1 and l>=M.edges[j+1]:j+=1
        while k+1<len(edges)-1 and l>=edges[k+1]:k+=1
        H=M.edges[j+1]-M.edges[j];dh=edges[k+1]-edges[k]
        C=M.coeff[j];C1=[i*a for i,a in enumerate(C)][1:];C2=[i*a for i,a in enumerate(C1)][1:]
        h=(r-l)/cells
        for i in range(cells):
            a=l+i*h;b=a+h
            t=ar(a).union(ar(b));x=(t-ar(M.edges[j]))/ar(H)
            P=pw(C,x);v=pw(C1,x)/ar(H);acc=pw(C2,x)/ar(H)**2
            for e,(edge,side) in enumerate(((F(0),1),(end,-1))):
                if (a if side==1 else end-b)>=d:continue
                dt=t-ar(edge);xmin=min((a-edge)*side/d,(b-edge)*side/d);xmax=max((a-edge)*side/d,(b-edge)*side/d)
                if xmin<0 or xmax>1:raise ValueError('Unsplit exact collar')
                I=ar(xmin).union(ar(xmax));u=1-ar(sel.smooth(xmin)[0]).union(ar(sel.smooth(xmax)[0]))
                _,s1,s2=sel.smooth(I);u1=-s1*side/ar(d);u2=-s2/ar(d)**2
                w,z,zz=M.delta[e];D=w+z*dt+zz*dt**2/2;D1=z+zz*dt
                P+=u*D;v+=u*D1+u1*D;acc+=u*zz+2*u1*D1+u2*D
            z0,z1=(a-edges[k])/dh,(b-edges[k])/dh
            U=ar(sel.smooth(z0)[0]).union(ar(sel.smooth(z1)[0]));I=ar(z0).union(ar(z1))
            delta=ar(controls[k+1]-controls[k])
            lam=1+ar(controls[k])+delta*U;prime=delta*sel.smooth(I)[1]/ar(dh)
            if not (lam>0 and P>0):raise ValueError('The new true clock or radius lost positivity')
            K=(v*prime-acc*lam)/(lam**3*P)
            out.append((ar(h)*lam,P,K))
    return out


def angle_upper(dot):
    return max(ar(-1),min(ar(1),dot.lower())).acos().upper()


def loss_upper(a,t,B):
    b=max(ar(0),(a-B*t).lower())
    return ((a-a.sin())-(b-b.sin()))/B


def original_supports(ports,k,c,pv,L,B,old,mu,A):
    G=ray.tilted_ports(ports,k,c,pv);j=old['start'];w=np.array(mer.hard.unit(mer.vector(old['support'])),dtype=object)
    p,T=G[0][0][j];q,V=G[1][0][j];split=ar(F.from_float(old['split']))
    z0=angle_upper(w@T[:,1]);z1=angle_upper(w@V[:,1])
    up=(w@(q-p)-L+loss_upper(z0,split*L.upper(),B.lower())+loss_upper(z1,(1-split)*L.upper(),B.lower())).upper()
    # At these very same original labels the true smooth donor errors have an independent local comparison.
    import r938_transfer_two_diagonal_obstructions_to_the_exact_relief_shoulder_and_spindle_caps as local
    dx,da,_=local.true_left(j,len(ports[0][0]),ports[0][0][j],c,pv[0][0],A,mu)
    # The full published true spindle position/frame errors at all 512 labels are below these constants.
    dx1,da1=ar(F('1.733e-11')),ar(F('5.084e-11'))
    return dict(left=j,right=old['arrival'],finite_upper=str(up),
            true_excess_upper=str((up+dx+dx1+L*(split*da+(1-split)*da1)).upper()))


def directed(M,knobs,ports,pv,B,op,old,mu,A,p0_true):
    rows=clocks(M,knobs,op['direct_cells'])
    Ksup=max(abs(k).upper() for h,p,k in rows);Pmin=min(p.lower() for h,p,k in rows)
    if not Ksup<B*B:return dict(usable=False,reason='True absolute curvature is not enclosed below B squared',K_upper=str(Ksup))
    # Every strictly positive consecutive block lies in one positive component.
    # Independent signs on possibly connected blocks relax the necessary comparison.
    ids=[];size={};j=-1;last=False
    for ds,p,K in rows:
        if K>0:
            if not last:j+=1
            ids.append(j);size[j]=size.get(j,0.)+float(ds.mid());last=True
        else:ids.append(-1);last=False
    selected=sorted(size,key=lambda k:-size[k])[:op['joint_islands']]
    cases=list(product((-1,1),repeat=len(selected)))
    safe={s:{a:True for a in ('plus','minus')} for s in cases}
    excluded=[];unbracketed=[];payments=[]
    upper=F(int(998000*float(Pmin)),1000000)
    if not ar(upper)<Pmin:raise ArithmeticError('Upper slope too near the radius')
    for k in op['direct_offsets']:
        r0=[(ds,p,K,i) for (ds,p,K),i in zip(rows,ids,strict=True)]
        if k:
            pair=ray.solve_shift(r0,k,len(ports[0][0]),upper,op['bisections'])
            if pair is None:unbracketed.append(k);continue
            c,cert=pair
        else:c=ar(0);cert=None
        # A true initial radius is an interval because of the monotone IVP bracket.
        # First use the exact dyadic old lower radius in the legacy helper, then override its tilted frame.
        dd=[(h/(1-(c/p)**2).sqrt(),K,i,0) for h,p,K,i in r0]
        L=sum(h for h,_,_,_ in dd)
        pv_true=[(p0_true,pv[0][1]),pv[1]]
        tilt=ray.tilted_ports(ports,k,c,pv_true)
        a=bend.inspect(tilt,L,B,k)['both_ends']
        if arb(a['lower'])>0:excluded.append(k)
        wc=None
        if k in old:
            wc=original_supports(ports,k,c,pv_true,L,B,old[k],mu,A)
        block=[]
        for sx in cases:
            choice=dict(zip(selected,sx,strict=True))
            rr=mer.reference(dd,B,choice)
            # The endpoint angular rate bound uses an enclosing radius/slope when the left data are interval-valued.
            read=mer.compare_directed(rr,tilt,np.arange(len(ports[0][0])),pv_true,B)
            ex=read['maxima_of_certified_point_excess'];joint=arb(ex['frame_and_chord']['interval'][0])>0
            for sign in ('plus','minus'):
                if joint or arb(ex[sign]['interval'][0])>0 or arb(ex['chord_minus_length']['interval'][0])>0 or ports[0][2]!=ports[1][2]:
                    safe[sx][sign]=False
            block.append(dict(signs=list(sx),lower_witnesses={key:val['interval'][0] for key,val in ex.items()}))
        payments.append(dict(offset=k,slope=str(c),length=str(L),end_bend=a,old_true_support=wc,common_tests=block,root=cert))
    removed=all(arb(z['old_true_support']['true_excess_upper'])<0 for z in payments if z['offset'] in old)
    covered=all(any(q['offset']==k for q in payments) for k in old)
    common=[dict(signs=list(s),spin=a) for s in cases for a in safe[s] if safe[s][a]]
    return dict(usable=bool(covered and removed and common and not excluded and not unbracketed),K_upper=str(Ksup),
        positive_blocks=selected,common_choices_remaining=common,new_endpoint_exclusions=excluded,unbracketed=unbracketed,
        both_previous_true_supports_strictly_cleared=bool(removed and covered),payments=payments)

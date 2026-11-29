"""Fixed K nonlinear half-infinite physical collar with original native stable amplitudes."""
from fractions import Fraction
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,HALF,MID,integral_power,matrix_norm,monotone_trans
from r735_paid_tail_beta_envelope import cap_mode
from r785_true_all_angle_darboux_force import top,hele


def norm(M):return I(matrix_norm(M))


def diagonal(j):
    k=j*j;a=integral_power(HALF,MID,-5);b0=I(256*k*(k-1))/B**2
    b=b0*integral_power(MID,ONE,3)
    if j>=2:
        trace=17-a*b;ls=32/(trace-monotone_trans(trace**2-64,'sqrt'));lu=trace-ls
        p=(a/(ls-1+a*b),ONE,ONE,(16-ls)/a)
        if (I(ls.norm())*1024).hi>=1 or lu.distance_from_zero()<=1:raise ArithmeticError('No ten-power physical dichotomy.')
        G=1024/(1-1024*I(ls.norm()))+1/(I(lu.distance_from_zero())-ONE/1024)
    else:
        ls=ONE;lu=I(16);p=(ONE,a/15,ZERO,ONE)
        G=1/(1-ONE/1024)+1/(16-ONE/1024)
    det=p[0]*p[3]-p[1]*p[2]
    inv=(p[3]/det,-p[1]/det,-p[2]/det,p[0]/det)
    return dict(k=k,K=(1+a)*(1+b),C=8*(64+2*b0)+256*k+8*k*b0+64+2*b0,
                p=norm(p),inv=norm(inv),ls=ls,lu=lu,G=G,P=p)


def err(d,L):
    delta=L/B;u=d['K']**2*d['C']*delta
    if u.hi>=I('.1').lo or (8*max(1,d['k'])*delta).hi>1:raise ArithmeticError('Dyadic matrix perturbation beyond the explicit R734 range.')
    return d['p']*d['inv']*16*d['K']*u/(1-u)


def deep_port(side,K,original,paid,once,weights,high,max_extra):
    if side not in (-1,1) or K<3 or set(weights)!={2,3} or set(high)!=set(range(4,K+1)):
        raise ValueError('Prescribe both original modes and every retained higher-frequency stable amplitude.')
    class CachedR735:
        def once(self,key,fn):
            if key not in paid:raise ValueError('Completed R735 amplitude record missing '+key)
            return paid[key]['data']
    modes={j:cap_mode(j,side,original,CachedR735()) for j in (2,3)}
    ds={j:diagonal(j) for j in range(K+1)};start=max(m['N'] for m in modes.values())
    # Source-only R734 eigencone propagates a genuine normalized signed mode; these scalar norm transforms are new.
    def basis_majorant(j,n):
        g=modes[j];q=ds[j]
        def calc():
            if n==g['N']:value=q['inv']*g['tail']
            else:
                p=I(*basis_majorant(j,n-1));e=err(q,L0/2**(n-1));value=p*(I(q['ls'].norm())+2*e)
            return [str(value.hi),str(value.hi)]
        return once(f'r785_original_stable_{side}_{j}_{n}',calc)
    tries=[]
    def evaluate(n):
        L=L0/2**n
        try:es={j:err(d,L) for j,d in ds.items()}
        except ArithmeticError as e:return dict(accepted=False,n=n,reason=str(e))
        if any((1024*(I(ds[j]['ls'].norm())+2*es[j])).hi>=1 for j in (2,3)):
            return dict(accepted=False,n=n,reason='Original edge decay slower than chosen weighted estimate.')
        U=top(*(2*d['K'] for d in ds.values()));P=top(*(d['p'] for d in ds.values()));Pi=top(*(d['inv'] for d in ds.values()))
        G=2+top(*(d['G'] for d in ds.values()));eps=top(*es.values())
        hom=U*P*G*eps*Pi
        if hom.hi>=I('.125').lo:return dict(accepted=False,n=n,reason='Full physical weighted linear correction norm',bound=hom.bounds())
        linear=ZERO
        for j in (2,3):
            a=sum((I(q.norm()) for q in weights[j]),ZERO)
            linear+=2*ds[j]['K']*ds[j]['p']*I(*basis_majorant(j,n))*a/L**10
        # These are *stable eigen-coordinate amplitudes at this cut* for the other modes, normalized by L^10.
        extra=sum((I(t.norm()) for j in high for t in high[j]),ZERO)
        seed=linear+U*P*extra
        M=I(max((4*seed).hi,I('1e-120').hi));W=ONE/32
        rhs_coeff=U*(1+16*P*G*Pi*U)
        try:H,lip,curl,v=hele(side,K,L,M)
        except ArithmeticError as e:return dict(accepted=False,n=n,reason=str(e),M=M.bounds())
        shrink=hom+rhs_coeff*lip/L**10
        # Split off the exact 2,3 rays. The homogeneous perturbation acts on X−X23.
        # Keeping its inhomogeneous upper bound hom*linear here is essential.
        B0=seed+hom*(M+linear)+rhs_coeff*H/L**10
        good=bool(shrink.hi<1 and B0.hi<=M.lo)
        sc={str(j):[q.bounds() for q in weights[j]] for j in (2,3)}
        return dict(accepted=good,side=side,K=K,n=n,cell_L=L.bounds(),actual_absolute_weighted_ball=M.bounds(),
          original_cell_majorants={str(j):dict(N=g['N'],cell=[v.bounds() for v in g['cell']],tail=g['tail'].bounds()) for j,g in modes.items()} if good else None,
          original_two_three_weights=sc,all_high_stable_cut_amplitudes={str(j):[q.bounds() for q in high[j]] for j in high},
          maps_ball_upper=B0.bounds(),contraction=shrink.bounds(),full_undiscarded_darboux_operator_upper=curl.bounds(),
          source_actual_stable_linear_upper=linear.bounds(),all_signed_modes_available_as_unique_implicit_field=True,
          complete_continuous_unprojected_Darboux_zero=None,cut_endpoint_point_estimate=None)
    for n in range(start,start+int(max_extra)+1):
        d=once(f'r785_nonlinear_true_port_s{side}_K{K}_n{n}',lambda n=n:evaluate(n))
        tries.append(dict(n=n,success=d['accepted'],reason=d.get('reason')))
        if d['accepted']:return dict(accepted=d,history=tries)
    return dict(accepted=None,history=tries)

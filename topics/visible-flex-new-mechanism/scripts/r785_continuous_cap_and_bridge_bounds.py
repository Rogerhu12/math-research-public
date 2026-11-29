"""Rigorous positive-cell bounds and exact C2 bridge for one continuous physical surface."""
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,monotone_trans
from r785_true_all_angle_darboux_force import top,force_terms


def as_bound(v):
    if isinstance(v,(list,tuple)):return I(I(*v).norm())
    return I(I(v).norm())


def geometric(lo,w,wp,deviation):
    p,er,et,err,ert,ett=deviation;m=1+w*w/2;delta=er+et;cross=er+m*et+er*et
    if max(delta.hi,cross.hi)>=1:return dict(available=False,reason='Undetermined singular value or normal.',
                                               deviation=[d.bounds() for d in deviation])
    normal=2*cross/(1-cross);t=top(wp+err,w/lo+normal/lo+ett)+normal/lo+ert
    return dict(available=True,curvature=(t/(1-delta)**2).bounds(),eta=(2*delta+delta**2).bounds(),
                relative_normal=normal.bounds(),deviation=[q.bounds() for q in deviation])


def all_inner_sectors(port,old,amplitudes,paid):
    if not old.get('available'):return dict(available=False,reason='Actual nonlinear cap interval not yet open.')
    side=port['side'];K=port['K'];n=port['n'];L=I(*port['cell_L']);M=I(*port['actual_absolute_weighted_ball'])
    v=force_terms(side,K,L,M);rho,J,lo=v['rho'],v['J'],v['lo'];h=rho*L;half=h/2
    f=J*M*L**10;p=v['cp']*M*L**9;q=v['ell']*v['cu']*M*L**7
    lin=[f,p,K*f/lo,q,K*p/lo,K*K*f/lo**2]
    true=[as_bound(x) for x in old['deviation_from_axis_in_F_Fr_Fphi_over_r_Frr_Frphi_over_r_Fphiphi_over_r2']]
    blend=[top(a,b) for a,b in zip(lin,true)]
    # Both Cartesian maps have the identical axis. Differentiate S*(native-deep) in physical r.
    blend[1]+=15*(lin[0]+true[0])/(8*half)
    blend[3]+=15*(lin[1]+true[1])/(4*half)+6*(lin[0]+true[0])/half**2
    blend[4]+=15*(lin[2]+true[2])/(8*half)
    seg=geometric(lo,8*L**3,8*v['ell']*L,blend)
    upper=[ZERO]*6;cut=L0/4
    if n<3:return dict(available=False,reason='True first accepted cut reaches the ordinary radial window.')
    bound=port['original_cell_majorants']
    for i in range(2,n):
        ll=L0/2**i;x=[ZERO]*6
        for j in (2,3):
            c=bound[str(j)]
            amplitude=as_bound(amplitudes[str((side,j))])
            u=as_bound(c['cell'][i]) if i<c['N'] else as_bound(c['tail'])/32**(i-c['N'])
            u*=amplitude;kk=j*j;j0=(1-L0/B)**(-kk)
            f=j0*u;of=32*j0*u/(rho*ll);p=kk*f/lo+of
            ell=1+(10*L0+15*B*monotone_trans(1024/ll**2,'ln')/4)/rho
            q=ell*of/ll**2
            for a,t in enumerate((f,p,j*f/lo,q,j*p/lo,kk*f/lo**2)):x[a]+=t
        upper=[top(a,b) for a,b in zip(x,upper)]
    ell=1+(10*L0+15*B*monotone_trans(1024/cut**2,'ln')/4)/rho
    body=geometric(lo,8*cut**3,8*ell*cut,upper)
    return dict(available=seg['available'] and body['available'],inner_blend=seg,middle_to_first_measured_radius=body,
                original_cell_count=n-2,positive_collar_R735_replayed_units=0,ordinary_certificate=None)

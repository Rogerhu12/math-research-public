"""Full whole-world signed columns, independent checks, and actual singular spectrum."""
import numpy as np
from scipy.linalg import qr,svd
from r894_massive_boundary_response_and_true_shape_columns import MassiveResponse
from r885_complete_named_scientific_operands import aid,raw,sha
from r894_doubly_marked_capacity_fields_and_real_paths import FixedChartDomainError,representation,read,residual

def complete_operator(book,world,params,level,opt,x,phi,freeze,base,geo,chart):
    labs,q=params;fix=(chart.width,chart.blend)
    key=[world.tag(params),level,list(fix),aid(x),aid(phi),sha(raw(geo['tests'])),
         None if freeze is None else freeze['identity']]
    R,mask=book.unit('full_base_capacity_space_and_frozen_geometry_residual',key,lambda:residual(base,geo,None,opt['weights']))
    def side(v):
        par=labs,v
        sp,sol,C,guard=representation(book,world,par,level,fixed=fix)
        rr=read(book,world,par,level,sp,sol,C,guard,x,phi,opt,freeze,opt['work_paths'])
        return rr,sol
    def direction(d,h,label):
        initial_step=h
        for attempt in range(7):
            h=initial_step*(.5**attempt)
            try:
                minus,s0=side(q-h*d);plus,s1=side(q+h*d)
            except FixedChartDomainError as err:
                reason=str(err)
                book.unit('infeasible_fixed_chart_in_signed_direction',[key,label,h],
                          lambda:dict(reason=reason,step=h,original_step=initial_step))
                if attempt==6:raise
            else:break
        def calc():
            m=minus['sc'];p=plus['sc']
            def diff(a,b):return (b-a)/(2*h)
            shape=base['mass']['variational_state']
            m0,m1=minus['mass'],plus['mass']
            obj=MassiveResponse.__new__(MassiveResponse);obj.__dict__.update(shape)
            dims=(len(obj.u),len(obj.phi),3)
            dz=[diff(m0['variational_state'][k],m1['variational_state'][k]).reshape(dims) for k in ('U','V')]
            direct=obj.variation(*dz)
            obs=[diff(m0['data'][k],m1['data'][k]) for k in ('primal','dual')]
            return dict(mass_envelope_variation=direct,mass_measured_difference=obs,
                mass_envelope_discrepancy=[float(np.linalg.norm(x-y)/max(1.,np.linalg.norm(x),np.linalg.norm(y)))
                                           for x,y in zip(direct,obs,strict=True)],
                row=diff(residual(minus,geo,mask,opt['weights'])[0],residual(plus,geo,mask,opt['weights'])[0]),
                six=diff(minus['six'],plus['six']),donor=diff(minus['m']['mean_tensor'],plus['m']['mean_tensor']),
                coframe=diff(minus['all_raw']['coframe'],plus['all_raw']['coframe']),
                wedge=diff(minus['all_raw']['wedge'],plus['all_raw']['wedge']),
                capacity=diff(s0['capacity'],s1['capacity']),B=diff(s0['B'],s1['B']),
                pair=[aid(q-h*d),aid(q+h*d)],actual_step=h,requested_step=initial_step,held_chart=list(fix),
                actual_level_status=[m['status'],p['status']],
                same_level_centered=(diff(m['centered'],p['centered']) if 'centered' in m and 'centered' in p else None))
        return book.unit('whole_physical_signed_column_on_two_real_capacity_solutions',[key,label,h],calc)
    cols=[]
    for i in range(len(q)):
        d=np.zeros(len(q));d[i]=1.
        cols.append(direction(d,opt['column_step'],['basis',i]))
    def reduce():
        J=np.stack([c['row'] for c in cols],axis=1);Q,T=qr(J,mode='economic')
        U,s,Vh=svd(T,full_matrices=False,lapack_driver='gesvd')
        return dict(J=J,s=s,Vh=Vh,b=U.T@(Q.T@R),labels=list(map(list,labs)))
    op=book.unit('complete_elliptic_shape_QR_spectrum',key,reduce)
    checks=[]
    for seed in opt['seeds']:
        d=np.random.default_rng(seed).normal(size=len(q));d/=np.linalg.norm(d)
        v=direction(d,opt['check_step'],['independent',seed])
        def inspect():
            out=dict(direction=d)
            for name in ('row','six','wedge','coframe','capacity','donor'):
                Jd=sum(a*c[name] for a,c in zip(d,cols,strict=True));fd=v[name]
                out[name]=float(np.linalg.norm(Jd-fd)/max(1.e-12,np.linalg.norm(Jd),np.linalg.norm(fd)))
                out['actual_'+name]=fd;out['linear_'+name]=Jd
            return out
        z=book.unit('independent_checked_whole_physical_capacity_direction',[key,seed],inspect)
        checks.append({k:z[k] for k in ('row','six','wedge','coframe','capacity','donor')})
    return op,checks

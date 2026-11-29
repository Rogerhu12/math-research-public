"""Full signed boundary-value operator, including the fixed-material cone variation at both marked circles."""
import numpy as np
from scipy.linalg import qr,svd
from r859_material_two_jets_with_variations import lift
from r885_complete_named_scientific_operands import aid,sha,raw
from r897_shared_periodic_cone_development_and_port_angles import primitive_table,Chart,A,B,M
from r897_two_unfilled_wings_and_shared_endpoint_material_jets import LFT,RGT
from r897_full_two_wing_material_and_moving_shape_observations import read,residual

def cone_variation(W,par,direction,p):
    labs,q=par;v=np.zeros(4);h=np.zeros(4)
    for k,val,dv in zip(labs,q,direction,strict=True):
        if k[0]=='cone':v[k[3]]=val;h[k[3]]=dv
    dx,dy,dc,ds=np.cos(v)*h*np.array([.0026,.0026,.0005,.0008])
    on,angles=np.meshgrid([LFT,RGT],p,indexing='ij')
    f=W.read(par,on,angles,'band');th=f['theta'];sn=np.sin(th);cs=np.cos(th)
    n=W.opt['periodic_cells']
    def table(a,b):
        return W.book.unit('two_fixed_basis_integrals_of_the_moving_cone_development',[a,b,n],
                           lambda:primitive_table((0.,0.,[(3,a,b)]),n))
    zero=Chart(table(0.,0.));X=Chart(table(1.,0.));Y=Chart(table(0.,1.))
    z=lift(th);_,x,y=zero.components(z);_,xx,xy=X.components(z);_,yx,yy=Y.components(z)
    wx=dc*(xx.value-x.value)+ds*(yx.value-x.value)
    wy=dc*(xy.value-y.value)+ds*(yy.value-y.value)
    d=A-B*cs;l=np.sqrt(d*d+(B*sn)**2+M*M);nrm=np.hypot(d,M)
    e=np.stack(((A*cs-B)/l,A*sn/l,M/l),axis=-1)
    normal=np.stack((-M*cs/nrm,-M*sn/nrm,d/nrm),axis=-1);tan=np.cross(normal,e)
    g=dc*np.cos(3*th)+ds*np.sin(3*th);gp=3*(-dc*np.sin(3*th)+ds*np.cos(3*th))
    v2=np.stack((g*cs-gp*sn,g*sn+gp*cs,0*g),axis=-1)
    lead=np.array([dx,dy,0.])+v2
    continuum=lead-e*wx[...,None]-tan*wy[...,None]
    # The finite angular Hermite map need not satisfy the exact development
    # derivative identity F_phi=q(zT-be). Use its own actual angular jet.
    base=W.instance(par).chart;_,aoff,boff=base.components(lift(th))
    b=boff.value;along=np.sqrt(on*on-b*b);angular=f['six'][...,2,:]
    finite=lead-e*(wx+b*wy/along)[...,None]-angular*(wy/(base.q*along))[...,None]
    return continuum,finite

def operator(W,par,x,p,base,geo,frozen,opt,n):
    labs,q=par;ft=None if frozen is None else frozen['identity']
    key=[W.tag(par),aid(x),aid(p),ft,sha(raw(geo['tests'])),n]
    R,mask=W.book.unit('whole_two_wing_model_at_this_closed_shell',key,lambda:residual(base,geo,None,opt['weights']))
    def direction(d,h,tag):
        attempted=h
        for attempt in range(7):
            h=attempted*2.**-attempt
            try:
                states=[]
                for sgn in (-1,1):
                    v=labs,q+sgn*h*d
                    states.append(read(W,v,x,p,frozen,opt['cut_angles'][0],opt['return_orders'][0]))
                break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                why=str(err)
                W.book.unit('signed_wing_operator_domain_rejection',[key,tag,h],lambda:dict(reason=why))
                if attempt==6:raise
        analytic,finite_chart=cone_variation(W,par,d,p)
        vm=W.read((labs,q-h*d),*np.meshgrid([LFT,RGT],p,indexing='ij'),'band')['six']
        vp=W.read((labs,q+h*d),*np.meshgrid([LFT,RGT],p,indexing='ij'),'band')['six']
        def calculate():
            m,a=states
            dif=lambda x,y:(y-x)/(2*h)
            return dict(row=dif(residual(m,geo,mask,opt['weights'])[0],residual(a,geo,mask,opt['weights'])[0]),
                 six=dif(m['six'],a['six']),physical_cuts=dif(m['cut']['all_six'],a['cut']['all_six']),
                 mean=dif(m['m']['mean_tensor'],a['m']['mean_tensor']),continuum_formula_evaluated_on_finite_chart=analytic,finite_chart_port_position_column=finite_chart,
                 finite_port_position_column=dif(vm[...,0,:],vp[...,0,:]),
                 h=h,original_step=attempted,minus=aid(q-h*d),plus=aid(q+h*d))
        return W.book.unit('full_signed_material_column_and_two_centered_seam_derivatives',[key,tag,h],calculate)
    cols=[]
    for i in range(len(q)):
        d=np.zeros(len(q));d[i]=1.
        cols.append(direction(d,opt['column_step'],['basis',i]))
    def reduce():
        J=np.stack([v['row'] for v in cols],axis=1);Q,T=qr(J,mode='economic')
        U,s,Vh=svd(T,full_matrices=False,lapack_driver='gesvd')
        return dict(J=J,s=s,Vh=Vh,b=U.T@(Q.T@R),labels=list(map(list,labs)))
    op=W.book.unit('real_complete_two_wing_all_shape_and_material_spectrum',key,reduce)
    checks=[]
    for seed in opt['seeds']:
        d=np.random.default_rng(seed).normal(size=len(q));d/=np.linalg.norm(d)
        z=direction(d,opt['check_step'],['independent',seed])
        def verify():
            out=dict(direction=d)
            for key0 in ('row','six','physical_cuts','mean'):
                v=sum(a*c[key0] for a,c in zip(d,cols,strict=True));fd=z[key0]
                out[key0]=float(np.linalg.norm(v-fd)/max(1.e-12,np.linalg.norm(v),np.linalg.norm(fd)))
                out['actual_'+key0]=fd;out['applied_'+key0]=v
            v=z['finite_chart_port_position_column'];fd=z['finite_port_position_column']
            ideal=z['continuum_formula_evaluated_on_finite_chart']
            out['continuum_vs_finite_checkpoint']=float(np.max(abs(ideal-v)))
            out['continuum_vs_signed_observation']=float(np.max(abs(ideal-fd)))
            out['port_absolute']=float(np.max(abs(v-fd)))
            out['port_relative']=float(np.linalg.norm(v-fd)/max(1e-12,np.linalg.norm(v),np.linalg.norm(fd)))
            return out
        ans=W.book.unit('independent_two_wing_full_vector_and_cone_shape_identity',[key,seed],verify)
        checks.append({k:ans[k] for k in ('row','six','physical_cuts','mean','port_absolute','port_relative','continuum_vs_finite_checkpoint','continuum_vs_signed_observation')})
    return op,checks

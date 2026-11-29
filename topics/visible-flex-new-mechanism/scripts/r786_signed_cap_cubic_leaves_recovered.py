"""Signed R786 cubic integration on the actual shallow cap leaves, with regular-end clamps."""
from bisect import bisect_right
from fractions import Fraction as F
from r734_true_dyadic_tail import I,ONE,ZERO,B,hull,sym,monotone_trans
from r772_paid_true_ray import RATIOS,BASE_LENGTH,into_interval,values,matvec,reverse,inter
from r776_signed_second_order_cells import true_leaves,signed_field,material,fourier_force,TARGETS
from r780_physical_cap_functionals import AMPLITUDES,physical
from r780_global_two_boundary_shape import beta0,other_low_positions
from r780_all_six_second_order_coefficients import Radial,Series,series,harmonic,cast
from r786_cubic_physical_projection_recovered import cubic,derivative,plus
from r786_true_cap_cubic_bounds_recovered import pack,unpack,line,mag


def world_tangents(r,w,first,second,tilt):
    m=monotone_trans(1+w*w,'sqrt');mu=w*w/(m*(1+m));a=mu*m/(1+m)
    # a=(m-1)/(m+1) with the same exact slope. Compose in material angle.
    X,Y,X1,Y1=[series(0) for _ in range(4)]
    for order,values_ in ((1,first),(2,second)):
        for j,(b,d) in values_.items():
            u=harmonic(order,j,b,order==2);v=harmonic(order,j,d,order==2)
            X+=u;Y+=v
            if order==1:X1+=u;Y1+=v
    bx=X.angle()-Y1*X1.angle().angle();de=Y-Y1*Y1.angle()
    al=Y*(1-mu)+X*mu-Y1*(Y1*(1-mu)+X1*mu).angle()
    ii=Series({(0,0):(cast(0),cast(1))})
    er=Series({(0,1):(cast(1),cast(0))})
    ep=er*(1-ii*de-de*de*cast(I('.5')));co=1-al*al*cast(I('.5'))
    proj=series(1-mu)-bx*mu
    shap=1+bx*((1-a)/2)-bx*bx*(a/2+(1-a)**2/8)
    pr=(ep*(co*proj+ii*al)*m,shap*co*w)
    pt=(ep*(-proj*al+ii*co)*r,-shap*al*(r*w/m))
    def val(obj):
        return tuple({n:(z[0].v,z[1].v) for (o,n),z in x.terms.items() if o==2} for x in obj)
    pr,pt=val(pr),val(pt)
    def put(table,k,c):table[k]=plus(table.get(k,(ZERO,ZERO)),c)
    put(pr[0],0,(tilt*w,ZERO))
    for sign in (-1,1):
        put(pr[1],sign,(-tilt/2,ZERO));put(pt[1],sign,(ZERO,-sign*tilt*r/2))
    return pr,pt,tuple(map(derivative,pr))


def polar(pairs,high,r,w,beta):
    m=monotone_trans(1+w*w,'sqrt');mu=w*w/(m*(1+m))
    first={j:((m+1)*H/(j*w),j*m*m*f/(r*w)-w*H/j) for j,(f,H) in pairs.items()}
    (b,d),(c,e)=first[2],first[3]
    u,v=d/m+mu*b,e/m+mu*c;t=2*(d/m-mu*b);p=3*(e/m-mu*c)
    z=r*(t*v-p*u+u*v)/2
    cross=((2*b*v-3*c*u)/(m+1)-(2*u*e-3*v*d))/2
    K=other_low_positions(r,w,pairs)[0];X=beta-K/2+w*z/r-w*cross/m
    second={1:((m+1)*X/w-z/(r*mu/m),X/w)}
    for j,(f,H) in high.items():second[j]=((m+1)*H/(j*w),j*m*m*f/(r*w)-w*H/j)
    return first,second


def complete_side(rays,s,n,amps,initial,beta,tilt,clamps,book,fac):
    rho=into_interval(RATIOS[s]);R=rho*B;length=BASE_LENGTH*F(2)**(-n);L=into_interval(length)
    key=f'r786_shallow_{s}_{n}_{fac}'
    def prepare():
        leaves={j:true_leaves(q.paid,s,j,n,q.lines[n]['depth']) for j,q in rays.items()}
        edges={j:[p.left for p in row] for j,row in leaves.items()}
        low={j:signed_field(rays[j],n,leaves[j]) for j in (2,3)}
        base=sorted({F(1),*(p for q in edges.values() for p in q)})
        grid=[]
        for u,v in zip(base,base[1:]):
            grid.extend((u+(v-u)*i/fac,u+(v-u)*(i+1)/fac) for i in range(fac))
        panels=[];indices=[]
        for l,h in grid:
            ix={j:bisect_right(edges[j],l)-1 for j in rays}
            r,w,wp=material(s,length,hull(into_interval(l),into_interval(h)))
            pairs={j:tuple(amps[j]*v for v in physical(s,L,r,w,j,low[j][ix[j]])) for j in (2,3)}
            m=monotone_trans(1+w*w,'sqrt')
            first={j:((m+1)*v/(j*w),j*m*m*u/(r*w)-w*v/j) for j,(u,v) in pairs.items()}
            _,force=fourier_force(r,w,wp,first,AMPLITUDES)
            dt=into_interval(h-l);dr=s*rho*L*dt
            source={}
            for j in TARGETS:
                k=j*j;S=r*w*force[j][1]/(j*m*m)
                source[j]=(dt*s*rho*L*(R/r)**k*S,
                           -dt*32*k*rho*rho*(r/R)**k*w*S/(r*L**3))
            panels.append(dict(r=r,w=w,low=pairs,inc=source,
                        step_beta=dr*beta0(r,w,pairs),dr=rho*L*dt))
            indices.append([ix[j] for j in TARGETS])
        pos=beta
        for v in reversed(panels):
            step=v.pop('step_beta');v['beta']=pos+hull(ZERO,ONE)*step;pos+=step
        return dict(panel_rows=[pack(v) for v in panels],index=indices,beta_end=pos.bounds(),
                    targets={str(j):[[pack(u.matrix),pack(u.partial)] for u in leaves[j]] for j in TARGETS})
    data=book.once(key+'_all_true_leaf_sources_and_beta',prepare)
    panels=[unpack(v) for v in data['panel_rows']];indices=data['index']
    high={};outstate={}
    for col,j in enumerate(TARGETS):
        def transfer(col=col,j=j):
            matrices=[(values(m),values(p)) for m,p in data['targets'][str(j)]]
            increments=[(ZERO,ZERO) for _ in matrices]
            absinc=[[ZERO,ZERO] for _ in matrices]
            for v,ix in zip(panels,indices):
                i=ix[col];z=matvec(matrices[i][1],v['inc'][j])
                increments[i]=plus(increments[i],z)
                for k in (0,1):absinc[i][k]+=mag(z[k])
            state=initial[j];jump=(ZERO,ZERO);fields=[None]*len(increments)
            for i in reversed(range(len(increments))):
                matrix,partial=matrices[i];previous=state
                state=plus(matvec(matrix,state),increments[i])
                jump=plus(matvec(matrix,jump),increments[i])
                # The original single-leaf moment boxes cover arbitrary subsegments.
                width=(sym(absinc[i][0].hi),sym(absinc[i][1].hi))
                fields[i]=plus(matvec(partial,previous),width)
            end=(state[0],16*state[1]);ray=rays[j];axis,p=line(ray,n+1)
            axis0,p0=line(ray,n);other=1-axis
            det0=inter(p0[0]*initial[j][1]-p0[1]*initial[j][0],sym(clamps['this'][j].hi))
            gain=ray.normalized_state(n+1)[axis]/ray.normalized_state(n)[axis0]
            M=values(ray.paid(ray.key(n)+'_depth'+str(ray.lines[n]['depth'])+'_complete'))
            last_jump=(jump[0],16*jump[1])
            accurate=gain*initial[j][axis0]+(1-2*axis0)*M[2*axis+1-axis0]*det0+last_jump[axis]
            v=list(end);v[axis]=inter(v[axis],accurate)
            v[other]=inter(end[other],p[other]*v[axis]+sym(clamps['next'][j].hi))
            return dict(all_leaf_fields=[pack(z) for z in fields],end=pack(v))
        paid=book.once(key+'_physical_inhomogeneous_transfer_'+str(j),transfer)
        high[j]=[values(z) for z in paid['all_leaf_fields']];outstate[j]=values(paid['end'])
    cumulative={2:ZERO,3:ZERO}
    for panel_id in reversed(range(len(panels))):
        def contribution():
            v=panels[panel_id];ix=indices[panel_id];r,w=v['r'],v['w']
            hs={j:physical(s,L,r,w,j,high[j][ix[col]]) for col,j in enumerate(TARGETS)}
            first,second=polar(v['low'],hs,r,w,v['beta'])
            actual=cubic(r,w,v['low'],*world_tangents(r,w,first,second,tilt))
            term={j:v['dr']*actual[j] for j in (2,3)}
            return dict(signed_term=pack(term),cumulative=pack({j:cumulative[j]+term[j] for j in (2,3)}))
        paid=book.once(key+'_signed_world_load_'+str(panel_id),contribution)
        cumulative={j:I(*paid['cumulative'][str(j)]) for j in (2,3)}
    return pack(dict(state=outstate,beta=I(*data['beta_end']),total=cumulative,panels=I(len(panels))))

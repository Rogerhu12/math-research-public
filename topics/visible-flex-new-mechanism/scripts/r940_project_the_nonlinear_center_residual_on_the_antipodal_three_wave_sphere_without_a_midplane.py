"""Check full polar compatibility on the antipodally centered three-wave cylinder."""
from pathlib import Path
import argparse,json
import numpy as np
import r940_compute_the_second_and_third_order_whole_cap_obstruction_at_the_mixed_curvature_sphere_mode as ode
import r940_fit_both_complete_unequal_positive_caps_to_the_actual_edges_of_the_finite_developable_cylinder as geom

def calculation(n,lo,out):
    m=3;L=.95;profile=geom.Shoulder(L,1.5)
    def base(s):
        alpha,n_=profile.angle(s)
        return alpha,profile.solve(s)[0],n_
    # The radial P,Z depend only on the meridian. Use the actual three-wave
    # U,W rather than the two-wave state carried by the helper's constructor.
    fp=ode.homogeneous(m,base,0,L);p=base(L)[1];u1,w1=fp(L)
    ell=-2*p*p*w1/(m*u1)
    def cyl(s):
        v=np.asarray(s)
        return np.zeros_like(v)+np.pi/2,np.zeros_like(v)+p,np.zeros_like(v)
    t=2*np.pi*np.arange(48)/48
    xs=[np.linspace(lo,np.pi/2,n+1),np.linspace(0,L,n+1),np.linspace(0,ell/2,n//2+1)]
    bs=[ode.sphere_base,base,cyl]
    reg=np.tan(xs[0]/2)**m
    pairs=[(reg,reg),fp(xs[1]),(np.full_like(xs[2],u1),w1+m*u1*xs[2]/p**2)]
    V=[ode.positions(x,t,b,m,*uv,np.zeros_like(x)) for x,b,uv in zip(xs,bs,pairs)]
    dV=[ode.derivatives(x,v) for x,v in zip(xs,V)]
    def through(k,info,start):
        y=start;states=[]
        for x,b,(fg,h) in zip(xs[1:],bs[1:],info[1:]):
            f=ode.forced_belt(k,x[-1],b,fg,y);states.append(f(x));y=f(x[-1])
        return states
    def forced(k,dW=None):
        info=[ode.force(x,t,b,k,d,None if dW is None else dW[i]) for i,(x,b,d) in enumerate(zip(xs,bs,dV))]
        fc=info[0][0];x=xs[0]
        if k:
            di=ode.regular_difference(k,fc,lo,np.pi/2)
            D=di(np.pi/2)[0];start=np.array([D/2,-D/2])
        else:start=np.zeros(2)
        middle=through(k,info,start)[-1][:,-1]
        zero=[(lambda s:np.zeros(2),np.zeros_like(x)) for x in xs]
        # Even harmonics from the quadratic source must have zero central
        # vertical displacement U. Odd harmonics must have zero horizontal W.
        idx=k%2
        hom=through(k,zero,np.array([1.,1.]) if k else np.array([1.,0.]))[-1][:,-1]
        row=dict(mode=k,slot='W' if idx else 'U',denom=float(hom[idx]),residual=float(middle[idx]))
        if dW is not None:return row
        mult=-middle[idx]/hom[idx]
        start+=mult*(np.ones(2) if k else np.array([1.,0.]))
        if k:
            def plus(s,y):
                a,b=fc(s);return [k*y[0]/np.sin(s)+a+b]
            total=ode.solve(plus,np.pi/2,lo,[sum(start)])(x)[0]
            diff=di(x)[0];u=(total+diff)/2;w=(total-diff)/2
        else:
            u=ode.solve(lambda s,y:[fc(s)[0]],np.pi/2,lo,[start[0]])(x)[0];w=np.zeros_like(u)
        states=[[u,w]]+through(k,info,start)
        X=[ode.positions(x,t,b,k,*uv,h) for x,b,uv,(_,h) in zip(xs,bs,states,info)]
        row['matched_residual']=float(states[-1][idx,-1])
        return X,row
    q0=forced(0);q6=forced(6);W=[a+b for a,b in zip(q0[0],q6[0])];dW=[ode.derivatives(x,y) for x,y in zip(xs,W)]
    cub=forced(3,dW);err=[ode.strain_error(x,t,b,first,second) for x,b,first,second in zip(xs,bs,dV,dW)]
    row=dict(n=n,lo=lo,ell=float(ell),first_center=pairs[-1][1][-1],quadratic=[q0[1],q6[1]],cubic=cub,
             quadratic_gram=err,positions=[float(abs(W[i][-1]-W[i+1][0]).max()) for i in [0,1]])
    fields=dict(material_angle=t,summary=json.dumps(row))
    for i in range(3):fields.update({f's{i}':xs[i],f'V{i}':V[i],f'Z{i}':W[i]})
    np.savez_compressed(out/f'antipodal-sphere-{n}.npz',**fields)
    print('TRUE_ANTIPODAL_CUBIC',json.dumps(row),flush=True)
    return row
def main(out):
    out.mkdir(parents=True,exist_ok=True);rows=[]
    for n,lo in [(256,.004),(512,.002),(1024,.001),(1536,.0006)]:
        rows.append(calculation(n,lo,out));(out/'ordered-results.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)

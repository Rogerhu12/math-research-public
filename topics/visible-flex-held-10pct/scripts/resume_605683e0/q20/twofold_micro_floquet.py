"""Transfer all 24 physical even Jacobi modes across a fixed, nonmonotone twofold annulus."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from regular_cap_darboux import R,W,digest,write
from regular_flat_inputs import values
from regular_tensor_cap import polynomials
from twofold_micro_native import CONFIG,EXPECTED,GRAPH,data

HI=Q(5,4);LOW=HI/41;RISE=Q('1.97');FALL=Q('1.48');PART=Q('.19');RO=Q('.003')
GAMMA=Q(float(1.1));AA=GAMMA*Q(W)/Q(R);K=15*Q(W)/(8*Q(R));MODES=np.arange(2,49,2)

def bez(c,x):
    v=list(c)
    while len(v)>1:v=[(1-x)*a+x*b for a,b in zip(v,v[1:])]
    return v[0]

def derivative(c,d):
    return [(len(c)-1)*(b-a)/d for a,b in zip(c,c[1:])]

def lift(c):
    n=len(c)
    return [c[0]]+[Q(i,n)*c[i-1]+Q(n-i,n)*c[i] for i in range(1,n)]+[c[-1]]

def polynomial_range(c,depth=5):
    if not depth:return min(c),max(c)
    left=[c[0]];right=[c[-1]]
    while len(c)>1:
        c=[(a+b)/2 for a,b in zip(c,c[1:])]
        left.append(c[0]);right.append(c[-1])
    a,b=polynomial_range(left,depth-1);d,e=polynomial_range(right[::-1],depth-1)
    return min(a,d),max(b,e)

def regular(r):
    v=(r/Q(R))**2
    return K*(1-2*v/3+v*v/5),K*(-4*v/3+4*v*v/5),K*(-8*v/3+16*v*v/5)

def fixed_cells():
    cells=[];t=Q(0)
    def add(d,left,right):
        nonlocal t
        a,b,c=left;v,w,z=right
        co=[a,a+d*b/5,a+2*d*b/5+d*d*c/20,v-2*d*w/5+d*d*z/20,v-d*w/5,v]
        cells.append((t,t+d,co));t+=d
    def c(x):return x,Q(0),Q(0)
    add(Q('1.6'),(AA,-AA,AA),c(HI))
    for j in range(7):
        for d,a,b in [(Q('.33'),HI,HI),(FALL,HI,LOW),(Q('.35'),LOW,LOW),(RISE,LOW,HI)]:
            add(d,c(a),c(b))
    z=PART/FALL;v=10*z**3-15*z**4+6*z**5
    last=(HI+(LOW-HI)*v,(LOW-HI)*30*z*z*(1-z)**2/FALL,(LOW-HI)*60*z*(1-z)*(1-2*z)/FALL**2)
    add(PART,c(HI),last);add(Q('3.75'),last,regular(RO))
    return cells

def certificate(cells):
    ranges=[];der=[]
    for left,right,c in cells:
        ranges.append(polynomial_range(c))
        dx=lift(derivative(c,right-left))
        der.append(polynomial_range([a+b for a,b in zip(c,dx)]))
    amin=min(v[0] for v in ranges);amax=max(v[1] for v in ranges)
    dw=max(max(abs(l),abs(r)) for l,r in der)
    assert amin>Q('.023') and max(amax,dw)<Q('2.1')
    return dict(annulus_a_lower_exact=str(amin),annulus_a_upper_exact=str(amax),
        annulus_abs_wprime_exact_upper=str(dw),a_lower=float(amin),a_upper=float(amax),abs_wprime_upper=float(dw),
        metric='r^2 dtheta^2+(1+w^2)dr^2, w=r*a(log(r/ri)); exact 0.003 outer join and w,wprime,wsecond common at both ends',
        ri_exact='(3/1000)*exp(-'+str(cells[-1][1])+')',ri=float(RO)*math.exp(-float(cells[-1][1])),
        cells=[dict(x0=str(l),x1=str(r),bernstein=list(map(str,c))) for l,r,c in cells],
        scope='Exact rational Bernstein subdivision on all connector and periodic cells. The original regular interval has w/r<=K and |wprime|<=K; the inner scaled rotational template has its separately recorded <3.016 bound.')

def numerical(cells):
    bound=float(cells[-1][1]);ri=float(RO)*math.exp(-bound);L=math.log(R/ri)
    tabs=[]
    for l,r,c in cells:
        c1=derivative(c,r-l);tabs.append((float(l),float(r),np.array(c,float),np.array(c1,float)))
    def reg(x):
        z=(ri*math.exp(x)/R)**2;k=float(K)
        return k*(1-2*z/3+z*z/5),k*(-4*z/3+4*z*z/5)
    def vals(x):
        if x>=bound:return reg(x)
        lo,hi,c,d=tabs[np.searchsorted(ends,x,side='right')]
        z=max(0.,min(1.,(x-lo)/(hi-lo)))
        # Degree four/five in Bernstein form. This loop is in the ODE kernel.
        y=1-z
        return (c[0]*y**5+5*c[1]*z*y**4+10*c[2]*z*z*y**3+10*c[3]*z**3*y*y+5*c[4]*z**4*y+c[5]*z**5,
                d[0]*y**4+4*d[1]*z*y**3+6*d[2]*z*z*y*y+4*d[3]*z**3*y+d[4]*z**4)
    ends=np.array([t[1] for t in tabs])
    return ri,L,vals,list(ends)+[L]

def transfer(cells,H,D,sub):
    ri,L,at,breaks=numerical(cells);m=MODES
    y=np.vstack([np.ones(len(m)),R*D/m])
    logs=np.zeros(len(m));xx=[];yy=[];ll=[];u=0
    def rhs(x,Y):
        a,d=at(x);s=d/a;b,v=Y.reshape(2,-1)
        return np.r_[m*v-2*b,m*(1+s)*b-(2+s)*v]
    for right in breaks:
        for v in np.linspace(u,right,max(2,math.ceil((right-u)/.30)+1))[1:]:
            t=np.linspace(u,v,max(3,math.ceil((v-u)/sub)+1))
            sol=solve_ivp(rhs,(u,v),y.ravel(),t_eval=t,method='DOP853',rtol=2e-11,atol=1e-14,max_step=min(.035,v-u))
            if not sol.success:raise ArithmeticError(sol.message)
            z=sol.y.T.reshape(-1,2,len(m));xx.extend(t[:-1]);yy.extend(z[:-1]);ll.extend([logs.copy()]*(len(t)-1))
            scale=np.max(abs(z[-1]),axis=0)
            if np.any(scale<=0) or not np.all(np.isfinite(scale)):raise ArithmeticError('Singular projective normalization')
            y=z[-1]/scale;logs+=np.log(scale);u=v
    xx.append(u);yy.append(y);ll.append(logs.copy())
    x=np.array(xx);y0=np.array(yy);all_logs=np.array(ll)
    factor=(H/R**2)/y[0];z=y0*np.exp(all_logs-logs)[:,None,:]*factor
    assert np.max(abs(z[-1,0]*R**2-H))<1e-14
    radius=ri*np.exp(x);a,da=np.array([at(t) for t in x]).T
    raw_log=np.where(H!=0,np.log(np.maximum(abs(factor),1e-320))-logs+2*np.log(ri),-np.inf)
    return dict(x=x,r=radius,a=a,dx_a=da,H_over_r2=z[:,0],Hx_over_mr2=z[:,1],
        H_inner=ri**2*z[0,0],log10_abs_H_inner=raw_log/np.log(10),outer_D=m*y[1]/(R*y[0]),
        source_H=H,source_D=D)

def turn(field,angular):
    u=field['H_over_r2'];p=field['Hx_over_mr2'];a=field['a'];r=field['r'];m=MODES
    t=2*np.pi*np.arange(angular)/angular;cs=np.cos(m[:,None]*t);sn=np.sin(m[:,None]*t)
    A=[];D=[];dr=[];linear=[];fail=0;mu=[]
    for i in range(len(r)):
        w=r[i]*a[i];E=1+w*w;e=math.sqrt(E);U=u[i]/a[i]
        B=(m*p[i]/a[i])@cs;P=(-m*U)@sn;V=(-m*m*U)@cs
        twice=P*P;c=1-w*w*twice
        linear.append(float(np.max(abs(B+E*V))))
        def evaluate(b):
            total=B+b;S=twice+total*total/E;d=1-w*w*S
            if min(d)<=0 or min(c)<=0:raise ValueError('Height gradient outside the Darboux graph')
            droot=np.sqrt(d)
            f=(-1/(e*(1+e))+S/(1+droot)+total*V/(e*c))/droot
            return float(np.mean(f)),min(total+E*V),min(d)
        b=max(.0,.005-min(B+E*V));v=2.5
        try:
            if evaluate(b)[0]>0 or evaluate(v)[0]<0:raise ValueError('No bracket on positive A')
            b=brentq(lambda v:evaluate(v)[0],b,v,xtol=5e-15,rtol=1e-14)
            defect,margin,domain=evaluate(b);mu.append(b);A.append(margin);D.append(domain);dr.append(abs(defect))
        except ValueError:
            fail+=1;mu.append(np.nan);A.append(np.nan);D.append(np.nan);dr.append(np.nan)
    return dict(angles=angular,radial=len(r),unbracketed=fail,maximum_linear_dA=max(linear),
        minimum_sample_A=float(np.nanmin(A)),minimum_sample_D=float(np.nanmin(D)),maximum_normalized_turn_residual=float(np.nanmax(dr)),
        sampled_mean_range=[float(np.nanmin(mu)),float(np.nanmax(mu))],worst_A_r=float(r[np.nanargmin(A)])),np.array(mu)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('template','tensor','joint','basis','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);cells=fixed_cells();cert=certificate(cells)
    ten,field,basis=[data(o,n,d) for o,n,d in zip((a.tensor,a.joint,a.basis),('tensor.npz','cap-field.npz','cartesian-cap-basis.npz'),EXPECTED)]
    poly,definition=polynomials(ten,field,basis);assert definition['exact_common_cartesian_twojet']
    port=json.loads(data(a.template,'linear-port.json').read_text())
    assert port['config_sha256']==CONFIG and port['graph_sha256']==GRAPH and len(port['D'])==24
    H=np.array([float(values(poly[2,int(m)],Q(1))[0]) for m in MODES])
    field=transfer(cells,H,np.array(port['D']),.014)
    a512,mean512=turn(field,512);a1024,mean1024=turn(field,1024)
    field['sampled_nonlinear_mean1024']=mean1024;np.savez_compressed(a.out/'linear-whole-field.npz',**field)
    rec=dict(config=cert,template=CONFIG,graph=GRAPH,source_shoulder_tensor=EXPECTED[0],source_disk=EXPECTED[1],source_cartesian_basis=EXPECTED[2],
        q120_boundary_H=H.tolist(),inner_H=field['H_inner'].tolist(),outer_zero_D=field['outer_D'].tolist(),
        sampled_turn512=a512,sampled_turn1024=a1024,field_sha=digest(a.out/'linear-whole-field.npz'),
        inner_U2=float(field['H_over_r2'][0,0]/float(AA)),
        scope='Full finite physical linear 24-mode transfer and a nonlinear scalar mean-turn solve on each sampled ring. Nonlinear annular evolution, full boundary feedback and actual geometric certificates are separate.',
        inner_height_underflow=[int(m) for m,h,z in zip(MODES,field['H_inner'],H) if z!=0 and h==0])
    write(a.out/'return.json',rec)
    print('FULL-M2-JACOBI',json.dumps({k:v for k,v in rec.items() if k not in ('config','inner_H','q120_boundary_H','outer_zero_D')}),
          json.dumps(dict(ri=cert['ri'],background_wprime=cert['abs_wprime_upper'],a_lower=cert['a_lower'],
            inner_H2=rec['inner_H'][0],D2=rec['outer_zero_D'][0])),flush=True)

if __name__=='__main__':main()

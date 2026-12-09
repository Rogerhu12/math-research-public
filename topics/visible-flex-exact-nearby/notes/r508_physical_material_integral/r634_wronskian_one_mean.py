"""The two true R530 coefficient means of the two exact material mean seeds."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from nonlinear_optical_exterior_mass import field_rows
from p24_wave_exterior import Angular
from r508_material_inner import J
from r508_material_scalar import Ball, Scalar, root_table
from r607_incoming_body_transfer import geometry
from r617_signed_turn_profiles import lower, upper, perturbation, cube_root
from r634_joint_physical_turns import read, RANK


def interval(lo, hi):
    return Ball.endpoints(np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf))


def bounds(x):
    return [float(np.min(lower(x))),float(np.max(upper(x)))]



def tight_mul(a,b):
    al,au=lower(a),upper(a)
    bl,bu=lower(b),upper(b)
    vals=np.broadcast_arrays(al*bl,al*bu,au*bl,au*bu)
    return interval(np.min(vals,axis=0),np.max(vals,axis=0))


def positive_power(a,exponent):
    l=float(lower(a));r=float(upper(a))
    if not 0<l<=r: raise ArithmeticError("positive power domain")
    # Use monotonicity on the two point endpoints and verify the closure
    # by cubing directed candidate supports via cube_root().
    def power6(x):
        t=cube_root(Ball(x).sqrt()).recip()
        if exponent==1: return t
        return t*t*t*t*t
    return interval(float(lower(power6(r))),float(upper(power6(l))))


def mean(value,jac):
    return tight_mul(value,jac).sum()/len(jac.c)


def angle_grid(n):
    # The unit-circle table has verified elementary root enclosures.
    cy, sy = root_table(n)
    alpha = interval(.43,.43)
    den = 1+alpha*alpha+2*alpha*cy
    center_c = ((1+alpha*alpha)*cy+2*alpha)/den
    center_s = (1-alpha*alpha)*sy/den
    radius = 3.141592653589794/n
    jac = (1-alpha*alpha)/(den+Ball(0.,2*.431*radius+1e-15))
    # Integer powers of the center, each obtained by balanced products.
    powers = [(Ball(1.),Ball(0.)),(center_c,center_s)]
    cols = [Ball(np.ones(n))]
    for j in range(1,257):
        if j>=2:
            a,b=powers[j//2]; c,d=powers[j-j//2]
            powers.append((a*c-b*d,a*d+b*c))
        cols.append((powers[j][0]+Ball(0.,jac.mag()*j*radius*(1+1e-12)+1e-15))*Ball(2.).sqrt())
    return jac,cols


def data_weights(side,metric,field,angles,tape):
    root,kap,u,w=geometry(metric[side],side)
    l,r=bounds(root)
    i=int(np.searchsorted(field.times,l,side='right')-1)
    if i<0 or r>field.times[i+1]: raise ValueError("root straddles scalar element")
    err=perturbation(tape,l,r)
    vs=field_rows(angles,i,l,r)
    def component(i,j):
        return vs[j][i].a[0]+Ball(0.,err[i,j])
    def jet(i,j):
        return J(component(i,j),component(i,j+1))
    v,p,b=jet(0,0),jet(1,0),jet(0,1)
    ww=w*w
    X=(jet(2,0)-p*u)/ww-1
    C=(jet(0,2)+p*u)/ww-1
    M=(jet(1,1)-b*u)/ww
    W=2*v-(p*p+b*b)/ww
    Q=(-C*w)/W.sqrt()
    wa=-2*(p*M+b*C)
    wd=-2*(p*X+b*M)-M*wa/C
    H=(X*u+p*(C*X-M*M)/W)/C
    sign=1-2*side
    sigma=sign*((wd/W+u)/2-H/10)-kap[1]/(kap[0]*5)
    q=interval(*[(1.0070042414,1.0070042440),(.9195273948,.9195273975)][side])
    psi=interval(*[(.8103879867,1.529222600),(.9015611125,1.139416560)][side])
    psit=Ball(0.,[11.363128,3.363889][side])*(3*Q.a[0])/(q*psi)
    one6=positive_power(psi,1)
    p1=J(one6,-one6*psit/(6*psi))
    five6=positive_power(psi,5)
    p5=J(five6,-5*five6*psit/(6*psi))
    rt=W.sqrt()
    a1=Q*p5/q/rt
    a2=Q*p1/q/rt
    ap=rt*p1*(w/q)
    beta=cube_root(kap[0]/(q*q))
    rs=interval(1/1.6900000001,1.414213562373096)
    s1=tight_mul(cube_root(Ball(2.)/3)*(q*beta/w).sqrt(),rs)
    s2=tight_mul(cube_root(Ball(3.)/2)*(q/(beta*w)).sqrt(), interval(1./float(upper(rs))-1e-14,1./float(lower(rs))+1e-14))
    return a1,ap*sign,-a2*sigma,s1,s2,q/w,bounds(sigma.a[0])


def price(weight,jac,err):
    norm= np.sqrt(max(0.,upper(mean(Ball(weight.a[0].mag())*Ball(weight.a[0].mag()),jac))))*(1+1e-10)+1e-30
    deriv=np.sqrt(max(0.,upper(mean(Ball(weight.a[1].mag())*Ball(weight.a[1].mag()),jac))))*(1+1e-10)+1e-30
    # Conormal/height root certificate applies to the full test under these
    # two norm restrictions, including tests with an infinite Fourier series.
    return min(np.hypot(norm,deriv)*err[-1],*(max(norm,deriv/(3*r))*err[i]
                    for i,r in enumerate(RANK) if r))*(1+1e-10)+1e-30


def observations(side,metric,field,angles,tape,data,jac,cosines):
    a,p,h,s1,s2,det_scale,sigma=data_weights(side,metric,field,angles,tape)
    values,eh,ep=data[side,0]
    def make(alpha,beta):
        # Signed cylindrical seeds are combined before the spatial quadrature.
        traces=[]
        for slot in (0,1):
            coeff=Ball(values[:,0,slot])*alpha+Ball(values[:,1,slot])*beta
            traces.append(sum((c*coeff.at(k) for k,c in enumerate(cosines)),Ball(0.)))
        return traces
    combinations=[(1.,0.),(0.,1.)]+[(1.,j/8.) for j in range(-20,21) if j]+[(j/8.,1.) for j in range(-20,21) if j]
    shears=[j/4 for j in range(-40,41)]
    err_s=[price(a,jac,eh[:,j]) for j in range(2)]
    err_p=[price(p,jac,ep[:,j]) for j in range(2)]
    shifted=[]
    for g in shears:
        y=h+a*g
        shifted.append((y,[price(y,jac,eh[:,j])+err_p[j] for j in range(2)]))
    arr=np.zeros((len(shears),len(combinations),2,2))
    for k,(alpha,beta) in enumerate(combinations):
        y,z=make(alpha,beta)
        slow=mean(tight_mul(a.a[0],y),jac)+Ball(0.,(abs(alpha)*err_s[0]+abs(beta)*err_s[1])*(1+1e-12)+1e-30)
        for j,(w,fee) in enumerate(shifted):
            fast=mean(tight_mul(w.a[0],y)+tight_mul(p.a[0],z),jac)+Ball(0.,(abs(alpha)*fee[0]+abs(beta)*fee[1])*(1+1e-12)+1e-30)
            arr[j,k]=[bounds(slow),bounds(fast)]
    raw=[[bounds(tight_mul(interval(*arr[shears.index(0),j,i]),sc)) for j in range(2)] for i,sc in enumerate([s1,s2])]
    # All column changes are exactly represented eighths, all row shears quarters.
    # Verify every candidate determinant interval, then intersect.
    lo,hi=-np.inf,np.inf
    A=np.array(combinations)
    den=A[:,0,None]*A[:,1]-A[:,1,None]*A[:,0]
    idx=np.triu(abs(den)>.125,1)
    for a0 in arr:
        b1,b2=(interval(a0[:,i,0],a0[:,i,1]) for i in (0,1))
        u=tight_mul(b1.at((slice(None),None)),b2)
        diff=(u-Ball(u.c.T,u.r.T)).at(idx)/Ball(den[idx])*det_scale
        lo=max(lo,float(np.max(lower(diff))));hi=min(hi,float(np.min(upper(diff))))
    if lo>hi: raise ArithmeticError("inconsistent determinants")
    return dict(entries=raw,det=[lo,hi],sigma=sigma)


def main(inp,out):
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    point=inp/'point.json'; jets=inp/'actual-r607-bivariate-jets.npz'
    if digest(point)!='894cfedc51c4fe36883102ddbac3d38e221e5babb71b403745440a7e8de60d0e' or digest(jets)!='d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59':raise ValueError("changed original metric or signed material data")
    metric=json.loads(point.read_bytes())
    field=Scalar(inp/'meta.json',inp/'jets.bin')
    n=2048
    angles=Angular(field,n)
    tape=np.load(jets)
    parts=read(inp)
    jac,cs=angle_grid(n)
    end=[observations(i,metric,field,angles,[tape[k] for k in ('nodes','regular','sleeve','sl','sr','lowGrid','low')],parts,jac,cs) for i in range(2)]
    cert=[]
    for key,rows in [('south',[(0,0),(0,1)]),('north',[(1,0),(1,1)]),('slow-slow',[(0,0),(1,0)]),('slow-fast',[(0,0),(1,1)]),('fast-slow',[(0,1),(1,0)]),('fast-fast',[(0,1),(1,1)])]:
        B=[[interval(*v) for v in end[i]['entries'][j]] for i,j in rows]
        d=tight_mul(B[0][0],B[1][1])-tight_mul(B[1][0],B[0][1])
        l,r=bounds(d) if rows[0][0]!=rows[1][0] else end[rows[0][0]]['det']
        norm=np.sqrt(sum(x.mag()**2 for row in B for x in row))*(1+1e-12)+1e-30
        cert.append(dict(pair=key,det=[l,r],singularLower=max(l,-r,0.)/norm*(1-1e-12)))
    result=dict(ends=end,pairs=cert,arcs=n,metricSHA=digest(point),perturbationSHA=digest(jets))
    out.write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(result,indent=1))


if __name__=='__main__':
    app=argparse.ArgumentParser()
    app.add_argument('inputs',type=Path)
    app.add_argument('output',type=Path)
    args=app.parse_args()
    main(args.inputs,args.output)

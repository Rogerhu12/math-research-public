"""Enclose both principal curvatures of the fixed, mean-registered Cartesian band."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha, read, up, low
from cartesian_rim_registration import field_data, number, mag, vmax, table, cosine, polar_shoulder, iv


class Jet:
    """Unscaled derivatives, all taken in the fixed ambient frame before rotating components."""
    def __init__(self, v, t=None, tt=None):
        self.v=v; self.t=iv.exact(0.) if t is None else t; self.tt=iv.exact(0.) if tt is None else tt
    def __add__(self,b):
        b=scalar(b);return Jet(iv.add(self.v,b.v),iv.add(self.t,b.t),iv.add(self.tt,b.tt))
    __radd__=__add__
    def __neg__(self):return Jet(*[iv.neg(x) for x in (self.v,self.t,self.tt)])
    def __sub__(self,b):return self+-scalar(b)
    def __rsub__(self,b):return scalar(b)+-self
    def __mul__(self,b):
        b=scalar(b)
        return Jet(iv.mul(self.v,b.v),iv.add(iv.mul(self.v,b.t),iv.mul(self.t,b.v)),
                   iv.add(iv.add(iv.mul(self.v,b.tt),iv.scale(iv.mul(self.t,b.t),2)),iv.mul(self.tt,b.v)))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=scalar(b);v=iv.div(self.v,b.v);t=iv.div(iv.sub(self.t,iv.mul(v,b.t)),b.v)
        tt=iv.div(iv.sub(iv.sub(self.tt,iv.mul(v,b.tt)),iv.scale(iv.mul(t,b.t),2)),b.v)
        return Jet(v,t,tt)
    def sqrt(self):
        v=iv.sqrt(self.v);den=iv.scale(v,2);t=iv.div(self.t,den)
        return Jet(v,t,iv.div(iv.sub(self.tt,iv.scale(iv.square(t),2)),den))


def scalar(x):return x if isinstance(x,Jet) else Jet(number(Q(x)))
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def difference(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def times(a,k):return [x*k for x in a]
def divide(a,k):return [x/k for x in a]
def normalized(v,a):
    n=dot(v,v).sqrt();u=divide(v,n)
    return n,u,divide(difference(a,times(u,dot(a,u))),n)


def endpoint(field,geometry,sj,odd,even,rs,pos,registration,cur,restart,values):
    f,_,_,r,jets,means,hsha=field_data(field,geometry)
    assert hsha==registration['physical_height_jets']==cur['physical_radius_height_jets_sha256']
    R=Q(r[-1]);W=Q(f['W'].item());E=1+W**2
    hor=[list(map(Q,x[-1])) for x in jets];mean=[Q(0),W+Q(means[0][-1]),Q(means[1][-1])];freq=[0,*even]
    def height(i,j):
        coeff=[number(v) for v in [mean[i],*hor[i]]]
        return Jet(*[cosine(coeff,freq,j+k,values) for k in range(3)])
    p,q,pr,pt=height(1,0),height(0,1),height(2,0),height(1,1)
    a=(E-p*p).sqrt();b=-(p*q)/a;c=(R**2-q*q-b*b).sqrt();ar=-(p*pr)/a
    br=-(pr*q+p*pt+b*ar)/a;cr=(R-q*pt-b*br)/c
    wr=-(q*pr*E)/(a*a*a*c);wt=(cr+b*wr)/a
    def shoulder(i):
        co=[number(Q(x)) for x in sj[i,2*len(odd):]]
        deriv=[[*polar_shoulder(sj,odd,i,j,number(Q(1)),values),cosine(co,freq,j,values)] for j in range(3)]
        return [Jet(*aa) for aa in zip(*deriv,strict=True)]
    T=shoulder(1);D=shoulder(2)
    alpha=Q(pos['relative_frame_angle_upper']);su=mag((T[0].v,T[1].v))
    ux,uy=[iv.neg(iv.div(t.v,su)) for t in T[:2]]
    co=(number(1-alpha**2/2)[0],1.);si=(-up(alpha),up(alpha))
    ex=iv.sub(iv.mul(ux,co),iv.mul(uy,si));ey=iv.add(iv.mul(ux,si),iv.mul(uy,co))
    wc=registration['cartan_rim_errors']['chi'];wtc=up(R*(Q(cur['dtheta_chi_over_r'])+Q(restart['actual_initial_normalized']['chi_theta_over_r'])))
    ww=iv.add(wt.v,(-wc,wc));wd=iv.add(wt.t,(-wtc,wtc));ww2=iv.square(ww)
    # e_theta = omega J e; e_theta_theta = omega_theta J e - omega^2 e.
    x=Jet(ex,iv.neg(iv.mul(ey,ww)),iv.neg(iv.add(iv.mul(ey,wd),iv.mul(ex,ww2))))
    y=Jet(ey,iv.mul(ex,ww),iv.sub(iv.mul(ex,wd),iv.mul(ey,ww2)))
    V=times([a*x,a*y,-p],rs);Ac=times([ar*x-a*wr*y,ar*y+a*wr*x,-pr],rs**2)
    n0,u,du=normalized(T,D);n1,v,dv=normalized(V,Ac);den=1+dot(u,v)
    qe=divide(cross(u,v),den)
    qd=divide(difference(add(cross(du,v),cross(u,dv)),times(qe,dot(du,v)+dot(u,dv))),den)
    lam=n1/n0;ld=lam*(dot(V,Ac)/(n1*n1)-dot(T,D)/(n0*n0))
    return qe,qd,lam,ld,wtc


def coeffs(knots,jets):
    result=[]
    for d in range(3):
        lo,hi=iv.hermite_bernstein(knots,jets,d)
        result.append((lo.min(axis=0),hi.max(axis=0)))
    return result


def velocity_change(lam,q,v):
    a=cross(q,v);b=cross(q,a)
    return add(times(v,lam-1),times(add(a,b),2*lam/(1+dot(q,q))))


def cumulative(field,width):
    # Each interval term encloses the derivative on a whole material span and at its endpoints.
    zero=iv.exact(np.zeros_like(field[0][0]));prefix=zero;rows=[]
    for j in range(len(width[0])):
        val=iv.take(field,j);hm=iv.take(width,j)
        rows.append(iv.add(prefix,iv.mul((0.,hm[1]),val)))
        prefix=iv.add(prefix,iv.mul(hm,val))
    return iv.stack(rows),prefix


def norms(x):return [float(np.min(x[0])),float(np.max(x[1]))]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','tensor','domain','positions','registration','params','cap','area','shoulder','placed','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--boxes',type=int,default=256);ap.add_argument('--batch',type=int,default=8)
    ap.add_argument('--limit',type=Q,default=Q(67,20));a=ap.parse_args()
    dom=read(a.domain);area=read(a.area);pos=read(a.positions);reg=read(a.registration);par=read(a.params)
    cap=read(a.cap/'cap.json');cur=read(a.cap/'curvature.json');restart=read(a.cap/'registered-cap.json')
    assert cap['registered']==sha(a.cap/'registered-cap.json') and cap['curvature']==sha(a.cap/'curvature.json')
    assert reg['cap']==sha(a.cap/'cap.json')==dom['cap'] and restart['field']==reg['field']==sha(a.field)
    assert dom['position']==sha(a.positions) and pos['registration']==dom['registration']==sha(a.registration)
    assert area['domain']==sha(a.domain) and area['params']==dom['parameters_sha256']==sha(a.params)
    assert sha(a.geometry)==reg['geometry'] and sha(a.tensor)==dom['tensor']==reg['tensor']==par['tensor']
    sh=read(a.shoulder);placed=read(a.placed)
    assert dom['summary']==sha(a.shoulder) and sh['tensor']==reg['tensor']
    assert area['placement']==sha(a.placed) and placed['tensor']==reg['tensor'] and placed['cap']==reg['cap']
    assert a.boxes>0 and a.batch>0 and 0<a.limit<=Q(67,20)
    with np.load(a.tensor) as z:
        k=z['knots'][-par['spans']-1:];sj=z['jets'][:,:,-len(k):];odd=z['odd'];even=z['even'];rs=Q(z['radius_jets'][1,0,-1])
        assert z['radius_jets'][2,0,-1]==0 and k[0]>z['lift_width']
    width=Q(k[-1])-Q(k[0]);assert width==Q(dom['material_width']);w=scalar(width)
    ivw=iv.sub(iv.exact(k[1:]),iv.exact(k[:-1]));co=coeffs(k,sj)
    ulo=iv.div(iv.sub(iv.exact(k[:-1,None]),iv.exact(k[0])),w.v)[0];uhi=iv.div(iv.sub(iv.exact(k[1:,None]),iv.exact(k[0])),w.v)[1]
    t=Jet((np.maximum(ulo,0.),np.minimum(uhi,1.)),iv.div(iv.exact(1.),w.v));one=1-t
    # Here the Jet direction is s. Each polynomial's later angle-jet representation is constant in theta.
    H=t*t*(3-2*t);L=-t*t*one;U=t*t*one*one;B=(2*t-1)*U
    P=t*t*t*(10+t*(-15+6*t));P1=30*t*t*one*one/w;P2=60*t*one*(1-2*t)/(w*w)
    values=table(a.boxes);qe,qd,le,ld,wtc=endpoint(a.field,a.geometry,sj[:,:,-1],odd,even,rs,pos,reg,cur,restart,values)
    rows=par['coefficients_hex'];freq=[r[0] for r in rows]
    ps=[]
    for idx in (1,2,3):
        v=[number(Q(float.fromhex(r[idx]))) for r in rows]
        def trig(j):
            if idx<3:return cosine(v,freq,j,values)
            ans=iv.exact(0.)
            for kk,cf in zip(freq,v,strict=True):
                sign=(-1)**(j//2); vv=values(kk,1-j%2);ans=iv.add(ans,iv.mul(iv.scale(cf,sign*kk**j),vv))
            return ans
        ps.append(Jet(*[trig(j) for j in range(3)]))
    # Components of e_theta and its genuine fixed Cartesian derivatives, in the common rotating basis.
    et=[Jet(iv.exact(0.),iv.exact(-1.),iv.exact(0.)),Jet(iv.exact(1.),iv.exact(0.),iv.exact(-1.)),scalar(0)]
    ez=[scalar(0),scalar(0),scalar(1)];m=len(odd)
    global_bases=[]
    for freq1,kind in [(odd,0),(odd,1),(np.r_[0,even],0)]:
        arr=[]
        for j in range(3):
            # cos or sin at derivative j, including the full spatial angular rotation.
            shift=(j-kind)%4; lookup=(0,1,0,1)[shift];sign=(1,-1,-1,1)[shift]
            arr.append(iv.stack([iv.scale(values(int(h),lookup),sign*int(h)**j) for h in freq1]))
        global_bases.append(arr)
    min_area=np.inf;min_diag=np.inf;min_det=np.inf;bad=0;max_d=np.zeros(3);max_dmin=np.zeros((3,3));bounds=[(np.inf,-np.inf) for _ in range(3)]
    for start in range(0,a.boxes,a.batch):
        sl=slice(start,min(a.boxes,start+a.batch))
        def tile(x):return tuple(np.asarray(z)[...,sl] if np.ndim(z) else z for z in x)
        def tj(x):return Jet(*[tile(z) for z in (x.v,x.t,x.tt)])
        def function(i,j):
            rv=[]
            for su,bb in zip((slice(0,m),slice(m,2*m),slice(2*m,None)),global_bases,strict=True):
                rv.append(iv.linear_field(tuple(z[su] for z in co[i]),tile(bb[j])))
            c=tile(values(1,0));s=tile(values(1,1));x,y,z=rv
            return [iv.add(iv.mul(c,x),iv.mul(s,y)),iv.sub(iv.mul(c,y),iv.mul(s,x)),z]
        def control(h,l,u,b):
            lamb=1+(tj(le)-1)*h+w*tj(ld)*l
            qu=add(add(times(list(map(tj,qe)),h),times(list(map(tj,qd)),w*l)),
                   add(times(et,-tj(ps[0])*u-tj(ps[1])*b),times(ez,tj(ps[2])*u)))
            return lamb,qu
        lam,q=control(*[Jet(x.v) for x in (H,L,U,B)])
        # Fresh radial derivative at fixed theta, with constant terminal data/controls.
        rad=lambda x: Jet(tile(x.v))
        lr=1+(rad(le)-1)*H+w*rad(ld)*L
        qr=add(add(times(list(map(rad,qe)),H),times(list(map(rad,qd)),w*L)),
               add(times([scalar(0),scalar(1),scalar(0)],-rad(ps[0])*U-rad(ps[1])*B),times(ez,rad(ps[2])*U)))
        src={(i,j):function(i,j) for i,j in ((1,0),(1,1),(1,2),(2,0),(0,1),(0,2))}
        va=[Jet(*z) for z in zip(src[1,0],src[1,1],src[1,2],strict=True)]
        vr=[Jet(*z) for z in zip(src[1,0],src[2,0],strict=True)]
        dv=velocity_change(lam,q,va);dvs=velocity_change(lr,qr,vr)
        derivatives=[[],[],[]];integrals=[[],[],[]];errors=[]
        gaps=[pos['cartesian_position_sup_upper'],reg['full_cartesian_sup_upper']['theta'],reg['full_cartesian_sup_upper']['thetatheta']]
        vertical=[reg['vertical_difference_sup_lower_upper'][name][1] for name in ('X','theta','thetatheta')]
        for j,attr in enumerate(('v','t','tt')):
            delta=[]
            for axis,z in enumerate(dv):
                zz=getattr(z,attr);partial,total=cumulative(zz,ivw);g=(gaps if axis<2 else vertical)[j]
                d=iv.sub((-g,g),total);delta.append(d);integrals[j].append(partial);derivatives[j].append(zz)
                max_dmin[j,axis]=max(max_dmin[j,axis],vmax(d))
            errors.append(delta);max_d[j]=max(max_d[j],vmax(mag(delta)))
        def compose(base,perturb,factor,d):
            return iv.stack([iv.add(iv.add(x,y),iv.mul(factor,e)) for x,y,e in zip(base,perturb,d,strict=True)],-1)
        Xs=compose(src[1,0],derivatives[0],P1.v,errors[0]);Xt=compose(src[0,1],integrals[1],P.v,errors[1])
        Xss=compose(src[2,0],[b.t for b in dvs],P2.v,errors[0]);Xst=compose(src[1,1],derivatives[1],P1.v,errors[1]);Xtt=compose(src[0,2],integrals[2],P.v,errors[2])
        N=iv.cross(Xt,Xs);areaI=iv.sqrt(iv.norm2(N));min_area=min(min_area,np.min(areaI[0]));II=[iv.div(iv.dot(N,x),areaI) for x in (Xss,Xst,Xtt)]
        I=[iv.norm2(Xs),iv.dot(Xs,Xt),iv.norm2(Xt)];kI=[iv.mul(number(a.limit),row) for row in I]
        ok=np.ones_like(areaI[0],dtype=bool)
        for sign in (-1,1):
            a0,b0,c0=[iv.add(row,iv.scale(snd,sign)) for row,snd in zip(kI,II,strict=True)]
            det=iv.sub(iv.mul(a0,c0),iv.square(b0));lo=np.minimum(a0[0],c0[0]);min_diag=min(min_diag,np.min(lo));min_det=min(min_det,np.min(det[0]));ok&=(lo>0)&(det[0]>0)
        bad+=int(np.count_nonzero(~ok))
        for j,hh in enumerate(II):
            lower,upper=norms(hh);bounds[j]=(min(lower,bounds[j][0]),max(upper,bounds[j][1]))
    out=dict(source=sha(Path(__file__)),field=sha(a.field),geometry=sha(a.geometry),tensor=sha(a.tensor),cap=sha(a.cap/'cap.json'),curvature_input=sha(a.cap/'curvature.json'),registered_cap=sha(a.cap/'registered-cap.json'),parameters=sha(a.params),domain=sha(a.domain),area_certificate=sha(a.area),positions=sha(a.positions),registration=sha(a.registration),quarter_boxes=a.boxes,radial_spans=len(k)-1,all_boxes=(len(k)-1)*a.boxes,rejected_boxes=bad,curvature_limit=str(a.limit),endpoint_frame_chi_theta_upper=wtc,position_correction_angle_jet_norm_upper=max_d.tolist(),position_correction_component_abs_upper=max_dmin.tolist(),area_lower=float(min_area),second_form_intervals=bounds,both_psd_diagonal_lower=float(min_diag),both_psd_determinant_lower=float(min_det),certified=not bad,scope='Every radial and material angle of the frozen R199 band, including Cartesian position correction. Reflection supplies the other quadrants.')
    if not bad:
        full_K=max(a.limit,Q(cap['K_upper']),Q(sh['strict_principal_curvature_upper']))
        support=min(map(Q,(area['band_outward_support_lower'],sh['support_lower'],placed['aligned_cap_support_lower'])))
        du=Q(area['full_union_diameter_upper']);rho=min(support,1/full_K)
        out['whole_surface']=dict(shoulder=sha(a.shoulder),placement=sha(a.placed),full_K_upper=up(full_K),support_lower=low(support),reach_lower=low(rho),diameter_upper=up(du),reach_over_diameter_lower=low(rho/du),marked_gap_over_diameter_lower=area['marked_gap_over_full_diameter_lower'])
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps({k:out[k] for k in ('certified','rejected_boxes','area_lower','both_psd_diagonal_lower','both_psd_determinant_lower','position_correction_angle_jet_norm_upper')}))
if __name__=='__main__':main()

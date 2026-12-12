"""Directed material first jets, a closed target square-root integral, and a finite fixed-normal strain bound."""
from pathlib import Path
import json,math,sys
import numpy as np
from flint import arb,ctx
import r940_make_a_continuous_area_neutral_two_sheet_physical_change_on_the_certified_six_step_spherical_movie as signed
import r940_vary_the_actual_spherical_normal_field_against_closed_polar_metric_circulations_and_the_initial_registered_tensor as search
from r940_certify_the_true_inverse_material_witnesses_and_the_physical_tube_of_the_joined_five_hersch_spheres import angular
exact=signed.exact
dy=signed.dy
def A(x): return np.asarray(x,dtype=object)
def av(x):return A([dy(float(q)) for q in x])
def dot(x,y):return sum((a*b for a,b in zip(x,y)),arb(0))
def normalize(x):return x/dot(x,x).sqrt()
def cross(x,y):return A([x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]])
def det(G):return G[0,0]*G[1,1]-G[0,1]*G[1,0]
def inv2(G):
    d=det(G)
    if not (d>0 or d<0):raise ArithmeticError('singular interval matrix')
    return A([[G[1,1],-G[0,1]],[-G[1,0],G[0,0]]])/d
def jetunit(v,D):
    l=dot(v,v).sqrt()
    if not l>0:raise ArithmeticError('vanishing normalization')
    n=v/l;return n,(D-np.outer(n,n@D))/l

def material_raw(p,dp,cc,bank):
    x,y,z=p;re=[arb(1)];im=[arb(0)];L=math.isqrt(len(cc))-1
    for _ in range(L):
        a=re[-1];b=im[-1];re.append(x*a-y*b);im.append(y*a+x*b)
    vals=[];diff=[]
    for m,co,fac in bank:
        f=arb(0);g=arb(0)
        for b in co[::-1]:g=g*z+f;f=f*z+b
        dx=m*re[m-1] if m else arb(0);dyi=m*im[m-1] if m else arb(0)
        for q,s,t in ([(re[m],dx,-dyi),(im[m],dyi,dx)] if m else [(re[m],dx,dyi)]):
            vals.append(fac*f*q);diff.append([fac*f*s,fac*f*t,fac*g*q])
    vv=cc.T@A(vals);D=cc.T@A(diff)@dp
    return vv,D

def material(p,dp,cc,bank):
    return jetunit(*material_raw(p,dp,cc,bank))

def unit_normal_and_position(r,dr,ax,c,scale=None,offset=None):
    u=arb(0);g=A([arb(0)]*3);Hd=A([[arb(0)]*2 for _ in range(3)])
    for i,(e,v) in enumerate(zip(ax,c)):
        l=math.isqrt(i);z=dot(r,e);p0,p1=arb(1),z;d0,d1=arb(0),arb(1);h0,h1=arb(0),arb(0)
        for k in range(1,l):
            f=2*k+1
            p0,p1=p1,(f*z*p1-k*p0)/(k+1)
            d0,d1=d1,(f*(p0+z*d1)-k*d0)/(k+1)
            h0,h1=h1,(f*(2*d0+z*h1)-k*h0)/(k+1)
        v0,dv,hv=(p1,d1,h1) if l else (p0,d0,h0)
        u+=v*v0;g+=e*(v*dv)
        if l>1:Hd+=np.outer(e,e@dr)*(v*hv)
    if not u>0:raise ArithmeticError('nonpositive reciprocal interval')
    b=u-dot(r,g);N,dN=jetunit(g+r*b,dr*b+Hd-np.outer(r,r@Hd))
    if scale is None:return N,dN
    return r*scale/u+N*offset,(dr/u-np.outer(r,g@dr)/(u*u))*scale+dN*offset

class Loop:
    def __init__(self,seed,nc,rad,vec,sc,off):
        self.center=normalize(av(nc));a=av([0,0,1] if abs(float(nc[2]))<.98 else [0,1,0]);self.b=normalize(cross(self.center,a));self.c=cross(self.center,self.b)
        self.radius=dy(rad);self.si=self.radius.sin();self.cs=self.radius.cos()
        self.e=normalize(av(vec));self.scale=sc;self.offset=off
        self.axes=A([av(x) for x in seed['axes']]);self.co=[av(x) for x in seed['physical'][:2]]
        field=seed['field'].copy();m=seed['material'][0]
        # Cover both the exact sum and the binary64 sum defining the certified material endpoint.
        self.cc=[A([av(row) for row in x]) for x in field[:2]]
        rounded=field[1,:len(m)]+m
        for i in range(len(m)):
            for j in range(3):self.cc[1][i,j]=(self.cc[1][i,j]+dy(float(m[i,j]))).union(dy(float(rounded[i,j])))
        self.bank=angular.polynomials(math.isqrt(len(self.cc[0]))-1)
    def value(self,angle):
        si,cs=angle.sin(),angle.cos();P=self.b*cs+self.c*si;v=-self.b*si+self.c*cs
        p=self.center*self.cs+P*self.si
        dp=A([-self.center*self.si+P*self.cs,v]).T
        r,dr=material(p,dp,self.cc[0],self.bank)
        X,dX=unit_normal_and_position(r,dr,self.axes,self.co[0],self.scale,self.offset)
        r,dr=material(p,dp,self.cc[1],self.bank)
        N,dN=unit_normal_and_position(r,dr,self.axes,self.co[1])
        G=dX.T@dX;C=dN.T@dN;dc=det(C);dg=det(G)
        if not dc>0 or not dg>0:raise ArithmeticError('metric lower endpoint')
        # Material polar frame (p_r,p_phi/sin r) is positively oriented.
        if not dot(N,cross(dN[:,0],dN[:,1]))>0:raise ArithmeticError('positive Gauss sign')
        Ci=inv2(C);d=(dg/dc).sqrt();k=((Ci@G).trace()+2*d).sqrt();Z=(G+C*d)/k
        H=dN@Ci@Z
        num=dot(self.e,H[:,1])*self.si;w=Ci@(dN.T@self.e)
        v2=dot(w,Z@w)*Z[1,1]
        # Lower rounding through zero is harmless for the upper bound only.
        if not v2.upper()>0:raise ArithmeticError('zero norm bound')
        den=v2.upper().sqrt()*self.si
        return num,den

def run_rule(loop,n):
    a=arb(0);b=arb(0);width=2*arb.pi()/n
    for j in range(n):
        val,d=loop.value(((width*j).union(width*(j+1))))
        a+=width*val;b+=width*d
    return a,b

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    def get(name):return np.load(next(root.rglob(name)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz');old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    off=dy(float(get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')['offset']))+dy(float(get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')['offset']))
    F=exact.mass.build_samples(seed['axes'],np.vstack((seed['physical'][[0]],old['coeff'][[0]])))
    (A0,M0),_,_=exact.initial.price.true_moments(F[:,:,1]);(Ai,Mi),_,_=exact.initial.price.true_moments(F[:,:,0])
    sc=((M0*M0-4*arb.pi()*A0)/(Mi*Mi-4*arb.pi()*Ai)).sqrt();off+=(M0-sc*Mi)/(4*arb.pi())
    # The independent numerical report supplies only the choice of paths; all proof coefficients come from the frozen inputs.
    records=json.loads(next(root.rglob('closed-normal-loop-prices-and-candidate-geometry.json')).read_text())['coarse']
    rows=records['1'] if '1' in records else records['1.0'];model=search.Sphere(root,96);output=[]
    for nc,rad,_ in rows[:cfg['try_loops']]:
        cn=np.asarray(nc);rs=np.array([rad]);pk=search.make(model,1.,cn[None],rs,cfg['choice_angles'])
        ratio,I,den=search.loop_rows(model,pk,model.P[1])
        # Using a different valid orthonormal circle frame only changes the angular origin.
        e=I[0];e/=np.linalg.norm(e);loop=Loop(seed,cn,rad,e,sc,off)
        for n in cfg['grids']:
            try:
                aa,bb=run_rule(loop,n)
                if aa.upper()<0:aa=-aa
                beta=max(arb(0),aa.lower()/bb.upper());ep=(((1+beta)**2-1)/((1+beta)**2+1)).lower()
                rec=dict(center=nc,radius=rad,world_axis=e.tolist(),panels=n,circulation=str(aa),length_upper=str(bb.upper()),epsilon_lower=str(ep))
                output.append(rec);print('DIRECTED FULL MATERIAL LOOP CIRCULATION',rec,flush=True)
                if ep>dy(cfg['stop_floor']):break
            except ArithmeticError as exc:print('MORE ANGULAR SUBDIVISION NEEDED',n,str(exc),flush=True)
        (out/'directed-circulation-and-finite-anchored-metric-error-on-the-terminal-normal-curve.json').write_text(json.dumps(output))
        if output and arb(output[-1]['epsilon_lower'])>dy(cfg['stop_floor']):break
if __name__=='__main__':main()

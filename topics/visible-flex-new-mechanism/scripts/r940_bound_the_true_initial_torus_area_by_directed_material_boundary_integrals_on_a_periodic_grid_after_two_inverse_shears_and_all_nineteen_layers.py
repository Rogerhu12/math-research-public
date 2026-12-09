"""Price the true area of the changed initial image from directed closed
coordinate polygons and certified second-derivative bounds on their edges.
Use the original spline parameter as the forward variable throughout.
"""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from forward_bounds import I,isum,stack,normlast,Spline,down,up
from certified_initial_hull import Smooth,ar,lower,upper
from adaptive_actual_accepted_diameter import ReturnedEndpoint
from certify_full_marked_world_positions import Endpoint
from canonical_joint_normal import report

def ai(x):return I(lower(x),upper(x))
def sqrtbox(x):return I(down(np.sqrt(np.maximum(0,x.l))),up(np.sqrt(x.h)))
def cross(x,y):
    return stack([x[...,(i+1)%3]*y[...,(i+2)%3]-x[...,(i+2)%3]*y[...,(i+1)%3] for i in range(3)])
def sum_axis(x,axis):
    a=np.moveaxis(x.l,axis,0);b=np.moveaxis(x.h,axis,0)
    while len(a)>1:
        tail=len(a)%2;d=len(a)-tail
        aa=down(a[:d:2]+a[1:d:2]);bb=up(b[:d:2]+b[1:d:2])
        a=np.concatenate((aa,a[-1:]),axis=0) if tail else aa
        b=np.concatenate((bb,b[-1:]),axis=0) if tail else bb
    return I(a[0],b[0])
def resh(x,s):return I(x.l.reshape(s),x.h.reshape(s))

class Trig:
    def __init__(self):
        self.n=2**15;self.tau=ai(2*arb.pi());v=[(2*arb.pi()*i/self.n).sin() for i in range(self.n)]
        self.s=I(np.array([lower(x) for x in v]),np.array([upper(x) for x in v]))
    def pair(self,x):
        j=np.rint((x.l+x.h)*(.5*self.n)).astype(np.int64)
        v=(x-I(j/self.n))*self.tau;r=v.sq()*.5
        s=self.s[j%self.n];c=self.s[(j+self.n//4)%self.n]
        return (s+c*v).expand(r),(c-s*v).expand(r)

    def angle(self,z,k):return isum(z[:,j]*int(k[j]) for j in (0,1))

def coeff_norm(k):
    return (arb(int(k[0])**2+int(k[1])**2)).sqrt()

class Forward:
    def __init__(self,p):
        frames=np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
        orig=np.load(p/'new-common-density-and-returned-physical-torus-direction.npz')
        prior=dict(np.load(p/'forward-coordinates-and-all-composed-physical-endpoint-fields-0.npz'))
        index=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())['index']
        parent=np.load(p/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz')
        if np.any(parent['physical'][0]) or frames['steps'][index]!=.375:
            raise ArithmeticError('initial original surface changed')
        self.old=ReturnedEndpoint(frames,orig,prior,index,0)
        src=Endpoint(p,0);self.shear=src.e['material_shear'].reshape(2,13);self.layers=src.f.layers
        raw=np.load(p/'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz')
        anchors=[src.anchor(z) for z in raw['anchor_labels']]
        self.anchor=ai_array(anchors)
        c=raw['coefficients'][0].reshape(*raw['spatial_shape'],len(self.anchor.l))
        if np.min(c)<0:raise ArithmeticError('negative anchor weight')
        self.weights=Spline(c)
        self.trig=Trig();self.k=np.array([[1,0],[0,1],[1,1],[1,-1],[2,0],[0,2]])
        self.invnorm=[ai(1/(2*arb.pi()*coeff_norm(k))) for k in self.k]
        q=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
        d=q['control'][0,0]-q['control'][1,0];j=np.flatnonzero(d)
        self.normal=q['normals'][j];self.level=q['levels'][j];self.width=q['widths'][j];self.c=d[j]
        if min(self.c)<0 or sum(ar(x) for x in self.c)>=1 or any(sum(ar(x)**2 for x in n)>1 for n in self.normal):
            raise ArithmeticError('noncontractive initial ambient strain')
        self.smooth=Smooth();self.den=[]
        first=np.array([[ar(x) for x in row] for row in self.old.F.qfirst],object)
        second=np.array([[ar(x) for x in row] for row in self.old.F.qsecond],object)
        for ax in (1,0):
            cf=self.shear[ax];amp=[(abs(ar(cf[2*j+1]))+abs(ar(cf[2*j+2])))/coeff_norm(k) for j,k in enumerate(self.k)]
            v=np.array([sum(a*int(abs(k[i])) for a,k in zip(amp,self.k)) for i in (0,1)],object)
            H=np.array([[sum(2*arb.pi()*a*int(abs(k[i]*k[j])) for a,k in zip(amp,self.k)) for j in (0,1)] for i in (0,1)],object)
            den=(1-v[ax]).lower();self.den.append(den)
            if not den>0:raise ArithmeticError(('shear lower derivative',str(den)))
            for i in (0,1):
                first[i,ax]=(first[i,ax]+v[1-ax]*first[i,1-ax])/den
                second[i,ax]=(second[i,ax]+v[1-ax]*second[i,1-ax]+first[i]@H@first[i])/den
        for codes,C in self.layers:
            m=len(codes);amp=np.array([[abs(ar(C[1+j,h]))+abs(ar(C[1+j+m,h])) for h in (0,1)] for j in range(m)],object)
            J=np.array([[int(i==j)+sum(2*arb.pi()*abs(int(k[j]))*v[i] for k,v in zip(codes,amp)) for j in (0,1)] for i in (0,1)],object)
            H=np.array([[[sum((2*arb.pi())**2*int(abs(k[j]*k[h]))*v[i] for k,v in zip(codes,amp)) for h in (0,1)] for j in (0,1)] for i in (0,1)],object)
            second=np.array([[J[j]@second[i]+first[i]@H[j]@first[i] for j in (0,1)] for i in (0,1)],object)
            first=first@J.T
        # l1 sensitivities of the vector of all weights in each direction.
        def maximum_l1(v):
            t=I(v.mag());return ar(float(sum_axis(t,2).h.max()))
        W=self.weights;A=arb(2634864521179)/10**12
        sigma=maximum_l1(W.C)
        if not sigma<=1:raise ArithmeticError(('convex mass',str(sigma)))
        D=np.array([maximum_l1(x) for x in W.first],object)
        H=np.array([[maximum_l1(x) for x in row] for row in W.second],object)
        Hr=4/(3*arb(3).sqrt())*sum(ar(c)/ar(h) for c,h in zip(self.c,self.width))
        self.H=[]
        for i in (0,1):
            old_h=ar(self.old.hess[i]);u=(A*old_h).sqrt();dw=first[i]@D
            d2=second[i]@D+first[i]@H@first[i]
            # f(y) = y/sqrt(1+|y|^2) has positive contraction derivative
            # and |D² f[v,v]| <= 2|v|² everywhere.
            wide_h=old_h+2*sigma*u*u+2*dw*u+d2
            self.H.append(upper(wide_h+Hr*(u+dw)**2))
        print('whole true initial coordinate derivative budget',self.H,flush=True)
        # Independently follow the original scalar interval construction
        # from a named material y to validate the direction of both inverse
        # shears and the order of all the material layers.
        from directed_terminal_point import J,a,spline,offset
        from certify_full_marked_world_positions import apply,inverse
        from directed_nonuniform_world_motion import shift
        from harmonic_world import pull
        y=[J(.173),J(.431)];Q=list(y)
        for ax in (0,1):Q[ax]+=offset(Q,self.shear[ax])
        e=src.e
        root=[v.x for v in Q]
        guess,_=pull(e['chart'],np.array([[float(q.mid()) for q in root]])-e['shift'])
        fun=lambda x:[v+d+sc for v,d,sc in zip(x,spline(x,e['chart']),e['shift'])]
        inv=inverse(fun,root,guess[0],'original forward area seed')
        mi=[float(v.x.mid()) for v in inv]
        X=self.at(np.array([mi],float));Y,z=src.actual(y)
        target=shift(apply(raw['coefficients'][0],Y,z,anchors,raw['spatial_shape']),self.normal,self.level,self.width,self.c)
        err=sum((a(mi[i])-inv[i].x).abs_upper()*(A*ar(self.H[i])).sqrt() for i in (0,1))
        for i,v in enumerate(target):
            v=v+(-err).union(err)
            if v<a(float(X.l[0,i])) or v>a(float(X.h[0,i])):raise ArithmeticError(('independent forward area point',i,str(v),X.l[0,i],X.h[0,i]))

    def displacement(self,z,cf):
        l=I(np.full(len(z.l),float(cf[0])))
        for i,k in enumerate(self.k):
            s,c=self.trig.pair(self.trig.angle(z,k));l=l+(s*cf[2*i+1]+c*cf[2*i+2])*self.invnorm[i]
        return l

    def inverse_axis(self,z,ax,den):
        cf=self.shear[ax];v=(z.l+z.h)*.5;target=v[:,ax].copy();k=self.k;norm=np.linalg.norm(k,axis=1)
        for _ in range(5):
            phase=(v@k.T)*(2*np.pi);si=np.sin(phase);co=np.cos(phase)
            u=cf[0]+((si*cf[1::2]+co*cf[2::2])@(1/(2*np.pi*norm)))
            gu=(co*cf[1::2]-si*cf[2::2])@(k[:,ax]/norm)
            v[:,ax]-=(v[:,ax]+u-target)/(1+gu)
        mid=I(v[:,ax]);a=[z[:,0],z[:,1]];a[ax]=mid
        r=mid+self.displacement(stack(a),cf)-z[:,ax]
        a[ax]=mid.expand(up(r.mag()/lower(den)))
        return stack(a)

    def material(self,x):
        q=x+self.old.F.disp.at(x)+self.old.F.shift
        z=self.inverse_axis(self.inverse_axis(q,1,self.den[0]),0,self.den[1])
        for k,C in self.layers:
            vals=[I(np.full(len(z.l),C[0,j])) for j in (0,1)]
            for l,kk in enumerate(k):
                s,c=self.trig.pair(self.trig.angle(z,kk))
                for j in (0,1):vals[j]=vals[j]+c*C[1+l,j]+s*C[1+len(k)+l,j]
            z=z+stack(vals)
        return z

    def at(self,q):
        pos=self.old.at(q);z=self.material(I(q));w=self.weights.at(z);vec=I(np.zeros_like(pos.l))
        for j in range(len(self.anchor.l)):
            d=self.anchor[j]-pos;h=sqrtbox(1+isum(d[:,k].sq() for k in range(3)))
            vec=vec+(w[:,j]/h)[:,None]*d
        Y=pos+vec;result=Y
        for n,b,h,c in zip(self.normal,self.level,self.width,self.c):
            t=(isum(Y[:,i]*n[i] for i in range(3))-b)/h
            result=result-(self.smooth.at(t)*I(h)*c)[:,None]*I(n)
        return result

def ai_array(v):
    return I(np.array([[lower(x) for x in row] for row in v]),np.array([[upper(x) for x in row] for row in v]))

class Edges:
    def __init__(self,world,m,n):
        self.w=world;self.sh=(m,n);self.cache={}
    def nodes(self,keys):
        fresh=sorted(set(map(tuple,keys.astype(np.int64)))-self.cache.keys())
        for i in range(0,len(fresh),2048):
            src=fresh[i:i+2048];pts=np.array(src,dtype=float)/2**19;X=self.w.at(pts)
            if not np.all(np.isfinite(X.l+X.h)):raise ArithmeticError('directed boundary position')
            self.cache.update({k:(a.copy(),b.copy()) for k,a,b in zip(src,X.l,X.h)})
        lo,hi=zip(*(self.cache[tuple(k)] for k in keys))
        return I(lo,hi)
    def price(self,substeps):
        m,n=self.sh;ii,jj=np.meshgrid(np.arange(m),np.arange(n),indexing='ij')
        V=[];E=[]
        for a,count in enumerate(substeps):
            scale=self.sh[a]*count
            if 2**19%scale:raise ArithmeticError('non-dyadic edge mesh')
            k=np.arange(count+1)[None,None,:]
            x=(ii[:,:,None]*(2**19//m)+(k if a==0 else 0)*(2**19//scale))%2**19
            y=(jj[:,:,None]*(2**19//n)+(k if a==1 else 0)*(2**19//scale))%2**19
            keys=np.stack(np.broadcast_arrays(x,y),axis=-1).reshape(-1,2);raw=self.nodes(keys)
            P=resh(raw,(m,n,count+1,3));one=P[:,:,:-1];two=P[:,:,1:]
            V.append(sum_axis(cross(one,two)*.5,2))
            h=I(1)/scale;M=I(self.w.H[a])
            error=M*h*h*h/12*(normlast(two-one)/h+M*h/4)
            E.append(sum_axis(error,2))
        total=V[0]+V[1].roll(-1,0)-V[0].roll(-1,1)-V[1]
        mid=(total.l+total.h)*.5
        N=np.rint(mid/np.maximum(1e-300,np.linalg.norm(mid,axis=2))[...,None]*2**24)
        ni=I(N)/sqrtbox(isum(I(N[...,j]).sq() for j in range(3)))[...,None]
        lo=isum(total[...,j]*ni[...,j] for j in range(3))
        jump=E[0]*normlast(ni-ni.roll(1,1))+E[1]*normlast(ni-ni.roll(1,0))
        return float(sum_axis(sum_axis(lo-jump,1),0).l),float(np.max(raw.h-raw.l))
def main():
    ctx.prec=160;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);w=Forward(p)
    edge=Edges(w,32,32);history=[]
    for q in (8,16,32,64,128,256):
        lo,err=edge.price((q,max(4,q//2)))
        history.append([q,len(edge.cache),lo,err]);print('directed initial Stokes mesh',history[-1],flush=True)
        if lo>14.25:break
    cap=arb(2632816509409)/10**12;reference=ar(float(14.771557688898266))
    k=ar(13.162377)*reference/ar(history[-1][2]) if history[-1][2]>0 else arb('inf')
    res=dict(true_initial_area_lower_bound=history[-1][2],pure_coordinate_second_bounds=w.H,
       original_surface_coordinate='original forward spline parameter x, without material inversion ambiguity',
       directed_meshes=history,normalized_target_abs_K_upper=str(k.upper()),radius= str(cap/10),
       sufficient_curvature_transfer=bool(k<(10/cap)**2),all_time_spectra_recomputed=0)
    report(o,'true_initial_world_area_from_registered_forward_stokes_boundaries.json',res)
    print('directed area of the complete changed torus initial surface',res,flush=True)
if __name__=='__main__':main()

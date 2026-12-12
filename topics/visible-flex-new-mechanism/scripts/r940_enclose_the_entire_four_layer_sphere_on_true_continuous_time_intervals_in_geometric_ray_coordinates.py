"""Enclose a literal time window of the four physical deformations on every raw spherical direction."""
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import json
import os
import subprocess
import sys
import numpy as np
from flint import arb,ctx

import r940_certify_the_actual_six_material_witnesses_of_the_fourth_spherical_shape_and_its_nine_layer_full_positive_clock as exact
import r940_certify_the_complete_normal_tube_of_the_nine_profile_hersch_world_with_exact_degree_eight_time_controls as nine
import r940_enclose_the_real_first_variation_integrals_and_second_time_derivatives_of_the_quartic_spherical_steiner_offsets as moments
from r940_start_a_direct_two_sided_physical_tube_certificate_on_the_true_changed_initial_sphere import interval

dy=exact.dy


def aq(q):
    return arb(q.numerator)/q.denominator


def united(values):
    it=iter(values);z=next(it)
    for a in it:z=z.union(a)
    return z


def weights(t,n):
    m=4*t*(1-t)
    return [1-t,t,m] if n==3 else [1-t,t,m,m*(2*t-1),m*m]


class Window:
    def __init__(self,root,cfg):
        def get(name):return np.load(next(root.rglob(name)))
        self.model=exact.core.fit.bank.old.Actual(root,cfg);self.P=self.model.P
        self.old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
        self.base=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
        bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
        fr=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
        self.offset=dy(float(bal['offset']))+dy(float(fr['offset']))
        self.axes=[exact.cert.vdy(a) for a in self.base['axes']]
        self.coefficients=[exact.cert.vdy(row) for row in self.P]
        n=len(self.P)
        if n not in (3,5):raise ValueError(('unexpected base profiles',n))
        for t in (Q(1,4),Q(1,2),Q(3,4)):
            d=self.model.get(float(t))[0]
            if not np.allclose(np.array(weights(t,n),float)@self.P,d,rtol=1e-14,atol=1e-14):
                raise ArithmeticError('base time polynomial convention')
        S=exact.tube.mass.build_samples(self.base['axes'],np.vstack([self.P,self.old['coeff'][[0]]]))
        self.F=np.moveaxis(S[:,:,:n],2,0)
        (A,self.Mref),_,_=exact.tube.initial.price.true_moments(S[:,:,-1]);self.Eref=self.Mref**2-4*arb.pi()*A
        self.one=get('physical-shortcut-and-chord-correction.npz')
        self.two=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
        self.peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
        self.four=get('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')
        self.cache={}

    def exact_moments(self,t):
        if t in self.cache:return self.cache[t]
        X,err=nine.combine(self.F,weights(t,len(self.P)))
        low,W,A=exact.tube.initial.price.m.limits(X,96);g=low-6*err;v=W+6*err;h=A+6*err
        if not g>0:raise ArithmeticError('unresolved positive radius')
        lip=max(np.sqrt(3)/g**3+3*v/g**4,(2+v*v/g**2)/g**2+(2+v*v/g**2)*h/g**3+
                2*np.sqrt(3)*h*(v/g**4+v**3/g**6))
        transfer=4*arb.pi()*dy(2*err*(1+lip))
        (area,mean),_,_=exact.tube.initial.price.true_moments(X)
        mean+=arb(0,1)*transfer;area+=arb(0,1)*transfer
        self.cache[t]=(mean,mean**2-4*arb.pi()*area)
        return self.cache[t]

    def export(self,l,h,r,cell_grid,with_rates=False):
        n=len(self.P)
        if h<l or (with_rates and h==l):raise ValueError('invalid time interval for temporal data')
        wp=moments.fractions_controls(n,l,h) if l<h else [[weights(l,n)]]
        clock=wp[0]
        C=[united(sum(aq(w)*row[i] for w,row in zip(ws,self.coefficients)) for ws in clock)
           for i in range(len(self.coefficients[0]))]
        (m2,e2),_=moments.real_bounds(self.F,float(l),float(h),cell_grid) if l<h else ((arb(0),arb(0)),None)
        ml,el=self.exact_moments(l);mr,er=self.exact_moments(h);dt=aq(h-l)
        M=ml.union(mr)+arb(0,1)*m2*dt**2/8;E=el.union(er)+arb(0,1)*e2*dt**2/8
        if not E>0:raise ArithmeticError('base moment discriminant')
        s=(self.Eref/E).sqrt();q=self.offset+(self.Mref-s*M)/(4*arb.pi())
        if with_rates:
            Cm=[united(sum(aq(w)*row[i] for w,row in zip(ws,self.coefficients)) for ws in wp[1])
                for i in range(len(self.coefficients[0]))]
            # A derivative differs from its interval average by at most M''(h-l)/2.
            md=(mr-ml)/dt+arb(0,1)*m2*dt/2
            ed=(er-el)/dt+arb(0,1)*e2*dt/2
            sd=-s*ed/(2*E);qd=-(s*md+sd*M)/(4*arb.pi())
        T=aq(l).union(aq(h));one,two,pk,fo=self.one,self.two,self.peak,self.four
        cuts=(len(one['coeff']),int(two['split']),len(pk['scalars']),int(fo['split']))
        split=cuts[1];amp=np.asarray(two['coeff'])*np.r_[np.full(split,pk['field_scales'][0]),np.full(len(two['coeff'])-split,pk['field_scales'][1])][:,None]
        profile=fo['profiles']
        if not np.array_equal(profile[:,0],np.linspace(0.,1.,len(profile))):raise ArithmeticError('physical normalization times')
        def norm(col):
            vals=[]
            for t in [l,h]+[Q(j,len(profile)-1) for j in range(len(profile)) if l<Q(j,len(profile)-1)<h]:
                i=min(len(profile)-2,int(t*(len(profile)-1)));v=aq(t*(len(profile)-1)-i)
                vals.append((1-v)*dy(profile[i,col])+v*dy(profile[i+1,col]))
            return united(vals)
        def norm_rate(col):
            return united((len(profile)-1)*(dy(profile[i+1,col])-dy(profile[i,col]))
                          for i in range(len(profile)-1) if l<Q(i+1,len(profile)-1) and Q(i,len(profile)-1)<h)
        fields=[];rates=[]
        for j,(z,col) in enumerate(((one,6),(two,8),(pk,10),(fo,4))):
            vectors=[]
            if j==0:vectors=[exact.cert.scaled(exact.cert.vdy(a),T) for a in z['coeff']]
            elif j==1:vectors=[exact.cert.scaled(exact.cert.vdy(a),(1-T) if i<split else T) for i,a in enumerate(amp)]
            elif j==2:
                for a,k,t in zip(z['directions'],z['scalars'],z['time_centers']):
                    fac=(-((T-dy(t))/dy(float(z['time_width'])))**2/2).exp()
                    vectors.append(exact.cert.scaled(exact.cert.vdy(a),dy(k)*fac))
            else:
                vectors=[exact.cert.scaled(exact.cert.vdy(a),dy(k)*((1-T) if i<cuts[3] else T))
                         for i,(a,k) in enumerate(zip(z['directions'],z['scalars']))]
            fields.append((z,vectors,norm(col),norm(col+1)))
            if with_rates:
                if j==0: dv=[exact.cert.vdy(a) for a in z['coeff']]
                elif j==1:dv=[exact.cert.scaled(exact.cert.vdy(a),arb(-1 if i<split else 1)) for i,a in enumerate(amp)]
                elif j==2:
                    dv=[exact.cert.scaled(v,-(T-dy(t))/dy(float(z['time_width']))**2) for v,t in zip(vectors,z['time_centers'])]
                else:
                    dv=[exact.cert.scaled(exact.cert.vdy(a),dy(k)*(-1 if i<cuts[3] else 1))
                        for i,(a,k) in enumerate(zip(z['directions'],z['scalars']))]
                rates.append((dv,norm_rate(col),norm_rate(col+1)))
        if with_rates:
            result=[interval(r),interval(s),interval(sd),interval(q),interval(qd),str(len(C))]
            for i,(v,dv,axis) in enumerate(zip(C,Cm,self.axes)):
                result.extend([str(int(i**.5)),interval(v),interval(dv),*(interval(a) for a in axis)])
            result.append(str(len(fields)))
            for (z,v,sc,off),(dv,dsc,doff) in zip(fields,rates):
                result.extend([interval(sc),interval(dsc),interval(off),interval(doff),
                               interval(dy(float(z['width']))**2),str(len(v))])
                for center,vec,der in zip(z['centers'],v,dv):
                    result.extend(interval(a) for a in exact.cert.vdy(center))
                    for a,b in zip(vec,der):result.extend([interval(a),interval(b)])
            return '\n'.join(result)+'\n',[str(a) for a in (M,E,md,ed,s,q,sd,qd)]
        result=[interval(r),interval(s),interval(q),str(len(C))]
        for i,(v,a) in enumerate(zip(C,self.axes)):
            result.extend([str(int(i**.5)),interval(v),*(interval(z) for z in a)])
        result.append(str(len(fields)))
        for z,v,sc,off in fields:
            result.extend([interval(sc),interval(off),interval(dy(float(z['width']))**2),str(len(v))])
            for center,vec in zip(z['centers'],v):
                result.extend([*(interval(k) for k in exact.cert.vdy(center)),*(interval(k) for k in vec)])
        return '\n'.join(result)+'\n',[str(w) for w in (M,E,s,q,m2,e2)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    obj=out.parent/'time_cell_offset_solver'
    cpp=Path(__file__).with_name('r940_enclose_the_true_spherical_offsets_with_centered_first_and_second_angular_derivatives.cpp')
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','-fopenmp',str(cpp),'-o',str(obj)],check=True)
    w=Window(root,cfg);start=cfg['start'];m=2**start;addr=out.parent/'all-time-window-starting-rays.txt'
    np.savetxt(addr,[(f,start,i,j) for f in range(6) for i in range(m) for j in range(m)],fmt='%d')
    for index,(a,b,den) in enumerate(cfg['windows']):
        l,h=Q(a,den),Q(b,den)
        content,roots=w.export(l,h,arb(cfg['radius']),cfg['moment_grid'])
        inp=out/f'time-{a}-{b}-{den}-true-interval-coefficients.txt';inp.write_text(content)
        res=out/f'time-{a}-{b}-{den}-residual.txt'
        run=subprocess.run([str(obj.resolve()),str(inp),str(addr),str(res),str(cfg['depth'])],
                env={**os.environ,'OMP_NUM_THREADS':str(cfg['threads'])},stdout=subprocess.PIPE,text=True)
        print('ENTIRE FOUR-STAGE TIME WINDOW',str(l),str(h),roots,run.stdout,flush=True)
        if run.returncode not in (0,3):raise RuntimeError(('physical interval evaluation',run.returncode))
        remain=np.loadtxt(res,ndmin=2,dtype=np.int32) if res.stat().st_size else np.zeros((0,5),dtype=np.int32)
        np.savez_compressed(out/f'time-{a}-{b}-{den}-remaining-actual-directions.npz',remaining=remain,roots=roots,
                         window=[a,b,den],statistics=run.stdout,radius=cfg['radius'],exit_code=run.returncode)
        res.unlink()
        print('SIGNED SPATIAL REMAINDER ON WHOLE TIME WINDOW',str(l),str(h),len(remain),run.returncode,flush=True)
if __name__=='__main__':main()

"""Evaluate the six signed-distance guide, including both spatial derivatives, on each physical slice."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_correct_all_49_true_torus_material_slices_with_both_rolling_feet_first_and_real_affine_local_world_and_registration_fields as correction

real=correction.real
family=real.family
phase=real.phase
tr=real.tr
HSTEP=1/512


class CenteredGuide(family.FixedMaterialGuide):
    def __init__(self, raw, pins):
        self.raw=raw
        self.field=type('FootCount',(),{'samples':range(6)})()

    def guide(self,p):
        W=self.raw(p)
        T=W[:,1:3]
        tang1=T[:,[0,0,1]]
        tang2=T[:,[0,1,1]]
        V=np.zeros_like(W)
        for i in range(3):
            for sign in (-1,1):
                delta=sign*HSTEP*np.eye(3)[i]
                q,u,n,S=self.raw.foot(W[:,0]+delta,p)
                Sd=-S@np.linalg.inv(np.eye(3)-u[:,None,None]*S)
                first=np.einsum('pi,pji->pj',n,T)
                second=np.einsum('pki,pij,pkj->pk',tang1,Sd,tang2,optimize=True)
                second+=np.einsum('pi,pji->pj',n,W[:,3:])
                V[:,:,i]+=sign*np.column_stack((u,first,second))/(2*HSTEP)
        return V,W,(np.ones(len(p),bool),np.zeros(len(p),bool))


def parent_four():
    files=list(Path('.').rglob('the-full-same-material-torus-after-lexicographic-physical-and-tensor-steps.npz'))
    if len(files)!=1:raise ValueError(('missing genuine fourth proposal',len(files)))
    v=np.load(files[0])
    return v if 'world_controls' in v else None


class Model:
    def __init__(self):
        self.first=real.Restore(guide_factory=CenteredGuide)
        self.fourth=parent_four()
        self.map=correction.Material(self.first.prior['macro_material'])
        self.target=correction.Target(self.first.prior,self.first.current)

    def at(self,t,z):
        d=self.fourth
        if d is None:
            return self.first.at(t,z)
        knots=real.time_weights(t,len(d['world_controls']))
        cc=sum(w*d['material_controls'][j] for j,w in knots)
        zz=z.copy()
        for _ in range(20):
            mapped,J=self.map.apply(zz,cc);diff=family.wrap(mapped-z)
            if np.max(abs(diff))<9e-14:break
            zz-=np.linalg.solve(tr(J),diff[:,:,None])[:,:,0]
        else:raise ArithmeticError('fourth inverse did not close')
        base,tangent,rate=self.first.at(t,zz)
        raw=base[:,1:3]
        pull=tangent@tr(raw)@np.linalg.inv(raw@tr(raw))
        y=base.copy()
        for j,w in knots:
            sites=[d[f'field_{j}_{i}'] for i in range(4)]
            cols=correction.field(base,sites,d['pins'][j],d['affine_centers'][j])
            y+=w*(cols@d['world_controls'][j])
        return y,np.linalg.inv(J)@pull@y[:,1:3],rate

    def H(self,z):
        h=self.target.eval(z)
        if self.fourth is None:return h
        L=np.linalg.cholesky(h)
        y=real.fit.unpacked(real.fit.design(z,9,6)@self.fourth['target_controls'])
        return L@(np.eye(2)+y)@tr(L)


def global_controls(data):
    exact=lambda x: Fraction(*float(x).as_integer_ratio())
    rup=lambda row: (Fraction(isqrt((s.numerator*2**96)//s.denominator)+1,2**48)
                     if (s:=sum(exact(x)**2 for x in row)) else Fraction(0))
    out={}
    three=data.first.current
    for key,obj in [('third',three),('fourth',data.fourth)]:
        if obj is None:continue
        co=obj['target_controls'].reshape(-1,3)
        positive=min(1+min(exact(g0),exact(g2))-abs(exact(g1)) for g0,g1,g2 in co)
        registration=max(sum(rup(row) for row in knot) for knot in obj['material_controls'])
        out[key+'_correction_spd_lower']=str(positive)
        out[key+'_coordinate_derivative_displacement_upper']=str(registration)
        if not positive>0 or not registration<1:raise ValueError(('loss of whole spatial map',key,out))
    d=data.fourth
    if d is not None:
        from r940_bound_every_continuous_ambient_world_map_after_the_signed_parallel_on_the_three_step_released_torus import stage
        a=stage(d,'field_',d['world_controls'][:,:-6],2)
        costs=[]
        for j,w in enumerate(d['world_controls'][:,-6:]):
            c=list(map(exact,w))
            row=max(abs(c[0])+abs(c[3])+abs(c[4]),abs(c[1])+abs(c[3])+abs(c[5]),abs(c[2])+abs(c[4])+abs(c[5]))
            costs.append(a[j][0]+row)
        out['fourth_all_space_derivative_upper']=str(max(costs))
        out['fourth_proved_global_diffeomorphism']=max(costs)<1
    return out


def main():
    ctx.prec=128;m=Model()
    certified_controls=global_controls(m)
    print('GLOBAL CONTROLS '+json.dumps(certified_controls),flush=True)
    z=np.vstack((m.first.prior['macro_material'],family.chart.grid(45,25,(.413,.379))))
    H=m.H(z);L=np.linalg.inv(np.linalg.cholesky(H));outW=[];outT=[];cur=[];prices=[];speeds=[]
    # Check the six true spatial target jets at one displaced marked phase in
    # the raw coordinate system. All geometric prices use the actual six jets.
    j0=Fraction(7,16);r=m.first.m.phase(j0);test=family.chart.grid(5,3,(.391,.616))
    G=CenteredGuide(r,None);w,_=G.evaluate(test);err=[];h=1e-5
    for a in (0,1):
        step=h*np.eye(2)[a]
        vp=G.evaluate(test+step)[0];vm=G.evaluate(test-step)[0]
        f=(vp[:,0]-vm[:,0])/(2*h)
        sec=(vp[:,1:3]-vm[:,1:3])/(2*h)
        err.extend([float(np.linalg.norm(f-w[:,1+a],axis=1).max()/(1+np.linalg.norm(w[:,1+a],axis=1).max())),
                    float(np.linalg.norm(sec-w[:,[3+a,4+a]],axis=2).max()/(1+np.linalg.norm(sec,axis=2).max()))])
    if max(err)>.015:raise ArithmeticError(('centered signed-distance derivative check',err))
    for j in range(49):
        w,tan,rate=m.at(Fraction(j,48),z)
        price=real.joint.sample_geometry(w);prices.append(price)
        outW.append(w);outT.append(tan);speeds.append(rate)
        cur.append(real.joint.data.geometry(w)[4])
        if j%6==0 or j==48:
            np.savez_compressed('genuine-global-centered-distance-torus-with-complete-material-tangent-fields.npz',
                                phase=np.arange(j+1)/48,material=z,world_six=outW,registered_tangent=outT,
                                curvatures=cur,common_target=H)
            print('GLOBAL MATERIALS',j,rate,price,flush=True)
    tang=np.array(outT);G=phase.measure(tang)
    lv=np.log(np.linalg.eigvalsh(L[None]@G@tr(L)[None]))
    pair=0.;ij=None
    for j,g in enumerate(G):
        l=np.linalg.inv(np.linalg.cholesky(g))
        q=abs(np.log(np.linalg.eigvalsh(l[None]@G@tr(l)[None])))
        v=q.max()
        if v>pair:
            pair=float(v);ij=[j,*map(int,np.unravel_index(q.argmax(),q.shape))]
    pr=np.array(prices)
    summary=dict(accepted_world_stage=3+int(m.fourth is not None),global_parameter_h='1/512',world_material_count=len(z),
        log_peak=float(abs(lv).max()),rms=float(np.mean(lv**2)**.5),half_pair_log_lower=pair/2,active_pair=ij,
        min_focal=float(pr[:,0].min()),min_rolling=float(pr[:,1].min()),initial_sample_diameter=float(pr[0,2]),
        chord_pair=pr[[0,-1],3].tolist(),material_lower=float(abs(pr[-1,3]-pr[0,3])/2),min_level_speed=min(speeds),
        physical_derivative_check=err,strict_spatial_controls=certified_controls)
    Path('actual-complete-torus-in-a-globally-certified-finite-difference-material-chart.json').write_text(json.dumps(summary,indent=2))
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()

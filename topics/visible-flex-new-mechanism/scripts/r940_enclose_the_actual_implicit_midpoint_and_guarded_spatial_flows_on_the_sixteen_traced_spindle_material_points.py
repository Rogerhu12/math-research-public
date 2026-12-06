"""Propagate inherited directed positions through the actual midpoint, focal and strain fields."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import time

import numpy as np
from flint import arb,ctx
import r940_propagate_the_sixteen_directed_spindle_positions_through_the_original_angular_fields_rigid_cap_pose_and_conditional_flows as prior

pre=prior.pre
ex,vec,dot,add,sub,scale=prior.ex,prior.vec,prior.dot,prior.add,prior.sub,prior.scale


def translated_pose(chain,t):
    model=prior.Pose(chain,t,pre.ease(ex(t)));d=vec([0,0,0])
    for typ,f in chain[22].groups:
        if typ!='shift':continue
        a=prior.period_time(*f['time_activation'],ex(t))
        for theta,row in zip(f['angles'],f['coeff'],strict=True):
            th=ex(theta)
            d=add(d,scale(a*ex(row[-1]),[th.cos(),th.sin(),ex(0)]))
    model.center=add(model.center,d);model.pole=add(model.pole,d)
    return model


def intersect(a,b):
    lo=max(a.lower(),b.lower());hi=min(a.upper(),b.upper())
    if lo>hi:raise ArithmeticError('Two valid enclosures failed to meet')
    return pre.hull(lo,hi)


def shifted(x,c,dy):
    return add(x,scale(c,dy))


class Midpoint:
    def __init__(self,theta,tilt,pose,op,coeff,substeps):
        self.lo=ex(op['lower']);self.hi=ex(op['top']);self.op=op;self.pose=pose
        self.n=[-theta.sin(),theta.cos(),ex(0)]
        self.e=[theta.cos()*tilt.cos(),theta.sin()*tilt.cos(),tilt.sin()]
        self.count=substeps
        if substeps<1:raise ValueError('Invalid number of midpoint steps')
        self.m=int(op['modes']);self.knots=op['knots'];self.freq=ex(op['frequency'])
        self.coeff=np.array(coeff,dtype=object).reshape(-1,2*self.m+1).tolist()
        zrow=vec([0]*(2*self.m+1))
        C=[zrow]*3+self.coeff+[zrow]*3
        self.amp=max(sum(abs(q).upper() for q in row) for row in C)
        knots=[self.knots[0]]*5+list(self.knots)+[self.knots[-1]]*5
        zg=ex(0)
        for i in range(len(C)-1):
            den=(self.hi-self.lo)*(ex(knots[i+6])-ex(knots[i+1]))
            if not den>0:raise ArithmeticError('Incorrect support knot derivative')
            zg=max(zg,(5*sum(abs(q-w) for q,w in zip(C[i+1],C[i],strict=True))/den).upper())
        sg=self.freq*max(sum(abs(w)*((i+1)//2) for i,w in enumerate(row)) for row in C)
        hm=ex(Fraction(118,125))
        if not abs(pose.h)<=hm:raise ArithmeticError('The cap ellipticity left its verified range')
        gate=(1+hm/(1-hm**2).sqrt())/ex(op['delta'])+ex(Fraction(15,4))/ex(op['external_width'])
        self.L=(self.amp*gate*prior.norm(self.e)+abs(self.e[2])*zg+abs(dot(self.n,self.e))*sg)/(2*self.count)
        if not self.L<1:raise ArithmeticError(('The midpoint map lacks scalar monotonicity',str(self.L)))

    def value(self,X):
        if X[2]<=self.lo or X[2]>=self.hi:return ex(0)
        y=pre.clamp((X[2]-self.lo)/(self.hi-self.lo),ex(0),ex(1))
        phi=dot(X,self.n)*self.freq
        basis=[ex(1)]
        for m in range(1,self.m+1):basis.extend([(m*phi).cos(),(m*phi).sin()])
        amplitude=pre.compact(self.knots,[dot(row,basis) for row in self.coeff],y)
        if amplitude==0:return amplitude
        return amplitude*self.pose.implicit(X,self.op)

    def move(self,X,counters):
        if X[2]<=self.lo or X[2]>=self.hi or self.amp==0:
            counters['inactive_midpoint']+=1
            return X
        for _ in range(self.count):
            rad=self.amp/self.count
            v=pre.hull(-rad,rad)
            for j in range(16):
                # Every root lies in the first amplitude box. Restrict its entire
                # image, then use the midpoint residual and the global line slope.
                mid=v.mid()
                at_mid=self.value(shifted(X,mid/2,self.e))/self.count-mid
                proposal=mid+arb(0,(abs(at_mid)/(1-self.L)).upper())
                nxt=intersect(v,proposal)
                nxt=intersect(nxt,self.value(shifted(X,nxt/2,self.e))/self.count)
                counters['directed_root_contractions']+=1
                if nxt.rad()>=v.rad()*ex(.995) or nxt.rad()<ex(2.e-18):
                    v=nxt;break
                v=nxt
            X=shifted(X,v,self.e)
            counters['genuine_midpoint_steps']+=1
        return X


def activation(rec,t,level):
    if level!=19:return prior.period_time(*json.loads(str(rec['op_json'].item()))['time_activation'],t)
    left,at,right=[ex(float(rec[k])) for k in ('left','time','right')]
    if t<=left or t>=right:return ex(0)
    return prior.step(t,left,at) if t<=at else 1-prior.step(t,at,right)


def operations(stage,level,pose,t):
    records=stage.steps if level==21 else (stage.groups if level==20 else stage.definitions)
    out=[]
    for num,rec in enumerate(records):
        a=activation(rec,t,level)
        if a==0:continue
        op=json.loads(str(rec['op_json'].item()));theta=ex(float(rec['theta']))
        it=int(rec['iteration']) if 'iteration' in rec else round((float(rec['theta'])-op['angle'])/op['turn'])
        sign=(-1)**it
        f=(len(op['knots'])-2)*(2*op['modes']+1)
        co=scale(a,vec(rec['coeff']))
        n=0
        for i,(th,tilt) in enumerate(((theta,ex(sign*.32)),(pre.hull(theta+ex(1.27),ex(float(rec['theta'])+1.27)),ex(sign*.77)))):
            local=op if not i else dict(op,lower=op['second_lower'])
            out.append(('flow',Midpoint(th,tilt,pose,local,co[n:n+f],int(rec['steps'][i]))));n+=f
        if level in (19,20):
            if level==19:
                for C,e,r,repeat in zip(*(rec[k] for k in ('strain_center','strain_axis','strain_radius','stretch_steps')),strict=True):
                    out.append(('local',(vec(C),vec(e),vec(e),ex(r),co[n],int(repeat),1,op)));n+=1
                keys=('bend_center','bend_axis','bend_tangent','bend_radius')
            else:keys=('centers','normals','tangents','radii')
            for C,e,v,r in zip(*(rec[k] for k in keys),strict=True):
                out.append(('local',(vec(C),vec(e),vec(v),ex(r),co[n],1,2,op)));n+=1
        if level!=19:out.append(('dilate',(ex(op['lower']),pose.ceiling(op),a*ex(float(rec['area_correction'])))))
        if n!=len(co):raise ArithmeticError('Incomplete physical coefficient list')
    return out


def move(X,ops,pose,count):
    for kind,item in ops:
        if kind=='flow':X=item.move(X,count);continue
        if kind=='dilate':
            lo,hi,a=item
            y=pre.clamp((X[2]-lo)/(hi-lo),ex(0),ex(1));rate=(64*(y*(1-y))**3*a).exp()
            X=[rate*X[0],rate*X[1],X[2]];count['axis_operations']+=2;continue
        C,e,v,r,a,times,power,op=item
        if a==0:continue
        for _ in range(times):
            d=sub(X,C);win=prior.pos(1-dot(d,d)/r**2)
            if win==0:continue
            z=dot(d,v);f=z if power==1 else z**2/2
            X=shifted(X,a*f*win**5*pose.implicit(X,op)/times,e)
            count['active_local_steps']+=1
    return X


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=176
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=pre.original.movie.Movie(pc,src)
    previous=json.loads((src/'directed-spindle-coordinate-enclosures-after-the-original-angular-pose-and-conditional-fields.json').read_text())
    result=[]
    for group in previous:
        j=group['index'];t=M.ts[j];_,chain,_=pre.original.map_nodes(M,j);pose=translated_pose(chain,t)
        first=group['levels'][-1];levels=list(range(first-1,18,-1))
        plans={i:operations(chain[i],i,pose,ex(t)) for i in levels}
        output=[];count=dict(inactive_midpoint=0,genuine_midpoint_steps=0,directed_root_contractions=0,axis_operations=0,active_local_steps=0)
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:
            reference={i:z[f'level_{i}_X'] for i in levels}
        for item in group['points_by_original_material_seed']:
            idx=item['id'];b=item['boxes'][-1]
            X=[pre.hull(ex(float.fromhex(lo)),ex(float.fromhex(hi))) for lo,hi in zip(b['lower'],b['upper'],strict=True)]
            boxes=[]
            for i in levels:
                X=move(X,plans[i],pose,count)
                box=pre.record(X,reference[i][idx]);box['level']=i;boxes.append(box)
                if not box['error_upper_display']<.001:raise ArithmeticError(('Unresolved large propagated uncertainty',j,idx,i,box))
            output.append(dict(id=idx,boxes=boxes))
        d=dict(index=j,time=t,levels=levels,counts=count,actions=[len(plans[i]) for i in levels],points_by_original_material_seed=output,
               max_error=[max(x['boxes'][k]['error_upper_display'] for x in output) for k in range(len(levels))])
        result.append(d)
        (out/'actual-spindle-point-boxes-after-implicit-midpoint-flows-and-guarded-middle-frame-fields.json').write_text(json.dumps(result,allow_nan=False))
        print('REGISTERED_ACTUAL_MIDPOINT_BOXES',json.dumps({k:v for k,v in d.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(results=[{k:v for k,v in d.items() if k!='points_by_original_material_seed'} for d in result],seconds=time.perf_counter()-start),allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

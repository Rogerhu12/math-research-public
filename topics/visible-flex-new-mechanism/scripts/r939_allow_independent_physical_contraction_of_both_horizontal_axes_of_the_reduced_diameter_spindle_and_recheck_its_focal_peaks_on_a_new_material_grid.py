"""Independent horizontal contractions with a common hard cap scale, a true new layout, and fractional hard-rim tests."""
import argparse
import json
from fractions import Fraction
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from flint import ctx

import r939_contract_both_horizontal_and_vertical_coordinates_of_the_certified_spindle_while_preserving_the_complete_waist_and_the_labels_of_both_new_hard_disks as base
import r939_recover_the_exactly_shared_initial_spindle_with_both_open_material_donors_and_its_full_free_orbit_two_jet as native
import r939_enclose_the_optimal_rigid_material_displacement_of_the_certified_waist_including_fractional_shoulder_advances_against_the_old_true_paths as macro


class Family(base.Family):
    def speed(self,c,table):
        ax,ay,ss,bb=np.split(c,4)
        B,D,U=table;ac=np.column_stack((ax,ay))
        angle=U@ac;rate=(B@ac)/self.radius
        k=np.cos(angle);dk=-np.sin(angle)*rate
        ddk=-k*rate**2-np.sin(angle)*(D@ac)/self.radius
        s=B@ss;theta=angle.mean(axis=1)
        l=np.cos(theta)*np.sqrt(1-s*s)*np.exp(-(B@bb))
        dl=l*(-np.tan(theta)*rate.mean(axis=1)-s*(D@ss)/(1-s*s)-(D@bb))
        return k,dk,ddk,l,dl


class Data(base.Data):
    def take(self,indices):
        z=super().take(indices)
        d=Data.__new__(Data);d.__dict__.update(z.__dict__);return d

    def shape(self,c):
        P=self.family;k,kp,kpp,l,lp=P.speed(c,self.S)
        z=P.height(c,self.H);z=np.where(self.z<=P.parts[0],self.z,z)
        xy=self.X[:,:2];X=np.column_stack((k*xy,z))
        mh=self.N[:,:2]/k
        M=np.column_stack((mh,(self.N[:,2]-base.dot(kp*xy,mh))/l));area=np.sqrt(base.dot(M,M));N=M/area[:,None]
        s=self.T[:,:,2];S=s[:,:,None]*s[:,None,:];u=self.T[:,:,:2]
        p=np.einsum('nsi,ni->ns',u,kp*mh)
        acc=p[:,:,None]*s[:,None,:]+s[:,:,None]*p[:,None,:]
        acc+=(base.dot(kpp*xy,mh)+lp*M[:,2])[:,None,None]*S
        II=(self.II-acc)/area[:,None,None]
        T=np.concatenate((k[:,None,:]*u+s[:,:,None]*(kp*xy)[:,None,:],(l[:,None]*s)[:,:,None]),axis=2)
        return X,N,T@T.transpose(0,2,1),II


def fit(c,D,angles,op,R,history):
    r=op['rolling'];n=D[0].family.n;P=D[0].family
    mass=P.maxarg;active=np.eye(n);zero=np.zeros((n,n))
    bounds=np.concatenate([np.hstack((sg*active,zero,-active,zero)) if k==0 else np.hstack((zero,sg*active,-active,zero))
                           for k in (0,1) for sg in (-1,1)])
    eq=np.r_[mass,-mass,np.zeros(2*n),0.][None,:]
    lower=np.r_[np.full(2*n,-.90),np.zeros(2*n)];upper=np.r_[np.full(3*n,.90),np.full(n,.57)]
    val,stage=base.price(c,D,angles,r,R);trust=.095
    for j in range(op['steps']):
        act=[base.Constraints(d,st,r,R,False) for d,st in zip(D,stage)]
        rows=lambda v:np.concatenate([a.rows(v) for a in act])
        f=rows(c);J=np.empty((len(f),len(c)))
        for i in range(len(c)):
            v=c.astype(complex);v[i]+=1.e-24j;J[:,i]=rows(v).imag/1.e-24
        if j==0:
            v=np.sin(1+np.arange(len(c)));v[n:2*n]=v[:n]
            h=2.e-7;fd=float(np.max(np.abs((rows(c+h*v)-rows(c-h*v))/(2*h)-J@v)))
            if fd>3.e-5:raise ArithmeticError('Physical derivative error '+str(fd))
        A=np.vstack((np.column_stack((J,-np.ones(len(f)))),np.column_stack((bounds,np.zeros(len(bounds))))))
        y=np.r_[-f,-bounds@c]
        # Equality on the two integrated angle controls is exact in the
        # specified physical profile. The basis masses are the knot spans/6.
        sol=linprog(np.r_[np.zeros(len(c)),1.],A_ub=A,b_ub=y,A_eq=eq,b_eq=[-(mass@(c[:n]-c[n:2*n]))],
                    bounds=[*zip(np.maximum(lower-c,-trust),np.minimum(upper-c,trust)),(None,None)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        oldval=val;tries=[]
        for t in (1.,.65,.4,.23,.12,.06):
            new=c+t*sol.x[:-1];u,nextstage=base.price(new,D,angles,r,R);tries.append(float(u))
            if u<val-3.e-6:
                c=new;val=u;stage=nextstage;trust=min(.16,1.13*trust);break
        else:trust*=.54
        history.append(dict(iteration=j+1,old_score=float(oldval),new_score=float(val),trials=tries,
                            rows=len(f),equality_error=float(mass@(c[:n]-c[n:2*n])),
                            slope_control_error=float(np.max(bounds@c)),first_fd=fd))
        if trust<.0025:break
    return c,stage


def canonical(c,P):
    # The listed binary values specify rationals. Exactly match the two
    # integrated angles before rounding the evaluation, then majorize each
    # signed speed control and clip any zero-bound roundoff.
    xx,yy,ss,bb=[[Fraction(float(v)) for v in arr] for arr in np.split(c,4)]
    knots=list(map(lambda v:Fraction(float(v)),P.s.t))
    mass=[(knots[i+6]-knots[i])/6 for i in range(3,len(knots)-9)]
    j=max(range(len(mass)),key=mass.__getitem__)
    yy[j]+=sum(w*(x-y) for w,x,y in zip(mass,xx,yy))/mass[j]
    ss=[max(s,abs(x),abs(y)) for s,x,y in zip(ss,xx,yy)]
    bb=[max(0,b) for b in bb]
    if max(ss)>=Fraction(91,100) or sum(w*(x-y) for w,x,y in zip(mass,xx,yy))!=0:
        raise ArithmeticError('Exact common disk scale or vertical speed')
    return np.array(list(map(float,xx+yy+ss+bb)))


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=180
    op=cfg['two_actual_axes'];parts=op['knots'];P=Family(parts,op['source_cylinder'],18)
    source=native.Source(args,cfg)
    with np.load(args.input/'graph_return'/cfg['graph_return']['paths']['name']) as ar:
        rows,ww=macro.examine(source.wide,ar)
    np.savez_compressed(args.out/'actual-dyadic-waist-witnesses.npz',**ww)
    result=dict(status='computed actual waist',waist=rows,
                weights=base.digest(args.out/'actual-dyadic-waist-witnesses.npz'),stages=[])
    out=args.out/'summary.json'
    def save():
        result['seconds']=time.perf_counter()-tic;out.write_text(json.dumps(result,allow_nan=False)+'\n')
    save()
    fields=[];angles=[];D=[]
    for label in ('work','held'):
        with np.load(args.input/'whole_return'/cfg['whole_return'][label]['name']) as arc:
            W=arc['W'];angles.append(W.shape[2]);fields.append(W.reshape(6,-1,3));D.append(Data(fields[-1],P))
    # This layout is evaluated on the true common-jet source for the first
    # time. Its original six spatial jets are saved independently of c.
    nr,nu,shift=op['third'];x,u,W=source.grid(nr,nu,shift);angles.append(len(u));fields.append(W.reshape(6,-1,3))
    file=args.out/'additional-true-reference.npz';np.savez_compressed(file,W=W,x=x,u=u)
    result['fresh_reference']=base.digest(file);save()
    D.append(Data(fields[-1],P))
    with np.load(args.input/'joint_size_return'/cfg['joint_size_return']['field']['name']) as orig:
        a,b=np.split(orig['controls'],2)
    c=np.r_[a,a,a,b]
    result['unmodified_input_on_fresh']=D[-1].read(c,op['rolling'],angles[-1])[0]
    # The new physical aim is the diameter the certified 180th waist-node
    # displacement can pay, minus a positive origin-radius reserve.
    R=rows[0]['lower']/.6-op['radius_reserve'];result['origin_target']=R;save()
    for stage,count in enumerate((2,3)):
        history=[];c,s=fit(c,D[:count],angles[:count],op,R,history)
        proposal=c.copy();c=canonical(c,P)
        extra=Family(parts,op['source_cylinder'],31);outputs=[Data(w,extra).read(c,op['rolling'],j) for w,j in zip(fields,angles)]
        vals=[z[0] for z in outputs];savefields=dict(controls=c,exact_definition_seed=proposal,knots=np.asarray(parts))
        for i,v in enumerate(outputs):
            for label,q in zip(('X','N','I','II'),v[5]):savefields[label+'_'+str(i)]=q
        file=args.out/('two-independent-section-axes-'+str(stage)+'.npz');np.savez_compressed(file,**savefields)
        result['stages'].append(dict(trained=count,checks=vals,steps=history,field=base.digest(file)));save()
    result['status']='complete';save()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))

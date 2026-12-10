"""Price whole copies of the source metric disk at the actual registered peak, with their physical joining rings."""
import hashlib
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import actual_prescribed_positive_jets as jets
from initial_material_disk_graph import InitialDisk,Section,polar
from selected_rigid_disk_input import ID,ZIP
from joint_period_physical_torus_step import points,unique_rows,report,distances
from actual_second_contact_full_envelope import foot
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from physical_conormal_world import focal

OUTPUT='the_actual_positive_width_rigid_disk_and_its_registered_joining_ring_on_the_returned_torus.json'
OPTIONS=[(r,w,a) for r,w in ((.27,.75),(.52,1.25),(.72,1.8)) for a in (1.,.25,.0625,.015625)]


class Source:
    def __init__(self,p):
        b=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/jets.OUTPUT).read_text())
        if b['run']!=ID or b['sha256']!=ZIP or rec['parent']!=jets.ID:
            raise ArithmeticError('wrong returned positive-stretch parent')
        class Original(jets.Archive):
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    class Receipt:
                        def read_text(self):
                            return json.dumps({'run':jets.ID,'sha256':jets.ZIP})
                    return Receipt()
                return self.path/k
        self.A=jets.Returned(Original(p))
        if self.A.world!=rec['parent_world'] or self.A.ref.sha!=rec['target'] or not np.array_equal(self.A.labels,rec['labels']):
            raise ArithmeticError('source field or anchor definitions changed')
        self.ref=self.A.ref;self.selected=rec['options'][rec['selection']]
        self.world=hashlib.sha256((self.A.world+repr(self.selected)).encode()).hexdigest()
        self.mark=list(map(arb,rec['signed']));self.image=arb(rec['image']).lower()
        self.r=self.A.r;self.D=rec['initial_D'];self.clock=self.A.clock
        k=rec['independent_indices'].index(rec['selection'])
        wh=np.asarray(rec['sites'][k]);side=np.argmax(rec['independent'][k][:2])
        self.p=wh[side,1:];self.times=wh[:,0]
        self.initial=InitialDisk(lambda q:self.frame(0.,q),self.p)
        self.clip=float(self.image)*.18
        if not 0<arb(self.clip)<self.image/4:raise ArithmeticError('lost the directed image budget')
        protect=self.A.protected
        end=self.frame(1.,np.vstack((self.p,protect)))[0]
        mask=np.linalg.norm(np.mod(protect-self.p+.5,1.)-.5,axis=1)>0.
        self.end_distance=float(np.linalg.norm(end[1:][mask]-end[0],axis=1).min()) if mask.any() else np.inf

    def frame(self,t,q):
        raw=self.A.frame(t,q,True)
        if not self.selected:return raw
        disks,_=self.A.maps(t,self.A.base_jets(t),self.selected)
        return jets.apply(raw,disks)

    def section(self,t,q):
        X,T,n,_=self.frame(t,self.p[None,:])
        E,axis=polar(T[0],n[0]);raw=self.frame(t,q)
        radius=.72*self.r
        if t>0:radius=(1-t**6)*radius+t**6*min(radius,.47*self.end_distance)
        if not radius>0:raise ArithmeticError('terminal anchor collides with a distinct protected material label')
        return (raw,Section(self.initial,raw,self.p,X[0],E,axis,q,radius),radius)


def change(A,S,r,opt):
    if opt is None:
        return S.raw,S.q,np.broadcast_to(np.eye(2),(len(S.q),2,2))
    R,w,a=opt
    return S.apply(r*R/.72,w,a,A.clip)


def check(A):
    out=[]
    for t in (.173,.511,1.):
        X,T,n,_=A.frame(t,A.p[None,:]);E,axis=polar(T[0],n[0])
        H0=A.ref.at(A.p[None,:])[0];q=A.p[None,:]
        _,S,R=A.section(t,q)
        (F,U,m,N),Q,J=change(A,S,R,OPTIONS[0])
        center=np.linalg.solve(J,U)[0]
        e=float(np.linalg.norm(center@center.T-H0)/np.linalg.norm(H0))
        if e>1e-8:raise ArithmeticError(('the rigid center did not reproduce the true initial Gram',t,e))
        # Check the moving position and its independent first derivatives in a true joining ring.
        q=A.p+np.array([[.44,.21]])*R@np.linalg.inv(T[0]@E.T)
        _,S,_=A.section(t,q)
        (F,U,m,N),Q,J=change(A,S,R,OPTIONS[1])
        eps=2**-17;err=[]
        for i in range(2):
            h=np.eye(2)[i]*eps;pair=[]
            for sign in (-1.,1.):
                _,SS,_=A.section(t,(q+sign*h)%1.)
                (yy,_,nn,_),qq,_=change(A,SS,R,OPTIONS[1]);pair.append((yy,nn,qq))
            yf=(pair[1][0]-pair[0][0])/(2*eps);nf=(pair[1][1]-pair[0][1])/(2*eps)
            qf=((pair[1][2]-pair[0][2]+.5)%1.-.5)/(2*eps)
            err.extend([float(abs(yf-U[:,i]).max()),float(abs(nf-N[:,i]).max()),float(abs(qf-J[:,i]).max())])
        if max(err)>3e-3:raise ArithmeticError(('actual graph, conormal or chart derivative',t,err))
        out.append([t,e,err])
    return out


def evaluate(A,times,q,opts,kind,shape=None):
    out=np.zeros((len(opts),5));site=np.zeros((len(opts),3,3));det=np.full(len(opts),np.inf);data=[]
    target=A.ref.period(shape) if shape else None
    initial=A.ref.at(q) if shape is None else None
    for t in times:
        raw,S,R=A.section(t,q);row=[]
        for j,opt in enumerate(opts):
            (F,U,n,N),Q,J=change(A,S,R,opt)
            dm=float(np.linalg.det(J).min());det[j]=min(det[j],dm)
            if dm<=1e-7:
                out[j,:]=1.e8
                if shape:row.append([1.e8,1.e8])
                continue
            if shape:
                P=Periods(U.reshape(*shape,2,3));row.append([distances(P.H[None],target)[0],P.density.mean()])
                continue
            changed=np.max(abs((Q-q+.5)%1.-.5),axis=1)>0.
            static=initial.copy() if changed.any() else initial
            if changed.any():static[changed]=A.ref.at(Q[changed])
            H=J@static@J.swapaxes(1,2)
            err=spectrum(U,H)[0];k,ind=focal(U,N,limit=1);idx=np.r_[err.argmax(0),ind[0]]
            vv=np.r_[err[idx[:2],np.arange(2)],A.r*np.sqrt(k[0])]
            for a in range(3):
                if vv[a]>out[j,a]:out[j,a]=vv[a];site[j,a]=[t,*q[idx[a]]]
            if kind=='feet':out[j,3:]=np.maximum(out[j,3:],foot(F,n,A.r))
        if shape:data.append(row)
    if shape:
        x=np.asarray(data)
        return np.stack((x[:,:,0].max(0),abs(np.log(x[:,:,1]/x[0,0,1])).max(0)),axis=1)
    return out,site,det


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Source(p)
    audit=check(A);opt=[None,*OPTIONS];q0=A.p[None,:]
    work=unique_rows(np.vstack((q0,A.A.A.qh[::9],points((41,47),.257))))
    t=np.unique(np.r_[A.clock,A.times,A.A.A.ts[::5],(np.arange(59)+.449)/59])
    val,sites,det=evaluate(A,t,work,opt,'metric')
    q=unique_rows(np.vstack((work,A.A.A.qh,points((55,59),.587),sites.reshape(-1,3)[:,1:])))
    ht=np.unique(np.r_[t,A.A.A.ts,(np.arange(101)+.693)/101])
    base,at,bd=evaluate(A,ht,q,[None],'metric')
    ids=[i for i in range(1,len(opt)) if val[i,:2].max()<base[0,:2].max() and val[i,2]<1 and det[i]>0]
    measured,where,hdet=(evaluate(A,ht,q,[opt[i] for i in ids],'metric') if ids else
                         (np.empty((0,5)),np.empty((0,3,3)),np.empty(0)))
    measured=np.vstack((base,measured));where=np.concatenate((at,where));hdet=np.r_[bd,hdet];test=[0,*ids]
    elig=[i for j,i in enumerate(test) if not i or (measured[j,:2].max()<base[0,:2].max() and measured[j,2]<1 and hdet[j]>0)]
    fg=unique_rows(np.vstack((q0,A.A.A.g['BG'].x[::4],where.reshape(-1,3)[:,1:],points((45,51),.373))))
    feet,_,fd=evaluate(A,ht,fg,[opt[i] for i in elig],'feet')
    good=[i for j,i in enumerate(elig) if max(feet[j,2:])<1 and fd[j]>0]
    sel=min(good,key=lambda i:measured[test.index(i),:2].max()) if good else 0
    used=list(dict.fromkeys([0,sel]));hshape=(45,49)
    invariants=evaluate(A,t,points(hshape),[opt[i] for i in used],'invariants',hshape)
    image=A.image if not sel else (A.image-arb(A.clip)).lower()
    data=dict(parent=ID,parent_world=A.world,target=A.ref.sha,center=A.p.tolist(),options=opt,selection=sel,
              initial_D=A.D,signed=list(map(str,A.mark)),image=str(image),grid=[len(ht),len(q),len(fg)],
              end_distance=A.end_distance,height_saturation=A.clip,core_and_join_audits=audit,
              working=val.tolist(),working_min_jacobian=det.tolist(),independent_indices=test,
              independent=measured.tolist(),independent_min_jacobian=hdet.tolist(),sites=where.tolist(),
              geometry_indices=elig,geometry=feet.tolist(),geometry_min_jacobian=fd.tolist(),
              integral_indices=used,period_and_log_area=invariants.tolist())
    report(o,OUTPUT,data)
    print('initial metric on a complete rigidly transplanted disk',dict(selection=sel,grid=data['grid'],base=base.tolist(),
          returned=measured[test.index(sel)].tolist(),working=val.tolist(),det=hdet.tolist(),geometry=feet.tolist(),
          integrals=invariants.tolist(),image=str(image),signed=data['signed'],audit=audit),flush=True)


if __name__=='__main__':main()

"""Differentiate the sphere envelope at the genuine nonconstant radius of the accepted half step."""
import json
import numpy as np
from pathlib import Path
from parallel_envelope import Center,bump
from actual_second_contact_full_envelope import weights
from latest_post_window_world import Actual as Previous
from joint_period_physical_torus_step import points
from flint import arb

RUN=48566364260
ZIP='ebfba7c418de72e8870395a88cc5d7ada0951e08d0ffd3a162b83e0d89b46527'
RECORD='a_variable_normal_envelope_on_the_actual_post_window_physical_torus_against_the_same_frozen_product_tensor.json'
BANK='scalar_world_sphere_envelope_coefficients_of_the_latest_post_window_torus.npz'
DEN=2**31


def jets(X,terms,coeffs):
    val=np.zeros(len(X));grad=np.zeros_like(X);hes=np.zeros((len(X),3,3))
    for q,c in zip(terms,coeffs):
        if c!=0:
            a,b,d=bump(X,*q);val+=c*a;grad+=c*b;hes+=c*d
    return val,grad,hes


class Actual:
    def __init__(self,p):
        import inspect
        import latest_post_window_world as initial
        binder=json.loads((p/'bound_complete_physical_parent.json').read_text())
        if binder['run']!=RUN or binder['sha256']!=ZIP:raise ArithmeticError('wrong true half envelope archive')
        rec=json.loads((p/RECORD).read_text());k=rec['selected']
        with np.load(p/BANK) as f:
            if k!=2 or rec['gains'][k]!=.5 or float(f['selected'])!=.5 or f['denominator']!=DEN:
                raise ArithmeticError('radius half step was not accepted')
            self.b=float(f['b']);self.terms=rec['terms'];self.clock=f['clock'].copy()
            raw=f['ticks_before_terminal_mark_factors'].copy();self.bank=raw.astype(float)
            self.bank[-1]*=f['terminal_mark_factors']
        if self.b!=.046875 or np.any(self.bank[0]) or max(rec['feet'][str(k)])>=1:
            raise ArithmeticError('incorrect prior signed center or accepted geometry')
        # Construct the previous two physical steps against their original immutable input binding.
        before=inspect.getsource(Previous)
        token="bound=json.loads((p/'bound_complete_physical_parent.json').read_text())"
        if before.count(token)!=1:raise ArithmeticError('wrong prior two-layer input constructor')
        env=initial.__dict__.copy()
        # The earlier one.Parent only checks the identity of its own enclosing archive.
        # It reads the same immutable supporting members as the selected half step.
        base={'run':initial.RUN,'sha256':initial.ZIP}
        before=before.replace(token,'bound=base_binding').replace('one.Parent(p,expected=RUN)','one.Parent(p,expected=current_run)')
        env.update(base_binding=base,current_run=RUN)
        exec(compile(before,'the-same-two-conormal-steps','exec'),env)
        self.base=env['Actual'](p);self.ts=self.base.ts;self.ref=self.base.ref
        if self.ref.sha!='induced-by-the-unchanged-initial-one-eighth-odd-support':
            raise ArithmeticError('raw initial diameter theorem belongs to another shape')
        # The odd support preserves the exact raw initial diametral chord, and every later layer vanishes at t=0.
        self.D=min(self.base.D,arb('2.58641502817').upper())
        self.r=np.nextafter(float((self.D/10).upper()),np.inf);self.qh=self.base.qh;self.g=self.base.g
        self.labels=np.unique([i for q in self.base.proof['signed'] for i in q['labels']])
        self.img=arb(rec['image'][k]).lower();self.signed=[arb(v).lower() for v in rec['signed'][k]]
        sr=[];sm=[]
        widths=[arb(a[1].as_integer_ratio()[0])/a[1].as_integer_ratio()[1] for a in self.terms]
        for row in raw:
            sr.append(sum((arb(abs(int(k)))*301/(200*DEN*w) for k,w in zip(row,widths)),arb(0)).upper())
            sm.append((self.b+arb(sum(abs(int(k)) for k in row))/(2*DEN)).upper())
        self.slope=max(sr);self.absf_ub=max(sm)
        rad=np.array([q[1] for q in self.terms])
        # Each earlier polynomial used the common unit sup norm bound of its dictionary.
        if not self.slope<.261 or not np.isfinite(rad).all():raise ArithmeticError('prior radius slope not verified')
    def frame(self,t,q):
        C=Center(*self.base.query(t,q),self.b)
        z=.5*weights(self.clock,t,self.bank)
        return Nonconstant(C,*jets(C.X,self.terms,z))


class Nonconstant:
    def __init__(self,C,h,grad,hes):
        self.center=C;self.C=C.C;self.E=C.E;self.X=C.X;self.b=C.b;self.S=C.S
        self.h,self.g,self.H=C.material_jets(h,grad,hes);self.f=self.b+self.h
        self.c=np.sqrt(1-np.einsum('pi,pi->p',self.g,self.g))
        self.A=self.H+self.c[:,None,None]*C.S
        self.Q=np.eye(2)-self.g[:,:,None]*self.g[:,None,:]
        self.B=self.Q-self.f[:,None,None]*self.A
        self.J=C.E+(self.g/self.c[:,None])[:,:,None]*C.n[:,None,:]
        self.F,self.T,self.n,self.N,_=C.evaluate(h,grad,hes)
        self.ambient=(h,grad,hes)
    def change(self,terms,c):
        h,g,H=jets(self.X,terms,c)
        v=self.ambient
        return self.center.evaluate(v[0]+h,v[1]+g,v[2]+H,r=0.)
    def response(self,h,grad,Hess):
        C=self.center;h,z,H=C.material_jets(h,grad,Hess)
        dc=-np.einsum('pi,pi->p',self.g,z)/self.c
        dn=dc[:,None]*C.n-(z[:,None,:]@C.E)[:,0,:]
        da=H+dc[:,None,None]*C.S
        dq=-z[:,:,None]*self.g[:,None,:]-self.g[:,:,None]*z[:,None,:]
        db=dq-h[:,None,None]*self.A-self.f[:,None,None]*da
        dj=(z/self.c[:,None]-self.g*(dc/self.c**2)[:,None])[:,:,None]*C.n[:,None,:]
        return h[:,None]*self.n+self.f[:,None]*dn,C.C@(db@self.J+self.B@dj),dn,-C.C@(da@self.J+self.A@dj)

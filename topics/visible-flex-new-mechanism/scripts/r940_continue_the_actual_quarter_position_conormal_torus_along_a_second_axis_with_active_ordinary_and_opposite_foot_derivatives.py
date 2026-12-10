"""Move the accepted quarter conormal world again, including its actual two-foot responses."""
from pathlib import Path
import inspect,json
import numpy as np
from scipy.spatial import cKDTree
from flint import arb
import actual_contact_eighth as original
from physical_contact_lift import evaluate

RUN=48549135693
ZIP='8eeccd74a987a0525aa78a48daadad8753f50276aeb4544c46590048530c34c8'
OUT='the_actual_one_eighth_world_after_a_position_dependent_change_of_the_physical_gauss_map.json'
RAW='physical_position_and_conormal_terms_on_the_one_eighth_integrated_torus.npz'


class Recovered:
    def __init__(self,p):
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/OUT).read_text());z=np.load(p/RAW);k=rec['selected']
        if (bound['run']!=RUN or bound['sha256']!=ZIP or rec['parent']!=48532695219 or
                rec['gains'][k]!=.25 or float(z['selected'])!=.25 or not rec['continuous_embedding'][k]['embedded']):
            raise ArithmeticError('unrecognized accepted physical quarter')
        self.old=original.Parent(p,expected=RUN);self.B=self.old.B;self.ts=self.old.ts
        self.coeff=np.load(p/'selected_regular_odd_world_from_the_saved_two_endpoint_quarter_family.npz')
        older=json.loads((p/'preserved_diameter_and_the_measured_physical_curvatures_of_the_saved_two_endpoint_odd_support_worlds.json').read_text())
        if (older['selected_gain']!=.125 or float(self.coeff['gain'])!=.125 or self.old.h>=0 or
                older['base_raw']!=self.old.rec['source_world']):raise ArithmeticError('different initial one-eighth support')
        self.h=.125;self.terms=rec['terms'];self.axis=z['axis'];self.ticks=z['ticks'];self.clock=z['clock']
        if np.any(self.ticks[0]):raise ArithmeticError('inconsistent fixed first surface')
        self.oldrec=rec;original_cap=arb(rec['diameter']);self.diameter_cap=original_cap.upper()
        self.signed_abs=[(arb(v).lower()*original_cap.lower()).lower() for v in rec['signed'][k]]
        self.image=arb(rec['image'][k]).lower();self.r=np.nextafter(float((self.diameter_cap/10).upper()),np.inf)
        cert=rec['continuous_embedding'][k];R=arb(243)/1000
        u=arb(cert['least_stretch_lower']).lower();K=arb(cert['absolute_curvature_upper']).upper()
        dist=arb(cert['displacement']).upper();upper=(2-u).upper()
        x=(arb.pi()/(2*R*upper*K)).lower();theta=min((arb.pi()/2).lower(),x)
        self.reach=min((1/K).lower(),(R*theta.sin()-dist).lower())
        if not self.reach>arb(48)/1000:raise ArithmeticError(('conservative source reach',str(self.reach)))
        print('exact first conormal embedding and integrated-reach lower',cert,str(self.reach),flush=True)
    def query(self,t,q):
        X=original.Seed.query(self,t,q)
        return evaluate(*X,self.axis,self.terms,.25*original.physical_clock(self.ticks,t,self.clock))


def active_feet(state,velocity,r,limit=140):
    Y,T,n,N=state;V,_,W,_=velocity;stack=[];tiny=1e-18
    for sign in (-1,1):
        center=Y+sign*r*n
        for k,tree in enumerate((cKDTree(Y),cKDTree(Y-sign*r*n))):
            j=tree.query(center,k=min(9,len(Y)))[1];i=np.broadcast_to(np.arange(len(Y))[:,None],j.shape)
            keep=i!=j;i=i[keep];j=j[keep];d=Y[j]-Y[i];den=np.einsum('pi,pi->p',d,d)
            if np.any(den<=1e-22):raise ArithmeticError('repeated independent material station')
            normal=n[i] if k==0 else n[i]+n[j]
            x=np.einsum('pi,pi->p',d,normal)
            if k==0:ratio=2*r*abs(x)/den
            else:
                gap=n[i]-n[j];len2=(gap*gap).sum(1);z=np.hypot(x,np.sqrt(den*len2));ratio=r*(abs(x)+z)/den
            ids=np.argsort(ratio)[-limit:];ii=i[ids];jj=j[ids];dv=V[jj]-V[ii]
            sq=2*np.einsum('pi,pim->pm',d[ids],dv)
            dno=W[ii] if k==0 else W[ii]+W[jj]
            dx=np.einsum('pim,pi->pm',dv,normal[ids])+np.einsum('pi,pim->pm',d[ids],dno)
            if k==0:ds=2*r*np.sign(x[ids])[:,None]*dx
            else:
                sgn=np.sign(x[ids]);z0=np.maximum(z[ids],tiny)
                dl=2*np.einsum('pi,pim->pm',gap[ids],W[ii]-W[jj])
                ds=r*((sgn+x[ids]/z0)[:,None]*dx+(len2[ids,None]*sq+den[ids,None]*dl)/(2*z0[:,None]))
            rows=(ds-ratio[ids,None]*sq)/den[ids,None]
            stack.append((rows,ratio[ids]))
    return np.vstack([x[0] for x in stack]),np.concatenate([x[1] for x in stack])


def changed(s,old,new):
    if s.count(old)!=1:raise ArithmeticError('pinned source difference: '+old[:75])
    return s.replace(old,new)


def main():
    env=original.__dict__.copy();env.update(Seed=Recovered,active_feet=active_feet)
    code=inspect.getsource(original.design)
    code=changed(code,'_,Ds,_,Ns=columns(shape,a,terms)','geom_columns=columns(shape,a,terms);_,Ds,_,Ns=geom_columns')
    code=changed(code,'    hbound=max(capH','    active,values=active_feet(shape,geom_columns,A.r)\n    rows(active,0.,1.-2e-5-values)\n    hbound=max(capH')
    code=changed(code,'.0072 if t==1 else .076','.005 if t==1 else .054')
    exec(compile(code,'fit-the-true-two-foot-loads','exec'),env)
    code=inspect.getsource(original.build)
    code=changed(code,'[1.,-2.,1.])/np.sqrt(6.)','[2.,1.,1.])/np.sqrt(6.)')
    code=changed(code,'    T0=A.query','    gq=unique_rows(np.vstack((gq,np.asarray(A.oldrec["locations"]).reshape(-1,3)[:,1:])))\n    clock=np.unique(np.r_[clock,np.asarray(A.oldrec["locations"]).reshape(-1,3)[:,0]])\n    T0=A.query')
    exec(compile(code,'actual-quarter-foot-locations-and-new-axis','exec'),env)
    code=inspect.getsource(original.coefficient_certificate)
    code=changed(code,'R=arb(243)/1000','R=source_reach')
    exec(compile(code,'actual-second-contact-tube-base','exec'),env)
    code=inspect.getsource(original.main)
    code=changed(code,"A=Seed(Path('previous'))","A=Seed(Path('previous'));globals()['source_reach']=A.reach")
    code=changed(code,'parent=48532695219','parent=RUN,first_contact_reach=str(A.reach)')
    code=changed(code,OUT,'the_second_physical_conormal_displacement_of_the_quarter_world_with_both_ordered_foot_loads.json')
    code=changed(code,RAW,'second_position_and_conormal_coefficients_on_the_actual_quarter_physical_world.npz')
    env['RUN']=RUN
    exec(compile(code,'second-true-position-and-conormal-world','exec'),env)
    env['main']()


if __name__=='__main__':main()

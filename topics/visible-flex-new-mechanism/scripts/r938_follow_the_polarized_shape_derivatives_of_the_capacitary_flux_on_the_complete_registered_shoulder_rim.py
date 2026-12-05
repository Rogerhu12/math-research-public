"""Physical polarized energy derivatives for the isolated lower-rim second harmonic of the capacitary flux."""
import numpy as np
from r938_separate_the_true_polar_rim_fluxes_and_independent_frequency_blocks_of_two_saved_boundary_forms import strongest_partner


def pair_stress(sol,grad,a,b):
    grad_a=grad@a;grad_b=grad@b;I=sol['inverse'];T=sol['tangent']
    av=np.einsum('nij,nj->ni',I,grad_a);bv=np.einsum('nij,nj->ni',I,grad_b)
    aT=np.einsum('ni,nic->nc',av,T);bT=np.einsum('ni,nic->nc',bv,T)
    return (np.sum(av*grad_b,axis=1)[:,None,None]*(I@T)
            -av[:,:,None]*bT[:,None,:]-bv[:,:,None]*aT[:,None,:])*sol['measure'][:,None,None]


def reports(sol,partners=None):
    L=sol['low'];U=sol['high'];m=(len(L)-1)//4;a=np.eye(len(L))[0];ans=[]
    for name,ids in (('lower_k2',np.arange(3,5)),('lower_k4',np.arange(7,9)),
                     ('upper_k2',np.arange(2*m+3,2*m+5)),('lower_all',np.arange(1,1+2*m))):
        if partners is None:
            b,lb=strongest_partner(a,ids,L,U)
        else:
            b=np.asarray(partners[name])
        if np.linalg.norm(b)<=1e-12:
            b=np.zeros(len(L));b[ids[0]]=1
        den=np.sqrt((a@U@a)*(b@U@b));da=a@(U-L)@a;db=b@(U-L)@b
        minus=abs(a@(U+L)@b)-np.sqrt(max(0.,da*db))
        ans.append(dict(pair=name,partner=b.tolist(),primal=float((a@U@b)/den),
              dual=float((a@L@b)/den),midpoint=float(abs(a@(U+L)@b)/(2*den)),
              signed_epsilon_lower=float(minus/(2*den))))
    return ans


def linear(sol):
    rows=reports(sol);n=len(sol['low']);a=np.eye(n)[0]
    L=sol['low'];U=sol['high'];gl=sol['gradient_low'];gu=sol['gradient_high']
    out=[];values=[]
    for rec in (rows[0],rows[-1]):
        b=np.array(rec['partner']);ua=a@U@a;ub=b@U@b;den=np.sqrt(ua*ub)
        usa=pair_stress(sol,gu,a,a);usb=pair_stress(sol,gu,b,b)
        um=pair_stress(sol,gu,a,b);lm=-pair_stress(sol,gl,a,b)
        # The partner is fixed for each supporting step. Acceptance rereads the best
        # partner and two separate primal/dual fluxes on the entire new field.
        for tag,mix in (('primal',um),('dual',lm)):
            val=rec[tag];scale=np.sign(val) if val else 1.
            out.append(scale*(mix/den-.5*val*(usa/ua+usb/ub)));values.append(abs(val))
    return np.array(values),np.stack(out)

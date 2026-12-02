"""Improve the true band's all-O(3) registration using its addressed directed node cloud."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from torsion_helix_certified_closed_frenet_ribbon import LABELS


def dy(v):return Q.from_float(float(v))
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def mvsub(p,q):return [a-b for a,b in zip(p,q)]
def dot(p,q):return sum(a*b for a,b in zip(p,q))


def exact_registration(x,y,weights,sign):
    x=[[sign*p[0],p[1],p[2]] for p in x]
    prob=[v/sum(weights) for v in weights]
    cx=[sum(w*p[k] for w,p in zip(prob,x)) for k in range(3)]
    cy=[sum(w*p[k] for w,p in zip(prob,y)) for k in range(3)]
    a=[mvsub(p,cx) for p in x];b=[mvsub(p,cy) for p in y]
    S=[[sum(w*p[i]*q[j] for w,p,q in zip(prob,a,b)) for j in range(3)] for i in range(3)]
    e=sum(w*(dot(p,p)+dot(q,q)) for w,p,q in zip(prob,a,b))
    tr=sum(S[i][i] for i in range(3))
    d=[S[1][2]-S[2][1],S[2][0]-S[0][2],S[0][1]-S[1][0]]
    K=[[tr]+d]+[[d[i]]+[S[i][j]+S[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    def okay(v):
        lam=(e-v*v)/2
        M=[[(lam if i==j else 0)-K[i][j] for j in range(4)] for i in range(4)]
        for i in range(4):
            if M[i][i]<=0:return False
            for j in range(i+1,4):
                for k in range(i+1,4):M[j][k]-=M[j][i]*M[i][k]/M[i][i]
        return True
    lo,hi=Q(0),Q(2)
    for _ in range(38):
        m=(lo+hi)/2
        if okay(m):lo=m
        else:hi=m
    return lo


class Ribbon:
    def __init__(self,path,support):
        with np.load(path,allow_pickle=False) as z:
            ns=int(z['ns']);nu=int(z['nu']);self.s=int(z['grid_denominator'])
            en=int(z['error_denominator']);self.r=dy(z['support_radius']);self.L=4*dy(z['quarter_length'])
            c=z['centers_grid'].reshape(ns,nu,3);n=z['normals_grid'].reshape(ns,nu,3)
            self.C={-1:c[:,0],1:c[:,-1]};self.N={-1:n[:,0],1:n[:,-1]}
            ec=Q(int(z['center_node_error_numerator']),en);ea=Q(int(z['normal_node_error_numerator']),en)
            # Css = K sqrt(1+w²)+w+r Nss also bounds |Pss| by the archived derivation.
            Pss=Q(int(z['center_ss_numerator']),en)
            self.err=ec+self.r*ea+Pss*(self.L/ns)**2/8
            self.width=Q(*map(int,z['halfwidth_fraction']))
            addr={str(z[k]) for k in ('core_spec_sha256','core_summary_sha256','finite_input_sha256')}
            if addr!=set(support['source_sha256'].values()) or (ns,nu)!=(support['ns'],support['nu']):
                raise ArithmeticError('Unaddressed true ribbon cloud')
        self.ns=ns;self.fit={}
        for edge in (-1,1):
            p=(self.C[edge]+float(self.r)*self.N[edge])/self.s
            self.fit[edge]=CubicSpline(np.arange(ns+1)*float(self.L)/ns,np.vstack((p,p[0])),bc_type='periodic')
    def rational(self,s,edge):
        ind=(s%self.L)*self.ns/self.L;j=ind.numerator//ind.denominator;u=ind-j;k=(j+1)%self.ns
        c=self.C[edge];n=self.N[edge]
        return [((1-u)*(int(c[j,g])+self.r*int(n[j,g]))+u*(int(c[k,g])+self.r*int(n[k,g])))/self.s for g in range(3)]
    def num(self,s,edges,k):
        out=np.empty((len(s),3))
        for edge in (-1,1):
            mask=(edges==edge);out[mask]=self.fit[edge](s[mask],k)
        return out


def objective(x,R,sign,edges):
    n=len(edges);h=x[0];s=x[1:n+1];logit=np.r_[0.,x[n+1:]]
    w=np.exp(logit-logit.max());w/=w.sum()
    X=R.num(s,edges,0);Y=R.num(s+h,edges,0);Xp=R.num(s,edges,1);Yp=R.num(s+h,edges,1)
    X[:,0]*=sign;Xp[:,0]*=sign
    x0=w@X;y0=w@Y;A=X-x0;B=Y-y0
    u,_,vt=np.linalg.svd(A.T@(w[:,None]*B));u[:,-1]*=np.linalg.det(u@vt)
    rot=u@vt;d=B-A@rot;e2=np.einsum('ij,ij->i',d,d);f=w@e2
    residual=2*w[:,None]*d
    dh=float(np.sum(residual*Yp));ds=np.sum(residual*(Yp-Xp@rot),axis=1)
    dl=(w*(e2-f))[1:]
    return -f,-np.r_[dh,ds,dl]


def init(R,sign,phase):
    lab,weight=LABELS[sign];edges=np.array([e for e,_ in lab]);s=np.array([k*float(R.L)/320 for _,k in lab])
    w=np.array(weight);x=np.r_[phase,s,np.log(w[1:]/w[0])]
    return edges,x


def certified(R,edges,x,sign,phase=None):
    n=len(edges);h=dy(x[0]) if phase is None else phase
    labels=[dy(a) for a in x[1:n+1]];a=np.r_[0.,x[n+1:]];w=np.exp(a-a.max())
    # Quantization is part of the exact witness and does not alter the finite
    # true geometry. Zero weight would be legal but is unnecessary here.
    weights=[max(1,int(round(t*(1<<34)))) for t in w]
    X=[R.rational(s,int(e)) for s,e in zip(labels,edges)];Y=[R.rational(s+h,int(e)) for s,e in zip(labels,edges)]
    proxy=exact_registration(X,Y,[Q(v) for v in weights],sign);low=proxy-2*R.err
    return dict(sign=sign,phase=str(h),physical_labels=[str(v) for v in labels],edges=list(map(int,edges)),
                integer_weights=weights,exact_interpolant_lower=str(proxy),true_lower=str(low),numeric_true_lower=float(low))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cloud',required=True);ap.add_argument('--support-return',required=True);ap.add_argument('--return-file',required=True)
    ap.add_argument('--maxiter',type=int,default=450)
    o=ap.parse_args();started=time.perf_counter_ns()
    try:
        z=json.loads(Path(o.support_return).read_text());D=Q(z['exact_D_upper']);R=Ribbon(o.cloud,z)
        rows=[];eps=.065;lo,hi=.985,1.095
        for h0 in (1.0294772969279262,1.044,1.058):
            edges,x=init(R,-1,h0);n=len(edges)
            bounds=[(lo,hi)]+[(v-eps,v+eps) for v in x[1:n+1]]+[(-5,5)]*(n-1)
            a=minimize(objective,x,args=(R,-1,edges),jac=True,method='L-BFGS-B',bounds=bounds,
                       options=dict(maxiter=o.maxiter,ftol=3.e-16,gtol=5.e-10,maxls=40))
            neg=certified(R,edges,a.x,-1);h=Q(neg['phase'])
            pe,px=init(R,1,float(h));pos=certified(R,pe,px,1,phase=h)
            lower=min(Q(neg['true_lower']),Q(pos['true_lower']))
            row=dict(search_start=h0,iterations=int(a.nit),message=str(a.message),negative=neg,positive=pos,lower=str(lower))
            rows.append(row)
            print('RIBBON_MATERIAL_CHECKPOINT '+json.dumps(dict(h=float(h),actual_minus=neg['numeric_true_lower'],
                  actual_plus=pos['numeric_true_lower'],margin=float(lower-3*D/10),nit=int(a.nit))),flush=True)
        best=max(rows,key=lambda a:Q(a['lower']));low=Q(best['lower']);margin=low-3*D/10
        corridor=Q(28,25)*(R.L/4)-Q(best['negative']['phase'])
        reserve=min(R.width/4,margin/4) if margin>0 else Q(0)
        result=dict(cloud_sha256=sha(o.cloud),support_return_sha256=sha(o.support_return),actual_O3_lower=str(low),
            numeric_lower=float(low),D_upper=str(D),true_diameter_margin=str(margin),numeric_ratio_lower=float(low/D),
            true_band_witness_passes=margin>0,nonempty_helical_corridor_length_after_translation=str(corridor),
            mark_inset_for_relative_smoothing=str(reserve),inner_band_lower_after_inset=str(low-2*reserve),
            true_point_interpolation_error=str(R.err),best=best,other_trials=[dict(phase=v['negative']['phase'],lower=v['lower']) for v in rows],
            science_ns=time.perf_counter_ns()-started,
            scope='Both determinant components and all translations are rigorous for the selected true marked band phase. Realization on an entire intrinsic material flow still has to be supplied.')
        dest=Path(o.return_file);dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(json.dumps(result,separators=(',',':'),sort_keys=True)+'\n')
        print('RIBBON_MATERIAL_RETURN '+json.dumps(result,sort_keys=True),flush=True)
    finally:
        print('RIBBON_MATERIAL_SCIENCE_NS',time.perf_counter_ns()-started,flush=True)


if __name__=='__main__':
    main()

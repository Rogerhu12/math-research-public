"""Prove a local single-valued physical graph of the corrected finite skin over true Frenet columns."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
import math
from pathlib import Path
import time
import numpy as np
from flint import arb

def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def dy(v):return Q.from_float(float(v))
def ceil(x):return -((-x.numerator)//x.denominator)
def upper_sqrt(x,bits=42):
    if x<0:raise ArithmeticError('Empty square-root interval')
    n=1<<bits;t=math.isqrt((x.numerator*n*n)//x.denominator)
    return Q(t+int(t*t*x.denominator<x.numerator*n*n),n)
def lower_sqrt(x,bits=42):
    n=1<<bits
    return Q(math.isqrt((x.numerator*n*n)//x.denominator),n)
def rd(a,d):return (a+d//2)//d
def physical(x):return dict(exact=str(x),display=float(x))

class Input:
    def __init__(self,o):
        src=json.loads(Path(o.support_return).read_text());core=json.loads(Path(o.core_return).read_text())
        with np.load(o.cloud,allow_pickle=False) as z:
            if str(z['core_summary_sha256'])!=sha(o.core_return) or str(z['finite_input_sha256'])!=sha(o.finite_archive) or set(src['source_sha256'].values())!={str(z[k]) for k in ('core_summary_sha256','core_spec_sha256','finite_input_sha256')}:
                raise ArithmeticError('Source power sites and certified true physical cloud do not have identical addresses')
            self.ns=int(z['ns']);nu=int(z['nu']);self.U=int(z['grid_denominator']);d=int(z['error_denominator'])
            self.ec=Q(int(z['center_node_error_numerator']),d);self.en=Q(int(z['normal_node_error_numerator']),d)
            self.r=dy(z['support_radius']);self.L=4*dy(z['quarter_length']);self.w=Q(*map(int,z['halfwidth_fraction']))
            C=z['centers_grid'].reshape(self.ns,nu,3);normal=z['normals_grid'].reshape(self.ns,nu,3)
            self.n=normal[:,[0,-1]].copy();self.k=1<<24;self.rhat=round(self.r*self.k)
            if self.U>1<<28 or self.U<1<<22 or np.max(abs(self.n))>self.U*2:raise ArithmeticError('Unsupported integer cloud range')
            self.P=C[:,[0,-1]]+rd(self.rhat*self.n,self.k)
        self.S=1<<o.bits
        if not 20<=o.bits<=25 or self.U%self.S:raise ValueError('Use a compatible integer grid')
        self.scale=self.U//self.S
        if not core['true_band_embedding']['embedded_ribbon_proved'] or not arb(core['true_band_embedding']['kappa_abs_upper'])<4:raise ArithmeticError('The certified Frenet curvature K<4 is required')
        self.K=Q(4);delta=abs(self.r-Q(self.rhat,self.k))
        self.enderr=self.ec+self.r*self.en+delta*(1+self.en)+Q(1,self.U)
        with np.load(o.finite_archive,allow_pickle=False) as z:
            pts=z['centers'];sizes=[dy(v) for v in z['squared_radii']];n0=int(z['original_site_count'])
        cap=sorted(src['auxiliary_caps'],key=lambda x:x['site'])
        if len(cap)!=12 or len(sizes)!=n0+len(cap):raise ArithmeticError('Expected the corrected twelve auxiliary sites')
        for j in range(0,12,4):
            chosen=min(sizes[n0+j:n0+j+4]+[dy(float(Q(row['certified_q2_floor']))) for row in cap[j:j+4]])
            sizes[n0+j:n0+j+4]=[chosen]*4
        self.c=np.array([[round(dy(t)*self.S) for t in row] for row in pts],np.int64)
        self.hh=np.array([ceil(q*self.S**2) for q in sizes],np.int64)
        self.ll=np.array([(q*self.S**2).__floor__() for q in sizes],np.int64)
        self.c2=np.sum(self.c*self.c,axis=1);self.ce=Q(1,self.S)
        self.maxc=Q(sum(map(int,np.ptp(self.c,axis=0))),self.S)
        self.g=rd(self.P[:,0]+self.P[:,1],2*self.scale);self.ge=self.enderr+Q(1,self.S)
        self.ss=self.S*self.S
        if int(abs(self.c).max())>self.S*4 or max(self.hh)>self.ss:raise ArithmeticError('Unexpected finite generator range')
    def frame_line(self,u):
        q=u/self.w;k=2*q.denominator;v1=q.denominator+q.numerator;v0=q.denominator-q.numerator
        amp=max(Q(1),abs(q));fac=(1+self.w**2)/(1+u*u)
        root=lower_sqrt(fac,24);rn=int(root*self.k)
        if max(abs(v0),abs(v1),k)>5000 or amp>8:raise ValueError('Unsupported extrapolation fraction')
        p=rd(v0*self.P[:,0]+v1*self.P[:,1],k*self.scale)
        nm=rd(v0*self.n[:,0]+v1*self.n[:,1],k)
        nn=rd(rn*nm,self.k*self.scale)
        a=p+rd(self.rhat*nn,self.k)
        ep=amp*self.enderr+Q(1,self.S)
        en=(1+self.w**2)*(amp*self.en+Q(1,self.U))+(amp*(1+self.en)+Q(1,self.U))/self.k+Q(1,self.S)
        ea=ep+self.r*en+abs(self.r-Q(self.rhat,self.k))*(1+en)+Q(1,self.S)
        return p,a,ep,ea
    def maxdist(self,p):
        delta=np.maximum(abs(p.min(axis=0)-self.c.max(axis=0)),abs(p.max(axis=0)-self.c.min(axis=0)))
        return Q(sum(map(int,delta)),self.S)
    def line(self,u):
        p,a,ep,ea=self.frame_line(u)
        dp=self.maxdist(p);da=self.maxdist(a)
        if 40*max(dp*dp,da*da,self.maxc**2,1)*self.ss>=2**62 or max(abs(p).max(),abs(a).max())>4*self.S:raise ArithmeticError('Integer power products exceed the guarded range')
        corr=2*dp*(ep+self.ce)+(ep+self.ce)**2+self.maxc*self.ce/2
        lcorr=da*(ea+self.ce)
        pm=lm=gap=None;pg=pl=gg=None
        for start in range(0,self.ns,128):
            x=p[start:start+128];y=a[start:start+128]
            A=np.sum(y*y,axis=1)[:,None]+self.c2[None,:]-2*(y@self.c.T)-2*self.hh[None,:]
            low=A.min(axis=1)
            D=np.sum(x*x,axis=1)[:,None]+self.c2[None,:]-2*(x@self.c.T)-self.ll[None,:]
            nearest=np.argpartition(D,7,axis=1)[:,:8];idx=np.arange(len(x))
            upper=32*np.min(D,axis=1)
            for i in range(8):
                for j in range(i):
                    m,n=nearest[:,i],nearest[:,j];delta=self.c[m]-self.c[n];dd=np.sum(delta*delta,axis=1)
                    for k in (1,2,3):
                        upper=np.minimum(upper,8*((4-k)*D[idx,m]+k*D[idx,n])-k*(4-k)*dd)
            dif=upper-16*low
            m=int(np.argmax(upper));n=int(np.argmin(low));h=int(np.argmax(dif))
            val=int(upper[m]);lo=int(low[n]);dg=int(dif[h])
            if pm is None or val>pm:pm=val;pg=start+m
            if lm is None or lo<lm:lm=lo;pl=start+n
            if gap is None or dg>gap:gap=dg;gg=start+h
        return (Q(pm,32*self.ss)+corr,Q(lm,2*self.ss)-self.r**2-lcorr,
                Q(gap,32*self.ss)+self.r**2+corr+lcorr,[pg,pl,gg])
    def nonlocal_distance(self,a):
        ds=self.L/self.ns;start=max(1,ceil((a-ds)/ds));best=None;pair=None
        for step in range(start,self.ns//2+1):
            d=self.g-np.roll(self.g,-step,axis=0);s=np.sum(d*d,axis=1);i=int(np.argmin(s));v=int(s[i])
            if best is None or v<best:best=v;pair=[i,(i+step)%self.ns]
        return max(Q(0),lower_sqrt(Q(best,self.ss))-2*self.ge-ds),pair

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cloud','finite-archive','core-return','support-return','output'):ap.add_argument('--'+key,required=True)
    ap.add_argument('--widths',nargs='+',default=['3/200','3/100','3/50'])
    ap.add_argument('--du-max',default='1/400');ap.add_argument('--zcap',default='1/50')
    ap.add_argument('--bits',type=int,default=24);o=ap.parse_args();folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();result=dict(rows=[])
    try:
        R=Input(o);widths=sorted(set(map(Q,o.widths)));du=Q(o.du_max);z=Q(o.zcap)
        if not 0<du<=Q(1,100) or not 0<z<Q(1,8) or min(widths)<=0 or max(widths)>8*R.w:raise ValueError('Use strictly local Frenet columns')
        result.update(source={k:sha(getattr(o,k)) for k in ('cloud','finite_archive','core_return','support_return')},
            radius=str(R.r),signed_normal='+(N+uT)/sqrt(1+u^2)',ns=R.ns,finite_sites=len(R.c),K_upper=str(R.K))
        def save():
            result['science_ns']=time.perf_counter_ns()-start
            (folder/'return.json').write_text(json.dumps(result,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
        cache={};aa=Q(1,4);nonlocald,pair=R.nonlocal_distance(aa)
        for w in widths:
            num=ceil(2*w/du);labels=[-w+2*w*k/num for k in range(num+1)]
            for v in labels:
                if v not in cache:cache[v]=R.line(v)
            a=max(labels,key=lambda v:cache[v][0]);b=min(labels,key=lambda v:cache[v][1]);c=max(labels,key=lambda v:cache[v][2])
            U=cache[a][0];low=cache[b][1];gap=cache[c][2];G=2*upper_sqrt(2*gap)
            hs=R.L/(2*R.ns);hu=w/num;spd=upper_sqrt(1+w*w);ell=spd*hs+hu
            # Pss = k N - u (k T + B) up to sign, so |Pss| <= K*sqrt(1+u²)+|u|.
            # P_s and P_u are orthogonal to n, including at all true cloud nodes.
            taylor=R.r*((R.K*spd+w)*hs**2+2*hs*hu)+G*ell+ell**2
            Sbound=max(U,-low)+taylor
            dg=G+2*ell+2*R.r*(upper_sqrt(1+R.K**2)*hs+hu)
            m=2*R.r/spd-dg-2*z
            pool=upper_sqrt(w*w+z*z);local=1-R.K**2*aa**2/6-R.K*pool
            tube=local>0 and nonlocald>2*pool and 1-R.K*z>0
            graph=m>0 and m*z>Sbound and tube
            cut=Sbound/m if m>0 else None
            # A ball about the contact neighborhood inherits the full gradient direction bound.
            curvature=2/(2*R.r-dg-2*cut) if graph and 2*R.r>dg+2*cut else None
            dzdu=dzds=None
            if graph:
                dev=dg+2*cut;atroot=2*R.r/spd-dev
                if atroot>0:
                    dzdu=dev/atroot
                    dzds=(dev*spd+cut*(2*R.r*w*R.K+dev*upper_sqrt(1+R.K**2)))/atroot
            row=dict(width=str(w),columns=num+1,zcap=str(z),primal_upper=physical(U),dual_lower=physical(low),
                actual_max_gap=physical(gap),worst_s_index_u=[[cache[a][3][0],str(a)],[cache[b][3][1],str(b)],[cache[c][3][2],str(c)]],
                all_label_abs_S=physical(Sbound),all_label_grad_deviation=physical(dg),uniform_vertical_increase=physical(m),
                sufficient_bracket_halfwidth=physical(cut) if cut is not None else None,root_abs_bound=physical(cut) if graph else None,
                root_abs_first_s_upper=physical(dzds) if dzds is not None else None,root_abs_first_u_upper=physical(dzdu) if dzdu is not None else None,
                root_second_form_norm_ae_upper=physical(curvature) if curvature is not None else None,
                nonlocal_curve_center_distance_lower=physical(nonlocald),nonlocal_grid_witness=pair,local_tube_margin=physical(local),
                actual_local_tube_injective=tube,all_true_columns_single_corrected_finite_skin_graph=graph)
            result['rows'].append(row);save();print('TRUE_LOCAL_SKIN_GRAPH_CHECKPOINT '+json.dumps(row,allow_nan=False),flush=True)
        result['scope']='Continuous true Frenet columns and the corrected finite half-shrink body. A local normal graph has C1,1 regularity. It does not identify the finite skin exactly with P, prove global reach, or give a metric-preserving closed slide.'
        save();print('TRUE_LOCAL_SKIN_GRAPH_RETURN '+json.dumps(result,allow_nan=False,sort_keys=True),flush=True)
    finally:print('TRUE_LOCAL_SKIN_GRAPH_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)

if __name__=='__main__':main()

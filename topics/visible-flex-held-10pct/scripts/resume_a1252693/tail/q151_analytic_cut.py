"""Differentiate the original implicit momentum root and its radial two-jet along every paid native cut tangent."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

import numpy as np


def read(p):
    return json.loads(Path(p).read_bytes())


def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


# A four-component jet stores value, a cut-height direction, radial derivative,
# and the mixed derivative. Array columns are independent physical directions.
class Jet:
    __array_priority__=1000
    def __init__(self,v,t=0,x=0,xt=0):
        self.v,self.t,self.x,self.xt=v,t,x,xt
    @staticmethod
    def cast(a):
        return a if isinstance(a,Jet) else Jet(a)
    def __add__(self,b):
        b=self.cast(b);return Jet(self.v+b.v,self.t+b.t,self.x+b.x,self.xt+b.xt)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.t,-self.x,-self.xt)
    def __sub__(self,b):return self+(-self.cast(b))
    def __rsub__(self,b):return self.cast(b)+(-self)
    def __mul__(self,b):
        b=self.cast(b)
        return Jet(self.v*b.v,self.t*b.v+self.v*b.t,self.x*b.v+self.v*b.x,
                   self.xt*b.v+self.t*b.x+self.x*b.t+self.v*b.xt)
    __rmul__=__mul__
    def chain(self,v,d1,d2):
        return Jet(v,d1*self.t,d1*self.x,d1*self.xt+d2*self.t*self.x)
    def inv(self):
        v=1/self.v;return self.chain(v,-v*v,2*v*v*v)
    def sqrt(self):
        v=np.sqrt(self.v);return self.chain(v,.5/v,-.25/(self.v*v))
    def __truediv__(self,b):return self*self.cast(b).inv()


def momentum_integrand(L,P,Pt,W,E):
    K=L-Pt;T=2*K+K*K+E*P*P;u=W*T
    S=1-W*P*P;sd=(1-u).sqrt()
    fc=u*(2+sd)/(2*sd*(1+sd)*(1+sd))
    gc=W*(P*P+S*T/(1+sd))/(S*sd)
    return .5*(K*K+E*P*P)+K*Pt+T*fc+(1+K)*Pt*gc


def factored(B):
    n=len(B);L=np.zeros_like(B)
    for i in range(n):
        for j in range(i+1):
            q=B[i,j]-L[i,:j]@L[j,:j]
            if i==j:
                assert q>0;L[i,j]=np.sqrt(q)
            else:L[i,j]=q/L[j,j]
    def solve(rhs):
        out=rhs.copy()
        for i in range(n):out[i]=(out[i]-L[i,:i]@out[:i])/L[i,i]
        for i in reversed(range(n)):out[i]=(out[i]-L[i+1:,i]@out[i+1:])/L[i,i]
        return out
    return solve


def rel(a,b):
    return float(np.max(np.abs(a-b)/(1+np.abs(a)+np.abs(b))))


def matrix_report(a):
    a=np.asarray(a);i=np.unravel_index(np.argmax(np.abs(a)),a.shape)
    return dict(max_abs=float(abs(a[i])),index=[int(v) for v in i],signed=float(a[i]))


def analytic(data,dtype,slope_audit=None):
    ar=lambda key:np.asarray(data[key],dtype=dtype)
    g=data['g'];p=lambda key:dtype(g[key]);r=p('r');w=p('w');W=p('w2');E=p('E')
    dr=p('drdx');k=p('dlogwdx');sigma=dr/r;m=data['modes'];n=data['quadrature'];J=m+1
    two=dtype(2);rt2=np.sqrt(two);freq=ar('freq');L=ar('L');Ldot=ar('Ldot')
    y=ar('state');f=ar('field');I=np.eye(m,dtype=dtype);q=y[:m];pi=y[m:2*m]
    dirs=np.vstack((I,dtype(data['rho'])*ar('graph').reshape(m,m)))
    dQ,dpi=dirs[:m],dirs[m:];dF=ar('fieldJacobian').reshape(2*m+2,2*m)@dirs
    C=ar('original_root_cosines');S=ar('original_root_sines');Cj=ar('original_jet_cosines');Sj=ar('original_jet_sines')
    B=ar('B').reshape(J,J);solve=factored(B)
    lv,P,Pt,D,area=ar('angular_L_P_Pt_D_A').T
    lv,P,Pt,De,area=(v[:,None] for v in (lv,P,Pt,D,area))
    coeff=-freq*r**3/(rt2*w)
    pdir=coeff[:,None]*dQ
    pd=S@pdir;td=C[:,1:]@(freq[:,None]*pdir)
    pxm=coeff*(f[:m]+(3*sigma-k)*q);px=Sj@pxm;tx=Cj[:,1:]@(freq*pxm)
    pxtm=coeff[:,None]*(dF[:m]+(3*sigma-k)*dQ)
    pxt=Sj@pxtm;txt=Cj[:,1:]@(freq[:,None]*pxtm)
    z=Jet(P,pd,px[:,None],pxt);zt=Jet(Pt,td,tx[:,None],txt)
    wej=Jet(W,x=2*W*k);eej=Jet(E,x=2*W*k)
    # The differentiated root fixes the physical target in each tangent direction.
    fac=dtype(data['orientation'])*np.sqrt(dtype(12))*dtype(data['mu'])/(rt2*r**4*W)
    tar=np.vstack((np.zeros((1,m),dtype=dtype),fac*dpi))
    frozen=momentum_integrand(Jet(lv),z,zt,wej,eej)
    right=tar-C.T@frozen.t/n;Lt=solve(right)
    dlv=C@Lt
    # The radial evaluator sets L_x=0 in the explicit source, solves B Ldot=right,
    # and uses its own original trigonometric sampling for P_x, Ptheta_x and projection.
    full=momentum_integrand(Jet(lv,dlv),z,zt,wej,eej)
    target_x=np.r_[dtype(0),fac*(f[m:2*m]-(4*sigma+2*k)*pi)]
    Lx_rhs=target_x-Cj.T@full.x.ravel()/n
    target_xt=np.vstack((np.zeros((1,m),dtype=dtype),fac*(dF[m:2*m]-(4*sigma+2*k)*dpi)))
    # The exact root Jacobian is C* [A D^(-3/2)] C, with A=1+Lv+W Pt.
    # Its differentiated action on the paid Ldot avoids constructing a 3-D tensor.
    dT=2*(1+lv-Pt)*(dlv-td)+2*E*P*pd
    dcoef=(dlv+W*td)/(De*np.sqrt(De))+(dtype(1.5)*area*W*dT)/(De**2*np.sqrt(De))
    dB_Ldot=C.T@(dcoef*(C@Ldot)[:,None])/n
    mixed_rhs=target_xt-Cj.T@full.xt/n-dB_Ldot
    Lxt=solve(mixed_rhs)
    slope=(freq**2*r**3)[:,None]*dQ+rt2*w*Lt[1:]
    second=((freq**2*r**3)[:,None]*(dF[:m]+3*sigma*dQ)+rt2*w*(Lxt[1:]+k*Lt[1:]))/dr
    means=w*Lt[:1];meanrr=w*(Lxt[:1]+k*Lt[:1])/dr
    raw=np.vstack((slope/r**4,second/r**4,means/r**4,meanrr/r**4,I))
    assert raw.shape==(3*m+2,m) and np.isfinite(raw).all()
    # Independently, f_j=r^4 Q_j yields the same slope through the native ODE Jacobian.
    alt=(r**4/dr)*dF[:m]+4*r**3*dQ
    base=np.asarray(data['jets']['second'],dtype=dtype)
    second0=(freq**2*r**3*(f[:m]+3*sigma*q)+rt2*w*(Ldot[1:]+k*L[1:]))/dr
    # Componentwise backward errors scale the residual by the work in each row.
    def backward(B,x,rhs,add=0):
        return float(np.max(abs(B@x-rhs)/(np.abs(B)@abs(x)+abs(rhs)+add+np.finfo(dtype).tiny)))
    slope_check=float(np.max(abs(slope-alt)/(abs((freq**2*r**3)[:,None]*dQ)+abs(rt2*w*Lt[1:])+abs(alt)+np.finfo(dtype).tiny)))
    if slope_audit is not None:
        diff=np.abs(slope-alt)
        orig_scale=np.abs((freq**2*r**3)[:,None]*dQ)+np.abs(rt2*w*Lt[1:])+np.abs(alt)
        old_ratio=diff/(orig_scale+np.finfo(dtype).tiny)
        work_full=np.abs((freq**2*r**3)[:,None]*dQ)+np.abs(rt2*w*Lt[1:])+4*r**3*np.abs(dQ)+abs(r**4/dr)*(np.abs(ar('fieldJacobian').reshape(2*m+2,2*m)[:m])@np.abs(dirs))
        Rn=dtype(float(.295))/r**4
        fmt=lambda x:np.format_float_scientific(dtype(x),precision=28,unique=False)
        def at(i):
            a,b=map(int,np.unravel_index(int(i),diff.shape))
            return dict(output_mode=2*(a+1),input_mode=2*(b+1),cut_slope=fmt(Rn*slope[a,b]),ODE_slope=fmt(Rn*alt[a,b]),
                        normalized_absolute_error=fmt(Rn*diff[a,b]),prior_contracted_scale=fmt(Rn*orig_scale[a,b]),
                        prior_relative=fmt(old_ratio[a,b]),uncontracted_ODE_and_cut_work=fmt(Rn*work_full[a,b]),
                        work_relative=fmt(diff[a,b]/(work_full[a,b]+np.finfo(dtype).tiny)))
        worst=old_ratio.max();ties=np.flatnonzero(old_ratio==worst)
        slope_audit.update(maximum_prior_relative=at(np.argmax(old_ratio)),number_at_maximum=len(ties),
                           largest_absolute_at_tied_maximum=at(ties[np.argmax(diff.ravel()[ties])]),
                           largest_absolute_all=at(np.argmax(diff)),maximum_uncontracted_relative=at(np.argmax(diff/(work_full+np.finfo(dtype).tiny))))
    checks=dict(original_substituted_Ldot_equation=backward(B,Ldot,Lx_rhs,abs(Cj).T@abs(full.x.ravel())/n+abs(target_x)),
                all_first_root_tangent_rows=backward(B,Lt,right),all_mixed_root_tangent_rows=backward(B,Lxt,mixed_rhs),
                direct_slope_chain_verification=slope_check,base_second_reconstruction=rel(second0,base),
                saved_root_relative_residual=data['root_relative_residual'])
    return raw,checks

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work',required=True,type=Path)
    p.add_argument('--stages',required=True,type=Path,nargs='+')
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();w=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    nc=w/'native';work_binding=read(w/'binding.json');port=nc/'scripts/950f-tail-stage-port-v3.mjs'
    ns=nc/'repro/source-root';modules=ns/'topics/large-amplitude-twist-flex/scripts'
    mr=nc/'native-manifest.json'
    prefix,separator,_=port.read_text().partition('let last=null,call=0')
    assert separator and 'const dn=createCompactTailDN(' in prefix
    driver=nc/'scripts/q151-export-paid-cut.mjs'
    datajs="""
const {createMomentumPhysicalJetEvaluator}=await import(pathToFileURL(path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs')));
const cell=dn.tail.cells[0],engine=cell.engine,p=cell.profiles.at(-1),rho=2**dn.tail.parameters.a,N=engine.N,m=engine.M;
const table={}; const fr=Array.from({length:m},(_,j)=>cfg.spacing*(j+1));
for(const [name,sn,orig] of [['original_root_cosines',false,true],['original_root_sines',true,true],['original_jet_cosines',false,false],['original_jet_sines',true,false]]){
 table[name]=Array.from({length:N},(_,n)=>{
  const t=2*Math.PI*n/N,a=fr.map(f=>Math.sqrt(2)*(sn?Math.sin:Math.cos)(orig?f*t:f*2*Math.PI*n/N));
  return sn?a:[1,...a];
 });
}
const jetEval=createMomentumPhysicalJetEvaluator(engine,{spacing:cfg.spacing});
for(const job of JSON.parse(fs.readFileSync(process.argv[3],'utf8'))){
 const sol=JSON.parse(fs.readFileSync(job.source,'utf8'));
 if(sol.states.length!==dn.tail.cells.length+1||sol.graph.length!==m*m||sol.states[0].length!==2*m)throw Error('Wrong original cut representation');
 const cutnode=Float64Array.from(sol.states[0]),y=new Float64Array(2*m+2);y.set(cutnode);
 for(let j=0;j<m;j++)y[m+j]*=rho;
 const fn=engine.rhsWithJacobian(y,p,1),root=fn.root,ej=jetEval(y,p,1),g=root.g;
 const jets=dn.cutJets(cutnode),record={modes:m,quadrature:N,spacing:cfg.spacing,mu:engine.mu,orientation:engine.orientation,rho,freq:fr,
  g:Object.fromEntries(['r','w','w2','drdx','dlogwdx','E'].map(key=>[key,g[key]])),root_relative_residual:root.err/root.scale,
  state:Array.from(y),field:Array.from(fn.derivative),fieldJacobian:Array.from(fn.jacobian),graph:sol.graph,B:Array.from(root.e.B),L:Array.from(root.L),Ldot:ej.Ldot,
  angular_L_P_Pt_D_A:root.e.rows.map(v=>[v.L,v.P,v.Pt,v.D,v.A]),jets,...table};
 fs.writeFileSync(job.output,JSON.stringify(record));
}
"""
    driver.write_text(prefix+datajs)
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ns),CLOSING_TAIL_CACHE=str(modules),M3_FULL_GRAPH=str(w/'graph.json'),M3_FULL_GRAPH_SHA256=sha(w/'graph.json'),VISIBLE_FLEX_NATIVE_MANIFEST=str(mr),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=sha(mr),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'))
    for key in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(key,None)
    jobs=[];inputs=[];sources=[]
    for i,stage in enumerate(a.stages):
        stage=stage.resolve();q=stage/'portable-native';ret=read(stage/'independent-cut/return.json')
        saved=stage/'root/verified-state.npz';jets=stage/'jets/jets.json';bs=stage/'independent-cut/boundary.npz';src=stage/'jets/state.json'
        cfg=read(q/'runtime.json');bind=read(q/'binding.json')
        for k in ('h','physical_ri','physical_w','actual_graph','angular_modes','template','graph','annulus_geometry'):
            assert bind[k]==work_binding[k],k
        assert read(q/'ready.json')['cut']==read(w/'ready.json')['cut']
        assert cfg['spacing']==2 and cfg['modes']==32 and cfg['quadrature']==512 and cfg['depth']==8
        assert ret['verified_nonlinear_deep'] and ret['root_blocks']==read(stage/'root/history.json')[-1]['blocks']
        assert ret['saved_root']==sha(saved) and ret['bound_native_J']==sha(jets) and ret['source_input']==sha(src) and ret['boundary_sha256']==sha(bs)
        assert ret['metric']==bind['annulus_geometry'] and ret['field']==bind['annulus_sha256']
        sol=read(src)
        with np.load(saved) as z:
            assert np.array_equal(sol['states'],z['states']) and np.array_equal(np.asarray(sol['graph']).reshape(32,32),z['graph'])
        with np.load(bs) as z:
            assert np.array_equal(z['U'],bind['normalized_U'])
        outj=out/f'original-material-{i}.json'
        jobs.append(dict(source=str(src),output=str(outj)));inputs.append((outj,jets,bs))
        sources.append(dict(RK=cfg['steps'],state=sha(saved),field=ret['field'],real_cut=sha(bs),raw_physical_J=sha(jets),original_data=sha(src),original_return=sha(stage/'independent-cut/return.json'),runtime=sha(q/'runtime.json'),binding=sha(q/'binding.json')))
    jpath=out/'jobs.json';jpath.write_text(json.dumps(jobs)+'\n')
    subprocess.run(['node','--max-old-space-size=400','--max-semi-space-size=4',driver,w/'runtime.json',jpath],env=env,check=True)
    assert np.finfo(np.longdouble).nmant>np.finfo(float).nmant
    matrices=[];fdmat=[];guards=[]
    for i,(fp,jf,bc) in enumerate(inputs):
        d=read(fp);stored=read(jf);m=d['modes'];assert d['jets']==stored['jets'] and d['graph']==stored['J']['graph']
        aa,cc=analytic(d,np.longdouble);ab,cb=analytic(d,np.float64)
        fd=np.array(stored['J']['matrix']).reshape(3*m+2,m)
        with np.load(bc) as q:
            # The emitted normalized slope block uses the original fixed R, not the native radius at a rounded endpoint.
            from q151_annulus import R
            norm=lambda j:R*np.vstack((j[2*m],j[:m]))
            assert np.array_equal(norm(fd),q['J']) and np.array_equal(aa[-m:],np.eye(m))
        def rawblocks(x):
            return {name:matrix_report(x[ind]) for name,ind in [('slope',slice(0,m)),('second',slice(m,2*m)),('mean_slope',slice(2*m,2*m+1)),('mean_second',slice(2*m+1,2*m+2)),('height',slice(2*m+2,3*m+2))]}
        packet=out/f'analytic-cut-{i}.npz';np.savez_compressed(packet,raw_J=np.asarray(aa,float),J=np.asarray(norm(aa),float),source_field=sources[i]['field'],metric=work_binding['annulus_geometry'],root=sources[i]['state'],original_boundary=sources[i]['real_cut'])
        # Preserve diagnostics at all conditioning levels. The explicit eligibility flag
        # prevents an unresolved analytic disagreement from becoming an implicit Schur input.
        passed=(max(cc[k] for k in ('original_substituted_Ldot_equation','all_first_root_tangent_rows','all_mixed_root_tangent_rows',
                                     'direct_slope_chain_verification','base_second_reconstruction'))<1e-8
                and rel(aa,ab)<1e-7 and d['root_relative_residual']<1e-10)
        guards.append(dict(analytic_consistency_passed=passed,stored_original_cut_reproduced=True,raw_data_sha256=sha(fp),matrix=sha(packet),extended_precision_checks=cc,float64_checks=cb,
                           relative_difference_two_precisions=rel(aa,ab),raw_original_FD_difference=rawblocks(aa-fd),normalized_FD_difference=matrix_report(norm(aa)-norm(fd))))
        matrices.append((aa,norm(aa)));fdmat.append((fd,norm(fd)))
    differences=[]
    grouped=[(j,i) for i in range(len(matrices)) for j in range(i)
             if (sources[i]['field']==sources[j]['field'] and not any(sources[k]['field']==sources[i]['field'] for k in range(j+1,i)))
             or (sources[i]['field']!=sources[j]['field'] and sources[i]['RK']==sources[j]['RK'])]
    for j,i in grouped:
        h=matrices[i][1]-matrices[j][1];f=fdmat[i][1]-fdmat[j][1]
        differences.append(dict(pair=[j,i],same_height_field=sources[i]['field']==sources[j]['field'],
            normalized_analytic_change=matrix_report(h),normalized_original_FD_change=matrix_report(f),difference_of_changes=matrix_report(h-f),
            analytic_raw_change=rawblocks(matrices[i][0]-matrices[j][0]),stored_FD_raw_change=rawblocks(fdmat[i][0]-fdmat[j][0])))
    srcs={p.name:sha(p) for p in [port,mr,driver,modules/'f6tail_momentum_physical_jets.mjs',modules/'f6tail_fast_momentum.mjs',modules/'general_root_tail_momentum.mjs',modules/'f6tail_fast_split_flux_engine.mjs']}
    report=dict(metric=work_binding['annulus_geometry'],sources=sources,original_modules=srcs,checks=guards,comparisons=differences,
                analytic_replay='Implicit discrete momentum root differentiated directly and its radial Ldot solve differentiated by a mixed dual number. All 32 paid tangent columns are propagated. Primary native finite-difference cut and Schur data are preserved. Extended-precision algebra takes binary64 original projected root, angular rows, RHS analytic Jacobian and trigonometric tables as input. No interval bound on the continuum derivative.')
    (out/'analytic-comparison.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    for i,v in enumerate(guards):print('IMPLICIT CUT CHECK',i,json.dumps(v),flush=True)
    for row in differences:print('IMPLICIT CUT REFINEMENT',json.dumps(row),flush=True)


if __name__=='__main__':main()

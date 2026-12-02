"""Reconstruct the radial second trace from the physical slopes and projected Darboux rows at a finite rim."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np

def sha(f):
    with f.open('rb') as z:return hashlib.file_digest(z,'sha256').hexdigest()

def read(f):return json.loads(f.read_bytes())

class CosineRim:
    def __init__(self,m,count,R,W):
        if count<=4*m:raise ValueError('Unaliased products and projected triple cosines require more than 4m angular points')
        self.m=m;self.R=R;self.W=W
        freq=2*np.arange(m+1);phi=2*np.pi*np.arange(count)/count
        arg=phi[:,None]*np.arange(m+1)[None,:]
        self.B=np.cos(arg);self.D=-np.sin(arg)*freq;self.D2=-self.B*(freq**2)
        self.P=2*self.B.T/count;self.P[0]/=2
        self.gram0=self.B.T@self.B
    def terms(self,H,p):
        b=self.D@p-self.D@H/self.R
        c=self.D2@H+(self.R/(1+self.W**2))*(self.W+self.B@p)
        return b,c
    def trace(self,H,p,a):
        b,c=self.terms(H,p)
        return c*(self.B@a)-b*b,c
    def projected_second(self,H,p,low):
        b,c=self.terms(H,p)
        if c.min()<=0:raise ValueError('The sampled Galerkin weight is not positive')
        # Right-hand side is the discrete inner product against every degree <=m cosine.
        gram=self.B.T@(c[:,None]*self.B);a=np.linalg.solve(gram,self.B.T@(b*b)+self.gram0@low)
        actual,d=self.trace(H,p,a)
        return a,actual,c,float(np.max(abs(self.P@actual-low)))
    def get_packet(self,data):
        m=self.m
        H=np.r_[0.,data['physical_H']]
        dh=np.zeros((m+1,13+m));dh[1:,13:]=np.eye(m)
        records=[]
        for val,J in [(data['value'],np.c_[data['columns'],data['Jphysical']]),
                       (data['actual_shoulder_values'],np.c_[np.zeros((3*m+2,13)),data['actual_shoulder_jacobian']])]:
            p=np.r_[val[2*m],val[:m]];a=np.r_[val[2*m+1],val[m:2*m]]
            dp=np.vstack((J[2*m],J[:m]));da=np.vstack((J[2*m+1],J[m:2*m]))
            b,c=self.terms(H,p);e=c*(self.B@a)-b*b
            db=self.D@dp-self.D@dh/self.R;dc=self.D2@dh+self.R/(1+self.W**2)*(self.B@dp)
            de=c[:,None]*(self.B@da)+(self.B@a)[:,None]*dc-2*b[:,None]*db
            records.append(dict(p=p,dp=dp,a=a,da=da,e=e,de=de,low=self.P@e,lowJ=self.P@de))
        return H,records
    def response_slope(self,H,p,low):
        # Differentiate G(C) a=P(b^2+e) with fixed physical H and fixed projected defect.
        a,e,c,err=self.projected_second(H,p,low)
        b,_=self.terms(H,p);dc=self.R/(1+self.W**2)*self.B
        needed=2*b[:,None]*self.D-(self.B@a)[:,None]*dc
        gram=self.B.T@(c[:,None]*self.B)
        da=np.linalg.solve(gram,self.B.T@needed)
        return c[:,None]*(self.B@da)-needed
    def paired(self,H,pair,low):
        a0,e0,_c,er0=self.projected_second(H,pair[0],low[0]);a1,e1,c1,er1=self.projected_second(H,pair[1],low[1])
        return float(np.max(abs((e1-e0)/c1))),[a0,a1],max(er0,er1)

def main(paid,root,earned,ratio,older,out):
    rp=paid/'columns/receipt.json';rec=read(rp);pa=paid/'columns/macro-columns.npz';source=paid/'annulus/field-001.npz'
    assert sha(pa)==rec['guard_and_column_packet'] and sha(source)==rec['field']
    with np.load(pa) as z:
        rim=CosineRim(len(z['physical_H']),512,float(z['radius']),float(z['background_slope']))
        H,prior=rim.get_packet(z);origin=np.r_[z['coefficient_origin'],H[1:]]
    J=paid/'columns/all-node-tangents.npz';assert sha(J)==rec['nodal_tangent_file']
    assert sha(older)=='a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f'
    prediction=read(earned/'signed-prediction-comparison.json');assert prediction['historical']==sha(older) and prediction['tangent']==sha(J)
    with np.load(older) as before,np.load(source) as current,np.load(J) as allJ:
        historical=np.r_[before['coefficients']-current['coefficients'],before['Hphysical']-current['Hphysical']]
        E=rim.W*(before['y'][rim.m:,-1]-current['y'][rim.m:,-1]-allJ['y_tangent'][-1,rim.m:]@historical)
    rows=[]
    for tag,idx in [('half',1),('three-quarters',2),('29-of-32',4)]:
        t=read(root/tag/'true-rim.json')['actual'];sh=read(root/tag/'shoulder/dirichlet-001/summary.json')
        cf=earned/'snapshot/annulus'/f'field-{idx:03d}.npz';assert sha(cf)==sh['specification_sha256']==t['field'] and sh['quintic_sha256']==t['physical']
        with np.load(cf) as z:q=np.r_[0.,z['Hphysical']];params=np.r_[z['coefficients'],q[1:]];truep=[z['slope'],np.array(sh['physical_slope'])];truea=[z['second'],np.array(sh['physical_second'])]
        step=params-origin;ps=[side['p']+side['dp']@step for side in prior];aa=[side['a']+side['da']@step for side in prior]
        lowrate=[side['low']+side['lowJ']@step for side in prior]
        actual=[rim.trace(q,p,a)[0] for p,a in zip(truep,truea,strict=True)];low0,low1=[rim.P@x for x in actual]
        zero=np.zeros_like(low0);residual=(actual[1]-actual[0])/rim.terms(q,truep[1])[1]
        exact=read(ratio/(tag+'.json'))['ratio']['outward']
        trials={}
        fit=next(r for r in prediction['points'] if r['field_sha']==sha(cf))
        for ptype,pair in [('signed_45_slope',ps),('observed_slope',truep),('observed_annulus',[truep[0],ps[1]]),('observed_shoulder',[ps[0],truep[1]])]:
            for etype,lows in [('zero_low',[zero,zero]),('old_shoulder_low',[zero,prior[1]['low']]),('linear_shoulder_low',[zero,lowrate[1]]),('observed_low',[low0,low1])]:
                I,radii,eps=rim.paired(q,pair,lows)
                trials[ptype+'_'+etype]=dict(I=I,a_max_errors=[float(np.max(abs(u-v))) for u,v in zip(truea,radii)],projected_row_error=eps)
        estimated=[]
        for amp in np.arange(.75,2.625,.125):
            corrected=[ps[0]+fit['lambda_']*amp*E,ps[1]]
            I,_,_err=rim.paired(q,corrected,[zero,lowrate[1]])
            estimated.append([float(amp),I])
        crim=rim.terms(q,ps[1])[1]
        _,c=rim.trace(q,ps[1],aa[1]);idxmax=int(np.argmax(abs(residual)))
        annj=rim.response_slope(q,ps[0],zero);shj=rim.response_slope(q,ps[1],lowrate[1])
        ee0=rim.projected_second(q,ps[0],zero)[1];ee1=rim.projected_second(q,ps[1],lowrate[1])[1]
        at_ann=-annj[idxmax]/c[idxmax];at_sh=shj[idxmax]/c[idxmax]-(ee1[idxmax]-ee0[idxmax])*rim.R/(1+rim.W**2)*rim.B[idxmax]/c[idxmax]**2
        daS=truep[0]-ps[0];dsS=truep[1]-ps[1];afit=fit['lambda_']
        impact=at_ann*daS;cash=at_sh*dsS
        jdx=np.argsort(-np.abs(impact))[:6]
        endpoint=dict(angle_index=idxmax,angle_over_pi=idxmax/512,actual_visit=float(residual[idxmax]),true_minus_affine_annulus_projection_onto_historical=float((daS@E)/(E@E)/afit),height_error_at_peak=float(impact.sum()),shoulder_error_at_peak=float(cash.sum()),historical_error_at_peak=float(afit*at_ann@E),annulus_first_order_harmonics_at_peak=[[int(2*j),float(impact[j])] for j in jdx])
        r=dict(case=tag,field=sha(cf),physical=sh['quintic_sha256'],ratio_receipt=sha(ratio/(tag+'.json')),exact_ratio=exact,sampled_actual=float(max(abs(residual))),
            actual_projected_coeff_max=list(map(float,[max(abs(low0)),max(abs(low1))])),
            slope_lin_errors=[float(max(abs(rim.B@(p-v)))) for p,v in zip(ps,truep)],
            affine_ratio=float(max(abs((rim.trace(q,ps[1],aa[1])[0]-rim.trace(q,ps[0],aa[0])[0])/crim))),
            linearized_ratio=float(max(abs((prior[1]['e']-prior[0]['e']+(prior[1]['de']-prior[0]['de'])@step)/crim))),trials=trials,endpoint_attribution=endpoint,original_residual_fit=fit['lambda_'],historical_amplitudes=estimated)
        rows.append(r);print(tag,exact[0],r['affine_ratio'],r['linearized_ratio'],trials['signed_45_slope_linear_shoulder_low']['I'],trials['observed_slope_linear_shoulder_low']['I'],flush=True)
    result=dict(source=sha(Path(__file__)),packet=sha(pa),parent=sha(source),columns=sha(rp),angles=512,rows=rows,
        scope='Binary64 degree-32 weighted Galerkin predictions at the finite physical rim. The exact-ratio benchmark comes from separate signed, nonlinear annulus/shoulder returns and rational whole-circle certificates. Replacing the shoulder projected defect by a first derivative is a design approximation.')
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('paid','actual','earned','ratios','older','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();main(a.paid,a.actual,a.earned,a.ratios,a.older,a.out)

"""Signed-mean field derivatives for the two compact R528 trial columns."""
import argparse
import json
from pathlib import Path
import numpy as np
from broad_phase_mean import H,A,L,E,CSTAR,estimate_metric,scalar_fields
from r508_material_scalar import Ball,Scalar,AngleField,digest

def b_field_entries(AF,i,row,ab):
    (v,a,aa),(p,pa,_),(pp,_,_)=scalar_fields(AF,i,ab)
    u,k,kp,w=estimate_metric(row,ab)
    w2=w*w;W=2*v-(p*p+a*a)/w2;r=W.sqrt()
    C=(aa+u*p)/w2-1;S=(pp-u*p)/w2-1;M=(pa-u*a)/w2
    det=S*C-M*M
    Q=-w*C/r
    G=-u+2*p*det/(W*C)
    HH=-2*(p*M+a*C)/W
    q=-k;qr=q.sqrt();B=-kp/(2*q)+G
    def directional(v0,a0,aa0,p0,pa0,pp0):
        dW=2*v0-2*(p*p0+a*a0)/w2
        dC=(aa0+u*p0)/w2;dS=(pp0-u*p0)/w2
        dM=(pa0-u*a0)/w2
        dDet=dS*C+S*dC-2*M*dM
        dQ=Q*(dC/C-dW/(2*W))
        dG=2*(p0*det+p*dDet)/(W*C)-(G+u)*(dW/W+dC/C)
        dHH=-2*(p0*M+p*dM+a0*C+a*dC)/W-HH*dW/W
        dWV=k*dW/(2*w2*W*r)+3*dDet/(W*r)-4.5*det*dW/(W*W*r)
        return (dQ*B*B+2*Q*B*dG)/(8*qr)-w*w2*dWV/(2*qr)-qr*(2*HH*dHH-HH*HH*dQ/Q)/(8*Q)
    return [directional(*v) for v in np.eye(6)]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('physical',type=Path);p.add_argument('optical',type=Path)
    p.add_argument('broadReceipt',type=Path);p.add_argument('--angles',type=int,default=512)
    arg=p.parse_args()
    if digest(arg.optical/'metric.ndjson')!='ae8823bc76ff19d9a6b483fbdc94400c6a004cf5779ce0cf24422e81c9635ab2':raise ValueError('unexpected metric stream')
    if digest(arg.optical/'roots.json')!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':raise ValueError('unexpected roots')
    ref=json.loads(arg.broadReceipt.read_text())
    if ref['run']!=47726634374:raise ValueError('unexpected broad-column data')
    Z=Scalar(arg.physical/'meta.json',arg.physical/'jets.bin');AF=AngleField(Z,arg.angles,arcs=True)
    rt=Ball.endpoints(*json.loads((arg.optical/'roots.json').read_text())[1]['root'])
    left=rt.c-H*(A+4*L+E)-2e-14;right=rt.c-H*A+2e-14
    Aco=[];values=[]
    for r in ref['selected']:
        c=abs(np.array(r['heldCoefficients']))+1.e-12
        n=3*np.arange(len(c));Aco.append([Ball(float(np.sum(c*n**j)),1.e-10) for j in range(3)])
        values.append(Ball(0.))
    ts=[left,right];t=H*A
    while rt.c-t>left:
        ts.append(rt.c-t);t*=1.025
    count=0;end=left
    for line in (arg.optical/'metric.ndjson').open():
        row=json.loads(line);l=max(left,row['l']);r=min(right,row['r'])
        if l>=r:continue
        if end!=l:raise ArithmeticError('uncovered interval')
        end=r
        cuts=sorted(set([l,r]+[t for t in ts if l<t<r]+[t for t in Z.times if l<t<r]))
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            ab=Ball.endpoints(lo,hi);ii=int(np.searchsorted(Z.times,(lo+hi)/2)-1)
            if not Z.times[ii]<=lo<=hi<=Z.times[ii+1]:raise ArithmeticError('wrong panel')
            fromStart=max(0.,float((rt-ab-H*A).mag()))
            dd=(1+1.e-14)*min(fromStart**2/2,H**2*L**2)
            dp=(1+1.e-14)*min(fromStart,H*L)
            P=b_field_entries(AF,ii,row,ab)
            # Mean absolute coefficients with the exact material weight.
            means=[Ball(float((Ball(z.mag())/AF.jac).sum().mag())/AF.N,1.e-14) for z in P]
            for j,(c0,c1,c2) in enumerate(Aco):
                mag=dd*(means[0]*c0+means[1]*c1+means[2]*c2)+dp*(means[3]*c0+means[4]*c1)+means[5]*c0
                values[j]=values[j]+mag*(Ball(hi)-Ball(lo))
            count+=1
    if end!=right:raise ArithmeticError('incomplete interval')
    print(json.dumps({'state':ref['state'],'sourceRun':ref['run'],'materialCells':count,'angleCells':arg.angles,'absScalarShift':CSTAR,'absoluteMeanVariationOfCompactFieldTrial':{str(r['m']):float(np.nextafter((v/(3*Ball.endpoints(3.141592653589792,3.141592653589795))).mag(),np.inf)) for r,v in zip(ref['selected'],values)}},indent=2))
if __name__=='__main__':main()

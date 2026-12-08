"""New relative root densities at the actual R590 P46 root; no full-domain replay."""
import sys,json,math
from pathlib import Path
from types import ModuleType
import numpy as np
notes=Path(__file__).resolve().parent
src=notes/'2026-12-07-e68bc6c3-R592-forty-seven-complex-domain.py'
s=src.read_text();mark='        out.append((h-l,dn,up,jq,Q,float(min(cm)),float(min(Wmin))))'
if mark not in s:raise ValueError('angular enclosure changed')
s=s.replace(mark,'''        oldpa=an(p0,2);oldv,oldA,_=an(f0,2)
        oldp=oldpa[0];oldq=an(t0,0)[0]; wlo=row['w'][0]*(1-1e-10)
        um=float(u0.mag()); Ctau=(mag(oldpa[2])+float(k0.mag())*mag(oldp)+um*mag(oldq))/wlo**2+2*um*(B0+1)
        Wtau=2*mag(oldp)+2*(mag(oldp)*mag(oldq)+mag(oldA)*mag(oldpa[1])+um*(mag(oldp)**2+mag(oldA)**2))/wlo**2
        # At both endpoints the moderate shells and their derivatives vanish.
        # q3 or q7 at either comparison endpoint may be included independently.
        gz=math.exp(46*2.57*r)*(1+2e-13);ge=math.exp(3*2.57*r)*(1+2e-13)
        dv=3.673e-10*gz+(2*2.851e-12+8.960e-11)*ge
        dp=1.724*pbound*gz+2*3.541e-11*ge; da=1.724*abound*gz+18*2.851e-12*ge
        dAA=(1.724**2*cBound+.40*1.724*pbound)*gz+2*3.08e-9*ge
        drad=1.2351*1.869e-12+um*deltaT+2e-15
        dU=1.869e-12*max(map(abs,row['c']))
        dB=(dAA+dU*(mag(oldp)+dp)+um*dp)/wlo**2+2.01*drad*(B0+1)+Ctau*deltaT
        dW=2*dv+(2*mag(oldp)*dp+dp**2+2*mag(oldA)*da+da**2)/wlo**2+2.01*drad*(mag(oldp)**2+mag(oldA)**2)/wlo**2+Wtau*deltaT
        clipC=np.maximum(-(b0.r.c+b0.r.r),cm-db)-3.09e-9*ge;clipW=np.maximum(wold.r.c-wold.r.r,Wmin-dw)-1.0e-9*ge
        rb=float(np.max(dB/clipC))*(1+1e-12);rw=float(np.max(dW/clipW))*(1+1e-12);eps=((1+drad)*(1+rb)/math.sqrt(1-rw)-1)*(1+1e-10)+2e-14
        inv=float(np.max(1/cm))/wlo**2;drift=float(np.max((mag(m0)+dm)/cm))
        physicalInv=float(np.max(np.sqrt(mag(W))/(wlo*cm)))
        edge=(row['w'][1]*abound*gz+18*2.851e-12*ge)*inv+deltaT*drift
        relative.append([eps,2*eps/(1-eps),Q,float(max(mag(jac)*np.sqrt(mag(W))/(wlo*cm))),edge,inv,drift,physicalInv])
'''+mark)
n=ModuleType('currentRoot');n.__file__=str(src);exec(compile(s,str(src),'exec'),n.__dict__)
if __name__=='__main__':
    p=Path(sys.argv[1]);rows=json.loads((p/'metric.json').read_text())
    Z=n.md.Scalar(p/'meta.json',p/'jets.bin')
    for side,(root,dt,pb,ab,cb) in enumerate(((4.671418214845624,2.1e-13,1.214e-8,2.151e-9,2.128e-7),(6.230920331077978,3.8e-12,6.411e-9,1.368e-9,8.733e-8))):
        picked=[q for q in rows if q['r']>=root-dt and q['l']<=root+dt]
        # one() also computes a full-return north index; this helper only uses the local cells.
        local=s.replace("qN=max(z[4] for z,t in zip(out,rows) if t['r']>=6.230920331077978-4.52e-10)","qN=max(z[4] for z in out)")
        exec(compile(local,str(src),'exec'),n.__dict__);n.pbound=pb;n.abound=ab;n.cBound=cb;n.deltaT=dt
        for r in (.030,):
            n.relative=[];n.one(Z,picked,r,2048)
            v=(np.max(n.relative,axis=0)*(1+2e-12)+1e-14).tolist()
            print('R592_CURRENT_ROOT_DENSITY_RATIO '+json.dumps(dict(side=side,materialStrip=r,cells=len(picked),qRelative=v[0],normalizedRatio=v[1],Qsup=v[2],JoverQ=v[3],edgeVelocity=v[4],inverseCoefficient=v[5],driftCoefficient=v[6],physicalInverseDensity=v[7])),flush=True)

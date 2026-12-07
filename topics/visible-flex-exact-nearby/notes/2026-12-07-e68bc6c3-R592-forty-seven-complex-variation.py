"""Enclose the complex variational numerator on the true nonlinear solution path."""
import sys,json,math
from pathlib import Path
from types import ModuleType
import numpy as np
notes=Path(__file__).resolve().parent
src=notes/'2026-12-07-e68bc6c3-R592-forty-seven-complex-domain.py'
s=src.read_text().replace('if r>.12:','if r>.22:')
where='        out.append((h-l,dn,up,jq,Q,float(min(cm)),float(min(Wmin))))'
if where not in s:raise ValueError('reference ray domain source changed')
s=s.replace(where,'''        m=(pa-C(u)*a)*iw
        zm=math.sqrt(max(0.,-row['k'][0]+dk))*(1+2e-14)+1e-14
        wlo=row['w'][0]*(1-4e-10);whi=row['w'][1]*(1+4e-10)
        iwabs=1/(Wmin*(1-1e-13));sW=np.sqrt(iwabs)*(1+1e-13)
        iQ=np.sqrt(mag(W))/(wlo*cm)*(1+1e-13)
        mc=mag(m)/cm;xc=mag(s)/cm;c=mc+zm*iQ;pmax=mag(p);amax=mag(a)
        uu=float(u.mag());Bz=zm*iwabs
        Bp=uu*c*sW/wlo+zm*pmax*iwabs/wlo**2
        Ba=uu*xc*sW/wlo+zm*c*pmax*iwabs/wlo**2
        Habs=uu*xc+pmax*FF/(cm*Wmin)
        geom=(2*1.2351*(zm*mag(v)*iwabs+c*whi*sW)+max(map(abs,row['c']))*(c*pmax+amax)*sW/wlo)
        actgrad=(c*pmax+amax)*sW/wlo;actconf=2*(zm*mag(v)*iwabs+c*whi*sW)
        # Save small scalar envelopes per latitude in the ephemeral runner.
        # The input norm has material angle normalized by 2pi.
        val=lambda z:float(np.max(z))*(1+2e-11)+1.e-12
        esc=math.exp(46*2.57*r)
        vari.append([val((93*Bz**2+93*Bp**2+92*Ba**2)*esc**2),val(geom),
              val(Bz),val(Bp),val(Ba),val(actgrad),val(actconf),val(iQ),val(Habs),
              val(1/(wlo*wlo*cm)),val(mc),val(zm),val(max(map(abs,row['dc'])))])
'''+where)
n=ModuleType('actualComplex');n.__file__=str(src);exec(compile(s,str(src),'exec'),n.__dict__)
if __name__=='__main__':
    p=Path(sys.argv[1]);rows=json.loads((p/'metric.json').read_text())
    Z=n.md.Scalar(p/'meta.json',p/'jets.bin')
    for r in map(float,sys.argv[2:]):
        n.vari=[];domain=n.one(Z,rows,r,512,p);V=np.array(n.vari);T=np.load(p/('tube-'+str(r)+'.npy'))
        np.save(p/('variation-'+str(r)+'.npy'),V)
        if V.shape!=(len(rows),13):raise ValueError('incomplete variation')
        nr=[i for i,x in enumerate(rows) if x['r']>=6.230920331077978-4.52e-10]
        sh=[i for i,x in enumerate(rows) if x['r']>=6.230920331077978-.016000001]
        sup=lambda a:float(np.max(a))*(1+1e-10)+1e-13
        dt=T[:,0]*(1+1e-13)+1e-14;Qmin=1/sup(V[nr,7]);ip=math.exp(domain['positiveH']);imu=math.exp(domain['negativeH']+domain['positiveH'])
        sig=math.sqrt(dt@V[:,0])*ip
        geo=(dt@V[:,1]+45.458)*ip
        # 2.57*r bounds physical |Im x|. Pulse |d|<=.00342², |d'|<.00342.
        e=math.exp(3*2.57*r);d=.00342**2;dp=.00342
        regular=float(dt[sh]@(e*((V[sh,2]*d+V[sh,3]*dp)*2.319475+V[sh,4]*d*.788364)+V[sh,5]*dp+V[sh,6]*d))
        Ls=float(dt[sh]@V[sh,8]);pulse=.0071+.26*math.expm1(Ls)+ip*regular
        z=(2.85e-12+8.960e-11);z0=ip*e*float(dt@(z*V[:,2]+3.54e-11*V[:,3]+9*2.85e-12*V[:,4]))
        body=(math.hypot(sig,geo/16)*2.989e-11+2.307967047e-7*pulse+z0)*(1+1e-10)
        jac=domain['northQ']*imu/Qmin
        input_radius=.0072
        launch=1.16*input_radius
        material=launch*domain['twoJac']
        output=launch*jac
        if material>=r or output>=.05:
            raise ValueError('the complete trajectory escaped the priced strip')
        endpoint_inv=sup(V[nr,9]); endpoint_drift=sup(V[nr,10])
        move=3.8e-12
        edge=(1.724*1.368e-9*math.exp(46*output)+9*2.85e-12*math.exp(3*output))*endpoint_inv+move*endpoint_drift
        physical=3*((1+imu)*body/Qmin+(1+jac)*edge)*(1+2e-9)+1e-13
        print('R592_P46_COMPLEX_FOOT_VARIATION '+json.dumps({**domain,'northLower':Qmin,'edgeFlowPhysical':edge,'twoPhysicalJac':jac,'scalar':sig,'metric':geo,'nearH':Ls,'pulse':pulse,'fullVariation3theta':physical,'body':body,'inputRadius':input_radius,'materialTrajectory':material,'physicalOutput':output,'northInverseCoefficient':endpoint_inv,'northDriftCoefficient':endpoint_drift,'constantVolume':z0}),flush=True)

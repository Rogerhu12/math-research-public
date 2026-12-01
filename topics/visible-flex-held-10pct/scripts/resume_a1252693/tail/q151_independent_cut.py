"""Verify selected full-node tangent columns from the angular connection identity, in arbitrary precision."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from q151_analytic_cut import analytic,read,sha


def original_scalar(P,H,L,W,E,p,h,l,px,hx,pxt,hxt,wx):
    """t is a material-height direction and x a radial derivative with the implicit L_x held fixed at zero."""
    K=L-H;y=1+K;Kt=l-h;Kx=-hx;Kxt=-hxt
    S=1-W*P*P;St=-2*W*P*p
    Sx=-wx*P*P-2*W*P*px
    Stx=-2*(wx*P*p+W*(px*p+P*pxt))
    v=y*H;vt=Kt*H+y*h;vx=Kx*H+y*hx
    vtx=Kxt*H+Kt*hx+Kx*h+y*hxt
    Z=v/S;Zt=vt/S-v*St/S**2;Zx=vx/S-v*Sx/S**2
    Ztx=vtx/S-(vt*Sx+vx*St+v*Stx)/S**2+2*v*St*Sx/S**3
    T=2*K+K*K+E*P*P;Tt=2*y*Kt+2*E*P*p
    Tx=2*y*Kx+wx*P*P+2*E*P*px
    Ttx=2*Kt*Kx+2*y*Kxt+2*wx*P*p+2*E*(px*p+P*pxt)
    s=mp.sqrt(1-W*T);wd=wx*T+W*Tx
    ft=Zt/s+(1+W*Z)*Tt/(2*s**3)
    ftx=(Ztx/s+Zt*wd/(2*s**3)+(wx*Z+W*Zx)*Tt/(2*s**3)
         +(1+W*Z)*Ttx/(2*s**3)+3*(1+W*Z)*Tt*wd/(4*s**5))
    return ft,ftx,Tt


def mfloat(x):return mp.mpf(float(x))


def v(data):return mp.matrix([mfloat(x) for x in data])


def mat(data):return mp.matrix([[mfloat(x) for x in row] for row in data])


def peak(arr):
    v0=max((abs(a),i,a) for i,a in enumerate(arr))
    return dict(abs=mp.nstr(v0[0],26),row=int(v0[1]),signed=mp.nstr(v0[2],26))


def verify(data,columns):
    m=data['modes'];n=data['quadrature'];j=m+1;g=data['g']
    r,w,W,E,dr,k=(mfloat(g[t]) for t in ['r','w','w2','E','drdx','dlogwdx'])
    s=dr/r;sq=mp.sqrt(2);wx=2*W*k;rho=mfloat(data['rho'])
    C=mat(data['original_root_cosines']);S=mat(data['original_root_sines'])
    Gc=mat(data['original_jet_cosines']);Gs=mat(data['original_jet_sines'])
    F=mat(np.asarray(data['fieldJacobian']).reshape(2*m+2,2*m))
    B=mat(np.asarray(data['B']).reshape(j,j));G=mat(np.asarray(data['graph']).reshape(m,m))
    Ldot=v(data['Ldot']);L=v(data['L']);f=v(data['field']);qy=v(data['state']);freq=v(data['freq'])
    P=[];H=[];LV=[];D=[];A=[]
    for l0,p0,h0,d0,a0 in data['angular_L_P_Pt_D_A']:
        LV.append(mfloat(l0));P.append(mfloat(p0));H.append(mfloat(h0));D.append(mfloat(d0));A.append(mfloat(a0))
    pf=[-freq[i]*r**3/(sq*w) for i in range(m)]
    pxm=v([0]*m)
    for i in range(m):pxm[i]=pf[i]*(f[i]+(3*s-k)*qy[i])
    px=Gs*pxm;hx=Gc[:,1:]*mp.matrix([freq[i]*pxm[i] for i in range(m)])
    fac=mfloat(data['orientation'])*mp.sqrt(12)*mfloat(data['mu'])/(sq*r**4*W)
    Ldot_angular=C*Ldot;results={}
    for col in columns:
        delta=mp.matrix(2*m,1);delta[col]=1
        for i in range(m):delta[m+i]=rho*G[i,col]
        df=F*delta;p=S[:,col]*pf[col];h=C[:,col+1]*(freq[col]*pf[col])
        pxtm=mp.matrix([pf[i]*(df[i]+(3*s-k)*delta[i]) for i in range(m)])
        pxt=Gs*pxtm;hxt=Gc[:,1:]*mp.matrix([freq[i]*pxtm[i] for i in range(m)])
        ft=[original_scalar(P[a],H[a],LV[a],W,E,p[a],h[a],0,px[a],hx[a],pxt[a],hxt[a],wx)[0] for a in range(n)]
        target=mp.matrix([0]+[fac*delta[m+i] for i in range(m)])
        Lt=mp.lu_solve(B,target-C.T*mp.matrix(ft)/n);la=C*Lt
        mixed=[];bterm=[]
        for a in range(n):
            _,vtx,Tt=original_scalar(P[a],H[a],LV[a],W,E,p[a],h[a],la[a],px[a],hx[a],pxt[a],hxt[a],wx)
            mixed.append(vtx)
            # Differentiate A / D^(3/2) directly at the stored root geometry.
            bt=(la[a]+W*h[a])/D[a]**mp.mpf('1.5')+mp.mpf('1.5')*A[a]*W*Tt/D[a]**mp.mpf('2.5')
            bterm.append(bt*Ldot_angular[a])
        tgtx=mp.matrix([0]+[fac*(df[m+i]-(4*s+2*k)*delta[m+i]) for i in range(m)])
        Lxt=mp.lu_solve(B,tgtx-Gc.T*mp.matrix(mixed)/n-C.T*mp.matrix(bterm)/n)
        units=r**4
        slope=[(freq[i]**2*r**3*delta[i]+sq*w*Lt[i+1])/units for i in range(m)]
        second=[(freq[i]**2*r**3*(df[i]+3*s*delta[i])+sq*w*(Lxt[i+1]+k*Lt[i+1]))/(dr*units) for i in range(m)]
        jcol=slope+second+[w*Lt[0]/units,w*(Lxt[0]+k*Lt[0])/(dr*units)]+[mp.mpf(i==col) for i in range(m)]
        direct=[(r**4/dr*df[i]+4*r**3*delta[i])/units for i in range(m)]
        work=[(abs(freq[i]**2*r**3*delta[i])+sq*w*abs(Lt[i+1])+4*r**3*abs(delta[i])
               +abs(r**4/dr)*mp.fsum(abs(F[i,k0]*delta[k0]) for k0 in range(2*m)))/units for i in range(m)]
        results[col]=(jcol,[slope[i]-direct[i] for i in range(m)],work)
    return results


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--pack',required=True,type=Path)
    p.add_argument('--frequencies',nargs='+',type=int,default=[2,36,64]);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--all',action='store_true',help='Check every stored directional column')
    p.add_argument('--case',type=int,choices=range(4),help='Evaluate one of the four authenticated cases')
    a=p.parse_args();pack=a.pack.resolve();report=read(pack/'analytic-comparison.json');rows=[]
    mp.mp.dps=95
    for i,base in enumerate(report['checks']):
        if a.case is not None and i!=a.case:continue
        material=pack/f'original-material-{i}.json';matrix=pack/f'analytic-cut-{i}.npz'
        assert sha(material)==base['raw_data_sha256'] and sha(matrix)==base['matrix']
        data=read(material);m=data['modes'];freq=data['freq'];cols=list(range(m)) if a.all else [freq.index(z) for z in a.frequencies]
        trace={};rebuilt,checks=analytic(data,np.longdouble,trace)
        with np.load(matrix) as old:assert np.array_equal(np.asarray(rebuilt,float),old['raw_J'])
        assert checks==base['extended_precision_checks'] and float(trace['maximum_prior_relative']['prior_relative'])==checks['direct_slope_chain_verification']
        print('ACTUAL UNCHANGED ORIGINAL SLOPE CHAIN',i,json.dumps(trace),flush=True)
        a.out.with_suffix('.trace.json').write_text(json.dumps(dict(case=i,source=sha(material),unchanged=checks,locations=trace),indent=2)+'\n')
        result=verify(data,cols);case={}
        with np.load(matrix) as reference:
            for col,(z,chain,work) in result.items():
                original=reference['raw_J'][:,col]
                dif=[x-mfloat(orig) for x,orig in zip(z,original,strict=True)]
                scaled=[abs(d)/(1+abs(x)+abs(mfloat(b))) for d,x,b in zip(dif,z,original,strict=True)]
                R=mfloat(.295)
                # Absolute error in the actual normalized slope response and a backward
                # tolerance relative to the full uncontracted work of the independent ODE.
                ratios=[R*abs(d)/(mp.mpf('1e-10')+mp.mpf('1e-11')*R*a) for d,a in zip(chain,work)]
                local=max(range(m),key=lambda j: abs(chain[j])/(work[j]+mp.mpf('1e-200')))
                case[str(freq[col])]=dict(raw_abs=peak(dif),rowwise_scaled=peak(scaled),slope_abs=peak(dif[:m]),
                    normalized_slope_chain_abs=peak([R*x for x in chain]),chain_abs_plus_work_threshold_fraction=peak(ratios),
                    worst_work_backward=dict(row=local,absolute=mp.nstr(R*abs(chain[local]),26),
                                             work=mp.nstr(R*work[local],26),relative=mp.nstr(abs(chain[local])/(work[local]+mp.mpf('1e-200')),26)),
                                         second_abs=peak(dif[m:2*m]),mean_slope_abs=mp.nstr(abs(dif[2*m]),26),
                                         mean_second_abs=mp.nstr(abs(dif[2*m+1]),26),values=[mp.nstr(x,52) for x in z])
        rows.append(dict(case=i,original_unaltered_slope_audit=trace,source=report['sources'][i],actual_material=sha(material),analytic_matrix=sha(matrix),columns=case))
        print('INDEPENDENT IMPLICIT COLUMNS',i,{n:max(float(col[n]['abs']) for col in case.values()) for n in ['raw_abs','rowwise_scaled','normalized_slope_chain_abs','chain_abs_plus_work_threshold_fraction']},flush=True)
    a.out.write_text(json.dumps(dict(decimal_precision=mp.mp.dps,source=sha(pack/'analytic-comparison.json'),frequencies=freq if a.all else a.frequencies,
        all_columns=bool(a.all),cases=rows,scope='Independent elementary derivatives of the angular connection, integrating all stored quadrature directions in 95-digit arithmetic. Bounds on differences from stored matrices are numerical comparisons, and the original sampled roots and tabulated analytic RHS derivative reserve their saved binary64 accuracy.'),indent=2)+'\n')


if __name__=='__main__':main()

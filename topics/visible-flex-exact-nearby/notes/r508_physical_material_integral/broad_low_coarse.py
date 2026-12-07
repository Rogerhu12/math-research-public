"""A scalar-free outer estimate for the projected field forcing on the signed grid."""
import argparse,json,math
from pathlib import Path
from broad_amplitude_chart import Ball,lo,hi
p=argparse.ArgumentParser();p.add_argument('grid',type=Path);a=p.parse_args()
vals=[[Ball(0.) for j in range(5)] for m in [3,7]]
for line in a.grid.open():
 r=json.loads(line);q=-r['k'][1];qh=-r['k'][0];j=max(abs(i) for i in r['kp'])
 w=r['w'][1];wl=r['w'][0];u=max(abs(i) for i in r['u']);t=(r['r']+r['l'])/2
 if q<=0 or wl<=.998 or w>=1.723:raise ArithmeticError('negative band geometry')
 c0,c1,c2=[max(abs(i) for i in pair) for pair in r['eta']]
 W=.631;Wmax=7.01;rt=math.sqrt(W);cm=.388;C=7.55;S=8.16;M=1.15;P=1.512*w;A=.513*w;Q=w*C/rt;Qlo=wl*cm/math.sqrt(Wmax)
 g=u+2*P*(qh/wl**2+2.34e-9/W)/cm
 ell=2*(P*M+A*C)/W;detWC=qh/wl**2+2.34e-9/W;den=detWC*Wmax
 B=j/(2*q)+g
 # Material-angle Cauchy from the actual complex physical strip |Im theta|<.017/3.
 mt=1.15/.0056+u*(S+C)+qh*P/wl**2
 st=8.16/.0056+2*u*M+qh*A/wl**2
 wt=2*(P*S+A*M)
 Dmin=cm/Wmax**1.5
 Dp=(mt+1.5*C*wt/W)/(W*rt);Sp=(st+1.5*M*wt/W)/(W*rt)
 sg=M/(W*rt);gc=(S+2.34e-9/cm)/(W*rt);vv=(2*qh+3*w*w*2.34e-9/W)/(W*rt)
 F=2.34e-9;f2=1/rt;f1=(P*(S+C)+2*A*M+F*P/cm)/(W*rt)
 v=(Wmax+1.512**2+.513**2)/2
 f0=(4*w*w*F+2*w*w*(S+C)+4*qh*v+w*w*F*(2+3*(1.512**2+.513**2)/W+2*(1+1/cm)))/(W*rt)
 eta=f2*c1+f1*c0+f0*1.235
 kw=w*w*math.sqrt(Wmax)/(2*.587**2)
 left=6.230920331077978-(1/256)*(1/256+4*(7/32)+1/1024)-1e-14
 right=6.230920331077978-(1/256)**2+1e-14
 wide=(f2+f1*(1/256)*(7/32)+f0*((1/256)*(7/32))**2) if r['r']>left and r['l']<right else 0
 def field(z,za,zaa,zp,zpa,zpp):
    dw=2*z+2*(P*zp+A*za)/wl**2
    dc=(zaa+u*zp)/wl**2;ds=(zpp+u*zp)/wl**2;dm=(zpa+u*za)/wl**2
    dd=ds*C+S*dc+2*M*dm
    dQ=w*dc/rt+Q*dw/(2*W);dG=2*(zp*detWC/cm+P*(ds+S*dc/cm+2*M*dm/cm)/W)+(g+u)*(dw/W+dc/cm)
    dh=2*(zp*M+P*dm+za*C+A*dc)/W+ell*dw/W
    dwv=qh*dw/(2*wl**2*W*rt)+3*dd/(W*rt)+4.5*detWC*dw/(W*rt)
    return (dQ*B*B+2*Q*B*dG)/(8*math.sqrt(q))+w**3*dwv/(2*math.sqrt(q))+math.sqrt(qh)*(2*ell*dh+ell*ell*dQ/Qlo)/(8*Qlo)
 weights=[field(*[int(i==j) for i in range(6)]) for j in range(6)]
 for idx,m in enumerate((3,7)):
    n=3*m;t0=(n*Sp+n*n*gc+vv)/Dmin;t1=(Dp+2*n*sg)/Dmin
    fz=weights[0]+n*weights[1]+n*n*weights[2]+weights[5]*t0
    fp=weights[3]+n*weights[4]+weights[5]*t1
    wf=weights[5]/Dmin
    for k,x in enumerate([1.415*fz,fp**2,wf*wide,wf*eta,wf*kw]):
        vals[idx][k]=vals[idx][k]+Ball(x*(1+3e-12))*(Ball(r['r'])-Ball(r['l']))
rows=[]
for idx,(e,s,nv,en) in enumerate([(.000781874,1.538362e-7,4690.576,1.331520e-19),(.000615376,1.795445e-7,3091.614,8.77621e-20)]):
 v=[hi(x) for x in vals[idx]];coeff=v[0]+math.sqrt(v[1])
 diffuse=(coeff+v[3]/16+v[4])/9.42477796076937
 rows.append({'m':(3,7)[idx],'coeff':coeff,'nonnegativeContributions':v,'wideFieldBulkUpper':((coeff*e+(v[3]/16+v[4])*s*nv+v[2])/9.42477796076937)*(1+2e-12),'thinFieldBulkUpper':diffuse*en*(1+2e-12)})
print(json.dumps({'borders':rows},indent=2))

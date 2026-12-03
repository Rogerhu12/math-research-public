/* Analytic derivative of the original closed-phase Cartesian chartPoints program.
   The finite radial quadrature and angular primitive are differentiated literally.
   This module supplies sampled positions, not a continuous enclosure. */
"use strict";
const kernel=require("./raw100_inward_height.cjs");
function chartTangent(w,raw,geo,direction,options={}){
 const {angles=1024,indices=Array.from({length:angles},(_,i)=>i),splits=2,history=false}=options;
 if(angles<512||!Number.isInteger(Math.log2(angles))||!Number.isInteger(splits)||splits<1||indices.some(i=>!Number.isInteger(i)||i<0||i>=angles))throw Error("Sampling request");
 const {hex}=kernel,lat=kernel.lattice(angles),rat=w.radial,r=rat.map(x=>x[0]/x[1]),M=w.jets[0][0].length-1;
 if(direction.jets.length!==w.jets.length||direction.jets.some(n=>n.length!==3||n.some(a=>a.length!==M+1)))throw Error("Different Cartesian tangent field");
 const R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex);
 function polynomials(jets){const polys=[];for(let i=0;i+1<r.length;i++){const h=r[i+1]-r[i],left=jets[i],right=jets[i+1],cc=[];
  for(let k=0;k<=M;k++){const a=left[0][k],b=h*left[1][k],c=h*h*left[2][k]/2,D=(right[0][k]-a)-b-c,V=h*right[1][k]-b-2*c,A=h*h*right[2][k]-2*c;
   cc.push([a,b,c,10*D-4*V+A/2,-15*D+7*V-A,6*D-3*V+A/2]);}polys.push(cc);}return polys;}
 const polys=polynomials(w.jets),dpolys=polynomials(direction.jets);
 function wave(theta){return Array.from({length:M+1},(_,k)=>[Math.cos(2*k*theta),Math.sin(2*k*theta)]);}
 function values(i,t,cs){const h=r[i+1]-r[i],radius=r[i]+h*t,E=kernel.radial(radius,R,W,co)[0];let z=0,s=0,dz=0,ddz=0,st=0,hz=0,hs=0,hdz=0,hddz=0,hst=0;
  for(let k=0;k<=M;k++){const [a,b,c,d,e,f]=polys[i][k],u=a+t*(b+t*(c+t*(d+t*(e+t*f)))),v=(b+t*(2*c+t*(3*d+t*(4*e+t*5*f))))/h,[C,S]=cs[k],j=2*k;
   z+=u*C;s+=v*C;dz-=j*u*S;ddz-=j*j*u*C;st-=j*v*S;
   const [ha,hb,hc,hd,he,hf]=dpolys[i][k],hu=ha+t*(hb+t*(hc+t*(hd+t*(he+t*hf)))),hv=(hb+t*(2*hc+t*(3*hd+t*(4*he+t*5*hf))))/h;
   hz+=hu*C;hs+=hv*C;hdz-=j*hu*S;hddz-=j*j*hu*C;hst-=j*hv*S;
  }
  const tau=dz/radius,tt=ddz/radius,l2=1-tau*tau,l=Math.sqrt(l2),ed=E-s*s-E*tau*tau,sq=Math.sqrt(ed),a=-s*tau/l,b=sq/l;
  const omega=(1+s*tt/l2)/sq,bt=b*((-s*st-E*tau*tt)/ed+tau*tt/l2);
  const htau=hdz/radius,htt=hddz/radius,hl2=-2*tau*htau,hl=hl2/(2*l),hed=-2*s*hs-2*E*tau*htau,hsq=hed/(2*sq);
  const ha=-(hs*tau+s*htau)/l-a*hl/l,hb=hsq/l-b*hl/l;
  const homega=((hs*tt+s*htt)/l2-s*tt*hl2/(l2*l2))/sq-omega*hsq/sq;
  const A=(-s*st-E*tau*tt)/ed,B=tau*tt/l2;
  const hA=(-hs*st-s*hst-E*(htau*tt+tau*htt))/ed-A*hed/ed,hB=(htau*tt+tau*htt)/l2-B*hl2/l2;
  const hbt=hb*(A+B)+b*(hA+hB),L=radius*l,hL=radius*hl,c=(a*omega-bt)/(radius*l),hc=(ha*omega+a*homega-hbt)/L-c*hL/L;
  return {z:z+w.base,a,b,L,omega,c,hz:hz+(direction.base_shift||0),ha,hb,hL,homega,hc};
 }
 const omega=new Float64Array(angles),L=new Float64Array(angles),homega=new Float64Array(angles),hL=new Float64Array(angles);
 for(let i=0;i<angles;i++){const v=values(0,0,wave(i*2*Math.PI/angles));omega[i]=v.omega;L[i]=v.L;homega[i]=v.homega;hL[i]=v.hL;}
 const corr=lat.antiderivative(omega),phase=Array.from(corr,(v,i)=>Math.PI/2+2*Math.PI*i/angles+v),hphase=lat.antiderivative(homega);
 const X=lat.antiderivative(phase.map((v,i)=>L[i]*Math.cos(v))),Y=lat.antiderivative(phase.map((v,i)=>L[i]*Math.sin(v)));
 const hX=lat.antiderivative(phase.map((v,i)=>hL[i]*Math.cos(v)-L[i]*Math.sin(v)*hphase[i])),hY=lat.antiderivative(phase.map((v,i)=>hL[i]*Math.sin(v)+L[i]*Math.cos(v)*hphase[i]));
 const out=[],hout=[];
 for(const j of indices){const theta=2*Math.PI*j/angles,cs=wave(theta);let phi=phase[j],x=X[j]-X[angles/2]/2,y=Y[j]-Y[angles/2]/2,hphi=hphase[j],hx=hX[j]-hX[angles/2]/2,hy=hY[j]-hY[angles/2]/2;
  const first=values(0,0,cs),curve=[[r[0],x,y,first.z,phi]],hcurve=[[0,hx,hy,first.hz,hphi]];
  function velocity(v,p,hp){const C=Math.cos(p),S=Math.sin(p);return [v.a*C+v.b*S,v.a*S-v.b*C,v.ha*C+v.hb*S+(-v.a*S+v.b*C)*hp,v.ha*S-v.hb*C+(v.a*C+v.b*S)*hp];}
  for(let i=0;i<polys.length;i++){const h=(r[i+1]-r[i])/splits;
   for(let k=0;k<splits;k++){const u=values(i,k/splits,cs),v=values(i,(k+.5)/splits,cs),t=values(i,(k+1)/splits,cs);
    const k1=velocity(u,phi,hphi),k2=velocity(v,phi+h*u.c/2,hphi+h*u.hc/2),k3=velocity(v,phi+h*v.c/2,hphi+h*v.hc/2),k4=velocity(t,phi+h*v.c,hphi+h*v.hc);
    x+=h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6;y+=h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6;phi+=h*(u.c+4*v.c+t.c)/6;
    hx+=h*(k1[2]+2*k2[2]+2*k3[2]+k4[2])/6;hy+=h*(k1[3]+2*k2[3]+2*k3[3]+k4[3])/6;hphi+=h*(u.hc+4*v.hc+t.hc)/6;
   }
   if(history||i===polys.length-1){const last=values(i,1,cs);curve.push([r[i+1],x,y,last.z,phi]);hcurve.push([0,hx,hy,last.hz,hphi]);}
  }
  out.push({theta,curve});hout.push({theta,curve:hcurve});
 }
 return {base:{angular_nodes:angles,radial_substeps:splits,samples:out},derivative:{angular_nodes:angles,radial_substeps:splits,samples:hout},scope:"Forward derivative of the complete finite closed-phase chartPoints map, including one common height shift."};
}
module.exports={chartTangent};

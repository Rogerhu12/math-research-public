/* Full Cartesian two-jet observations of the closed-phase Cartan chart.
   Angular jets differentiate its trigonometric initial interpolants and every RK4 stage.
   Radial jets are the Cartan ODE expressions at the computed states.
   This is a finite model; it is not a continuous enclosure. */
"use strict";
const kernel=require("./raw100_inward_height.cjs");
const constant=x=>[x,0,0,0,0,0],add=(a,b)=>a.map((x,k)=>x+b[k]),neg=a=>a.map(x=>-x),sub=(a,b)=>add(a,neg(b)),scale=(a,c)=>a.map(x=>x*c);
function product(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2],a[3]*b[0]+a[0]*b[3],a[4]*b[0]+a[3]*b[1]+a[1]*b[3]+a[0]*b[4],a[5]*b[0]+2*a[4]*b[1]+a[3]*b[2]+a[2]*b[3]+2*a[1]*b[4]+a[0]*b[5]];}
function compose(a,h,h1,h2,h3){return [h,h1*a[1],h1*a[2]+h2*a[1]*a[1],h1*a[3],h1*a[4]+h2*a[1]*a[3],h1*a[5]+h2*(a[2]*a[3]+2*a[1]*a[4])+h3*a[1]*a[1]*a[3]];}
function inverse(a){const x=a[0];return compose(a,1/x,-1/(x*x),2/(x*x*x),-6/(x*x*x*x));}
function divide(a,b){const y=product(a,inverse(b));y[0]=a[0]/b[0];return y;}
function root(a){const s=Math.sqrt(a[0]);return compose(a,s,.5/s,-.25/(a[0]*s),.375/(a[0]*a[0]*s));}
function sine(a){return compose(a,Math.sin(a[0]),Math.cos(a[0]),-Math.sin(a[0]),-Math.cos(a[0]));}
function cosine(a){return compose(a,Math.cos(a[0]),-Math.sin(a[0]),-Math.cos(a[0]),Math.sin(a[0]));}
function fullChart(w,raw,geo,direction,options={}){
 const {angles=1024,indices=Array.from({length:angles},(_,i)=>i),splits=2}=options;
 if(angles<512||!Number.isInteger(Math.log2(angles))||!Number.isInteger(splits)||splits<1||indices.some(i=>!Number.isInteger(i)||i<0||i>=angles))throw Error("Sampling request");
 const {hex}=kernel,lat=kernel.lattice(angles),r=w.radial.map(x=>x[0]/x[1]),M=w.jets[0][0].length-1;
 if(direction.jets.length!==w.jets.length||direction.jets.some(n=>n.length!==3||n.some(a=>a.length!==M+1)))throw Error("Different Cartesian tangent field");
 const R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex);
 function polys(jets){const out=[];for(let i=0;i+1<r.length;i++){const h=r[i+1]-r[i],left=jets[i],right=jets[i+1],cc=[];for(let k=0;k<=M;k++){
  const a=left[0][k],b=h*left[1][k],c=h*h*left[2][k]/2,D=(right[0][k]-a)-b-c,V=h*right[1][k]-b-2*c,A=h*h*right[2][k]-2*c;
  cc.push([a,b,c,10*D-4*V+A/2,-15*D+7*V-A,6*D-3*V+A/2]);}out.push(cc);}return out;}
 const p=polys(w.jets),hp=polys(direction.jets),wave=theta=>Array.from({length:M+1},(_,k)=>[Math.cos(2*k*theta),Math.sin(2*k*theta)]);
 function values(i,t,cs){const h=r[i+1]-r[i],radius=r[i]+h*t,[E,,Ep2]=kernel.radial(radius,R,W,co),v=Array.from({length:2},()=>Array.from({length:3},()=>Array(5).fill(0)));
  for(let k=0;k<=M;k++){const [C,S]=cs[k],j=2*k;
   for(let side=0;side<2;side++){const [a,b,c,d,e,f]=(side?hp:p)[i][k],radial=[a+t*(b+t*(c+t*(d+t*(e+t*f)))),(b+t*(2*c+t*(3*d+t*(4*e+t*5*f))))/h,(2*c+t*(6*d+t*(12*e+t*20*f)))/(h*h)];
    for(let q=0;q<3;q++){const x=radial[q],row=v[side][q];row[0]+=x*C;row[1]-=j*x*S;row[2]-=j*j*x*C;row[3]+=j*j*j*x*S;row[4]+=j*j*j*j*x*C;}
   }
  }
  const jet=(d,k)=>[v[0][d][k],v[0][d][k+1],v[0][d][k+2],v[1][d][k],v[1][d][k+1],v[1][d][k+2]];
  const z=jet(0,0);z[0]+=w.base;z[3]+=direction.base_shift||0;
  const s=jet(1,0),sr=jet(2,0),st=jet(1,1),tau=divide(jet(0,1),constant(radius)),tt=divide(jet(0,2),constant(radius)),one=constant(1),ec=constant(E);
  const l2=sub(one,product(tau,tau)),l=root(l2),ed=sub(sub(ec,product(s,s)),product(product(ec,tau),tau)),sq=root(ed),a=divide(product(neg(s),tau),l),b=divide(sq,l);
  const omega=divide(add(one,divide(product(s,tt),l2)),sq);
  const bt=product(b,add(divide(sub(product(neg(s),st),product(product(ec,tau),tt)),ed),divide(product(tau,tt),l2)));
  const L=scale(l,radius),c=divide(sub(product(a,omega),bt),L),tr=divide(sub(st,tau),constant(radius)),lr=divide(neg(product(tau,tr)),l);
  const dr=sub(sub(scale(l2,2*Ep2),scale(product(s,sr),2)),scale(product(product(ec,tau),tr),2));
  const ar=sub(divide(neg(add(product(sr,tau),product(s,tr))),l),divide(product(a,lr),l)),br=sub(divide(dr,scale(product(sq,l),2)),divide(product(b,lr),l));
  return {z,s,sr,a,b,L,omega,c,ar,br};
 }
 const omega=new Float64Array(angles),L=new Float64Array(angles),homega=new Float64Array(angles),hL=new Float64Array(angles);
 for(let j=0;j<angles;j++){const v=values(0,0,wave(j*2*Math.PI/angles));omega[j]=v.omega[0];L[j]=v.L[0];homega[j]=v.omega[3];hL[j]=v.L[3];}
 const corr=lat.antiderivative(omega),hcorr=lat.antiderivative(homega),phase=Array.from(corr,(v,j)=>Math.PI/2+2*Math.PI*j/angles+v);
 const X=lat.antiderivative(phase.map((v,j)=>L[j]*Math.cos(v))),Y=lat.antiderivative(phase.map((v,j)=>L[j]*Math.sin(v)));
 const hX=lat.antiderivative(phase.map((v,j)=>hL[j]*Math.cos(v)-L[j]*Math.sin(v)*hcorr[j])),hY=lat.antiderivative(phase.map((v,j)=>hL[j]*Math.sin(v)+L[j]*Math.cos(v)*hcorr[j]));
 function angular(a,ha){const z=new Float64Array(angles),d=lat.packed(a,z,1,angles/2-1)[0],hd=lat.packed(ha,z,1,angles/2-1)[0],dd=lat.packed(d,z,1,angles/2-1)[0],hdd=lat.packed(hd,z,1,angles/2-1)[0];return {a,ha,d,hd,dd,hdd};}
 const C=angular(corr,hcorr),A=angular(X,hX),B=angular(Y,hY);
 function at(q,j,kind){return [kind==="phase"?phase[j]:q.a[j]-q.a[angles/2]/2,q.d[j]+(kind==="phase"?1:0),q.dd[j],kind==="phase"?q.ha[j]:q.ha[j]-q.ha[angles/2]/2,q.hd[j],q.hdd[j]];}
 function velocity(v,phi){const cp=cosine(phi),sp=sine(phi);return [add(product(v.a,cp),product(v.b,sp)),sub(product(v.a,sp),product(v.b,cp))];}
 function observe(v,phi,x,y){const cp=cosine(phi),sp=sine(phi),Vr=velocity(v,phi),Vrr=[add(add(product(v.ar,cp),product(v.br,sp)),product(add(product(neg(v.a),sp),product(v.b,cp)),v.c)),add(sub(product(v.ar,sp),product(v.br,cp)),product(add(product(v.a,cp),product(v.b,sp)),v.c))];
  const rows=[[x,y,v.z],[Vr[0],Vr[1],v.s],[x,y,v.z],[Vrr[0],Vrr[1],v.sr],[Vr[0],Vr[1],v.s],[x,y,v.z]],orders=[0,0,1,0,1,2];
  return {base:rows.map((q,i)=>q.map(a=>a[orders[i]])),derivative:rows.map((q,i)=>q.map(a=>a[orders[i]+3])),phase:phi};
 }
 const samples=[];
 for(const j of indices){const theta=2*Math.PI*j/angles,cs=wave(theta);let phi=at(C,j,"phase"),x=at(A,j,"position"),y=at(B,j,"position");
  const inner=observe(values(0,0,cs),phi,x,y);
  for(let i=0;i<p.length;i++){const h=(r[i+1]-r[i])/splits;
   for(let k=0;k<splits;k++){const u=values(i,k/splits,cs),v=values(i,(k+.5)/splits,cs),t=values(i,(k+1)/splits,cs),k1=velocity(u,phi),k2=velocity(v,add(phi,scale(u.c,h/2))),k3=velocity(v,add(phi,scale(v.c,h/2))),k4=velocity(t,add(phi,scale(v.c,h)));
    x=x.map((a,d)=>a+h*(k1[0][d]+2*k2[0][d]+2*k3[0][d]+k4[0][d])/6);y=y.map((a,d)=>a+h*(k1[1][d]+2*k2[1][d]+2*k3[1][d]+k4[1][d])/6);phi=phi.map((a,d)=>a+h*(u.c[d]+4*v.c[d]+t.c[d])/6);
   }
  }
  const outer=observe(values(p.length-1,1,cs),phi,x,y);samples.push({theta,inner,outer});
 }
 return {angular_nodes:angles,radial_substeps:splits,jet_order:["X","r","theta","rr","rtheta","thetatheta"],samples,scope:"Exact angular derivatives of the finite closed-phase initial interpolants and original RK4 stages; radial observations use the Cartan expressions at these numerical states. No continuous enclosure is asserted."};
}
module.exports={fullChart};

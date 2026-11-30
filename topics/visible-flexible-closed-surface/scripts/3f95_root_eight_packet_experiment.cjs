"use strict";
const PACKET_PHASES=[0,Math.PI/2,-Math.PI/2,Math.PI],PACKET_COUNT=PACKET_PHASES.length;
// Actual C2 Cartesian packet strip, numerical exploration only.
// A time average target is fixed for this constructed family. Its finite
// intrinsic defect is not a certificate of convergence to an exact isometry.
function gauss(n){
 const x=[],w=[];
 for(let i=1;i<=n;i++){
  let z=Math.cos(Math.PI*(i-.25)/(n+.5)),p=0,d=0;
  for(let j=0;j<20;j++){
   let a=1,b=z;for(let k=2;k<=n;k++){let c=((2*k-1)*z*b-(k-1)*a)/k;a=b;b=c;}
   p=n===0?1:b;d=n*(z*p-a)/(z*z-1);let dz=p/d;z-=dz;if(Math.abs(dz)<2e-16)break;
  }
  x.push(z);w.push(2/((1-z*z)*d*d));
 }return [x,w];
}
function poly(c,x){let y=0;for(let k=c.length-1;k>=0;k--)y=y*x+c[k];return y;}
function integral(c){return [0,...c.map((a,k)=>a/(k+1))];}
function deriv(c){return c.slice(1).map((a,k)=>a*(k+1));}
function taperData(e){
 const C=[[0,e,[0,0,3/e**2,-2/e**3]],[e,.5-e,[1]],[.5-e,.5+e,[1,0,-1.5/e**2,.5/e**3]],[.5+e,1-e,[-1]],[1-e,1,[-1,0,3/e**2,-2/e**3]]];
 let first=0,second=0;let out=[];
 for(const [l,r,k] of C){let v=integral(k),z=integral(v);v[0]+=first;z[0]+=second;z[1]+=first;out.push([l,r,k,v,z]);first=poly(v,r-l);second=poly(z,r-l);}
 return [out,second];
}
function taper(x,flat,end,data){
 let s=(Math.abs(x)-flat)/(end-flat);if(s<=0)return [1,0,0,0];if(s>=1)return [0,0,0,0];
 const [rows,J]=data;
 for(const [l,r,k,v,z] of rows)if(s<=r){const u=s-l,d=end-flat;return [1-poly(z,u)/J,-poly(v,u)/(J*d)*Math.sign(x),-poly(k,u)/(J*d*d),-poly(deriv(k),u)/(J*d**3)*Math.sign(x)];}
 throw Error("taper span");
}
function packet(s,plateau=.06,soft=.04){
 const h=(1-plateau)/2;let v=Math.min(s,1-s)/h;if(v>=1)return [1,0];
 v=Math.max(0,v);let A,V;
 if(v<soft){const z=v/soft;A=soft*z**3*(1-.5*z);V=z*z*(3-2*z);}
 else if(v>1-soft){const z=(1-v)/soft;A=1-soft-soft*z**3*(1-.5*z);V=z*z*(3-2*z);}
 else {A=v-soft/2;V=1;}
 return [A/(1-soft),V/(h*(1-soft))*(s<.5?1:-1)];
}
function moments(){
 const h=.47,e=.04,knots=[0,h*e,h*(1-e),h,1-h,1-h*(1-e),1-h*e,1], [xs,ws]=gauss(40),M=Array(9).fill(0),Q=Array(9).fill(0);
 for(let j=0;j<knots.length-1;j++){let c=(knots[j]+knots[j+1])/2,d=(knots[j+1]-knots[j])/2;
  for(let k=0;k<xs.length;k++){const p=packet(c+d*xs[k])[0],q=4*p*(1-p);let pp=1;for(let a=0;a<=8;a++){M[a]+=d*ws[k]*pp;Q[a]+=d*ws[k]*q*pp;pp*=p*p;}}
 }return [M,Q];
}
function compensator(a,theta,phase,mm){
 let I=[0,0,0,0],J=[0,0,0,0],fac=1;
 for(let k=0;k<=8;k++){
  if(k)fac*=(2*k-1)*(2*k);
  let sum=0;for(let j=0;j<PACKET_COUNT;j++)sum+=(theta*Math.cos(phase+PACKET_PHASES[j]))**(2*k);
  const ci= k? (-1)**(k+1)*sum*mm[0][k]/fac:0;
  const cj=(-1)**k*sum*mm[1][k]/fac;
  for(let d=0;d<=Math.min(3,2*k);d++){
   let f=1;for(let l=0;l<d;l++)f*=2*k-l;
   const m=f*a**(2*k-d);I[d]+=ci*m;J[d]+=cj*m;
  }
 }
 const b=I[0]/J[0],ba=(I[1]-b*J[1])/J[0],baa=(I[2]-b*J[2]-2*ba*J[1])/J[0],baaa=(I[3]-b*J[3]-3*ba*J[2]-3*baa*J[1])/J[0];
 return [b,ba,baa,baaa];
}
function force(y,a,theta,phase,width,bs){
 let z=Math.abs(y)/width,j=Math.min(PACKET_COUNT-1,Math.floor(z)),s=Math.min(1,z-j);const [p,dp]=packet(s),q=4*p*(1-p),sign=Math.sign(y),c=Math.cos(phase+PACKET_PHASES[j]);
 const v=theta*c*p*sign,ang=a*v,co=Math.cos(ang),si=Math.sin(ang),dy=theta*a*c*dp/width,qy=4*(1-2*p)*dp/width*sign;
 const [b,ba,baa,baaa]=bs,L=1+b*q,A=ba*q,B=baa*q,C=baaa*q;
 return [L*co,L*si,A*co-L*v*si,A*si+L*v*co,
 (B-L*v*v)*co-2*A*v*si,(B-L*v*v)*si+2*A*v*co,
 (C-3*A*v*v)*co-(3*B*v-L*v**3)*si,(C-3*A*v*v)*si+(3*B*v-L*v**3)*co,
 b*qy*co-L*dy*si,b*qy*si+L*dy*co,L];
}
function derivative(s,r){
 return [r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],
 s[2]*r[0]+s[3]*r[1],
 s[4]*r[0]+s[5]*r[1]+s[2]*r[2]+s[3]*r[3],
 s[6]*r[0]+s[7]*r[1]+2*(s[4]*r[2]+s[5]*r[3])+s[2]*r[4]+s[3]*r[5]];
}
const dot=(a,b)=>a.reduce((z,x,k)=>z+x*b[k],0);
function value(s,r,x,a,ap,app,appp){
 const T=s[2]*r[0]+s[3]*r[1],Ta=s[4]*r[0]+s[5]*r[1]+s[2]*r[2]+s[3]*r[3];
 const ux=-app*s[8]-ap*ap*s[9],uy=-ap*T,uxx=-appp*s[8]-3*ap*app*s[9]-ap**3*s[10];
 const uxy=-app*T-ap*ap*Ta,uyy=-ap*(r[2]*r[0]+r[3]*r[1]+s[2]*r[8]+s[3]*r[9]);
 const X=[1+ux,ap*s[2],ap*s[3]],Y=[uy,r[0],r[1]],XX=[uxx,app*s[2]+ap*ap*s[4],app*s[3]+ap*ap*s[5]],XY=[uxy,ap*r[2],ap*r[3]],YY=[uyy,r[8],r[9]];
 const E=dot(X,X),F=dot(X,Y),G=dot(Y,Y),det=E*G-F*F;
 let n=[X[1]*Y[2]-X[2]*Y[1],X[2]*Y[0]-X[0]*Y[2],X[0]*Y[1]-X[1]*Y[0]];const norm=Math.hypot(...n);n=n.map(z=>z/norm);
 const aa=dot(n,XX),bb=dot(n,XY),cc=dot(n,YY),H=(aa*G+cc*E-2*bb*F)/(2*det),K=(aa*cc-bb*bb)/det;
 return {g:[E,F,G],curvature:Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)),nx:Math.abs(n[0]),ny:Math.abs(n[1]),height:Math.abs(s[1]),det,u:-ap*s[8]};
}
function curve(x,phase,o,mm,data){
 const nodes=[];for(let j=0;j<=2*PACKET_COUNT*o.n;j++)nodes.push(-PACKET_COUNT*o.width+j*o.width/o.n);
 const h=.47,e=.04;for(let j=0;j<PACKET_COUNT;j++)for(const k of [0,h*e,h*(1-e),h,1-h,1-h*(1-e),1-h*e,1]){nodes.push((j+k)*o.width);nodes.push(-(j+k)*o.width);}
 nodes.sort((a,b)=>a-b);const yy=nodes.filter((v,i)=>!i||v-nodes[i-1]>1e-14);
 const [a,ap,app,appp]=taper(x,o.flat,o.end,data),bs=compensator(a,o.theta,phase,mm);
 let state=[-PACKET_COUNT*o.width,0,0,0,0,0,0,0,0,0,0],r=force(yy[0],a,o.theta,phase,o.width,bs);
 const g=new Float64Array(3*yy.length);let K=0,nx=0,ny=0,height=0,det=1,u=0;
 for(let i=0;i<yy.length;i++){
  const val=value(state,r,x,a,ap,app,appp);g.set(val.g,3*i);K=Math.max(K,val.curvature);nx=Math.max(nx,val.nx);ny=Math.max(ny,val.ny);height=Math.max(height,val.height);det=Math.min(det,val.det);u=Math.max(u,Math.abs(val.u));
  if(i===yy.length-1)break;
  const step=yy[i+1]-yy[i],rh=force((yy[i]+yy[i+1])/2,a,o.theta,phase,o.width,bs),r1=force(yy[i+1],a,o.theta,phase,o.width,bs);
  const k1=derivative(state,r),k2=derivative(state.map((v,j)=>v+step*k1[j]/2),rh),k3=derivative(state.map((v,j)=>v+step*k2[j]/2),rh),k4=derivative(state.map((v,j)=>v+step*k3[j]),r1);
  state=state.map((v,j)=>v+step*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);r=r1;
 }
 return {g,yy,K,nx,ny,height,det,u,endpoint:[state[0]-PACKET_COUNT*o.width,state[1],-ap*state[8]]};
}
function relative(E,F,G,e,f,g){
 const k=f/e,z=g-f*f/e,a=(E-e)/e,b=(F-f-k*(E-e))/Math.sqrt(e*z),c=(G-g-2*k*(F-f)+k*k*(E-e))/z;
 return Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);
}
function run(options={}){
 const o={width:.01,theta:.0415,n:96,x:40,phases:24,flat:.108,end:.374,taperSoft:.04,...options};
 const mm=moments(),data=taperData(o.taperSoft),xx=[0,...Array.from({length:o.x+1},(_,j)=>o.flat+(o.end-o.flat)*j/o.x)];
 let peak=0,K=0,nx=0,ny=0,height=0,det=1,u=0,closure=0,where=null;
 for(const x of xx){
  const all=Array.from({length:o.phases},(_,j)=>curve(x,Math.PI*j/o.phases,o,mm,data)),mean=new Float64Array(all[0].g.length);
  for(const row of all){for(let j=0;j<mean.length;j++)mean[j]+=row.g[j]/o.phases;K=Math.max(K,row.K);nx=Math.max(nx,row.nx);ny=Math.max(ny,row.ny);height=Math.max(height,row.height);det=Math.min(det,row.det);u=Math.max(u,row.u);closure=Math.max(closure,...row.endpoint.map(Math.abs));}
  for(let t=0;t<all.length;t++)for(let j=0;j<mean.length;j+=3){const g=all[t].g,e=relative(g[j],g[j+1],g[j+2],mean[j],mean[j+1],mean[j+2]);if(e>peak){peak=e;where=[x,all[t].yy[j/3],Math.PI*t/o.phases,[g[j],g[j+1],g[j+2]],[mean[j],mean[j+1],mean[j+2]]];}}
 }
 return {constructionDefectOnly:true,samplingOnly:true,options:{...o,packetPhases:PACKET_PHASES},gramPeak:peak,where,curvature:K,normalX:nx,normalY:ny,height,gramDet:det,xCorrection:u,closure,taperNormalization:data[1]};
}
if(typeof module!=="undefined")module.exports={run,curve,taperData,moments,packet};
if(typeof require!=="undefined"&&require.main===module){const o=process.argv[2]?JSON.parse(process.argv[2]):{};console.log(JSON.stringify(run(o)));}


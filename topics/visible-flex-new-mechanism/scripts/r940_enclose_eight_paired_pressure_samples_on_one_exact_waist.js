'use strict';
// node r940_enclose_eight_paired_pressure_samples_on_one_exact_waist.js
const {model,sin,cos,tan,d}=require('./r940_verify_the_negative_waist_and_its_supporting_center_curve.js');
const F0=.546,Q=2.6,c=1.296,w=.11;
function initial(M){
 const N=4*M,h=Q/N,r=new Float64Array(N+1),k=new Float64Array(N+1);
 let a=F0,b=0;
 for(let i=0;i<=N;i++){
  const x=i*h,t=Math.min(1,Math.max(0,(x-c)/w+.5));r[i]=a;k[i]=t*t*t*(10+t*(-15+6*t));
  const p=d*d*sin(a),q=d*d*b*cos(a),u=d*d*(p*cos(a)-b*b*sin(a)),v=d*d*(q*cos(a)-(3*b*p)*sin(a)-b**3*cos(a));
  a+=h*(b+h*(p/2+h*(q/6+h*u/24)));b+=h*(p+h*(q/2+h*(u/6+h*v/24)));
 }
 function total(t){
   let z=0;for(let i=0;i<N;i+=2){let f=j=>d*sin((r[j]+(t-r[j])*k[j])*.5);z+=(f(i)+4*f(i+1)+f(i+2))*h/3;}return z
 }
 let lo=2.56,hi=2.62;
 for(let j=0;j<35;j++){let a=.5*(lo+hi);if(total(a)<Math.PI/2)lo=a;else hi=a;}
 const f=new Float64Array(M+1),x=f.slice(),y=f.slice(),a1=f.slice(),t=(lo+hi)*.5,alpha=i=>r[i]+(t-r[i])*k[i];
 let xx=0,yy=0,p=0,l=0;
 for(let i=0;i<=N;i+=2){
  if(i%4===0){let m=i/4;f[m]=alpha(i);x[m]=xx;y[m]=yy;a1[m]=p;}
  if(i===N)break;
  const r1=alpha(i)/2,r2=alpha(i+1)/2,r3=alpha(i+2)/2,b1=d*sin(r1),b2=d*sin(r2),b3=d*sin(r3),v1=cos(r1)*h/3,v2=4*cos(r2)*h/3,v3=cos(r3)*h/3,dp=(b1+4*b2+b3)*h/3,ph=p+(5*b1+8*b2-b3)*h/12;
  xx+=v1*cos(p)+v2*cos(ph)+v3*cos(p+dp);
  yy+=v1*sin(p)+v2*sin(ph)+v3*sin(p+dp);p+=dp;l+=v1+v2+v3;
 }
 for(let i=0;i<=M;i++)y[i]-=yy;
 return {f,x,y,a:a1,z:{upper:t,turn:p,quarter:l,x:xx,y:yy,amp:xx-yy,strong:d*tan(t*.5),weak:d/tan(F0*.5),valid:[total(t-2e-6),total(t+2e-6)]}};
}


function xlev(end,i){
 const target=.313689260100796,Q=end[i],j=Q.findIndex(z=>z[12]>=target);
 if(j<=0)throw Error('bracket');
 let u=Q[j-1],v=Q[j],h=(target-u[12])/(v[12]-u[12]);
 return u.map((x,k)=>x+(v[k]-x)*h)
}
function atan(x){
 if(Math.abs(x)>.31)throw Error('atan');
 let q=1/35;
 for(let k=33;k>0;k-=2)q=1/k-x*x*q;
 return q*x
}
function pressure(q){
 const j=1.0480462546579634,jp=.2917310118937403,c=1.57644021431787*2/Math.PI,H=1.3162;
 let [x,y,z,tx,ty,tz]=q;
 let [a,b,r]=[tx,ty,tz].map((t,i)=>c*(j*(q[18]*q[6+i]-q[19]*t)-jp*q[9+i]));
 return [r,a,b,c*j*tx-b*(z-H)+r*y,c*j*ty-r*x+a*(z-H),c*j*tz-a*y+b*x]
}
function verify(end){
 let R=i=>xlev(end,i),out=[],φ=y=>y[16]/2-y[17]-atan(y[13]/y[14]),χ=y=>y[16]-φ(y);
 function put(i,p,q){
  let y=R(i);
  if(p){y[18]=1/p;y[19]=q/p}
  let z=pressure(y);out.push(z.slice(0,5).map(v=>+v.toFixed(7)))
 }
 put(1800);put(2600,1.54,1.9);
 let a=R(3830),t=R(6500),φ0=φ(t),q=-.0745,p=.302,u=φ(a),v=atan(1/(1/tan(u)-2*q)),V=2*(v-χ(a)),o=φ0+V/2;
 let Q=(1/tan(o)-1/tan(φ0))/2,P=(1/tan(o)+1/tan(φ0))/1.86+(sin(v)/sin(o))**3*((1/tan(u)+1/tan(v))/1.86-p);
 put(3830,p,q);put(6594,P,Q);
 let b=R(5018),y=φ(b),z=χ(b),B=(1/tan(y)-1/tan(z))/2,A=1/tan(.273)/.93+(sin(y)/sin(.273))**3*((1/tan(y)+1/tan(z))/1.86-.56);
 put(5018,.56,B);put(0,A,0);put(6500,.56,.908);put(5750,.298,0);
 let marks=[1800,2600,3830,5018,5750,6500,6594,3630].map(i=>{
  let q=R(i),θ=φ(q),T=q[15],χ0=χ(q),wy=.93*sin(q[16]/2)*1.04804625466*cos(q[16]/2-θ);
  return {i,T,wy,θ,χ0,xi:i*2.6/8192-T,zeta:i*2.6/8192+T}
 });
 return {out,u,v,V,o,φ0,Q,P,y,z,B,A,marks}
}

function boundary(){
 const {z}=initial(65536),L=.332,b=1/z.strong,f=z.weak,j=1.0480462546579634,jp=.2917310118937403;
 let t=b*jp,s=Math.sqrt(1-t*t),bs=Math.PI/2+atan(t/s),bw=Math.PI/2+f*L;
 let x=z.x+b*(j-1),y=z.y+(1-cos(f*L))/f,zw=sin(f*L)/f,zs=0,dc=0;
 const m=2048,h=L/m;
 for(let i=0;i<=m;i++){
  let v=d*i*h,u=1,w=v,term=v;
  for(let k=1;k<=9;k++){u+=term*v/(2*k);term*=v*v/(2*k*(2*k+1));w+=term}
  let C=Math.sqrt(1-(b*d*w)**2),e=h/3*(i===0||i===m?1:i%2?4:2);
  zs+=e*C;dc+=e*u*(f-b*d*d*u/C)
 }
 return {z,targets:[bs,bw,x,y,1.3162-zs,1.3162-zw,j,-jp,dc],sigma:Math.PI/(2*z.quarter)}
}
console.log(JSON.stringify(boundary()));
const built=model(8192,true);
console.log(JSON.stringify(verify(built.end)));

'use strict';
const {axis}=require('./mixed_whole_cylinder_transition');
const L=220, radius=145.25, bound=3.5, ref=6;
const add=(a,b,s)=>a.map((v,i)=>v+s*b[i]);
function arcT(v){
 const a=v,b=1-v,D=a**10+b**10,co=(b**10-a**10)/D,si=2*a**5*b**5/D;
 const dt=10*a**4*b**4/D, speed=radius*dt+10*Math.pow(2,-.8)*Math.pow(D,-.2);
 return [speed,co,si,dt/speed];
}
function upper(z,u){
 const [f,df]=axis(u),g=-f/Math.sqrt(2*L),dg=-df/Math.sqrt(2*L),t=g*Math.sqrt(z),w=Math.sqrt(1-t*t),co=1-2*t*t,si=2*t*w;
 return [L,co,si,-2*Math.sqrt(z)*dg/(L*w)];
}
function integrate(f,a,b,n){
 const h=(b-a)/n,tab=[new Float64Array(3)];let v=[0,0,0];
 const deriv=x=>{const [p,c,s]=f(x);return [p,p*c,p*s];};
 for(let i=0;i<n;i++){const x=a+h*i,g=deriv(x),m=deriv(x+h/2),e=deriv(x+h);v=v.map((t,j)=>t+h*(g[j]+4*m[j]+e[j])/6);tab.push(v);}
 function at(x){const t=(x-a)/h,i=Math.min(n-1,Math.max(0,Math.floor(t))),d=x-(a+i*h),g=deriv(a+i*h),w=deriv(a+i*h+d/2),e=deriv(x);return tab[i].map((y,j)=>y+d*(g[j]+4*w[j]+e[j])/6);}
 return {at,total:tab[n]};
}
function create(z,na=512){
 if(!(z>=6&&z<=100))throw Error('z outside [6,100]');
 const a=integrate(v=>arcT(v),0,1,na),u=integrate(v=>upper(z,v),0,bound,na),x=u.total[1],H=-u.total[2],turn=a.total[0],b=a.total[2]/2,long=2*bound*L,half=long+turn,P=2*half;
 function where(q){q=((q%P)+P)%P;const side=q>=half?-1:1;if(q>=half)q-=half;
  if(q<=long){const v=q/L-bound,at=u.at(Math.abs(v)),[p,co,si,k]=upper(z,v),kr=upper(ref,v)[3];
   const p0=3.395,p1=3.49,blend=Math.max(0,Math.min(1,(Math.abs(v)-p0)/(p1-p0))),smooth=blend**4*(35-84*blend+70*blend**2-20*blend**3);
   const rr=Math.sqrt(z/ref)*Math.sqrt((1-ref*(axis(v)[0]**2/(2*L)))/(1-z*(axis(v)[0]**2/(2*L))));
   return {x:side*Math.sign(v)*at[1],h:side*(b+H+at[2]),tx:side*co,th:side*si,n:k,kappa:kr,N0:(1-smooth)*rr+smooth,part:'old'};}
  const goal=q-long;let lo=0,hi=1;for(let j=0;j<45;j++){const m=(lo+hi)/2;if(a.at(m)[0]<goal)lo=m;else hi=m;}
  const t=(lo+hi)/2,at=a.at(t),[,co,si,k]=arcT(t);
  return {x:side*(x+at[1]),h:side*(b-at[2]),tx:side*co,th:-side*si,n:k,kappa:k,N0:1,part:'turn'};
 }
 return {z,x,H,b,turn,period:P,where};
}
function run(n=512,angles=2048){
 const refBody=create(100,n),results=[];
 for(const z of [6,12,25,50,100]){const w=create(z,n);let maxR=0,ratio=0,curv=0,centerErr=0,nFactor=0;
  for(let i=0;i<angles;i++){const q=w.period*i/angles,v=w.where(q),m=w.where(q+w.period/2);
   maxR=Math.max(maxR,Math.hypot(v.x,v.h));ratio=Math.max(ratio,Math.abs(v.tx*v.tx+v.th*v.th-1));curv=Math.max(curv,Math.abs(v.n));centerErr=Math.max(centerErr,Math.hypot(v.x+m.x,v.h+m.h));nFactor=Math.max(nFactor,Math.abs(v.n-v.kappa*v.N0));}
  results.push({z,halfSpan:w.x,crest:w.H,halfEndHeight:w.b,period:w.period,centeredPlanarR:maxR,Ccurve:curv,unitSpeed:ratio,centerErr,nFactor,mark:w.x-refBody.x,outerDiameterLower:2*(w.x+radius+5),receiverDiameterUpper:2*Math.hypot(maxR,165)});
 }
 return {n,angles,radius,minRadius:radius+1,results};
}
module.exports={arcT,upper,create,run};
if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||512),Number(process.argv[3]||2048))));

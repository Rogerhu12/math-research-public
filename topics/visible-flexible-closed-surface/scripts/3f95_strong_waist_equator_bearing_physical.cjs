'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs'),twopi=2*Math.PI;
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function initial(model,t,N,b4,b8,six=0){
 const R=C.radial(1,model.beta,0,model.bar).f,z=2*t/15,se=2*z/(1+z*z),Y=new Float64Array(2+14*N),integ=[];
 Y[0]=0;Y[1]=model.bar;
 for(let i=0;i<N;i++){const u=twopi*i/N,s2=Math.sin(2*u),c2=Math.cos(2*u),s6=Math.sin(6*u),c6=Math.cos(6*u),p=t*t*(b4*Math.sin(4*u)+b8*Math.sin(8*u))+u,pp=1+t*t*(4*b4*Math.cos(4*u)+8*b8*Math.cos(8*u)),ppp=t*t*(-16*b4*Math.sin(4*u)-64*b8*Math.sin(8*u));
 const h=se*(c2+six*c6),hp=se*(-2*s2-6*six*s6),hpp=se*(-4*c2-36*six*c6),g=Math.sqrt(1-h*h),gp=-h*hp/g,gpp=-(hp*hp+h*hpp)/g-gp*gp/g,er=[Math.cos(p),Math.sin(p),0],et=[-er[1],er[0],0];
 const T=[g*et[0],g*et[1],h],a=et.map((v,k)=>gp*v-g*pp*er[k]),b=et.map((v,k)=>(gpp-g*pp*pp)*v-(2*gp*pp+g*ppp)*er[k]);a[2]=hp;b[2]=hpp;
 const q=dot(a,a),n=a.map(x=>x/Math.sqrt(q)),B=cross(T,n),twist=dot(cross(T,a),b)/(R*q);
 Y.set([-twist,Math.sqrt(q)/R,0,0,0,...B,...T,...n],2+14*i);integ.push(T);}
 for(let j=0;j<3;j++){const re=Float64Array.from(integ,a=>R*a[j]),im=new Float64Array(N);C.fft(re,im);if(Math.abs(re[0])>1e-9)throw Error('periodic displacement mismatch');re[0]=im[0]=re[N/2]=im[N/2]=0;for(let k=1;k<N;k++){if(k===N/2)continue;const d=k<=N/2?k:k-N,x=re[k];re[k]=im[k]/d;im[k]=-x/d;}C.fft(re,im,true);for(let i=0;i<N;i++)Y[2+14*i+2+j]=re[i];}
 return Y;
}
function explore(model,b4,b8,six,N,M,h,end){let Y=initial(model,1,N,b4,b8,six),v=1,row=[];
 const func=(x,y)=>C.fields(model,1,N,M,x,y);
 let worst=0,two=end,hit=false,at=null;try{for(let j=0;v>end;j++){const d=C.radial(v,model.beta,Y[0],Y[1]);let current=0;for(let i=0;i<N;i++){const o=2+14*i,b=Y[o],c=Y[o+1],l=(d.K+b*b)/c,k=(Math.abs(l+c)+Math.hypot(l-c,2*b))/2;current=Math.max(k,current);}
 if(current>2.60&&!hit){two=v;hit=true;}if(current>worst){worst=current;at=v;}if(j%25===0)row.push([v,current]);
 const step=Math.max(-h,end-v);Y=C.rk4(v,Y,step,func);v+=step;}return {b4,b8,six,N,M,end:v,two,worst,at,row};}
 catch(e){return{b4,b8,six,N,M,end:v,two,worst,at,row,error:e.message};}}
function produce(model,t,side,opt){
 const {N=256,M=80,cells=65,degree=103,sub=12,end=.64,b4=.015,b8=0,six=0}=opt||{};
 if(side**2!==1||degree>=N/2||M>=N/2||end<=0||end>=1)throw Error('field dimensions');
 let Y=initial(model,t,N,b4,b8,six);const rows=[C.station(model,side,1,Y,N,degree)],rhs=(x,y)=>C.fields(model,side,N,M,x,y);
 for(let i=0;i<cells;i++){let x=1+(end-1)*i/cells,v=1+(end-1)*(i+1)/cells,h=(v-x)/sub;
 for(let j=0;j<sub;j++)Y=C.rk4(x+j*h,Y,h,rhs);rows.push(C.station(model,side,v,Y,N,degree));}
 return {t,sgn:side,end,cells,degree,rows,model};
}
module.exports={initial,explore,produce};
if(require.main===module){const obs=require('./3f95_strong_waist_moving_equator_hosted_refinements.cjs').observe,model=C.shooting();
 const [end=.64,N=256,M=80,degree=103,cells=65,sub=12,b4=.015,b8=0,six=0]=process.argv.slice(2).map(Number),opts={end,N,M,degree,cells,sub,b4,b8,six};for(const t of [0,.25,.5,.75,1])for(const side of [-1,1]){try{const f=produce(model,t,side,opts);console.log(JSON.stringify({t,side,opts,...obs(f,2*cells+7,N*2)}));}catch(e){console.log(JSON.stringify({t,side,opts,error:e.message}));}}}
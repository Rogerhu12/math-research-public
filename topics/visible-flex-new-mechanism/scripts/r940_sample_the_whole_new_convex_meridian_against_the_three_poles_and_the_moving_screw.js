'use strict';
// Floating-point exploration only. Run the directed checks for certified inequalities.
const {profile,signedDistance}=require('./r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js');
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');

function clouds(F=384,hs=[-.245,0,.45,.9,1.25,1.557]){
 const {base}=certifiedBase(),R=.87,pi=Math.PI;const mid=x=>(x[0]+x[1])/2,add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),scale=(v,s)=>v.map(x=>x*s),dot=(a,b)=>a.reduce((t,x,j)=>t+x*b[j],0),len=v=>Math.hypot(...v),unit=v=>scale(v,1/len(v)),cross=(a,b)=>a.map((_,j)=>a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]),rot=(v,ph)=>[Math.cos(ph)*v[0]-Math.sin(ph)*v[1],Math.sin(ph)*v[0]+Math.cos(ph)*v[1],v[2]];
 const Rfixed=(a,b,s,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1)); const deg=a=>a*pi/180;
 return hs.map(h=>{const ex=base.analytic.extrema(base.g.I(Math.abs(h))),om=mid(ex.omega),peak=mid(ex.peak);
 function mer(w){const sw=Math.sin(w),cw=Math.cos(w),s2=Math.sin(2*w),c2=Math.cos(2*w), s3=Math.sin(3*w),c3=Math.cos(3*w),p=Math.sin(w/2),b=Math.cos(w/2),j=2.674+sw-.05*s2+.003*s3,jp=cw-.10*c2+.009*c3,gap=Math.sqrt(j*j-h*h),rp=j*jp/(om*gap),g=1.483*p*(1+.117*cw+.030*c2),k=jp*jp+g*g,rk=Math.sqrt(k),zp=Math.sign(Math.sin((w-peak)/2))*j/gap*Math.sqrt(Math.max(0,k-rp*rp)),lp=.655/2*b+7*.874/2*b*p**6+.123*(b*cw-.5*p*sw)+.706*c2,up=lp-h*zp/(j*j);
 return {r:gap/om,p:om*up,z:zp+h*up,n:[gap*zp/(j*rk),h*rp/(j*rk),-gap*rp/(j*rk)],t:[rp,gap*up,zp+h*up]};}
 const dt=4*pi/F,old=[];let ph=0,zz=0;
 for(let i=0;i<F;i++){const x=i*dt,cut=mer(x),point=rot([cut.r,0,zz],ph),N=rot(cut.n,ph),T=rot(cut.t,ph);const eps=1e-4,near=mer(x+eps),back=mer(x-eps);const Np=scale(sub(rot(near.n,ph+eps*(near.p+cut.p)/2),rot(back.n,ph-eps*(back.p+cut.p)/2)),1/(2*eps));old.push({P:point,N,T,A:unit(sub(T,scale(Np,R))),ix:i});const m=mer(x+dt/2),b=mer(x+dt);ph+=dt*(cut.p+4*m.p+b.p)/6;zz+=dt*(cut.z+4*m.z+b.z)/6;}
 const anchor=old[121*F/192],E=unit(anchor.T),N=anchor.N,J=cross(E,N),O=sub(anchor.P,N),reg=v=>add(O,add(scale(E,v[0]),add(scale(N,v[1]),scale(J,v[2]))));const L=[[],[]];
 const put=(p,n,tag,idx=-1)=>{for(let d=0;d<2;d++)L[d].push([...add(p,scale(n,d?R:-R)),tag,idx]);};
 const rigid=(p,n,tag)=>{const w=reg(p),nr=add(scale(E,n[0]),add(scale(N,n[1]),scale(J,n[2])));put(w,nr,tag);};
 for(const o of old)put(o.P,o.N,'old',o.ix);
 for(let i=Math.floor(311*F/384);i<=Math.ceil(348*F/384);i+=2){const o=old[i];for(const s of [.10,.30,.55,.805]){const p=rot(o.P,om*s);p[2]+=h*s;put(p,rot(o.N,om*s),'wide',i);}}
 const ax=rad=>[0,Math.cos(rad),Math.sin(rad)];
 for(const x of Rfixed(0,360,0,73)){const rad=deg(x),cs=Math.cos(rad),sn=Math.sin(rad);
   rigid([0,cs,sn],[0,cs,sn],'waist'); const beta=(x>=58&&x<=260)?-12.0:(x>=53&&x<=265?-10:(x>=48&&x<=273?77:(x>=30&&x<=292?83:86)));
   for(let t=beta;t<90.25;t+=5){const b=deg(Math.min(t,90)),n=[-Math.sin(b),Math.cos(b)*cs,Math.cos(b)*sn];rigid(add([-2.22574,0,0],scale(n,1.23026)),n,'south');}
   if(x>=58&&x<=260){let z=0;for(let i=0;i<=30;i++){const val=1.98*i/30,H=Math.cosh(val/Math.sqrt(10)),G=Math.sinh(val/Math.sqrt(10))/Math.sqrt(10),Zp=Math.sqrt(1-G*G);if(i)z+=1.98/30*Zp;rigid([-z,H*cs,H*sn],[G,Zp*cs,Zp*sn],'neck');}}
   if(x>=86&&x<=224){for(let i=0;i<=12;i++){const t=pi*i/24,ct=Math.cos(t),st=Math.sin(t),n=[-sn*st,cs,sn*ct];rigid(add([2*st,0,2-2*ct],n),n,'elbow');}}
   for(let y=(x>=84&&x<=226?0:89.375);y<=90.00001;y+=5){const t=deg(y),n=[-sn*Math.cos(t),cs*Math.cos(t),Math.sin(t)];rigid(add([2,0,2],n),n,'north');}
 }
 const P=[-1.6,.2,4.2],Q=[2,0,2],u=unit(sub(P,Q)),a=len(sub(P,Q))/2,midpoint=scale(add(P,Q),.5),vv=unit(sub([0,1,0],scale(u,u[1]))),v=add(scale(vv,Math.cos(.14)),scale(cross(vv,u),Math.sin(.14))),B=cross(v,u);
 for(let y=0;y<=155;y+=1.25){const t=deg(y),T=add(scale(u,Math.sin(t)),scale(v,Math.cos(t))),W=cross(T,B),C=add(midpoint,scale(W,a));for(let j=279;j<=291;j+=2){const z=deg(j),nn=add(scale(B,Math.cos(z)),scale(W,Math.sin(z)));rigid(add(C,nn),nn,'ribbon');}}
 for(let y=155;y<=180;y+=2.5){const t=deg(y),T=add(scale(u,Math.sin(t)),scale(v,Math.cos(t))),W=cross(T,B),C=add(midpoint,scale(W,a));for(let j=0;j<360;j+=7.5){const z=deg(j),nn=add(scale(B,Math.cos(z)),scale(W,Math.sin(z)));rigid(add(C,nn),nn,'band');}}
 for(let y=0;y<=90;y+=7.5)for(let j=0;j<360;j+=10){const b=deg(y),z=deg(j),n=add(scale(v,-Math.sin(b)),scale(add(scale(B,Math.cos(z)),scale(u,Math.sin(z))),Math.cos(b)));rigid(add(P,n),n,'third');}
 return {h,om,old,L};});
}


function sample(d,F,R=.866,storeMax=9){const id=88,Ffrac=192,a=.9,H=profile(d.h),p=d.old[id*F/Ffrac],n=p.N,A=p.A,U=[A[1]*n[2]-A[2]*n[1],A[2]*n[0]-A[0]*n[2],A[0]*n[1]-A[1]*n[0]],co=Math.cos(Math.PI/60),si=Math.sin(Math.PI/60),E=A.map((x,j)=>co*x+si*U[j]),e=A.map((x,j)=>-si*x+co*U[j]),C=p.P.map((x,j)=>x-a*n[j]);const q0=(1+R/.87)/2;
let min=1e9,maxD=0,which=null,where=null,near=1e9,types={};for(let k=0;k<2;k++)for(let j=0;j<d.L[k].length;j++){const p=d.L[k][j],q=d.L[1-k][j],x=p[0]*q0+q[0]*(1-q0)-C[0],y=p[1]*q0+q[1]*(1-q0)-C[1],z=p[2]*q0+q[2]*(1-q0)-C[2],xx=x*e[0]+y*e[1]+z*e[2],yy=x*n[0]+y*n[1]+z*n[2],zz=x*E[0]+y*E[1]+z*E[2],r=a+(k?-R:R),sd=signedDistance(H,xx,yy),v=Math.hypot(zz,sd-r)-2*R;
 if(!k&&d.h===-.245){for(const v of H)maxD=Math.max(maxD,Math.hypot(zz,Math.hypot(xx-v[0],yy-v[1])+a-R));}
 if(p[3]==='old'&&p[4]===id*F/Ffrac)continue;types[p[3]]=Math.min(types[p[3]]??100,v);
 const gap=p[3]==='old'?Math.min(1,(4*Math.sin(Math.PI*(p[4]/F-id/Ffrac)))**2):1;
 if(v<min){min=v;which=[k,p[3],p[4]];}if(v/gap<near){near=v/gap;where=[k,p[3],p[4]];}}
 return {h:d.h,min,near,maxD,which,where,vertices:H.length,types};}

function checkSamples(count=81,F=768){
 const out=[];
 for(let i=0;i<count;i+=4){const hs=Array.from({length:Math.min(4,count-i)},(_,k)=>-.245+1.802*(i+k)/(count-1));
  if(i+hs.length===count)hs[hs.length-1]=1.557;
  for(const d of clouds(F,hs))out.push(sample(d,F));
 }
 const first=out[0],last=out[out.length-1],least=out.reduce((x,y)=>x.near<=y.near?x:y);
 return {count,F,radius:.866,first,last,least};
}
if(require.main===module)console.log(JSON.stringify(checkSamples(),null,2));
module.exports={clouds,sample,checkSamples};

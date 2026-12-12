'use strict';
const params={"radius":[53,25],"requiredRoll":[143,200],"maxInitialDiameter":[357,50],"anchor":[1,2],"poseDenominator":1000000,"poses":[[1089893,1267159,-1737917,-175800,816910,-549320],[1052243,1226752,-1580263,-275179,826989,-490271],[1129942,981067,-1319893,-330364,812028,-481115],[1406167,729490,-1032600,-377657,791601,-480358],[1598318,611902,-821407,-434294,767445,-471610],[1703663,522645,-683820,-499160,765917,-405228],[1814202,447628,-583657,-556273,785623,-270843],[1808685,403584,-538472,-592861,785093,-179292],[1780064,463089,-549152,-563480,805723,-182485],[1736383,531387,-566429,-529202,823717,-203557],[1688553,573134,-568206,-514562,834631,-196511],[1641762,588228,-557403,-515430,837249,-182609],[1602478,609973,-549021,-513630,845740,-144600],[1550629,636845,-535194,-508818,852562,-119339],[1518456,608751,-498545,-532276,842326,-84665],[1462674,639648,-483094,-527011,848702,-44319],[1392021,658497,-462448,-522467,852060,-31969],[1336048,650828,-438316,-533239,845901,-10414],[1279178,664786,-410755,-530491,847568,14436],[1214738,672890,-375865,-531388,846192,39831],[1155681,633126,-334534,-551735,832465,50894],[1086242,678505,-304517,-532797,841778,86819],[1047877,605425,-254978,-567055,817464,101004],[998167,563426,-212568,-586996,802635,105889],[937428,558456,-159744,-589709,801134,102117],[919025,393988,-101131,-662732,741799,102568],[873898,370972,-67971,-672989,730818,113976],[816637,343134,-29915,-687038,718753,106646],[765986,253796,11065,-753079,651723,90161],[700519,383225,93121,-860033,502117,90680],[604487,521712,196816,-946260,310433,90680],[459058,653340,308988,-993390,70375,90680],[224478,750017,434305,-972743,-211226,95676]],"taperLow":[1,5],"taperFlat":[7,25],"taperLength":[3,1],"preservedSites":[6,9,10,11,26],"frame":[[199540,0],[19195,-41385],[-11182,-35600],[-9457,-10713],[-6742,-2219],[-836,-2103]]};
function outwardGeometry(){const err=32*Number.EPSILON,down=x=>x-err*(1+Math.abs(x)),up=x=>x+err*(1+Math.abs(x)),out=(l,h)=>[down(l),up(h)],I=(l,h=l)=>[l,h],Q=(a,b)=>out(a/b,a/b),add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>out(a[0]-b[1],a[1]-b[0]),neg=a=>[-a[1],-a[0]],mul=(a,b)=>{const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];return out(Math.min(p,q,r,s),Math.max(p,q,r,s));},div=(a,b)=>{if(b[0]*b[1]<=0)throw Error('division by zero');return mul(a,out(1/b[1],1/b[0]));},sq=a=>[a[0]*a[1]<=0?0:down(Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))],scale=(a,k)=>k>=0?out(a[0]*k,a[1]*k):out(a[1]*k,a[0]*k),root=a=>{if(a[1]<0)throw Error('negative radicand');const l=Math.max(0,a[0]),h=Math.max(l,a[1]),v=Math.max(0,down(Math.sqrt(l))),w=up(Math.sqrt(h));if(v>0&&v*v*(1+4*Number.EPSILON)>l||w*w*(1-4*Number.EPSILON)<h)throw Error('square root under-expansion');return[v,w];};return{I,Q,one:I(1),zero:I(0),pi:[3.1415926535897927,3.1415926535897936],add,sub,neg,mul,div,sq,scale,root};}

function certifyFullDistanceFromReturn(g,params,N=1024,H=256,i0=0,i1=H){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(a[0],-a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
 function rootAt(j){
   if(j===0)return {x:zero,om:one};
   const d=2n**40n,J=BigInt(j),H0=BigInt(H);
   function s(x){const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);}
   let a=0n,b=d*2n/5n+1n;while(b-a>1n){const x=(a+b)/2n;if(s(x)>0n)a=x;else b=x;}
   const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));return{x,om};
 }
 for(let j=0;j<half;j++){const w=[scale(dt,j)[0],scale(dt,j+1)[1]],c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh)));grid.push({c,s,sh,ch,rr,E,K});}


 if(N%64||H%32)throw Error('station/pose grid');
 const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),norm=a=>root(a.map(sq).reduce(add)),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]))),a=Q(...params.radius),anchor=N/2,wi=[],tw=Q(2,5),pow7=x=>mul(x,mul(sq(x),sq(sq(x)))),twist=x=>mul(tw,pow7(x)),den=params.poseDenominator;
 function clamp01(x){return [Math.max(0,Math.min(1,x[0])),Math.max(0,Math.min(1,x[1]))];}
 function blend(t){const k=t[0]<=0?zero:I(t[0]),hi=t[1]>=1?one:I(t[1]);const value=x=>mul(mul(x,sq(x)),add(I(10),mul(x,sub(scale(x,6),I(15)))));return [value(k)[0],value(hi)[1]];}
 for(let j=0;j<N;j++){const low=Q(j*72,N),high=Q((j+1)*72,N),x=hull(low,high);let prod=one;for(let k of params.preservedSites){let d=1e5;for(let n=-1;n<=2;n++){let d0=sub(x,I(k+36*n));d=Math.min(d,loabs(d0));}const v=clamp01(div(sub(I(d),Q(7,25)),I(3)));prod=mul(prod,blend(v));}wi[j]=sub(one,mul(Q(4,5),prod))[1];}
 const bad=new Set();const budget={pitchRanges:[i0,i1,H],stations:N,proven:0,unresolved:0,first:[],separationFloor:100,bestCellLower:100};
 for(let jh=i0;jh<i1;jh++){
 const h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),ra=rootAt(jh),rb=rootAt(jh+1),om=hull(ra.om,rb.om),xx=hull(ra.x,rb.x),local=[];
 function mer(m){const {c,sh,ch,rr,E,K}=m,gap=sub(E,sq(h)),rad=div(root(gap),om),rp=div(mul(rr,c),mul(om,root(gap))),dd=sub(K,sq(rp)),slope=root(mul(div(E,gap),I(Math.max(0,dd[0]),Math.max(0,dd[1])))),flag=add(sh,mul(xx,ch)),v=flag[0]>=0?slope:flag[1]<=0?neg(slope):[-slope[1],slope[1]],u=sub(mul(P,ch),div(mul(h,v),E));return{rad,rp,v,u};}
 for(let j=0;j<half;j++){const m=mer(grid[j]);local[j]=m;local[j+half]={rad:m.rad,rp:m.rp,v:neg(m.v),u:neg(m.u)};}
 const values=[];
 for(let dir of [-1,1]){let U=zero,Z=zero;for(let k=0;k<half;k++){let j=(N+anchor+(dir<0?-1-k:k))%N,m=local[j],len=dir<0?neg(dt):dt,span=dir<0?[-dt[1],0]:[0,dt[1]];values[j]=[add(U,mul(span,m.u)),add(Z,mul(span,m.v))];U=add(U,mul(len,m.u));Z=add(Z,mul(len,m.v));}}

 function row(j){const ix=j*32,k=Math.min(31,Math.floor(ix/H)),b=ix-H*k;return params.poses[k].map((v,i)=>Q(v*(H-b)+b*params.poses[k+1][i],H*den));}
 const left=row(jh),right=row(jh+1),vals=left.map((n,i)=>hull(n,right[i])),center=vals.slice(0,3),axis=vals.slice(3),normAxis=norm(axis),t=axis.map(x=>div(x,normAxis));
 const criterion=Q(143,100)[1],cache=new Map();function angular(s){if(cache.has(s))return cache.get(s);const a=mul(om,I(s)),x=[trig(a,true),trig(a,false)];cache.set(s,x);return x;}
 for(let j=0;j<N;j++){const m=local[j],uv=values[j],addTw=twist(j<half?grid[j].sh:neg(grid[j-half].sh)),ux=add(uv[0],addTw),an=mul(om,ux),ca=trig(an,true),sa=trig(an,false),wid=mul(P,Q(Math.min(32,Math.ceil(wi[j]*32)),32))[1];
 function check(sl,sr,level){const sm=I((sl+sr)/2),pair=angular(sm[0]),cc=pair[0],ss=pair[1],u=add(sm,ux),co=sub(mul(cc,ca),mul(ss,sa)),sn=add(mul(ss,ca),mul(cc,sa)),D=[sub(mul(m.rad,co),center[0]),sub(mul(m.rad,sn),center[1]),sub(add(uv[1],mul(h,u)),center[2])],ax=dot(D,t),rr=norm(cross(D,t)),sep=root(add(sq(ax),sq(sub(a,rr)))),rem=mul(grid[j%half].rr,I(Math.max(sm[1]-sl,sr-sm[0])+1e-15)),lb=sub(sep,rem)[0];
 if(lb>criterion){budget.proven++;budget.separationFloor=Math.min(budget.separationFloor,lb);return;}if(level>=5){bad.add(jh);budget.unresolved++;budget.bestCellLower=Math.min(budget.bestCellLower,lb);if(budget.first.length<5)budget.first.push([jh,j,sl,sr,lb]);return;}const mid=(sl+sr)/2;check(sl,mid,level+1);check(mid,sr,level+1);}
 for(let k=0;k<4;k++)check(-wid+2*wid*k/4-1e-15,-wid+2*wid*(k+1)/4+1e-15,0);
 }
 }budget.missingPitches=[...bad];return budget;}

function verifyNewInitialReturn(g,params,N=8192){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,fourpi=scale(pi,4),hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],loabs=a=>Math.max(0,a[0],-a[1]);
 const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),norm=a=>root(a.map(sq).reduce(add)),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]))),a=Q(...params.radius),anchor=N/2,wi=[],tw=Q(2,5),pow7=x=>mul(x,mul(sq(x),sq(sq(x)))),twist=x=>mul(tw,pow7(x)),den=params.poseDenominator;
 function clamp01(x){return [Math.max(0,Math.min(1,x[0])),Math.max(0,Math.min(1,x[1]))];}
 function blend(t){const k=t[0]<=0?zero:I(t[0]),hi=t[1]>=1?one:I(t[1]);const value=x=>mul(mul(x,sq(x)),add(I(10),mul(x,sub(scale(x,6),I(15)))));return [value(k)[0],value(hi)[1]];}
 for(let j=0;j<N;j++){const low=Q(j*72,N),high=Q((j+1)*72,N),x=hull(low,high);let prod=one;for(let k of params.preservedSites){let d=1e5;for(let n=-1;n<=2;n++){let d0=sub(x,I(k+36*n));d=Math.min(d,loabs(d0));}const v=clamp01(div(sub(I(d),Q(7,25)),I(3)));prod=mul(prod,blend(v));}wi[j]=sub(one,mul(Q(4,5),prod))[1];}

 const c=params.poses[0].map(x=>Q(x,den)),axis=c.slice(3),t=axis.map(x=>div(x,norm(axis))),O=c.slice(0,3),Dcap=Q(714,100),goal=Q(143,100);let dlow=10,dhi=0,leaves=0,uncertain=0,roots=0,signs=[],diskOutside=0,offPlane=0;
 function mer(w){const sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),sw=trig(w,false),cw=trig(w,true),rr=add(r0,sw),u=add(mul(scale(P,2),sh),twist(sh)),z=neg(mul(scale(B,2),add(one,ch))),du=mul(add(P,mul(Q(7,5),mul(sq(sh),sq(sq(sh))))),ch);return{rr,u,z,cw,du,sh};}
 function sample(s,m){const phi=add(s,m.u),cs=trig(phi,true),sn=trig(phi,false),v=[sub(mul(m.rr,cs),O[0]),sub(mul(m.rr,sn),O[1]),sub(m.z,O[2])],ax=dot(v,t),rr=norm(cross(v,t));return{near:root(add(sq(ax),sq(sub(a,rr)))),far:root(add(sq(ax),sq(add(a,rr)))),ax,rr,cs,sn};}
 for(let j=0;j<N;j++){const l=scale(dt,j),r=scale(dt,j+1),w=hull(l,r),m=mer(w),wid=mul(P,I(wi[j]))[1];
 function ck(low,high,n){const s=I((low+high)/2),d=sample(s,m),er=mul(m.rr,I((high-low)/2+1e-14)),lo=sub(d.near,er)[0],hi=add(d.far,er)[1];if(lo>goal[1]&&hi<Dcap[0]){dlow=Math.min(dlow,lo);dhi=Math.max(dhi,hi);leaves++;return;}if(n===14){uncertain++;return;}const mid=(low+high)/2;ck(low,mid,n+1);ck(mid,high,n+1);}
 ck(-wid,wid,0);const ray=sample(zero,m);if(ray.ax[0]>0||ray.ax[1]<0){offPlane++;continue;}if(ray.rr[0]>a[1]){diskOutside++;continue;}if(ray.rr[1]>=a[0])throw Error('disk edge');const pq=sample(zero,mer(l)).ax,pp=sample(zero,mer(r)).ax;
 const T=[sub(mul(m.cw,ray.cs),mul(mul(m.rr,m.du),ray.sn)),add(mul(m.cw,ray.sn),mul(mul(m.rr,m.du),ray.cs)),mul(B,m.sh)],ds=dot(t,T);if(ds[0]*ds[1]<=0||pq[0]*pq[1]<=0||pp[0]*pp[1]<=0)throw Error('disk transversality');if(pq[0]*pp[0]<0){roots++;signs.push({j,positive:ds[0]>0});}}
 if(uncertain||roots!==1)throw Error('initial missing '+uncertain+' roots '+roots);return{leaves,dlow,dhi,roots,signs,diskOutside,offPlane,N};
}

function certifyWidenedLastCircleChord(g,params,N=36864,H=1){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(a[0],-a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
 function rootAt(j){
   if(j===0)return {x:zero,om:one};
   const d=2n**40n,J=BigInt(j),H0=BigInt(H);
   function s(x){const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);}
   let a=0n,b=d*2n/5n+1n;while(b-a>1n){const x=(a+b)/2n;if(s(x)>0n)a=x;else b=x;}
   const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));return{x,om};
 }

 const {x,om}=rootAt(1),h=Q(5,4),start=N/2,last=111*N/128,dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add),norm=a=>root(a.map(sq).reduce(add)),cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3]))),pose=params.poses[32].map(v=>Q(v,params.poseDenominator)),axis=pose.slice(3),axn=norm(axis),a=Q(...params.radius),axisng=axis.map(v=>div(v,axn));
 function mer(w){const c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh))),gap=sub(E,sq(h)),rad=div(root(gap),om),rp=div(mul(rr,c),mul(om,root(gap))),def=sub(K,sq(rp)),vl=root(mul(div(E,gap),I(Math.max(0,def[0]),Math.max(0,def[1])))),fl=add(sh,mul(x,ch)),v=fl[0]>0?vl:fl[1]<0?neg(vl):[-vl[1],vl[1]],u=sub(mul(P,ch),div(mul(h,v),E));return{rad,v,u,sh};}
 let U=zero,Z=zero;for(let j=start;j<last;j++){let m=mer(hull(scale(dt,j),scale(dt,j+1)));U=add(U,mul(dt,m.u));Z=add(Z,mul(dt,m.v));}
 const m=mer(scale(dt,last)),st=add(U,mul(Q(2,5),mul(m.sh,mul(sq(m.sh),sq(sq(m.sh)))))),ang=mul(om,st),d=[sub(mul(m.rad,trig(ang,true)),pose[0]),sub(mul(m.rad,trig(ang,false)),pose[1]),sub(add(Z,mul(h,st)),pose[2])],ax=dot(d,axisng),rho=norm(cross(d,axisng)),chord=root(add(sq(ax),sq(add(rho,a))));return{target:[111,128,0],N,terminalMixedChord:chord};
}

function checkInitialWidenedScrewSelf(g,params){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),twopi=scale(pi,2),fourpi=scale(pi,4);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const strong=Q(73,100),L=Q(7,20),B=Q(8,5),p=Q(7,20),r0=Q(12,5),tw=Q(2,5),rw=3.1,rnw=3.6;const cacheW=new Map();
 function mer(v){if(cacheW.has(v))return cacheW.get(v);const w=scale(fourpi,v),c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),r=add(r0,s),vel=mul(B,sh),u=mul(p,ch),U=add(mul(scale(p,2),sh),mul(tw,mul(sh,mul(sq(sh),sq(sq(sh)))))),Z=mul(scale(B,2),sub(one,ch)),K=add(sq(c),sq(vel)),norm=root(K);const m={c,s,r,vel,u,U,Z,nr:neg(div(vel,norm)),nz:div(c,norm)};cacheW.set(v,m);return m;}
let oldSelfLeaves=0,oldNearLeaves=0,oldFail=0,sourceFocus=0;
 for(let j=0;j<16384;j++){const w=scale(fourpi,(j+.5)/16384),er=div(fourpi,I(32768)),s=trig(w,false),c=trig(w,true),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true);const expand=(q,e)=>[Math.max(-1,sub(q,e)[0]),Math.min(1,add(q,e)[1])],C=expand(c,er),S=expand(s,er),Sh=expand(sh,div(er,I(2))),Ch=expand(ch,div(er,I(2))),v=mul(B,Sh),D=add(sq(C),sq(v)),q=add(mul(mul(div(B,I(2)),Ch),C),mul(v,S)),cur=div(I(Math.max(-q[0],q[1])),mul(D,root(D)));
 sourceFocus=Math.max(sourceFocus,mul(strong,cur)[1]);}
 function samePair(x0,x1,y0,y1,depth){const p=(x0+x1)/2,q=(y0+y1)/2,rem=(x1-x0+y1-y0)/2,dd=Math.abs(p-q),cycle=Math.min(dd,1-dd);
 if(scale(fourpi,cycle+rem)[1]<.54){oldNearLeaves++;return;}const u=mer(p),v=mer(q),uz=sub(u.U,v.U),dist=I(Math.max(0,sub(I(Math.max(0,uz[0],-uz[1])),scale(L,2))[0])),co=trig(dist,true),er=add(mul(scale(fourpi,(x1-x0)/2),add(I(rw),scale(strong,rnw))),scale(scale(fourpi,(y1-y0)/2),rw));let ok=true;
 for(let sig of [-1,1]){const sr=scale(strong,sig),rc=add(u.r,mul(sr,u.nr)),zc=add(u.Z,mul(sr,u.nz)),D=add(add(sq(sub(rc,v.r)),sq(sub(zc,v.Z))),scale(mul(mul(rc,v.r),sub(one,co)),2));if(sub(root(D),er)[0]<=strong[1])ok=false;}
 if(ok){oldSelfLeaves++;return;}if(depth>34){oldFail++;return;}if(x1-x0>=y1-y0){samePair(x0,p,y0,y1,depth+1);samePair(p,x1,y0,y1,depth+1);}else{samePair(x0,x1,y0,q,depth+1);samePair(x0,x1,q,y1,depth+1);}}
 for(let i=0;i<16;i++)for(let j=0;j<16;j++)samePair(i/16,(i+1)/16,j/16,(j+1)/16,0);
 if(oldFail||sourceFocus>=1)throw Error('source roll '+oldFail+' '+sourceFocus);
return {strong,oldSelfLeaves,oldNearLeaves,oldFail,sourceFocus};}

function verifyAllScrewFocal(g,N=1536,H=192,i0=0,i1=H,retain=null){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(-a[0],a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
 function rootAt(j){
   if(j===0)return {x:zero,om:one};
   const d=2n**40n,J=BigInt(j),H0=BigInt(H);
   function s(x){const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);}
   let a=0n,b=d*2n/5n+1n;while(b-a>1n){const x=(a+b)/2n;if(s(x)>0n)a=x;else b=x;}
   const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));return{x,om};
 }

 const smooth=(function buildMeridianPolynomial(g,h,om,peak){
const{I,one,zero,add,sub,mul,div,sq,scale,root,neg}=g;
const polyAdd=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||zero,b[i]||zero)),polySub=(a,b)=>polyAdd(a,b.map(neg)),cp=(v,a)=>a.map(z=>mul(v,z)),convolve=(a,b)=>{let bq=Array.from({length:a.length+b.length-1},()=>zero);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)bq[i+j]=add(bq[i+j],mul(a[i],b[j]));return bq;};
const B=[one,zero,one],A=[one,zero,I(-1)],P=[I(12),I(-10),I(12)],X2=convolve(A,A),P2=convolve(P,P),D=polySub(P2,cp(scale(sq(h),25),convolve(B,B))),M=polyAdd(cp(I(25),X2),cp(I(64),[zero,zero,...B])),W=polySub(cp(sq(om),convolve(D,M)),cp(I(25),convolve(P2,X2)));
function divideByRoot(poly){let out=Array(poly.length-1);out[out.length-1]=poly.at(-1);for(let j=out.length-2;j>=0;j--)out[j]=add(poly[j+1],mul(peak,out[j+1]));return out;}
const Q=divideByRoot(divideByRoot(W));return {Q,evaluate(w){const{sh:s,ch:c,s:sw,c:cw}=w,t=neg(s),n=Q.length-1,S=[one],C=[one];for(let i=1;i<=n;i++){S.push(mul(t,S.at(-1)));C.push(mul(c,C.at(-1)));}let F=zero,Fa=zero,Fb=zero;for(let i=0;i<=n;i++){F=add(F,mul(Q[i],mul(S[i],C[n-i])));if(i>0)Fa=add(Fa,scale(mul(Q[i],mul(S[i-1],C[n-i])),i));if(i<n)Fb=add(Fb,scale(mul(Q[i],mul(S[i],C[n-i-1])),n-i));}
const P=add(I(12),scale(sw,5)),Dp=sub(sq(P),scale(sq(h),25)),dP=scale(cw,5),factor=div(P,mul(scale(om,5),Dp)),groot=root(F),fd=mul(factor,sub(div(dP,P),div(scale(mul(P,dP),2),Dp))),dF=scale(add(mul(Fa,neg(c)),mul(Fb,neg(s))),.5),B=add(s,mul(peak,c)),dB=scale(sub(c,mul(peak,s)),.5),v=mul(mul(factor,B),groot),vd=add(add(mul(mul(fd,B),groot),mul(mul(factor,dB),groot)),mul(mul(factor,B),div(dF,scale(groot,2))));return{v,vd,F};}}}),R=Q(143,200);
 const rows=[];for(let j=0;j<N/2;j++){const w=[scale(dt,j)[0],scale(dt,j+1)[1]],c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),r=add(r0,s),E=sq(r),K=add(sq(c),mul(sq(B),sq(sh))),Kp=add(scale(mul(c,s),-2),mul(sq(B),mul(sh,ch))),Gauss=neg(div(sub(mul(neg(s),K),scale(mul(c,Kp),.5)),mul(r,sq(K))));rows.push({c,s,sh,ch,r,E,K,Gauss});}
 const failCells=[],failed=new Map();if(retain)for(let [ti,wi] of retain) {for(let a=0;a<2;a++){const k=2*ti+a;let arr=failed.get(k);if(!arr){arr=[];failed.set(k,arr);}arr.push(2*wi,2*wi+1);}}let actual=0,maxAccepted=0;let max=0,positive=0,minF=1e100,worst=null;for(let jh=i0;jh<i1;jh++){const ra=rootAt(jh),rb=rootAt(jh+1),h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),om=hull(ra.om,rb.om),x=hull(ra.x,rb.x),P=smooth(g,h,om,x);
 for(let j of (retain?(failed.get(jh)||[]):rows.keys())){actual++;const w=rows[j],{v,vd,F}=P.evaluate(w),gap=sub(w.E,sq(h)),rr=div(root(gap),om),rp=div(mul(w.r,w.c),mul(om,root(gap))),rpp=div(sub(mul(mul(w.r,neg(w.s)),gap),mul(sq(h),sq(w.c))),mul(mul(om,gap),root(gap))),norm=root(mul(w.E,w.K)),q=mul(om,rr),b00=div(mul(mul(om,sq(q)),v),norm),b01=neg(div(mul(mul(h,om),sq(rp)),norm)),b11=div(mul(q,sub(mul(rp,vd),mul(v,rpp))),norm),G=add(sq(rp),sq(v)),E=w.E,ff=mul(h,v),tr=div(sub(add(mul(E,b11),mul(G,b00)),scale(mul(ff,b01),2)),mul(w.E,w.K)),dis=sub(sq(tr),scale(w.Gauss,4)),mu=mul(scale(R,.5),add(I(abs(tr)),root(I(Math.max(0,dis[0]),Math.max(0,dis[1])))))[1];if(mu>max){max=mu;worst=[jh,j];}minF=Math.min(minF,F[0]);if(mu>=.95){positive++;failCells.push([jh,j]);}else maxAccepted=Math.max(maxAccepted,mu);}
 }return{H,N,pitchRange:[i0,i1],cells:actual,acceptedMax:maxAccepted,failCells,minimumQuotient:minF,maximumFocalFraction:max,unresolved:positive,worst};}

function certifyObliqueControlAxes(g,params){
 const {I,Q,one,zero,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),twopi=scale(pi,2),R=Q(...params.requiredRoll),a=Q(...params.radius),q=Q(1,16);
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const ids=[131,52,176,80,18,162],rows=[];let peak=0,minPositive=1e9,minNegative=1e9;
 function angle(w){let v=w,d=one;for(let k=0;k<params.frame.length;k++){const c=Q(params.frame[k][0],1e5),s=Q(params.frame[k][1],1e5),cw=trig(scale(w,k),true),sw=trig(scale(w,k),false);v=add(v,add(mul(c,cw),mul(s,sw)));d=add(d,scale(sub(mul(s,cw),mul(c,sw)),k));}return{v,d};}
 for(let id of ids){const w=mul(twopi,Q(id,192)),c=trig(w,true),s=trig(w,false),{v}=angle(w),cb=trig(v,true),sb=trig(v,false),V=[sub(mul(sb,c),mul(q,s)),add(mul(sb,s),mul(q,c)),neg(cb)];rows.push([...V,neg(mul(mul(a,s),cb)),mul(mul(a,c),cb),mul(a,q)]);}
 function determinant(M){if(M.length===1)return M[0][0];let r=zero;for(let k=0;k<M.length;k++){const x=mul(M[0][k],determinant(M.slice(1).map(l=>l.filter((z,i)=>i!==k))));r=k%2?sub(r,x):add(r,x);}return r;}
 const det=determinant(rows);if(det[0]<=0&&det[1]>=0)throw Error('unresolved moment rank');const mu=div(a,R);
 for(let i=0;i<16384;i++){const w=[scale(twopi,i/16384)[0],scale(twopi,(i+1)/16384)[1]],{v,d}=angle(w),c=trig(v,true),y=sub(mul(sq(q),c),scale(mul(q,d),2)),normT=I(Math.max(-add(neg(c),y)[0],add(neg(c),y)[1])),dif=sub(neg(c),y),foc=div(mul(R,add(normT,root(add(sq(dif),scale(sq(d),4))))),scale(a,2));peak=Math.max(peak,foc[1]);
 for(let sig of [-1,1]){const d1=add(mu,scale(neg(c),sig)),d2=add(mu,scale(y,sig)),off=scale(d,sig),deter=sub(mul(d1,d2),sq(off)),den=add(add(d2,scale(mul(q,off),2)),mul(sq(q),d1)),width=div(deter,den)[0];if(sig===-1)minPositive=Math.min(minPositive,width);else minNegative=Math.min(minNegative,width);}}
 if(peak>=1||minNegative<=0||minPositive<=0)throw Error('no common focal-control interval');return{turnSites:ids,denominator:192,obliqueRulingSlope:[1,16],sixBySixMomentDeterminant:det,obliqueFocalFractionUpper:peak,uniformNegativeControlMagnitude:minNegative,uniformPositiveControlMagnitude:minPositive,angleCells:16384};
}
function completeFocal(g){let parents=null,levels=[];for(let i=0;i<6;i++){const H=192*(2**i),N=2048*(2**i),r=verifyAllScrewFocal(g,N,H,0,H,parents);parents=r.failCells;delete r.failCells;levels.push(r);if(!parents.length)return {levels,unresolved:0};}throw Error('incomplete focal cover');}
function proof(){
 const g=outwardGeometry(),all=[];
 function price(N,H,start,end){const q=certifyFullDistanceFromReturn(g,params,N,H,start,end);all.push(q);return q;}
 for(let i=0;i<32;i++){
  const q=price(1024,256,8*i,8*i+8);if(!q.unresolved)continue;
  const r=price(2048,512,16*i,16*i+16);if(!r.unresolved)continue;
  let a=-1,b=-1;const runs=[];for(const j of r.missingPitches){if(j!==b){if(a>=0)runs.push([a,b]);a=j;}b=j+1;}if(a>=0)runs.push([a,b]);
  for(const [l,h] of runs){const v=price(4096,1024,2*l,2*h);if(!v.unresolved)continue;
    let p=-1,e=-1;const again=[];for(const j of v.missingPitches){if(j!==e){if(p>=0)again.push([p,e]);p=j;}e=j+1;}if(p>=0)again.push([p,e]);for(const [lo,hi] of again){const x=price(8192,2048,2*lo,2*hi);if(x.unresolved)throw Error('unresolved last pitch block');}
  }
 }
 const strict=verifyNewInitialReturn(g,params,8192),final=certifyWidenedLastCircleChord(g,params,36864),self=checkInitialWidenedScrewSelf(g,params),full=completeFocal(g),control=certifyObliqueControlAxes(g,params);if(strict.dhi>=7.14||strict.dlow<=1.43||final.terminalMixedChord[0]<=7.7552||self.oldFail||full.unresolved||control.obliqueFocalFractionUpper>=1)throw Error('incomplete geometry');
 return {strict,final,self,full,control,all};
}
if(require.main===module)console.log(JSON.stringify(proof(),null,2));
module.exports={proof};

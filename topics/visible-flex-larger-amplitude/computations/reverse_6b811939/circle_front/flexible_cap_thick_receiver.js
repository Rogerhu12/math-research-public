'use strict';
// R1421, K0=1, fixed extended material radius 217/500 > 13/30.
// Directed integer arithmetic. Every cell passes four strict inequalities.
const bits=64n, unit=1n<<bits, one=[unit,unit],zero=[0n,0n];
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), ceil=(a,b)=>-floor(-a,b);
const rat=(a,b=1)=>[floor(BigInt(a)*unit,BigInt(b)),ceil(BigInt(a)*unit,BigInt(b))];
const rng=(a,b,d)=>[rat(a,d)[0],rat(b,d)[1]];
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(a,b){const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(z.reduce(min),unit),ceil(z.reduce(max),unit)];}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive interval denominator');return mul(a,[floor(unit*unit,b[1]),ceil(unit*unit,b[0])]);}
const sq=a=>a[0]>=0n||a[1]<=0n?mul(a,a):[0n,ceil(max(-a[0],a[1])**2n,unit)];
function isqrt(n){if(n<0n)throw Error('sqrt domain');if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2)),t;
 while((t=(x+n/x)>>1n)<x)x=t;return x;}
const rt=a=>[isqrt(a[0]*unit),isqrt(a[1]*unit)+1n], mid=a=>(a[0]+a[1])>>1n;
const R=rat(217,500),tau=rat(18,100),two=rat(2),three=rat(3),four=rat(4),o=rat(37,100);
const bounds=[[682,1765,1945],[751,1431,1432],[831,1216,1099],[930,1063,859],[1062,949,671],[1255,859,514],[1593,786,370]];
function material(a,t,r){const d=sq(r),k=sub(one,d),p=sq(t),den=add(one,p),cs=div(sub(one,p),den),sn=div(mul(two,t),den),
 x=mul(r,cs),y=mul(r,sn),e=div(one,a),tx=mul(a,x),ty=mul(e,y),g=add(sq(tx),sq(ty)),W=sub(k,g);
 if(W[0]<=0n)return null;const w=rt(W),h=add(mul(tx,x),mul(ty,y)),nx=div(mul(two,mul(w,tx)),k),ny=div(mul(two,mul(w,ty)),k),nz=sub(one,div(mul(two,g),k));
 return {d,k,g,w,h,x,y,e,nx,ny,nz};}
function geometry(a,r,t){
 const m=material(a,t,r);if(!m)return false;
 const {d,k,g,w,h,x,y,e,nx,ny,nz}=m,co=sub(two,div(mul(two,d),three)),cf=add(div(mul(four,h),three),div(mul(mul(two,tau),w),k)),
 ax=sub(co,mul(a,cf)),ay=sub(co,mul(e,cf));if(min(ax[0],ay[0])<=0n)return false;
 const z=add(sub(div(mul(four,sub(mul(sq(w),w),one)),mul(three,add(a,e))),mul(tau,nz)),o);
 const yx=mul(ax,x),yy=mul(ay,y),yz=sub(z,o);
 const support=add(add(mul(yx,nx),mul(yy,ny)),mul(add(yz,rat(3,4)),nz));
 return add(sq(z),add(sq(yx),sq(yy)))[1]<sq(rat(69,100))[0] &&
   yz[0]>rat(-68,100)[1] && support[0]>rat(9,100)[1];}
function rim(a,t,U,V,M){const m=material(a,t,R);if(!m)return false;
 const {nx,ny,nz}=m,b=add(nx,nz);
 return b[0]>0n&&sub(mul(U,b),nx)[0]>0n&&sub(mul(V,b),add(ny,mul(M,nx)))[0]>0n;}
function curved(a,x,v,U,V,M){
 const X=mul(x,U),Y=mul(v,sub(V,mul(M,X))),Z=sub(one,X),D=rt(add(sq(X),add(sq(Y),sq(Z))));
 const n=div(X,D),m=div(Y,D),z=div(Z,D),z1=add(one,z);if(z1[0]<=0n)return false;
 const d2=add(mul(two,z1),add(sq(div(n,a)),sq(mul(a,m))));
 return mul(mul(a,sq(d2)),mul(rt(d2),tau))[1]<mul(four,mul(z1,sq(z1)))[0];}
function proof(){
 const leaves=[0,0,0],depths=[0,0,0];
 for(let i=0;i<7;i++){const A=rng(10+i,11+i,10),[U,V,M]=bounds[i].map(n=>rat(n,1000));
 for(let j=0;j<3;j++){
 const box=j===0?[A,[0n,unit]]:j===1?[A,[0n,unit],[0n,unit]]:[A,[0n,R[1]],[0n,unit]];
 const ranges=box.map(v=>v[1]-v[0]);
 function rec(v,depth){let pass=false;try{pass=j===0?rim(v[0],v[1],U,V,M):j===1?curved(v[0],v[1],v[2],U,V,M):geometry(v[0],v[1],v[2]);}catch(e){if(!/sqrt domain|nonpositive interval/.test(e.message))throw e;}
 if(pass){leaves[j]++;depths[j]=Math.max(depths[j],depth);return;}if(depth>48)throw Error('unresolved '+i+' '+j+' '+JSON.stringify(v.map(x=>x.map(n=>Number(n)/Number(unit)))));
 let index=0;for(let d=1;d<v.length;d++)if((v[d][1]-v[d][0])*ranges[index]>(v[index][1]-v[index][0])*ranges[d])index=d;
 const old=v[index],m=mid(old);v[index]=[old[0],m];rec(v,depth+1);v[index]=[m,old[1]];rec(v,depth+1);v[index]=old;}
 rec(box,0);}
 }return {leaves,depths,extendedRadius:'217/500',tau:'.18',center:[0,0,'-.37'],offsetRadius:'<.69',southDisk:{centerZ:'-.75',radius:'.06',minCenterSupport:'>.09',offsetMinZ:'>-.68'}};}
module.exports={proof};if(require.main===module)console.log(JSON.stringify(proof()));
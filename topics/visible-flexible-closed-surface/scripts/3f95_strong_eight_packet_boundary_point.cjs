"use strict";
// Integer interval endpoint witness for the shaped eight-packet sphere.
// Independent of sampled quadrature, Cartesian spline refinements and the trigonometric library.
const D=10n**39n;
const fl=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),ce=(n,d)=>-fl(-n,d);
function q(n,d=1){n=BigInt(n);d=BigInt(d);return [fl(n*D,d),ce(n*D,d)]}
const z=q(0),one=q(1),add=(u,v)=>[u[0]+v[0],u[1]+v[1]],ng=u=>[-u[1],-u[0]],sub=(u,v)=>add(u,ng(v));
function mul(u,v){let a=[u[0]*v[0],u[0]*v[1],u[1]*v[0],u[1]*v[1]];return [fl(a.reduce((x,y)=>x<y?x:y),D),ce(a.reduce((x,y)=>x>y?x:y),D)]}
function div(u,v){if(v[0]<=0n)throw Error("positive denominator");return mul(u,[fl(D*D,v[1]),ce(D*D,v[0])])}
const sc=(v,n,d=1)=>mul(v,q(n,d)),sum=vs=>vs.reduce(add,z),sq=v=>mul(v,v);
function pow(v,n){let u=one;while(n-->0)u=mul(u,v);return u}
function isqrt(n){if(n<0n)throw Error("negative sqrt");if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)/2n;if(b>=a)return a;a=b}}
const rt=v=>[isqrt(v[0]*D),isqrt(v[1]*D)+1n],bigN=v=>Number(v)/Number(D);
function binary(x){const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,x,false);const n=a.getBigUint64(0,false),e=Number((n>>52n)&2047n)-1075;if(e>=0)throw Error("fraction expected");return q((n&((1n<<52n)-1n))+(1n<<52n),1n<<BigInt(-e))}
const conv=(p,v)=>{let r=Array.from({length:p.length+v.length-1},()=>z);p.forEach((a,i)=>v.forEach((b,j)=>{r[i+j]=add(r[i+j],mul(a,b))}));return r};
const evalP=(p,x)=>p.reduceRight((v,a)=>add(a,mul(v,x)),z),integ=p=>[z,...p.map((a,i)=>sc(a,1,i+1))],fact=n=>{let a=1n;for(let j=2;j<=n;j++)a*=BigInt(j);return a};
function moments(){
 const e=q(1,25),l=q(47,100),s=q(1,24);const lsoft=[z,z,z,s,sc(s,-1,2)],rsoft=lsoft.map(ng);rsoft[0]=one;
 const P=[lsoft,[q(1,48),q(23,24)],rsoft,[one]],W=[sc(mul(e,l),2),sc(l,46,25),sc(mul(e,l),2),q(6,100)];
 const m=Array.from({length:20},()=>z);
 P.forEach((p,i)=>{let a=[one];for(let j=0;j<m.length;j++){m[j]=add(m[j],mul(W[i],sum(a.map((v,n)=>sc(v,1,n+1)))));a=conv(a,p)}})
 const u=m.slice(0,-2).map((a,i)=>sc(sub(m[i+1],m[i+2]),4));return [m,u]
}
function ajet(x){
 const L=q(133,500),s=div(sub(x,q(27,250)),L),e=q(1,25),J=q(2877,12500);
 const b=[z,e,q(23,50),q(27,50),q(24,25),one],a=[[z,z,q(1875),q(-31250)],[one],[one,z,q(-1875,2),q(15625,2)],[q(-1)],[q(-1),z,q(1875),q(-31250)]];
 let aa,p0=z,v0=z;
 for(let j=0;j<5;j++){let t=integ(a[j]);t[0]=v0;let h=integ(t);h[0]=p0;const dur=sub(b[j+1],b[j]);if(s[0]>=b[j][0]&&s[1]<=b[j+1][1]){const u=sub(s,b[j]);aa=[sub(one,div(evalP(h,u),J)),ng(div(evalP(t,u),mul(L,J))),ng(div(evalP(a[j],u),mul(sq(L),J)))];break}p0=evalP(h,dur);v0=evalP(t,dur)}
 if(!aa)throw Error("x must lie strictly in a taper piece");
 let knots=[...Array(8).fill(z),...Array.from({length:7},(_,j)=>q(j+1,8)),...Array(8).fill(one)],cp=[...Array(4).fill(z),...[.025,.039,.114,.158,.264,.147,.160].map(binary),...Array(4).fill(z)];
 for(let d=0;d<3;d++){let k=7-d;let i=knots.findIndex(v=>v[0]>s[1])-1,a=cp.slice(i-k,i+1);
 for(let r=1;r<=k;r++)for(let j=k;j>=r;j--){let h=i-k+j,w=div(sub(s,knots[h]),sub(knots[h+k+1-r],knots[h]));a[j]=add(mul(sub(one,w),a[j-1]),mul(w,a[j]))}
 aa[d]=add(aa[d],div(a[k],pow(L,d)));
 cp=cp.slice(1).map((c,j)=>div(sc(sub(c,cp[j]),k),sub(knots[j+k+1],knots[j+1])));knots=knots.slice(1,-1);
 }return aa
}
function phasebasis(){let c=sc(add(one,rt(q(5))),1,4);for(let j=0;j<3;j++)c=rt(sc(add(one,c),1,2));const s=rt(sub(one,sq(c))),c3=mul(c,sub(sc(sq(c),4),q(3))),s3=mul(s,sub(q(3),sc(sq(s),4)));return [[one,z],[ng(s3),c3],[z,q(-1)],[ng(c3),ng(s3)]]}
function measured(x,yPacket,ct,st,M,phi){
 const [a,ap,app]=ajet(x),theta=q(83,2000),cos=phi.map(([r,i])=>sub(mul(ct,r),mul(st,i)));
 function integTrig(c,d,odd,m){const v=mul(theta,c);let w=z;for(let n=odd;n<=14;n+=2){if(n<d)continue;
 let h=div(mul(m[n],mul(pow(v,n),pow(a,n-d))),q(fact(n-d)));w=add(w,(n>>1)%2?ng(h):h)}
 let tail=div(pow(theta,15),q(fact(15-d)));return [w[0]-tail[1],w[1]+tail[1]]}
 let P=cos.map(c=>[0,1].map(odd=>M.map(mm=>[0,1,2].map(d=>integTrig(c,d,odd,mm)))));
 let den=[0,1,2].map(d=>sum(P.map(v=>v[0][1][d]))),num=[0,1,2].map(d=>sub(d===0?q(4):z,sum(P.map(v=>v[0][0][d]))));
 let b=div(num[0],den[0]),ba=div(sub(num[1],mul(b,den[1])),den[0]),baa=div(sub(sub(num[2],mul(b,den[2])),sc(mul(ba,den[1]),2)),den[0]);
 let g=[[z,z],[z,z],[z,z]],U=z,Ua=z;let seg=[[3,-1],[2,-1],[1,-1],[0,-1],...Array.from({length:yPacket},(_,j)=>[j,1])];
 for(let [j,sgn] of seg)for(let i=0;i<2;i++){let [m,h]=P[j][i],r=q(i?sgn:1,100);
 let dv=[add(m[0],mul(b,h[0])),sum([m[1],mul(b,h[1]),mul(ba,h[0])]),sum([m[2],mul(b,h[2]),sc(mul(ba,h[1]),2),mul(baa,h[0])])].map(v=>mul(r,v));
 U=add(U,mul(add(g[1][i],sc(dv[1],1,2)),dv[0]));
 Ua=sum([Ua,mul(add(g[2][i],sc(dv[2],1,2)),dv[0]),mul(add(g[1][i],sc(dv[1],1,2)),dv[1])]);
 dv.forEach((v,k)=>g[k][i]=add(g[k][i],v))}
 let V=[sub(sub(one,mul(app,U)),mul(sq(ap),Ua)),mul(ap,g[1][0]),mul(ap,g[1][1])];
 return sum(V.map(sq))
}
function run(n=11764,d=100000,y=2){
 const x=q(n,d),M=moments(),phi=phasebasis();let c=q(1,2);for(let i=0;i<3;i++)c=rt(sc(add(one,c),1,2));let s=rt(sub(one,sq(c)));
 const e1=measured(x,y,c,s,M,phi),e2=measured(x,y,ng(s),c,M,phi),r=div(sub(e1,e2),add(e1,e2)),L=r[0]>0n?r[0]:-r[1];
 return {x:n+'/'+d,packet_boundary:y,phases_pi:['1/24','13/24'],E0:e1.map(String),E1:e2.map(String),lower:String(L),scale:String(D),approxLower:bigN(L)}}
if(typeof require==='function'&&require.main===module)console.log(JSON.stringify(run()));
if(typeof module!=='undefined')module.exports={run};

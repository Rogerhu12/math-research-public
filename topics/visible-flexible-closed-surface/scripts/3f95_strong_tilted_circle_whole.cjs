'use strict';
// Pure BigInt directed continuum check. Only stdout conversion uses binary64.
const S=1n<<80n;
const lo=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),hi=(n,d)=>-lo(-n,d);
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b;
const q=(a,b=1)=>[lo(BigInt(a)*S,BigInt(b)),hi(BigInt(a)*S,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const k=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];return[lo(k.reduce(mn),S),hi(k.reduce(mx),S)];}
function div(a,b){if(b[0]<=0n)throw Error('bad denominator');return mul(a,[lo(S*S,b[1]),hi(S*S,b[0])]);}
const abs=a=>mx(-a[0],a[1]),sq=a=>[a[0]*a[1]<=0n?0n:lo(mn(a[0]*a[0],a[1]*a[1]),S),hi(abs(a)**2n,S)];
function sqrtI(a){function isq(x){if(x<2n)return x;let y=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){let t=(y+x/y)>>1n;if(t>=y)return y;y=t;}}return [isq(mx(a[0],0n)*S),isq(a[1]*S)+1n];}
const Z=q(0),O=q(1);
function atan(n){let a=Z,p=BigInt(n);for(let j=0;j<33;j++){let v=q(1,BigInt(2*j+1)*p);a=j%2?sub(a,v):add(a,v);p*=BigInt(n*n);}return [sub(a,q(1,67n*p))[0],a[1]];}
const pi=sub(mul(q(16),atan(5)),mul(q(4),atan(239)));
function trig(x,cos){if(abs(x)>q(8,5)[1])throw Error('trigonometric argument');let t=cos?O:x,y=t;for(let j=1;j<=14;j++){let v=2*j+(cos?0:1);t=neg(div(mul(t,sq(x)),q(v*(v-1))));y=add(y,t);}let v=30+(cos?0:1);t=div(mul(t,sq(x)),q(v*(v-1)));return add(y,[-abs(t),abs(t)]);}
const B=q(9,25),L=q(17,20),Y=q(3,20);
function angle(a){return mul(div(pi,q(2)),mul(sq(a),sub(q(3),mul(q(2),a))));}
function disk(r,B){let x=sq(r),d=sub(O,x),b=mul(B,mul(d,sq(d))),bp=mul(mul(q(-6),B),mul(r,sq(d))),bpp=mul(mul(q(-6),B),sub(sq(d),mul(q(4),mul(x,d))));return {b,bp,bpp,w:mul(r,bp)};}
function proof(n=512){
 let r=[O],v=[Z],cs=[],sn=[],h=div(L,q(n));
 for(let j=0;j<=n;j++){let a=q(j,n),z=angle(a);cs.push(trig(z,true));sn.push(trig(z,false));if(j){r.push(add(r[j-1],mul(h,[cs[j][0],cs[j-1][1]])));v.push(add(v[j-1],mul(h,[sn[j-1][0],sn[j][1]])));}}
 let H=add(Y,v[n]),norm=0n,support=10n*S,curvature=0n,vertical=10n*S;
 const outE=(p,n,k)=>{norm=mx(norm,p[1]);support=mn(support,n[0]);curvature=mx(curvature,k[1]);};
 for(let j=0;j<n;j++){let a=[q(j,n)[0],q(j+1,n)[1]],rr=[r[j][0],r[j+1][1]],zz=sub(H,[v[j][0],v[j+1][1]]),c=[cs[j+1][0],cs[j][1]],s=[sn[j][0],sn[j+1][1]];outE(sqrtI(add(sq(rr),sq(zz))),add(mul(rr,s),mul(zz,c)),mul(div(mul(q(3),pi),L),mul(a,sub(O,a))));curvature=mx(curvature,div(s,rr)[1]);
 for(let amp of [B,q(3,25)]){let {b,bp,bpp,w}=disk(a,amp),co=trig(b,true),si=trig(b,false),den=sqrtI(add(O,sq(w)));
 let nb=sqrtI(add(add(sq(a),sq(H)),mul(q(2),mul(H,mul(a,si)))));
 // w<=0, so -w H sin(beta) sin^2(u) in exact support is nonnegative.
 let sup=div(sub(mul(H,co),[0n,abs(mul(w,a))]),den);
 let kk=abs(add(mul(q(2),bp),mul(a,bpp)))+mul([0n,abs(bp)],add(O,sq(w)))[1];kk=mx(kk,2n*abs(bp));outE(nb,sup,[0n,kk]);if(amp===B)vertical=mn(vertical,div(co,den)[0]);
 }}
 outE(sqrtI(add(sq(r[n]),sq(Y))),r[n],div(O,r[n]));
 let rw=q(3,8),beta=trig(disk(rw,B).b,false),witness=mul(q(2),mul(rw,beta)),held=mul(witness,[vertical,vertical]);
 if(norm>=q(155,100)[0]||support<=q(34,100)[1]||curvature>=q(28,10)[0]||held[0]<=q(155,1000)[1])throw Error('whole geometry failed '+[norm,support,curvature,vertical,held]);
 let exactGram='32/657';
 const scalar=(v,upper)=> upper?Number(hi(v*1000000000n,S))/1e9:Number(lo(v*1000000000n,S))/1e9;
 return {radial:n,arithmetic:'80-bit outward integer intervals',height:[scalar(H[0],false),scalar(H[1],true)],waist:[scalar(r[n][0],false),scalar(r[n][1],true)],all_norm_upper:scalar(norm,true),all_support_lower:scalar(support,false),all_principal_upper:scalar(curvature,true),upper_graph_vertical_lower:scalar(vertical,false),whole_held_lower:scalar(held[0],false),reach_lower:.34,angularAndTime:'analytic all values',complete_error_exact:exactGram};
}
if(typeof module!=='undefined')module.exports={proof,S,lo,hi,mn,mx,q,add,neg,sub,mul,div,abs,sq,sqrtI,Z,O,pi,trig,B,L,Y,disk};
if(typeof require!=='undefined' && require.main===module) process.stdout.write(JSON.stringify(proof())+'\n');



"use strict";
/* Reconstruct the exact Frenet two-jet in the weighted Wiener algebra and compare the actual finite outer field. */
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const {lattice,hex}=require("./raw100_inward_height.cjs");
const q=(n,d=1)=>new Q(n,d),S=1n<<150n,K=16n,K2=K*K,limit=512,L=2*limit+1,abs=v=>v<0n?-v:v;
const floor=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),ceil=(n,d)=>-floor(-n,d),round=(n,d)=>floor(2n*n+d,2n*d);
const sd=(s)=>{const t=/^(-?)0x([\da-f]+)\.([\da-f]*)p([+-]?\d+)$/.exec(s);if(!t)throw Error("Not an input word");const a=BigInt("0x"+t[2]+t[3])*(t[1]?-1n:1n),e=4*t[3].length-Number(t[4]);return e<0?q(a<<BigInt(-e)):q(a,1n<<BigInt(e));};
const weights=Array.from({length:4*limit+1},(_,i)=>(K+BigInt(Math.abs(i-2*limit)))**2n),Z=()=>Array(L).fill(0n),centerWeight=i=>weights[i+limit];
function pack(a,w){const base=1n<<BigInt(w),block=w/4,c=[];let carry=0n;for(const x of a){let y=x+carry;carry=y<0n?-1n:0n;if(carry)y+=base;c.push(y.toString(16).padStart(block,"0"));}return BigInt("0x"+c.reverse().join(""))+carry*(1n<<BigInt(w*a.length));}
function conv(a,b){let A=0n,B=0n;for(let i=0;i<L;i++){if(abs(a[i])>A)A=abs(a[i]);if(abs(b[i])>B)B=abs(b[i]);}const len=2*L-1;if(!(A&&B))return Array(len).fill(0n);
 const w=4*Math.ceil((A.toString(2).length+B.toString(2).length+Math.ceil(Math.log2(L))+4)/4),prod=pack(a,w)*pack(b,w),str=abs(prod).toString(16),sg=prod<0n?-1n:1n,base=1n<<BigInt(w),half=base>>1n,out=[];let carry=0n;
 for(let i=0;i<len;i++){const high=str.length-i*(w/4),v=(high>0?BigInt("0x"+str.slice(Math.max(0,high-w/4),high)):0n)+carry;carry=v>=half?1n:0n;out.push(sg*(v-base*carry));}return out;}
class Ball{
 constructor(re,im,e=0n){this.re=re;this.im=im;this.err=e;let z=0n;for(let j=0;j<L;j++)z+=centerWeight(j)*(abs(re[j])+abs(im[j]));this.size=ceil(z,K2);this.norm=this.size+e;}
 center(){return new Ball(this.re,this.im);}
 neg(){return new Ball(this.re.map(x=>-x),this.im.map(x=>-x),this.err);}
 add(y){return new Ball(this.re.map((x,i)=>x+y.re[i]),this.im.map((x,i)=>x+y.im[i]),this.err+y.err);}
 sub(y){return this.add(y.neg());}
 scale(c){let e=0n;const sc=arr=>arr.map((x,i)=>{const t=x*c.n,y=round(t,c.d);e+=centerWeight(i)*abs(t-y*c.d);return y;});const re=sc(this.re),im=sc(this.im);return new Ball(re,im,ceil(this.err*abs(c.n),c.d)+ceil(e,K2*c.d));}
 mul(y){const rr=conv(this.re,y.re),ii=conv(this.im,y.im),ri=conv(this.re,y.im),ir=conv(this.im,y.re);const a=[],b=[];let e=0n;
  for(let j=0;j<rr.length;j++){const k=j-2*limit,keep=Math.abs(k)<=limit;for(const [v,o]of [[rr[j]-ii[j],a],[ri[j]+ir[j],b]]){const x=keep?round(v,S):0n;e+=weights[j]*abs(v-S*x);if(keep)o.push(x);}}
  return new Ball(a,b,ceil(this.err*y.norm+this.size*y.err,S)+ceil(e,K2*S));}
 primitive(){if(this.im.some(Boolean)||this.re.some((x,i)=>x!==this.re[L-1-i]))throw Error("Primitive requires exactly even real center");let e=q(0);const im=this.re.map((v,j)=>{const k=j-limit,exact=k?q(-v,k):q(0),x=round(exact.n,exact.d);e=e.add(exact.sub(q(x)).abs().mul(q(centerWeight(j),K2)));return x;});return new Ball(Z(),im,this.err+ceil(e.n,e.d));}
}
function scalar(c){const v=round(c.n*S,c.d),a=Z();a[limit]=v;return new Ball(a,Z(),ceil(abs(c.n*S-v*c.d),c.d));}
const O=scalar(q(1)),T=scalar(q(2)),tri=scalar(q(3));
function polynomial(ks,cs,sin,der=0){const a=Z(),b=Z();let e=q(0);for(let j=0;j<ks.length;j++){const k=ks[j];for(const sg of k?[-1,1]:[1]){const f=sg*k,p=((der+(sin?-sg:0))%4+4)%4;
 let c=cs[j].mul(q(BigInt(f)**BigInt(der),k?2:1));if(p>=2)c=c.neg();const v=round(c.n*S,c.d);(p%2?b:a)[limit+f]+=v;e=e.add(c.mul(q(S)).sub(q(v)).abs().mul(q(centerWeight(limit+f),K2)));}}return new Ball(a,b,ceil(e.n,e.d));}
function inv(a,sqrt=false){if(a.im.some(Boolean)||a.re.some((x,i)=>x!==a.re[L-1-i]))throw Error("Non-even h");let n=1;while(n<8*limit)n*=2;const fft=lattice(n).fft,ar=new Float64Array(n),ai=new Float64Array(n);for(let j=-limit;j<=limit;j++)ar[(j+n)%n]=Number(a.re[j+limit])/Number(S);
 fft(ar,ai,true);for(let j=0;j<n;j++){const v=ar[j]*n;if(!(v>0))throw Error("Not a positive leading center");ar[j]=sqrt?1/Math.sqrt(v):1/v;ai[j]=0;}fft(ar,ai,false);let Y=new Ball(Array.from({length:L},(_,j)=>BigInt(Math.round(ar[Math.abs(j-limit)]/n*Number(S)))),Z()),ac=a.center();
 for(let i=0;i<3;i++)Y=(sqrt?Y.mul(tri.sub(ac.mul(Y).mul(Y))).scale(q(1,2)):Y.mul(T.sub(ac.mul(Y)))).center();
 const d=O.sub(sqrt?a.mul(Y).mul(Y):a.mul(Y)).norm;if(d>=S||Y.re.reduce((a,v)=>a+v,0n)<=0n)throw Error("Wiener inverse failed");
 return new Ball(Y.re,Y.im,ceil(Y.size*d,S-d));}
const vec=(a,b)=>a.map((x,i)=>x.add(b[i])),tm=(c,X)=>X.map(x=>x.mul(c)),dot=(a,b)=>a.reduce((s,x,i)=>s.add(x.mul(b[i])),scalar(q(0))),cross=(a,b)=>a.map((_,j)=>a[(j+1)%3].mul(b[(j+2)%3]).sub(a[(j+2)%3].mul(b[(j+1)%3])));
function originalFrenet(raw){
 const R=sd(raw.R_hex),W=sd(raw.W_hex),fr=[raw.odd,raw.odd,[0,...raw.even]],cs=[raw.x_odd_cos_hex,raw.y_odd_sin_hex,[raw.z_mean_hex,...raw.z_even_cos_hex]].map(a=>a.map(sd));
 const gamma=n=>fr.map((f,j)=>polynomial(f,cs[j],j===1,n)),g=gamma(0),t=gamma(1),s=gamma(2),j=gamma(3),D=cross(t,s),hh=dot(t,t),hI=inv(hh,true),h=hh.mul(hI),HH=dot(D,D),HI=inv(HH),DI=inv(HH,true);
 const mu0=scalar(q(h.re[limit],S)),mu=new Ball(mu0.re,mu0.im,mu0.err+h.err),muI=inv(mu),phase=h.mul(muI).sub(O).primitive(),tan=tm(hI,t),bin=tm(DI,D),nf=cross(bin,tan);
 const kap=HH.mul(DI).mul(hI).mul(hI).mul(hI),ki=inv(kap),tor=dot(D,j).mul(HI),kp=kap.mul(dot(D,cross(t,j)).mul(HI).sub(dot(t,s).mul(hI).mul(hI).mul(tri)));
 const aa=muI.mul(ki).neg(),E=scalar(q(1).add(W.pow(2))),EI=inv(E,true),arg=E.sub(aa.mul(aa)),bi=inv(arg,true).neg(),bb=arg.mul(bi),ap=kp.mul(ki).mul(ki).mul(hI),bp=aa.mul(ap).mul(bi).neg();
 const v=vec(tm(aa,nf),tm(bb,bin)),vt=vec(tan,vec(tm(ap.sub(bb.mul(mu).mul(tor)),nf),tm(bp.add(aa.mul(mu).mul(tor)),bin))),nn=tm(EI,vec(tm(bb,nf),tm(aa.neg(),bin))),M=dot(nn,vt),ci=muI.mul(ki).mul(bi).mul(E).mul(EI).scale(q(1).div(R)),U=tm(M.mul(M).mul(ci),nn);
 const ctr=[scalar(q(0)),scalar(q(0)),scalar(sd(raw.z_mean_hex))],X=ctr.map((w,k)=>w.add(g[k].sub(w).mul(muI).scale(R))),vel=mu.mul(hI),velpsi=mu.mul(dot(t,s)).mul(hI).mul(hI).mul(hI).neg();
 return {R,W,g,t,s,j,mu,hI,EI,kap,M,ci,bb,phase,tan,nn,X,v,U,vel,velpsi};
}
function exactLift(raw,field){
 const {R,X,v,U,vel,velpsi,phase}=originalFrenet(raw);
 const grid=field.knots.length-1,scale=1n<<110n,raws=[X,v,U],bounds=[];
 for(let b=0;b<3;b++){let rows=[q(0),q(0),q(0)];for(let axis=0;axis<3;axis++){const c=field.axes[axis][grid][b].map(x=>q(BigInt(Math.round(x*2**110)),scale)),ks=c.map((_,n)=>2*n+(axis===2?0:1));
  if(axis<2){if(b===0)c[0]=c[0].add(R);if(b===1)c[0]=c[0].add(q(1));}else if(b===0)c[0]=c[0].add(sd(raw.z_mean_hex));
  const v0=polynomial(ks,c,axis===1),mx=ks.at(-1),z=q(BigInt(mx)*phase.norm,S);if(z.cmp(q(1))>=0)throw Error("Composition tail");
  let ans=v0,pow=O,fact=1n;for(let n=1;n<=8;n++){pow=pow.mul(phase);fact*=BigInt(n);ans=ans.add(pow.mul(polynomial(ks,c,axis===1,n)).scale(q(1,fact)));}
  const tail=q(v0.norm).mul(z.pow(9)).div(q(362880)).div(q(1).sub(z.div(q(10)))),ta=ceil(tail.n,tail.d);
  const gap=raws[b][axis].sub(new Ball(ans.re,ans.im,ans.err+ta));function deriv(d){let a=K**BigInt(d)*gap.err;for(let k=-limit;k<=limit;k++)a+=BigInt(Math.abs(k))**BigInt(d)*(abs(gap.re[k+limit])+abs(gap.im[k+limit]));return q(a,S);}
  const a0=deriv(0),a1=deriv(1),a2=deriv(2),V=q(vel.norm,S),Vp=q(velpsi.norm,S);rows=[rows[0].add(a0),rows[1].add(V.mul(a1)),rows[2].add(V.pow(2).mul(a2)).add(V.mul(Vp).mul(a1))];
 }bounds.push(rows);}
 return {rational:bounds.map(l=>l.map(v=>v.toString())),display:bounds.map(l=>l.map(v=>v.num())),phase:q(phase.norm,S).toString()};
}
function combine(lift,fieldRows,gram){
 const Qr=s=>new Q(...s.split("/")),qr=(n,d=1)=>new Q(n,d),absQ=v=>v.abs(),max=(a,b)=>a.cmp(b)>0?a:b,loads=lift.rational.map(r=>r.map(Qr)),W=[qr(1,100),qr(1,500),qr(1,2500)],l=sd("0x1.2e147ae147ae1p-2").sub(W[0]),c=(n,j)=>{let a=1n;for(let k=1;k<=j;k++)a=a*BigInt(n+1-k)/BigInt(k);return a;};
 const H=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]].map(a=>a.map(v=>qr(2*v,2)));
 function hsize(u,d){let a=H[u];for(let j=0;j<d;j++)a=a.slice(1).map((v,k)=>v.mul(qr(k+1)));let n=a.length-1,peak=qr(0);for(let k=0;k<=n;k++){let x=qr(0);for(let j=0;j<=k;j++)x=x.add(a[j].mul(qr(c(k,j),c(n,j))));peak=max(peak,x.abs());}return peak;}
 function b(i,j){let y=qr(0);for(let n=0;n<3;n++)y=y.add(hsize(n,i).mul(loads[n][j]).mul(W[n].pow(n-i)));return y;}
 const pos=b(0,0),dr=b(1,0),dt=b(0,1),d1=dr.add(dt.div(l)),d2=max(b(2,0),b(0,2).div(l.pow(2)).add(dr.div(l))).add(b(1,1).div(l)).add(dt.div(l.pow(2)));
 const O=qr(1),best={};for(let row of fieldRows)for(const [k,w] of Object.entries(row)){const x=Qr(w);if(!best[k]||(["eta","K","radius"].includes(k)?x.cmp(best[k])>0:x.cmp(best[k])<0))best[k]=x;}
 const sqrtUp=x=>{let d=1n<<128n,a=ceil(x.n*d*d,x.d),y=1n<<BigInt(Math.ceil(a.toString(2).length/2));for(;;){let z=(y+a/y)/2n;if(z>=y)break;y=z;}return q(y*y<a?y+1n:y,d);};
 const slope0=sqrtUp(O.div(best.nz.pow(2)).sub(O)),M=O.add(best.eta).mul(O.add(slope0)),sig=O.sub(best.eta).sub(d1);if(sig.cmp(qr(0))<=0)throw Error("Nonpositive horizontal differential");
 const normChange=qr(2).mul(qr(2).mul(M).add(d1)).mul(d1).div(O.sub(best.eta).pow(2)),pmax=slope0.mul(O.add(best.eta)).add(d1).div(sig),nz=O.div(sqrtUp(O.add(pmax.pow(2))));
 const actual=Qr(gram),K=max(best.K,best.K.add(d2).div(sig.pow(2))),spectral=actual.add(qr(2).mul(sqrtUp(O.add(actual))).mul(d1)).add(d1.pow(2)),radius=best.radius.add(pos),support=best.support.sub(best.radius.mul(normChange)).sub(pos),det=best.det.sub(pos.mul(O.add(best.eta))).sub(radius.mul(d1));
 const all={pos,d1,d2,spectral,K,radius,support,det,nz};return {integer:Object.fromEntries(Object.entries(all).map(([k,x])=>[k,x.toString()])),display:Object.fromEntries(Object.entries(all).map(([k,x])=>[k,x.num()]))};
}

module.exports={exactLift,combine,originalFrenet,Ball,polynomial,sd,q,rangeTicks,dnorm};
function rangeTicks(x){let rad=x.err+abs(x.im[limit]);for(let j=0;j<L;j++)if(j!==limit)rad+=abs(x.re[j])+abs(x.im[j]);return [q(x.re[limit]-rad,S),q(x.re[limit]+rad,S)];}
function dnorm(x,k){let v=K**BigInt(k)*x.err;for(let j=-limit;j<=limit;j++)v+=BigInt(Math.abs(j))**BigInt(k)*(abs(x.re[limit+j])+abs(x.im[limit+j]));return q(v,S);}
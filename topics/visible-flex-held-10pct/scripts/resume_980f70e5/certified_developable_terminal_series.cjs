"use strict";
/*
 * Exact full-circle Frenet-developable terminal series.
 * The only finite Fourier composition accepted below is from exact rational
 * coefficients. No arbitrary C2 posterior remainder is differentiated or composed.
 */
const {Ball,polynomial,originalFrenet,sd,q,rangeTicks,dnorm}=require("./common_finite_collar_frenet.cjs");
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const {lattice}=require("./raw100_inward_height.cjs");
const SCALE=1n<<150n,LIMIT=512,LENGTH=2*LIMIT+1;
const abs=x=>x<0n?-x:x,ceil=(n,d)=>n>=0n?(n+d-1n)/d:-((-n)/d);
const Z=()=>Array(LENGTH).fill(0n);
const parse=x=>typeof x==="string"?new Q(...x.split("/")):x;
const scalar=x=>polynomial([0],[parse(x)],false);
const ONE=scalar(q(1)),TWO=scalar(q(2)),THREE=scalar(q(3));
const plus=(a,b)=>a.map((x,i)=>x.add(b[i]));
const times=(a,b)=>b.map(x=>a.mul(x));
const dot=(a,b)=>a.reduce((s,x,i)=>s.add(x.mul(b[i])),scalar(q(0)));
const cross=(a,b)=>a.map((_,j)=>a[(j+1)%3].mul(b[(j+2)%3]).sub(a[(j+2)%3].mul(b[(j+1)%3])));
function intervalScalar(center,radius=q(0)){
 center=parse(center);radius=parse(radius);if(radius.n<0n)throw Error("Negative constant radius");
 const c=scalar(center);return new Ball(c.re,c.im,c.err+ceil(radius.n*SCALE,radius.d));
}
function inverse(a,squareRoot=false){
 if(a.re.length!==LENGTH||a.im.length!==LENGTH)throw Error("Incorrect Wiener layout");
 // Restore even-real CENTER parity after integer rounding, paying every changed
 // coefficient in the existing weighted norm. This is an enclosure, not a
 // parity assumption on an unbounded remainder.
 const re=a.re.map((x,i)=>(x+a.re[LENGTH-1-i])/2n);
 let projection=0n;
 for(let i=0;i<LENGTH;i++)projection+=(16n+BigInt(Math.abs(i-LIMIT)))**2n*(abs(a.re[i]-re[i])+abs(a.im[i]));
 a=new Ball(re,Z(),a.err+ceil(projection,256n));
 let count=1;while(count<8*LIMIT)count*=2;
 const fft=lattice(count).fft,ar=new Float64Array(count),ai=new Float64Array(count);
 for(let k=-LIMIT;k<=LIMIT;k++)ar[(k+count)%count]=Number(a.re[k+LIMIT])/Number(SCALE);
 fft(ar,ai,true);
 for(let k=0;k<count;k++){const x=ar[k]*count;if(!(x>0))throw Error("Nonpositive inverse seed");ar[k]=squareRoot?1/Math.sqrt(x):1/x;ai[k]=0;}
 fft(ar,ai,false);
 let y=new Ball(Array.from({length:LENGTH},(_,j)=>BigInt(Math.round(ar[Math.abs(j-LIMIT)]/count*Number(SCALE)))),Z());
 const ac=a.center();
 for(let i=0;i<3;i++)y=(squareRoot?y.mul(THREE.sub(ac.mul(y).mul(y))).scale(q(1,2)):y.mul(TWO.sub(ac.mul(y)))).center();
 const defect=ONE.sub(squareRoot?a.mul(y).mul(y):a.mul(y)).norm;
 if(defect>=SCALE||y.re.reduce((a,b)=>a+b,0n)<=0n)throw Error("Exact inverse defect or branch failure");
 return new Ball(y.re,y.im,ceil(y.size*defect,SCALE-defect));
}
function withTail(a,tail){tail=parse(tail);if(tail.n<0n)throw Error("Negative tail");return new Ball(a.re,a.im,a.err+ceil(tail.n*SCALE,tail.d));}
function atanSeries(a,tolerance=q(1,1n<<120n)){
 tolerance=parse(tolerance);const z=q(a.norm,SCALE);if(z.cmp(q(1))>=0)throw Error("Unpaid atan branch");
 const square=a.mul(a);let term=a,answer=a,odd=1,tail;
 for(;;){
  tail=z.pow(odd+2).div(q(odd+2)).div(q(1).sub(z.pow(2)));
  if(tail.cmp(tolerance)<=0)break;
  if(odd>=255)throw Error("Unresolved atan series");
  term=term.mul(square);odd+=2;answer=answer.add(term.scale(q(odd%4===1?1:-1,odd)));
 }
 return {value:withTail(answer,tail),order:odd,tail:tail.toString()};
}
function finiteNorm(modes,coefficients){
 let z=q(0);
 for(let j=0;j<modes.length;j++)z=z.add(parse(coefficients[j]).abs().mul(q(16+modes[j],16).pow(2)));
 return z;
}
function composeFinite(modes,coefficients,sine,phase,options={}){
 if(modes.length!==coefficients.length||modes.some(k=>!Number.isSafeInteger(k)||k<0||k>LIMIT)||new Set(modes).size!==modes.length)throw Error("Expected finite, distinct, nonnegative Fourier modes");
 if(sine&&modes.includes(0))throw Error("The sine zero mode is not an input coefficient");
 const c=coefficients.map(parse),m=Math.max(0,...modes),fNorm=finiteNorm(modes,c),z=q(BigInt(m)*phase.norm,SCALE),tol=parse(options.tolerance||q(1,1n<<115n));
 let N=0,factorial=1n,power=q(1),tail;
 for(;;){
  const nextPower=power.mul(z),nextFactorial=factorial*BigInt(N+1),ratio=z.div(q(N+2));
  tail=ratio.cmp(q(1))<0?fNorm.mul(nextPower).div(q(nextFactorial)).div(q(1).sub(ratio)):null;
  if(tail&&tail.cmp(tol)<=0)break;
  N++;power=nextPower;factorial=nextFactorial;
  if(N>512)throw Error("Unresolved finite-band composition");
 }
 // Horner form of the SAME finite Taylor polynomial. Divide the original
 // rational derivative coefficients by j! BEFORE fixed-point conversion.
 // Forming phase^j first would round tiny powers to the 2^-150 quantum and
 // then amplify that valid but useless absolute error by high derivatives.
 let fac=1n;for(let j=2;j<=N;j++)fac*=BigInt(j);
 const coefficient=j=>polynomial(modes,c.map(x=>x.div(q(fac))),sine,j);
 let answer=coefficient(N);
 for(let j=N-1;j>=0;j--){fac/=BigInt(j+1);answer=phase.mul(answer).add(coefficient(j));}
 return {value:withTail(answer,tail),degree:N,tail:tail.toString(),maximum_input_frequency:m,exact_finite_norm:fNorm.toString()};
}
function terminalSeries(raw,radius,options={}){
 const r=intervalScalar(radius,options.radius_error||q(0)),rr=r.mul(r);
 const f=originalFrenet(raw),R=f.R,W=f.W,E=scalar(q(1).add(W.pow(2))),S=E.mul(f.EI),rI=inverse(r),Rball=scalar(R);
 const modes=[raw.odd,raw.odd,[0,...raw.even]],co=[raw.x_odd_cos_hex,raw.y_odd_sin_hex,[raw.z_mean_hex,...raw.z_even_cos_hex]].map(x=>x.map(sd));
 const gamma=d=>modes.map((ks,j)=>polynomial(ks,co[j],j===1,d)),p=gamma(1),v2=gamma(2),v3=gamma(3),v4=gamma(4);
 const P=dot(p,p),Pt=dot(p,v2).scale(q(2)),Ptt=dot(v2,v2).add(dot(p,v3)).scale(q(2));
 const D=cross(p,v2),Dt=cross(p,v3),Dtt=plus(cross(v2,v3),cross(p,v4));
 const H=dot(D,D),Ht=dot(D,Dt).scale(q(2)),Htt=dot(Dt,Dt).add(dot(D,Dtt)).scale(q(2)),HI=inverse(H),PI=inverse(P),h=P.mul(f.hI);
 const tr=dot(D,v3),trp=dot(D,v4),Qb=E.mul(f.mu).mul(f.mu).mul(H).sub(P.mul(P).mul(P));
 const Qt=E.mul(f.mu).mul(f.mu).mul(Ht).sub(P.mul(P).mul(Pt).scale(q(3))),QI=inverse(Qb),QSI=inverse(Qb,true),QS=Qb.mul(QSI);
 const A=Pt.mul(H).scale(q(3)).sub(P.mul(Ht)),At=Ptt.mul(H).scale(q(3)).add(Pt.mul(Ht).scale(q(2))).sub(P.mul(Htt));
 const G=tr.mul(QSI).sub(A.mul(QI).scale(q(1,2)));
 const Gt=trp.mul(QSI).sub(tr.mul(Qt).mul(QI).mul(QSI).scale(q(1,2))).add(A.mul(Qt).mul(QI).mul(QI).scale(q(1,2))).sub(At.mul(QI).scale(q(1,2)));
 const fac=S.mul(f.mu).mul(P).mul(h).mul(HI).neg();
 const b=fac.mul(G),bt=f.mu.mul(f.hI).mul(fac).mul(Gt.add(G.mul(Pt.mul(PI).scale(q(3,2)).sub(Ht.mul(HI)))));
 const b2=b.mul(b),difference=rr.sub(scalar(R.pow(2))),rootArgument=rr.add(b2.mul(difference));
 const root=rootArgument.mul(inverse(rootArgument,true)),t=difference.mul(inverse(Rball.add(root)));
 const cs=Rball.add(t).mul(rI),sn=b.mul(t).mul(rI);
 const ratio=Rball.mul(rI),jacRoot=ONE.add(ONE.sub(ratio.mul(ratio)).mul(b2));
 const J=ONE.add(S.mul(bt).mul(ONE.sub(ratio.mul(inverse(jacRoot,true)))).mul(inverse(ONE.add(b2))));
 const JI=inverse(J),u0=cs.add(b.mul(sn)),v0=b.mul(cs).sub(sn);
 const C=QS.mul(f.EI).mul(PI).mul(f.hI).neg();
 const slope=b.mul(t).mul(inverse(Rball.add(t))),atan=atanSeries(slope),phase=f.phase.add(S.mul(atan.value));
 const A0=times(f.EI,f.v),normal=f.nn,T=f.tan;
 const X=plus(f.X,times(S.mul(t),plus(A0,times(b,T))));
 const Xs=times(qBall(-1),plus(times(cs,A0),times(sn,T)));
 const Xu=times(r,plus(times(sn.neg(),A0),times(cs,T)));
 const m=C.mul(v0).mul(JI),n=C.mul(r).mul(u0).mul(JI);
 const Xss=times(C.mul(v0).mul(v0).mul(rI).mul(JI).mul(inverse(u0)),normal);
 const Xsu=plus(times(m,normal),times(rI.mul(f.EI).neg(),Xu));
 const Xuu=plus(times(n,normal),times(r.mul(f.EI),Xs));
 const V=f.mu.mul(f.hI).mul(JI),jac=J.mul(h).mul(inverse(f.mu));
 const branch={r:rangeTicks(r),Q:rangeTicks(Qb),J:rangeTicks(J),u0:rangeTicks(u0),R_plus_t:rangeTicks(Rball.add(t)),material_jacobian:rangeTicks(jac)};
 for(const [name,range]of Object.entries(branch))if(range[0].cmp(q(0))<=0)throw Error("Unpaid positive full-circle branch "+name);
 return {jets:[X,Xs,Xu,Xss,Xsu,Xuu],phase,V,b,bt,t,C,M:m,N:n,normal,branch,
  diagnostics:{phase_norm:q(phase.norm,SCALE).toString(),b_norm:q(b.norm,SCALE).toString(),bt_norm:q(bt.norm,SCALE).toString(),atan_order:atan.order,atan_tail:atan.tail,radius_center:parse(radius).toString(),radius_error:parse(options.radius_error||q(0)).toString()}};
}
function qBall(n,d=1){return scalar(q(n,d));}
function physicalDerivativeBounds(a,V){
 const d0=dnorm(a,0),d1=dnorm(a,1),d2=dnorm(a,2),v=dnorm(V,0),vp=dnorm(V,1);
 return [d0,v.mul(d1),v.mul(v).mul(d2).add(v.mul(vp).mul(d1))];
}
module.exports={terminalSeries,composeFinite,finiteNorm,physicalDerivativeBounds,intervalScalar,inverse,atanSeries,
 scalar,plus,times,dot,cross,parse,SCALE,LIMIT,LENGTH};

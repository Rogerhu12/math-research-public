import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {actualPolarTracePrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pathToFileURL} from 'node:url';

function actualHighTail(P,cap,state,metric,side,d0raw) {
 const {ONE,I,one,two,zero,mul,div,sq,add,sub,absTop,upper,cd}=P;
 const {trace,sc,S,N,power}=cap;
 const inf=x=>[x,x],mag=x=>inf(absTop(x)),sym=x=>[-x[1],x[1]],hull=(a,b)=>[a[0],b[1]],min=(a,b)=>a[1]<b[1]?a:b;
 function irt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y}}
 const rt=x=>[irt(x[0]*ONE),irt(x[1]*ONE)+1n],qsum=q=>q.reduce(add,zero);
 if(state.degree!==96||state.warp!==.43||state.Z.length!==2)throw Error("wrong cut rows");
 const e=97,w=metric.w,u=metric.u,rho=rt(sub(one,sq(u))),sigma=I(side?'12':'2.45'),sig1=I('1.01'),K=7,F=I(3*(K+1)),v=trace(state.Z[side].slice(0,e)),p=trace(state.Z[side].slice(e,2*e)),sg=side?-1n:1n;
 const V=v.v.map(x=>hull(sc(x-v.round),sc(x+v.round))),B=p.v.map(x=>hull(sc(sg*x-p.round),sc(sg*x+p.round)));
 const tails=[v,p].map(z=>[0,1,2].map(k=>sc(cd(z.tailM*power(101n,140n,N+1)*BigInt(3*(N+1))**BigInt(k)*100n,26n*S))));
 const pw=Array(K+1);pw[0]=one;for(let j=1;j<=K;j++)pw[j]=mul(pw[j-1],sigma);
 const vv=[zero,zero,zero],pp=[zero,zero],dt=[...tails[0]],dr=tails[1][0],raw=add(tails[1][0],tails[0][1]);let dP=dr,dPV=raw,wr=one;
 for(let j=1;j<=N;j++){let n=I(3*j);wr=mul(wr,sig1);
  if(j<=K){for(let k=0;k<3;k++)vv[k]=add(vv[k],mul(mul(pw[j],k===0?one:k===1?n:sq(n)),mag(V[j])));pp[0]=add(pp[0],mul(pw[j],mag(B[j])));}
  else{for(let k=0;k<3;k++)dt[k]=add(dt[k],mul(mul(wr,k===0?one:k===1?n:sq(n)),mag(V[j])));dP=add(dP,mul(wr,mag(B[j])));dPV=add(dPV,mul(wr,mag(sub(B[j],mul(n,V[j])))));}
 }
 // Fixed physical mean along truncation. By R484, |d log d0| <=
 // .000427/(w rho |d0|) times the weighted second-derivative input.
 const normU=div(dt[2],mul(mul(w,rho),I('2.09'))),dlog=mul(I('.000427'),normU);
 if(dlog[1]>I('.000000000001')[0])throw Error('mean center tube');
 if(u[0]<=I(".9997")[1]||w[1]>=I(".019")[0]||d0raw[0]<=I("2.09")[1])throw Error("R484 geometry");
 const d0=add(d0raw,sym(mul(I('2.2'),dlog))),rel=mul(w,mul(rho,d0)),h00=div(sub(rho,div(w,d0)),u);
 const t=[zero];for(let j=1;j<=K;j++){const n=I(3*j); t[j]=div(mul(mul(n,sub(n,u)),V[j]),rel);}
 const A0=qsum(t.slice(1).map((x,i)=>mul(pw[i+1],mag(x)))),Arest=qsum(t.slice(2).map((x,i)=>mul(pw[i+2],mag(x))));
 if(A0[1]>=I('.00296745')[0])throw Error('wide R484 cap input');
 const x=div(A0,I('.989153')),phip=div(A0,sub(I(3),u)),phi=div(phip,I(3));
 const lin=div(mul(mul(rho,A0),add(mag(h00),div(rho,sub(I(3),u)))),I(3));
 let errA=mul(I('.010847'),x),D=mul(I('.000343201'),x),bb,mean,amax,an,dErr,a1;
 const scaleE=side?I('.000022'):zero;
 for(let i=0;i<7;i++){a1=add(t[1],sym(div(errA,sigma)));const first=mul(sigma,mag(a1)),rest=add(Arest,errA),h=div(sq(a1),I('3.9994')),z=add(x,h);
  const num=add(add(mul(two,mul(first,rest)),sq(rest)),add(add(mul(two,mul(x,h)),sq(h)),add(mul(sq(a1),z),mul(scaleE,sq(z)))));
  bb=mul(I('1.11'),add(div(num,sub(one,z)),mul(scaleE,z)));
  mean=add([div(mul(I('.9997'),sq(a1)),I('4.0012'))[0],h[1]],sym(mul(I('.401'),bb)));amax=add(x,bb);an=add(x,mag(mean));
  const hosc=add(div(mul(rho,add(mag(mean),mul(x,D))),u),add(mul(mul(u,rho),phi),div(mul(rho,mul(amax,add(one,D))),I(3))));
  dErr=div(add(mul(rho,add(mul(add(bb,errA),mag(h00)),mul(amax,hosc))),mul(sq(rho),mul(an,phip))),I(3));
  D=min(D,add(lin,dErr));errA=min(errA,add(mul(add(one,an),D),div(add(bb,mul(amax,D)),I(3))));
 }
 const errE=add(bb,add(mul(amax,D),add(dErr,mul(an,D)))),meanAD=div(mul(x,D),two),pc0=div(mul(w,sub(w,mul(mul(d0,rho),add(one,add(mean,sym(meanAD)))))),u);
 let H=mag(sub(B[0],pc0));
 for(let j=1;j<=K;j++){const n=I(3*j),k=sub(n,div(add(mul(mul(rho,h00),sub(n,u)),sq(rho)),add(n,u)));H=add(H,mul(pw[j],mag(sub(B[j],mul(k,V[j])))));}
 H=add(H,div(mul(rel,errE),add(I(3),u)));
 // For full and polynomial trial conormals D=C W^(-3/2) from the frozen cut.
 const invw=div(one,sq(w)),W0=sub(mul(two,V[0]),mul(invw,sq(B[0]))),C0=sub(mul(invw,mul(u,B[0])),one);
 const dW=add(mul(two,vv[0]),mul(invw,add(mul(pp[0],add(mul(two,mag(B[0])),pp[0])),sq(vv[1]))));
 const fW=add(mul(two,dt[0]),mul(invw,add(mul(dP,add(mul(two,add(mag(B[0]),pp[0])),dP)),mul(dt[1],add(mul(two,vv[1]),dt[1])))));
 const base=inf(sub(sub(W0,dW),fW)[0]);if(base[0]<I('4')[0])throw Error('cut W enclosure');
 const j0=div(one,mul(W0,rt(W0))),jmax=div(one,mul(base,rt(base))),lip=mul(I('1.5'),div(jmax,base)),dC=mul(invw,add(vv[2],mul(u,pp[0]))),fC=mul(invw,add(dt[2],mul(u,dP)));
 const A=mag(mul(j0,C0)),ad=add(mul(jmax,dC),mul(mul(mag(C0),lip),dW)),adiff=add(mul(jmax,fC),mul(mul(add(mag(C0),dC),lip),fW));
 const errH=add(dPV,mul(add(div(I('.0431'),I(3)),div(I('.0141'),u)),dt[2]));
 // The actual high forcing bounds use one analytic convolution and an
 // unweighted differentiated comparison with the discarded physical inputs.
 const Fa=add(mul(A,div(mul(rel,errE),add(F,u))),mul(ad,H)),err=add(mul(add(A,ad),errH),mul(adiff,add(H,errH)));
 const den=rt(mul(two,rt(add(one,sq(F))))),rr=mul(pw[K],sigma),rr1=Array.from({length:K+1}).reduce(y=>mul(y,sig1),one);
 const final=div(add(div(Fa,rr),div(err,rr1)),den);
 return {side,comparisonWeight:upper(sigma[1]),cutInput:upper(A0[1]),removedInput:upper(normU[1]),dlog:upper(dlog[1]),wideSlopeMismatch:upper(H[1]),wideCorrection:upper(errE[1]),removedSlope:upper(errH[1]),fullToReducedConormal:upper(adiff[1]),high:upper(final[1])};
}

export function widePolarEstimate(state) {
 const P=pairedFieldPrimitives(),cap=actualPolarTracePrimitives(),{I,ep}=P;
 const center=[["715673532514040154099126228148761474334","715673536488364414538972745283871109440"],["715705462674270509633230437653497634699","715705462714898130642146678996604209826"]];
 const north=["3312066147000273019922233541979523467","3312066147000278903333586311955077264"].map(BigInt);
 const cuts={degree:state.degree,warp:state.warp,Z:[state.Z[0],state.Z.at(-1)]};
 // Outward radial jets from the original R497 metric and the R512 radius.
 const u=[['.9998329249833483','.9998329249833490'],['.9999809303351007','.9999809303351014']].map(a=>[I(a[0])[0],I(a[1])[1]]);
 return [0,1].map(i=>actualHighTail(P,cap,cuts,{u:u[i],w:i?north:ep(I(-4)[0])},i,center[i].map(BigInt)));
}

if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const input=readVerifiedPhysicalCache(process.argv[2],'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
 console.log(JSON.stringify({state:input.stateSha256,clock:input.timesSha256,rows:widePolarEstimate(input.current)}));
}

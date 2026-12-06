import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,fd,cd,mul,div,sq,add,sub,neg,hull,zero,one,two,absTop,min,max,upper,ep}=pairedFieldPrimitives();
const S=1n<<1074n,N=560,view=new DataView(new ArrayBuffer(8)),abs=x=>x<0n?-x:x,power=(n,d,k)=>cd(n**BigInt(k)*S,d**BigInt(k)),sc=x=>[fd(x*ONE,S),cd(x*ONE,S)];
function dy(x){if(!Number.isFinite(x))throw Error('nonfinite scalar endpoint');view.setFloat64(0,x);const v=view.getBigUint64(0),e=Number(v>>52n&2047n),m=(v&((1n<<52n)-1n))+(e?1n<<52n:0n);return(v>>63n?-m:m)<<BigInt((e||1)-1);}
function trace(row){
 const a=dy(.43),c=Array.from(row,dy),v=Array(N+1).fill(0n);let p=Array(N+1).fill(0n);p[0]=S;let err=0n,round=0n,tailM=0n;
 for(let j=0;j<c.length;j++){
  for(let k=0;k<=N;k++)v[k]+=p[k]*c[j]/S;round+=1n+cd(abs(c[j])*err,S);err=cd(143n*err+100n,57n);
  if(j)tailM+=cd(abs(c[j])*power(244n,100n,j),S);
  const t=Array(N+1).fill(0n);for(let k=0;k<=N;k++)t[k]=(k?p[k-1]:0n)+a*((k?t[k-1]:0n)-p[k])/S;p=t;
 }
 return{v,round,tailM};
}
function sqrtInteger(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const c=(x+n/x)>>1n;if(c>=x)return x;x=c;}}
const rt=x=>[sqrtInteger(x[0]*ONE),sqrtInteger(x[1]*ONE)+1n],top=x=>[0n,absTop(x)],hi=x=>upper(x[1]),lo=x=>Number(x[0])/2**128*(1-3e-15)-1e-15;
function traceDifferences(v,p,sign){
 const V=trace(v),P=trace(p),dir=BigInt(sign),base=power(101n,140n,N+1),g=BigInt(3*(N+1)),tail=(z,pow)=>cd(z*base*g**BigInt(pow)*100n,26n*S);
 let tNorm=tail(V.tailM,2),meanFree=tail(V.tailM,0),dv=tail(V.tailM,1),err=tail(P.tailM,0)+tail(V.tailM,1),derr=tail(P.tailM,1)+tail(V.tailM,2);
 for(let j=1;j<=N;j++){const n=BigInt(3*j),b=power(101n,100n,j),vabs=abs(V.v[j])+V.round,d=abs(dir*P.v[j]-n*V.v[j])+P.round+n*V.round;
  meanFree+=cd(vabs*b,S);dv+=cd(vabs*b*n,S);tNorm+=cd(vabs*b*n*(10000n*n-9997n),10000n*S);err+=cd(d*b,S);derr+=cd(d*b*n,S);}
 return {mean:hull(sc(V.v[0]-V.round),sc(V.v[0]+V.round)),pMean:hull(sc(dir*P.v[0]-P.round),sc(dir*P.v[0]+P.round)),traceNorm:sc(tNorm),vAng:sc(dv),vOsc:sc(meanFree),pDefect:sc(err),pDefectAngular:sc(derr)};
}
export function completeCapInterface(state,metric,side){
 const north=side===1,e=state.degree+1,row=north?state.Z.at(-1):state.Z[0],T=traceDifferences(row.slice(0,e),row.slice(e,2*e),north?-1:1),w=metric.w,u=north?neg(metric.u):metric.u,rho=rt(sub(one,sq(u))),uOld=u,dhi=rt(mul(two,T.mean)),dlo=rt(div(mul(two,T.mean),I('1.001604'))),alpha=I('.835'),beta=I('.3975');
 if(!(state.warp===.43&&u[0]>I('.9997')[1]&&rho[1]<I('.02')[0]&&dlo[0]>I('2.09')[0]&&dhi[1]<I('2.12')[1]&&w[1]<I('.019')[0]))throw Error('preliminary R484 mean or metric tube failed');
 let d0=[dlo[0],dhi[1]],A,D,B,ab,E,h0,ho,phip,traceT;
 for(let i=0;i<4;i++){
  const z=mul(w,mul(rho,d0));traceT=div(T.traceNorm,z);if(traceT[1]>I('.00296745')[0])throw Error('R484 full Dirichlet envelope failed');
  A=div(traceT,I('.989153'));D=mul(I('.000343201'),A);B=mul(I('1.0315'),A);ab=mul(A,add(I('.013'),D));E=mul(A,add(I('.042347'),mul(I('1.0315'),D)));
  h0=div(add(neg(div(w,d0)),mul(rho,add(one,[-ab[1],ab[1]]))),u);phip=div(T.vAng,z);
  ho=add(mul(mul(u,rho),div(T.vOsc,z)),div(mul(rho,mul(B,add(one,D))),I(3)));
  const lower=add(one,sq(h0)),extra=add(sq(ho),add(sq(D),mul(sq(rho),sq(phip)))),den=[lower[0],add(lower,extra)[1]],d=rt(div(mul(two,T.mean),den));d0=[max(d0[0],d[0]),min(d0[1],d[1])];if(d0[0]>d0[1])throw Error('empty cap center');
 }
 const rel=mul(w,mul(rho,d0)),pcMean=div(mul(w,sub(w,mul(mul(d0,rho),add(one,[-ab[1],ab[1]])))),u),w2=sq(w),pm=top(sub(T.pMean,pcMean)),p0=div(add(pm,add(T.pDefect,div(mul(rel,E),I(3)))),w2),p1=div(add(T.pDefectAngular,mul(rel,E)),w2),
 caseA=mul(I('1.013'),A),dmin=sub(one,D),invSup=div(one,mul(d0,dmin)),invBt=div(w,mul(d0,mul(mul(dmin,rho),sub(one,caseA)))),rat=div(B,sub(one,caseA)),slp=mul(w,p0),maxPc=mul(d0,add(top(h0),ho)),tW=mul(add(mul(two,mul(maxPc,slp)),sq(slp)),sq(invSup)),tB=mul(mul(u,p0),invBt);
 if(tW[1]>=I('.1')[0])throw Error('positive analytic cap support transfer exhausted');
 const f=div(one,mul(sub(one,tW),rt(sub(one,tW)))),m=sub(mul(f,add(one,tB)),one),n=mul(mul(mul(sq(invSup),invSup),f),add(p1,mul(mul(u,p0),rat))),
  cx=[ep(I('10.4')[0])[0],ep(I('10.4')[1])[1]],icx=div(one,cx),cutNorthX2=north?div(one,add(I('.4175'),add(mul(I('.5825'),div(add(cx,icx),two)),mul(I('.75'),div(sub(cx,icx),two))))):one,
  H0=north?div(rt(mul(alpha,cutNorthX2)),w):I('.998'),astar=div(H0,sq(d0)),extra=mul(I(8),add(mul(mul(I('1.024'),astar),m),n)),total=add(mul(I('.024'),astar),extra),t0=div(T.mean,sq(d0)),JmeanErr=add(mul(I('.0141'),traceT),mul(I('.0010'),top(t0))),Jmean=neg(div(mul(rel,add(t0,[-JmeanErr[1],JmeanErr[1]])),u)),parMean=top(sub(pcMean,Jmean)),parAng=div(mul(rel,add(E,add(mul(I('.0431'),traceT),mul(I('.00027'),top(t0))))),I(3)),par=mul(mul(two,top(metric.amplitudeLogDerivative??I('1.235'))),add(parMean,parAng)),ass=mul(mul(div(rho,w),add(one,caseA)),sq(invSup)),paramFlux=mul(mul(ass,add(one,m)),par);
 return {side:north?'north':'south',traceT:hi(traceT),positiveCenterMagnitude:d0.map(x=>x.toString()),rawNormalizedMismatch:hi(p0),rawNormalizedAngularMismatch:hi(p1),relativeAssAnalytic:hi(m),crossAnalytic:hi(n),trueToTrialCapDNExtra:hi(extra),trialToNominalCapDNTotal:hi(total),trueCapScale:astar.map(x=>x.toString()),etaEndpointFluxUpper:north?hi(paramFlux):0};
}

export function actualPolarTracePrimitives(){return {trace,sc,S,N,power};}

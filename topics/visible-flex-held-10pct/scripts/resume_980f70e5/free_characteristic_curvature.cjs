'use strict';
// Every interval operation inflates each computed endpoint. Physical Fourier words are dyadic.
const pad=x=>8*Number.EPSILON*(Math.abs(x)+1), I=x=>[x,x],inflate=(l,h)=>[l-pad(l),h+pad(h)];
const plus=(a,b)=>inflate(a[0]+b[0],a[1]+b[1]),minus=(a,b)=>inflate(a[0]-b[1],a[1]-b[0]);
function times(a,b){const t=a[0]*b[0],u=a[0]*b[1],v=a[1]*b[0],w=a[1]*b[1];return inflate(Math.min(t,u,v,w),Math.max(t,u,v,w))}
function over(a,b){if(b[0]<=0&&b[1]>=0)throw Error('Interval divisor includes zero');return times(a,inflate(1/b[1],1/b[0]))}
const abs=a=>Math.max(Math.abs(a[0]),Math.abs(a[1])),scale=(a,b)=>times(a,I(b)),box=(x,e)=>inflate(x-e,x+e);
const hull=v=>[Math.min(...v.map(x=>x[0])),Math.max(...v.map(x=>x[1]))],sq=a=>{const b=times(a,a);return[Math.max(0,b[0]),b[1]]};
function root(a){if(a[0]===0&&a[1]===0)return [0,0];if(a[1]<0)throw Error('Negative square root');let out=inflate(Math.sqrt(Math.max(0,a[0])),Math.sqrt(a[1]));out[0]=Math.max(0,out[0]-1e-12);out[1]+=1e-12; if(out[0]!==0 && out[0]*out[0]*(1+4*Number.EPSILON)>a[0])out[0]=0;if(out[1]*out[1]*(1-4*Number.EPSILON)<a[1])throw Error("Square root upper check");return out}
function trig(x,cos){ // only 0<=abs(x)<.7, with the alternating remainder bounded in absolute value
 if(abs(x)>.7)throw Error('Angle too large');let t=cos?I(1):x,s=t;const z=scale(sq(x),-1);
 for(let k=1;k<=9;k++){const p=2*k+(cos?0:1);t=over(times(t,z),I(p*(p-1)));s=plus(s,t)}
 return plus(s,box(0,1e-18))}
function curveData(meta){const p=I(meta.frozen_peak),k=I(meta.turn_caps[0]),b=I(.1),l1=over(times(b,p),times(k,minus(I(1),b))),l2=over(p,k),acc=over(k,l1),th1=scale(times(k,l1),.5);
 function firstRadius(s,t){let term=t,out=I(1);for(let j=0;j<5;j++){out=plus(out,over(times(s,term),I(4*j+3)));term=over(times(term,scale(sq(t),-1)),I((2*j+2)*(2*j+3)))}return plus(out,box(0,1e-18))}
 const r1=firstRadius(l1,th1),cs1=trig(th1,true);
 function physical(s,part){const angle=part?plus(th1,times(k,minus(s,l1))):scale(times(acc,sq(s)),.5),rp=trig(angle,false),cs=trig(angle,true),r=part?plus(r1,over(minus(cs1,cs),k)):firstRadius(s,angle),rr=times(cs,part?k:times(acc,s)),q=times(r,rr);
 return {r,rp,q,a:root([Math.max(0,q[0]),q[1]])}}
 return {l1,l2,physical,acc}}
function angleTable(intervals,degree){const out=[];for(let j=0;j<=intervals;j++){const t=over(I(j),I(intervals)),t2=sq(t),den=plus(I(1),t2),cx=over(minus(I(1),t2),den),sx=over(scale(t,2),den);
 const c2=minus(sq(cx),sq(sx)),s2=scale(times(sx,cx),2),C=[I(1)],S=[I(0)];
 for(let m=1;m<=degree;m++){C.push(minus(times(C[m-1],c2),times(S[m-1],s2)));S.push(plus(times(S[m-1],c2),times(C[m-1],s2)))}
 out.push([C,S])}return out}
function bezier(f0,d0,f1,d1,h){const t=over(h,I(3));return[f0,plus(f0,times(t,d0)),minus(f1,times(t,d1)),f1]}
function evaluate(co,t){let ret=co;const b=minus(I(1),t);for(let n=co.length-1;n>0;n--){const a=[];for(let k=0;k<n;k++)a.push(plus(times(ret[k],b),times(ret[k+1],t)));ret=a}return ret[0]}
function derivative(co,h){return co.slice(1).map((a,j)=>over(scale(minus(a,co[j]),co.length-1),h))}
function bounds(eq,trace,meta,ctx,opt={}){
 const {K,g,y,fy,meanShift}=ctx,na=opt.angles||320,nr=opt.radial||72,curve=curveData(meta);
 if(K!==trace.order||K>40||g[0]!==0||y[0].slice(0,K).some(x=>x!==0)||fy[0].slice(0,K).some(x=>x!==0))throw Error('Left M and its radial slope must actually vanish.');
 const parsed=s=>{const m=s.match(/^(-?)0x([0-9a-f]+)(?:\.([0-9a-f]+))?p([+-]?\d+)$/i),f=m[3]||'';return(m[1]?-1:1)*parseInt(m[2]+f,16)*2**(Number(m[4])-4*f.length)};
 const cb=eq.core_coefficients_hex.map(parsed),shift=box(meanShift,2e-16),trueN=trace.N_even.map(parsed);
 const yDiff=y[0].slice(K+1).reduce((a,v,i)=>a+Math.abs(v-trueN[i]),0);
 // The frozen trace constant is fixed by the same complete J-average, even on a different accepted trial.
 const initN=4*yDiff+1e-14; if(!Number.isFinite(initN)||initN>1e-5)throw Error("Trial left field lies outside the frozen equator enclosure");
 const angles=angleTable(na,Math.max(32,K)),zt=angleTable(nr,1).map(([C,S],j)=>{const t=over(I(j),I(nr));return over(minus(I(1),sq(t)),plus(I(1),sq(t)))});
 const taus=zt.map(z=>scale(minus(I(1),z),.5)).concat(zt.map(z=>scale(plus(I(1),z),.5)).reverse());
 const tang=angles.map(([C,S])=>{let J=I(0),V=I(0);for(let j=0;j<cb.length;j++){const m=2*j+2,v=times(I(1-m*m),I(cb[j]));J=plus(J,times(v,C[j+1]));V=plus(V,times(over(v,I(m)),S[j+1]))}return {J,V}});
 // Uniform subbox enclosures of the two fixed warp polynomials.
 const warpL=cb.reduce((s,x,i)=>s+Math.abs((1-(2*i+2)**2)*x),0),warpD=cb.reduce((s,x,i)=>s+(2*i+2)*Math.abs((1-(2*i+2)**2)*x),0);
 const degA=6*K+64, radialDegree=69;
 const sampFactor=1/((1-(degA/na)**2/2)*(1-(radialDegree/nr)**2/2))+1e-10;
 if(!(sampFactor>1&&degA<na&&radialDegree<nr))throw Error('Spacetime sampling too coarse');
 let err=initN*10,maxK=0,maxTrialK=0,maxF=0,maxH=0,steps=0,globalMin=10,globalGrowth=0,raw=[];
 function warp(s){const v=over(s,I(.8)),v2=sq(v),v3=times(v2,v),om=minus(I(1),v);return [minus(I(1),times(v3,plus(I(10),times(v,plus(I(-15),scale(v,6)))))),over(scale(times(v2,sq(om)),-30),I(.8))]}
 for(let i=0;i<g.length-1&&g[i]<curve.l2[1];i++){const H=minus(I(g[i+1]),I(g[i]));if(!(H[0]>0 && H[1]<.008))throw Error('Unexpected physical span size');
 let B=Array.from({length:2*K+1},(_,j)=>bezier(I(y[i][j]),I(fy[i][j]),I(y[i+1][j]),I(fy[i+1][j]),H));B[K]=B[K].map(v=>plus(v,shift));
 for(const part of [0,1]){const l=[Math.max(g[i],part?curve.l1[0]:0),Math.max(g[i],part?curve.l1[1]:0)],h=[Math.min(g[i+1],part?curve.l2[0]:curve.l1[0]),Math.min(g[i+1],part?curve.l2[1]:curve.l1[1])];if(h[1]<l[0])continue;
 const len=Math.max(0,h[1]-l[0])+1e-14,time=[l[0],h[1]],phys=curve.physical(time,part),w=warp(time),qmax=phys.q[1],aw=phys.a[1],rmin=phys.r[0];
 const sw=taus.map(t=>{const s=plus(l,times(t,minus(h,l))),v=over(minus(s,I(g[i])),H);return [v,curve.physical(s,part),warp(s)]});
 const ranges=B.map(hull),tot=(which,pow,offset)=>{let a=0;for(let j=1;j<=K;j++)a+=(2*j)**pow*abs(ranges[(which?K:0)+j+(which?0:-1)]);return (a+1e-13)*(1+1e-12)/na};
 const delta=[tot(0,1),tot(1,1),tot(0,2),tot(1,2)],pR=[0,0];
 let cs=[0,0,0,0,0,0];for(let k=0;k<B.length;k++){const h0=abs(ranges[k]),d0=abs(hull(derivative(B[k],H))),side=k<K?0:1,m=side?2*(k-K):2*(k+1);cs[side]+=h0;cs[2+side]+=m*h0;cs[4+side]+=d0}
 if(cs[0]>3||cs[1]>4||Math.max(cs[2],cs[3])>32||Math.max(cs[4],cs[5])>100)throw Error('Insufficient profile remainder bound: '+cs);let minN=Infinity,minJ=Infinity,minXY=Infinity,maxXY=0,grad=0,kTrial=0;
 for(let ai=0;ai<angles.length;ai++){
 const [C,S]=angles[ai],js=tang[ai],Wj=plus(js.J,box(0,warpD/na+1e-12));
 const J=plus(I(1),times(w[0],Wj));minJ=Math.min(minJ,J[0]);let qco=[0,1,2,3].map((_,k)=>[I(0),B[K][k],I(0),I(0)]);
 for(let j=1;j<=K;j++)for(let k=0;k<4;k++){let c=qco[k];c[0]=plus(c[0],times(B[j-1][k],S[j]));c[1]=plus(c[1],times(B[K+j][k],C[j]));c[2]=plus(c[2],scale(times(B[j-1][k],C[j]),2*j));c[3]=minus(c[3],scale(times(B[K+j][k],S[j]),2*j))}
 const shape=Array.from({length:4},(_,j)=>qco.map(t=>t[j])),dots=shape.slice(0,2).map(v=>derivative(v,H));
 const [M,N,Mx,Nx]=shape.map((c,j)=>plus(hull(c),box(0,delta[j])));minN=Math.min(minN,-N[1]);
 const A2=over(minus(sq(M),phys.q),N),Am=over(M,phys.r),An=over(N,sq(phys.r));
 const eig=abs(scale(plus(A2,An),.5))+root(plus(sq(scale(minus(A2,An),.5)),sq(Am)))[1];kTrial=Math.max(kTrial,eig);
 let ratio;if(l[0]>0&&phys.a[0]>0)ratio=over(M,phys.a);else{
 // On the first cell M(0)=0; integrate the complete angular derivative bound in radius.
 let deriv=0;for(let j=1;j<=K;j++)deriv+=abs(hull(derivative(B[j-1],H)));
 const b=(deriv+1e-11)*Math.sqrt(len/60)*(1+1e-10);ratio=[-b,b]}
 const X=over(minus(I(-1),ratio),N),Y=over(minus(ratio,I(1)),N);minXY=Math.min(minXY,X[0],Y[0]);maxXY=Math.max(maxXY,X[1],Y[1]);
 const xyGrad=(abs(minus(times(Mx,N),times(M,Nx)))+aw*abs(Nx))/(J[0]*(-N[1])**2);grad=Math.max(grad,xyGrad);
 if(Math.max(abs(M),abs(N),abs(Mx),abs(Nx),abs(hull(dots[0])),abs(hull(dots[1])))>1000)throw Error('Unexpected polynomial coefficient bound');
 for(const [t,P,W] of sw){const [m,n,mt,nt]=shape.map(c=>evaluate(c,t)),[ml,nl]=dots.map(c=>evaluate(c,t)),j=plus(I(1),times(W[0],js.J)),v=times(W[1],js.V),n2=sq(n),m2q=minus(sq(m),P.q);
 const F=plus(minus(plus(times(times(P.r,n2),minus(times(j,ml),times(v,mt))),times(times(times(P.rp,j),n2),m)),times(scale(P.r,2),times(times(m,n),mt))),times(times(P.r,m2q),nt));
 const G=minus(minus(minus(times(times(P.r,n),minus(times(j,nl),times(v,nt))),times(times(P.rp,j),n2)),times(times(P.r,n),mt)),times(times(times(j,sq(P.r)),P.rp),m2q));
 pR[0]=Math.max(pR[0],abs(F));pR[1]=Math.max(pR[1],abs(G))}
 }
 if(!(minJ>.4&&minN>.4&&minXY>.1&&maxXY<4&&phys.r[0]>.99&&kTrial<4))throw Error('Trial range guard failed '+[i,part,minJ,minN,minXY,maxXY,kTrial]);
 const F=(pR[0]*sampFactor+1e-9)/(rmin*minJ*minN*minN),Hh=(pR[1]*sampFactor+1e-9)/(rmin*minJ*minN),budget=.025;
 const grow=(grad+3*phys.r[1]*phys.rp[1]*qmax*(maxXY+budget)**2)*(1+1e-10)+1e-12;
 // On the first ramp a >= sqrt(60 l), elsewhere use the positive cell lower bound.
 const wA=part?len/phys.a[0]:2*len/(root(I(60))[0]*(root(I(Math.max(0,h[0])))[0]+root(I(Math.max(0,l[0])))[0]));
 const rate=(F*wA+len*maxXY*Hh)/minN;
 // For 0<=x<1, e^x <=1/(1-x).
 if(!(len*grow<.5&&Number.isFinite(rate)))throw Error('Subdivide growth or positive time cell');
 err=(err+rate+1e-13)/(1-len*grow-1e-13);if(err>=budget)throw Error('Difference bootstrap lost '+[i,err,F,Hh]);
 const wmin=2*(minXY-budget),shapeError=(Math.max(2*qmax,4/(wmin*wmin)/(rmin*rmin))+2*aw/(wmin*rmin))*err;
 maxK=Math.max(maxK,kTrial+shapeError+1e-10);maxTrialK=Math.max(maxTrialK,kTrial);maxF=Math.max(maxF,F);maxH=Math.max(maxH,Hh);globalMin=Math.min(globalMin,minXY);globalGrowth=Math.max(globalGrowth,grow);steps++;raw.push([i,part,kTrial,err,F,Hh]);
 }}
 return {order:K,spans:steps,angularIntervals:na,radialIntervals:nr,initial_N_l1: initN,maxF,maxH,minTrialXY:globalMin,maxLogGrowth:globalGrowth,trialCurvatureUpper:maxTrialK,normalizedErrorUpper:err,exactCurvatureUpper:maxK,rows:raw}
}
module.exports={bounds};

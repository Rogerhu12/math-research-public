/* Actual complete control continuation and exact conjugacy at R607. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import './2026-12-08-e68bc6c3-R607-wide-joint-feet.mjs';
const inputs={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-07-e68bc6c3-R556-full-return-kam.mjs": "a53a9b4d78c7b637e015696ff7454a7f4a3c6fa4",
  "2026-12-07-e68bc6c3-R549-projected-rotation-drift.mjs": "e600ac5f41341129bd53d09697d6ecb44c646914",
  "2026-12-07-e68bc6c3-R592-forty-seven-complex-variation.py": "eb89e634b6f4ae3f44ceb20270dbd8587be26bf9",
  "2026-12-08-e68bc6c3-R607-wide-joint-feet.mjs": "3c3d948cbaa50949623c1b79f54e9f7810db4798",
  "2026-12-08-e68bc6c3-R607-wide-joint-feet-receipt.json": "c1ffed15ef96dbcf359043063f85b1acd91c4c42",
  "2026-12-08-e68bc6c3-R607-explicit-control-and-turn-densities.md": "46f45194e6eda04aa39fb780793ba13064784ad4"
};
for(const [p,s] of Object.entries(inputs)){
 const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==s)throw Error(p);
}
/* Directed Fourier sums for the rotation target, in the full north return. */
const U=1n<<160n;
const ceil=(a,b)=>(a+b-1n)/b;
function decimal(s,upper=true){const [a,b='']=String(s).split('.'),d=10n**BigInt(b.length),n=BigInt(a+b)*U;return upper?ceil(n,d):n/d;}
const up=(a,b)=>ceil(a*b,U),down=(a,b)=>a*b/U,div=(a,b)=>ceil(a*U,b);
function root(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)/2n;if(y>=x)return x; x=y;}}
function upperExp(x){let t=U,z=U;for(let j=1n;j<=64n;j++){t=ceil(t*x,j*U);z+=t;}if(x>U)throw Error('large positive exponential');return z+2n*t;}
function fourier(sig){
 const lo=decimal('3.141592653589793238462643383279',false),hi=decimal('3.141592653589793238462643383280'),sr=root(3n*U*U),
  al=(1114n*U-3n*(sr+1n))/1693n,ar=ceil(1114n*U-3n*sr,1693n),rate=2n*sig,M=Number(ceil(31n*U,sig));
 let pow=U,sum=U;for(let j=1n;j<=14n;j++){pow=pow*rate/(U*j);sum+=pow;}
 const step=div(U,sum);let expn=U,V=0n,D=0n;
 for(let j=1;j<=M;j++){const n=BigInt(j),l=n*al,r=n*ar,m=(l+U/2n)/U;if((r+U/2n)/U!==m)throw Error('nearest integer crossing');
  const m0=m*U,rlo=l>m0?l-m0:m0>r?m0-r:0n,rhi=[r-m0,m0-l].reduce((x,y)=>x>y?x:y);
  const t0=down(lo,rlo),t1=up(hi,rhi),sin=t0-ceil(up(up(t1,t1),t1),6n);
  if(sin<=0n)throw Error('unresolved sine');
  expn=up(expn,step);const w=ceil(expn*U*U,sin*sin);V+=w;D+=n*n*w;}
 const g=decimal('.09615',false);const tail=p=>{let a=div(expn,rate);for(let j=1;j<=p;j++)a=div(expn*BigInt(M)**BigInt(j)+BigInt(j)*a,rate);return div(a,4n*down(g,g));};
 return [root((V+tail(2))*U)+1n,root((D+tail(4))*U)+1n];
}
export function phaseBodyNeighborhood(A){
 const{I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat}=A;
 const M=(...v)=>v.reduce(mul,U),P=(...v)=>v.reduce(add,Z),out=x=>({decimal:toFloat(x),q160:x.map(String)});
 const S=I("8.154"),MM=I("1.144"),C=I("7.61"),W=I("7.01"),K=I("9.584"),u=I("1.003"),wm=I("1.726"),wi=I("1.112"),pw=I("1.515"),aw=I(".515"),
 cl=I(".457019264"),wl=I(".647640182"),e=I("1e-6"),ss=I(".00015"),g=I("4.87e-13"),gp=I("1.2e-10"),g2=I("1.27e-8"),eg=exp(mul(I(2),g)),egm=sub(eg,U),g1=mul(gp,wi);
 const DS=add(mul(egm,add(S,U)),mul(eg,add(ss,mul(g1,add(pw,e)))));
 const DM=add(mul(egm,MM),mul(eg,add(e,mul(g1,add(aw,e)))));
 const DC=add(mul(egm,add(C,U)),mul(eg,add(e,mul(g1,add(pw,e)))));
 const DW=P(mul(I(2),e),mul(egm,add(sq(pw),sq(aw))),mul(eg,P(mul(I(2),mul(pw,e)),mul(I(2),mul(aw,e)),mul(I(2),sq(e)))));
 const DK=add(mul(egm,K),mul(eg,g2));
 const dc=sub(cl,DC),dw=sub(wl,DW),p=mul(wm,pw),dp=I("2e-6"),du=gp;
 const ic=div(U,cl),iw=div(U,wl),icn=div(U,dc),iwn=div(U,dw),dic=div(DC,mul(cl,dc)),diw=div(DW,mul(wl,dw));
 // Positive telescoping products for H=S(u/C+p/W)-p M²/(WC)-p K/C.
 const T1=P(mul(DS,P(mul(add(u,du),icn),mul(add(p,dp),iwn))),
 mul(S,P(mul(du,icn),mul(u,dic),mul(dp,iwn),mul(p,diw))));
 const DM2=P(mul(I(2),mul(MM,DM)),sq(DM));
 const T2=P(M(dp,sq(add(MM,DM)),iwn,icn),M(p,DM2,iwn,icn),M(p,sq(MM),diw,icn),M(p,sq(MM),iw,dic));
 const T3=P(M(dp,add(K,DK),icn),M(p,DK,icn),M(p,K,dic));
 const DH=P(T1,T2,T3,I("1e-5"));
 const suffix=mul(I("1.001"),exp(mul(I("1.561"),DH)));
 // Positive coefficient multipliers, with absolute addenda treated separately.
 const z=mul(wm,sqrt(K)),rr=I("1.001"),wrel=exp(g),ur=add(u,du);
 const Wratio=div(wl,dw),Cratio=div(cl,dc),Qratio=M(sqrt(add(U,div(DW,wl))),wrel,Cratio),
 cr=M(rr,Qratio),cmadd=div(DM,dc),xadd=div(DS,dc);
 const pr=I("1.003"),sw=sqrt(iwn),wInv=mul(wi,wrel),cmax=div(add(MM,mul(z,mul(sqrt(W),wi))),cl),xmax=div(S,cl),pmax=p;
 const bpadd=P(M(ur,cmadd,sw,wInv),M(du,cr,cmax,sw,wInv),M(rr,z,dp,iwn,sq(wInv)));
 const baadd=P(M(ur,xadd,sw,wInv),M(du,Cratio,xmax,sw,wInv),M(rr,z,cmadd,pmax,iwn,sq(wInv)),M(rr,z,add(mul(cr,cmax),cmadd),dp,iwn,sq(wInv)));
 const gradadd=M(P(mul(cmadd,pmax),mul(add(mul(cr,cmax),cmadd),dp),I("2e-6")),sw,wInv);
 const confadd=mul(I(2),P(M(rr,z,e,iwn),M(cmadd,wm,wrel,sw)));
 const coeffRatios={bz:M(rr,Wratio),bp1:M(cr,sqrt(Wratio),wrel),bp2:M(rr,Wratio,sq(wrel)),ba1:M(Cratio,sqrt(Wratio),wrel),ba2:M(rr,cr,Wratio,sq(wrel)),grad:M(cr,sqrt(Wratio),wrel),conf1:M(rr,Wratio),conf2:M(cr,wrel,sqrt(Wratio))};
 for(const x of Object.values(coeffRatios))if(x[1]>=I("1.003")[0])throw Error("coefficient multiplier");
 for(const [x,t] of [[bpadd,".000025"],[baadd,".0013"],[gradadd,".00012"],[confadd,".00003"]])if(x[1]>=I(t)[0])throw Error("coefficient addendum");
 const values={DS,DM,DC,DW,DK,T1,T2,T3,DH,suffix,cr,cmadd,xadd,bpadd,baadd,gradadd,confadd};
 return {prices:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,out(v)])),ratios:Object.fromEntries(Object.entries(coeffRatios).map(([k,v])=>[k,out(v)]))};
}
export function finiteBodyRatio(A){const{I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat}=A,cosh=x=>div(add(exp(x),exp(sub(Z,x))),I(2));
function sums(N){let P=U,Zv=U,Av=Z,Cv=Z;for(let j=1;j<=N;j++){const n=3*j,w=mul(I(2),sq(cosh(mul(I(n),I(".002352"))))),d=I(1+n*n);P=add(P,w);Zv=add(Zv,div(w,d));Av=add(Av,div(mul(w,I(n*n)),d));Cv=add(Cv,div(mul(w,I(n)),d));}return [P,Zv,Av,Cv];}
const a=sums(46),b=sums(354),ratios=a.map((x,i)=>div(b[i],x));const R=sqrt([0n,ratios.reduce((r,x)=>x[1]>r?x[1]:r,0n)]);
const body=mul(R,I("56.734113")),t=mul(I("56.734113"),I("8.721151e-6")),s=mul(body,I("1.239982e-6")),eta=mul(I("284.231861"),I("5.544e-7")),pulse=mul(div(mul(mul(mul(I(3),I("1.042496")),I("1.621")),exp(I(".006102"))),I(".91952716")),I(".007238376"));
return {ratios:ratios.map(toFloat),R:toFloat(R),body354:toFloat(body),t:toFloat(t),s:toFloat(s),eta:toFloat(eta),pulse:toFloat(pulse),total:toFloat(add(add(t,s),add(eta,pulse)))};
}
export function completeControlBody(A,neighborhood){
 const{I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat}=A,M=(...v)=>v.reduce(mul,U),P=(...v)=>v.reduce(add,Z),out=x=>({decimal:toFloat(x),q160:x.map(String)});
 const L=I("1.561"),KP=div(M(I(3),I("1.042496"),I("1.621"),exp(I(".006102"))),I(".91952716")),b=I(".000025"),a=I(".0013");
 const energy=N=>{let cp=U,ca=Z;for(let j=1;j<=N;j++){const n=I(3*j),t=mul(n,I(".002352")),c=div(add(exp(t),exp(sub(Z,t))),I(2)),v=mul(I(2),sq(c));cp=add(cp,v);ca=add(ca,div(mul(v,sq(n)),add(U,sq(n))));}return mul(KP,sqrt(mul(L,add(mul(sq(b),cp),mul(sq(a),ca)))));};
 const e46=energy(46),e354=energy(354),mult=I("1.003"),suffix=neighborhood.prices.suffix.q160.map(BigInt);
 const scalar46=add(mul(mult,I("56.734113")),e46),scalar354=add(mul(mult,I("436.413457")),e354);
 const metricExtra=M(KP,L,add(M(I("1.2351"),I(".00003")),M(I("24.2"),I(".00012"))));
 const metric=add(mul(mult,I("284.231861")),metricExtra);
 const DH=neighborhood.prices.DH.q160.map(BigInt),ell=I(".00342"),d=sq(ell),near=I(".016001"),ip=exp(I(".006102"));
 const extraRegular=M(ip,near,P(M(exp(I(".232")),P(M(b,ell,I("2.319475")),M(a,d,I(".788364")))),M(I(".00012"),ell),M(I(".00003"),d)));
 const extraClock=M(I(".076398"),I("1.34"),sub(exp(mul(near,DH)),U));
 const oldClockSlack=sub(I(".0071"),I(".006783503"));
 if(add(extraRegular,extraClock)[1]>=oldClockSlack[0])throw Error("new pulse primitive gate");
 const pulse=M(KP,mult,I(".007238376"));
 const t=M(scalar46,I("8.721151e-6")),s=M(scalar354,I("1.239982e-6")),eta=M(metric,I("5.544e-7"));
 const total=M(I("1.00001"),suffix,P(pulse,t,s,eta));
 const reset=mul(I("117.123"),I("2.65e-10")),final=P(I("2.65e-10"),M(I(2),total,reset));
 const direction=P(M(I("167.230403"),P(M(I("993.123830"),I("8.721151e-6")),M(I("80034.723017"),I("1.239982e-6")))),M(I("161.375165"),I(".00513")),M(I("12005.862383"),I("5.544e-7")),I("1.007031"));
 const Dfinal=add(I("2.012928e-6"),mul(direction,reset));
 const vals={e46,e354,metricExtra,scalar46,scalar354,metric,extraRegular,extraClock,oldClockSlack,pulse,t,s,eta,total,reset,final,direction,Dfinal};
 return Object.fromEntries(Object.entries(vals).map(([k,v])=>[k,out(v)]));
}
export function actualPhysicalGates(A){
 const{I,U,add,sub,mul,div,sq,sqrt,exp,toFloat}=A;
 const g=div(I(7),I(2048)),dx=I("3.104e-8"),da=I("1e-13");
 const M=(...v)=>v.reduce(mul,U),P=(...v)=>v.reduce(add,A.Z),c=I(".4"),w=I(".52"),ss=I("16.2"),mm=I("6.1"),pp=I("18.3");
 const ht=P(
  mul(I(400),add(div(I(".4"),c),div(pp,w))),
  mul(ss,P(div(I(".004"),c),div(M(I(".4"),I(115)),sq(c)),div(I(30),w),div(M(pp,I(1400)),sq(w)))),
  div(M(I(30),sq(mm)),mul(w,c)),div(M(pp,I(2),mm,I(30)),mul(w,c)),
  M(pp,sq(mm),P(div(I(1400),M(sq(w),c)),div(I(115),M(w,sq(c))))),
  div(M(I(30),I(".004")),c),div(M(pp,I(23)),c),div(M(pp,I(".004"),I(115)),sq(c)));
 const align=add(mul(ht,I("2.069e-13")),mul(I(36),I("6.47e-9")));
 const v={
 rootHPrime:ht,rootAlignment:align,
 gamma:add(mul(I("1.2351"),da),mul(sq(g),dx)),
 gammaPrime:add(mul(I("24.2"),da),mul(g,dx)),
 gammaSecondNorm:add(mul(I("2501"),da),div(dx,sq(I("1.5814")))),
 hSeven:add(add(I("8.099629e-7"),I("1.416462e-7")),mul(dx,add(I(".001"),I(".00513")))),
 hSS:add(add(mul(I(".000030"),exp(mul(I(138),I(".002352")))),I("8.599074e-8")),add(I("9.985686e-5"),mul(dx,I("1.07")))),
 zRatio:sqrt(add(U,div(mul(I("1.27e-8"),sq(I("1.726"))),I(".000226961337")))),
 zInverseRatio:div(U,sqrt(sub(U,div(mul(I("1.27e-8"),sq(I("1.726"))),I(".000226961337"))))),
 psi:mul(I("1.671"),div(exp(I(".0000635")),mul(sub(U,I(".000025")),sub(U,I(".005903"))))),
 commonImage:mul(I(".00049"),sub(U,I(".005903")))
 };
 for(const[k,t]of Object.entries({gamma:"4.87e-13",gammaPrime:"1.2e-10",gammaSecondNorm:"1.27e-8",hSeven:"1e-6",hSS:".00015",zRatio:"1.001",zInverseRatio:"1.001",rootHPrime:"40000000",rootAlignment:".00001",psi:"1.682"}))if(v[k][1]>=I(t)[0])throw Error(k);
 if(v.commonImage[0]<=I(".000487")[1])throw Error("common inverse strip");
 return Object.fromEntries(Object.entries(v).map(([k,x])=>[k,{decimal:toFloat(x),q160:x.map(String)}]));
}
export function finiteHeadsAndUniformTail(K,radius,error,losses,tail){
 const{U,decimal,fourier,up,down,div,upperExp}=K;
 const r=decimal(radius,false);let E=decimal(error),lo=U,M=U,used=0n,shift=0n;const rows=[];
 const f=x=>Number(x)/2**160;
 for(const loss of losses){const s=decimal(loss,false),[v,d]=fourier(s),gi=up(v,E),di=up(d,E);
  if(di>=U||E>s/16n)throw Error("finite inverse gate");
  rows.push({loss,error:f(E),valueKernel:f(v),derivativeKernel:f(d),derivativeFee:f(di),shift:f(gi)});
  used+=s+E+gi;shift+=gi;lo=down(lo,U-di);M=up(M,U+di);E=2n*up(di,E);}
 const s=decimal(tail,false),C=decimal("11.56"),c0=decimal("6.68"),s2=down(s,s);
 const q=div(8n*up(C,E),s2);if(q>=U/2n||E>s/16n)throw Error("tail gate");
 const ds=div(q,8n*(U-q)),fac=div(c0,8n*C);
 const tailShift=2n*up(up(fac,q),s);
 used+=2n*s+div(2n*up(s2,q),8n*C)+tailShift;shift+=tailShift;
 lo=down(lo,U-ds);M=up(M,upperExp(ds));
 if(used>=r||lo<=0n)throw Error("strip gate");
 return {radius,error,head:rows,tailLoss:tail,tailQ:f(q),tailDerivativeFee:f(ds),
  remainingRadius:f(r-used),actualRadius:f((r-used)*U/M),minDerivative:f(lo),maxDerivative:f(M),shift:f(shift),
  q160:{used:String(used),minDerivative:String(lo),maxDerivative:String(M),shift:String(shift)}};
}
if(process.argv[1]?.endsWith('2026-12-08-e68bc6c3-R609-actual-locked-labels.mjs')){
 const physical=actualPhysicalGates(A),neighborhood=phaseBodyNeighborhood(A);
 const finite=finiteBodyRatio(A),body=completeControlBody(A,neighborhood);
 if(body.final.q160.map(BigInt)[1]>=A.I("2.85e-9")[0])throw Error('actual return gate');
 if(body.direction.q160.map(BigInt)[1]>=A.I(20)[0])throw Error('complete path gate');
 const kam=finiteHeadsAndUniformTail({U,decimal,fourier,up,down,div,upperExp},
  '.00155','.00000000285',['.000735','.00023'],'.00004');
 if(kam.actualRadius<=.00049893||kam.maxDerivative>=1.005901197)throw Error('actual conjugacy gate');
 const output=JSON.stringify({inputs,physical,neighborhood,finite,body,kam},null,2)+'\n';
 if(process.argv[2])writeFileSync(process.argv[2],output);else console.log(output);
}

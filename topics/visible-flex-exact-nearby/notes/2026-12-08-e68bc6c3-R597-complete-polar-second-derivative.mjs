import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function fullPolarSecondDerivative(A){

const {I,U,Z,add,sub,mul,div,sq,scale,toFloat}=A;
const S=(...v)=>v.reduce(add,Z),C=v=>I(String(v)),enc=v=>({Q160:v.map(String),range:toFloat(v)});
const r=C(".007"),den=sub(U,r),green=C("6.42");
const GL=S(div(scale(r,2),den),div(sq(r),sq(den)),C(".000022"));
const q=mul(green,GL),res=sub(U,q),G2=div(C(2),mul(sq(den),den));
const hist1=div(C(2),res),B2=div(mul(G2,sq(hist1)),res),a02=mul(C(".401"),B2);
const pa=(...v)=>[0,1,2].map(i=>S(...v.map(p=>p[i])));
const pm=(p,q)=>[mul(p[0],q[0]),S(mul(p[0],q[1]),mul(p[1],q[0])),S(mul(p[0],q[2]),mul(p[1],q[1]),mul(p[2],q[0]))];
const ps=(p,x)=>p.map(t=>mul(t,x)),pc=x=>[x,Z,Z];
const xA=C(".003"),rho=C(".02"),iu=div(U,C(".9997")),third=div(U,C(3));
const d=C(".0000012"),db=C("1.0315"),da=C(".013"),dA=C(".000343201"),dx=C(".0000004128");
const beta=mul(xA,db),alpha=mul(xA,add(U,da));
const Ld=S(U,alpha,scale(beta,1,3));
const LA=S(U,mul(d,add(U,da)),scale(mul(db,add(U,d)),1,3));
const hh=C(".040044"),LL=C(".004033");
const SA=S(mul(S(da,d,mul(xA,dA)),iu),scale(add(LA,mul(Ld,dA)),1,8),scale(S(mul(db,add(U,d)),mul(beta,dA)),1,3));
const Sd=S(mul(xA,iu),scale(Ld,1,8),scale(beta,1,3));
const invE=div(U,C(".989153")),iv=div(U,C(".99919716")),mT=C(".000426"),x1=C(".003000411"),Dc=C(".000050410");
function evaluate(inU,inM){
 const xx=mul(iv,add(inM,mul(mT,inU))),aa=add(mul(invE,inU),mul(x1,xx));
 const AP=[xA,aa,Z],A0=[mul(xA,da),mul(da,aa),scale(mul(a02,sq(aa)),1,2)];
 const BP=[beta,mul(db,aa),scale(mul(B2,sq(aa)),1,2)],aP=pa(AP,A0);
 const qp=[rho,mul(rho,xx),scale(mul(rho,sq(xx)),1,2)];
 const d1=add(mul(dA,aa),mul(dx,xx));
 function make(d2){
  const DP=[d,d1,d2],oneD=pa(pc(U),DP),inner=pa(pc(U),A0,pm(AP,DP)),bd=pm(BP,oneD);
  const L=pa(AP,DP,pm(aP,DP),ps(bd,third));
  const H=pa(ps(qp,iu),ps(inner,mul(rho,iu)),ps(L,scale(rho,1,8)),ps(bd,scale(rho,1,3)));
  const TD=pa(ps(pm(BP,H),scale(rho,1,3)),ps(pm(pa(pc(U),aP),L),scale(sq(rho),1,8)));
  const SP=pa(ps(inner,iu),ps(L,C(".125")),ps(bd,third));
  return {DP,L,H,TD,SP};
 }
 const tmp=make(Z),d2=div(tmp.TD[2],sub(U,Dc)),v=make(d2);
 const F1=add(mul(C("1.010847"),aa),mul(mul(Ld,dx),xx));
 const angle2=S(v.L[2],mul(xx,F1),scale(mul(sq(xx),C(".00296745")),1,2));
 const ph0=scale(LL,3,8),ph1=scale(v.L[1],3,8),ph2=scale(v.L[2],3,8);
 const M0=scale(S(U,sq(hh),mul(sq(rho),sq(ph0)),sq(d)),1,2);
 const M1=S(mul(hh,v.H[1]),mul(sq(rho),mul(ph0,ph1)),mul(d,d1));
 const M2=S(mul(hh,v.H[2]),scale(sq(v.H[1]),1,2),mul(sq(rho),add(mul(ph0,ph2),scale(sq(ph1),1,2))),mul(d,d2),scale(sq(d1),1,2));
 const mean2=S(M2,scale(mul(xx,M1),2),scale(mul(sq(xx),M0),2));
 const xi2=mul(iv,add(mean2,mul(mT,angle2))),A2=add(mul(invE,angle2),mul(x1,xi2));
 const R2=S(v.SP[2],mul(xx,v.SP[1]),scale(mul(sq(xx),v.SP[0]),1,2));
 const total=S(R2,mul(SA,A2),mul(add(v.SP[0],mul(Sd,dx)),xi2));
 return {a:enc(aa),xi:enc(xx),D2:enc(d2),angle2:enc(angle2),mean2:enc(mean2),A2:enc(A2),xi2:enc(xi2),S0:enc(v.SP[0]),directOutput2:enc(R2),output2:enc(total)};
}
const uu=evaluate(U,Z),mm=evaluate(Z,U),all=evaluate(U,U);
const cross=sub(sub(all.output2.Q160.map(BigInt),uu.output2.Q160.map(BigInt)),mm.output2.Q160.map(BigInt));
if(cross[0]<=0n)throw Error("positive cross coefficient");
const radius=C(".0005"),rel=C(".002"),lower=sub(U,rel),upper=add(U,rel);
const variationFactor=div(upper,sq(sq(lower))),actualWhole=mul(variationFactor,all.output2.Q160.map(BigInt));
const brackets={lowerEndMeanMax:scale(mul(C("1.001604"),sq(lower)),1,2),targetMeanMin:sub(C(".5"),radius),upperEndMeanMin:scale(sq(upper),1,2),targetMeanMax:add(C(".500802"),radius),southDirichlet:div(add(C(".001181283716"),radius),lower),northDirichlet:div(add(C(".000139738524"),radius),lower),ratioWCenter:div(C(".01831565"),mul(C("2.09"),lower))};
if(brackets.lowerEndMeanMax[1]>=brackets.targetMeanMin[0]||brackets.upperEndMeanMin[0]<=brackets.targetMeanMax[1]||brackets.southDirichlet[1]>=C(".00296745")[0]||brackets.northDirichlet[1]>=C(".00296745")[0]||brackets.ratioWCenter[1]>=C(".02")[0]||actualWhole[1]>=C("8.01")[0])throw Error("actual chart domain or remainder");
return {curvature:{GL:enc(GL),contraction:enc(q),historyDerivative:enc(hist1),BSecond:enc(B2),meanSecond:enc(a02)},rowDerivative:{SA:enc(SA),Sd:enc(Sd)},uu,mm,all,cross:enc(cross),variationFactor:enc(variationFactor),actualWhole:enc(actualWhole),radius:".0005",relativeCenter:".002",brackets:Object.fromEntries(Object.entries(brackets).map(([k,v])=>[k,enc(v)]))};

}
export function fullPolarScaleRemainder(A){

const {I,U,Z,add,sub,mul,div,sq,exp,scale,toFloat}=A;
const C=x=>I(String(x)),S=(...x)=>x.reduce(add,Z),enc=x=>({Q160:x.map(String),range:toFloat(x)});
const E=C(".0002"),ex=exp(scale(E,2)),em=sub(ex,U),er=sub(em,scale(E,2));
const TU=C(".001181283716"),M=C(".500802"),au=C(".529"),am=C("1.002");
const PA=add(C("1.001874694680"),div(U,mul(mul(C(".63429"),C("2.09")),C(".9997"))));
const uArg=add(mul(ex,E),mul(em,TU)),mArg=add(mul(ex,E),mul(em,M));
if(mArg[1]>=C(".0005")[0]||uArg[1]>=C(".0005")[0]||mArg[0]<=uArg[1])throw Error("joint cap chart radius");
const u1=add(E,scale(mul(E,TU),2)),m1=add(E,scale(mul(E,M),2));
const u2=add(mul(er,TU),mul(em,E)),m2=add(mul(er,M),mul(em,E));
const row=(u,m)=>add(mul(au,u),mul(am,m));
const price=S(mul(er,PA),mul(em,row(u1,m1)),mul(ex,S(row(u2,m2),mul(C("8.01"),sq(mArg)))));
const coefficient=div(price,sq(E));
if(coefficient[1]>=C(45)[0])throw Error("joint scale rounded coefficient");
return {radius:".0002",originalChartRadius:".0005",anchorOutput:enc(PA),transformedInput:{angle:enc(uArg),mean:enc(mArg)},remainder:enc(price),coefficient:enc(coefficient),strictBound:45};

}
export function fullPolarRawRemainder(A){

const {I,U,Z,add,sub,mul,div,sq,exp,log,scale,toFloat}=A;
const C=x=>I(String(x)),S=(...x)=>x.reduce(add,Z),enc=x=>({Q160:x.map(String),range:toFloat(x)}),pw=(x,n,d=1)=>exp(scale(log(x),n,d));
const dlo=C("2.09"),dhi=C("2.12"),D=C(".0000012"),aa=C(".003039"),rho=C(".02"),w=C(".01831565"),rmax=U;
const C0=mul(mul(rmax,dhi),mul(add(U,aa),add(U,D))),Wmin=mul(sq(dlo),sq(sub(U,D)));
const Winv=div(U,pw(Wmin,3,2)),Dnorm=mul(C0,Winv);
const Pscale=mul(mul(w,rho),dhi),pgrad=mul(dhi,C(".040044")),agrad=mul(mul(rho,dhi),scale(C(".004033"),3,8)),G0=add(sq(pgrad),sq(agrad));
function calc(radius,joint,k,capR){
 const e=C(radius),kk=C(k),deltaC=mul(mul(dhi,rmax),mul(add(C("1.5"),kk),e));
 const dP=mul(mul(rho,dhi),mul(kk,e)),dA=scale(mul(mul(rho,dhi),e),1,2);
 const twiceV=add(scale(mul(sq(dhi),e),2),scale(mul(Pscale,e),1,3));
 const gradLinear=scale(add(mul(pgrad,dP),mul(agrad,dA)),2),gradQuad=add(sq(dP),sq(dA));
 const E=joint?exp(scale(e,2)):U,Em=sub(E,U);
 const dc=add(mul(Em,add(C0,U)),mul(E,deltaC));
 const dw=S(twiceV,mul(Em,G0),mul(E,add(gradLinear,gradQuad)));
 const reserve=sub(U,div(dw,Wmin));if(reserve[0]<=0n)throw Error("raw W reserve");
 const pd=div(U,pw(reserve,3,2)),Dchange=mul(Winv,add(mul(dc,pd),mul(C0,sub(pd,U))));
 const DLip=div(Dchange,e),value=add(mul(Dnorm,C(capR)),mul(DLip,add(U,kk)));
 return {radius,joint,k,capR,reserve:enc(reserve),Dchange:enc(Dchange),DLip:enc(DLip),coefficient:enc(value)};
}
const fixed=calc(".0005",false,"1.534","8.01"),joint=calc(".0002",true,"6.06",45);
const e=C(".0002"),E=exp(scale(e,2)),Em=sub(E,U),T=C(".001181283716"),M=C(".500802");
const PA=add(C("1.001874694680"),div(U,mul(mul(C(".63429"),dlo),C(".9997"))));
const uArg=add(mul(E,e),mul(Em,T)),mArg=add(mul(E,e),mul(Em,M));
const kJoint=div(add(mul(Em,PA),mul(E,add(mul(C(".529"),uArg),mul(div(C("1.002"),C(".998")),mArg)))),e);
const kFixed=add(C(".529"),div(C("1.002"),C(".998")));
if(kJoint[1]>=C("6.06")[0]||kFixed[1]>=C("1.534")[0]||fixed.coefficient.Q160.map(BigInt)[1]>=C(6)[0]||joint.coefficient.Q160.map(BigInt)[1]>=C(34)[0])throw Error("raw rounded price");
const physical={south:mul(mul(sq(C(".01831565")),C(".998")),dhi),north:mul(mul(sq(C(".009733305")),C(".63470")),dhi)};
if(15876n*(4259n**2n+765n**2n)>=10000n*5460n**2n||15876n*(24132n**2n+4335n**2n)>=10000n*31000n**2n)throw Error("material weak pair rounding");
return {Dnorm:enc(Dnorm),C0:enc(C0),Wmin:enc(Wmin),kFixed:enc(kFixed),kJoint:enc(kJoint),fixed,joint,strict:{fixed:6,joint:34,materialWeakFixed:".00546",materialWeakJoint:".031"},physical:Object.fromEntries(Object.entries(physical).map(([side,s])=>[side,{scale:enc(s),fixedCoefficient:enc(scale(s,6)),jointCoefficient:enc(scale(s,34))}]))};

}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const inputs={'../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md':'177c61881c2ba8d3e3dcf1e885157e33c25cb9df','../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md':'05bf83f543405883f60f8faa066c40ff98050f8d'};
 for(const [p,want] of Object.entries(inputs)){const s=readFileSync(new URL(p,import.meta.url)),got=createHash('sha1').update('blob '+s.byteLength+'\0').update(s).digest('hex');if(got!==want)throw Error('Changed proved input '+p+' '+got);}
 const s=JSON.stringify({fixed:fullPolarSecondDerivative(A),scale:fullPolarScaleRemainder(A),raw:fullPolarRawRemainder(A)})+'\n';process.stdout.write(s);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(s),sha256:createHash('sha256').update(s).digest('hex')})+'\n');
}

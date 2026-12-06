import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,ONE,one,add,sub,neg,mul,div,sq,ep,upper}=pairedFieldPrimitives();
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=x=>[root(x[0]*ONE),root(x[1]*ONE)+1n],exp=x=>[ep(x[0])[0],ep(x[1])[1]];
function pow(a,n){let out=one;while(n){if(n%2)out=mul(out,a);n=Math.floor(n/2);if(n)a=sq(a);}return out;}
/* mRel and mixed are upper bounds on the complete 1.01-weighted material
 * coefficient sums of the two raw-derivative/conormal conversions. */
export function rawConormalFar({mRel,mixed,capConstant,capError},m,n){
 const d=n+1-m;if(d<100||m<0)throw Error('nonseparated material endpoint block');
 const q=div(I(100),I(101)),tail=pow(q,d),sig=sub(I('.00995'),div(one,I(2*d))),
  sym=sqrt(add(one,exp(neg(mul(I(4*m),sig))))),lift=sqrt(mul(I(3*d),exp(div(one,I(3*d))))),
  K=add(mul(I(mRel),add(I(capConstant),I(capError))),I(mixed)),raw=mul(mul(mul(mul(I('1.000016'),tail),sym),lift),K),
  basic=mul(mul(mul(I('1.000016'),tail),sqrt(add(one,pow(q,4*m)))),I(capError)),all=add(raw,basic),factor=I(1+3*(n+1));
 return {m,n,convertedAdditional:upper(raw[1]),genuine:upper(basic[1]),total:upper(all[1]),oneDerivative:upper(mul(all,factor)[1])};
}

export function finalRawPortPrices(){
 const params=[
  {mRel:'.000032812390',mixed:'.000011441088',capConstant:'.225624',capError:'.000797577',history:'.0025',normalDev:'.000424132',normalizedGap:'.000068764247'},
  {mRel:'.000005391404',mixed:'.000000857062',capConstant:'.143435',capError:'.000069889',history:'.00030',normalDev:'.000043109',normalizedGap:'.000007193740'}
 ],endpoint=[],weak=[];
 for(let i=0;i<2;i++){const p=params[i],a=I(p.capConstant),m=I(p.mRel),n=I(p.mixed),delta=I(p.capError),r=I(p.history),d=I(p.normalDev),w=i?I('.0097333034'):exp(I(-4)),
  raw=mul(I(8),add(mul(m,add(a,delta)),n)),D=div(mul(mul(a,add(one,r)),add(one,m)),sq(sub(one,d))),gap=mul(sq(w),I(p.normalizedGap)),f=mul(D,gap);weak.push(f);
  endpoint.push({name:i?'north':'south',additionalHhalfToDual:upper(raw[1]),totalFromNominal:upper(add(delta,raw)[1]),fullTrialMeridionalCoefficient:upper(D[1]),actualRawTraceGap:upper(gap[1]),actualWeakCutForcing:upper(f[1]),far:[2048,4096].map(j=>rawConormalFar(p,46,j))});
 }
 const both=sqrt(mul(I('1.000016'),add(sq(weak[0]),sq(weak[1]))));
 return {endpoint,cutToCutWeakRHS:upper(both[1]),includingReducedAnnularResidualAndKW:upper(add(both,I('.000000006409'))[1])};
}
if(process.argv[1]?.endsWith('R487-low-schur-complete-raw-polar-ports.mjs'))console.log(JSON.stringify(finalRawPortPrices(),null,2));

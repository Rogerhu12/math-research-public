import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
const {ONE,I,as,div,add,sub,neg,sq,mul,min,max,ep,one,zero,two,upper}=pairedFieldPrimitives();
function integerRoot(n){if(!n)return 0n;if(n<0n)throw Error('negative square root');let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const q=(x+n/x)>>1n;if(q>=x)return x;x=q;}}
const rt=z=>[integerRoot(z[0]*ONE),integerRoot(z[1]*ONE)+1n],clip=(x,a,b)=>{const z=[max(x[0],a),min(x[1],b)];if(z[0]>z[1])throw Error('incompatible physical bounds');return z;};
function angularWeights(H){
 const N=4*H,table=new Map([[0,one],[H,zero],[2*H,neg(one)]]),a=as(.43),num=sub(one,sq(a)),den=add(one,sq(a));
 function cosine(k){k=((k%N)+N)%N;if(k>N/2)return cosine(N-k);if(k>H)return neg(cosine(N/2-k));if(!table.has(k))table.set(k,rt(div(add(one,cosine(2*k)),two)));return table.get(k);}
 return Array.from({length:H+1},(_,i)=>{const c=cosine(Math.min(2*H,2*i+1)),jac=div(num,add(den,mul(two,mul(a,c))));return div(jac,I((i===0||i===H?2:1)*H));});
}
export function pricePhaseVolumeNorm(runtime,data,H=128){
 const fields=trueAngularWeakRows(1,H,'.045'),weight=angularWeights(H),
  packet=packBalancedJets(runtime),radius=physicalRadiusOracle(data,runtime.state.gamma,runtime.state.lambda_metric),paid=[];
 const south=4.67141821484562,north=6.23092033107799,cc=I('.00000000008959390')[1],tot=[zero,zero,zero],mx=[0n,0n,0n];
 visitBalancedElements(packet,[south,north],(i,l,r,co)=>{
  if(r<=south||l>=north)return;
  const met=radius.atMaterial(l,r),w=met.w,w2=sq(w),u=clip(met.u,I('.04466')[0],I('.38956')[1]),
   kn=[max(0n,-met.k[1]),min(I('9.543')[1],max(0n,-met.k[0]))];
  if(kn[0]>kn[1])throw Error('invalid continuous curvature interval');
  const wave=div(rt(kn),w),local=[zero,zero,zero];
  fields.observeFields(co,met,(k,boxes,rad)=>{
   const [v,P,A,X,M,C]=boxes.map((a,i)=>[a[0]-rad[i],a[1]+rad[i]]),W=clip(add(sub(mul(two,v),add(sq(P),sq(A))),[-2n*cc,2n*cc]),I('.63144')[0],I('4.42429')[1]),S=rt(W),p=mul(w,P),R=div(p,S),
    A0=div(mul(w2,mul(wave,C)),S),B0=mul(wave,add(mul(u,S),mul(C,R))),B1=mul(u,M),
    D0=add(mul(u,X),mul(sq(wave),p)),D1=mul(wave,mul(M,R)),factor=div(I(4),sq(W)),
    zz=[sq(A0),add(sq(B0),sq(B1)),add(sq(D0),sq(D1))];
   for(let j=0;j<3;j++){const val=mul(factor,zz[j]);local[j]=add(local[j],mul(weight[k],val));mx[j]=max(mx[j],val[1]);}
  },true);
  const len=sub(as(r),as(l));for(let j=0;j<3;j++)tot[j]=add(tot[j],mul(len,local[j]));paid.push([l,r]);
  if(paid.length%500===0)console.log('PHASE_NORM_PROGRESS',paid.length);
 });
 paid.sort((a,b)=>a[0]-b[0]);if(paid[0][0]!==south||paid.at(-1)[1]!==north||paid.some((p,i)=>i&&p[0]!==paid[i-1][1]))throw Error('uncovered main band');
 const rmax=mul(div(I('1.10505216'),I('.919523')),ep(I('.015657')[1])),price=mul(sq(rmax),rt(tot.reduce(add,zero)));
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',actualAnalyticPhaseLock:true,
  parameterRadius:'8.959390e-11',halfCircleCells:H,materialTimeCover:[south,north],cells:paid.length,weightedSquareVolumes:tot.map(x=>upper(x[1])),coefficientMaxSquared:mx.map(upper),rmax:upper(rmax[1]),
  fullScalarPhaseRieszUpper:upper(price[1]),weightedSquareVolumeQ128:tot.map(x=>String(x[1])),priceQ128:String(price[1])};
}
if(process.argv[1]?.endsWith('R487-oriented-phase-volume-norm.mjs')){const P=readVerifiedPhysicalCache(process.argv[2],process.argv[3]);console.log('COMPLETE_PHASE_RIESZ '+JSON.stringify(pricePhaseVolumeNorm(P.makeRuntime(),P.metricData)));}

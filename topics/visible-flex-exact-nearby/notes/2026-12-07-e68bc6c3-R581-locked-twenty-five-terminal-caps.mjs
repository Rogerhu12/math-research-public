/* Physical R580, complete meridians through 354. The original two slope primitives are retained. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {lockedTube} from './2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs';
const {I,Z,U,add,sub,mul,div,sq,sqrt,toFloat}=Q;
const prefix='./2026-12-07-e68bc6c3-';
const read=k=>readFileSync(new URL(prefix+k,import.meta.url),'utf8');
const record=k=>JSON.parse(read(k));
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U);
const upper=a=>toFloat(a)[1],lower=a=>toFloat(a)[0];
function pinned(k,blob){
 const s=read(k);if(createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0'+s).digest('hex')!==blob)throw Error(k);return s;
}
function once(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);}
function evaluate(s,k){return Function(...Object.keys(Q),s+'\nreturn '+k)(...Object.values(Q));}
function polarPoisson(rows,raw,polar){
 const trim=s=>s.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','');
 let h=trim(polar).split('if(process.argv')[0];
 h=once(h,"baselineFlux=I(north?'4.828840e-14':'8.46263e-13'),baseGap=div(baselineFlux,astar)","baseGap=I(north?'6.979e-19':'1.145e-16')");
 for(const a of ['a','y','p'])h=once(h,'scale(mul(w2hi,'+a+'),2)','mul(w2hi,'+a+')');
 const gap=evaluate(h,'projectedCapGap');
 const energy='4.505093e-11',p=rows.polar.map((a,i)=>gap(24,!!i,a.cut,{energy,zeroQuintic:true}));
 let c=trim(raw).split('if(typeof process')[0];
 c=once(c,"I('.000064895')","I('.000042486')");
 c=once(c,"const q=I('2.849424e-12'),qp=I('2.047814e-11'),qa=I('2.436718e-12');","const q=Z,qp=Z,qa=Z;");
 c=once(c,"prod(I('1.01'),I('1.01'),I('1.01'))","Array(24).fill(I('1.01')).reduce(mul,U)");
 c=once(c,'sqrt(I(7))','sqrt(I(49))');c=once(c,'sqrt(I(6))','sqrt(I(48))');
 c=once(c,"I('2.135727e-9')","I('4.505093e-11')");
 c=c.replace(/const jet=\(side===[^;]+;/,"const idx=side==='south'?0:1,jet=rows.polar[idx].cut.map(I);");
 c=once(c,'prod(I(2),sq(wh),c)','mul(sq(wh),c)');c=c.replaceAll('prod(I(9),','prod(I(72),');
 c=once(c,'const Delta0=sum(I(base0),div(add(annularP,polarNormal),sq(wl)));','const Delta0=I(p[idx].fullSlopeGapOverRadiusSquared);');
 c=once(c,'const Delta1=sum(I(base1),div(add(annularAngular,polarAngular),sq(wl)));','const Delta1=I(p[idx].fullAngularDerivativeGapOverRadiusSquaredLowerStrip);');
 return Function(...Object.keys(Q),'rows','p',c+'\nreturn priceR559()')(...Object.values(Q),rows,p).caps.map(({side,curvatureChange,curvatureTotal,p0,p1,angularMultiplier,derivativeMultiplier,Qbridge,zeroTurnL2Squared,relativeRaw,rawVersusNaturalPoissonExcess})=>({side,curvatureChange,curvatureTotal,p0,p1,angularMultiplier,derivativeMultiplier,Qbridge,zeroTurnL2Squared,relativeRaw,rawVersusNaturalPoissonExcess}));
}
export function price(mid,outer,rows,template,grid,comparator,plateaux,raw,polar){
 let code=template.slice(template.indexOf('const sum='),template.indexOf('export function'));
 code=once(code,"I('1.681389e-9')","I('4.505093e-11')");
 code=once(code,"mul(I('1.25'),I(x))","I(x)");
 code=once(code,"i===56,I('1.235')","false,I('1.235')");
 const nat=evaluate(code,'natural')(mid,outer,{jets:rows.middle,s:rows.polar[0].jets,n:rows.polar[1].jets});
 const [S,Sp,N,Np]=nat.summary;
 const w=I('1.004'),b=I('.5507'),M=I('1.141'),k=I(plateaux[0].referenceIntrinsicKTimesRadiusSquaredLower);
 if(mid.upper.slice(31,34).some(r=>r[7]*1.000000001>=1.004)||mid.groups[31]>4.54||mid.groups[34]<4.670)throw Error('southern radius');
 const d0=sub(div(mul(k,I('.6444')),sq(w)),I('1.885e-9'));
 const dx=I(S.dX),dm=I(S.dM),dc=I(S.dC);
 const rawSouth=sub(mul(sub(U,div(dc,b)),d0),sum(prod(I('2.88'),dx),prod(I(2),M,dm),div(prod(dc,sq(M)),b),mul(dx,dc),sq(dm)));
 const maxF=I(Math.max(...nat.summary.map(x=>x.F)));
 const eta=div(I('4.505093e-11'),I(16)),subK=prod(I('2499.092'),I('2.973'),eta);
 const northK=div(sub(I(plateaux[1].referenceIntrinsicKTimesRadiusSquaredLower),subK),I('2.973'));
 const southK=div(sub(k,subK),I('2.973'));
 const frame=[rawSouth,sub(prod(northK,I('1.12')),maxF),prod(southK,I('.644')),sub(prod(I('.0134'),I('1.12')),maxF),sub(prod(I('.25'),I('1.12')),maxF),sub(prod(I('.995'),I('.644')),maxF)];
 if(frame.some(x=>lower(x)<.00001665))throw Error('exterior determinant');
 const lambda=div(I('.0000226'),prod(sq(I('4.43')),I('4.43'),I(34))),local=I('.00008'),f=I('.23261'),zeta=I('3.043');
 const m=354,n=I(3*m),cuts=comparator.fields.find(row=>row.locked).cap;
 const seam=cuts.map((p,i)=>{
  const dg=I(p.gap),a=mul(I('.11'),dg),h=prod(I(3),I('3.860'),I('.027'),sq(I(i?'.009734':'.018316')),I('1.000001'),dg);
  const fraction=div(sum(div(prod(a,n,I('1.005')),local),div(prod(h,I('11.474')),lambda)),sq(f));
  return {slope:upper(dg),fraction:upper(fraction),freeTraceLoss:upper(div(prod(I(2),h),sq(f))),normalizedCut:upper(prod(I('1.0000161'),add(mul(a,n),h)))};
 });
 const worst=I(Math.max(...seam.map(x=>x.fraction))),P=div(I('11.474'),I('3.14'));
 const exterior=div(prod(sub(U,worst),sq(f),lambda),add(sq(P),sq(add(U,mul(P,zeta)))));
 const num=sqrt(I('1.000000001'));let co=U;
 for(let j=1;j<=m;j++)co=add(co,div(I(2),sqrt(I(1+9*j*j))));
 const C=mul(sqrt(co),num),R=I('1.1e-9'),W=I('.629'),kap=I('2.297958e-13');
 const product=sum(div(I(2),W),I('25.467'));
 const rho=sum(prod(I(3),R,C,product),div(prod(I(3),I('12.1'),kap),W));
 const deltaV=add(rho,sum(div(prod(I(3),I('12.1'),I('4.36e-14')),W),div(prod(I(3),sq(I('1.724')),I('1.885e-9')),mul(sq(W),sqrt(W)))));
 const fullCut=I(Math.max(...cuts.map(p=>upper(add(I(p.full46),prod(I('1.0000161'),I(p.gap),I('.11'),I(1062-138)))))));
 const field=sum(I('3.856512e-6'),deltaV,fullCut,I('1e-8')),etaCol=I('9.815628e-7');
 code=grid.slice(grid.indexOf('const hi='),grid.lastIndexOf('\nconst mid='));
 const rhoLine=code.slice(code.indexOf('const C='),code.indexOf('\n const a='));
 code=once(code,rhoLine,'const rho=I("'+String(upper(rho)+1e-15)+'");');
 const group=mid.upper[56];mid.upper[56]=group.map((v,j)=>Math.max(v,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][j]));
 const mesh=evaluate(code,'count')(mid,m,'.06');
 const poisson=polarPoisson(rows,raw,polar);
 return {state:'R580',poisson,range:[0,m],natural:nat,exteriorFrame:frame.map(lower),exteriorMinEigenvalue:lower(lambda),seam,wingCoercivity:lower(exterior),productConstant:upper(C),residualPotential:upper(rho),fieldDifference:upper(field),amplitudeDifference:upper(etaCol),wholeDifference:upper(sqrt(add(sq(field),sq(etaCol)))),mesh};
}
const mid=record('R539-middle-radial-coefficient-receipt.json'),outer=record('R539-outer-polar-coefficient-receipt.json');
console.log(JSON.stringify(price(mid,outer,lockedTube(true,true).rows,pinned('R568-complete-positive-graphs.mjs','067ee74917316894af5a1611f33aa6c2936761cc'),pinned('R581-graded-meridional-mesh.mjs','9b9886401b83bc62572c8dd7da01a2ee6890938e'),record('R581-complete-material-transfer-receipt.json'),record('R575-cutoff-strips-receipt.json').curvature,pinned('R556-raw-polar-response.mjs','0b8089a41d64c9f106c9866ca9ce616ed6ef09a6'),pinned('R562-complete-projected-polar-gap.mjs','c88d4464fad50b7424b1de77fb2fd32eeb580d41')),null,2));

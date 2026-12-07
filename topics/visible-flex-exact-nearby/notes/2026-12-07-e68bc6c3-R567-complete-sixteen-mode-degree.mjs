/* Exact-decimal specialization for the physical R497 trial, with an optional crossing shell. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

const root = './2026-12-07-e68bc6c3-R539-';
function kernel(name,hash){
 const code=readFileSync(new URL(root+name+'.mjs',import.meta.url),'utf8');
 if(createHash('sha1').update('blob '+Buffer.byteLength(code)+'\0').update(code).digest('hex')!==hash)
  throw Error('changed rational kernel '+name);
 return code.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','').split('if(process.argv')[0];
}
function replaceOnce(s,before,after){
 if(s.split(before).length!==2)throw Error('changed specialization point');
 return s.replace(before,after);
}
const middleCode=kernel('middle-radial-jet-prices','98a32d31ce81a3b13dcc56ca8b4f22cb11bbc71f');
const originalMiddle=replaceOnce(middleCode,"const F=supportsShell?mx(shellFree,q(m===3?'5.59948e-9':'5.52433e-9')):shellFree;","const F=mul(j,q('1.885e-9'));");
const middle=Function(originalMiddle+'\nreturn middleDirectionalRows;')();
const polarCode=kernel('outer-polar-green-prices','78896dc4ff8094ec4173b304f67f00d2ae9f06c5');
const polar=Function(polarCode.replace(/const polarShift=add\([^\n]+/,'const polarShift=0n;').replace("q('1.70e-9')","q('2.941e-10')")+'\nreturn polarDirectionalRows;')();
const weakCode=kernel('true-newton-remainder','c951f67b54d49af07417d25e15f13e97b223175d');
const strongCode=kernel('nonlinear-radial-degree','94944f6fafa4c164b6969656bc6691db736629a5');
const arithmetic=strongCode.slice(0,strongCode.indexOf('function estimate('));
const estimateCode=replaceOnce(strongCode.slice(strongCode.indexOf('function estimate('),strongCode.indexOf('function nonlinearRadialDegree')),
 'cut:weak.cap[b].rawNormalized',"cut:show(add(q('3.50e-10'),q(weak.cap[b].rawNormalized)))");
const finish=Function(arithmetic+`
return function(r,first,radius,scale,options){
 const cost=q('1987.763'),data=[['.0183156','.225','8.46263e-13'],['.00973327','.143','4.828840e-14']];
 const primitive=data.map(([w,c,force])=>{const W=q(w),H=div(q(force),q(c)),d=div(H,sq(W));
  const n=q(45),dpCost=q(170);
  return {source:div(mul(q('.112'),H,d),q(2)),field:mul(q('1.0000161'),d,add(mul(q('.112'),dpCost),mul(q('.57'),sq(W)),mul(q('.00069'),root(n)),mul(q('.11'),n,root(n))))};});
 const field=add(primitive.map(p=>p.field).reduce(mx),q('1e-8')),eta=q('1.6e-7');
 const shell=options?.geometry; const delta=add(norm2(field,eta),shell?q(shell.operator):0n),den=U-mult(cost,delta),M=div(cost,den);
 const src=mul(q('1.000008'),add(...primitive.map(p=>p.source)));
 const force=add(src,shell?mult(q(shell.unit),q(options.width)):0n);
 const correction=div(add(q(first),mult(cost,force)),den),bound=add(correction,mult(M,q(r.rawWeak.total)));
 for(const ratio of [r.middleJetRatio,...r.polarJetRatios,...r.polarCutRatios])if(q(ratio)>=U)throw Error('strong face escaped');
 const phasePrice=shell?mul(q('1.010'),norm2(mul(q('12.080690'),root(div(q(30),q(14)))),div(q('60.322166'),q(16)))):0n;
 return {m:15,initialResponse:first,width:options?.width??'0',physicalFaceMargin:shell?(()=>{const z=mult(q('.0134955'),q(options.width))-q('2.535e-10')-mult(phasePrice,bound);const unit=10n**17n;return z>=0n?show(z/unit*unit):'-'+show(-z);})():undefined,footResponsePerEnergy:shell?show(phasePrice):undefined,energyTube:r.energy,sixJetFactor:scale,polarComplexRadius:radius,rawDerivativeChange:show(delta),rawInverse:show(M),primitiveSourceChange:show(src),firstRaw:show(correction),completeNonlinearRemainder:r.rawWeak.total,energyAfterInversion:show(bound),
  energyRatio:show(div(bound,q(r.energy))),middleJetRatio:r.middleJetRatio,collarJetRatios:r.polarJetRatios,cutJetRatios:r.polarCutRatios,polarComplexT:r.rawWeak.cap.map(v=>v.complexT),maximumRelativeWChange:r.rawWeak.maximumRelativeWChange,radialZero:q(r.energy)>bound};
};`)();
// Directed widths through 8e-6, expanded from the actual 178-cell coefficient receipt.
export const crossingEnvelope={operator:'.000000800',unit:'2.576382e-8',strong:'9.807e-9',locus:[2.490,.094,.682,.790,.268,.014,52.30,1.594,.628,.390,1.952,.809,.409,.137,.038,.003431]};
export function physicalSixteenTube(mid,outer,energy,scale,radius,first,options=null){
 if(!Number.isInteger(radius)||radius<200||radius>1000)throw Error('polar continuation radius');
 const m=15;
 if(options){if(!(Number(options.width)>0&&Number(options.width)<=8e-6))throw Error('unsupported shell width'); mid={...mid,upper:mid.upper.map(r=>r.slice())};
  mid.upper[56]=mid.upper[56].map((x,j)=>Math.max(x,options.geometry.locus[j]));
 }
 const weak=Function((options?weakCode.replace("const small=mul(q('.00001')","const small=mul(q('.0001')"):weakCode).replace("q(m===3?'1.031':'1.073')","q('1.162')").replace("q('1001.1')",`q('${radius+1}.1')`).replace('q(1001)',`q(${radius+1})`).replace('q(1998)',`q(${2*(radius-1)})`)+'\nreturn quote;')();
 const estimate=Function('middleDirectionalRows','polarDirectionalRows','tubeWeakRemainder',arithmetic+estimateCode+'\nreturn estimate;')(middle,polar,weak);
 const zero={energy,strong:Array(96).fill('0')},cap={energy,strong:Array(240).fill('0'),cut:'3.50e-10'};
 if(options)zero.strong[56]=options.geometry.strong;
 const table={middle:middle(mid,m,zero),polar:[false,true].map(n=>polar(outer,m,n,cap))};
 const r=estimate(m,mid,outer,energy,scale,table,{reference:'0',extraStrong:options?{56:options.geometry.strong}:{}});
 const result=finish(r,first,radius,scale,options);
 const maxBand=table.middle.filter((_,i)=>mid.groups[i]<6.23094&&mid.groups[i+1]>4.6714);
 result.bandUpper=maxBand[0].map((_,j)=>Math.max(...maxBand.map(v=>Number(v[j])))*Number(scale)*(1+1e-12));
 return result;
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=k=>JSON.parse(readFileSync(new URL(root+k+'-coefficient-receipt.json',import.meta.url)));
 const [energy,scale,radius,first,width]=process.argv.slice(2);
 if(width){const original=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R567-complete-sixteen-mode-degree-receipt.json',import.meta.url)));
 const priced=crossingBudget(original.crossing,'8e-6');
 if(Math.hypot(priced.field,priced.eta)*(1+2e-13)>=Number(crossingEnvelope.operator)||priced.strong>=Number(crossingEnvelope.strong)||priced.locus.some((x,j)=>x>=crossingEnvelope.locus[j])||original.crossing.unitResidual>=Number(crossingEnvelope.unit))throw Error('crossing estimate exceeds budget');}
 const options=width?{width,geometry:crossingEnvelope}:null;
 console.log(JSON.stringify(physicalSixteenTube(read('middle-radial'),read('outer-polar'),energy,scale,Number(radius),first,options),null,2));
}

// Direct crossing-envelope calculation uses the same Q160 interval arithmetic as R562.
import {I,Z,U,add,sub,mul,div,sq,sqrt,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function crossingBudget(r,xiNum) {
 const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),size=x=>[abs(x),abs(x)],top=x=>toFloat(x)[1],bot=x=>toFloat(x)[0],ci=x=>I(String(x));
 const B=Object.fromEntries(Object.entries(r.allAngleBounds).map(([key,[l,h]])=>{
   const lo=I(l),hi=I(h),fee=mul(ci('2e-13'),sum(U,size(lo),size(hi)));return [key,[sub(lo,fee)[0],add(hi,fee)[1]]];}));
 const W=B.W,w=B.w,iw=div(U,w),iw2=sq(iw),J=div(U,mul(W,sqrt(W))),JL=div(prod(I('1.5'),J),W),D=B.D;
 const C=size(B.C),X=size(B.X),M=size(B.M),p=size(B.p),aa=size(B.a),v=size(B.v),u=size(B.u),K=size(B.K),k=size(B.k),F=size(B.F);
 const L=I(1/2048),t=I('1.000008'),len=mul(I('4.015625'),L),xi=I(xiNum),A=I('2.32'),A1=I('.789'),A2=I('3.132');
 const V=sum(mul(I(2),K),div(mul(I(3),F),W)), cp=sum(C,X);
 const beta=mul(J,sum(mul(sum(mul(u,A),p),cp),prod(V,p,A),prod(I(2),M,sum(aa,A1))));
 const G=mul(J,sum(mul(X,A2),mul(sum(prod(I(2),u,M),mul(V,aa)),A1),prod(sq(w),V,A),
   mul(sq(w),sum(mul(I(2),cp),prod(I(4),K,v),mul(F,sum(I(2),div(mul(I(3),sum(mul(I(2),v),W)),W)))))));
 const d2=prod(sq(L),xi),d1=prod(L,xi),ee=mul(I('2.000001'),d2),Y0=Z,Y1=Z,Ya=Z,Y2=Z;
 const dv=sum(Y0,mul(d2,A)),dp=sum(mul(w,Y1),mul(d1,A)),da=sum(mul(w,Ya),mul(d2,A1));
 const dw=sum(mul(I(2),dv),mul(ee,I('2.56')),prod(sum(U,ee),iw2,sum(prod(I(2),p,dp),sq(dp),prod(I(2),aa,da),sq(da))));
 const hij=(base,extra)=>sum(prod(ee,sum(U,base)),prod(sum(U,ee),sum(Y2,mul(iw2,extra))));
 const dC=hij(C,sum(mul(d2,A2),prod(u,d1,A),mul(d1,p)));
 const dM=hij(M,sum(mul(d1,A1),prod(u,d2,A1),mul(d1,aa)));
 const dX=hij(X,sum(mul(xi,A),prod(u,d1,A),mul(d1,p)));
 const DJ=mul(JL,dw),DD=sum(mul(J,dC),mul(C,DJ)),DS=sum(mul(J,dM),mul(M,DJ)),DG=sum(mul(J,dX),mul(X,DJ));
 const dK=sum(prod(ee,K),prod(sum(U,ee),xi,iw2));
 const bareN=mul(J,I('1.885e-9')), actualN=mul(F,J),dn=sum(bareN,actualN);
 const dPot=sum(mul(I(2),sum(mul(k,DJ),mul(J,xi))),prod(I(3),sq(w),sum(div(dn,W),prod(I('.000001'),sum(div(ee,W),div(dw,sq(W)))))));
 const op=sum(DD,prod(I(2),DS,t,sqrt(mul(I(45),len))),prod(sq(t),len,sum(mul(I(45),DG),dPot)));
 const d1g=sum(mul(DD,p),mul(D,dp),mul(DS,aa),prod(M,J,da));
 const dg=mul(I(2),sum(DG,DD,mul(I(2),sum(prod(K,J,dv),prod(K,v,DJ),prod(J,v,dK)))));
 const oy=sum(I(2),div(I('7.68'),W));
 const een=sum(mul(dn,oy),prod(I('.000003'),sum(div(sum(mul(I(2),dv),dw),W),div(mul(I('2.56'),dw),sq(W)))));
 const mg=mul(sq(w),sum(dg,een,mul(ee,I(150))));
 const opeta=div(sum(prod(sqrt(len),I('22.87'),div(dw,prod(I(2),W,sqrt(W)))),prod(len,t,sum(mul(I('22.87'),d1g),mul(I('1.234'),mg)))),I(16));

 const baseF=mul(J,I('1.885e-9'));
 const fStrong=sum(baseF,prod(xi,iw2,sum(I(r.fourWeakCoefficients[0]),mul(L,beta),prod(sq(L),G))));
 const rawEta=mul(J,sum(mul(iw2,sum(mul(W,I('32')),mul(I('2'),sum(mul(p,cp),prod(I(2),aa,M))))),
 mul(I('1.235'),sum(mul(I(2),cp),prod(I(4),K,v),mul(F,sum(I(2),div(mul(I(3),sum(mul(I(2),v),W)),W)))))));
 const locus=[div(U,D),div(mul(J,X),D),div(prod(I(2),J,M),D),div(mul(J,sum(mul(u,cp),mul(V,p))),D),div(mul(J,sum(prod(I(2),u,M),mul(V,aa))),D),div(mul(J,V),D),div(rawEta,D),w,iw,u,div(mul(J,cp),D),J,D,mul(J,M),mul(J,X),K].map(top);

const fieldRaw=I('.000000616947'),cost=I('1987.763'),delta=sum(fieldRaw,sqrt(sum(sq(op),sq(opeta)))),Mraw=div(cost,sub(U,mul(cost,delta)));return {field:top(op),eta:top(opeta),delta:top(delta),inverse:top(Mraw),strong:top(fStrong),locus,originalPart:top(baseF),dw:top(dw),dC:top(dC),dX:top(dX),dM:top(dM),beta:top(beta),G:top(G)};}


export function directionalRowsForLockedField(mid,outer){
 const mapped={...mid,upper:mid.upper.map(row=>row.slice())};
 mapped.upper[56]=mapped.upper[56].map((x,j)=>Math.max(x,crossingEnvelope.locus[j]));
 const E='2.0e-9',f=Array(96).fill('0');f[56]=crossingEnvelope.strong;
 const p={energy:E,strong:Array(240).fill('0'),cut:'3.50e-10'},s=polar(outer,15,false,p),n=polar(outer,15,true,p);
 return {jets:middle(mapped,15,{energy:E,strong:f}),s:s.jets,n:n.jets,cut:[s.cut,n.cut]};
}

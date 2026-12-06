import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,ONE,one,two,zero,add,sub,neg,mul,div,sq,ep,upper,absTop,max}=pairedFieldPrimitives();
const cadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],csub=(a,b)=>[sub(a[0],b[0]),sub(a[1],b[1])],
 cmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))],
 cinv=a=>{const d=add(sq(a[0]),sq(a[1]));return [div(a[0],d),neg(div(a[1],d))];};
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const z=(x+n/x)>>1n;if(z>=x)return x;x=z;}}
const rt=x=>[root(max(0n,x[0])*ONE),root(max(0n,x[1])*ONE)+1n];
function midRad(q){const m=(q[0]+q[1])>>1n,v=Number(m)/2**128;return [v,upper(max(m-q[0],q[1]-m))+(2*Math.abs(v)+1)*1e-15];}
function materialBasis(N,width,K){
 if(![1024,4096].includes(N)||K<1)throw Error('unrecognized material circle');
 const a=as(.43),wl=I(width),es=[ep(wl[0])[0],ep(wl[1])[1]],rho=div(sub(es,a),sub(one,mul(es,a))),rad=div(one,es),J=div(mul(rad,sub(one,sq(a))),mul(sub(rad,a),sub(one,mul(a,rad)))),
  wt=[one];for(let j=1;j<=220;j++)wt.push(mul(wt[j-1],rho));
 const weights=Float64Array.from(wt,q=>upper(q[1])),stepChange=upper(J[1])*3.141592653589794/N*(1+1e-14),nq=N/4,
  cR=new Float64Array((N/2+1)*(K+1)),cI=new Float64Array(cR.length),sR=new Float64Array(cR.length),sI=new Float64Array(cR.length),
  ce=new Float64Array(K+1),se=new Float64Array(K+1);
 let c=zero,s=one;for(let den=4;den<N;den*=2){const oc=c;c=rt(div(add(one,oc),two));s=rt(div(sub(one,oc),two));}
 const base=[[one,zero]];for(let j=1;j<=nq;j++)base.push(cmul(base[j-1],[c,s]));base[nq]=[zero,one];
 for(let l=0;l<=N/2;l++){
  const q=l<=nq?base[l]:[neg(base[l-nq][1]),base[l-nq][0]],z=[mul(rad,q[0]),mul(rad,q[1])],za=csub(z,[a,zero]),d=csub([one,zero],cmul([a,zero],z)),v=cmul(za,cinv(d)),iv=cinv(v);
  let f=[one,zero],b=[one,zero];for(let j=0;j<=K;j++){
   const C=cadd(f,b),S=csub(f,b),[cr,cre]=midRad(div(C[0],two)),[ci,cie]=midRad(div(C[1],two)),[sr,sre]=midRad(div(S[1],two)),[si,sie]=midRad(neg(div(S[0],two))),pos=l*(K+1)+j;
   cR[pos]=cr;cI[pos]=ci;sR[pos]=sr;sI[pos]=si;ce[j]=Math.max(ce[j],cre+cie);se[j]=Math.max(se[j],sre+sie);
   if(j<K){f=cmul(f,v);b=cmul(b,iv);}
  }
 }
 return {N,K,weights,stepChange,cR,cI,sR,sI,ce,se};
}
function summarize(model,basis,odd,bits){
 const {K,weights,stepChange}=basis,n=model.l[0].length,o=model.l.length;if(n>weights.length||model.h.length!==o)throw Error('angular/time degree');
 const co=new Float64Array(Math.min(n,K+1)),err=basis[odd?'se':'ce'];let uncertainty=0,lips=0,mag=0;
 function val(v){return typeof v==='bigint'?Number(v)/2**bits:v;}
 for(let j=0;j<n;j++){
  const a=val(model.l[0][j]),b=val(model.h[0][j]),c=(a+b)*.5;let e=Math.max(c-a,b-c)+Math.abs(val(model.error[j]));
  for(let t=1;t<o;t++)e+=Math.max(Math.abs(val(model.l[t][j])),Math.abs(val(model.h[t][j])));
  e+=(Math.abs(c)+e+1e-12)*4e-14+1e-27;
  const w=weights[j],u=Math.abs(c)+e;mag+=w*u;lips+=j*w*u;
  if(j<=K){co[j]=c;uncertainty+=e*w+Math.abs(c)*err[j];}else uncertainty+=u*w;
 }
 let last=co.length-1;while(last>0&&Math.abs(co[last])*weights[last]<3e-7){uncertainty+=Math.abs(co[last])*weights[last];last--;}
 const err0=(uncertainty+stepChange*lips+(K+15)*5e-16*mag+1e-22)*(1+1e-10);
 if(!Number.isFinite(err0))throw Error('nonfinite signed Taylor field');
 return {co,last,err:err0,R:odd?basis.sR:basis.cR,I:odd?basis.sI:basis.cI};
}
function at(b,pos){let x=0,y=0;for(let j=0;j<=b.last;j++){x+=b.co[j]*b.R[pos+j];y+=b.co[j]*b.I[pos+j];}return [x,y];}
function checkedSqrt(x){const y=Math.sqrt(x);if(!(y>=0)||Math.abs(y*y-x)>3e-15*x+1e-295)throw Error('hardware square-root validation failed');return y;}
function price(basis,fields,bits){
 const W=summarize(fields.W,basis,false,bits),T=summarize(fields.Btt,basis,false,bits),S=summarize(fields.Bst,basis,true,bits),out={lower:Infinity,d:0,s:0,valid:true};
 for(let j=0;j<=basis.N/2;j++){
  const pos=j*(basis.K+1),[x,y]=at(W,pos),[b,c]=at(T,pos),[m,n]=at(S,pos),v=checkedSqrt(x*x+y*y),R=(v-W.err)*(1-1e-13)-1e-12;
  if(!(x>.25&&x<10&&v<10&&R>.25&&Math.abs(b)+Math.abs(c)<20&&Math.abs(m)+Math.abs(n)<10)){out.valid=false;return out;}
  const a=checkedSqrt((v+x)/2),h=y/(2*a),den=v*v*v,md=checkedSqrt(b*b+c*c)+1e-12,ms=checkedSqrt(m*m+n*n)+1e-12,ir=1/(R*checkedSqrt(R)),
   real=-(b*(x*a-y*h)+c*(x*h+y*a))/den,
   fee=(T.err*ir+1.5*md*W.err*ir/R)*(1+2e-13)+1e-8,lower=real-fee;
  if(!(lower>0)){out.valid=false;return out;}
  out.lower=Math.min(out.lower,lower);out.d=Math.max(out.d,(md+T.err)*ir/checkedSqrt(lower)*(1+2e-13)+1e-10);
  out.s=Math.max(out.s,(ms+S.err)*ir/checkedSqrt(lower)*(1+2e-13)+1e-10);
 }
 return out;
}
export function makeCorrelatedComplexObserver(options={}){
 const widths=options.widths??['.017','.012'],K=options.basisDegree??56,bits=options.fractionBits??160,T=options.endTime,cover=new Map(),reverse=new Map(),
  tables=widths.map(s=>({s,coarse:materialBasis(1024,s,K),fine:null,lower:Infinity,d:0,st:0,failed:0,refined:0,worst:null}));let leaves=0;
 function observe(l,r,fields){
  if(!(r>l)||!fields.W||!fields.Btt||!fields.Bst)throw Error('missing physical Taylor W/Btt/Bst');
  const last=reverse.get(l),next=cover.get(r);if(cover.has(l)||reverse.has(r))throw Error('duplicate physical leaf');
  if(last!==undefined){reverse.delete(l);cover.delete(last);}if(next!==undefined){cover.delete(r);reverse.delete(next);}
  cover.set(last??l,next??r);reverse.set(next??r,last??l);leaves++;
  for(const t of tables){let p=price(t.coarse,fields,bits);
   if(!p.valid||p.lower<.015){if(!t.fine)t.fine=materialBasis(4096,t.s,K);const q=price(t.fine,fields,bits);t.refined++;
    if(q.valid&&p.valid)p={valid:true,lower:Math.max(p.lower,q.lower),d:Math.min(p.d,q.d),s:Math.min(p.s,q.s)};else if(q.valid)p=q;}
   if(!p.valid){t.failed++;if(!t.worst)t.worst=[l,r];continue;}
   if(p.lower<t.lower){t.lower=p.lower;t.worst=[l,r];}t.d=Math.max(t.d,p.d);t.st=Math.max(t.st,p.s);
  }
 }
 function finish(){if(!leaves||cover.size!==1||!cover.has(0)||(T!==undefined&&cover.get(0)!==T))throw Error('incomplete physical coefficient coverage');
  return {leaves,endTime:cover.get(0),fractionBitsForBigInt:bits,basisDegree:K,prices:tables.map(v=>({physicalStrip:v.s,allLeaves:v.failed===0,failedLeaves:v.failed,fineLeaves:v.refined,worst:v.worst,directedReDLower:v.failed?null:v.lower,absDOverSqrtReD:v.failed?null:v.d,absMixedOverSqrtReD:v.failed?null:v.st}))};}
 return {observe,finish};
}

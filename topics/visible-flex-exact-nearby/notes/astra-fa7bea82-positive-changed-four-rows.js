'use strict';
// This receiver reads R310's immutable matrix. Its operator and root gauge are new.
function receiveChangedRows(K,data,C){
 const {Q,rational,real,add,mul,up,abs,ceil,max,cab,cadd,cmul,cscale,zero,sqrtUp,uproduct,usum,nthUp,powUp,upperText,divisor,signedNorm,matrixProduct,adjoint}=C;
 const d=s=>up(rational(s)),div=(a,b)=>ceil(a*Q,b);
 const hull=(x,y)=>{const a=rational(x),b=rational(y),lo=a.m-a.e,hi=b.m+b.e;return real((lo+hi)/2n,(hi-lo)/2n+2n)};
 const inv=b=>{const l=b.m-b.e,h=b.m+b.e;C.check(l>0n,'positive t_A');const lo=Q*Q/h,hi=ceil(Q*Q,l);return real((lo+hi)/2n,(hi-lo)/2n+2n)};
 const gnew=Array(257).fill(0n),limit=d('1.275676'),special=data.special_caps,danger=new Set(data.above_32);
 for(let k=97;k<=256;k++){
  let v=divisor(k),loss=uproduct(d('12.85'),v);
  let caps=[limit,BigInt(4*k)*d('0.000593962')];
  if(loss<Q)caps.push(div(v,Q-loss));
  if(!danger.has(k))caps.push(ceil(Q,32n));
  if(special[String(k)])caps.push(d(special[String(k)]));
  gnew[k]=caps.reduce((a,b)=>a<b?a:b);
 }
 const rescale=d('1.374329'),tCommon=d('1.00819'),tA=data.signed_tA.map(v=>inv(hull(...v)));
 const t=data.signed_t.map(row=>row.map((v,j)=>mul(real(rescale),mul(mul(hull(...v),tA[j]),rational(BigInt(4*(97+j)))))));
 const T=t.map(r=>r.map(v=>({x:v.m,y:0n,e:v.e})));
 const S=d(data.S),w=data.w.map(d);
 function physicalWeak(A){
  const b=A.map(row=>row.map(z=>cscale(z,S*100n)));
  let H=matrixProduct(b,adjoint(b)),upper;
  for(let e=1;e<=16;e*=2){
   const c=ceil(powUp(max(...H.map(r=>usum(r.map(cab)))),BigInt(2*e)),100n);
   if(upper===undefined||c<upper)upper=c;
   if(e<16)H=matrixProduct(H,H);
  }
  let l1=0n;
  for(let signs=0;signs<8;signs++){
   const z=A[0].map((_,k)=>A.reduce((a,row,i)=>cadd(a,cscale(row[k],i>0&&(signs&(1<<(i-1)))?-w[i]:w[i])),zero()));
   l1=max(l1,sqrtUp(usum(z.map(v=>uproduct(cab(v),cab(v))))));
  }
  return upper+l1;
 }
 const tind=physicalWeak(T);
 const e0=d('0.002408'),e3=d('0.000395052');
 const gamma=d('0.153033'),gauge=ceil(gamma,388n),amp=div(uproduct(d('1.11'),Q+ceil(d('0.839'),4n)),Q-gauge);
 const d464=d('0.000170'),near116=d('0.00000004')+d464+uproduct(d('0.000053'),Q+ceil(d('0.839'),4n))+ceil(uproduct(d('1.013'),d('0.839')),388n)+uproduct(gauge,amp);
 const front=gauge,farF=ceil(d('32.477863'),68n**3n);
 const errNear=e0+uproduct(front,amp),errFar=e3+uproduct(front,near116)+ceil(uproduct(farF,amp),388n);
 const wt=uproduct(uproduct(rescale,tCommon),div(Q,powUp(388n*Q,3n)-1n));
 const ord=div(uproduct(rescale,tCommon),rational('10.611').m-1n);
 const B=[['99',[99]],['97to105except99',Array.from({length:9},(_,k)=>97+k).filter(k=>k!==99)],['106to169',Array.from({length:64},(_,k)=>106+k)],['170toInfinity',Array.from({length:87},(_,k)=>170+k)]];
 const rem=div(d(data.remaining_weak),rational('1.019').m-1n),physical=[],qnorm=[],details={};
 for(const [key,ks] of B){
  const far=key==='170toInfinity',ge=far?limit:max(...ks.map(k=>gnew[k])),small=far?uproduct(ge,d('0.00000000000000000000001')):0n;
  const total=uproduct(far?errFar:errNear,ge)+small;
  const nominal=uproduct(ord,signedNorm(K,ks,gnew)),q=nominal+uproduct(wt,total);
  const source=K.map(row=>ks.map(k=>cscale(row[k],gnew[k])));
  const M=matrixProduct(T,source);const finite=physicalWeak(M);
  const v=finite+uproduct(tind,total)+uproduct(rem,q);
  qnorm.push(q);physical.push(v);
  details[key]={incoming_g:upperText(ge),matrix_q:upperText(nominal),q:upperText(q),signed_strong_weak:upperText(finite),full32_weak:upperText(v)};
 }
 const rss=r=>sqrtUp(usum(r.map(x=>uproduct(x,x))));
 const final={};
 for(const [key,ix] of Object.entries({whole:[0,1,2,3],axis99:[0],except99:[1,2,3],from106:[2,3],from170:[3]})){
  const weak=rss(ix.map(i=>physical[i])),q=rss(ix.map(i=>qnorm[i]));
  final[key]={q:upperText(q),weak:upperText(weak),joint:upperText(uproduct(d('15.85'),weak)),WPL:upperText(uproduct(d('7.83'),weak)),each_mean:upperText(uproduct(d('8.120197'),weak)),raw_Iu:upperText(div(uproduct(d('7.83'),weak),rational('0.73524916').m-1n))};
 }
 return {changed_gauge:true,true97_error:upperText(errNear),far_true97_error:upperText(errFar),far_gauge_local_primitive:upperText(near116),strong_weak_before_right:upperText(tind),physical_remaining_before_right:upperText(rem),band:details,complete:final};
}
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto');
 function checked(p,n,h){let b=fs.readFileSync(p);if(b.length!==n||crypto.createHash('sha256').update(b).digest('hex')!==h)throw Error('wrong complete input '+p);return b}
 const [shared,kfile,ifile,out]=process.argv.slice(2);
 const defs=checked(shared,9313,'4043e88cd0275a8064e7d5d18ef05ba6491fda114e91c0ee01a136934d785c3a').toString();
 const C=Function('require','module',defs+';return {Q,rational,real,add,mul,up,abs,ceil,max,cab,cadd,cmul,cscale,zero,sqrtUp,uproduct,usum,nthUp,powUp,upperText,divisor,signedNorm,matrixProduct,adjoint,check}')(undefined,undefined);
 const K=JSON.parse(checked(kfile,94275,'bae55d2972a9ff1e49a0da5ae9a28ef7fb114fad0e4a046cb4d1d67f7a0acecf')).map(row=>row.map(([x,y,e])=>({x:BigInt(x),y:BigInt(y),e:BigInt(e)})));
 const data=JSON.parse(checked(ifile,3435,'a809332d1ee6c89edc1d8893dcff2a94a75070d3ff38c4caf64be32fd3df8f00'));
 const body=JSON.stringify(receiveChangedRows(K,data,C))+'\n';fs.writeFileSync(out,body,{flag:'wx'});console.log('complete',body.length,crypto.createHash('sha256').update(body).digest('hex'));
}

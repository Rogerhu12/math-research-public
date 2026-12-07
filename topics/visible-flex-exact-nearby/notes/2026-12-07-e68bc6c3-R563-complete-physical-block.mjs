import {readFileSync} from 'node:fs';
import {dy,dec,mul,src,lnPrice,rt,sq} from './2026-12-07-e68bc6c3-R558-matched-compression.mjs';
function projectedFieldRows(input,fees,clock,cap,numerators,orders,halfBounds=new Map()){
 const waves=new Map(), min=(x,y)=>x<y?x:y;
 for(const [side,j,hash,all,inside,test,raw,shift] of input.waves){
   if(!orders.includes(j))continue;
   const B=raw.map((v,k)=>dy(v)+BigInt(shift)*dec(k%2===1?'.0000001':'.000000001'));
   const adjust=values=>values.map(v=>src(dy(v)+BigInt(shift)*dec('.0000001'),'1.000002'));
   const full=adjust(all),[h,x,,P]=full,p=src(P,'2.05'),half=[];
   const extra=halfBounds.get(side+':'+j);
   if(extra && (extra.cubic!==hash || extra.quartic!==(input.waves.find(row=>row[0]===side&&row[1]===j)[8]||null)))throw Error('unmatched physical wave geometry');
   for(let e=0;e<2;e++){
     const [he,xe,xxe,pe,pxe]=extra?adjust(extra.half[e]).map((x,k)=>min(x,full[k])):full;
     const h=he,x=xe,xx=xxe,p=src(pe,"2.05"),px=src(pxe+src(pe,"57"),"2.05");
     const charge=fees[e],clockFee=clock.halves[e], ratio=dy(clockFee.ratioThrough);
     const plain=min(B[0],B[e?4:2]),rec=B[e?3:1];
     const terms=[0,1].map(w=>{
       const v=charge.bounds[w?2:0].map(dy), z=clockFee.weighted[w].map(dy);
       for(let k=0;k<6;k++)v[k]+=z[k];v[6]+=z[6];v[7]+=z[6];
       const [A,Aa,c,ca,d,da,Vw,Vs,b,ba,ab,aba,cb]=v;
       const s=mul(c,x)+mul(A,p)+mul(ab,h);
       const sa=mul(ca,x)+mul(c,xx)+mul(Aa,p)+mul(A,px)+mul(aba,h)+mul(ab,x);
       const r=mul(ca,p)+mul(c,px)+mul(da,x)+mul(d,xx)+mul(ab,p)+mul(Vs,h)+src(s,'.00005');
       const div=mul(c,p)+mul(d,x)+mul(cb,h);
       const nd=mul(ab,p)+mul(Vw,h)+mul(cb,x)+src(s,'.00005');
       return {v,s,sa,r,div,nd};
     });
     const [a,b]=terms;
     const E4=src(src(mul(ratio,rec)+9n*plain,'1.003')+src(a.sa,'1.83')+src(a.s,'7.84')+src(b.r,'4.94'),e?'1.92399':'6.08886');
     const Ew=src(src(plain,'4.9')+src(mul(ratio,rec),'9.2')+src(a.s,'3.91')+src(b.div,'6.94')+src(b.nd,'2.32'),e?'2.18020':'6.64697');
     const body=src(plain,'1.003')+src(a.sa,'1.83')+src(a.s,'.807')+src(a.r,'4.94');
     half.push({E4,Ew,body,displacement:src(plain,'1.242')+a.s,v:a.v,h,x,p,rawP:pe});
   }
   const C=dec(side?'9.31717':'7.18630'),J=dec(side?'5.66':'4.80');
   const own=half[side],far=half[1-side];
   const tested=src(mul(C,own.E4),'.3951')+src(mul(C,far.body),'1.20')+mul(J,far.displacement);
   const n=numerators[side].rows.find(a=>a.j===j);
   const delta=dy(cap[side].rows.find(a=>a.order===j).complete)+src(dy(n.movement),'2.05')+
     src(dy(n.momentum),'.000011')+src(h,'.00005');
   let dual=src(dy(test)+BigInt(shift)*dec('.00000001'),'1.000001');
   if(extra){
     const hi=(a,b)=>a>b?a:b,hh=hi(half[0].h,half[1].h),pp=hi(half[0].rawP,half[1].rawP);
     dual=min(dual,rt(sq(src(hh,'3.89'))+src(sq(src(pp,'2.01')),'1.538462')));
   }
   waves.set(side+':'+j,{h,x,p,half,tested,delta,old:B[0],dual});
 }
 return waves;
}
function projectedWaves(input,fees,clock,cap,numerators,ref){
 const waves=projectedFieldRows(input,fees,clock,cap,numerators,[10,13]);
 const rows=[],interval=[],scale=1000000000n, unit=1n<<210n,up=(a,b)=>(a+b-1n)/b;
 for(const i of [10,13])for(const j of [10,13]){
   const l=waves.get('0:'+i),r=waves.get('1:'+j),L=l.half[0],R=r.half[1];
   const {nominal,action,quadratic}=projectedBilinear(l,r);
   const stat=src(l.delta,'.190847441')+src(r.delta,'.483151677');
   const mixed=mul(l.delta,r.tested)+mul(r.delta,l.tested), both=src(mul(l.delta,r.delta),'111.477129');
   const fee=nominal+action+quadratic+stat+mixed+both;
   const k=rows.length,ends=ref.caps.map(q=>q.endpoint.minusTrialW[k]);
   const lo=dy(Math.min(...ends.map(q=>q[0])))-1n-fee,hi=dy(Math.max(...ends.map(q=>q[1])))+fee;
   const lower=lo*scale/unit-(lo<0n?1n:0n),upper=up(hi*scale,unit);
   interval.push([lower,upper]);
   rows.push({i,j,nominal:lnPrice(nominal),action:lnPrice(action),quadratic:lnPrice(quadratic),
      staticCaps:lnPrice(stat),mixed:lnPrice(mixed),double:lnPrice(both),entryNano:[Number(lower),Number(upper)]});
 }
 const [a,b,c,d]=interval,products=(x,y)=>x.flatMap(i=>y.map(j=>i*j)),mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b;
 const det=products(a,d).reduce(mn)-products(b,c).reduce(mx);
 if(det<=0n)throw Error('inconclusive determinant');
 const f2=interval.reduce((s,[lo,hi])=>s+mx(lo*lo,hi*hi),0n);
 const factor=10000n;let lo=0n,inv=1000000n;
 while(lo+1n<inv){const n=(lo+inv)/2n;if(n*n*det*det>=f2*scale*scale*factor*factor)inv=n;else lo=n;}
 if(inv*inv*det*det<f2*scale*scale*factor*factor)throw Error('inverse bracket');
 return {entryScale:Number(scale),rows,detNumerator:det.toString(),detDenominator:(scale*scale).toString(),inverseNormUpper:Number(inv)/Number(factor)};
}
function projectedBilinear(l,r){
 const min=(x,y)=>x<y?x:y,L=l.half[0],R=r.half[1];
   let action=0n;
   for(let e=0;e<2;e++){
     const H=l.half[e],Q=r.half[e];
     const [A,Aa,c,ca,d,da,Vw,Vs,b,ba,ab,aba,cb]=H.v;
     action+=mul(mul(A,H.p),Q.p)+mul(c,mul(H.x,Q.p)+mul(Q.x,H.p))+mul(mul(d,H.x),Q.x)
       +mul(mul(Vw,H.h),Q.h)+mul(ab,mul(H.h,Q.p)+mul(Q.h,H.p))+mul(cb,mul(H.x,Q.h)+mul(Q.x,H.h));
   }
   const nominal=min(mul(l.old,r.dual),mul(r.old,l.dual));
   const quadratic=src(min(mul(L.Ew,R.E4),mul(L.E4,R.Ew)),'.3951')
      +src(mul(L.Ew,r.half[0].body)+mul(R.Ew,l.half[1].body),'1.20');
 return {nominal,action,quadratic};
}
export {projectedWaves,projectedFieldRows,projectedBilinear};
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href){
 const read=s=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-'+s+'.json',import.meta.url),'utf8'));
 const fixed=read('R563-complete-physical-block-receipt');
 const result=projectedWaves(read('R558-matched-compression-input'),read('R556-weighted-hamiltonian-receipt').tables,
    fixed.alignment,read('R556-localized-raw-conormals-receipt').ends,fixed.incident.halves,read('R547-opposite-wave-pairs-receipt'));
 if(JSON.stringify(result)!==JSON.stringify(fixed.result))throw Error('directed comparison changed');
 console.log(JSON.stringify(result));
}

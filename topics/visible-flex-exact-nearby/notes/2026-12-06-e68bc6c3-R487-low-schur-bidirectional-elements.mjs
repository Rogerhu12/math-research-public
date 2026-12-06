import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,add,sub,mul,div,sq,hull,zero,one,two,originals,cutMatrix,restrict,split}=pairedFieldPrimitives();

/* Rebuild only the frozen acceleration jets and evaluator powers. No nodeValues
 * or doubled integral power arrays are necessary for the mathematical field. */
export function packBalancedJets(runtime) {
 const {K,bvp,state,times}=runtime,e=state.degree+1,n=times.length-1,R=K.mesh(state.gamma,state.cfg).R,
  jets=new Float64Array(3*(n+1)*e),powers=new Float64Array(6*n*e);
 if(R.length!==n||state.warp!==.43)throw Error('unexpected scalar input');
 let left=null;
 for(let i=0;i<=n;i++){
  const g=bvp.timeJets(i<n?R[i].at(0):R.at(-1).at(1),Float64Array.from(state.Z[i]),state.lambda);
  for(let j=0;j<e;j++){const k=3*(i*e+j);jets[k]=g.q[j];jets[k+1]=g.q1[j];jets[k+2]=g.q2[j];}
  if(i){const h=R[i-1].dt;for(let j=0;j<e;j++){
   const q=left.q[j],d=h*left.q1[j],dd=h*h*left.q2[j],D=g.q[j]-q-d-dd/2,E=h*g.q1[j]-d-dd,G=h*h*g.q2[j]-dd;
   powers.set([q,d,dd/2,10*D-4*E+G/2,-15*D+7*E-G,6*D-3*E+G/2],6*((i-1)*e+j));
  }}
  left=g;
 }
 return {e,times,jets,powers,start:state.Z[0],end:state.Z.at(-1),eta:state.gamma,lambdaMetric:state.lambda_metric??0};
}
function elevate(c){
 const n=c.length;return Array.from({length:n+1},(_,j)=>j===0?c[0]:j===n?c[n-1]:
  div(add(mul(I(j),c[j-1]),mul(I(n-j),c[j])),I(n)));
}
function bubbleCut(l,r,L,R){
 const a=Array(8).fill(zero),b=Array(8).fill(zero),u=div(one,I(35));a[3]=u;a[4]=u;b[3]=[-u[1],-u[0]];b[4]=u;
 const d=sub(as(R),as(L)),right=div(sub(as(r),as(L)),d),left=div(sub(as(l),as(L)),sub(as(r),as(L)));
 return [a,b].map(c=>{if(r<R)c=split(c,right)[0];if(l>L)c=split(c,left)[1];return c;});
}
function integrate(Q,p,v,h){
 const P=[p],V=[v],hf=div(h,I(Q.length)),hg=div(h,I(Q.length+1));
 for(const q of Q)P.push(add(P.at(-1),mul(hf,q)));for(const pp of P)V.push(add(V.at(-1),mul(hg,pp)));return {Q,P,V};
}
export function visitBalancedElements(packet,extraTimes,visit){
 const {e,times}=packet,L=5.05,R=6,ell=sub(as(R),as(L)),T=times.at(-1),
  clock=Array.from(new Set([...times,...extraTimes,L,R])).sort((a,b)=>a-b),li=clock.indexOf(L),ri=clock.indexOf(R),cells=clock.length-1,
  starts=(key,off)=>Array.from({length:e},(_,j)=>Array.isArray(packet[key][off*e+j])?packet[key][off*e+j]:as(packet[key][off*e+j]));
 if(clock[0]!==times[0]||clock.at(-1)!==T||!(li>0&&ri>li&&ri<cells))throw Error('invalid material partitions');
 function loc(t){let a=0,b=times.length-1;while(b-a>1){const k=(a+b)>>1;if(times[k]<=t)a=k;else b=k;}return a;}
 function walk(from,to,initial,callback,ca,cb){
  const dir=to>from?1:-1,V=initial[0].slice(),P=initial[1].slice();let old=-1,coeff;
  for(let pos=from;pos!==to;pos+=dir){
   const i=dir===1?pos:pos-1,l=clock[i],r=clock[i+1],idx=loc(l);
   if(r>times[idx+1])throw Error('crossed original clock');
   if(old!==idx){coeff=packet.originalControls?packet.originalControls(idx):originals(packet,idx);old=idx;}
   const m=cutMatrix(times[idx],times[idx+1],l,r),h=sub(as(clock[pos+dir]),as(clock[pos])),
    bub=ca?bubbleCut(l,r,L,R):null,block=callback?{v:[],p:[],q:[]}:null;
   for(let j=0;j<e;j++){
    let q=restrict(coeff[j],m);
    if(bub)q=elevate(elevate(q)).map((x,k)=>add(x,add(mul(ca[j],bub[0][k]),mul(cb[j],bub[1][k]))));
    if(dir<0)q=q.slice().reverse();
    const f=integrate(q,P[j],V[j],h);P[j]=f.P.at(-1);V[j]=f.V.at(-1);
    if(callback){block.q.push(dir<0?f.Q.slice().reverse():f.Q);block.p.push(dir<0?f.P.slice().reverse():f.P);block.v.push(dir<0?f.V.slice().reverse():f.V);}
   }
   if(callback)callback(i,l,r,block);
  }
  return [V,P];
 }
 const low=walk(0,li,[starts('start',0),starts('start',1)],visit),high=walk(cells,ri,[starts('end',0),starts('end',1)],visit),
 free=walk(li,ri,low,null),ca=[],cb=[];
 for(let j=0;j<e;j++){
  const dp=sub(free[1][j],high[1][j]),dv=sub(free[0][j],high[0][j]);ca.push(div(mul(I(-140),dp),ell));
  cb.push(div(mul(I(2520),sub(dv,mul(div(ell,two),dp))),sq(ell)));
 }
 const check=walk(li,ri,low,visit,ca,cb);
 for(let t=0;t<2;t++)for(let j=0;j<e;j++)if(check[t][j][0]>high[t][j][1]||check[t][j][1]<high[t][j][0])throw Error('balanced central terminal disagreement');
 return {cells,L,R,ca,cb};
}

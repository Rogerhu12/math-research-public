/* Directed estimates for one full physical characteristic and its moving endpoints in the E7 tube.
 * The R539 meridional groups and complete R549 energy are inputs to this observation. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
export function crossingPhaseVolume(data,mid,config={}){
 const {ONE,I,as,qr,cd,add,sub,mul,div,sq,abs,absTop,zero,one,two,hull,min,max,upper}=pairedFieldPrimitives();
 const pow13=a=>{let l=0n,r=max(a[1],ONE);const n=a[1]*ONE*ONE;while(l+1n<r){const m=(l+r)>>1n;if(m*m*m>=n)r=m;else l=m;}return [0n,r];};
 const plus=(...a)=>a.reduce(add,zero),times=(...a)=>a.reduce(mul,one);
 const group=mid.groups.map(x=>as(x)[0]);
 const pt=x=>[x,x],norm=x=>pt(absTop(x)),rt=x=>{if(x[0]<0n)throw Error('negative radicand');const calc=n=>{if(!n)return 0n;let u=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const v=(u+n/u)>>1n;if(v>=u)return u;u=v;}};return [calc(x[0]*ONE),calc(x[1]*ONE)+1n];},minus=x=>[-x[1],-x[0]];
 const M=physicalSlopeCurvature(data,4.061398403453756e-6,6.581255954053919e-7),delta=I(config.eta ?? '.000000000444'),S=I('4.671418214845624'),N=I('6.230920331077978'),
   srad=I(config.srad ?? '.000000000050'),nrad=I(config.nrad ?? '.00000370'),collar=I('.000010'),s=sub(S,srad)[0],n=add(N,nrad)[1],A=add(S,collar)[1],B=sub(N,collar)[0],
   shellLo=sub(N,I('.000428'))[0],shellHi=n,cuts=[s,A,B,n],parts=8192n;
 for(let j=1n;j<parts;j++)cuts.push(A+(B-A)*j/parts);
 for(const c of M.pieceCuts)for(const x of c)for(const shift of M.southJoin){const t=x+shift;if(A<t&&t<B)cuts.push(t);}
 for(const t of group)if(A<t&&t<B)cuts.push(t);cuts.push(shellLo,shellHi);const mesh=[...new Set(cuts)].sort((a,b)=>a<b?-1:a>b?1:0);
 let g=0,relative=I(config.relative ?? "1.005"),ej=I(config.suffix ?? "1.06"),E=I(config.energy ?? ".0000000071"),Ms=zero,Mu=zero,Mg=zero,Mabs=zero,Jprev=zero,MJ=zero;let integrals=Array(9).fill(zero),largest=zero,innerMin=null,accurate=0;
 function cell(l,r,lev){
  if(l===r)return;while(g+1<group.length&&group[g+1]<=l)g++;if(r>group[g+1])throw Error("middle partition");const side=r<=A?-1:l>=B?1:0,T=[l,r],width=pt(r-l),local=sub(T,M.southJoin),k=M.at(local),dc=k.dc,c=k.c,fee=mul(delta,norm(dc));
  let q=add(minus(k.k),[-fee[1],fee[1]]);if(l<shellHi&&r>shellLo){let v=I(config.shell ?? '.000008')[1];q=add(q,[-v,v]);}
  if(!side&&q[0]<=0n){if(lev>=24)throw Error('unresolved interior '+upper(l));let m=(l+r)>>1n;cell(l,m,lev+1);cell(m,r,lev+1);return;}
  let z=rt([max(0n,q[0]),max(0n,q[1])]),inv;
  if(side){const derivative=I(side<0?'20':'2.2'),len=side<0?sub(pt(r),sub(S,srad)):sub(add(N,nrad),pt(l));inv=mul(two,rt(div(len,derivative)));}
  else {inv=div(width,z);innerMin=innerMin===null?q[0]:min(innerMin,q[0]);}
  const row=mid.upper[g].map(x=>as(x)),Dinv=mul(relative,row[0]),Xc=mul(relative,add(row[1],I(config.ratioAddition ?? '.001'))),Mc=mul(relative,add(div(row[2],two),I(config.ratioAddition ?? '.001'))),
   iw=mul(relative,row[8]),w=mul(relative,row[7]),u=add(row[9],I('.000001')),wpt=mul(relative,pow13(row[11])),Wpt=sq(wpt),cw=add(Mc,times(z,Dinv,Wpt,iw)),
   u1=times(u,iw,wpt),pn=times(I('1.514'),iw,Wpt),Bz=mul(z,Wpt),Bp=add(mul(u1,cw),mul(z,pn)),Ba=add(mul(u1,Xc),times(z,cw,pn)),
   BM=times(norm(c),wpt,add(I('.514'),mul(cw,I('1.514')))),BG=times(two,I('1.235'),add(times(I('2.213'),z,Wpt),times(w,cw,wpt)));
  Ms=add(Ms,times(width,plus(mul(I(15),sq(Bz)),mul(I(15),sq(Bp)),mul(I(14),sq(Ba)))));
  Mu=add(Mu,mul(width,BM));Mg=add(Mg,mul(width,BG));Mabs=add(Mabs,mul(div(norm(dc),two),inv));
  
  // j is +c_1'/(2 sqrt(-k)); keep both directed endpoints of its primitive.
  const jf=mul(div(dc,two),inv);
  let jseg=side?hull(zero,jf):jf;
  if(!side){
   const R=div(one,mul(two,z)),mid=pt((R[0]+R[1])>>1n),cl=M.at(sub(pt(l),M.southJoin)).c,cr=M.at(sub(pt(r),M.southJoin)).c;
   const centered=add(mul(mid,sub(cr,cl)),times(width,dc,sub(R,mid)));
   jseg=[max(jf[0],centered[0]),min(jf[1],centered[1])];
   if(jseg[0]>jseg[1])throw Error('disjoint signed integrations');
  }
  const hj=hull(Jprev,add(Jprev,hull(zero,jf))),
   A0=add(mul(u,Xc),I(config.flux ?? '.02'));
  MJ=add(MJ,times(ej,width,A0,norm(hj)));Jprev=add(Jprev,jseg);
  // Entries are envelopes integrated against physical material time.
  const a=[mul(width,norm(c)),mul(mul(width,norm(c)),z),mul(width,norm(dc)),mul(norm(dc),inv),width,mul(width,z),mul(width,sq(z)),mul(width,mul(z,sq(z))),mul(width,sq(sq(z)))];
  for(let j=0;j<a.length;j++)integrals[j]=add(integrals[j],a[j]);largest=hull(largest,norm(dc));accurate++;
 }
 for(let i=1;i<mesh.length;i++)cell(mesh[i-1],mesh[i],0);
 const scalar=mul(ej,rt(Ms)),sing=pt(min(add(norm(Jprev),MJ)[1],mul(ej,Mabs)[1])),metric=mul(ej,plus(Mu,Mg,Mabs));
 const total=mul(E,rt(add(sq(scalar),sq(div(metric,I(16))))));
 return {scalarMaterial:upper(scalar[1]),metricMaterial:upper(metric[1]),completeWeightedFoot:upper(total[1]),metricRegularU:upper(Mu[1]),metricRegularG:upper(Mg[1]),curvaturePrimitive:Jprev.map(x=>Number(x)/2**128),curvatureIBPFee:upper(MJ[1]),scaleBits:128,parents:Number(parts),pieces:accurate,minimumInteriorQLowerDyadic:String(innerMin),maxAbsoluteAmplitudeCurvatureColumn:upper(largest[1]),terms:['abs(c1)','abs(c1)*sqrt(q)','abs(c1prime)','abs(c1prime)/sqrt(q)','one','sqrt(q)','q','q^(3/2)','q^2'],upperQ128:integrals.map(x=>String(x[1])),upper:integrals.map(x=>upper(x[1]))};
}

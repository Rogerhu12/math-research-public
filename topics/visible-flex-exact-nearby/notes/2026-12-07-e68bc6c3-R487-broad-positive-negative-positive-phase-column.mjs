import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,qr,max,absTop,upper,add,sub,mul,div,neg,sq,zero,one,two,scalar,ep}=pairedFieldPrimitives();
const f=q=>Number(q)/Number(ONE),mid=q=>as(f((q[0]+q[1])>>1n)),num=q=>f((q[0]+q[1])>>1n),sum=v=>v.reduce(add,zero),absq=q=>[0n,absTop(q)],po=q=>upper(q[1]),lower=q=>f(q[0])-Math.abs(f(q[0]))*4e-15-1e-34;
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let a=(x+n/x)>>1n;if(a>=x)return x;x=a;}}
const rt=q=>{if(q[0]<0n)throw Error('unresolved radical');return [isqrt(q[0]*ONE),isqrt(q[1]*ONE)+1n];},sym=e=>[-e,e],rowmag=(x,n)=>rt(sum(x.map((q,j)=>scalar(sq(q),n===0?(j?2:1):1))));
const dot=(x,y)=>sum(x.map((q,j)=>mul(q,y[j]))),mv=(A,x)=>A.map(row=>dot(row,x)),tr=A=>A[0].map((_,j)=>A.map(row=>row[j]));
function projected(row,m,channel){
 return Array.from({length:m+1},(_,i)=>Array.from({length:m+1},(_,j)=>{
  const u=row[i+j],v=row[Math.abs(i-j)];
  if(channel===1)return div(scalar(add(u,scalar(v,Math.sign(j-i))),3*j),two);
  if(channel===2)return div(scalar(sub(v,u),-9*i*j),two);
  return neg(div(add(u,v),two));}));
}
function select(D,b){const A=D.map((r,i)=>[...r.map(num),-num(b[i])]);const d=A.length;
 for(let i=0;i<d;i++){let k=i;for(let j=i+1;j<d;j++)if(Math.abs(A[j][i])>Math.abs(A[k][i]))k=j;
  [A[k],A[i]]=[A[i],A[k]];const v=A[i][i];if(Math.abs(v)<1e-10)throw Error('singular selection');
  for(let j=i;j<=d;j++)A[i][j]/=v;
  for(let j=0;j<d;j++)if(i!==j){const a=A[j][i];for(let l=i;l<=d;l++)A[j][l]-=a*A[i][l];}}
 return A.map(row=>as(row[d]));}
export function broadCompactPhasePrimal(P){
 const R=P.makeRuntime(),nAngular=512,obs=trueAngularWeakRows(14,nAngular,'.045'),pr=physicalGalerkinWeights(14,nAngular,'.045'),
  radius=physicalRadiusOracle(P.metricData,R.state.gamma,R.state.lambda_metric),rootLo=6.230920331077976,rootHi=6.230920331077981,
  agrid=[1/512,1/256,1/128,1/64,1/32],ell=7/32,eps=1/1024,
  widths=[128,256,512,1024,2048].map(n=>({n,h:1/n})),Smetric=physicalSlopeCurvature(P.metricData,R.state.gamma,R.state.lambda_metric),
  extra=[rootLo,rootHi],cells=[],peak=I('.00000000234')[1],cc=I('.00000000008959390')[1];
 const Rq=[as(rootLo)[0],as(rootHi)[1]],top=Math.max(...agrid)+4*ell+eps;
 for(const x of widths){x.shapes=agrid.map(a=>({a,lo:rootLo-(a+4*ell+eps)*x.h-3e-14,hi:rootHi-a*x.h+3e-14}));
  x.lo=Math.min(...x.shapes.map(q=>q.lo));x.hi=Math.max(...x.shapes.map(q=>q.hi));for(const q of x.shapes)extra.push(q.lo,q.hi);}
 const L=widths[0].lo;for(let j=1;j<64;j++)extra.push(L+(rootHi-L)*j/64);
 const highs=[40,8,48,110,3,1700,420].map(q=>I(q)[1]);
 visitBalancedElements(packBalancedJets(R),extra,(ix,l,r,co)=>{
  if(r<=L||l>=rootHi)return;
  const met=radius.atMaterial(l,r),w=met.w,w2=sq(w),k=met.k,K=div(k,w2),tab=highs.map(()=>[]),F=sym(peak);let imax=0n;
  obs.observeFields(co,met,(j,boxes,rad)=>{
   const [v,P,A,X,M,C]=boxes,V=add(v,sym(cc)),W=sub(scalar(V,2),add(sq(P),sq(A))),inv=div(one,rt(W)),fac=mul(inv,sq(inv)),fc=div(F,C),p=mul(w,P),a=mul(w,A),
    dr=mul(C,fac),sr=neg(mul(M,fac)),gr=mul(sub(X,fc),fac),vr=mul(fac,add(scalar(k,2),mul(I(3),div(mul(w2,F),W)))),
    gg=mul(mul(w2,fac),sum([scalar(add(add(X,C),scalar(mul(K,V),2)),-2),mul(F,sub(I(-2),scalar(div(sub(scalar(V,2),W),W),3))),scalar(mul(fc,add(C,one)),2)])),
    dg=neg(mul(fac,add(sub(mul(p,C),mul(a,M)),mul(fc,p))));
   const [vc,pc,ac,xc,mc,kc]=boxes.map((b,i)=>add(b,sym(rad[i]))),wc=sub(scalar(add(vc,sym(cc)),2),add(sq(pc),sq(ac)));
   if(kc[1]>=0n||wc[0]<=0n)throw Error('lost closed angular optical type');
   imax=max(imax,absTop(add(div(mul(met.u,xc),kc),div(mul(F,mul(w,pc)),mul(kc,wc)))));
   [dr,sr,gr,vr,neg(inv),gg,dg].forEach((v,k)=>tab[k].push(v));},true);
  cells.push({l,r,imax,wlow:w[0],rows:tab.map((x,i)=>pr.project(x,highs[i],i===1))});
 });
 const cover=(l,r)=>{const c=cells.filter(t=>t.r>l&&t.l<r).sort((a,b)=>a.l-b.l);if(!c.length||c[0].l>l||c.at(-1).r<r||c.some((v,i)=>i&&v.l!==c[i-1].r))throw Error('gap in small root collar');return c;};
 const root=cover(rootLo,rootHi)[0],out=[];
 const signs=new Map(),mu=I('.000024'),J0=2*ell**3,J1=2*ell**2,J02=2*ell**5,J12=4*ell**3/3;
 for(const {n,shapes} of widths)for(const sh of shapes){const {a,lo}=sh,co=cover(lo,rootHi),aff=co.reduce((v,t)=>max(v,t.imax),0n),
   wlo=co.reduce((v,t)=>v<t.wlow?v:t.wlow,2n*ONE),h=qr(1n,BigInt(n)),ll=as(ell),epsq=as(eps),aq=as(a),Lexp=mul([0n,aff],mul(h,add(aq,add(scalar(ll,4),epsq))));let pos=zero,minus=zero,lowK=100n*ONE;
  for(const [start,len,sg] of [[a,ell,1],[a+ell,2*ell,-1],[a+3*ell,ell,1]]){const count=256,dx=as(len/count);
   for(let i=0;i<count;i++){const y=[as(start+i*len/count)[0],as(start+(i+1)*len/count+eps)[1]],t=sub(Rq,mul(h,y)),br=sub(t,Smetric.southJoin),k=neg(Smetric.at(br).k);
    if(k[0]<=0n)throw Error('negative curvature unresolved '+n+' '+a+' '+i);
    if(k[0]<lowK)lowK=k[0];const term=div(dx,rt(div(k,h)));if(sg===1)pos=add(pos,term);else minus=add(minus,term);}}
  const lead=div(mul(rt(h),sub(mul(ep(-Lexp[1]),pos),mul(ep(Lexp[1]),minus))),two),
   regular=mul(ep(Lexp[1]),add(scalar(mul(sq(h),as(J1)),39),scalar(mul(mul(sq(h),h),as(J0)),109))),
   direct=div(scalar(mul(sub(lead,regular),I('.88967364')),2),I('1.154693'));
  if(wlo<I('1.5')[1])throw Error('local metric outside regular coefficient bounds');
  signs.set(n+'|'+a,{direct,aff,wlo,lowK,pos,minus});}

 for(const m of [3,7]){const e=m+1,rv=root.rows,D=projected(rv[0],m,0),a=select(D,rv[4].slice(0,e)),q0=mv(tr(projected(rv[1],m,1)),a).map((q,i)=>mid(add(q,rv[6][i]))),
  rnorm=rt(sum(a.map((v,j)=>div(sq(v),I(j?2:1))))),strong=rt(sum(a.map((v,j)=>div(scalar(sq(v),1+9*j*j),I(j?2:1))))),fieldAbs=sum(a.map(absq));
  for(const {n,shapes} of widths)for(const {a:start,lo,hi} of shapes){const pcs=cover(lo,hi),peak=[0n,0n,0n,0n];
   for(const {rows} of pcs){const [D,S,G,V]=rows.slice(0,4).map((x,k)=>projected(x,m,k)),L=G.map((r,i)=>r.map((q,j)=>add(q,V[i][j]))),
    p1=mv(D,a).map((q,j)=>add(q,rows[4][j])),p0=mv(S,a).map((q,j)=>sub(q,q0[j])),
    q1=mv(tr(S),a).map((q,j)=>sub(add(q,rows[6][j]),q0[j])),qv=mv(L,a).map((q,j)=>add(q,rows[5][j]));
    [p1,p0,q1,qv].forEach((v,j)=>peak[j]=max(peak[j],rowmag(v,0)[1]));}
   const h=qr(1n,BigInt(n)),h2=sq(h),h3=mul(h,h2),Jd=mul(h3,div(scalar(mul(as(ell),sq(as(ell))),4),I(3))),J=mul(mul(h3,h2),as(J02)),
    E=sum([mul([0n,peak[0]],rt(Jd)),mul([0n,peak[1]],rt(J)),mul(I('1.000000001'),sum([mul([0n,peak[2]],mul(h2,as(J1))),mul([0n,peak[3]],mul(h3,as(J0)))]))]),
    Z=rt(add(mul(sq(rnorm),Jd),mul(sq(strong),J))),resp=add(Z,mul(I(m===3?'4690.576':'3091.614'),E)),
    zphase=add(mul(I('2.254315'),Z),mul(I('2.266145'),mul(I(m===3?'4690.576':'3091.614'),E))),
    sh=signs.get(n+'|'+start),direct=sh.direct,pivot=sub(direct,zphase),type=sh.lowK>mu[1],wlo=[sh.wlo,sh.wlo],
    geo=div(mu,sq(wlo)),source=mul(I('2.266145'),I(m===3?'.00000003264217':'.00000003908859')),
    xi=pivot[0]>0n?div(source,pivot):null;
   out.push({m,widthDenominator:n,start,covered:pcs.length,heldCoefficients:a.map(num),frozenProjectedFlux:q0.map(num),peak:peak.map(upper),rootWeightSlope:upper(sh.aff),wLower:lower(wlo),negativeKLower:lower([sh.lowK,sh.lowK]),typeWindow:type,curvatureBudget:po(geo),
    trial:po(Z),fullResidual:po(E),wholeResponse:po(resp),phaseFeedback:po(zphase),directLower:lower(direct),signedPivotLower:lower(pivot),pivotQ128:pivot.map(String),uniformSourcePhase:po(source),particularParameter:xi?po(xi):null,window:.000024,fits:type&&xi!==null&&xi[1]<mu[0]});}

 }
 return {state:P.stateSha256,time:P.timesSha256,rows:out};
}
if(process.argv[1]?.endsWith('R487-broad-positive-negative-positive-phase-column.mjs')){const P=readVerifiedPhysicalCache(process.argv[2],process.argv[3]);console.log('BROAD_PRIMAL_ROOT_PHASE '+JSON.stringify(broadCompactPhasePrimal(P)));}

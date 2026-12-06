import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';
const {ONE,I,as,fd,cd,add,sub,mul,neg,div,sq,zero,one,two,hull,ep,min,max}=pairedFieldPrimitives();
const P=1n<<30n,unit=ONE/P,limb=32768,limbBig=32768n;
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n],abs=x=>x<0n?-x:x,qt=x=>[Number(fd(x[0],unit)),Number(cd(x[1],unit))],intervalMax=q=>max(abs(q[0]),abs(q[1]));
function cutoff(z){
 function val(t){if(t<=0n)return zero;if(t>=ONE)return one;
  const x=[t,t],y=sub(one,x),odds=sub(div(one,x),div(one,y));if(odds[0]>I(96)[1])return [0n,1n];if(odds[1]<I(-96)[0])return[ONE-1n,ONE];return div(one,add(one,[ep(odds[0])[0],ep(odds[1])[1]]));}
 return [val(z[0])[0],val(z[1])[1]];
}
export function trueAngularWeakRows(maxMode,halfNodes=512,strip='.045'){
 const project=physicalGalerkinWeights(Math.max(24,maxMode),halfNodes,strip),tab=Array(halfNodes+1),full=2*halfNodes,a=as(.43),A=div(mul(I(3),add(one,sq(a))),sub(one,sq(a))),B=div(mul(I(3),a),sub(one,sq(a)));
 tab[0]=one;tab[halfNodes]=neg(one);tab[halfNodes/2]=zero;
 function cos(k){k=((k%full)+full)%full;if(k>halfNodes)k=full-k;if(k>halfNodes/2)return neg(cos(halfNodes-k));if(tab[k])return tab[k];return tab[k]=rt(div(add(one,cos(2*k)),two));}
 const trig=Array.from({length:full},(_,i)=>{const k=qt(cos(i));return k.map(v=>{const h=Math.floor(v/limb);return {v,h,l:v-h*limb};});});
 function timesJ(v,odd){const out=Array.from({length:v.length+1},()=>zero);for(let j=0;j<v.length;j++){out[j]=add(out[j],mul(A,v[j]));if(odd&&!j)continue;const z=mul(B,v[j]);out[j+1]=add(out[j+1],z);if(!odd||j!==1)out[Math.abs(j-1)]=add(out[Math.abs(j-1)],z);}return out;}
 const da=v=>timesJ(v.map((q,j)=>mul(I(-j),q)),true),daa=v=>timesJ(da(v).map((q,j)=>mul(I(j),q)),false),plus=(x,y)=>Array.from({length:Math.max(x.length,y.length)},(_,j)=>add(x[j]??zero,y[j]??zero)),oneshift=x=>(x[0]=sub(x[0],one),x);
 function prep(vals){const a=vals.map(qt);if(a.reduce((s,c)=>s+Math.max(Math.abs(c[0]),Math.abs(c[1])),0)*(limb+1)>=2**52)throw Error('exact limb accumulator exhausted');return a;}
 function dots(row,l,odd){let H=0,L=0,U=0,V=0;
  for(let j=0;j<row.length;j++){const g=trig[((odd?halfNodes/2-l*j:l*j)%full+full)%full],a=row[j],pos=g[0].v>=0;
   if(!pos&&g[1].v>0)throw Error('unresolved trigonometric sign');
   const x=pos?a[0]:a[1],y=pos?a[1]:a[0],lo=x>=0?g[0]:g[1],hi=y>=0?g[1]:g[0];
   H+=x*lo.h;L+=x*lo.l;U+=y*hi.h;V+=y*hi.l;}
  return [(BigInt(H)*limbBig+BigInt(L))<<68n,(BigInt(U)*limbBig+BigInt(V))<<68n];
 }
 function normalizedFields(coeff,metric){
  const {w,u}=metric,w2=sq(w),v=coeff.v.map(b=>b.reduce(hull)),p=coeff.p.map(b=>b.reduce(hull)),q=coeff.q.map(b=>b.reduce(hull)),
   ss=oneshift(q.map((z,j)=>div(sub(z,mul(u,p[j])),w2))),tt=oneshift(plus(daa(v),p.map(z=>mul(u,z))).map(z=>div(z,w2))),
   st=da(p.map((z,j)=>sub(z,mul(u,v[j])))).map(z=>div(z,w2));
  return [v,p.map(z=>div(z,w)),da(v).map(z=>div(z,w)),ss,st,tt];
 }
 function observeFields(coeff,metric,inspect,closedAngularCells=false){
  const fields=normalizedFields(coeff,metric),prepared=fields.map(prep),
   distance=div(I('3.141592653589794'),I(2*halfNodes)),
   widths=closedAngularCells?fields.map(row=>mul(distance,[0n,row.reduce((s,v,j)=>s+BigInt(j)*intervalMax(v),0n)])[1]):null;
  for(let i=0;i<=halfNodes;i++)inspect(i,prepared.map((v,k)=>dots(v,i,k===2||k===4)),widths);
 }
 function rows({l,r,endTime,coeff,metric,complexBounds,type,border,pointsOnly=false}){
  const w=metric.w,u=metric.u,k=metric.k,w2=sq(w),K=div(k,w2),arrays=normalizedFields(coeff,metric).map(prep),
   t=[as(l)[0],as(r)[1]],tS=mul(I(4),sub(t,I('.25'))),tN=mul(I(4),sub(sub(as(endTime),I('.25')),t)),chi=mul(cutoff(tS),cutoff(tN)),points=Array.from({length:border?6:4},()=>[]),hc=border?.harmonic(l,r);
  for(let j=0;j<=halfNodes;j++){
   const [h,P,Q,X,Y,Z0]=arrays.map((a,k)=>dots(a,j,k===2||k===4)),W0=sub(mul(two,h),add(sq(P),sq(Q))),W=type?[max(W0[0],as(type.Wlower)[0]),W0[1]]:W0,Z=type?[Z0[0],min(Z0[1],-as(type.minusBttLower)[0])]:Z0;
   if(W[0]<=0n||Z[1]>=0n||W[0]>W[1]||Z[0]>Z[1])throw Error('loss of genuine scalar type on angular node '+j+' at '+l);
   const fac=div(one,mul(W,rt(W))),F=sub(sub(mul(X,Z),sq(Y)),mul(K,W)),V=mul(fac,add(mul(two,k),div(mul(I(3),mul(w2,F)),W)));
   if(border){
    const g=metric.amplitudeLogDerivative,c1=metric.c,dk=neg(metric.dc),dw=mul(mul(two,g),add(sq(P),sq(Q))),
     ds=sub(neg(mul(mul(two,g),add(X,one))),div(mul(c1,P),w)),dt=add(neg(mul(mul(two,g),add(Z,one))),div(mul(c1,P),w)),db=sub(neg(mul(mul(two,g),Y)),div(mul(c1,Q),w)),
     df=sub(sub(add(mul(ds,Z),mul(dt,X)),mul(two,mul(Y,db))),add(div(mul(sub(dk,mul(two,mul(g,k))),W),w2),mul(K,dw)));
    let arg=neg(as(border.normalization.center));for(let i=0;i<hc.length;i++)arg=add(arg,mul(hc[i],project.physicalCosine(j,i)));
    function tanhPoint(v){const t=ep(-2n*abs(v)),u=div(sub(one,t),add(one,t));return v<0n?neg(u):u;}
    const th=[tanhPoint(arg[0])[0],tanhPoint(arg[1])[1]],facKW=div(mul(I(-2),as(border.normalization.A)),as(border.normalization.reference)),zeta=mul(mul(facKW,chi),th),
     kw=neg(div(mul(w2,mul(rt(W),zeta)),mul(I(4),sq(h)))),eta=add(neg(mul(mul(w2,fac),add(df,mul(F,sub(mul(two,g),div(mul(I('1.5'),dw),W)))))),mul(mul(as(border.lambdaKW),kw),add(mul(two,g),div(dw,mul(two,W)))));
    points[4].push(eta);points[5].push(kw);
   }
   points[0].push(mul(Z,fac));points[1].push(neg(mul(Y,fac)));points[2].push(mul(sub(X,div(mul(chi,F),Z)),fac));points[3].push(V);
  }
  if(pointsOnly)return points;
  return points.map((xs,k)=>project.project(xs,as(complexBounds[k])[1],k===1).slice(0,maxMode+1));
 }
 return {rows,observeFields,halfNodes,maxMode,project};
}

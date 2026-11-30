"use strict";
// Interval proof for the R144 Gauss formula of the original unequal 48-phase metric.
// Each elementary operation on finite binary64 endpoints is padded by more than 20 ulps, including its padding computation.
const err=x=>5e-15*(1+Math.abs(x));
const pt=x=>[x,x],D=x=>[x-err(x),x+err(x)],Z=pt(0),O=pt(1);
const out=(a,b)=>[a-err(a),b+err(b)];
const add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{let u=a[0]*b[0],v=a[0]*b[1],w=a[1]*b[0],x=a[1]*b[1];return out(Math.min(u,v,w,x),Math.max(u,v,w,x))};
const div=(a,b)=>{if(b[0]*b[1]<=0)throw Error('zero denominator '+b);return mul(a,out(1/b[1],1/b[0]))};
const sum=a=>a.reduce(add,Z),k=(a,n)=>mul(a,pt(n)),square=a=>{let lo=a[0]<=0&&a[1]>=0?0:Math.min(a[0]**2,a[1]**2);return out(lo,Math.max(a[0]**2,a[1]**2))};
const dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),pair=(g,f,i,j)=>add(mul(g[i],f[j]),mul(g[i+1],f[j+1]));
const sc=(a,b)=>a.map(v=>mul(v,b));
const q=(a,b)=>div(pt(a),pt(b));
function trig(x){
 const xx=neg(square(x));let si=O,co=O;
 for(let j=20;j>=1;j--){si=add(O,div(mul(xx,si),pt(2*j*(2*j+1))));co=add(O,div(mul(xx,co),pt(2*j*(2*j-1))))}
 // |x|<=pi here. A degree-41 Taylor remainder is <1e-26.
 if(Math.max(Math.abs(x[0]),Math.abs(x[1]))>3.142)throw Error('Taylor range');
 return [add(co,out(-1e-25,1e-25)),add(mul(x,si),out(-1e-25,1e-25))];
}
const W=q(97,10000),T=q(203,5000),FL=q(111,1000),L=q(309,1000),soft=q(3,200),rise=q(119,250);
const knot=[0,.00714,.46886,.476,.524,.53114,.99286,1];
const rationalKnot=[Z,q(714,100000),q(46886,100000),q(476,1000),q(524,1000),q(53114,100000),q(99286,100000),O];
function taper(x) {
 const st=div(sub(x,FL),L),t=sub(st,q(1,25)),e=q(1,25);
 if(!(t[0]>0&&st[1]<.46))throw Error('outside middle linear first-derivative cell');
 // taper''=-1/(J L²), following rho(s)=3s²/e²−2s³/e³ on [0,e].
 const M=q(2877,12500),v=add(div(e,pt(2)),t),z=add(add(mul(square(e),q(3,20)),mul(div(e,pt(2)),t)),k(square(t),.5));
 // integral of the first smoothstep twice, at e, is (1/4−1/10)e²=.15e².
 const raw=[sub(O,div(z,M)),neg(div(v,mul(M,L))),neg(div(O,mul(M,square(L)))),Z];
 let coeff=[...Array(4).fill(0),.027022,.047825,.118370,.177575,.258455,.157497,.140732,...Array(4).fill(0)].map(pt);
 let knots=[...Array(8).fill(0),...Array.from({length:7},(_,i)=>(i+1)/8),...Array(8).fill(1)];
 for(let der=0;der<4;der++){
   const p=7-der;let r=knots.findIndex(i=>i>st[1])-1;if(st[0]<=knots[r])throw Error('spline span');
   let c=coeff.slice(r-p,r+1);
   for(let j=1;j<=p;j++)for(let i=p;i>=j;i--){let v=div(sub(st,pt(knots[r+i-p])),pt(knots[r+i+1-j]-knots[r+i-p]));c[i]=add(mul(sub(O,v),c[i-1]),mul(v,c[i]))}
   raw[der]=add(raw[der],c[p]);
   if(der<3){coeff=coeff.slice(1).map((v,i)=>div(k(sub(v,coeff[i]),p),mul(L,pt(knots[i+p+1]-knots[i+1]))));knots=knots.slice(1,-1)}
 }
 return raw;
}
function pulseAt(u,section){
 if(section>=4){let x=pulseAt(sub(O,u),6-section);return [x[0],neg(x[1])]}
 if(section===3)return [O,Z];let v=div(u,rise),den=sub(O,soft);
 if(section===1)return [div(sub(v,k(soft,.5)),den),div(O,mul(rise,den))];
 let z=section===0?div(v,soft):div(sub(O,v),soft);
 const part=mul(mul(soft,mul(square(z),z)),sub(O,k(z,.5)));
 const p=section===0?div(part,den):div(sub(den,part),den),d=div(mul(square(z),sub(pt(3),k(z,2))),mul(rise,den));
 return [p,d];
}
function mesh(n,top){
 let cells=[];
 for(let i=0;i<7;i++){
  let l=rationalKnot[i],r=rationalKnot[i+1],b=knot[i+1];if(knot[i]>top[1])break;
  if(top[1]<b){r=top;b=top[1]}const h=div(sub(r,l),pt(n));
  for(let j=0;j<n;j++){
   const a=add(l,k(h,j)),b=add(l,k(h,j+1));
   // On each listed polynomial piece p is monotone. Endpoint evaluation gives its enclosure.
   const p=pulseAt(a,i)[0],q=pulseAt(b,i)[0];
   cells.push({h,p:[Math.min(p[0],q[0]),Math.max(p[1],q[1])],i});
  }
  if(top[1]<knot[i+1])break;
 }
 return cells;
}
function comp(a,cells,cs){
 const nn=[Z,Z,Z,Z],dd=[Z,Z,Z,Z];
 for(const c of cs)for(const {p,h} of cells){
  let v=mul(c,p),[co,si]=trig(mul(a,v)),[_,sh]=trig(k(mul(a,v),.5)),h0=k(h,.25),h1=mul(h0,k(mul(p,sub(O,p)),4));
  let s=[k(square(sh),2),mul(si,v),mul(co,square(v)),neg(mul(si,mul(square(v),v)))];
  let d=[co,neg(mul(si,v)),neg(mul(co,square(v))),mul(si,mul(square(v),v))];
  for(let i=0;i<4;i++){nn[i]=add(nn[i],mul(h0,s[i]));dd[i]=add(dd[i],mul(h1,d[i]))}
 }
 let b=[div(nn[0],dd[0])];
 for(let i=1;i<4;i++){
  let acc=nn[i];for(let j=1;j<=i;j++)acc=sub(acc,k(mul(b[i-j],dd[j]),i===3&&j!==3?3:i===2&&j===1?2:1));
  b.push(div(acc,dd[0]));
 }
 return b;
}
function force(a,b,c,p,dp,sign){
 const q=k(mul(p,sub(O,p)),4),qy=div(k(mul(sub(O,k(p,2)),dp),4*sign),W),v=k(mul(c,p),sign);
 const [co,si]=trig(mul(a,v)),omega=div(mul(a,mul(c,dp)),W),
 lambda=add(O,mul(b[0],q)),aa=mul(b[1],q),bb=mul(b[2],q),cc=mul(b[3],q),
 a2=sub(bb,mul(lambda,square(v))),a3=sub(cc,k(mul(aa,square(v)),3)),b3=mul(v,sub(k(bb,3),mul(lambda,square(v))));
 function rot(u,v){return [sub(mul(u,co),mul(v,si)),add(mul(u,si),mul(v,co))]}
 return [...rot(lambda,Z),...rot(aa,mul(lambda,v)),...rot(a2,k(mul(aa,v),2)),...rot(a3,b3),...rot(mul(b[0],qy),mul(lambda,omega))];
}
function Qj(g,f){return [pair(g,f,2,0),add(pair(g,f,4,0),pair(g,f,2,2)),sum([pair(g,f,6,0),k(pair(g,f,4,2),2),pair(g,f,2,4)])]}
function one(aj,phase,cells,last,y){
 const [a,ap,app,appp]=aj, [co,si]=trig(phase),R=q(673,1000),cs=sc([co,si,neg(mul(R,si)),neg(mul(R,co))],T),b=comp(a,cells,cs);
 let g=[k(W,-4),Z,Z,Z,Z,Z,Z,Z],h=[Z,Z,Z];
 function walk(cell,c,sign){
  const f=force(a,b,c,cell.p,Z,sign),w=mul(W,cell.h),v=g.map((t,i)=>add(t,mul([0,w[1]],f[i])));
  h=Qj(v,f).map((q,i)=>add(h[i],mul(w,q)));
  g=g.map((q,i)=>add(q,mul(w,f[i])));
 }
 for(let j=3;j>=0;j--)for(let i=cells.length-1;i>=0;i--)walk(cells[i],cs[j],-1);
 for(const v of last)walk(v,cs[0],1);
 let sec=knot.findIndex(v=>v>y[1])-1;const [p,dp]=pulseAt(y,sec),f=force(a,b,cs[0],p,dp,1);
 const [B,Ba,Baa]=h,By=pair(g,f,2,0),Bay=add(pair(g,f,4,0),pair(g,f,2,2)),Byy=add(pair(f,f,2,0),pair(g,f,2,8));
 return [
 [sub(sub(O,mul(app,B)),mul(square(ap),Ba)),mul(ap,g[2]),mul(ap,g[3])],
 [neg(mul(ap,By)),f[0],f[1]],
 [neg(sum([mul(appp,B),k(mul(mul(ap,app),Ba),3),mul(mul(square(ap),ap),Baa)])),add(mul(app,g[2]),mul(square(ap),g[4])),add(mul(app,g[3]),mul(square(ap),g[5]))],
 [neg(add(mul(app,By),mul(square(ap),Bay))),mul(ap,f[2]),mul(ap,f[3])],
 [neg(mul(ap,Byy)),f[8],f[9]]];
}
function det(g){return sub(mul(g[0][0],g[1][1]),square(g[0][1]));}
function projection(g,i,j){
 const p=g[0][0],f=g[0][1],q=g[1][1],u=g[i][0],v=g[i][1],a=g[j][0],b=g[j][1];
 const proj=sum([mul(q,mul(u,a)),mul(p,mul(v,b)),neg(mul(f,add(mul(u,b),mul(v,a))))]);
 return sub(g[i][j],div(proj,det(g)));
}
function cross(a,b){return [sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))]}
function run(n=12){
 const x=q(63,250),y=div(q(96,10000),W),aa=taper(x),cells=mesh(n,O),last=mesh(n,y),pi=D(Math.PI);
 const m=Array.from({length:5},()=>Array(5).fill(Z));let ends=[];
 for(let j=0;j<=48;j++){
  const r=one(aa,mul(pi,q(j,48)),cells,last,y);const s=r.map(a=>r.map(b=>dot(a,b)));
  if(j<48)for(let i=0;i<5;i++)for(let k=0;k<5;k++)m[i][k]=add(m[i][k],div(s[i][k],pt(48)));
  if(j===0||j===48){
   const n=cross(r[0],r[1]),h=r.slice(2).map(z=>dot(n,z));
   ends.push({j,unnormalized_II:h,D:sub(mul(h[0],h[2]),square(h[1]))});
  }
 }
 const kg=div(sub(projection(m,2,4),projection(m,3,3)),det(m));
 return {n,x,y:q(96,10000),taper:aa,metric_det:det(m),target_K:kg,ends};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||12))));
if(typeof module!=="undefined")module.exports={run};

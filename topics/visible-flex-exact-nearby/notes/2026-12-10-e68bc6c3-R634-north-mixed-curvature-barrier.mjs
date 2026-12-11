// node 2026-12-10-e68bc6c3-R634-north-mixed-curvature-barrier.mjs
// Verify (3) pointwise and (4) by lower sums, on every possible northern metric.
import {readFileSync} from 'node:fs';

// Binary64 enclosures. All arithmetic endpoints are rounded outward by one unit.
const view = new DataView(new ArrayBuffer(8));
function next(x,dir) {
  if (!Number.isFinite(x)) return x;
  if (x===0) return dir*Number.MIN_VALUE;
  view.setFloat64(0,x);
  let b=view.getBigUint64(0);
  view.setBigUint64(0,b+BigInt(Math.sign(x)*dir));
  return view.getFloat64(0);
}
const lo=x=>next(x,-1),hi=x=>next(x,1),pt=x=>[x,x],wide=x=>[lo(x),hi(x)];
const add=(x,y)=>[lo(x[0]+y[0]),hi(x[1]+y[1])],sub=(x,y)=>[lo(x[0]-y[1]),hi(x[1]-y[0])];
function mul(x,y){const v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [lo(Math.min(...v)),hi(Math.max(...v))];}
function div(x,y){if(y[0]<=0&&y[1]>=0)throw Error("zero denominator");return mul(x,[lo(1/y[1]),hi(1/y[0])]);}
const neg=x=>[-x[1],-x[0]],sq=x=>x[0]>=0?mul(x,x):x[1]<=0?mul(neg(x),neg(x)):[0,hi(Math.max(x[0]*x[0],x[1]*x[1]))];
const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],one=pt(1),zero=pt(0),two=pt(2);
const clip=(a,b)=>[Math.max(a[0],b[0]),Math.min(a[1],b[1])];
function posExp(x) {
  // x is a nonnegative binary endpoint, x<=64. Reduce by 128 and sum a
  // convergent series with remainder below twice its first omitted term.
  if(x>64)throw Error("exp range");let y=div(pt(x),pt(128)),t=one,r=one;
  for(let i=1;i<=20;i++){t=div(mul(t,y),pt(i));r=add(r,t);}
  r[1]=add(r,mul(two,div(mul(t,y),pt(21))))[1];
  for(let i=0;i<7;i++)r=sq(r);return r;
}
function ex1(x){return x<0?div(one,posExp(-x)):posExp(x);}
function exp(x){return [ex1(x[0])[0],ex1(x[1])[1]];}
function gate(x,len) {
  if((x[0]<1/32&&x[1]>1/32)||(x[0]<31/32&&x[1]>31/32)){
    const cut=x[0]<1/32?1/32:31/32;
    const a=gate([x[0],cut],len),b=gate([cut,x[1]],len);
    return a.map((z,i)=>hull(z,b[i]));
  }
  if(x[1]<=1/32||x[0]>=31/32){
    const v=x[1]<=1/32?[0,1e-12]:[1-1e-12,1];
    return [v,div([0,1e-9],len),div([-1e-6,1e-6],sq(len))];
  }
  const y=sub(one,x),ix=div(one,x),iy=div(one,y);
  const h=div(one,add(one,exp(sub(ix,iy)))),b=mul(h,sub(one,h)),g=add(sq(ix),sq(iy));
  const gp=mul(two,sub(mul(iy,sq(iy)),mul(ix,sq(ix))));
  return [h,div(mul(b,g),len),div(mul(b,add(mul(sub(one,mul(two,h)),sq(g)),gp)),sq(len))];
}
function hex(s){view.setBigUint64(0,BigInt("0x"+s));return view.getFloat64(0);}
function build(j) {
 const lines=j.knots.map(r=>r.map(hex)), bump=j.bump.map(hex);
 const cubics=lines.slice(0,-1).map(([t,v,vp],i)=>{
  const [T,V,VP]=lines[i+1],H=sub(pt(T),pt(t)),b=mul(pt(vp),H),h1=mul(pt(VP),H),d0=sub(pt(V),pt(v));
  const d=sub(sub(mul(pt(3),d0),mul(two,b)),h1),e=add(sub(b,mul(two,d0)),h1);
  return u=>{const x=div(sub(u,pt(t)),H);return [add(pt(v),mul(x,add(b,mul(x,add(d,mul(x,e)))))),div(add(b,mul(x,add(mul(two,d),mul(pt(3),mul(x,e))))),H),div(add(mul(two,d),mul(pt(6),mul(x,e))),sq(H))];};
 });
 function blended(z,a,b,L,R){
  const len=sub(b,a),[h,hp,hpp]=gate(clip(div(sub(z,a),len),[0,1]),len),x=pt((z[0]+z[1])/2),dz=sub(z,x);
  const l=L(z),r=R(z),lm=L(x),rm=R(x);
  let d2=sub(r[2],l[2]),d1=add(sub(rm[1],lm[1]),mul(dz,d2)),d0=add(sub(rm[0],lm[0]),mul(dz,d1));
  return [add(l[0],mul(h,d0)),add(add(l[1],mul(h,d1)),mul(hp,d0)),add(add(add(l[2],mul(h,d2)),mul(two,mul(hp,d1))),mul(hpp,d0))];
 }
 const pieces=[];
 for(let i=27;i<=53;i++){
  const [k,,,dk]=lines[i], [K,,,dK]=lines[i+1], kl=pt(k), kr=pt(K), l=sub(kl,pt(dk)),h=add(kl,pt(dk)),L=sub(kr,pt(dK)),H=add(kr,pt(dK));
  let blendL=i===28?add(kl,div(pt(dk),pt(5))):l;
  if(i===28)pieces.push([kl,blendL,cubics[i-1]]);
  pieces.push([i===28?blendL:kl,h,z=>blended(z,blendL,h,cubics[i-1],cubics[i])]);
  pieces.push([h,L,cubics[i]]);
  pieces.push([L,kr,i+1===28?cubics[i]:z=>blended(z,L,H,cubics[i],cubics[i+1])]);
 }
 function jet(z){
  let result=null;
  for(const [a,b,F] of pieces){
   let l=Math.max(a[0],z[0]),h=Math.min(b[1],z[1]);if(l>h)continue;
   const jj=F([l,h]);result=result?jj.map((v,i)=>hull(v,result[i])):jj;
  }
  if(!result)throw Error("time coverage");
  if(z[1]>bump[0]&&z[0]<bump[1]) {
    const wd=sub(pt(bump[1]),pt(bump[0])), s=clip(div(sub(z,pt(bump[0])),wd),[0,1]);
    const r=mul(s,sub(one,s));let g;
    if (r[1]<1/32){
      // y>=32, y^j exp(4-y) decreases; y^4 exp(4-y) < 1e-6.
      g=[[0,1e-12],[-1e-8,1e-8],[-2e-6,2e-6]];
    } else {
      const y=div(one,r),y2=sq(y),E=exp(sub(pt(4),y));
      const deriv=mul(mul(E,y2),sub(one,mul(two,s)));
      const sec=mul(mul(E,y2),add(pt(6),mul(y,sub(y,pt(6)))));
      g=[E,deriv,sec];
    }
    result[0]=add(result[0],mul(pt(-bump[2]),g[0]));result[1]=add(result[1],div(mul(pt(-bump[2]),g[1]),wd));
    result[2]=add(result[2],div(mul(pt(-bump[2]),g[2]),sq(wd)));
  }
  return result;
 }
 return {jet};
}

const profile=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8')), js=[profile,profile.amplitude.plus,profile.amplitude.minus].map(build);
const coeff=mul(wide(.00001),[-16384,16384]),dt=1/32768,beg=52403,end=63890;
function jets(z){let [p,h,l]=js.map(j=>j.jet(z));return p.map((v,i)=>add(v,mul(coeff,sub(h[i],l[i]))));}
function mk(z,ww,jj){
 const [v,vp,vpp]=jj,k=neg(vp),ak=add(neg(vpp),mul(two,mul(k,v))),ex=exp(mul(v,sub(pt(z[1]),pt(z[0])))),
 w1=mul(ww,ex),w=hull(ww,w1),wc=sq(w),a=mul(wc,k),at=mul(wc,ak),vr=div(v,wc),q2=sub(one,sq(v)),q=[lo(Math.sqrt(q2[0])),hi(Math.sqrt(q2[1]))];
 return {w,w1,a,at,k,vr,base:div(a,mul(w,q))};
}
function check(cell,R0,R1,d,M1,M2){
 const {w,a,at,vr}=cell,RR=hull(pt(R0),pt(R1)),s=div(sub(pt(R1),pt(R0)),pt(d)),D=add(a,s[0]>=0?zero:wide(M1*M1));
 return sub(add(mul(at,RR),mul(D,s)),add(div(pt(M2),w),div(vr,RR)))[0];
}
function advance(cell,R0,d,M1,M2) {
 const {w,a,at,vr}=cell;
 let s=0,R1=R0;
 for(let i=0;i<25;i++){
   let RR=hull(pt(R0),pt(R1)),N=sub(add(div(pt(M2),w),div(vr,RR)),mul(at,RR))[1];
   if(a[0]<=0){if(check(cell,R0,R0,d,M1,M2)>0)return R0;throw Error("k nonpositive");}
   const S=div(pt(N),add(a,N>=0?zero:wide(M1*M1)))[1]; 
   s=Math.max(S+.0001+.0003*Math.abs(S),(.004-R0)/d);
   R1=R0+d*s;
   if(check(cell,R0,R1,d,M1,M2)>0)return R1;
   if(!Number.isFinite(R1)||R1<=0)break;
 }
 throw Error("barrier failed R="+R0+", s="+s);
}
function go(M1,M2,ww,je,opts={}){
 let R=opts.R||1,G=0,Gbest=-1,Gt=-1,rlog=[],mx=0; const start=opts.start||beg,finish=opts.end||end;
 for(let i=start;i<finish;i++){
   const z=[i*dt,(i+1)*dt],cell=opts.cells?opts.cells[i-start]:mk(z,ww,je[i-start]),R1=advance(cell,R,dt,M1,M2);
   const rate=sub(div(one,mul(cell.w,hull(pt(R),pt(R1)))),cell.base);G=lo(G+lo(dt*rate[0]));
   if(G>Gbest){Gbest=G;Gt=z[1];}if((i-start)%600===0)rlog.push([z[0],R,G]);mx=Math.max(mx,R1);
   R=R1;ww=cell.w1;
 }
 return {Gbest,Gt,rlog,mx};
}

function certificate(je,lowBin,highBin){
 const initial=[lo(1.59913),beg*dt],ji=jets(initial),lower=[Infinity,Infinity,Infinity],physicalMargin=[Infinity],out=[];
 for(let b=lowBin;b<highBin;b++){
   const w0=b/128,st=[w0,(b+1)/128], padw=mul(st,[.9999,1.0001]), init=mk(initial,padw,ji),cells=[];
   let ww=st;
   for(let i=beg;i<end;i++){const cell=mk([i*dt,(i+1)*dt],ww,je[i-beg]);cells.push(cell);ww=cell.w1;}
   let caseRes=[];
   const rimMax=pt(st[1]),pm=wide(.22564),slope=wide(1.85);
   const M1phys=mul(rimMax,pm)[1],M2phys=mul(rimMax,slope)[1];
   const oscphys=mul(rimMax,sub(mul(pm,div(wide(3.141593),pt(3))),div(sq(pm),mul(two,slope))))[1];
   for(const [idx,M1,M2,amt] of [[0,hi(.498),hi(1.5),.332],[1,hi(.391),hi(2.5),.409],[2,M1phys,M2phys,oscphys]]){
     const A=2.24*w0*w0,z=M2/w0,Z=.394/(w0*w0),R=((z+Math.sqrt(z*z+4*A*Z))/(2*A))+.006;
     if(check(init,R,R,1,M1,M2)<=0)throw Error("initial sign proof");
     const initCapacity=sub(div(one,mul(init.w,pt(R))),init.base);
     if(initCapacity[0]<=0)throw Error("initial payment");
     const a=go(M1,M2,st,je,{R,cells});lower[idx]=Math.min(lower[idx],a.Gbest);
     if(idx===2)physicalMargin[0]=Math.min(physicalMargin[0],lo(a.Gbest-amt));
     if(a.Gbest<=amt)throw Error("insufficient capacity "+[b,idx,a.Gbest]);
     caseRes.push(a.Gbest);
   }
   out.push([b,caseRes]);
 }
 return {lower,physicalMargin,out};
}
const jcache=[];
for(let i=beg;i<end;i++)jcache.push(jets([i*dt,(i+1)*dt]));
const result=certificate(jcache,202,222);
if(result.lower[0]<.9064||result.lower[1]<.5048||result.physicalMargin[0]<.01182)throw Error("published bound");
console.log(JSON.stringify({widthBins:20,timeCells:end-beg,minimumPaidExcess:result.lower,physicalMargin:result.physicalMargin}));

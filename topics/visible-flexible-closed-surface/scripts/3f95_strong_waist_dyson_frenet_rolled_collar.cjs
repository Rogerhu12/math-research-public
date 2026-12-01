'use strict';
// All sine, root, arithmetic and jet bounds come from the frozen directed collar kernel.
const fs=require('fs'), path=require('path'), crypto=require('crypto'), vm=require('vm');
const filename=path.join(__dirname,'3f95_strong_waist_moving_collar_finite_certificate.cjs');
const kernel=fs.readFileSync(filename,'utf8');
if(crypto.createHash('sha256').update(kernel).digest('hex')!=='35a8f9449e4038221196b73b8fb5e0f657d4feff92702d37f2fc1f40f0b6686b')throw Error('changed real interval kernel');
const cut=kernel.indexOf('const L=rat(1,5)');
if(cut<0)throw Error('missing validated operations');
const {J,pt,rat,hull,add,sub,mul,div,neg,sq,sqrt,abs,sincos,up}=vm.runInNewContext(kernel.slice(0,cut)+';({J,pt,rat,hull,add,sub,mul,div,neg,sq,sqrt,abs,sincos,up})');
const zero=pt(0),one=pt(1),pi=hull(rat(3141592653589793,1e15),rat(3141592653589794,1e15)),L=div(pi,pt(3)),r=rat(51,50);
const cz=(v,n=4)=>new J([v,...Array.from({length:n},()=>zero)]);
const dim=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const eye=()=>dim(9,i=>pt(i%4===0?1:0));
const vect=(a,b,f)=>a.map((v,i)=>f(v,b[i]));
const arrAdd=(a,b)=>vect(a,b,add),arrSub=(a,b)=>vect(a,b,sub),scale=(a,x)=>a.map(v=>mul(x,v));
const dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(v,b[i])),zero);
const act=(A,b)=>dim(3,i=>dot(A.slice(3*i,3*i+3),b));
const mat=(A,B)=>dim(9,n=>dot(A.slice(3*Math.floor(n/3),3*Math.floor(n/3)+3),[B[n%3],B[3+n%3],B[6+n%3]]));
const skew=b=>[zero,neg(b[2]),b[1],b[2],zero,neg(b[0]),neg(b[1]),b[0],zero];
const size=a=>sqrt(a.reduce((s,x)=>add(s,sq(x)),zero));
function sum(a){
 let p=a.slice();while(p.length>1){let b=[];for(let i=0;i<p.length;i+=2)b.push(i+1<p.length?add(p[i],p[i+1]):p[i]);p=b;}return p[0];
}
function meanInt(m,b,h){const h2=sq(h);return mul(h,add(add(m.c[0],mul(div(h2,pt(12)),m.c[2])),mul(div(sq(h2),pt(80)),b.c[4])));}
function geom(x,half){
 const X=J.x(x,4),xi=X.scale(L),[sx,cx]=xi.trig(),phi=half?X.scale(neg(pi)).shift(pi):X.scale(pi);
 let [s,c]=phi.trig();if(half)c=c.scale(pt(-1));
 const l=s.scale(rat(1,64)),d=c.scale(rat(3,64)),[h,cs]=l.trig(),w=cs.times(cs).plus(d.times(d)).root();
 const U=cs.times(cs).plus(d.times(d).scale(pt(2))).times(h).minus(cs.times(l).scale(pt(9)));
 return {w,U,T:[cs.times(sx).scale(pt(-1)),cs.times(cx),h]};
}
function gate(z){
 if(z.c[0][1]<=0)return cz(zero);
 if(z.c[0][0]>=1)return cz(one);
 let x=new J(z.c.slice());x.c[0]=[Math.max(0,z.c[0][0]),Math.min(1,z.c[0][1])];
 // x^5*(126-420x+540x²-315x³+70x⁴); reflect at 1 to avoid dependency blow-up.
 function smooth(t){
   let P=cz(pt(70));for(const q of [-315,540,-420,126])P=P.times(t).shift(pt(q));
   const t2=t.times(t);return P.times(t2.times(t2)).times(t);
 }
 function scalar(v){
   const d=cz(pt(v));
   return v>.5?cz(one).minus(smooth(cz(one).minus(d))).c[0]:smooth(d).c[0];
 }
 const b4=t=>{const t2=t.times(t);return t2.times(t2);};
 const gprime=b4(x.times(cz(one).minus(x))).scale(pt(630));
 const dy=gprime.short(3).times(x.diff());
 let y=new J([hull(scalar(x.c[0][0]),scalar(x.c[0][1])),...dy.c.map((v,i)=>div(v,pt(i+1)))]);
 if(z.c[0][0]<0)y=new J(y.c.map(v=>hull(v,zero)));
 if(z.c[0][1]>1)y=new J(y.c.map((v,i)=>hull(v,i===0?one:zero)));
 return y;
}
function coeff(g,xu,k,lam,half){
 const rho=g.w.scale(div(L,k)),u=new J([xu,...rho.c.slice(0,4).map((v,i)=>div(v,pt(i+1)))]);
 const dist=half?cz(L).minus(u):u,gate0=gate(dist.shift(neg(rat(9,100))).scale(rat(100,23)));
 const c3=dist.scale(pt(3)).trig()[1].scale(half?pt(-1):one);
 const b=gate0.times(rho).times(g.U).scale(k).over(g.w.times(g.w).times(g.w));
 const v=gate0.times(rho).times(c3).scale(mul(pt(-4),lam));
 const beta=g.U.scale(neg(k)).over(g.w.times(g.w).times(g.w).scale(lam));
 return {beta,gate:gate0,c3,rho,w0:g.T.map(t=>t.times(b)),w1:g.T.map(t=>t.times(v)),p:g.T.map(t=>t.times(rho).scale(r))};
}
function prepare(n){
 if(n%2||n<32||n>16384)throw Error('even partition 32..16384');
 const h=rat(1,n),cells=dim(n,i=>{
   const x=rat(i,n),y=rat(i+1,n),half=i>=n/2;return {half,lo:geom(x,half),mid:geom(rat(2*i+1,2*n),half),box:geom(hull(x,y),half)};
 });
 const k=sum(cells.map(c=>meanInt(c.mid.w,c.box.w,h))),lam=sqrt(mul(sub(k,one),add(k,one)));
 let u=zero;const cs=cells.map(c=>{
  const du=mul(div(L,k),meanInt(c.mid.w,c.box.w,h)),end=add(u,du);
  const value={lo:coeff(c.lo,u,k,lam,c.half),box:coeff(c.box,hull(u,end),k,lam,c.half)};
  u=end;return value;
 });
 if(u[0]>L[1]||u[1]<L[0])throw Error('arclength consistency');
 return {cs,k,lam,h,n};
}
function integrateStage(A,B,P,amp0,amp1,h,isbox){
 const V=dim(5,q=>[0,1,2].map(j=>add(mul(A[j].c[q],amp0),mul(B[j].c[q],amp1))));
 const coeff=V.map(skew),p=P[0].c.map((_,q)=>P.map(s=>s.c[q]));
 const d=mul(h,sum(V[0].map(z=>pt(abs(z)))))[1];
 const initial=isbox?dim(9,()=>[-d,d]):dim(9,()=>zero);
 const R=[arrAdd(eye(),initial)],delta=[],base=[],extra=[];
 for(let q=1;q<=(isbox?5:4);q++){
  let rr=dim(9,()=>zero),ee=dim(3,()=>zero);
  for(let j=0;j<q;j++){
   rr=arrAdd(rr,mat(R[j],coeff[q-1-j]));
   ee=arrAdd(ee,act(j===0?initial:R[j],p[q-1-j]));
  }
  const den=rat(1,q);
  R[q]=scale(rr,den);delta[q]=R[q];
  base[q]=scale(p[q-1],den);extra[q]=scale(ee,den);
 }
 return [delta,base,extra];
}
function local(lo,box,amp0,amp1,h){
 const a=integrateStage(lo.w0,lo.w1,lo.p,amp0,amp1,h,false);
 const b=integrateStage(box.w0,box.w1,box.p,amp0,amp1,h,true);
 return a.map((v,i)=>{
  let ans=b[i][5];
  for(let j=4;j>=1;j--)ans=arrAdd(v[j],scale(ans,h));
  return scale(ans,h);
 });
}
function shoot(pre,a,mu){
 const [sa,ca]=sincos(a),amp0=sub(mul(mu,ca),one),amp1=mul(mu,sa);
 let S=dim(9,()=>zero),p0=dim(3,()=>zero),dp=dim(3,()=>zero);
 for(const cell of pre.cs){
   const [dB,q,extra]=local(cell.lo,cell.box,amp0,amp1,pre.h);
   dp=arrAdd(dp,arrAdd(act(S,q),arrAdd(extra,act(S,extra))));
   p0=arrAdd(p0,q);
   S=arrAdd(S,arrAdd(dB,mat(S,dB)));
 }
 const c=rat(1,2),s=div(sqrt(pt(3)),pt(2)),Q0=[c,neg(s),zero,s,c,zero,zero,zero,pt(-1)];
 const dQ=mat(S,Q0),Q=arrAdd(Q0,dQ);
 const trace=sum([dQ[0],dQ[4],dQ[8]]);
 const d0=rat(3,64),w=sqrt(add(one,sq(d0)));
 const e=[div(add(one,mul(pre.lam,d0)),mul(pre.k,w)),zero,div(sub(pre.lam,d0),mul(pre.k,w))];
 const ch0=arrSub(arrAdd(p0,act(Q0,p0)),scale(arrSub(act(mat(Q0,Q0),e),e),rat(1,100)));
 const dch=arrSub(arrAdd(arrAdd(dp,act(Q,dp)),act(dQ,p0)),
                   scale(act(arrAdd(mat(Q,dQ),mat(dQ,Q0)),e),rat(1,100)));
 const change=div(add(mul(pt(2),dot(ch0,dch)),dot(dch,dch)),add(size(ch0),size(arrAdd(ch0,dch))));
 return {trace,chord_change:change,k:pre.k};
}
function run(n=512){
 const p=prepare(n),a=rat(45,100),lo=rat(1094494,1000000),hi=rat(1094497,1000000);
 const first=shoot(p,a,lo),last=shoot(p,a,hi),whole=shoot(p,a,hull(lo,hi));
 const result={n,angle:a,mu_interval:[lo[0],hi[1]],first,last,whole};
 result.passed=first.trace[1]<0&&last.trace[0]>0&&whole.chord_change[0]>1e-6;
 return result;
}

function polynomial(pre,N=4){
 const key=(a,b)=>a*(N+1)+b,fromKey=i=>[Math.floor(i/(N+1)),i%(N+1)];
 const Z=()=>dim(9,()=>zero);
 let all=new Map([[0,eye()]]),ma=zero,mb=zero;
 // The coefficient of each ordered local word of length l occupies a simplex of volume h^l/l!.
 for(const cell of pre.cs){
  const hulls=[],means=[];
  for(const name of ['w0','w1']){
    const M=cell.box[name],low=cell.lo[name];
    hulls.push(skew(M.map(f=>f.c[0])));
    means.push(skew(low.map((w,j)=>{
      let t=div(M[j].c[4],pt(5));
      for(let d=3;d>=0;d--)t=add(div(w.c[d],pt(d+1)),mul(pre.h,t));
      return mul(t,pre.h);
    })));
    const bound=mul(pre.h,sum(M.map(z=>pt(abs(z.c[0])))));
    if(name==='w0')ma=add(ma,bound);else mb=add(mb,bound);
  }
  const loc=new Map([[key(1,0),means[0]],[key(0,1),means[1]]]);
  let prev=[eye()],fac=one;
  for(let degree=1;degree<=N;degree++){
   const t=dim(degree+1,i=>{
    let a=Z();
    if(i>0)a=arrAdd(a,mat(prev[i-1],hulls[0]));
    if(i<degree)a=arrAdd(a,mat(prev[i],hulls[1]));
    return a;
   });
   fac=mul(fac,div(pre.h,pt(degree)));
   if(degree>1)for(let i=0;i<=degree;i++)loc.set(key(i,degree-i),scale(t[i],fac));
   prev=t;
  }
  const next=new Map(all);
  for(const [i,m] of all){let [a,b]=fromKey(i);
   for(const [j,v] of loc){let [c,d]=fromKey(j);
    if(a+b+c+d>N)continue;
    const k=key(a+c,b+d);
    next.set(k,arrAdd(next.get(k)||Z(),mat(m,v)));
   }
  }
  all=next;
 }
 const c=rat(1,2),ss=div(sqrt(pt(3)),pt(2)),Q0=[c,neg(ss),zero,ss,c,zero,zero,zero,pt(-1)];
 const terms=[];
 for(const [ix,m]of all){if(ix===0)continue;const M=mat(m,Q0);
  terms.push([...fromKey(ix),sum([M[0],M[4],M[8]])]);
 }
 return {terms,ma,mb,N};
}
function power(v,n){let x=one;for(let i=0;i<n;i++)x=mul(x,v);return x;}
function evaluate(H,A,B,derivative){
 const mag=add(mul(pt(abs(A)),H.ma),mul(pt(abs(B)),H.mb));
 if(mag[1]>=1)throw Error('large Dyson majorant');
 // exp(m) <= 1/(1-m). Norm of the coefficient with one marked A factor
 // after order N is <= ma * exp(m)*m^N/N!.
 const d=derivative?1:0,n=H.N+1-d;
 let fac=1;for(let i=2;i<=n;i++)fac*=i;
 const rest=div(mul(mul(pt(3),derivative?H.ma:one),power(mag,n)),mul(pt(fac),sub(one,mag)));
 const items=H.terms.filter(t=>t[0]>=d).map(([i,j,c])=>mul(mul(mul(c,pt(d?i:1)),power(A,i-d)),power(B,j)));
 return add(sum(items),[-rest[1],rest[1]]);
}
function globalBranch(pre){
 const H=polynomial(pre),amin=rat(-7,100),amax=rat(4,100),bmax=rat(477,1000);
 const A=hull(amin,amax),B=hull(zero,bmax),slope=evaluate(H,A,B,true);
 const lows=[],highs=[],roots=[];
 for(let j=0;j<64;j++){
   const bs=hull(mul(bmax,rat(j,64)),mul(bmax,rat(j+1,64)));
   const left=evaluate(H,amin,bs,false),right=evaluate(H,amax,bs,false);
   lows.push(left[1]);highs.push(right[0]);
   // Binary64 bisections only choose exact dyadic trial scalars. Both outer signs are checked.
   let a=amin[0],b=amax[1];
   for(let q=0;q<23;q++){const c=(a+b)/2;if(evaluate(H,pt(c),bs,false)[1]<0)a=c;else b=c;}
   const lo=a;a=amin[0];b=amax[1];
   for(let q=0;q<23;q++){const c=(a+b)/2;if(evaluate(H,pt(c),bs,false)[0]>0)b=c;else a=c;}
   if(evaluate(H,pt(lo),bs,false)[1]>=0||evaluate(H,pt(b),bs,false)[0]<=0)throw Error('root isolation');
   roots.push([lo,b,bs[0],bs[1]]);
 }
 const passed=slope[0]>0&&Math.max(...lows)<0&&Math.min(...highs)>0;
 return {slope,root_edge_signs:[Math.max(...lows),Math.min(...highs)],roots,ma:H.ma,mb:H.mb,passed};
}

function regularity(pre,branch){
 let disc=1,jmin=1,curv=0,betaMax=0,btMax=0,motion=0;
 for(const [al,ah,bl,bh] of branch.roots){
   const A=[al,ah],B=[bl,bh],delta=add(mul(pt(abs(A)),branch.ma),mul(pt(abs(B)),branch.mb));
   motion=Math.max(motion,mul(pt(3),delta)[1]);
   for(const c of pre.cs){
    const z=c.box;
    const beta=z.beta.plus(z.gate.times(z.beta.scale(A).plus(z.c3.scale(mul(pt(4),B)))));
    const Dp=div(beta.c[1],z.rho.c[0]),den=add(one,sq(beta.c[0]));
    const edge=sub(one,sq(r)),D=add(sq(r),mul(den,edge));
    if(D[0]<=0)throw Error('ruling discriminant');
    const vv=hull(zero,div(edge,add(r,sqrt(D))));
    const J=add(r,mul(vv,add(den,[-abs(Dp),abs(Dp)])));
    if(J[0]<=0)throw Error('ruling determinant');
    disc=Math.min(disc,D[0]);jmin=Math.min(jmin,J[0]);
    curv=Math.max(curv,div(mul(pre.lam,den),J)[1]);
    betaMax=Math.max(betaMax,abs(beta.c[0]));btMax=Math.max(btMax,abs(Dp));
   }
 }
 return {disc,jmin,curv,betaMax,btMax,motion};
}
function certificate(n=2048){
 const p=prepare(n),b=globalBranch(p),z=regularity(p,b);
 const a=rat(45,100),lo=rat(1094494,1000000),hi=rat(1094497,1000000),first=shoot(p,a,lo),last=shoot(p,a,hi),whole=shoot(p,a,hull(lo,hi));
 const [sn,cs]=sincos(a),A=sub(mul(hull(lo,hi),cs),one),B=mul(hull(lo,hi),sn);
 const passed=b.passed&&A[0]>-.07&&A[1]<.04&&B[0]>0&&B[1]<.477&&first.trace[1]<0&&last.trace[0]>0&&whole.chord_change[0]>2e-6;
 if(!passed)throw Error('branch/marked endpoint certificate');
 const hard=z.disc>.2223&&z.jmin>.2128&&z.curv<1.975&&z.motion<.07251;
 const rot=pt(.07251);
 const eps=add(rat(9,1000),add(mul(rot,rat(98,1000)),div(sq(rot),mul(pt(2),sub(one,rot)))));
 const ratio=rat(1033,1000),reach=rat(405,1000),d0=div(mul(pt(2),reach),sub(one,mul(eps,div(pi,pt(2)))));
 const arc= sub(ratio,div(mul(power(ratio,3),sq(div(d0,pt(2)))),pt(6)));
 const pathRate=div(ratio,sub(one,mul(eps,ratio))),acceler=sqrt(add(one,sq(rat(1975,1000))));
 if(!hard||eps[1]>=.0191||arc[0]<=1||mul(reach,mul(acceler,sq(pathRate)))[1]>=1)
   throw Error('normal tube');
 
 return {n,angle:a,mu_interval:[lo[0],hi[1]],first,last,whole,globalA:b.slope,global_edges:b.root_edge_signs,geometry:z,projection:eps[1],nearest_point_ratio:mul(reach,mul(acceler,sq(pathRate)))[1],reach_lower_exact:"81/200"};
}
module.exports={prepare,shoot,run,certificate};
if(require.main===module)console.log(JSON.stringify(certificate(Number(process.argv[2]||2048))));

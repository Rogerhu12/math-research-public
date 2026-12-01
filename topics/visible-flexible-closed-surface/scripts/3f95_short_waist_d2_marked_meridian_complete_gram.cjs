'use strict';

// The raw physical Fourier series and the pulled-back metric are evaluated
// in the same old material chart. The frozen squared parallel radius at
// q+delta is expanded at q, with its true full-interval second derivative.
const R=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const Size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const {up,down,c,constant,add,neg,sub,mul,div,scale,abs,sum,um,ua,sqrtUp,sqrtLo,norm,hull,
  one,zero,trig,normalized,normalizedQ,basisBox}=Size.interval;
const intervalDiv=(a,b)=>{if(b[0]<=0)throw Error('positive divisor');return mul(a,[down(1/b[1]),up(1/b[0])]);};
const sq=a=>{let q=mul(a,a);return [a[0]<=0&&a[1]>=0?0:q[0],q[1]];};
const pow=(a,k)=>Array.from({length:k}).reduce(v=>mul(v,a),one);
function midpoint(a){return (a[0]+a[1])*.5;}
function enlarge(a,r){return add(a,[-r,r]);}
const mag=(v)=>Math.max(...v.map(abs));
const comb=(a,b,t)=>add(a,mul(sub(b,a),t));
function casteljau(a,t){let v=a;while(v.length>1)v=v.slice(1).map((b,i)=>comb(v[i],b,t));return v[0];}
function grid(n){const nodes=trig(n),m=n/2+1,cs=[],sn=[];let err=0;
 for(let k=0;k<=40;k++){cs[k]=new Float64Array(m);sn[k]=new Float64Array(m);
  for(let a=0;a<m;a++){const z=nodes[(k*a)%n];cs[k][a]=midpoint(z[0]);sn[k][a]=midpoint(z[1]);
    err=Math.max(err,up(z[0][1]-z[0][0]),up(z[1][1]-z[1][0]));}}
 return {n,m,cs,sn,err};
}
function spectrum(co,odd,order,T){
 const {m,cs,sn,err}=T,out=new Float64Array(m),tab=(Number(odd)+order)%2?sn:cs;
 const nodeError=T.spread?new Float64Array(m):null;
 let round=0,amplitude=0;
 for(let k=0;k<co.length;k++){let v=scale(k**order,co[k]);
  if((odd&&order===2)||(!odd&&order>0))v=neg(v);
  const center=midpoint(v);
  round=ua(round,up(Math.max(center-v[0],v[1]-center)));amplitude=ua(amplitude,abs(v));
  const wk=tab[k];for(let i=0;i<m;i++)out[i]+=center*wk[i];
  if(nodeError){const vk=((Number(odd)+order)%2?T.spread.sn:T.spread.cs)[k];
   for(let i=0;i<m;i++)nodeError[i]+=Math.abs(center)*vk[i];}}
 // At most 41 products and accumulations. The trigonometric node boxes
 // already contain the true node. The additive tiny term covers underflow.
 round=ua(ua(round,um(amplitude,ua(err,2**-44))),1e-300);
 return Array.from(out,(x,i)=>{const delta=nodeError?ua(round,ua(um(nodeError[i],1+2**-44),1e-300)):round;
   return [down(x-delta),up(x+delta)];});
}
function physicalControls(l,r,span){
 return l.map((axis,a)=>axis[0].map((_,k)=>{
   const p=axis.map(x=>x[k]),b=r[a].map(x=>x[k]),w=div(span,5),w2=div(sq(span),20);
   let z=[p[0],add(p[0],mul(w,p[1])),sum(p[0],scale(2,mul(w,p[1])),mul(w2,p[2])),
    sum(b[0],scale(-2,mul(w,b[1])),mul(w2,b[2])),sub(b[0],mul(w,b[1])),b[0]],ds=[z];
   for(let j=5;j>=3;j--){z=z.slice(1).map((s,i)=>intervalDiv(scale(j,sub(s,z[i])),span));ds.push(z);}
   return ds;
 }));
}
function nativePolynomial(controls,h,lo,t0,t1){
 const theta=intervalDiv(sub(c((t0+t1)*.5),c(lo)),h),rad=up(Math.max((t0+t1)*.5-t0,t1-(t0+t1)*.5));
 return controls.map(ax=>ax.map(a=>[0,1,2].map(i=>enlarge(casteljau(a[i],theta),um(rad,mag(a[i+1]))))));
}
function evaluateNative(polynomial,T){
 return polynomial.map((p,j)=>[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([d,u])=>spectrum(p.map(x=>x[d]),j===1,u,T)));
}
function native(controls,h,lo,t0,t1,T){return evaluateNative(nativePolynomial(controls,h,lo,t0,t1),T);}
function graph(j,t){
 const flat=j===4,v=j===3?sub(one,t):t,sgn=j===3?-1:1,d=constant(.045),e=constant(j===3?.55:.54);
 function ff(early){
   if(!early)return [add(sub(sq(v),mul(d,v)),div(scale(2,sq(d)),7)),sub(scale(2,v),d),c(2)];
   const x=intervalDiv(v,d);
   return [mul(mul(sq(d),pow(x,5)),add(sub(one,x),div(scale(2,sq(x)),7))),
     mul(mul(d,pow(x,4)),add(sub(c(5),scale(6,x)),scale(2,sq(x)))),
     mul(pow(x,3),add(sub(c(20),scale(30,x)),scale(12,sq(x))))];
 }
 function ww(){if(flat)return [one,zero,zero];if(v[0]>=e[1])return [zero,zero,zero];
   const a=intervalDiv(v,e),z=[Math.max(0,a[0]),Math.min(1,a[1])],y=sub(one,z);
   const out=[sub(one,mul(pow(z,3),add(c(10),mul(z,add(c(-15),scale(6,z)))))),
       intervalDiv(scale(-30,mul(sq(z),sq(y))),e),intervalDiv(scale(-60,mul(mul(z,y),sub(one,scale(2,z)))),sq(e))];
   if(v[1]>=e[0])return out.map(a=>hull(a,zero));return out;
 }
 const fo=flat?[zero,zero,zero]:v[1]<d[0]?ff(true):v[0]>d[1]?ff(false):ff(true).map((z,i)=>hull(z,ff(false)[i]));
 const w=ww();return {F:fo[0],Ft:scale(sgn,fo[1]),Ftt:fo[2],w:w[0],wt:scale(sgn,w[1]),wtt:w[2]};
}
function height(A,g,i,second) {
 const [x,y,z]=A.map(ax=>ax.map(a=>a[i])),rr=constant(-.012),zz=constant(1.25);
 const row=second?6:3,r=Array(row);r[0]=sum(constant(-1.196),mul(zz,g.F),
        mul(rr,sub(add(sq(x[0]),sq(y[0])),sq(constant(1.05)))));
 const dot=(i,j)=>add(mul(x[i],x[j]),mul(y[i],y[j]));
 r[1]=add(mul(zz,g.Ft),scale(2,mul(rr,dot(0,1))));r[2]=scale(2,mul(rr,dot(0,2)));
 if(second){r[3]=add(mul(zz,g.Ftt),scale(2,mul(rr,add(dot(0,3),dot(1,1)))));
 r[4]=scale(2,mul(rr,add(dot(0,4),dot(1,2))));r[5]=scale(2,mul(rr,add(dot(0,5),dot(2,2))));}
 const dz=r.map((e,i)=>sub(e,z[i])),a=r.map((_,k)=>add(z[k],mul(g.w,dz[k])));
 a[1]=add(a[1],mul(g.wt,dz[0]));
 if(second){a[3]=sum(a[3],scale(2,mul(g.wt,dz[1])),mul(g.wtt,dz[0]));a[4]=add(a[4],mul(g.wt,dz[2]));}
 return [x,y,a];
}
function basis(v){
 const x=midpoint(v),a=Math.abs(x),b=sub(c(2),c(a)),sg=Math.sign(x);
 const d=a<=1?add(scale(-2,c(x)),scale(1.5,mul(c(x),c(a)))):a<=2?scale(-sg,div(sq(b),2)):zero;
 const dd=a<=1?add(c(-2),scale(3,c(a))):a<=2?b:zero;
 const h=up(Math.max(x-v[0],v[1]-x));return [basisBox(v),enlarge(d,um(2,h)),enlarge(dd,um(3,h))];
}
function groupCoefficients(group,ref,registration){
 const {R,M,c:co}=group,Q=group.normalizationRange??ref.Q,x=normalizedQ({...ref,Q}),stride=registration?2*M+1:3*M+2,
   count=registration?2:3,out=Array.from({length:count},()=>Array.from({length:3},()=>Array(M+1).fill(zero)));
 const free=group.inner_equator_free===true, rows=free?R-1:R-3;
 if((free&&registration)||co.length!==rows*stride)throw Error('unknown physical or material B-spline layout');
 for(let i=0;i<rows;i++){
   const center=free?i:i+2,rx=scale(R,x),arg=sub(rx,c(center));
   if(arg[0]>2||arg[1]<-2)continue;
   const bw=basis(arg),rs=intervalDiv(c(R),Q);
   const reflectedArg=add(rx,c(center));
   const reflected=free&&i>0&&reflectedArg[0]<2?basis(reflectedArg):null;
   const project=bs=>[bs[0],mul(rs,bs[1]),mul(sq(rs),bs[2])];
   const base=project(bw),empty=[zero,zero,zero];
   const even=free&&i===0?empty:reflected?project(bw.map((b,d)=>sub(b,reflected[d]))):base;
   const odd=reflected?project(bw.map((b,d)=>add(b,reflected[d]))):base;
   let m=i*stride;
   for(let j=0;j<count;j++)for(let k=j===1?1:0;k<=M;k++){let a=c(co[m++]);
     if(registration&&j===0)a=mul(intervalDiv(Q,c(group.length)),a);
     for(let d=0;d<3;d++)out[j][d][k]=add(out[j][d][k],mul(a,(k%2?odd:even)[d]));}
 }
 return out;
}
function groupPolynomials(groups,ref,registration){
 const all=groups.map(g=>groupCoefficients(g,ref,registration)),max=Math.max(...groups.map(g=>g.M));
 return all[0].map((ax,j)=>[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([d,o])=>
   Array.from({length:max+1},(_,i)=>all.reduce((a,g)=>add(a,g[j][d][i]||zero),zero))));
}
function evaluateGroups(polynomials,T){
 return polynomials.map((row,j)=>row.map((p,idx)=>spectrum(p,j===1,[0,0,1,0,1,2][idx],T)));
}
function groupsSpectra(groups,ref,T,registration){return evaluateGroups(groupPolynomials(groups,ref,registration),T);}

const Vdot=(a,b)=>a.reduce((u,z,j)=>add(u,mul(z,b[j])),zero);
function schur(a,b,d){
 const tr=add(a,d),diff=sub(a,d),root=sqrtUp(ua(um(abs(diff),abs(diff)),um(4,um(abs(b),abs(b)))));
 return up(.5*ua(abs(tr),root));
}
function create(field,physical,chart,angles,steps,correlated=false,pointwise=false){
 const ch=normalized(field),ref=R.table(ch[2].knots.at(-1),steps,correlated,pointwise),
   gqq=Math.max(...ref.cells.map(rows=>rows.reduce((v,z)=>Math.max(v,abs(R.asNumber(z.gqq))),0))),
   T=grid(angles);const spans=ch.map(z=>z.rows.slice(1).map((r,i)=>{
       const a=z.knots[i],b=z.knots[i+1],h=sub(c(b),c(a));return {a,b,h,p:physicalControls(z.rows[i],r,h)};
   }));return {ch,ref,gqq,T,spans,physical,chart,steps};
}

function rawRows(o,j,i,t0,t1,derivative){
 const T=o.T,span=o.spans[j-3][i],z=R.lookup(o.ref,j,t0,t1),f=intervalDiv(z.gt,z.w),
   P=native(span.p,span.h,span.a,t0,t1,T),g=graph(j,[t0,t1]),
   A=groupsSpectra(o.physical,z,T,false),M=groupsSpectra([o.chart],z,T,true),out=[];
 for(let k=0;k<T.m;k++){
   const x=height(P,g,k,derivative),vp=x.map(a=>intervalDiv(a[1],z.w)),
    V=vp.map((v,p)=>add(v,A[p][1][k])),U=x.map((a,p)=>add(a[2],A[p][2][k])),
    dz=M[0][0][k],a=add(one,M[0][1][k]),b=M[0][2][k],c0=M[1][1][k],d=add(one,M[1][2][k]),
    G=add(z.g,mul(f,dz));
   if(!derivative){out.push([Vdot(V,V),Vdot(V,U),Vdot(U,U),
       add(sq(a),mul(G,sq(c0))),add(mul(a,b),mul(G,mul(c0,d))),add(sq(b),mul(G,sq(d))),z.g]);continue;}
   const w2=sq(z.w),Vq=x.map((v,p)=>add(intervalDiv(sub(v[3],mul(z.wt,vp[p])),w2),A[p][3][k])),
         Uq=x.map((v,p)=>add(intervalDiv(v[4],z.w),A[p][4][k])),Gq=add(mul(f,a),mul(z.gqq,dz)),
         aq=M[0][3][k],bq=M[0][4][k],cq=M[1][3][k],dq=M[1][4][k];
   out.push([scale(2,Vdot(V,Vq)),add(Vdot(Vq,U),Vdot(V,Uq)),scale(2,Vdot(U,Uq)),
      sum(scale(2,mul(a,aq)),mul(Gq,sq(c0)),scale(2,mul(G,mul(c0,cq)))),
      sum(mul(aq,b),mul(a,bq),mul(Gq,mul(c0,d)),mul(G,add(mul(cq,d),mul(c0,dq)))),
      sum(scale(2,mul(b,bq)),mul(Gq,sq(d)),scale(2,mul(G,mul(d,dq)))),f]);
 }
 return {out,z};
}
function mvt(o,j,i,t0,t1,goal){
 const mid=(t0+t1)*.5,center=rawRows(o,j,i,mid,mid,false),
      whole=rawRows(o,j,i,t0,t1,true),z=whole.z,T=o.T,
      rad=um(z.w[1],up(Math.max(mid-t0,t1-mid))),f=[sqrtLo(z.g[0]),sqrtUp(z.g[1])],
      norming=sub(one,div(sq(intervalDiv(scale(160,constant(Math.PI)),c(T.n))),2))[0];
 const eps=c(goal);if(norming<=0)throw Error('insufficient angular nodes');
 const errors=mat=>[sub(mat[0],mat[3]),sub(mat[1],mat[4]),sub(mat[2],mat[5])];
 let max=0;
 for(let k=0;k<T.m;k++){
   const m=center.out[k],d=whole.out[k],em=errors(m),ed=errors(d),x=[zero,zero,zero];
   for(const sign of [-1,1]){
     for(let row=0;row<3;row++){
       const base=row===0?one:row===1?zero:m[6],bder=row===2?d[6]:zero;
       const a=sub(scale(sign,em[row]),mul(eps,sub(m[3+row],base)));
       const da=sub(scale(sign,ed[row]),mul(eps,sub(d[3+row],bder)));
       const v=enlarge(a,um(rad,abs(da)));
       x[row]=row===0?v:intervalDiv(v,row===1?f:z.g);
     }
     max=Math.max(max,schur(...x));
   }
 }
 const mc=groupCoefficients(o.chart,z,true);
 const magS=a=>a.reduce((s,z)=>ua(s,abs(z)),0),dq=magS(mc[0][0]),
       uq=magS(mc[1][1]),uu=mc[1][0].reduce((s,v,k)=>ua(s,um(k,abs(v))),1);
 const remainder=um(.5,um(o.gqq,um(um(dq,dq),ua(um(uq,uq),up(um(uu,uu)/z.g[0])))));
 return {score:ua(up(max/norming),um(ua(1,goal),remainder)),max,norming,remainder};
}


function markAllowance(o,eps){
 const records=o.ref.cells.flat(),fmin=sqrtLo(Math.min(...records.map(x=>R.asNumber(x.g)[0]))),
  fmax=sqrtUp(Math.max(...records.map(x=>R.asNumber(x.g)[1]))),
  slope=records.reduce((mx,x)=>Math.max(mx,up(abs(R.asNumber(x.gt))/down(2*sqrtLo(R.asNumber(x.g)[0])*R.asNumber(x.w)[0]))),0);
 const raw=o.chart.c,M=o.chart.M,width=2*M+1;
 let shift=0;
 for(let i=0;i<o.chart.R-3;i++){let r=0;for(let k=0;k<=M;k++)r=ua(r,Math.abs(raw[i*width+k]));
    shift=Math.max(shift,r);}
 const Q=R.asNumber(o.ref.Q);shift=um(shift,up(Q[1]/o.chart.length));
 const d=require('./3f95_short_waist_d2_whole_meridian_mark.cjs').mark(o.chart.R,M,raw,o.chart.length);
 const nr=d.numerators.map(x=>up(up(Number(BigInt(x)))/Number(BigInt(d.denominator))));
 const dx=um(nr[0],up(Math.max(1,Q[1]/fmin))),du=um(nr[1],up(Math.max(1,fmax/Q[0]))),
      lower=down(down(1-norm([dx,du]))*down(1-up(um(slope,shift)/fmin)));
 if(lower<=0)throw Error('chart comparison incomplete');
 // All four disjoint marker supports use the same R395 radial radius and
 // amplitude bound. A direct mark is on the physical side and another,
 // pulled with the material diffeomorphism, is in the prescribed metric.
 const grad=up((2e-7/.003)*(4/3+6*5**5/6**6)*(1+2**-46));
 const phys=up(grad/lower),extra=ua(um(2,um(sqrtUp(ua(1,eps)),phys)),ua(um(phys,phys),um(grad,grad)));
 return {extra,minimum_singular:lower,fmin,fmax,slope,shift,grad};
}
function level(o,rows,goal){
 let failed=[],worst=0,paid=0,largestPaid=0;
 for(const [j,i,l,r] of rows){
    const v=mvt(o,j,i,l,r,goal).score;
    if(!Number.isFinite(v))throw Error('nonfinite Gram bound');
    worst=Math.max(worst,v);
    if(v<=goal){paid++;largestPaid=Math.max(largestPaid,v);}
    else {const mid=(l+r)*.5;if(!(l<mid&&mid<r))throw Error('empty subdivision');
       failed.push([j,i,l,mid],[j,i,mid,r]);}
 }
 return {failed,worst,paid,largestPaid};
}



function pointWitness(o,step,t=.2187667887667888,keepPosition=false){
 const n=16384,k=step% n,circle=trig(n),m=1,cs=[],sn=[];let err=0;
 for(let a=0;a<=40;a++){const tab=circle[(a*k)%n];cs.push([midpoint(tab[0])]);sn.push([midpoint(tab[1])]);
   err=Math.max(err,up(tab[0][1]-tab[0][0]),up(tab[1][1]-tab[1][0]));}
 o={...o,T:{m,n,cs,sn,err},physical:keepPosition?o.physical:o.physical.map(g=>({...g,c:g.c.map(()=>0)}))};
 const i=o.spans[2].findIndex(p=>p.a<=t&&p.b>=t),a=rawRows(o,5,i,t,t,false),z=a.z,
   [I0,I1,I2,T0,T1,T2]=a.out[0],dat=groupsSpectra([o.chart],z,o.T,true),d=dat[0][0][0],
   uq=dat[1][1][0],uu=add(one,dat[1][2][0]),qshift=add(z.q,d),seam=R.lookup(o.ref,5,0,0).q;
 if(qshift[0]<=seam[1])throw Error('target material point may meet a mark');
 const er=um(.5,um(o.gqq,um(abs(d),abs(d))));let best=0,at;
 for(let j=0;j<=2048;j++){
   const x=c(1),y=c((j-1024)/512),X=sq(x),Y=sq(y),XY=scale(2,mul(x,y));
   const f=(e,b,g)=>sum(mul(X,e),mul(XY,b),mul(Y,g));
   const den=enlarge(f(T0,T1,T2),um(er,abs(sq(add(mul(uq,x),mul(uu,y)))))),
       rel=intervalDiv(sub(f(I0,I1,I2),den),den),low=Math.max(0,rel[0],-rel[1]);
   if(low>best){best=low;at=[x[0],y[0]];}
 }
 return {chart:5,t,angular_n:n,k,source_angle:'2*pi*k/n',phase:0,ray:at,lower:best,
   material_q:qshift,flat_seam:seam};
}

function units(x){
 if(x===0)return 0n;
 const buf=new DataView(new ArrayBuffer(8));buf.setFloat64(0,x);
 const bits=buf.getBigUint64(0),ex=Number((bits>>52n)&2047n)-1023-52+112,
       mant=(bits&((1n<<52n)-1n))+(1n<<52n);
 if(!Number.isFinite(x)||x<0||(ex<0&&(mant% (1n<<BigInt(-ex)))!==0n))throw Error('radial partition exceeds 112 fraction bits');
 return ex>=0?mant<<BigInt(ex):mant>>BigInt(-ex);
}
function proof(field,physical,chart,options){
 const {angles,steps,goal,levels}=options,o=create(field,physical,chart,angles,steps),
    allowance=markAllowance(o,goal);
 let rows=o.spans.flatMap((a,j)=>a.map((p,i)=>[j+3,i,p.a,p.b])),mass=0n,high=0;
 const width=row=>units(row[3])-units(row[2]),total=rows.reduce((s,r)=>s+width(r),0n),history=[];
 for(let lev=0;lev<levels&&rows.length;lev++){
  const out=level(o,rows,goal),left=out.failed.reduce((v,r)=>v+width(r),0n),
     old=rows.reduce((v,r)=>v+width(r),0n);
  if(old+mass!==total||left>old)throw Error('incomplete radial partition');
  mass+=old-left;high=Math.max(high,out.largestPaid);
  const h={level:lev,tested:rows.length,paid:out.paid,remaining:out.failed.length/2,worst_score:out.worst,largest_paid_score:high,
    paid_mass_2m112:String(mass),unpaid_mass_2m112:String(left)};
  if(options.report)options.report(h);history.push(h);rows=out.failed;
 }
 return {angles,steps,goal,history,allowance,total_mass_2m112:String(total),complete:!rows.length,
   full_upper:rows.length?null:Math.max(up(.000000598751),ua(goal,allowance.extra)),remaining_rows:rows};
}
module.exports={create,mvt,markAllowance,proof,pointWitness,geometry:{physicalControls,native,nativePolynomial,evaluateNative,groupPolynomials,evaluateGroups,graph,height,groupsSpectra,groupCoefficients,rawRows,intervalDiv,sq,Vdot}};
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),
    native=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs');
 const [dir,bandDir,markFile,firstFile,lastFile,summary]=process.argv.slice(2);
 if(!summary)throw Error('usage: node gram.cjs native-dir band-dir chart.json first.json second.json summary.json');
 const rd=p=>JSON.parse(fs.readFileSync(p,'utf8')),sha=b=>crypto.createHash('sha256').update(b).digest('hex'),
   ctrl=c=>{const b=Buffer.alloc(c.length*8);c.forEach((v,i)=>b.writeDoubleLE(v,8*i));return sha(b);};
 const parent='221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91',
    band='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
    expected=['30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77',
      '2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990','e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5'];
 const field=native.readField(dir,parent),mh=rd(path.join(dir,'identity.json')),bh=rd(path.join(bandDir,'identity.json')),
    raw=fs.readFileSync(path.join(bandDir,'pva.f64le')),list=[markFile,firstFile,lastFile].map(rd),[chart,a,b]=list;
 const cut=Buffer.alloc(41*9*8);field.charts[2].rows.at(-1).flat(2).forEach((x,i)=>cut.writeDoubleLE(x,i*8));
 if(raw.length!==640584||sha(raw)!==band||!raw.subarray(-cut.length).equals(cut)||bh.sha256!==band||
   bh.knots[216]!==field.charts[2].knots.at(-1)||mh.root_prefix!==band||
   ['25 sqrt(2)/4','625/8','-400/391'].some((s,i)=>s!==mh.seam_factors[i])||
   field.charts.some((ch,i)=>ch.j!==3+i||ch.knots.length!==(i===1?49:65))||
   list.some((s,i)=>s.parent!==parent||s.controls!==expected[i]||ctrl(s.coefficients)!==expected[i])||
   chart.radial!==13||chart.angular!==6||chart.chart_length!==2.282881076306275||
   a.radial_spans!==14||a.angular_order!==7||b.radial_spans!==22||b.angular_order!==10||
   a.material!==expected[0]||b.material!==expected[0]||b.previous!==expected[1])throw Error('incorrect actual marked Cartesian family');
 const p=proof(field,[a,b].map(t=>({c:t.coefficients,R:t.radial_spans,M:t.angular_order})),
   {c:chart.coefficients,R:13,M:6,length:chart.chart_length},{angles:3072,steps:8192,goal:.0899,levels:8,
   report:r=>console.log(JSON.stringify(r))});
 const sciences=['3f95_short_waist_d2_complete_meridian_reference.cjs','3f95_short_waist_r433_opening_volterra.cjs',
   '3f95_short_waist_d2_marked_meridian_size_and_material.cjs','3f95_short_waist_d2_whole_meridian_mark.cjs'];
 const old=create(field,[a,b].map(t=>({c:t.coefficients,R:t.radial_spans,M:t.angular_order})),
   {c:chart.coefficients,R:13,M:6,length:chart.chart_length},3072,16384);
 const witness=pointWitness(old,4513);
 const transcript={...p,common_start_point:witness,strict_from_common_start:p.complete&&p.full_upper<witness.lower,source:sha(fs.readFileSync(__filename)),modules:sciences.map(n=>[n,sha(fs.readFileSync(path.join(__dirname,n)))]),
    parent,band,chart:expected[0],physical:expected.slice(1)};
 fs.writeFileSync(summary,JSON.stringify(transcript)+'\n');
 const {remaining_rows,...small}=transcript;console.log(JSON.stringify(small));
 if(!p.complete)process.exitCode=1;
}

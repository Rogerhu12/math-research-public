'use strict';

// A radial cell carries the original unmarked R395 metric and the common
// meridian arclength. The projected frozen chart and all new physical
// groups use this same arclength. Every primitive below has denominator 2^112.
const {scale:S,frac:F,add,sub,mul,div,sqrt,sqr,times,power,hull,parts}=
 require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const zero=F(0),one=F(1),d=F(9,200),p=power(F(28,25),4),ep=F(1,320000);
function binary(x){
 if(!(x>=0&&x<=1))throw Error('native parameter outside unit interval');
 if(x===0)return zero;
 const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,x);
 const u=b.getBigUint64(0),be=Number((u>>52n)&2047n),m=(u&((1n<<52n)-1n))+(be?1n<<52n:0n);
 return F(m,1n<<BigInt((be?1075-be:1074)));
}
function trim(a,b){return [a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];}
function polynomial(x,a){return a.reduceRight((v,c)=>add(c,mul(v,x)),zero);}
function vertical(v,early){
 if(!early)return [add(sub(sqr(v),mul(d,v)),mul(F(2,7),sqr(d))),sub(times(2,v),d),F(2)];
 const x=div(v,d);
 return [mul(sqr(d),mul(power(x,5),polynomial(x,[one,F(-1),F(2,7)]))),
         mul(d,mul(power(x,4),polynomial(x,[F(5),F(-6),F(2)]))),
         mul(power(x,3),polynomial(x,[F(20),F(-30),F(12)]))];
}
function radius(v,outer){
 const w=sqrt(sub(F(2),sqr(v))),y=mul(v,w),t=sub(one,sqr(v)),
   yp=div(times(2,t),w),ypp=sub(div(times(2,mul(v,t)),power(w,3)),div(times(4,v),w)),
   b=outer?hull(F(-3883029695,10000000000),F(-3883029692,10000000000)):F(1,5),
   a=outer?F(3,4):F(-3,4),r=add(add(outer?F(28,25):one,mul(a,y)),mul(b,power(y,6))),
   ry=add(a,times(6,mul(b,power(y,5)))),rv=mul(ry,yp),
   rvv=add(mul(ry,ypp),times(30,mul(mul(b,power(y,4)),sqr(yp))));
 return [r,rv,rvv];
}
function metric(j,x,early,P,average){
 if(j===4){
  const r=add(one,mul(F(3,25),x)),aa=mul(p,F(28,75)),bb=times(3,p),cc=mul(F(120,7),p);
  const k3=add(sub(times(10,aa),mul(F(2,5),bb)),mul(F(1,200),cc)),
    k4=sub(add(times(-15,aa),mul(F(7,10),bb)),mul(F(1,100),cc)),
    k5=add(sub(times(6,aa),mul(F(3,10),bb)),mul(F(1,200),cc));
  const y=early?zero:times(10,sub(r,F(51,50)));
  const C=mul(power(y,3),polynomial(y,[k3,k4,k5])),
   Cr=times(10,mul(sqr(y),polynomial(y,[times(3,k3),times(4,k4),times(5,k5)]))),
   Crr=times(100,mul(y,polynomial(y,[times(6,k3),times(12,k4),times(20,k5)])));
  const w=mul(F(3,25),sqrt(add(one,mul(ep,sqr(Cr))))),
   g=add(sqr(r),mul(times(9,ep),sqr(C))),wg=mul(power(F(3,25),3),mul(ep,mul(Cr,Crr)));
  const wt=div(wg,w),gt=mul(F(6,25),add(r,mul(times(9,ep),mul(C,Cr)))),
      gtt=mul(times(2,sqr(F(3,25))),add(one,mul(times(9,ep),add(sqr(Cr),mul(C,Crr)))));
  return {w,wt,g,gt,gqq:div(sub(gtt,div(mul(gt,wt),w)),sqr(w))};
 }
 const outer=j===5,v=outer?x:sub(one,x),[r,rv,rw]=radius(v,outer),[f,fv,fw]=vertical(v,early);
 let e=add(sqr(rv),sqr(mul(F(5,4),fv))),g=sqr(r),er=add(mul(rv,rw),mul(F(25,16),mul(fv,fw))),gr=mul(r,rv),grr=add(sqr(rv),mul(r,rw));
 if(outer){
   let beta,alpha;
   if(early){const t=div(v,d),qa=polynomial(t,[one,F(-1),F(2,7)]),
          qb=polynomial(t,[F(5),F(-6),F(2)]),qc=polynomial(t,[F(20),F(-30),F(12)]);
     beta=div(mul(v,qa),qb);alpha=div(mul(qa,qc),sqr(qb));}
   else{beta=div(f,fv);alpha=div(mul(f,fw),sqr(fv));}
   const pv=mul(average,div(times(8,sub(mul(rv,alpha),mul(rw,beta))),r)),
       cp=mul(F(-5,4),p),B=mul(mul(cp,f),average),Bt=mul(mul(cp,fv),P),
       Btt=mul(cp,add(mul(fw,P),mul(fv,pv))),
       C=mul(div(p,F(3)),add(mul(r,P),times(8,mul(mul(rv,beta),average)))),
       Ct=times(3,mul(p,mul(rv,P))),Ctt=times(3,mul(p,add(mul(rw,P),mul(rv,pv))));
   e=add(e,mul(ep,add(times(10,sqr(Bt)),sqr(Ct))));
   er=add(er,mul(ep,add(times(10,mul(Bt,Btt)),mul(Ct,Ctt))));
   g=add(g,mul(ep,add(times(64,sqr(B)),times(9,sqr(C)))));
   gr=add(gr,mul(ep,add(times(64,mul(B,Bt)),times(9,mul(C,Ct)))));
   grr=add(grr,mul(ep,add(times(64,add(sqr(Bt),mul(B,Btt))),times(9,add(sqr(Ct),mul(C,Ctt))))));
 }
 const w=sqrt(e),wt=div(times(outer?1:-1,er),w),gt=times(outer?2:-2,gr);
 return {w,wt,g,gt,gqq:div(sub(times(2,grr),div(mul(gt,wt),w)),sqr(w))};
}
function table(end,steps=2048,correlated=false,pointwise=false){
 if(!(end>.5&&(end<=.56||end===1)&&Number.isSafeInteger(steps)&&steps>=64))throw Error('unsupported meridian domain or panel count');
 const result=[[],[],[]];let q=zero,P=one,B=one,fl=zero;
 for(const [j,l,r,first] of [[3,zero,sub(one,d),false],[3,sub(one,d),one,true],
     [4,zero,F(1,6),true],[4,F(1,6),one,false],[5,zero,d,true],...(end===1?[[5,d,binary(.5564285714285715),false],[5,binary(.5564285714285715),one,false]]:[[5,d,binary(end),false]])]){
   let a=l;
   for(let i=1;i<=steps;i++){
     const b=add(l,mul(F(i,steps),sub(r,l))),x=hull(a,b),h=sub(b,a);
     let PS=P,BS=B;
     const oldP=P,oldB=B;
     if(j===5){
       const ar=parts(x,first).A,fr=parts(b,first).F,lambda=div(fl,fr);
       if(h[0]<=0n||lambda[1]>=S)throw Error('uncertified Volterra panel');
       if(ar[0]<0n || (end===1 && l[0]>=binary(.5564285714285715)[0])){
         const abs=(z)=>z[1]>-z[0]?z[1]:-z[0],peak=abs(P)>abs(B)?abs(P):abs(B);
         const loss=mul(h,[0n,abs(ar)]);
         if(loss[1]>=S)throw Error('step too long for signed Volterra transport');
         const limit=div([0n,peak],sub(one,loss))[1],part=[0n,h[1]];
         PS=add(P,mul(part,mul(ar,[-limit,limit])));
         BS=hull(B,add(mul(lambda,B),mul(sub(one,lambda),PS)));
         PS=add(P,mul(part,mul(ar,BS)));
         const rightP=add(P,mul(h,mul(ar,BS)));
         B=add(mul(lambda,B),mul(sub(one,lambda),PS));
         P=rightP;fl=fr;
       }else{
       const provisional=div(P,sub(one,mul(h,ar))),
         upper=add(mul(lambda,B),mul(sub(one,lambda),provisional));
       const next=add(P,mul(h,mul(ar,hull(B,upper))));
       BS=hull(B,upper);PS=hull(P,next);
       B=add(mul(lambda,B),mul(sub(one,lambda),hull(P,next)));
       P=next;fl=fr;
       }
     }
     const m=metric(j,x,first,PS,BS);let increment=mul(h,m.w);
     if(correlated){
       const wa=metric(j,a,first,oldP,oldB).w,wb=metric(j,b,first,P,B).w;
       // The linear term in w' integrates to zero in the trapezoidal
       // error. The derivative oscillation gives h^2 * osc(w') / 8.
       const rr=div(mul(sqr(h),[0n,m.wt[1]-m.wt[0]]),F(8)),trap=mul(div(h,F(2)),add(wa,wb)),
          lo=trap[0]-rr[1],hi=trap[1]+rr[1];
       increment=[increment[0]>lo?increment[0]:lo,increment[1]<hi?increment[1]:hi];
       if(increment[0]>increment[1])throw Error('disjoint arclength enclosures');
     }
     const qn=add(q,increment);
     result[j-3].push({x,h,a,q,qn,...m,...(pointwise?{first,PS,BS}:{})});q=qn;a=b;
   }
 }
 return {cells:result,Q:q,correlated,pointwise};
}
function asNumber(a){
 const b=new DataView(new ArrayBuffer(8));
 function outward(t,sgn){if(t===0n)return 0;let v=Number(t)/2**112;b.setFloat64(0,v);
    b.setBigUint64(0,b.getBigUint64(0)+(v<0?-1n:1n)*BigInt(sgn));return b.getFloat64(0);}
 return [outward(a[0],-1),outward(a[1],1)];
}
function lookup(tab,j,t0,t1) {
 const cells=tab.cells[j-3],l=binary(t0),r=binary(t1);
 if(t0>t1||!cells||cells[0].x[0]>l[1]||cells.at(-1).x[1]<r[0])throw Error('invalid reference query');
 function edge(q){let lo=0,hi=cells.length;while(lo<hi){const m=(lo+hi)>>1;
    if(cells[m].x[1]<q[0])lo=m+1;else hi=m;} return lo;}
 const a=edge(l);let f=cells[a];const base=f.q,end0=f.qn;let qn=end0,w=f.w,wt=f.wt,g=f.g,gt=f.gt,gqq=f.gqq,m=a;
 while(m+1<cells.length&&cells[m+1].x[0]<=r[1]){f=cells[++m];qn=f.qn;w=trim(w,f.w);wt=trim(wt,f.wt);g=trim(g,f.g);gt=trim(gt,f.gt);gqq=trim(gqq,f.gqq);}
 let qr=hull(base,qn);
 if(tab.correlated){
   const left=cells[a],right=cells[m],dl=sub(l,left.a),dr=sub(r,right.a);
   const low=add(left.q,mul([dl[0]>0n?dl[0]:0n,dl[1]>0n?dl[1]:0n],left.w))[0],
    high=add(right.q,mul([dr[0]>0n?dr[0]:0n,dr[1]>0n?dr[1]:0n],right.w))[1];
   qr=[low>qr[0]?low:qr[0],high<qr[1]?high:qr[1]];
   if(qr[0]>qr[1])throw Error('empty cumulative arclength interval');
 }
 if(tab.pointwise==='whole-cell'){
   let box=null;for(let i=a;i<=m;i++){
     const cell=cells[i],piece=[cell.x[0]>l[0]?cell.x[0]:l[0],cell.x[1]<r[1]?cell.x[1]:r[1]];
     if(piece[0]>piece[1])continue;
     const z=metric(j,piece,cell.first,cell.PS,cell.BS);
     box=box?Object.fromEntries(Object.keys(z).map(k=>[k,trim(box[k],z[k])])):z;
   }
   if(!box)throw Error('missing actual reference interval');
   ({w,wt,g,gt,gqq}=box);
 }else if(tab.pointwise&&t0===t1&&m===a){
   ({w,wt,g,gt,gqq}=metric(j,l,f.first,f.PS,f.BS));
 }
 return Object.fromEntries(Object.entries({q:qr,Q:tab.Q,w,wt,g,gt,gqq}).map(([k,v])=>[k,asNumber(v)]));
}
module.exports={table,lookup,asNumber};
if(require.main===module){const a=table(.5564285714285715,Number(process.argv[2]||2048));
 console.log(JSON.stringify({bits:112,cells:a.cells.map(c=>c.length),Q:asNumber(a.Q),end:lookup(a,5,.5564285714285715,.5564285714285715)}));}

'use strict';
const {certifyCurrentMetric,input}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');

function verifyCurvaturePolynomial(base,cfg,loBand=0,hiBand=64,maxDepth=18,radiusNumerator=87,radiusDenominator=100){
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g,{extrema,evaluate}=base.analytic,raw=k=>Q(cfg[k],1000);
 const rr=Q(radiusNumerator,radiusDenominator),maximum=Q(Math.max(Math.abs(cfg.h0),Math.abs(cfg.h1)),1000),T=sq(maximum);
 const bin=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]];
 const prod=(a,b)=>a.map((_,i)=>Array.from({length:i+1},(_,j)=>scale(mul(a[j],b[i-j]),bin[i][j])).reduce(add,zero)),
    plus=(a,b)=>a.map((z,i)=>add(z,b[i])),minus=(a,b)=>a.map((z,i)=>sub(z,b[i])),factor=(a,t)=>a.map(z=>mul(z,t)),
    quotient=(a,b)=>{let c=[];for(let i=0;i<a.length;i++){let q=a[i];for(let j=0;j<i;j++)q=sub(q,scale(mul(c[j],b[i-j]),bin[i][j]));c.push(div(q,b[0]));}return c;},
    cst=x=>[x,zero,zero,zero,zero],sinj=(w,k,offset=0,count=5)=>{
      const q=scale(w,k),s=trig(q,false),c=trig(q,true),v=[s,c,neg(s),neg(c)];return Array.from({length:count},(_,l)=>scale(v[(l+offset)%4],k**l));};
 const cacheW=new Map(),cacheT=new Map();
 function phys(t){
  if(cacheT.has(t))return cacheT.get(t);const hz=mul(maximum,root(I(t))),TT=mul(T,I(t)),z=extrema(hz),y=sq(z.omega);
  const o={t:TT,y,peak:z.peak};cacheT.set(t,o);return o;
 }
 function data(a,b){const key=a+' '+b;if(cacheW.has(key))return cacheW.get(key);
  const w=[a,b],s=sinj(w,1,0,6),s2=sinj(w,2,0,6),s3=sinj(w,3,0,6);
  const j=s.map((x,i)=>[i===0?raw('J'):zero,x,mul(raw('C'),s2[i]),mul(raw('C3'),s3[i])].reduce(add));
  const sh=sinj(w,.5),c=sinj(w,1,1),c2=sinj(w,2,1);
  const zp=factor(prod(sh,plus(cst(one),plus(factor(c,raw('D')),factor(c2,raw('D2'))))),raw('B'));
  let dj=j.slice(1,6),K=plus(prod(dj,dj),prod(zp,zp)),u=quotient(prod(dj,dj),K),a2=prod(j.slice(0,5),j.slice(0,5));
  const trim=x=>x.slice(0,3),jj=trim(j),d=trim(dj),kk=trim(K),u3=trim(u),aj=trim(a2);
  const cur=quotient(factor(minus(j.slice(2,5),factor(quotient(prod(d,K.slice(1,4)),kk),I(.5))),I(-1)),prod(jj,kk)),
     A=minus(prod(aj,cur),u3),au=prod(aj,u3),v=plus([div(one,rr),zero,zero],factor(cur,rr)),B=prod(v,v),z={a:aj,A,au,B,cur};
  if(cacheW.size>22000)cacheW.clear();cacheW.set(key,z);return z;
 }
 function form(z,t,y,ord){
  const a=z.a,A=z.A,au=z.au,B=z.B,q0=sub(mul(y,sub(a[0],t)),au[0]),n0=add(A[0],y);
  if(ord===0)return sub(mul(q0,B[0]),sq(n0));
  const q1=sub(mul(y,a[1]),au[1]),n1=A[1];
  if(ord===1)return sub(add(mul(q1,B[0]),mul(q0,B[1])),scale(mul(n0,n1),2));
  const q2=sub(mul(y,a[2]),au[2]);return sub(add(add(mul(q2,B[0]),scale(mul(q1,B[1]),2)),mul(q0,B[2])),scale(add(sq(n1),mul(n0,A[2])),2));
 }

 let visited=0,passed=0,critical=0,centered=0,failed=0,first=[],stack=[];
 for(let i=loBand;i<hiBand;i++)for(let j=0;j<8;j++)stack.push([scale(pi,2*i/64-1)[0],scale(pi,2*(i+1)/64-1)[1],j/8,(j+1)/8,0]);
 while(stack.length){
  const [l,r,c,d,depth]=stack.pop();visited++;
  const p=phys(c),q=phys(d),t=[p.t[0],q.t[1]],y=[p.y[0],q.y[1]],al=[q.peak[0],p.peak[1]],
      w=(l+r)/2,s=(c+d)/2,zz=data(l,r);
  if(mul(sq(rr),zz.cur[0])[1]<1 && add(one,mul(sq(rr),zz.cur[0]))[0]>0){
   if(form(zz,t,y,0)[0]>0){passed++;continue;}
   const dz=Math.max(Math.abs(l-al[1]),Math.abs(r-al[0]));
   if(dz<.62){
    const whole=data(Math.min(al[0],l),Math.max(al[1],r));
    if(form(whole,t,y,2)[0]>0){passed++;critical++;continue;}
   }
   const mid=phys(s),at=data(w,w),P0=form(at,mid.t,mid.y,0),derW=form(zz,t,y,1),
      a0=zz.a[0],A0=zz.A[0],B0=zz.B[0],alphaJ=evaluate(al).j,yprime=div(y,sub(sq(alphaJ),t)),
      derT=sub(mul(yprime,sub(mul(sub(a0,t),B0),scale(add(A0,y),2))),mul(y,B0)),
      test=add(add(P0,mul(derW,sub([l,r],I(w)))),mul(derT,sub(t,mid.t)));
   if(test[0]>0){passed++;centered++;continue;}
  }
  if(depth>=maxDepth){failed++;if(first.length<8)first.push([l,r,c,d]);continue;}
  if(r-l>(d-c)*1.5){stack.push([l,w,c,d,depth+1],[w,r,c,d,depth+1]);}else{stack.push([l,r,c,s,depth+1],[l,r,s,d,depth+1]);}
 }
 return{visited,passed,critical,centered,failed,first};
}

if(require.main===module){const b=certifyCurrentMetric(input,1024,128);if(!b.defined)throw Error('unproved frequency');
 const radius=Number(process.argv[2]||87),denominator=Number(process.argv[3]||100),rows=[];for(let j=0;j<8;j++)rows.push(verifyCurvaturePolynomial(b,input,j*8,j*8+8,19,radius,denominator));
 if(rows.some(x=>x.failed))throw Error('incomplete curvature window');console.log(JSON.stringify(rows,null,2));}
module.exports={verifyCurvaturePolynomial};

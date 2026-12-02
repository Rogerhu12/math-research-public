'use strict';
// Directed minimum-width separation from three actual material circles.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const I=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {profile,dyadic,fromDyadic,fieldCorrection}=require('./2f975-closure-bearing-size.cjs');
const {endpoints}=require('./3f95_strong_waist_closed_bearing_initial_support.cjs');
const {frac:F,scale:S,add,sub,mul,div,times,sqr,sqrt}=I,zero=F(0),one=F(1),end=F(116,125),join=F(9,200);
const max=(a,b)=>a>b?a:b,abs=a=>[0n,max(-a[0],a[1])],norm=v=>sqrt(v.map(sqr).reduce(add,zero));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const expected=['ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6','cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f'];
const extent=v=>v.reduce((s,x)=>add(s,abs(x)),zero),combine=(...terms)=>terms[0][1].map((_,i)=>terms.reduce((z,[w,v])=>add(z,mul(w,v[i])),zero));
const dz=Array.from({length:207},(_,f)=>f===0?one:zero);
function axialWidth(raw,C,level){
  const rows=raw.map(endpoints),edge=profile(end,true,false),[r,z]=edge[0],[rv,zv]=edge[1],[rvv,zvv]=edge[2];
  const T=rows[0][13],L=rows[1][13],A=combine([F(1,2),T[0][2]],[F(1,2),L[0][2]]),B=combine([div(one,times(2,z)),T[0][2]],[div(F(-1),times(2,z)),L[0][2]],[F(-1),dz]);
  const ar=div(rv,r),a1=times(2,ar),a2=times(2,add(sqr(ar),div(rvv,r))),b1=add(zv,mul(z,ar)),b2=add(zvv,add(times(2,mul(zv,ar)),mul(z,div(rvv,r))));
  let glue=0n;
  for(const [sg,tr] of [[1,T],[-1,L]]){
    const d=combine([one,tr[1][2]],[times(-sg,zv),dz],[times(-1,a1),A],[times(-sg,b1),B]);
    const a=combine([one,tr[2][2]],[times(-sg,zvv),dz],[times(-1,a2),A],[times(-sg,b2),B]);
    glue=max(glue,add(mul(mul(F(2,5),end),extent(d)),mul(mul(F(1,20),sqr(end)),extent(a)))[1]);
  }
  const H=profile(zero,true,true)[0][1],ratio=div(F(187,100),r);
  const shell=[0n,H[1]+mul(sqr(ratio),extent(A))[1]+mul(mul(H,ratio),extent(B))[1]+glue+F(3,1000000)[1]+fieldCorrection(C,level)[1]];
  rows[1][0][2][2]=combine([one,rows[0][0][2][2]],[F(800,391),rows[1][0][1][2]]);
  let wing=0n;const h=F(9,1625);
  for(const donor of rows)for(const node of donor.slice(0,14)){
    const e=extent(node[0][2]),d=extent(node[1][2]),a=extent(node[2][2]);
    wing=max(wing,add(e,add(mul(mul(F(2,5),h),d),mul(mul(F(1,20),sqr(h)),a)))[1]);
  }
  return {width:[0n,2n*max(wing,shell[1])],wing,shell:shell[1]};
}
function arc(outer,N){
  let L=zero;
  for(const early of [true,false]){
    const l=early?zero:join,h=early?join:outer?end:one,step=div(sub(h,l),F(N));
    for(let i=0;i<N;i++){
      const lo=add(l,times(i,step)),hi=add(l,times(i+1,step));
      L=add(L,mul(norm(profile([lo[0],hi[1]],outer,early)[1]),step));
    }
  }
  return L;
}
function roots32(){
  let c=zero;
  for(let j=0;j<3;j++)c=sqrt(div(add(one,c),F(2)));
  const s=sqrt(sub(one,sqr(c))),R=[[one,zero]];
  for(let k=1;k<32;k++){const [x,y]=R[k-1];R.push([sub(mul(c,x),mul(s,y)),add(mul(s,x),mul(c,y))]);}
  return R;
}
function donor(buf,station){
  return Array.from({length:3},(_,a)=>Array.from({length:207},(_,f)=>{
    let word=0n;for(let l=0;l<17;l++)word+=BigInt(l%2?-1:1)*dyadic(buf,((((station*17+l)*3)*3+a)*207+f));
    return fromDyadic(word);
  }));
}
function trig(row,k,R){
  return row.reduce((s,x,f)=>{const n=Math.ceil(f/2),j=(n*k)%32;return add(s,mul(x,f===0||f%2?R[j][0]:R[j][1]));},zero);
}
function timeControls(buf,level){
  const [spans,m,degree]=level,nr=spans-1,nf=2*m+1;
  if(buf.length!==8*(degree+1)*nr*nf*3)throw Error('field dimensions');
  return Array.from({length:nr+6},(_,i)=>Array.from({length:3},(_,a)=>Array.from({length:nf},(_,f)=>{
    if(i<3||i>=nr+3)return zero;let w=0n;
    for(let j=0;j<=degree;j++)w+=BigInt(j%2?-1:1)*dyadic(buf,((j*nr+(i-3))*nf+f)*3+a);
    return fromDyadic(w);
  })));
}
function deboor(q,values,spans){
  const step=F(1,spans),idx=Number(q[0]*BigInt(spans)/S);
  if(q[1]*BigInt(spans)>=(BigInt(idx)+1n)*S)throw Error('refine arclength enclosure at knot');
  const knots=i=>i<=5?zero:i>=5+spans?one:times(i-5,step),k=idx+5;
  const d=values.slice(idx,idx+6);
  for(let h=1;h<=5;h++)for(let j=5;j>=h;j--){
    const i=k-5+j,w=div(sub(q,knots(i)),sub(knots(i+6-h),knots(i)));
    d[j]=add(d[j-1],mul(w,sub(d[j],d[j-1])));
  }
  return d[5];
}
function endPoints(raw,C,level,N){
  const R=roots32(),outer=arc(true,N),inner=arc(false,N),q=div(outer,times(2,add(add(outer,inner),F(3,25))));
  const radial=profile(end,true,false)[0],[rc,zc]=radial,r=F(28,25),H=profile(zero,true,true)[0][1],ratio=div(r,rc);
  const equ=donor(raw[0],0),top=donor(raw[0],13),low=donor(raw[1],13),c=timeControls(C,level),out=[];
  for(let angle=0;angle<32;angle++){
    const E=equ.map(row=>trig(row,angle,R)),P=top.map(row=>trig(row,angle,R)),L=low.map(row=>trig(row,angle,R));out.push(E);
    const ca=c.map(v=>v.map(row=>trig(row,angle,R)));
    for(const sgn of [1,-1]){
      const phase=sgn===1?q:sub(one,q);const dest=[];
      for(let a=0;a<3;a++){
        const er=a<2?R[angle][a]:zero,ez=a===2?one:zero;
        const A=sub(div(add(P[a],L[a]),F(2)),mul(rc,er)),B=sub(div(sub(P[a],L[a]),times(2,zc)),ez);
        const basic=add(add(mul(r,er),times(sgn,mul(H,ez))),add(mul(sqr(ratio),A),times(sgn,mul(mul(H,ratio),B))));
        dest.push(add(basic,deboor(phase,ca.map(v=>v[a]),level[0])));
      }
      out.push(dest);
    }
  }
  return {out,q};
}
function allDirections(points,M){
  const million=1000000n,cloud=[];let err=0n;
  for(const p of points){
    const xyz=p.map(x=>Number((x[0]+x[1])*million/(2n*S)));
    if(xyz.some(x=>!Number.isSafeInteger(x)||Math.abs(x)>2000000)||xyz.reduce((s,x)=>s+x*x,0)>=4e12)throw Error('net radius');
    err=max(err,norm(p.map((v,k)=>sub(v,F(xyz[k],million))))[1]);cloud.push(xyz);
  }
  let best=null,den=0n;
  for(let axis=0;axis<3;axis++)for(let i=-M;i<=M;i++)for(let j=-M;j<=M;j++){
    // Omit antipodes by using just the three positively oriented cube faces.
    const u=[0,0,0];u[axis]=M;u[(axis+1)%3]=i;u[(axis+2)%3]=j;
    let lo=Infinity,hi=-Infinity;
    for(const x of cloud){const d=x[0]*u[0]+x[1]*u[1]+x[2]*u[2];lo=Math.min(lo,d);hi=Math.max(hi,d);}
    if(!Number.isSafeInteger(hi-lo))throw Error('unsafe integer projection');
    const width=BigInt(hi-lo),num=width*width,D=BigInt(M*M+i*i+j*j);
    if(best===null||num*den<best*D){best=num;den=D;}
  }
  const net=div(sqrt(F(best,den)),F(million));
  const lower=sub(sub(net,F(4,M)),[2n*err,2n*err]);
  return {lower,net,err};
}
function main(dir,file,hash,level,N=1024,M=48){
  if(!Number.isSafeInteger(M)||M<3||M>400||!Number.isSafeInteger(N)||N<32)throw Error('grid');
  const raw=[-1,1].map((sign,i)=>{const b=fs.readFileSync(path.join(dir,'trace-'+sign+'.bin'));if(sha(b)!==expected[i])throw Error('trace SHA');return b;});
  const c=fs.readFileSync(file);if(sha(c)!==hash)throw Error('field SHA');
  const init=axialWidth(raw,c,level),terminal=endPoints(raw,c,level,N),width=allDirections(terminal.out,M),delta=div(sub(width.lower,init.width),F(2));
  const scaled=(x,upper=false)=>String((x*10n**12n+(upper?S-1n:0n))/S);
  return {field:hash,level,arcPanels:N,directionM:M,rings:3,points:terminal.out.length,arcFraction:terminal.q.map((x,i)=>scaled(x,Boolean(i))),initialWidthUpper:scaled(init.width[1],true),terminalNetMin:scaled(width.net[0]),maxPointError:scaled(width.err,true),terminalWidthLower:scaled(width.lower[0]),deltaELower:scaled(delta[0]),units:'1e-12'};
}
if(require.main===module){const [d,f,h,r,a,t,N=1024,M=48]=process.argv.slice(2);console.log(JSON.stringify(main(d,f,h,[r,a,t].map(Number),Number(N),Number(M))));}

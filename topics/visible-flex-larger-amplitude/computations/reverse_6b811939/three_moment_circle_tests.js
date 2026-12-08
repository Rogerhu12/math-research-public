'use strict';

// rows: [q, l_angular, m_waist_to_pole, n_meridional, ...] in increasing
// q, with the endpoint at 2*pi omitted. D2 gives period pi for all II rows.
function rimTests(rows, shiftStride=1) {
  const Q=rows.length, P=Q/2, dq=2*Math.PI/Q;
  const l=rows.map(v=>v[1]), m=rows.map(v=>v[2]);
  const A=rows.map(v=>(v[3]-v[1])/2);
  const at=(a,j)=>a[(j%P+P)%P];
  function interp(a,j,t) {
    const y=at(a,j),ym=at(a,j-1),yp=at(a,j+1),ypp=at(a,j+2);
    return y+t*((yp-ym)/2+t*(ym-2.5*y+2*yp-ypp/2+t*((ypp-ym)/2+1.5*(y-yp))));
  }
  const F=new Float64Array(P+1);
  for(let j=0;j<P;j++) F[j+1]=F[j]+dq*(13*(at(m,j)+at(m,j+1))-at(m,j-1)-at(m,j+2))/24;
  const closure=F[P];
  for(let j=0;j<=P;j++) F[j]-=closure*j/P;
  let worst=Infinity,worstShift=0,worstQ=0,worstDiff=0,badOrder=0,badSpin=0,minimumSpin=Infinity,zmin=Infinity,count=0;
  const windingRuns=[];
  for(let k=1;k<=P/2;k+=shiftStride) {
    const W=j=>at(F,j+k)-at(F,j);
    let j0=0,w0=-Infinity;
    for(let j=0;j<P;j++) {const w=W(j);if(w>w0){w0=w;j0=j;}}
    const wm=W(j0-1),wp=W(j0+1);
    let t=.5*(wm-wp)/(wm-2*w0+wp);
    if(!Number.isFinite(t))t=0;
    if(t<0){j0--;t++;}
    const diff=interp(l,j0+k,t)-interp(l,j0,t), score=diff/Math.sin(k*dq);
    if(score<worst){worst=score;worstShift=k*dq;worstQ=(j0+t)*dq;worstDiff=diff;}
    if(score<0)badOrder++;
    let hmin=Infinity,w=0,px=A[k]-A[0],py=m[k]-m[0];
    for(let i=1;i<=P;i++) {const ix=i%P,j=(ix+k)%P,x=A[j]-A[ix],y=m[j]-m[ix];
      hmin=Math.min(hmin,Math.hypot(x,y));w+=Math.atan2(px*y-py*x,px*x+py*y);px=x;py=y;}
    const iw=Math.round(w/Math.PI);
    minimumSpin=Math.min(minimumSpin,iw);zmin=Math.min(zmin,hmin);if(iw<2)badSpin++;
    if(!windingRuns.length||windingRuns.at(-1).wind!==iw)windingRuns.push({wind:iw,first:k*dq,last:k*dq});
    else windingRuns.at(-1).last=k*dq;
    count++;
  }
  return {Q,shiftStride,count,primitiveClosure:closure,worst,worstShift,worstQ,worstDiff,badOrder,badSpin,minimumSpin,zmin,windingRuns};
}
module.exports={rimTests};

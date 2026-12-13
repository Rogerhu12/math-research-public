'use strict';
const {certifyCurrentMetric,input}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const data=require('../computations/20261213-two-physical-helicoidal-meridians-in-a-common-directed-initial-placement.json');

function certifyMotion(base,options={}) {
  if(!base.defined)throw Error('Independent frequency proof failed.');
  const {I,Q,one,zero,pi,add,sub,mul,div,neg,sq,scale,root,trig}=base.g;
  const {evaluate,extrema}=base.analytic;
  const N=options.N||4096,n=options.latitudes||256;
  const first=options.first||0,last=options.last||36;
  if(N%n || first<0 || last>36 || last<=first)throw Error('Bad integration range.');
  const p=data.poses[0],controls=data.quarter_increment_motion;
  const mu=Q(1,4),Tmin=Q(-245,1000),Tmax=Q(1557,1000),dt=div(scale(pi,4),I(N)),step=div(scale(pi,4),I(n));
  const coef=p.shear.map(x=>Q(x,10000000));
  const maxJ=root(add(sq(Q(374,100)),mu));
  const maxShear=add(mul(Q(59,100),Q(428,100)),coef.map((v,i)=>scale(I(Math.max(-v[0],v[1])),(1+Math.floor(i/2))/2)).reduce(add,zero));
  const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
  const absI=z=>Math.max(-z[0],z[1]);
  function fixed(w) {const d=evaluate(w);return {w,J:sq(d.j),jp2:sq(d.jp),K:d.K,L:d.L};}
  function targetShear(v){return coef.reduce((a,c,i)=>add(a,mul(c,trig(scale(v.w,(1+Math.floor(i/2))/2),i%2===0))),mul(Q(59,100),v.L));}
  const fine=[],coarse=[];
  for(let i=0;i<N;i++)fine.push(fixed([scale(dt,i)[0],scale(dt,i+1)[1]]));
  for(let i=0;i<n;i++){const f=fixed([scale(step,i)[0],scale(step,i+1)[1]]);f.newL=targetShear(f);coarse.push(f);}
  const roots=new Map(),frequency=h=>{const k=h.toString();if(!roots.has(k))roots.set(k,extrema(I(h)));return roots.get(k);};
  function transform(k,tt){
    const a=controls[k],b=controls[k+1];
    const interp=(x,y)=>add(Q(x,10000000),mul(tt,Q(y-x,10000000)));
    const d=a.d.map((v,i)=>interp(v,b.d[i])),[w,x,y,z]=a.q.map((v,i)=>interp(v,b.q[i]));
    const denom=[w,x,y,z].map(sq).reduce(add,zero),two=div(I(2),denom),f=v=>mul(two,v);
    const m=[[sub(one,f(add(sq(y),sq(z)))),f(sub(mul(x,y),mul(w,z))),f(add(mul(x,z),mul(w,y)))],
      [f(add(mul(x,y),mul(w,z))),sub(one,f(add(sq(x),sq(z)))),f(sub(mul(y,z),mul(w,x)))],
      [f(sub(mul(x,z),mul(w,y))),f(add(mul(y,z),mul(w,x))),sub(one,f(add(sq(x),sq(y))))]];
    return v=>m.map((row,i)=>row.reduce((s,r,k)=>add(s,mul(r,v[k])),d[i]));
  }
  const width=[Q(46,1000),Q(3,1000)];
  function tree(points,l,r){if(r-l===1)return {l,r,box:points[l]};
    const mid=(l+r)>>1,a=tree(points,l,mid),b=tree(points,mid,r);
    return {l,r,box:a.box.map((v,i)=>hull(v,b.box[i])),a,b};}
  function timeCell(k,left,right) {
    const tt=[left,right],clock=div(add(I(k),tt),I(36)),h=add(Tmin,mul(sub(Tmax,Tmin),clock)),T=sq(h),hp=root(add(T,mu));
    const aa=Math.max(0,Math.min(Math.abs(h[0]),Math.abs(h[1]))),bb=absI(h),lo=h[0]<=0&&h[1]>=0?0:aa;
    const a=frequency(lo),b=frequency(bb),omega=[a.omega[0],b.omega[1]],peak=[b.peak[0],a.peak[1]],Y=sq(omega),rigid=transform(k,tt);
    const polygons=[[],[]];
    const daughterRaw=[]; let Z=[zero,zero],U=[zero,zero],zb=Z.slice(),ub=U.slice();
    for(let i=0;i<N;i++){
      const g=fine[i],gap=sub(g.J,T),def=sub(g.K,div(mul(g.J,g.jp2),mul(gap,Y)));
      const v=mul(div(g.J,gap),def);
      if(v[1]<0)throw Error('Negative upper bound.');
      let z=root([Math.max(0,v[0]),v[1]]),sign=trig(scale(sub(g.w,peak),.5),false);
      if(sign[1]<0)z=neg(z);else if(sign[0]<=0)z=[-z[1],z[1]];
      const J1=add(g.J,mu),z1=mul(root(div(J1,g.J)),z),zz=[z,z1];
      const uu=[neg(div(mul(h,z),g.J)),neg(div(mul(hp,z1),J1))];
      for(let j=0;j<2;j++){
        zb[j]=hull(zb[j],add(Z[j],mul([0,dt[1]],zz[j])));ub[j]=hull(ub[j],add(U[j],mul([0,dt[1]],uu[j])));
        Z[j]=add(Z[j],mul(dt,zz[j]));U[j]=add(U[j],mul(dt,uu[j]));
      }
      if((i+1)%(N/n))continue;
      const ww=coarse[(i+1)/(N/n)-1],r=div(root(sub(ww.J,T)),omega);
      for(let j=0;j<2;j++){
        const xi=add(add(j?ww.newL:ww.L,ub[j]),[-width[j][1],width[j][1]]),ang=mul(omega,xi);
        const v=[mul(r,trig(ang,true)),mul(r,trig(ang,false)),add(zb[j],mul(j?hp:h,xi))];
        if(j)daughterRaw.push(v);polygons[j].push(j?rigid(v):v);
      }
      ub=U.slice();zb=Z.slice();
    }
    function meet(a,b,sheet) {
      if(sheet>=0){
        const shift=n*Math.round(((a.l+a.r)-(b.l+b.r))/(2*n));
        const cells=Math.max(Math.abs(a.l-b.r-shift),Math.abs(a.r-b.l-shift)),dw=mul(step,I(cells));
        const mm=sheet?maxJ:Q(374,100),sh=sheet?maxShear:Q(428,100);
        const ar=a.shear,br=b.shear, shearDif=absI(sub(ar,br));
        const shiftBound=Math.min(shearDif,mul(sh,dw)[1]);
        const L2=add(sq(mul(mm,add(scale(width[sheet],2),I(shiftBound)))),sq(mul(Q(204,100),dw)));
        if(a.rad[0]>b.rad[1]||b.rad[0]>a.rad[1])return false;
        // The complete screw with curvature radius .885 admits a minimizing geodesic.
        // A curve of length below pi times this radius has nonzero chord by Schur.
        if(L2[1]<sq(mul(pi,Q(885,1000)))[0])return false;
      }
      if(a.box.some((v,i)=>v[0]>b.box[i][1]||v[1]<b.box[i][0]))return false;
      if(!a.a&&!b.a)return true;
      if(a.a&&(!b.a||a.r-a.l>=b.r-b.l))return meet(a.a,b,sheet)||meet(a.b,b,sheet);
      return meet(a,b.a,sheet)||meet(a,b.b,sheet);
    }
    const front=tree(polygons[0],0,n),back=tree(polygons[1],0,n),unrotated=tree(daughterRaw,0,n);
    function attach(t,j){
      if(t.a){attach(t.a,j);attach(t.b,j);t.shear=hull(t.a.shear,t.b.shear);t.rad=hull(t.a.rad,t.b.rad);}
      else {const z=coarse[t.l];t.shear=j?z.newL:z.L;t.rad=z.J;}
    }
    attach(front,0);attach(unrotated,1);
    if(options.diameterOnly){
      const all=polygons.flat();let upperSquared=0;
      for(let i=0;i<all.length;i++)for(let j=i;j<all.length;j++){
        const squared=all[i].map((v,k)=>sq(sub(v,all[j][k]))).reduce(add,zero);
        upperSquared=Math.max(upperSquared,squared[1]);
      }
      return root(I(upperSquared))[1];
    }
    return [meet(front,back,-1),meet(front,front,0),meet(unrotated,unrotated,1)];
  }
  if(options.diameterOnly)return timeCell(0,0,0);
  let visited=0,passed=0,remaining=0,failures=[];
  let boxes=[];for(let k=first;k<last;k++)boxes.push([k,0,1,0]);
  while(boxes.length){let [k,a,b,lev]=boxes.pop();visited++;const open=timeCell(k,a,b);
    if(open.every(v=>!v)){passed++;continue;}
    if(lev>=(options.maxDepth||8)){remaining++;if(failures.length<7)failures.push([k,a,b,open]);continue;}
    const m=(a+b)/2;boxes.push([k,a,m,lev+1],[k,m,b,lev+1]);
  }
  return {first,last,N,n,visited,passed,remaining,failures};
}
function run(){
  const base=certifyCurrentMetric(input,1024,128),parts=[];
  for(let k=0;k<36;k+=2){
    const fine=k>=34;
    const result=certifyMotion(base,{N:fine?16384:4096,latitudes:fine?1024:512,first:k,last:k+2,maxDepth:fine?6:3});
    parts.push(result); if(result.remaining)throw Error(JSON.stringify(result));
  }
  const initialDiameter=certifyMotion(base,{N:4096,latitudes:512,diameterOnly:true});
  if(initialDiameter>=8.265)throw Error('Initial diameter outside the required window.');
  return {parts,initialDiameter};
}
if(require.main===module)console.log(JSON.stringify(run()));
module.exports={certifyMotion,run};

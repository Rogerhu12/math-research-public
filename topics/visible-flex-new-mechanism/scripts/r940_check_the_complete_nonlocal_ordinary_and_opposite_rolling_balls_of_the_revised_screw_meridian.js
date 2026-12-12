'use strict';
// All spatial coordinates use the attained screw and its common material labels.
const {certifyCurrentMetric,input}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');


function phaseCells(b,cfg,hLower,hUpper,F=768,subdivision=96){
 if(!Number.isSafeInteger(F)||!Number.isSafeInteger(subdivision)||F<4||subdivision<2||subdivision%2)throw Error('even quadrature count and integral latitude count required');
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=b.g,{evaluate,profile,extrema}=b.analytic,
  R=Q(cfg.radiusNumerator??87,cfg.radiusDenominator??100),lo=Math.max(0,hLower,-hUpper),hi=Math.max(Math.abs(hLower),Math.abs(hUpper)),
  p=extrema(I(lo)),q=extrema(I(hi)),peak=[q.peak[0],p.peak[1]],om=[p.omega[0],q.omega[1]],h=[hLower,hUpper],h2=sq(h);
 const union=(x,y)=>[Math.min(x[0],y[0]),Math.max(x[1],y[1])],N=F*subdivision,dt=div(scale(pi,4),I(N));let Z=zero,U=zero,zRange=zero,uRange=zero,cells=[],midpoints=[];
 function mer(j,w){const gap=sub(sq(j.j),h2),sg=trig(scale(sub(w,peak),.5),false),def=mul(j.K,sub(one,div(profile(j,h2),sq(om))));
  const rad=mul(div(sq(j.j),gap),def);if(rad[1]<0)throw Error('no true root in a meridian interval');
  let zp=root([Math.max(0,rad[0]),rad[1]]);if(sg[1]<0)zp=neg(zp);else if(sg[0]<=0)zp=[-zp[1],zp[1]];
  const gg=root(gap),r=div(gg,om),rp=div(mul(j.j,j.jp),mul(om,gg)),den=mul(j.j,root(j.K));
  return {gg,rp,r,zp,up:neg(div(mul(h,zp),sq(j.j))),nr:div(mul(gg,zp),den),nf:div(mul(h,rp),den),nz:neg(div(mul(gg,rp),den))};
 }
 for(let i=0;i<N;i++){
  const a=scale(dt,i),e=scale(dt,i+1),w=[a[0],e[1]],j=evaluate(w),v=mer(j,w);

  if(i%subdivision===subdivision/2){
   const m=evaluate(a),vv=mer(m,a),qu=add(m.L,U),phase=mul(om,qu),alt=add(Z,mul(h,qu));
   midpoints.push({phase,centers:[zero,R,neg(R)].map(lam=>[add(vv.r,mul(lam,vv.nr)),mul(lam,vv.nf),add(alt,mul(lam,vv.nz))])});
  }
  zRange=union(zRange,add(Z,mul([0,dt[1]],v.zp)));uRange=union(uRange,add(U,mul([0,dt[1]],v.up)));
  Z=add(Z,mul(dt,v.zp));U=add(U,mul(dt,v.up));
  if((i+1)%subdivision===0){
   const w2=[scale(dt,i+1-subdivision)[0],e[1]],z=evaluate(w2),k=mer(z,w2),qu=add(z.L,uRange),phase=mul(om,qu),alt=add(zRange,mul(h,qu));
   const centers=[zero,R,neg(R)].map(lam=>[add(k.r,mul(lam,k.nr)),mul(lam,k.nf),add(alt,mul(lam,k.nz))]);
   const rootK=root(z.K),j2=sq(z.j),nrm=[k.nr,k.nf,k.nz],gp=k.up,Ts=[zero,div(k.gg,z.j),div(h,z.j)],
      Tv=[div(k.rp,rootK),div(mul(k.gg,gp),rootK),div(add(k.zp,mul(h,gp)),rootK)],
      kg=neg(div(sub(z.jpp,div(mul(z.jp,z.Kp),scale(z.K,2))),mul(z.j,z.K))),
      qcur=neg(div(mul(mul(om,k.gg),k.nr),j2)),m=div(mul(om,h),j2),
      upper=div(one,Q(cfg.focalNumerator??92,cfg.focalDenominator??100))[1],bvv=(qcur[0]*qcur[1]>0)?div(add(kg,sq(m)),qcur):[-upper,upper],
      sn=trig(w2,false),cs=trig(w2,true),sh=trig(scale(w2,.5),false),ch=trig(scale(w2,.5),true),c2=trig(scale(w2,2),true),
      Lp=add(add(mul(Q(cfg.L1,2000),ch),mul(Q(7*cfg.L7,2000),mul(ch,mul(sq(sh),sq(sq(sh)))))),
         add(mul(Q(cfg.LC,1000),sub(mul(ch,cs),scale(mul(sh,sn),.5))),mul(Q(2*cfg.LS,1000),c2))),
      a0=mul(z.j,Lp),b0=rootK,
      tangents=[zero,R,neg(R)].map(lam=>{let a=sub(mul(a0,sub(one,mul(lam,qcur))),mul(mul(lam,m),b0)),
         b=sub(mul(b0,sub(one,mul(lam,bvv))),mul(mul(lam,m),a0));return Ts.map((p,j)=>add(mul(p,a),mul(Tv[j],b)));});
   cells.push({phase,centers,nrm,tangents,L:z.L,j:z.j[1],speed:rootK[1]});zRange=Z;uRange=U;
  }
 }
 return {cells,midpoints,om,h,peak,dt:scale(dt,subdivision)};
}


function checkStationaryPairs(b,cfg,table,sBins=8,keep=undefined){
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=b.g,{cells,midpoints,om,h,dt}=table,F=cells.length,w=Q(cfg.width,1000),R=Q(cfg.radiusNumerator??87,cfg.radiusDenominator??100),rStar=Q(cfg.focalNumerator??92,cfg.focalDenominator??100),absmax=x=>Math.max(-x[0],x[1]),Delta=scale(w,4/sBins);
 const thresholds=[0,sq(R)[1],sq(scale(R,2))[1]],near=sq(rStar)[0],nearOrd=sq(mul(pi,rStar))[0],kinds=[[0,0,0],[0,1,1],[0,2,1],[1,0,1],[2,0,1],[1,2,2],[2,1,2]];
 const lowerAxis=(x,y)=>Math.max(0,x[0]-y[1],y[0]-x[1]),distance=(x,y)=>{const a=lowerAxis(x[0],y[0]),b=lowerAxis(x[1],y[1]),c=lowerAxis(x[2],y[2]);return (a*a+b*b+c*c)*(1-1e-12);};
 function transform(c,ds){const ph=add(c.phase,mul(om,ds)),co=trig(ph,true),si=trig(ph,false),z=mul(h,ds),
    rot=v=>[sub(mul(v[0],co),mul(v[1],si)),add(mul(v[0],si),mul(v[1],co)),v[2]];
    const pos=c.centers.map(v=>{const x=rot(v);x[2]=add(x[2],z);return x;});
    return{pos,tan:c.tangents?.map(rot),n:c.nrm?rot(c.nrm):null,along:pos.map(p=>[neg(mul(om,p[1])),mul(om,p[0]),h])};}
 const X=cells.map(c=>transform(c,zero)),XM=midpoints.map(c=>transform(c,zero)),unresolved=[];let visits=0,nearAll=0,byValue=0,bySlope=0;
 function tangent(d,T){return add(add(mul(d[0],T[0]),mul(d[1],T[1])),mul(d[2],T[2]));}function excludes(t){return t[0]>0||t[1]<0;}
 function parallel(a,b){let same=true,opp=true;for(let k=0;k<3;k++){
    same=same&&a[k][0]<=b[k][1]&&a[k][1]>=b[k][0];opp=opp&&a[k][0]<=-b[k][0]&&a[k][1]>=-b[k][1];}return same||opp;}
 for(let z=-2;z<(cfg.width===0?-1:sBins);z++){
  const aa=z>=0?add(neg(scale(w,2)),scale(Delta,z)):scale(w,z===-2?-2:2),ee=z>=0?add(neg(scale(w,2)),scale(Delta,z+1)):aa,
   ds=[aa[0],ee[1]],Y=cells.map(c=>transform(c,ds)),smid=I((ds[0]+ds[1])*.5),dsrad=absmax(sub(ds,smid)),YM=midpoints.map(c=>transform(c,smid));let active=keep?keep.filter(x=>x[2]===z):null;
  function pair(i,j,mask=127){
   visits++;let n=Math.min(Math.abs(i-j),F-Math.abs(i-j)),dw=dt[1]*(n+1)*(1+1e-12),len2=Infinity;
   if(dw<3.5){let jj=0,vv=0,ix=i,step=(j-i+F)%F<=F/2?1:-1;while(true){jj=Math.max(jj,cells[ix].j);vv=Math.max(vv,cells[ix].speed);if(ix===j)break;ix=(ix+step+F)%F;}
    const dv=absmax(add(sub(cells[j].L,cells[i].L),ds));len2=(jj*jj*dv*dv+vv*vv*dw*dw)*(1+1e-12);}
   if(len2<near){nearAll++;return;}let missing=0,xa=X[i],xb=Y[j];
   for(let k=0;k<7;k++){
    if(!(mask&(1<<k)))continue;const [p,q,typ]=kinds[k];if(typ<2&&len2<nearOrd)continue;
    const a=xa.pos[p],bb=xb.pos[q],dd=distance(a,bb);if(dd>thresholds[typ]){byValue++;continue;}
    if(z>=0&&dd>0&&!parallel(xa.n,xb.n)){bySlope++;continue;}
    const d=a.map((v,i)=>sub(v,bb[i])),da=tangent(d,xa.tan[p]),db=tangent(d,xb.tan[q]),dslope=tangent(d,xb.along[q]);
    if(excludes(da)||excludes(db)||(z>=0&&excludes(dslope))){bySlope++;continue;}
    const center=distance(XM[i].pos[p],YM[j].pos[q]),loss=((absmax(da)+absmax(db))*dt[1]+2*dsrad*absmax(dslope))*(1+1e-12);
    if(center-loss>thresholds[typ]+1e-11){byValue++;continue;}
    missing|=(1<<k);
   }
   if(missing)unresolved.push([i,j,z,missing]);
  }
  if(active){for(const v of active)pair(v[0],v[1],v[3]);}else for(let i=0;i<F;i++)for(let j=0;j<=i;j++)pair(i,j);
 }
 return{visits,nearAll,byValue,bySlope,unresolved};
}


function makeSharedLatitudeTable(base,F,subdivision){
 const {I,pi,scale,div}=base.g,g=base.analytic.evaluate,N=F*subdivision,dt=div(scale(pi,4),I(N)),keys=['j','jp','K'],cache=keys.map(()=>[new Float64Array(N),new Float64Array(N)]),lo=new Float64Array(N),hi=new Float64Array(N);
 for(let i=0;i<N;i++){lo[i]=scale(dt,i)[0];hi[i]=scale(dt,i+1)[1];let p=g([lo[i],hi[i]]);for(let k=0;k<keys.length;k++){cache[k][0][i]=p[keys[k]][0];cache[k][1][i]=p[keys[k]][1];}}
 return {...base,analytic:{...base.analytic,evaluate(w){
   const i=Math.floor((w[0]+w[1])*.5/((dt[0]+dt[1])*.5));if(i>=0&&i<N&&lo[i]===w[0]&&hi[i]===w[1]){
    const p={};for(let k=0;k<keys.length;k++)p[keys[k]]=[cache[k][0][i],cache[k][1][i]];return p;
   }return g(w);
 }}};
}

function subdivideLatitudePairs(parent,factor){
 const children=[];
 for(const [i,j,span,mask] of parent)for(let a=0;a<factor;a++)for(let b=0;b<factor;b++)
   children.push([i*factor+a,j*factor+b,span,mask]);
 return children;
}

function certifiedBase(){
 const cfg={...input,width:0},base=certifyCurrentMetric(cfg,1024,128);
 if(!base.defined)throw Error('the signed screw frequency was not certified');
 return {cfg,base};
}

function checkEndpoints(){
 const {cfg,base}=certifiedBase(),rows=[];
 for(const k of [cfg.h0,cfg.h1]){
   const h=base.g.Q(k,1000),first=checkStationaryPairs(base,cfg,phaseCells(base,cfg,...h,640,112),1);
   const {unresolved,...stat}=first,row={k,stat,residue:unresolved.length};
   if(unresolved.length){
     const next=checkStationaryPairs(base,cfg,phaseCells(base,cfg,...h,1280,224),1,subdivideLatitudePairs(unresolved,2));
     row.refined={...next,unresolved:next.unresolved.length};
     if(next.unresolved.length)throw Error('unresolved refined endpoint material pairs');
   }
   rows.push(row);
 }
 return rows;
}
if(require.main===module)console.log(JSON.stringify(checkEndpoints()));
module.exports={phaseCells,checkStationaryPairs,subdivideLatitudePairs,makeSharedLatitudeTable,certifiedBase,checkEndpoints};

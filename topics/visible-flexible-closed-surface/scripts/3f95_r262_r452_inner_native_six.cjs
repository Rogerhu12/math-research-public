'use strict';

// Complete R452 inner walls and both inactive portions of its flat collars.
// All jets are ordered P, X_x, X_u, X_xx, X_xu, X_uu in fixed Cartesian axes.
const I=require('./3f95_r262_binary_interval.cjs');
const C=require('./3f95_root_complete_correction_interval.cjs');
const N=require('./3f95_root_complete_normal_tube_predicates.cjs');
const Z=I.rat(0),O=I.rat(1),T=I.rat(2);
const q=(a,b=1)=>I.rat(a,b);
const abs=a=>[a[0]<=0n&&a[1]>=0n?0n:(a[0]>0n?a[0]:-a[1]),a[1]>-a[0]?a[1]:-a[0]];
const hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const pow=(x,n)=>n===0?O:n%2?I.mul(x,pow(x,n-1)):I.sq(pow(x,n/2));
const sum=(...v)=>v.reduce(I.add,Z);
const pad=(v,t)=>v.map(a=>I.add(a,[-t[1],t[1]]));
const W=q(9,200),FLAT=q(3,25),H=I.mul(q(5,4),sum(O,I.neg(W),I.mul(q(2,7),I.sq(W))));
const RC=q(101,100),RB=q(99,10000),RA=q(31,10000),SHIFT=q(33,32000000);
const R452='0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad';

function cylJ(jet,u){
  const [s,c]=C.sincos(u);
  return jet.map(([r,t,z])=>[I.sub(I.mul(r,c),I.mul(t,s)),sum(I.mul(r,s),I.mul(t,c)),z]);
}
function inner(j,x,u){
  if(j!==2&&j!==3)throw Error('expected a static inner wall');
  const v=j===2?x:I.sub(O,x),w=I.sqrt(I.sub(T,I.sq(v))),y=I.neg(I.mul(v,w));
  const yp=I.neg(I.div(I.mul(T,I.sub(O,I.sq(v))),w));
  const ypp=I.sub(I.div(I.mul(q(4),v),w),I.div(I.mul(I.mul(T,v),I.sub(O,I.sq(v))),pow(w,3)));
  const ry=sum(q(3,4),I.mul(q(6,5),pow(y,5)));
  const r=sum(O,I.mul(q(3,4),y),I.mul(q(1,5),pow(y,6)));
  const rv=I.mul(ry,yp),rvv=sum(I.mul(ry,ypp),I.mul(q(6),I.mul(pow(y,4),I.sq(yp))));
  function fv(t,early){
    if(early){
      const z=I.div(t,W),a=I.sq(z);
      return [I.mul(I.sq(W),I.mul(pow(z,5),sum(O,I.neg(z),I.mul(q(2,7),a)))),
        I.mul(W,I.mul(pow(z,4),sum(q(5),I.mul(q(-6),z),I.mul(T,a)))),
        I.mul(pow(z,3),sum(q(20),I.mul(q(-30),z),I.mul(q(12),a)))];
    }
    return [sum(I.sq(t),I.neg(I.mul(W,t)),I.mul(q(2,7),I.sq(W))),I.sub(I.mul(T,t),W),T];
  }
  let f;
  if(v[1]<=W[0])f=fv(v,true);
  else if(v[0]>=W[1])f=fv(v,false);
  else{
    const a=fv([v[0],v[1]<W[1]?v[1]:W[1]],true);
    const b=fv([v[0]>W[0]?v[0]:W[0],v[1]],false);
    f=a.map((p,k)=>hull(p,b[k]));
  }
  const sg=j===2?O:I.neg(O),dx=sg;
  const z=I.mul(sg,I.sub(H,I.mul(q(5,4),f[0])));
  const zv=I.mul(I.mul(sg,q(-5,4)),f[1]),zvv=I.mul(I.mul(sg,q(-5,4)),f[2]);
  return cylJ([[r,Z,z],[I.mul(dx,rv),Z,I.mul(dx,zv)],[Z,r,Z],[rvv,Z,zvv],
    [Z,I.mul(dx,rv),Z],[I.neg(r),Z,Z]],u);
}

function markedFlat(j,r,dr,u,tau){
  if(j!==1&&j!==4)throw Error('expected a flat collar');
  if(r[0]<O[0]||r[1]>q(51,50)[1])throw Error('split at the active flat boundary');
  if(tau[0]<0n||tau[1]>I.S)throw Error('normalized phase outside [0,1]');
  const sg=j===1?O:I.neg(O);
  const plane=cylJ([[r,Z,I.mul(sg,H)],[dr,Z,Z],[Z,r,Z],[Z,Z,Z],[Z,dr,Z],[I.neg(r),Z,Z]],u);
  let affected=false,plateau=false;
  for(let k=0;k<(j===1?3:1);k++){
    const a=I.mul(C.PI,q(2*k,3));
    const sin=C.sincos(I.mul(q(1,2),I.sub(u,a)))[0];
    const d2=sum(I.sq(I.sub(r,RC)),I.mul(I.mul(q(4),I.mul(r,RC)),I.sq(sin)));
    if(d2[0]<=I.sq(RB)[1])affected=true;
    if(d2[1]<=I.sq(RA)[0])plateau=true;
  }
  if(!affected)return plane;
  // Cartesian operator bounds in the flat material plane. In a core,
  // D²Y has norm <=.045; the normal bump contributes D²b+2Db Dn+b D²n.
  // In the transition these are exactly J,H2 from R447.
  const kb=q(45,1000),b=q(5666,10**12),db=q(116,10**6),d2b=q(135208,10**6);
  const d2n=q(7913383,1000);
  const coreJ=sum(I.mul(kb,RA),db,I.mul(b,kb));
  const coreH=sum(kb,d2b,I.mul(T,I.mul(db,kb)),I.mul(b,d2n));
  const J=plateau?coreJ:q(696,10**6);
  const A=plateau?coreH:q(431,1000);
  const dx=abs(dr),dxy=I.mul(dx,r);
  const displacement=sum(I.mul(q(1,2),I.mul(kb,I.sq(RB))),b,I.mul(SHIFT,tau));
  const bounds=[displacement,I.mul(J,dx),I.mul(J,r),I.mul(A,I.sq(dx)),
    sum(I.mul(A,dxy),I.mul(J,dx)),sum(I.mul(A,I.sq(r)),I.mul(J,r))];
  return plane.map((p,k)=>pad(p,bounds[k]));
}

function cartesianField(field,rank){
  if(field.archive!==rank.discovery_archive||rank.native_physical!==R452||field.rotation_rate!==1||
     !rank.initial_form_positive)throw Error('wrong R452 discovery geometry');
  const crypto=require('crypto'),bytes=Buffer.alloc(8*field.coefficients.length);
  field.coefficients.forEach((v,k)=>bytes.writeDoubleLE(v,8*k));
  if(crypto.createHash('sha256').update(bytes).digest('hex')!==rank.field)
    throw Error('different tensor coefficients');
  const correction=C.make(field);
  return function assess(j,x,u,h,arc,options){
    const tau=I.div(h,I.real(field.phase_end));
    const phase=[tau[0]<0n?0n:tau[0],tau[1]>I.S?I.S:tau[1]];
    let native;
    if(j===2||j===3)native=inner(j,x,u);
    else{
      const dr=j===1?I.neg(FLAT):FLAT;
      const r=I.add(j===1?q(28,25):O,I.mul(dr,x));
      native=markedFlat(j,r,dr,u,phase);
    }
    const add=correction.six(arc.jets(j,x),u,h).world;
    return N.assess(native.map((jet,k)=>I.plus(jet,add[k])),{...options,normal_sign:-1});
  };
}
function nativeBounds(panels=4096){
  if(!Number.isSafeInteger(panels)||panels<1)throw Error('positive radial partition required');
  const options={tube_radius:q(367,1000),torus_major:q(69,80),normal_sign:-1,diameter_cap:q(367,100)};
  let failed=0,lowest=I.S*10000n,innerH=0n,upper=0n;
  for(let i=0;i<panels;i++){
    const x=[q(i,panels)[0],q(i+1,panels)[1]];
    const g=inner(2,x,Z),result=N.assess(g,options);
    // The inner wall is a surface of revolution. Reversing the chart
    // and reflecting z covers the other wall with identical scalar tests.
    if(!result.local_geometry_pass||!result.diameter_pass)failed++;
    if(result.support&&result.support[0]<lowest)lowest=result.support[0];
    if(result.position_squared&&result.position_squared[1]>upper)upper=result.position_squared[1];
    const r=g[0][0],speed=I.sqrt(I.norm(g[1]));
    const s2=I.div(I.dot(g[1],g[3]),speed);
    const ss=g[3].map((a,k)=>I.sub(I.div(a,I.sq(speed)),I.div(I.mul(g[1][k],s2),pow(speed,3))));
    const aa=I.sqrt(I.norm(ss)),bb=I.div(O,r),mixed=I.div(abs(g[1][0]),I.mul(speed,r));
    const H=I.add([0n,aa[1]>bb[1]?aa[1]:bb[1]],mixed);
    if(H[1]>innerH)innerH=H[1];
  }
  const collar=[O[0],q(51,50)[1]],allPhases=[0n,I.S];
  // In the orthonormal image basis rotated by -u the plane jets do not
  // depend on u. Each coordinate remainder is bounded by its vector
  // norm in every orthonormal frame. At u=0 the entire radial interval
  // meets a mark, forcing the universal disk/transition bounds.
  const flatResults=[1,4].map(j=>N.assess(markedFlat(j,collar,j===1?I.neg(FLAT):FLAT,Z,allPhases),options));
  if(failed||flatResults.some(v=>!v.local_geometry_pass||!v.diameter_pass))
    throw Error('static chart enclosure too coarse: '+failed);
  return {native:R452,panels,two_inner_walls:true,all_inactive_flat_material:true,
    all_phases:true,tube_radius:'367/1000',diameter:'367/100',
    inner_support_lower:String(lowest),inner_squared_radius_upper:String(upper),inner_hessian_upper:String(innerH),
    outer_paid_separately:true,denominator:String(I.S)};
}
module.exports={inner,markedFlat,cartesianField,nativeBounds,R452,H};

if(require.main===module)console.log(JSON.stringify(nativeBounds()));

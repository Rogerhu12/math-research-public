'use strict';

// This consumer reads the literal field only on the runner. The certificate
// uses chart 4 on an open unmarked flat patch and all four R447 core centers.
const I=require('./3f95_r262_binary_interval.cjs');
const A=require('./3f95_root_complete_arc_certificate.cjs');
const C=require('./3f95_root_complete_correction_interval.cjs');
const G=require('./3f95_r262_actual_frozen_gram_boxes.cjs');
const crypto=require('crypto'),fs=require('fs');
const Z=I.rat(0),O=I.rat(1),T=I.rat(2);
const PI=C.PI,den=1000000000000n;
const hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const rationalAndBinary=(p,q,val)=>hull(I.rat(p,q),I.real(val));
const flat=rationalAndBinary(3,25,.12);
const rc=rationalAndBinary(101,100,1.01);
const rf=rationalAndBinary(28,25,1.12);
const hex=a=>crypto.createHash('sha256').update(a).digest('hex');
function physicalNative(j,r,u,flatSheet){
  const [s,c]=C.sincos(u),er=[c,s,Z],et=[I.neg(s),c,Z];
  const v=j===4?flat:I.neg(flat);
  const tangents=[undefined,I.scale(er,v),I.scale(et,r)];
  return flatSheet?tangents.concat([[Z,Z,Z],I.scale(et,v),I.scale(er,I.neg(r))]):tangents;
}
function receipt(field,rank){
  const bytes=Buffer.alloc(8*field.coefficients.length);
  field.coefficients.forEach((v,i)=>bytes.writeDoubleLE(v,8*i));
  if(hex(bytes)!==rank.field||field.archive!==rank.discovery_archive||
     rank.native_coefficient!=='8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a'||
     !rank.initial_form_positive||field.rotation_rate!==1)throw Error('different R447 fixture input');
  const arc=A.canonicalArc(A.gauss32(),I.real(field.root_outer)),delta=C.make(field);
  const endpoint=I.real(field.phase_end),split=(n,k)=>I.mul(endpoint,I.rat(k,n));
  const times=Array.from({length:8},(_,i)=>[split(8,i)[0],split(8,i+1)[1]]);
  function query(j,x,u,r,h,flatSheet=true){
    const q=arc.jets(j,x),n=physicalNative(j,r,u,flatSheet);
    return {nativeLater:n,nativeZero:n,changeLater:delta.six(q,u,h).world,
            changeZero:delta.six(q,u,Z).world};
  }
  const marks=[];
  for(const [j,k] of [[1,0],[1,1],[1,2],[4,0]]){
    const u=I.mul(I.rat(2*k,3),PI);
    const x=j===4?I.div(I.sub(rc,O),flat):I.div(I.sub(rf,rc),flat);
    let upper=0n;
    for(const h of times){
      const data=query(j,x,u,rc,h,false);
      // Only position tangents are used at a marked center. Its coincident
      // native tangents agree at all phases after frame alignment.
      const box=G.GramOnBox(data),val=G.upperNumerator(box,den);
      if(val>upper)upper=val;
    }
    marks.push({j,k,all_time_intervals:times.length,upper_numerator:String(upper)});
  }
  // Here 1<r<1.02, phi is near pi/2 and the only chart-4 mark lies at phi=0.
  // The f16 exterior spline vanishes on this radial component. Native physical
  // tangents and second derivatives are exactly those of the plane at all h.
  const xlo=I.rat(1,16),xhi=I.rat(1,10),centerU=I.mul(I.rat(1,2),PI);
  const ulo=I.sub(centerU,I.rat(1,100)),uhi=I.add(centerU,I.rat(1,100));
  const at=(l,h,i,n)=>I.add(l,I.mul(I.rat(i,n),I.sub(h,l)));
  let whole=0n,count=0;
  for(let a=0;a<2;a++)for(let b=0;b<2;b++){
    const l=at(xlo,xhi,a,2),r=at(xlo,xhi,a+1,2),x=[l[0],r[1]];
    const v=at(ulo,uhi,b,2),w=at(ulo,uhi,b+1,2),u=[v[0],w[1]];
    const xm=I.mul(I.rat(1,2),I.add(l,r)),um=I.mul(I.rat(1,2),I.add(v,w));
    const rho=I.add(O,I.mul(flat,x)),rhom=I.add(O,I.mul(flat,xm));
    for(const h of times){
      const g=G.centeredGram(query(4,x,u,rho,h),query(4,xm,um,rhom,h),I.sub(x,xm),I.sub(u,um));
      const val=G.upperNumerator(g,den);
      if(val>whole)whole=val;
      count++;
    }
  }
  return {kind:'actual complete native plus finite correction on selected material subsets',
          field:rank.field,discovery_archive:rank.discovery_archive,native_parent:rank.native_physical,
          frozen_metric:rank.frozen_metric,source:hex(fs.readFileSync(__filename)),
          comparison_source:hex(fs.readFileSync(require.resolve('./3f95_r262_actual_frozen_gram_boxes.cjs'))),
          correction_source:hex(fs.readFileSync(require.resolve('./3f95_root_complete_correction_interval.cjs'))),
          all_time:true,denominator:String(den),four_local_mark_centers:marks,
          chart4_open_patch:{x:['1/16','1/10'],u:['pi/2-1/100','pi/2+1/100'],
            closed_material_boxes:count,upper_numerator:String(whole)},
          whole_surface_claim_from_local_tests:false};
}
if(require.main===module){
 const field=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
 const result=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
 console.log(JSON.stringify(receipt(field,result.rank||result)));
}
module.exports={receipt};

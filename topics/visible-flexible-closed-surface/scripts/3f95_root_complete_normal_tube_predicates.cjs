'use strict';

// A local directed predicate. Coverage of the complete material/time domain,
// consistent seam orientation and degree one are separate caller obligations.
const I=require('./3f95_r262_binary_interval.cjs');
const Z=I.rat(0),O=I.rat(1),T=I.rat(2);
const cross=(a,b)=>[
  I.sub(I.mul(a[1],b[2]),I.mul(a[2],b[1])),
  I.sub(I.mul(a[2],b[0]),I.mul(a[0],b[2])),
  I.sub(I.mul(a[0],b[1]),I.mul(a[1],b[0]))];
const positive=a=>a[0]>0n;
const matrixPositive=g=>positive(g[0])&&positive(g[2])&&
  positive(I.sub(I.mul(g[0],g[2]),I.sq(g[1])));
const cube=x=>I.mul(I.sq(x),x);

// A second sufficient test uses only polynomial invariants. For G=det(g),
// T=G*g^{ij}Q_ij and B=det(Q), the shape operator has
// trace T/G^(3/2) and determinant B/G^2. Trace and both determinant
// signs are retained; the determinant product alone is insufficient.
function curvaturePolynomial(metric,Q,areaSquared,radius){
  const [E,F,H]=metric,[L,M,N]=Q,G=areaSquared,r2=I.sq(radius);
  const traceNumerator=I.sub(I.add(I.mul(H,L),I.mul(E,N)),I.mul(T,I.mul(F,M)));
  const secondDet=I.sub(I.mul(L,N),I.sq(M));
  const sum=I.add(I.sq(G),I.mul(r2,secondDet));
  const traceSquare=I.mul(r2,I.sq(traceNumerator));
  return positive(I.sub(I.mul(I.rat(4),cube(G)),traceSquare))&&
    positive(sum)&&positive(I.sub(I.sq(sum),I.mul(traceSquare,G)));
}

function assess(jets,options={}){
  if(jets.length!==6||jets.some(v=>v.length!==3))
    throw Error('the one position and its five actual derivatives are required');
  const sign=options.normal_sign===undefined?-1:options.normal_sign;
  if(sign!==1&&sign!==-1)throw Error('one consistent normal sign is required');
  const radius=options.tube_radius||I.rat(59,160);
  const major=options.torus_major||I.rat(69,80);
  if(!positive(radius)||!positive(major))throw Error('positive geometric radii required');
  const [p,v,u,xx,xu,uu]=jets;
  const areaVector=I.scale(cross(v,u),I.rat(sign)),areaSquared=I.norm(areaVector);
  const metric=[I.norm(v),I.dot(v,u),I.norm(u)];
  const radialSquared=I.add(I.sq(p[0]),I.sq(p[1]));
  const out={local_only:true,normal_sign:sign,
    actual_first_form_positive:matrixPositive(metric),
    normal_defined:positive(areaSquared),axis_excluded:positive(radialSquared),
    curvature_pass:false,support_pass:false,offset_pass:false,radial_pass:false};
  if(!out.actual_first_form_positive||!out.normal_defined||!out.axis_excluded)
    return {...out,local_geometry_pass:false};
  const area=I.sqrt(areaSquared),rho=I.sqrt(radialSquared);
  const secondNumerator=[I.dot(areaVector,xx),I.dot(areaVector,xu),I.dot(areaVector,uu)];
  const cones=[-1,1].map(s=>metric.map((g,i)=>
    I.add(I.mul(area,g),I.mul(I.rat(s),I.mul(radius,secondNumerator[i])))));
  const normal=areaVector.map(x=>I.div(x,area));
  const W=I.plus(p,I.scale([p[0],p[1],Z],I.neg(I.div(major,rho))));
  const support=I.dot(W,normal),radialMargin=I.sub(rho,radius);
  out.curvature_sylvester_pass=cones.every(matrixPositive);
  out.curvature_polynomial_pass=curvaturePolynomial(metric,secondNumerator,areaSquared,radius);
  out.curvature_pass=out.curvature_sylvester_pass||out.curvature_polynomial_pass;
  out.support_pass=positive(I.sub(support,radius));
  out.radial_pass=positive(radialMargin);
  out.area=area;out.rho=rho;out.support=support;
  out.distance_to_core_circle_squared=I.norm(W);
  out.position_squared=I.norm(p);
  if(out.radial_pass){
    const angularNormal=I.sub(I.mul(p[0],normal[1]),I.mul(p[1],normal[0]));
    const offset=I.div(I.mul(major,I.sq(angularNormal)),cube(radialMargin));
    out.offset_factor=offset;
    out.offset_pass=offset[1]<T[0];
  }
  if(options.diameter_cap){
    if(!positive(options.diameter_cap))throw Error('positive diameter cap required');
    out.diameter_pass=positive(I.sub(I.sq(options.diameter_cap),I.mul(I.rat(4),out.position_squared)));
  }
  out.local_geometry_pass=out.curvature_pass&&out.support_pass&&
    out.radial_pass&&out.offset_pass;
  out.closed_embedding_or_reach_claim=false;
  return out;
}

function degreeHomotopyMargin(parentAxisDistance,parentCoreDistance,displacement){
  if(displacement[0]<0n)throw Error('nonnegative complete C0 bound required');
  return {axis_margin:I.sub(parentAxisDistance,displacement),
    core_margin:I.sub(parentCoreDistance,displacement),
    homotopy_avoids_projection_singular_sets:
      positive(I.sub(parentAxisDistance,displacement))&&
      positive(I.sub(parentCoreDistance,displacement)),
    requires_parent_degree_one:true};
}

module.exports={assess,cross,matrixPositive,curvaturePolynomial,degreeHomotopyMargin};
if(require.main===module){
  const fs=require('fs'),crypto=require('crypto');
  const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
  // An input interval is already directed and encoded as two base-10 integer
  // numerators with the explicitly checked denominator 2^128.
  if(input.interval_denominator!==String(I.S))throw Error('foreign interval scale');
  const decode=x=>x.map(BigInt);
  const options={normal_sign:input.normal_sign};
  for(const key of ['tube_radius','torus_major','diameter_cap'])
    if(input[key])options[key]=decode(input[key]);
  const results=input.boxes.map(b=>assess(b.six.map(v=>v.map(decode)),options));
  console.log(JSON.stringify({stage:'directed-actual-six-jet-normal-tube-predicates',
    source:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'),
    input_sha256:crypto.createHash('sha256').update(fs.readFileSync(process.argv[2])).digest('hex'),
    supplied_boxes:results.length,
    failed_counts:Object.fromEntries(['actual_first_form_positive','normal_defined','axis_excluded',
      'curvature_pass','support_pass','offset_pass','radial_pass'].map(k=>
        [k,results.reduce((n,r)=>n+(r[k]?0:1),0)])),
    all_supplied_boxes_pass:results.every(r=>r.local_geometry_pass),
    complete_coverage_asserted:false},(_,x)=>typeof x==='bigint'?String(x):x));
}

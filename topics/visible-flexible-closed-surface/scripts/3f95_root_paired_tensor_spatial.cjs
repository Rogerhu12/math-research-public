'use strict';
// Exact tensor decomposition of the submitted first-derivative basis.
// This changes evaluation order, not points, coefficients or residual rows.
function prepare(p,n){
 if(!p.g.compact)throw Error('explicit compact tensor factors required');
 const groups=[],radials=new Map();
 let nr=null,na=null;
 for(let j=0;j<p.count;j++){
  const b=p.g.b[j];
  if(!Array.isArray(b.r)||!Array.isArray(b.a)||!Number.isFinite(b.v))throw Error('missing true tensor factors');
  if(nr===null){nr=b.r.length;na=b.a.length;}
  if(b.r.length!==nr||b.a.length!==na||nr*na!==n)throw Error('different complete tensor dimensions');
  let bySpeed=radials.get(b.r);if(!bySpeed){bySpeed=new Map();radials.set(b.r,bySpeed);}
  let group=bySpeed.get(b.v);
  if(!group){group={r0:Float64Array.from(b.r,x=>x[0]),rv:Float64Array.from(b.r,x=>x[1]*b.v),points:[]};
   bySpeed.set(b.v,group);groups.push(group);}
  const a0=Float64Array.from(b.a,x=>x[0]),a1=Float64Array.from(b.a,x=>x[1]);
  // Validate every basis entry against the original supplied expansion.
  for(let r=0;r<nr;r++)for(let a=0;a<na;a++){
   const f=r*na+a,x=group.rv[r]*a0[a],u=group.r0[r]*a1[a];
   if(!Object.is(x,p.basis[2*n*j+f])||!Object.is(u,p.basis[2*n*j+n+f]))
    throw Error('tensor factors differ from an original material basis entry');
  }
  group.points.push({j,a0,a1});
 }
 function forward(coefficients){
  if(coefficients.length!==p.times*3*n)throw Error('different complete time coefficients');
  const out=new Float64Array(p.times*p.count*6);
  const v=new Float64Array(3*na),u=new Float64Array(3*na);
  for(let k=0;k<p.times;k++)for(const group of groups){
   v.fill(0);u.fill(0);const co=k*3*n;
   for(let r=0;r<nr;r++)for(let a=0;a<na;a++)for(let w=0;w<3;w++){
    const c=coefficients[co+3*(r*na+a)+w];
    v[3*a+w]+=group.rv[r]*c;u[3*a+w]+=group.r0[r]*c;
   }
   for(const point of group.points){const at=6*(k*p.count+point.j);
    for(let a=0;a<na;a++)for(let w=0;w<3;w++){
     out[at+w]+=point.a0[a]*v[3*a+w];out[at+3+w]+=point.a1[a]*u[3*a+w];
    }
   }
  }return out;
 }
 function reverse(jets){
  if(jets.length!==p.times*p.count*6)throw Error('different complete tangent cotangents');
  const out=new Float64Array(p.times*3*n);
  const v=new Float64Array(3*na),u=new Float64Array(3*na);
  for(let k=0;k<p.times;k++)for(const group of groups){
   v.fill(0);u.fill(0);
   for(const point of group.points){const at=6*(k*p.count+point.j);
    for(let a=0;a<na;a++)for(let w=0;w<3;w++){
     v[3*a+w]+=point.a0[a]*jets[at+w];u[3*a+w]+=point.a1[a]*jets[at+3+w];
    }
   }
   const co=k*3*n;
   for(let r=0;r<nr;r++)for(let a=0;a<na;a++)for(let w=0;w<3;w++)
    out[co+3*(r*na+a)+w]+=group.rv[r]*v[3*a+w]+group.r0[r]*u[3*a+w];
  }return out;
 }
 return {forward,reverse,metadata:{method:'same-full-spatial-tensor-basis',
  radial_slots:nr,angular_slots:na,radial_groups:groups.length,spatial_points:p.count,
  original_basis_entries_checked:2*n*p.count,original_points_removed:0}};
}
module.exports={prepare};

'use strict';

// For each fixed meridional radius the two signed comparison matrices are
// trigonometric polynomials. g(q+delta) has a separate Taylor remainder.
const gram = require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const cubic = require('./3f95_short_waist_d2_cubic_angular_bound.cjs');
const I = require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const {c, add, sub, scale, abs, um, ua, up, sqrtLo, sqrtUp, one, zero} = I;
const {rawRows, groupCoefficients, intervalDiv} = gram.geometry;

function create(field, physical, chart, angles, steps) {
  if (!(chart.M <= 40 && physical.every(p => p.M <= 40))) throw Error('unverified angular degree');
  return gram.create(field,physical,chart,angles,steps,true,true);
}

function bound(o,j,i,l,r,goal) {
  const mid = (l+r)*.5;
  const center = rawRows(o,j,i,mid,mid,false), whole = rawRows(o,j,i,l,r,true), z = whole.z;
  const radius = um(z.w[1],up(Math.max(mid-l,r-mid)));
  const f = [sqrtLo(z.g[0]),sqrtUp(z.g[1])];
  const results = [-1,1].map(sign => {
    const nodes = center.out.map((m,k) => {
      const d = whole.out[k];
      return [0,1,2].map(row => {
        const base = row === 0 ? one : row === 1 ? zero : m[6];
        const db = row === 2 ? d[6] : zero;
        const value = sub(scale(sign,sub(m[row],m[row+3])),scale(goal,sub(m[row+3],base)));
        const slope = sub(scale(sign,sub(d[row],d[row+3])),scale(goal,sub(d[row+3],db)));
        const rho = um(radius,abs(slope)), box = add(value,[-rho,rho]);
        return row === 0 ? box : intervalDiv(box,row === 1 ? f : z.g);
      });
    });
    return cubic.cubicAngularBound(nodes,160);
  });
  const coeff = groupCoefficients(o.chart,z,true);
  const magnitude = a => a.reduce((v,b) => ua(v,abs(b)),0);
  const shift = magnitude(coeff[0][0]), uq = magnitude(coeff[1][1]);
  const uu = coeff[1][0].reduce((v,b,k) => ua(v,um(k,abs(b))),1);
  const remainder = um(.5,um(o.gqq,um(um(shift,shift),ua(um(uq,uq),up(um(uu,uu)/z.g[0])))));
  return {score:ua(Math.max(...results.map(r=>r.upper)),um(ua(1,goal),remainder)),results,remainder};
}

function fixture(field, angles=1024, steps=256) {
  const R=13, M=6, zeroChart=Array((R-3)*(2*M+1)).fill(0);
  const physical=[{R:4,M:1,c:[0,0,0,0,0]}], chart={R,M,c:zeroChart,length:2.282881076306275};
  const o=create(field,physical,chart,angles,steps);
  const j=5,i=26,t=o.spans[j-3][i].a+0.00037;
  const cell=bound(o,j,i,t,t,0);
  const dense=gram.geometry.rawRows({...o,T:gram.create(field,physical,chart,angles*2,64).T},j,i,t,t,false);
  let largest = 0;
  for(const row of dense.out){
    const g=row[6], rt=[sqrtLo(g[0]),sqrtUp(g[1])];
    const matrix=[sub(row[0],row[3]),intervalDiv(sub(row[1],row[4]),rt),intervalDiv(sub(row[2],row[5]),g)];
    largest=Math.max(largest,cubic.directional(matrix),cubic.directional(matrix.map(I.neg)));
  }
  if (!(cell.score>largest && Number.isFinite(cell.score))) throw Error('actual angular comparison missed the staggered-node enclosure');
  return {chart:j,span:i,t,small_grid:angles,dense_grid:angles*2,dense_node_upper:largest,cubic_upper:cell.score};
}
module.exports={create,bound,fixture};

if(require.main===module){
  const [dir,sha]=process.argv.slice(2);
  if (!dir||!sha) throw Error('native directory and SHA-256 required');
  const f=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs').readField(dir,sha);
  console.log(JSON.stringify({native:sha, ...fixture(f)}));
}


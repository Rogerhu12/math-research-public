'use strict';

const field = require('./3f95_r262_d2_planar_band_field.cjs');
const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const source = require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');

const W = 391 / 160, DW = 5 / 2;
const pairs = [[0,0], [1,0], [0,1], [2,0], [1,1], [0,2]];
const dot = (x, y) => x.reduce((s, a, i) => s + a*y[i], 0);

function support(c, radius, angle) {
  let theta = angle;
  for (let j=0; j<10; j++) {
    let residual = radius*(theta-angle), density = radius;
    c.forEach((a, i) => {
      const k=2*(i+1);
      residual += a*Math.sin(k*theta)/k;
      density += a*Math.cos(k*theta);
    });
    theta -= residual/density;
  }
  let rho=radius, rp=0, rpp=0, h=radius, hp=0;
  c.forEach((a,i) => {
    const k=2*(i+1), co=Math.cos(k*theta), si=Math.sin(k*theta);
    rho += a*co;
    rp -= k*a*si;
    rpp -= k*k*a*co;
    h += a*co/(1-k*k);
    hp -= k*a*si/(1-k*k);
  });
  return {theta, rho, rp, rpp, h, hp};
}

// Row j is d_v^j P. Column b is its b-th material-angle derivative.
// Input f and K refer to the original fixed metric at the outer equator.
function analytic(c, f, K, u) {
  const {theta,rho,rp,rpp,h,hp} = support(c,f,u);
  const co=Math.cos(theta), si=Math.sin(theta), du=f/rho, duu=-f*f*rp/rho**3;
  const xy=(r,t,z=0) => [r*co-t*si, r*si+t*co,z];
  const a = -W*W*K;
  return [
    [xy(h,hp),xy(0,f),xy(-f*f/rho,0)],
    [[0,0,W],[0,0,0],[0,0,0]],
    [xy(a*rho,0,DW),xy(a*rp*du,a*rho*du),
      xy(a*((rpp-rho)*du*du+rp*duu),a*(2*rp*du*du+rho*duu))]
  ];
}

function trig(axis, k, u, order) {
  const x=k*u;
  if (axis===1) return order===0 ? Math.sin(x) : order===1 ? k*Math.cos(x) : -k*k*Math.sin(x);
  return order===0 ? Math.cos(x) : order===1 ? -k*Math.sin(x) : -k*k*Math.cos(x);
}

function spectral(row, u) {
  return [0,1,2].map(j => [0,1,2].map(b => row.map((axis, d) =>
    axis[j].reduce((s,c,k) => s+c*trig(d,k,u,b),0))));
}

function collar(body, g, v, u, width=1/8) {
  if (!(width>0 && width<=1-body.end && v<=1 && Number.isFinite(u))) throw Error('collar domain');
  if (v<=1-width) return pairs.map(() => [0,0,0]);
  const ideal=analytic(body.c,g.f,g.K,u), old=spectral(body.rows[0],u);
  const t=(v-1+width)/width;
  const weights=[0,1,2].map(j=>field.radialWeights(t,j,width).slice(3));
  return pairs.map(([j,b]) => [0,1,2].map(d =>
    weights[j].reduce((s,w,k)=>s+w*(ideal[k][b][d]-old[k][b][d]),0)));
}

function add(a,b) {
  return a.map((v,i)=>v.map((x,j)=>x+b[i][j]));
}

function sample(body, v, u) {
  let left=0, right=body.panels;
  while (right-left>1) {
    const m=(left+right)>>1;
    if (v<=body.knots[m]) left=m; else right=m;
  }
  const t=(v-body.knots[left])/(body.knots[left+1]-body.knots[left]);
  const row=[0,1,2].map(d=>[0,1,2].map(j=>field.spectrum(body,left,t,d,j)));
  const z=spectral(row,u);
  return pairs.map(([j,b])=>z[j][b]);
}

function fixture(body, angles=512) {
  const g=source.metric(1,...body.metricState[0]);
  const old = {transverse:0, full:0}, next = {transverse:0, full:0};
  const correction = [0,0,0,0,0,0], fd=[0,0,0], transition=[0,0,0,0,0,0];
  let curvature=0, displaced=0;
  for (let i=0; i<angles; i++) {
    const u=2*Math.PI*(i+.317)/angles, endpoint=spectral(body.rows[0],u);
    const six=pairs.map(([j,b])=>endpoint[j][b]);
    const delta=collar(body,g,1,u), repaired=add(six,delta);
    for(const [rows,out] of [[six,old],[repaired,next]]) {
      const V=rows[1], U=rows[2], e=dot(V,V)/(W*W)-1, f=dot(V,U)/(W*g.f), a=dot(U,U)/(g.f*g.f)-1;
      out.transverse=Math.max(out.transverse,Math.abs(a));
      out.full=Math.max(out.full,(Math.abs(e+a)+Math.hypot(e-a,2*f))/2);
    }
    for (const v of [1,1-1/64,1-1/32,1-1/16,1-1/8]) {
      collar(body,g,v,u).forEach((r,k)=>correction[k]=Math.max(correction[k],Math.hypot(...r)));
    }
    const inner=collar(body,g,1-1/8,u);
    inner.forEach((r,k)=>transition[k]=Math.max(transition[k],Math.hypot(...r)));
    const rh=support(body.c,g.f,u).rho;
    curvature=Math.max(curvature,1/rh,Math.abs(g.K*rh));
    displaced=Math.max(displaced,Math.hypot(...delta[0]));
  }
  const v=.9375,u=.493, step=1e-5;
  const evalAt=(v,u)=>add(sample(body,v,u),collar(body,g,v,u));
  const central=evalAt(v,u);
  for (const [k,axis,pos] of [[0,'v',3],[1,'u',4],[2,'u',5]]) {
    const s=k===2?2:1;
    const p=evalAt(v+(axis==='v'?step:0),u+(axis==='u'?step:0))[s];
    const m=evalAt(v-(axis==='v'?step:0),u-(axis==='u'?step:0))[s];
    fd[k]=Math.max(...p.map((x,i)=>Math.abs((x-m[i])/(2*step)-central[pos][i])));
  }
  const grip=c=>2*(c[0]/3+c[2]/35);
  return {angles,c:body.c, f:g.f,K:g.K,width:1/8,old,next,correction,transition,
    fd,curvature,displaced,material:grip(body.c)};
}

module.exports={support,analytic,collar,add,sample,fixture};

if (require.main===module) {
  const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
  const body=prefix.build(), sha=observer.coefficientDigest(body);
  if (sha!==prefix.registered) throw Error('outer band coefficient identity');
  console.log(JSON.stringify({coefficientSHA:sha,...fixture(body,Number(process.argv[2]||512))}));
}

'use strict';

const {certifiedBase, makeSharedLatitudeTable} = require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable} = require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');

function vectors(g) {
  const {mul, add, sub, root, sq, div} = g;
  function dot(a, b) {
    return a.map((value, i) => mul(value, b[i])).reduce(add);
  }
  function unit(a) {
    const length = root(a.map(sq).reduce(add));
    return a.map(value => div(value, length));
  }
  function cross(a, b) {
    return a.map((_, i) => sub(mul(a[(i+1)%3], b[(i+2)%3]),
                                mul(a[(i+2)%3], b[(i+1)%3])));
  }
  return {dot, unit, cross};
}

function screwSamples(base, cfg) {
  const {g} = base;
  const {Q, mul, add, sub, trig} = g;
  const {dot, unit, cross} = vectors(g);
  const count = 768;
  const subdivision = 48;
  const shared = makeSharedLatitudeTable(base, count, subdivision);
  const pitch = Q(-245, 1000);
  const table = relativeTongueTable(shared, cfg, ...pitch, count, subdivision, 121, 192);
  const E = unit(table.anchor.T);
  const N = table.anchor.N;
  const axes = [E, N, cross(E, N)];
  const origin = table.anchor.v[0].map((value, i) => sub(value, N[i]));
  const result = [];
  for (let i=0; i<count; i+=3) {
    const latitude = 384*(i+.5)/count;
    if (Math.abs(latitude-242) < 1.2) continue;
    const stations = [0];
    if (latitude > 312.5 && latitude < 346.5) stations.push(60);
    for (const station of stations) {
      const shift = Q(station, 100);
      const angle = mul(table.H.om, shift);
      const cosine = trig(angle, true);
      const sine = trig(angle, false);
      function rotate(p) {
        return [sub(mul(cosine,p[0]),mul(sine,p[1])),
                add(mul(sine,p[0]),mul(cosine,p[1])),p[2]];
      }
      const point = rotate(table.midpoints[i].v[0]);
      point[2] = add(point[2], mul(pitch, shift));
      const normal = rotate(table.midpoints[i].N);
      const relative = point.map((value,j) => sub(value,origin[j]));
      result.push({x: axes.map(e => dot(e,relative)), n: axes.map(e => dot(e,normal))});
    }
  }
  return result;
}

function hemisphereSamples(g) {
  const {I,Q,pi,add,sub,mul,trig} = g;
  const {unit,cross} = vectors(g);
  const O = [I(2),I(0),I(2)];
  const P = [Q(-16,10),Q(2,10),Q(42,10)];
  const u = unit(P.map((value,i) => sub(value,O[i])));
  const v0 = unit([I(0),I(1),I(0)].map((value,i) => sub(value,mul(u[1],u[i]))));
  const v1 = cross(v0,u);
  const v = v0.map((value,i) => add(mul(value,trig(Q(14,100),true)),mul(v1[i],trig(Q(14,100),false))));
  const B = cross(v,u);
  const tilt = mul(pi,Q(-5,180));
  const points = [];
  for (let j=0; j<12; j++) {
    const phase = mul(pi,Q(j,6));
    const n = u.map((value,i) => {
      const equator = add(mul(value,trig(phase,true)),mul(B[i],trig(phase,false)));
      return add(mul(trig(tilt,true),equator),mul(v[i],trig(tilt,false)));
    });
    points.push({x:P.map((value,i) => add(value,n[i])),n});
  }
  return points;
}

function integerBox(vector) {
  const unit = 1000000;
  return vector.map(interval => {
    const low = Math.floor(interval[0]*unit)-1;
    const high = Math.ceil(interval[1]*unit)+1;
    if (!Number.isSafeInteger(low) || !Number.isSafeInteger(high) || Math.max(-low,high)>25000000)
      throw Error('invalid coordinate enclosure');
    return [low,high];
  });
}

function preciseOffset(point, sign) {
  return point.x.map((x,i) => sign>0 ? [x[0]+point.n[i][0],x[1]+point.n[i][1]]
                                    : [x[0]-point.n[i][1],x[1]-point.n[i][0]]);
}

function directionCertificate(screw, cap, screwSign, capSign, threshold=4010, depth=10) {
  const points = screw.concat(cap).map(p => ({x:integerBox(p.x),n:integerBox(p.n)}));
  const top = points.slice(0,screw.length).flatMap(p => [preciseOffset(p,1),preciseOffset(p,-1)]);
  const bottom = points.map((p,i) => preciseOffset(p,i<screw.length ? -screwSign : -capSign));
  const centers = rows => rows.map(row => row.map(v => .5*(v[0]+v[1])));
  const topCenters = centers(top), bottomCenters = centers(bottom);
  const side = 2**depth;
  const squaredThreshold = BigInt(1000*threshold)**2n;
  let visits=0, leaves=0, maximumDepth=0, unresolved=0;

  function witness(rows,ray,sign) {
    let index=0, best=-Infinity;
    for (let i=0; i<rows.length; i++) {
      const p=rows[i];
      const value=sign*(p[0]*ray[0]+p[1]*ray[1]+p[2]*ray[2]);
      if (value>best) {index=i; best=value;}
    }
    return index;
  }

  function visit(face,x0,x1,y0,y1,level) {
    visits++;
    maximumDepth=Math.max(maximumDepth,level);
    function ray(x,y) {
      const e=[0,0,0], axis=face%3;
      e[axis]=face<3 ? side : -side;
      e[(axis+1)%3]=x;
      e[(axis+2)%3]=y;
      return e;
    }
    const center=ray((x0+x1)/2,(y0+y1)/2);
    const upper=top[witness(topCenters,center,1)];
    const lower=bottom[witness(bottomCenters,center,-1)];
    const diff=upper.map((value,i) => [value[0]-lower[i][1],value[1]-lower[i][0]]);
    function cornerPasses(x,y) {
      const e=ray(x,y);
      const projection=e.reduce((sum,z,i) => sum+BigInt(z)*BigInt(diff[i][z>=0?0:1]),0n);
      const normSquared=e.reduce((sum,z) => sum+BigInt(z)**2n,0n);
      return projection>0n && projection**2n>squaredThreshold*normSquared;
    }
    if ([x0,x1].every(x => [y0,y1].every(y => cornerPasses(x,y)))) {
      leaves++;
      return;
    }
    if (level===depth) {unresolved++; return;}
    const xm=(x0+x1)/2, ym=(y0+y1)/2;
    for (const [left,right] of [[x0,xm],[xm,x1]])
      for (const [bottom,top] of [[y0,ym],[ym,y1]])
        visit(face,left,right,bottom,top,level+1);
  }
  for (let face=0; face<6; face++) visit(face,-side,side,-side,side,0);
  return {screwSign,capSign,threshold,visits,leaves,maximumDepth,unresolved};
}

function verify() {
  const {base,cfg}=certifiedBase();
  const screw=screwSamples(base,cfg), cap=hemisphereSamples(base.g), results=[];
  for (const screwSign of [1,-1])
    for (const capSign of [1,-1]) results.push(directionCertificate(screw,cap,screwSign,capSign));
  if (screw.length!==277 || cap.length!==12 || results.some(row=>row.unresolved))
    throw Error('the complete mirror direction certificate did not close');
  return {screw:screw.length,cap:cap.length,results};
}

if (require.main===module) console.log(JSON.stringify(verify(),null,2));
module.exports={screwSamples,hemisphereSamples,directionCertificate,verify};

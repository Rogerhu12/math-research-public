'use strict';

const {certifiedBase, makeSharedLatitudeTable} = require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable} = require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {screwSamples,hemisphereSamples} = require('./r940_exclude_every_reflection_plane_of_a_thick_closed_surface_containing_the_actual_chiral_screw_and_third_pole.js');

function makeFrame(base,cfg) {
  const {g}=base, {Q,add,sub,mul,div,root,sq}=g;
  const count=768, subdivision=48, pitch=Q(-245,1000);
  const shared=makeSharedLatitudeTable(base,count,subdivision);
  const table=relativeTongueTable(shared,cfg,...pitch,count,subdivision,121,192);
  const t=table.anchor, norm=root(t.T.map(sq).reduce(add));
  const E=t.T.map(q=>div(q,norm)), N=t.N;
  const J=E.map((_,i)=>sub(mul(E[(i+1)%3],N[(i+2)%3]),mul(E[(i+2)%3],N[(i+1)%3])));
  const origin=t.v[0].map((q,i)=>sub(q,N[i]));
  const x=table.midpoints[0], y=table.midpoints[count/2];
  const pitchPerRadian=div(pitch,table.H.om);
  const intercept=sub(add(x.v[0][2],y.v[0][2]),mul(pitchPerRadian,add(x.phase,y.phase)));
  return {E,N,J,origin,pitchPerRadian,intercept};
}

function verify() {
  const {base,cfg}=certifiedBase(), {g}=base;
  const {Q,I,mul,add,sub,trig,sq}=g;
  const {E,N,J,origin,pitchPerRadian,intercept}=makeFrame(base,cfg);
  function transform(p,point) {
    return origin.map((o,i)=>[E,N,J].map((v,j)=>mul(p[j],v[i])).reduce(add,point?o:I(0)));
  }
  function dist2(p,q) {return p.map((v,i)=>sq(sub(v,q[i]))).reduce(add);}
  function mid(p) {return p.map(v=>(v[0]+v[1])/2);}
  const old=screwSamples(base,cfg).map(p=>({x:transform(p.x,true),n:transform(p.n,false)}));
  const cap=hemisphereSamples(g).map(p=>transform(p.x,true));
  const R=Q(7,10), upperDiameter=10.001, lowerCenterSeparation=1.399;
  const points=old.map(p=>p.x).concat(cap);
  const plus=old.map(p=>p.x.map((v,i)=>add(v,mul(R,p.n[i]))));
  const minus=old.map(p=>p.x.map((v,i)=>sub(v,mul(R,p.n[i]))));
  const pm=points.map(mid), um=plus.map(mid), vm=minus.map(mid);
  let initialDistanceSquared=0;
  for (const p of old) for (const q of cap)
    initialDistanceSquared=Math.max(initialDistanceSquared,dist2(p.x,q)[0]);
  if (!(initialDistanceSquared>51 && points[0][2][0]>-7 && points[0][2][1]<7 &&
        intercept[0]>-4 && intercept[1]<4 && pitchPerRadian[1]<-.24))
    throw Error('initial diameter or parameter bound');
  let visits=0, diameterLeaves=0, oppositeLeaves=0, unresolved=0, maxDepth=0;
  function visit(lo,hi,depth) {
    visits++; maxDepth=Math.max(maxDepth,depth);
    const tau=I(lo,hi), c=trig(tau,true), s=trig(tau,false), z=add(intercept,mul(pitchPerRadian,tau));
    function H(p) {return [add(mul(c,p[0]),mul(s,p[1])),
                            sub(mul(s,p[0]),mul(c,p[1])),sub(z,p[2])];}
    const angle=(lo+hi)/2, cm=Math.cos(angle), sm=Math.sin(angle), zm=(z[0]+z[1])/2;
    function extremum(left,right,minimum) {
      let best=minimum?Infinity:-Infinity, pair=[0,0];
      for (let j=0;j<right.length;j++) {
        const b=right[j], x=cm*b[0]+sm*b[1], y=sm*b[0]-cm*b[1], zz=zm-b[2];
        for (let i=0;i<left.length;i++) {
          const a=left[i], value=(a[0]-x)**2+(a[1]-y)**2+(a[2]-zz)**2;
          if (minimum?value<best:value>best) {best=value;pair=[i,j];}
        }
      }
      return pair;
    }
    let [i,j]=extremum(pm,pm,false);
    if (dist2(points[i],H(points[j]))[0]>sq(Q(10001,1000))[1]) {diameterLeaves++;return;}
    [i,j]=extremum(um,vm,true);
    if (dist2(plus[i],H(minus[j]))[1]<sq(Q(1399,1000))[0]) {oppositeLeaves++;return;}
    if (depth>=20) {unresolved++;return;}
    visit(lo,angle,depth+1); visit(angle,hi,depth+1);
  }
  visit(-128,128,0);
  if (unresolved) throw Error('uncovered half-turn ranges: '+unresolved);
  return {screw:old.length,cap:cap.length,initialDistanceSquared,pitchPerRadian,intercept,
          upperDiameter,lowerCenterSeparation,visits,diameterLeaves,oppositeLeaves,maxDepth,unresolved};
}

if (require.main===module) console.log(JSON.stringify(verify(),null,2));
module.exports={verify};

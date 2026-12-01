'use strict';

const metric = require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const charts = require('./3f95_short_waist_d2_prefix_six.cjs');

// A Cartesian position. Keep every horizontal component. Over the two flat
// charts height is a prescribed graph of the actual horizontal coordinates.
function window(v,vt,extent) {
  if(v>=extent)return [0,0,0];
  const x=v/extent,s=vt/extent;
  const b=1-x**3*(10+x*(-15+6*x));
  return [b,-30*x*x*(1-x)**2*s,-60*x*(1-x)*(1-2*x)*s*s];
}

function jets(old,j,t,k,outerExtent,innerExtent,center=1.1994,radius=1.05) {
  const c=charts.coordinate(j,t);
  const [h,ht,htt]=c.flat?[1,0,0]:window(c.v,c.vt,c.outer?outerExtent:innerExtent);
  if(h===0&&ht===0&&htt===0)return old;
  const [p,v,u,a,b,d]=old,xy=(A,B)=>A[0]*B[0]+A[1]*B[1];
  const q=c.flat?{F:0,Fv:0,Fw:0}:metric.basic(c.v);
  const sign=j<3?1:-1;
  const graph=[center-1.25*q.F+.5*k*(xy(p,p)-radius*radius),
    -1.25*q.Fv*c.vt+k*xy(p,v),k*xy(p,u),
    -1.25*q.Fw*c.vt*c.vt+k*(xy(v,v)+xy(p,a)),
    k*(xy(v,u)+xy(p,b)),k*(xy(u,u)+xy(p,d))];
  const f=graph.map((x,i)=>sign*x-old[i][2]);
  const z=[h*f[0],h*f[1]+ht*f[0],h*f[2],h*f[3]+2*ht*f[1]+htt*f[0],
           h*f[4]+ht*f[2],h*f[5]];
  return old.map((row,i)=>[row[0],row[1],row[2]+z[i]]);
}

module.exports={jets,window};

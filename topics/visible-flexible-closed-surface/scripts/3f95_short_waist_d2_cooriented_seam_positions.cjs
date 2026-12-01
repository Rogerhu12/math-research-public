'use strict';
const drivers=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const surface=require('./3f95_short_waist_d2_full_complement.cjs');
const physical=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const projected=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
const prices=require('./3f95_short_waist_d2_cooriented_position_prices.cjs');

// Distance is true reference meridian arclength from one released band seam.
const pockets=[[.061,.041],[.130,.079],[.241,.13]];
function shape(s,L,center,width){
  const q=s*(L-s)/(L*center),qd=(1-2*s/L)/center,qdd=-2/(L*center);
  const x=(s-center)/width,exp=Math.exp(-x*x),p=-2*x/width;
  const W=q**3,D=3*q*q*qd,H=6*q*qd*qd+3*q*q*qdd;
  return [W*exp,(D+p*W)*exp,(H+2*p*D+(p*p-2/(width*width))*W)*exp];
}
function getColumns(base){
  const cols=base.slice();
  for(let j=18;j<24;j++)for(let k=0;k<=9;k++)for(let axis=0;axis<3;axis++){
    if((!k&&axis===1)||((j+k+Number(axis===2))%2))continue;
    const ref=base.findIndex(a=>a.k===k&&a.axis===axis);
    if(ref<0)throw Error('missing original Fourier coordinate');
    cols.push({j,k,axis,ref});
  }
  return cols;
}
function extend(D){
  const old=D.cols.length,cols=getColumns(D.cols),radial=new Map(),angular=new Map();
  for(const s of D.data){
    if(!radial.has(s.s)){
      const ps=pockets.map(([c,w])=>[shape(s.s,D.L,c,w),shape(D.L-s.s,D.L,c,w)]);
      const values=s.B.slice();
      for(const {j} of cols.slice(old)){
        const [l,r]=ps[(j-18)>>1],p=j%2?-1:1;
        values.push([l[0]+p*r[0],l[1]-p*r[1],l[2]+p*r[2]]);
      }
      radial.set(s.s,values);
    }
    if(!angular.has(s.theta))angular.set(s.theta,s.A.concat(cols.slice(old).map(z=>s.A[z.ref])));
    s.B=radial.get(s.s);s.A=angular.get(s.theta);
  }
  D.cols=cols;return D;
}
function grids(body,cfg){
  const mk=(n,v,dr,da)=>projected.setup(extend(drivers.mesh(body,n,v,15,dr,da,9,17)),cfg);
  function cut(n,r,off) {
    const lo=.476,hi=body.end,vs=Array.from({length:r},(_,i)=>lo+(hi-lo)*(i+off)/r);
    vs.push(hi,.5319712972085386,.533829010989011,.5341848364888124);
    const opts={...drivers.section(body),angles:n,offset:0,junctions:2,flatSamples:2,chartRadii:[vs,[],[],[],[],vs]};
    const grid=physical.prepare(surface.full(opts),9,17,n);
    grid.data=grid.data.filter(s=>s.chart===0||s.chart===5);
    return projected.setup(extend(grid),cfg);
  }
  return {mk,cut};
}
function nested(grid,old){
  const src=physical.prepare({tables:[],S:1},6,17,8).cols;
  if(src.length!==old.length)throw Error('wrong original actual 180-vector');
  const at=new Map(src.map(({j,k,axis},i)=>[[j,k,axis].join(','),old[i]]));
  return Float64Array.from(grid.cols.map(({j,k,axis})=>at.get([j,k,axis].join(','))??0));
}
function run(body,cfg,parent,count) {
  const G=grids(body,cfg);
  const A=G.mk(66,25,.33,.27),B=G.mk(78,26,.71,.59);
  A.data.push(...G.cut(160,26,.231).data);B.data.push(...G.cut(192,21,.771).data);
  const reg=G.mk(24,9,.08,.19),start=nested(reg,parent);
  return prices.solve(A,B,reg,start,count);
}
module.exports={shape,extend,grids,nested,run};

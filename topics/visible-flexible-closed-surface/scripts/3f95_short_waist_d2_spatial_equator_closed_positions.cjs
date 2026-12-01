'use strict';

// The complete R458 e7c42f complement is retained literally. Only the
// 216-piece 9ac band is replaced. At h=0 its position is the previously
// certified analytic-rim family, including the original fixed diameter.
const input=require('./3f95_root_material_margin_d2_prefix.cjs');
const cap=require('./3f95_short_waist_d2_spatial_support_cauchy.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

function smooth(x){
  if(x<=0)return [0,0,0];if(x>=1)return [1,0,0];
  return [x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)];
}
function paths(n=96,cut=40,amp=.006) {
  const parent=input.build();
  if(observer.coefficientDigest(parent)!==input.registered)throw Error('original band checksum');
  return {parent,amp,states:[0,amp/2,amp].map(a=>cap.build(a,n,216,parent.end,cut,parent.knots))};
}
function phase(ctrl,h,l=.62,r=.875) {
  if(!(h>=0&&h<=Math.PI/2&&l>ctrl.parent.end&&r>l&&r<=1))throw Error('phase or join');
  const k=h<=Math.PI/4?0:1,s=smooth(4*h/Math.PI-k)[0],a=(k+s)*ctrl.amp/2;
  const base=ctrl.parent,states=ctrl.states;
  function value(i,ax,j,m) {
    const x=states[0].rows[i][ax][j][m]||0, y=states[k].rows[i][ax][j][m]||0,z=states[k+1].rows[i][ax][j][m]||0;
    return (y-x)+s*(z-y);
  }
  const Nm=Math.max(base.rows[0][0][0].length,states[0].rows[0][0][0].length);
  const rows=base.rows.map((row,i)=>{
    const [w,p,pp]=smooth((base.knots[i]-l)/(r-l)),dv=p/(r-l),dd=pp/(r-l)**2;
    return row.map((ax,d)=>ax.map((co,j)=>Array.from({length:Nm},(_,m)=>{
      const x=co[m]||0;if(a===0||(!w&&!dv&&!dd))return x;
      const v=value(i,d,0,m);
      if(j===0)return x+w*v;
      const b=value(i,d,1,m);
      if(j===1)return x+w*b+dv*v;
      return x+w*value(i,d,2,m)+2*dv*b+dd*v;
    })));
  });
  return {...base,rows,k,s,cut:Nm-1,a,h,l,r};
}
function observe(body,n=256,radial=2,offset=.37) {
  const result=cap.observe(body,n,radial,offset,5/16);
  delete result.prefixes;
  return {...result,h:body.h,l:body.l,r:body.r};
}
module.exports={paths,phase,observe};
if(require.main===module) {
  const ctrl=paths(Number(process.argv[2]||96),Number(process.argv[3]||40),Number(process.argv[4]||.006));
  for(const t of [0,.19,.313,.5,.731,.9,1])
    console.log(JSON.stringify(observe(phase(ctrl,t*Math.PI/2))));
}

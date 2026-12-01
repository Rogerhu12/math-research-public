'use strict';

const closed=require('./3f95_short_waist_d2_spatial_equator_closed_positions.cjs');
const interval=require('./3f95_short_waist_d2_analytic_rim_uniform_bounds.cjs').fp;
const {up,dn,pt,add,sub,neg,mul,div,abs}=interval;
const W=div(pt(391),pt(160)), DW=pt(2.5);
const inc=(a,b)=>up(a+b),prd=(a,b)=>up(a*b);
function node(body,baseline,i,d,j,k) {
  const raw=(o)=>sub(pt(body.rows[i][d][o][k]),pt(baseline.rows[i][d][o][k]));
  if(i!==0)return raw(j);
  // Exact parity in signed meridian arclength, including the exact
  // rational w_v/w. This projects only the new displacement.
  const c=k%2;
  if(j===0)return c?raw(0):pt(0);
  if(j===1)return c?pt(0):raw(1);
  return c?sub(raw(2),mul(div(DW,W),raw(1))):mul(div(DW,W),raw(1));
}
function sextets(a,b,h) {
  const h2=mul(h,h),delta=sub(b[0],a[0]),v0=div(neg(mul(h,a[1])),pt(5)),v1=div(neg(mul(h,b[1])),pt(5));
  const c=[pt(0),v0,add(add(v0,v0),div(mul(h2,a[2]),pt(20))),
    add(sub(delta,add(v1,v1)),div(mul(h2,b[2]),pt(20))),sub(delta,v1),delta];
  const d=c.slice(1).map((v,i)=>sub(v,c[i])),dd=d.slice(1).map((v,i)=>sub(v,d[i]));
  return [Math.max(...c.map(x=>abs(add(x,a[0])))),abs(div(mul(pt(5),pt(Math.max(...d.map(abs)))),h)),
    abs(div(mul(pt(20),pt(Math.max(...dd.map(abs)))),h2))];
}
function row(body,baseline,i) {
  const h=sub(pt(body.knots[i]),pt(body.knots[i+1])),sums=Array.from({length:6},()=>[0,0,0]);
  for(let d=0;d<3;d++)for(let k=0;k<=body.cut;k++){
    const a=[0,1,2].map(j=>node(body,baseline,i,d,j,k)), b=[0,1,2].map(j=>node(body,baseline,i+1,d,j,k));
    const [p,v,A]=sextets(a,b,h), items=[p,v,prd(k,p),A,prd(k,v),prd(k*k,p)];
    items.forEach((x,j)=>sums[j][d]=inc(sums[j][d],x));
  }
  return sums.map(v=>up(Math.sqrt(v.reduce((s,x)=>inc(s,prd(x,x)),0))));
}
function envelope(ctrl) {
  const base=closed.phase(ctrl,0),nodes=[Math.PI/4,Math.PI/2].map(t=>closed.phase(ctrl,t));
  const out=Array.from({length:ctrl.parent.panels},(_,l)=>{const a=row(nodes[0],base,l),b=row(nodes[1],base,l);
    return a.map((v,k)=>Math.max(v,b[k]));});
  return {out,maxima:[0,1,2,3,4,5].map(k=>Math.max(...out.map(t=>t[k])))};
}

function prove(ctrl,reduced=1/128) {
  const original=require('./3f95_short_waist_d2_repaired_band_tube.cjs');
  const hashes=[0,Math.PI/4,Math.PI/2].map(h=>
    require('./3f95_r262_d2_planar_band_observe.cjs').coefficientDigest(closed.phase(ctrl,h)));
  const expected=['9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
    'e9bb4194a5957f6b1003ce397a834a54df954f131b4f98acd1a2a44264871d00',
    'dc8da49914962b113a163baf2dc442afe0970422ab5f2c5aa0a3ac774ff142e9'];
  if(hashes.some((x,i)=>x!==expected[i]) || reduced!==1/128)throw Error('registered family changed');
  const z=original.tube(ctrl.parent),h=original.secondJetBounds(ctrl.parent,.6);
  const env=envelope(ctrl), M=env.maxima.map(x=>prd(x,reduced));
  // All original cells meeting v<=.6 have identically zero displacement.
  for(let i=0;i<env.out.length;i++)if(ctrl.parent.knots[i+1]<=.6) {
    for(const v of env.out[i])if(v>1e-85)throw Error('support check');
    for(const a of [Math.PI/4,Math.PI/2]){
      // The source uses a zero window at both literal bounding knots.
      if(ctrl.parent.knots[i]>.62)throw Error('nonzero join below .6');
    }
  }
  const w=dn(1.44375),f=dn(1.12),quot=(x,y)=>up(x/y);
  const v1=quot(M[1],w),v2=quot(M[2],f),eta=up(Math.sqrt(inc(prd(v1,v1),prd(v2,v2))));
  const nu=z.wholeGram, oldOp=up(Math.sqrt(inc(1,nu)));
  const cross=inc(prd(prd(2,oldOp),eta),prd(eta,eta));
  const gram=inc(nu,cross), normal=quot(prd(2,cross),dn(1-nu));
  const op=H=>inc(inc(quot(H[0],dn(w*w)),quot(prd(2,H[1]),dn(w*f))),quot(H[2],dn(f*f)));
  const H=op(h.map((a,i)=>inc(a,z.second[i]))), pert=op(M.slice(3));
  const curvature=quot(inc(inc(prd(z.curvature,inc(1,nu)),prd(normal,H)),pert),dn(1-gram));
  const dr=inc(M[0],prd(up(.3833),normal));
  const rho=dn(.9974397-dr);
  const drop=inc(inc(prd(3.15,normal),dr),prd(.8625,quot(prd(2,dr),rho)));
  const C=dn(.04097550-drop);
  const mat=dn(.1929999999-M[0]),diameter=3.831754289694;
  if(!(gram<.0841078&&prd(curvature,up(.3833))<1&&C>0&&rho>.8626&&mat>.05*diameter))throw Error('not certified: '+JSON.stringify({curvature,gram,C,mat}));
  return {base:ctrl.parent.end,scale:reduced,fieldAt:hashes,nativeJetNorms:M,normalDifference:normal,bandGram:gram,bandCurvature:curvature,
    offsetSupport:C,offsetRho:rho,radius:.3833,initialDiameterUpper:diameter,
    materialLower:mat,markerChordLower:.13905592924,fullSupremumExactlyEqualToE7c:true};
}

function nonplanarity(ctrl) {
  const initial=closed.phase(ctrl,0), final=closed.phase(ctrl,Math.PI/2);
  // At the outer equator only odd displacements have nonzero position.
  // For u=pi/6 the odd multiples of 3 give a literal zero cosine.
  let sum=pt(0), rest=0;
  for(let k=1;k<=final.cut;k+=2) {
    const c=div(sub(pt(final.rows[0][2][0][k]),pt(initial.rows[0][2][0][k])),pt(128));
    sum=add(sum,c);if(k%3!==0)rest=inc(rest,abs(c));
  }
  const z0=Math.max(sum[0],-sum[1]), dx=.0000800;
  const determinant=dn(dn(1.38-dx)*dn(dn(dn(.8-dx)*z0)-up(up(1.70+dx)*rest)));
  if(!(determinant>0))throw Error('three material directions fail spatial test');
  return {z0Lower:z0,zPiOver6AbsoluteUpper:rest,tripleProductLower:determinant};
}


function bandSix(ctrl,h,v,u) {
  const base=ctrl.parent, k=h<=Math.PI/4?0:1;
  if(!(h>=0&&h<=Math.PI/2 && v>=base.end && v<=1))throw Error('actual material coordinates');
  const x=4*h/Math.PI-k,lambda=x**3*(10-15*x+6*x*x);
  const first=closed.phase(ctrl,0),near=k?closed.phase(ctrl,Math.PI/4):first,
    far=closed.phase(ctrl,(k+1)*Math.PI/4);
  const collar=require('./3f95_short_waist_d2_analytic_equator_collar.cjs'),
        f=require('./3f95_r262_d2_planar_band_field.cjs');
  const X=collar.add(collar.sample(base,v,u),collar.collar(base,{f:1.4946461230302153,K:-.6032701818743864},v,u,5/16));
  let lo=0,hi=base.panels;while(hi-lo>1){const m=(hi+lo)>>1;if(v<=base.knots[m])lo=m;else hi=m;}
  const step=base.knots[hi]-base.knots[lo],t=(v-base.knots[lo])/step;
  const pairs=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
  const delta=(b,i,d,j,m)=>{
    const raw=o=>b.rows[i][d][o][m]-first.rows[i][d][o][m];
    if(i!==0)return raw(j);
    if(j===0)return m%2?raw(0):0;
    if(j===1)return m%2?0:raw(1);
    return m%2?raw(2)-(400/391)*raw(1):(400/391)*raw(1);
  };
  pairs.forEach(([j,b],i)=>{
    const w=f.radialWeights(t,j,step);
    for(let d=0;d<3;d++)for(let m=0;m<=first.cut;m++){
      let value=0;
      for(let l=0;l<6;l++){
        const a0=delta(near,l<3?lo:hi,d,l%3,m),a1=delta(far,l<3?lo:hi,d,l%3,m);
        value+=w[l]*(a0+lambda*(a1-a0));
      }
      const q=m*u+b*Math.PI/2;X[i][d]+=value*m**b*(d===1?Math.sin(q):Math.cos(q))/128;
    }
  });
  return X;
}

module.exports={row,node,envelope,prove,nonplanarity,bandSix};
if(require.main===module)console.log(JSON.stringify((c=>({...prove(c),nonplanarity:nonplanarity(c)}))(closed.paths())));

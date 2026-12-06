"use strict";

/*
 * Curvature-balanced S4 shoulder. Each trapezoid's two ramps, central piece,
 * shelves, and terminal flat portion have independent collocation intervals.
 * Requires only the sibling larger_s4_cap_lobatto.js and Node 18+.
 * node larger_s4_balanced.js fixed .0664045 20 .5804827337038532
 * node larger_s4_balanced.js fixed .0814045 20 .5824381254228663
 * node larger_s4_balanced.js select .11 5
 * Each fixed run first seeds a nearby selected-dip projected solution. Once
 * frozen, every cap Dirichlet coefficient is solved for on the identical
 * metric. The output contains sampled fields and the raw S4 seam residual.
 */
const {paraStatic,paraSeed,bvpSolve,paraInspect,paraWorld,interpolateStations} =
  require("./larger_s4_cap_lobatto.js");
const k=.20309123950353355;

function balancedMeridian(k,dip,N){
  const e=.14653648256515195,peak=1.2412052607035156,ai=Math.atan(k),terminal=.01907685119748322;
  const arcs=[],pieces=[];
  let angle=ai,r=1;
  function leg(end,W,startSlope=0){
    let old=angle,rate=((end-old)/W-.5*e*startSlope)/(1-e);
    function part(w,a0,v0,v1){
      if(w<=0)return;
      pieces.push([w,a0,v0,v1]);
    }
    part(W*e,old,startSlope,rate);
    let mid=old+.5*W*e*(startSlope+rate);
    part(W*(1-2*e),mid,rate,rate);
    part(W*e,mid+W*(1-2*e)*rate,rate,0);
    angle=end;
  }
  function flat(W){
    pieces.push([W,angle,0,0]);
  }
  leg(peak,2.4368918555275285,k/(1+k*k)**1.5);
  flat(.01828122600956348);
  leg(dip,3.1854734091380865);
  flat(1.0818973016731828);
  leg(Math.PI/2,2.6688022034989265);
  flat(terminal);
  for(let [w,a,v0,v1] of pieces){
    let rows=[],at=t=>a+w*(v0*t+.5*(v1-v0)*t*t);
    for(let i=0;i<=2*N;i++){
      let x=i/(2*N),alpha=at(x),da=v0+(v1-v0)*x;
      if(i)r+=w/(12*N)*(Math.cos(at(x-.5/N))+4*Math.cos(at(x-.25/N))+Math.cos(alpha));
      rows.push([w/N,r,-Math.cos(alpha),Math.sin(alpha)*da/r,alpha]);
    }
    arcs.push(rows);
  }
  return arcs;
}

function diagnostic(cfg, solution, dip, mu, print) {
  const sub=cfg.fixed?5:4;
  const angles=cfg.fixed?Math.max(120,8*cfg.j):64;
  print({fixed:cfg.fixed,j:cfg.j,N:cfg.N,nr:cfg.nr,dip,mu,
    max:solution.max, ...paraInspect(cfg,solution),
    ...paraWorld(cfg,solution,k,sub,angles,dip)});
}

function selected(target, j, print) {
  const N=8, nr=5;
  let mu=.01, step=.004, prior, last;
  for(let trial=0; trial<120; trial++){
    const amp=k*Math.sinh(mu)/2;
    const cfg=paraStatic(j,nr,N,k,amp,false,balancedMeridian);
    let seed=last||paraSeed(cfg,k,.5766948211827684);
    if(last && prior){
      const r=(mu-last.mu)/(last.mu-prior.mu);
      seed={Y:last.Y.map((row,i)=>row.map((v,u)=>v+r*(v-prior.Y[i][u]))),
        p:last.p.map((v,i)=>v+r*(v-prior.p[i]))};
    }
    let result;
    try {result=bvpSolve(cfg,seed.Y,seed.p,2e-11);}
    catch(err){
      step*=.5;
      if(!last || step<.00006)throw err;
      mu=Math.min(target,last.mu+step);
      continue;
    }
    prior=last;last={...result,amp,mu,j,N};
    if(print)diagnostic(cfg,last,last.p[0],mu,print);
    if(mu===target)return last;
    step=Math.min(.015,step*1.45);
    mu=Math.min(target,mu+step);
  }
  throw Error("selected continuation step limit reached");
}

const levels=[[7,8,5],[8,10,6],[9,12,6],[10,14,6],[11,16,6],[12,18,7],
  [13,20,7],[14,22,7],[15,24,7],[16,28,8],[17,32,8],[18,36,8],
  [19,40,8],[20,44,8],[21,48,8],[22,52,9],[23,56,9],[24,60,9],
  [25,66,9],[26,72,9],[27,80,9],[28,90,9],[29,102,9],[30,114,9]];

function fixed(mu, lastOrder, dip, print) {
  if(!Number.isInteger(lastOrder)||lastOrder<7||lastOrder>levels.at(-1)[0])throw Error("unsupported fixed angular order");
  const s=selected(mu,7);
  dip ??= s.p[0];
  let Y=s.Y, p=[s.amp,...s.p.slice(1)];
  let old=paraStatic(7,5,8,k,dip,true,balancedMeridian);
  for(const [j,N,nr] of levels){
    if(N!==old.N)Y=interpolateStations(Y,old,old.prep(p),old.N,N);
    if(j>old.j){
      Y=Y.map(row=>[...row.slice(0,old.j+1),0,...row.slice(old.j+1),0]);
      p=[...p,0];
    }
    const cfg=paraStatic(j,nr,N,k,dip,true,balancedMeridian);
    const sol=bvpSolve(cfg,Y,p,2e-12);
    diagnostic(cfg,sol,dip,Math.asinh(2*sol.p[0]/k),print);
    Y=sol.Y;p=sol.p;old=cfg;
    if(j===lastOrder)return;
  }
}
if(require.main===module){
  const [mode="fixed",amp=".0664045",order,dip]=process.argv.slice(2);
  const mu=Number(amp), print=x=>console.log(JSON.stringify(x));
  if(!(mu>=.01&&mu<.8))throw Error("invalid log stretch");
  if(mode==="fixed")fixed(mu,Number(order??"20"),dip===undefined?undefined:Number(dip),print);
  else if(mode==="select")selected(mu,Number(order??"3"),print);
  else throw Error("expected fixed or select");
}
module.exports={balancedMeridian,fixed,selected};
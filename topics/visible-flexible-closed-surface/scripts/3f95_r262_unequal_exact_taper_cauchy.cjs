"use strict";
// The square-root schedule is used only for the new position. The 48 target phases remain original.
function schedule(t) {
  const R=.673,mu=.02,s=Math.sin(t),c=Math.cos(t);
  const a=Math.sqrt(R*R-mu*mu*c*c),eta=.04+(Math.PI/2-.08)*(1-c)/2;
  return [c,Math.hypot(s,mu*c),a*Math.sin(eta),-a*Math.cos(eta)];
}
function codazzi({M,N,My,Ny,D,Dy,Gamma}) {
  if(N===0)throw Error("characteristic transverse curve");
  // D is intrinsic K det g; Gamma[j][k][a] stores Christoffel Gamma^a_jk.
  const L=(D+M*M)/N,Ly=(Dy+2*M*My-L*Ny)/N;
  const bx=[L,M],by=[M,N],dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
  return {L,Mx:Ly+dot(Gamma[0][0],by)-dot(Gamma[0][1],bx),
            Nx:My+dot(Gamma[0][1],by)-dot(Gamma[1][1],bx)};
}
function build(source) {
  const old="const slip=(1-Math.cos(t))/40,c=cosines(t,slip);",next="const c=schedule(t);";
  if(source.split(old).length!==2)throw Error("original position root source");
  const mod={};Function("module","require","schedule",source.replace(old,next))(mod,undefined,schedule);
  const proof=Function(source.replace(/if\(typeof module[\s\S]*$/,"")+String.raw`
    { const mu=q(1,50),ang=q(1,25),W=q(97,10000),rise=q(119,250),soft=q(3,200),R=q(673,1000),T=q(203,5000);
    const O=q(1),eps=q(1,4000),c=O.minus(T.times(T).over(q(2))),Bmin=rise.times(q(4)).times(q(6,25)).times(q(19,25));
    const Rmin=R.minus(mu.times(mu).over(R)),smin=ang.minus(ang.times(ang).times(ang).over(q(6))),cmin=O.minus(ang.times(ang).over(q(2)));
    const S2=O.plus(R.times(R)).over(q(4)),d=T.times(T).times(S2).over(q(2).times(c)),b=d.over(Bmin);
    const Delta=T.times(T).times(T).times(T).times(S2).times(O.plus(d)).over(q(24).times(c).times(Bmin));
    const S=mu.plus(R.minus(Rmin.times(cmin.minus(ang)))).plus(q(3).times(eps));
    const hi=O.plus(eps),lo=O.minus(eps),slope=T.over(rise.times(O.minus(soft)).times(W));
    const nFloor=slope.times(lo).times(mu),k0=slope.times(hi).times(R).times(ang),kpi=slope.times(lo).times(Rmin).times(cmin).over(O.plus(b));
    const cube=x=>x.times(x).times(x);
    // Euclidean displacement <= |dY|+|dZ|. 0.5*Delta each from half of grip packet,
    // then R*T*Delta for the three complete old outer packets at each end phase.
    const drift=W.times(Delta.times(O.plus(R.times(T))).plus(O.plus(b).times(T).times(S)).plus(O.plus(b).times(cube(T)).times(cube(hi).plus(O)).over(q(2))));
    const transverseCoverage=q(3,4).times(q(2)).times(q(46,100));
    if(!mu.less(Rmin.times(smin))||!q(17,100).less(nFloor)||!k0.less(q(25,100))||!q(59,10).less(kpi)||!S.less(q(1,20))||!drift.less(q(21,1000000))||!q(689,1000).less(transverseCoverage))throw Error("exact schedule bounds");
    return Object.fromEntries(Object.entries({min_IIyy_abs:nFloor,first_third_packet_k_upper:k0,terminal_third_packet_k_lower:kpi,grip_endpoint_drift:drift,covered_transverse_fraction:transverseCoverage}).map(([k,v])=>[k,v.number()]));
  } `)();
  return {proof,profile:mod.exports.profile};
}
function main(source) {
  const s=.29,v=Math.cos(s),w=Math.sin(s),Gamma=[[[0,0],[0,-w/v]],[[0,-w/v],[v*w,0]]];
  const test=codazzi({M:0,N:v*v,My:0,Ny:0,D:v*v,Dy:0,Gamma});
  if(Math.abs(test.Mx)>1e-15||Math.abs(test.Nx+2*w*v)>1e-15||test.L!==1)throw Error("unit sphere Codazzi sign");
  const b=build(source),p=b.profile(32),ph=Array.from({length:49},(_,j)=>p.solve(j*Math.PI/48));
  const t0=p.jets(0,.111,.0097*2.25),t1=p.jets(Math.PI,.111,.0097*2.25);
  return {bounds:b.proof,root_observed:[Math.min(...ph.map(v=>v.beta)),Math.max(...ph.map(v=>v.beta))],third_tangents:[t0.U,t1.U],sphere_signs:test};
}
if(typeof module!=="undefined")module.exports={schedule,codazzi,build,main};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("fs"),path=require("path"),crypto=require("crypto"),s=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_grip_preserved_strip.cjs"),"utf8");
  if(crypto.createHash("sha256").update(s).digest("hex")!=="8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5")throw Error("reference integrals");
  console.log(JSON.stringify(main(s)));
}

'use strict';
// Directed equatorial shape operator for the moving finite Fourier curve.
const G=require('./3f95_strong_waist_equatorial_target_and_increments.cjs');
const {scale:S,frac:F,add,sub,mul,div,sqr,sqrt,times}=G.V;
const zero=F(0),one=F(1),piHigh=F(355,113);
const absI=x=>[x[0]>=0n?x[0]:x[1]<=0n?-x[1]:0n,G.absup(x)];
function data(R,K,m,tanHalf,y) {
 const z2=sqr(tanHalf),den=add(one,z2);
 const cos=div(sub(one,z2),den),sin=div(times(2,tanHalf),den);
 const a=sub(F(m-1),times(m,cos)),d=times(m,sin),q=add(sqr(a),mul(sqr(d),y));
 const curvature=div(sqrt(q),R);
 const torsion2=mul(div(mul(sqr(d),sub(one,y)),sqr(R)),sqr(add(one,div(times(m-1,a),q))));
 const L=div(add(K,torsion2),curvature);
 const root=div(add(absI(add(curvature,L)),sqrt(add(sqr(sub(curvature,L)),times(4,torsion2)))),F(2));
 return {curvature,torsion:sqrt(torsion2),root,L};
}
function run(g=G.run(65536),N=256,M=128){
 const {R,K}=g;
 let Kmax=0n,cmax=0n,cmin=2n*S,taumax=0n;
 for(let i=0;i<N;i++) for(let j=0;j<M;j++){
  const z=[F(2*i,15*N)[0],F(2*(i+1),15*N)[1]],y=[F(j,M)[0],F(j+1,M)[1]];
  const f=data(R,K,3,z,y);
  Kmax=Kmax>f.root[1]?Kmax:f.root[1];
  cmax=cmax>f.curvature[1]?cmax:f.curvature[1];
  cmin=cmin<f.curvature[0]?cmin:f.curvature[0];
  taumax=taumax>f.torsion[1]?taumax:f.torsion[1];
 }
 const ring=mul([cmin,cmax],sqr(div(piHigh,times(2,F(221,229)))));
 const H=mul(F(30,229),R),projected=mul(R,add(F(225,229),F(4,5*229)));
 const m4=data(R,K,4,F(1,5),zero);
 if(cmin<=F(1,2)[1]||Kmax>=F(2)[0]||ring[1]>=F(5,2)[0]||H[0]<=F(19,100)[1]||projected[0]<=times(2,H)[1]||m4.torsion[0]<=F(3)[1])throw Error('shape or support gate unresolved');
 return {R,K,H,projected,cmin:[cmin,cmin],cmax:[cmax,cmax],taumax:[taumax,taumax],Kmax:[Kmax,Kmax],ring,m4_torsion:m4.torsion};
}
module.exports={data,run};
if(require.main===module){const out=run();console.log(JSON.stringify(Object.fromEntries(Object.entries(out).map(([k,x])=>[k,x.map(String)]))));}

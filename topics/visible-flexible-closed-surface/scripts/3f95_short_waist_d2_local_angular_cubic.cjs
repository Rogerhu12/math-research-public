'use strict';
const gram=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs');
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const cubic=require('./3f95_short_waist_d2_cubic_angular_bound.cjs');
const graph=gram.geometry.graph;

// Bound the angular degree of either signed comparison matrix at one
// fixed meridional coordinate. Differentiating meridionally preserves the
// angular degree. The separately enclosed Taylor remainder and fixed
// height-marker terms are charged after this finite-polynomial estimate.
function comparisonDegree(o,j,i,l,r) {
 const geometry=o.spans[j-3][i].p, orders=geometry.map(a=>a.length-1);
 if(orders.length!==3||orders.some(k=>!Number.isSafeInteger(k)||k<0||k>40)||!Number.isSafeInteger(o.chart.M)||o.chart.M<0||o.chart.M>40||o.physical.some(a=>!Number.isSafeInteger(a.M)||a.M<0||a.M>40))throw Error('unverified Fourier representation');
 const g=graph(j,[l,r]),off=g.w[0]===0&&g.w[1]===0;
 const horizontal=Math.max(orders[0],orders[1]);
 const native=off?Math.max(...orders):Math.max(...orders,2*horizontal);
 const position=Math.max(native,...o.physical.map(a=>a.M));
 return Math.max(2*position,3*o.chart.M);
}

function localPolynomial(nodes,cubic,I,subdivisions=4){
 if (![1,2,4,8].includes(subdivisions)) throw Error('subdivision count must be a small power of two');
 const half=nodes.length-1, reflected=row=>[row[0],I.neg(row[1]),row[2]];
 const at=i=>i<0?reflected(nodes[-i]):i>half?reflected(nodes[2*half-i]):nodes[i];
 const differences=nodes.map((row,i)=>row.map((value,j)=>I.sub(I.add(at(i-1)[j],at(i+1)[j]),I.scale(2,value))));
 const downBends=differences.map(row=>Math.max(0,cubic.directional(row.map(I.neg))));
 let out=-Infinity;
 const weights=Array.from({length:subdivisions-1},(_,s)=>{const t=(s+1)/subdivisions, h=t*(1-t);return [t,I.div(I.c(h*(2-t)),6),I.div(I.c(h*(1+t)),6)];});
 for(let i=0;i<half;i++){
   const left=at(i),right=at(i+1),d0=differences[i],d1=differences[i+1];
   let peak=Math.max(cubic.directional(left),cubic.directional(right));
   for(const [t,w0,w1] of weights){
     const row=left.map((a,j)=>I.sub(I.add(I.scale(1-t,a),I.scale(t,right[j])),I.add(I.mul(w0,d0[j]),I.mul(w1,d1[j]))));
     peak=Math.max(peak,cubic.directional(row));
   }
   out=Math.max(out,I.ua(peak,I.um(1/(8*subdivisions**2),Math.max(downBends[i],downBends[i+1]))));
 }
 return out;
}

function angularBound(nodes,degree) {
 const result=cubic.cubicAngularBound(nodes,degree);
 const subcell=I.ua(localPolynomial(nodes,cubic,I),result.remainder);
 return {...result,upper:Math.min(result.upper,subcell),subcell};
}

const {c,add,sub,scale,abs,um,ua,up,sqrtLo,sqrtUp,one,zero}=I;
const {rawRows,groupCoefficients,intervalDiv}=gram.geometry;

function bound(o,j,i,l,r,goal) {
  const mid = (l+r)*.5;
  const center = rawRows(o,j,i,mid,mid,false), whole = rawRows(o,j,i,l,r,true), z = whole.z;
  const radius = um(z.w[1],up(Math.max(mid-l,r-mid)));
  const f = [sqrtLo(z.g[0]),sqrtUp(z.g[1])];
  const results = [-1,1].map(sign => {
    const nodes = center.out.map((m,k) => {
      const d = whole.out[k];
      return [0,1,2].map(row => {
        const base = row === 0 ? one : row === 1 ? zero : m[6];
        const db = row === 2 ? d[6] : zero;
        const value = sub(scale(sign,sub(m[row],m[row+3])),scale(goal,sub(m[row+3],base)));
        const slope = sub(scale(sign,sub(d[row],d[row+3])),scale(goal,sub(d[row+3],db)));
        const rho = um(radius,abs(slope)), box = add(value,[-rho,rho]);
        return row === 0 ? box : intervalDiv(box,row === 1 ? f : z.g);
      });
    });
    return angularBound(nodes,comparisonDegree(o,j,i,l,r));
  });
  const coeff = groupCoefficients(o.chart,z,true);
  const magnitude = a => a.reduce((v,b) => ua(v,abs(b)),0);
  const shift = magnitude(coeff[0][0]), uq = magnitude(coeff[1][1]);
  const uu = coeff[1][0].reduce((v,b,k) => ua(v,um(k,abs(b))),1);
  const remainder = um(.5,um(o.gqq,um(um(shift,shift),ua(um(uq,uq),up(um(uu,uu)/z.g[0])))));
  return {score:ua(Math.max(...results.map(r=>r.upper)),um(ua(1,goal),remainder)),results,remainder};
}

function install(){
 const physical=require('./3f95_short_waist_d2_cubic_marked_gram.cjs');
 physical.bound=bound;
}
module.exports={comparisonDegree,localPolynomial,angularBound,bound,install};
if(process.env.R395_SUBCELL_ANGLE==='1')install();

if(require.main===module){
 const [dir]=process.argv.slice(2),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 if(!dir||process.env.R395_SUBCELL_ANGLE==='1')throw Error('run the comparison without the preload');
 const nativeId='d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2';
 const mapId='f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1';
 const physicalId='6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1';
 const bytes=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
 const read=k=>JSON.parse(fs.readFileSync(path.join(dir,k)));
 const map=read('new-chart.json'),pos=read('new-physical.json');
 if(map.parent!==nativeId||map.controls!==mapId||bytes(map.coefficients)!==mapId||map.chart_length!==2.282881076306275||
    pos.parent!==nativeId||pos.material!==mapId||pos.controls!==physicalId||bytes(pos.coefficients)!==physicalId)throw Error('different three-chart field');
 const field=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs').readField(path.join(dir,'canonical-rim'),nativeId);
 const original=require('./3f95_short_waist_d2_cubic_marked_gram.cjs');
 const o=original.create(field,[{R:30,M:12,c:pos.coefficients}],{R:13,M:6,c:map.coefficients,length:map.chart_length},1024,256);
 const cells=[];
 for(const [j,t] of [[3,.28],[3,.655],[4,.4],[5,.549],[5,.555]]){
   const r=t+2**-17,i=o.spans[j-3].findIndex(s=>s.a<=t&&r<=s.b);
   if(i<0)throw Error('test crossed a native radial span');
   const old=original.bound(o,j,i,t,r,.1),current=bound(o,j,i,t,r,.1);
   if(!(current.score<=old.score))throw Error('score increased');
   cells.push({j,t,r,degree:comparisonDegree(o,j,i,t,r),old:old.score,refined:current.score});
 }
 console.log(JSON.stringify({native:nativeId,physical:physicalId,material:mapId,cells}));
}

'use strict';

const I=require('./3f95_r262_binary_interval.cjs');
const Z=I.rat(0), ONE=I.rat(1), HALF=I.rat(1,2), TWO=I.rat(2);
const chooseRows=[[1n]];
function choose(n,k){
  if(k<0 || k>n)return 0n;
  while(chooseRows.length<=n){
    const last=chooseRows[chooseRows.length-1];
    chooseRows.push(Array.from({length:last.length+1},(_,j)=>(last[j]||0n)+(last[j-1]||0n)));
  }
  return chooseRows[n][k];
}
const tables=new Map();
function binomialWeights(p,q){
  const key=p+','+q;
  if(tables.has(key))return tables.get(key);
  const result=Array.from({length:p+q+1},(_,k)=>{
    const entries=[];
    for(let i=Math.max(0,k-q);i<=Math.min(p,k);i++){
      const j=k-i;
      entries.push([i,j,I.rat(choose(p,i)*choose(q,j),choose(p+q,k))]);
    }
    return entries;
  });
  tables.set(key,result);return result;
}
function product(a,b,bilinear,size){
  return binomialWeights(a.length-1,b.length-1).map(entries=>{
    const result=Array.from({length:size},()=>Z);
    for(const [i,j,w] of entries){
      const v=bilinear(a[i],b[j]);
      for(let k=0;k<size;k++)result[k]=I.add(result[k],I.mul(w,v[k]));
    }
    return result;
  });
}
function elevate(controls,degree){
  if(degree===controls.length-1)return controls;
  if(degree<controls.length-1)throw Error('cannot discard time coefficients');
  return product(controls,Array(degree+2-controls.length).fill(ONE),(v)=>v,controls[0].length);
}
function mixedForm(a,d){
  const av=a.slice(0,3),au=a.slice(3,6),dv=d.slice(0,3),du=d.slice(3,6);
  return [I.mul(TWO,I.dot(av,dv)),I.add(I.dot(av,du),I.dot(au,dv)),I.mul(TWO,I.dot(au,du))];
}
// mean=(Jcurrent+Jreference)/2, displacement=Jcurrent-Jreference.
// Inputs represent the full coherent jets. If both contain a large common
// tensor, form displacement before interval evaluation of that tensor.
function gramDifference(mean,displacement){
  if(!mean.length||!displacement.length||
     [...mean,...displacement].some(x=>x.length!==6))throw Error('two three-vector tangents required');
  return product(mean,displacement,mixedForm,3);
}
function signedTimeGate(difference,referenceGram,eps){
  if(eps[0]<0n)throw Error('nonnegative target required');
  const degree=Math.max(difference.length,referenceGram.length)-1;
  const d=elevate(difference,degree),g=elevate(referenceGram,degree);
  let minimum=null;
  for(let i=0;i<=degree;i++)for(const sign of [-1,1]){
    const m=g[i].map((a,j)=>I.sub(I.mul(eps,a),I.mul(I.rat(sign),d[i][j])));
    const det=I.sub(I.mul(m[0],m[2]),I.sq(m[1]));
    const low=[m[0][0],m[2][0],det[0]].reduce((a,b)=>a<b?a:b);
    if(minimum===null||low<minimum)minimum=low;
  }
  return {both_signs_positive:minimum>0n,minimum_sylvester_lower:minimum,degree};
}
function halves(controls){
  let p=controls.slice();const l=[p[0]],r=[p[p.length-1]];
  while(p.length>1){
    p=p.slice(0,-1).map((v,i)=>v.map((x,j)=>I.mul(HALF,I.add(x,p[i+1][j]))));
    l.push(p[0]);r.push(p[p.length-1]);
  }
  return [l,r.reverse()];
}

function fixture(){
  const q=I.rat;
  const x=[q(1)[0],q(101,100)[1]],reference=[x,Z,Z,Z,ONE,Z];
  const displacement=Array.from({length:17},(_,i)=>Array.from({length:6},(_,j)=>
    q(i===0?0:((i*(j+3)+7*j)%23)-11,1000000)));
  const mean=displacement.map(row=>row.map((v,j)=>I.add(reference[j],I.mul(HALF,v))));
  const originalGram=[[I.sq(x),Z,ONE]];
  const small=gramDifference(mean,displacement);
  // Artificial elevation to 32 produces degree 64. Its middle binomial
  // cannot be represented as an exact binary64 integer.
  const big=gramDifference(elevate(mean,32),elevate(displacement,32));
  const epsilon=q(1,20000),g1=signedTimeGate(small,originalGram,epsilon);
  const g2=signedTimeGate(big,originalGram,epsilon);
  if(!g1.both_signs_positive||!g2.both_signs_positive)throw Error('signed gate');
  const both=halves(small);
  const evalAt=(a,t)=>{
    const left=I.sub(ONE,t);
    while(a.length>1)a=a.slice(0,-1).map((v,i)=>v.map((z,j)=>I.add(I.mul(left,z),I.mul(t,a[i+1][j]))));
    return a[0];
  };
  const form=a=>[I.dot(a.slice(0,3),a.slice(0,3)),I.dot(a.slice(0,3),a.slice(3)),I.dot(a.slice(3),a.slice(3))];
  let checked=0;
  for(const actualX of [q(1),q(201,200),q(101,100)])for(let j=0;j<=16;j++){
    const t=q(j,16),base=[actualX,Z,Z,Z,ONE,Z],d=evalAt(displacement,t);
    const actual=form(base.map((v,i)=>I.add(v,d[i]))).map((v,i)=>I.sub(v,form(base)[i]));
    const boxes=[evalAt(small,t),evalAt(big,t),evalAt(both[j<=8?0:1],q(j<=8?j:j-8,8))];
    for(const box of boxes)for(let i=0;i<3;i++){
      if(box[i][0]>actual[i][1]||actual[i][0]>box[i][1])throw Error('direct two-form comparison');
      checked++;
    }
  }
  const example=displacement[1],naive=I.sub(I.sq(I.add(x,example[0])),I.sq(x));
  if(naive[1]<q(1,100)[0])throw Error('common tensor example was not broad');
  return {time_degrees:[g1.degree,g2.degree],independent_scalar_comparisons:checked,
    all_signed_target:0.00005,unsubtracted_common_term_width_above:0.01,
    production_fields_certified:0};
}

module.exports={product,elevate,gramDifference,signedTimeGate,halves,fixture};
if(require.main===module)console.log(JSON.stringify(fixture()));

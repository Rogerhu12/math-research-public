'use strict';
const I=require('./3f95_r262_binary_interval.cjs');
const A=require('./3f95_root_complete_correction_interval.cjs');
function run(){

function gcd(a,b){a=a<0n?-a:a;while(b){const q=a%b;a=b;b=q;}return a;}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
const exactControl=i=>Q((i*71+19)%127-63,1n<<24n);
const c=Array.from({length:1512},(_,i)=>Number(exactControl(i)[0])/Number(exactControl(i)[1]));
const field={spans:12,modes:3,time_degree:5,rotation_rate:1,phase_end:Math.PI/3,coefficients:c};
const f=A.make(field),n=12,m=3;
function exactAt(q,time=Q(0)){
  const choose=(n,k)=>{let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v;};
  const power=(a,n)=>{let v=Q(1);for(let k=0;k<n;k++)v=mul(v,a);return v;};
  const temporal=Array.from({length:6},(_,l)=>{let v=Q(0);for(let k=0;k<=l;k++)v=add(v,mul(Q((l-k)%2?-1:1),mul(Q(choose(l,k)*choose(l+k,k)),power(time,k))));return v;});
  while(cmp(q,Q(0))<0)q=add(q,Q(1));
  while(cmp(q,Q(1))>=0)q=sub(q,Q(1));
  const cache=new Map(),t=j=>Q(j-5,n);
  function basis(j,p,d){
    const key=[j,p,d].join(',');if(cache.has(key))return cache.get(key);
    let v;
    if(d>p)v=Q(0);
    else if(d>0)v=sub(mul(div(Q(p),sub(t(j+p),t(j))),basis(j,p-1,d-1)),
                        mul(div(Q(p),sub(t(j+p+1),t(j+1))),basis(j+1,p-1,d-1)));
    else if(p===0)v=Q(cmp(q,t(j))>=0&&cmp(q,t(j+1))<0?1:0);
    else v=add(mul(div(sub(q,t(j)),sub(t(j+p),t(j))),basis(j,p-1,0)),
                    mul(div(sub(t(j+p+1),q),sub(t(j+p+1),t(j+1))),basis(j+1,p-1,0)));
    cache.set(key,v);return v;
  }
  const dq=Array.from({length:3},()=>Array.from({length:3},()=>[Q(0),Q(0),Q(0)]));
  for(let order=0;order<3;order++)for(let aorder=0;aorder<3;aorder++)
    for(let l=0;l<6;l++)for(let j=0;j<n+5;j++)for(let a=0;a<7;a++)for(let xyz=0;xyz<3;xyz++){
      let angular=0;
      if(a===0)angular=aorder===0?1:0;
      else if(a<=m)angular=aorder===0?1:aorder===1?0:-a*a;
      else angular=aorder===1?a-m:0;
      if(!angular)continue;
      const i=(((l*n+j%n)*7+a)*3+xyz);
      dq[order][aorder][xyz]=add(dq[order][aorder][xyz],
          mul(exactControl(i),mul(mul(temporal[l],Q(angular)),basis(j,5,order))));
    }
  const sc=(v,x)=>v.map(a=>mul(a,x)),va=(v,w)=>v.map((a,i)=>add(a,w[i]));
  return[dq[0][0],sc(dq[1][0],Q(1,3)),dq[0][1],
     va(sc(dq[2][0],Q(1,9)),sc(dq[1][0],Q(-1,11))),
     sc(dq[1][1],Q(1,3)),dq[0][2]];
}
function contains(i,q){return i[0]*q[1]<=q[0]*I.S&&q[0]*I.S<=i[1]*q[1];}
const exactInterval=q=>I.rat(q[0],q[1]);
const points=[Q(0),Q(1,7),Q(5,12),Q(1),Q(-1,12),Q(1,12),Q(7,12),Q(11,12)];
let comparisons=0,maxPointWidth=0,cellCrossings=0;
for(const q of points){
 const v=f.six([exactInterval(q),I.rat(1,3),I.rat(-1,11)],I.rat(0),I.rat(0));
 const e=exactAt(q);cellCrossings+=v.cells>1?1:0;
 for(let j=0;j<6;j++)for(let k=0;k<3;k++){
   if(!contains(v.world[j][k],e[j][k]))throw Error('exact independent Cox-de Boor disagreement '+JSON.stringify([q.map(String),j,k]));
   maxPointWidth=Math.max(maxPointWidth,Number(v.world[j][k][1]-v.world[j][k][0])/Number(I.S));comparisons++;
 }
}
const box=f.six([[I.rat(1,14)[0],I.rat(1,6)[1]],I.rat(1,3),I.rat(-1,11)],I.rat(0),I.rat(0));
for(let k=0;k<=30;k++){
 const q=add(Q(1,14),mul(Q(k,30),sub(Q(1,6),Q(1,14)))),e=exactAt(q);
 for(let j=0;j<6;j++)for(let xyz=0;xyz<3;xyz++){
   if(!contains(box.world[j][xyz],e[j][xyz]))throw Error('exact interior box check failed');
   comparisons++;
 }
}

const unrotated=A.make({...field,rotation_rate:0});
let higherTimeChecks=0;
for(const [numer,denom] of [[1,4],[1,2],[1,1]]){
  const tau=Q(numer,denom),h=I.real(field.phase_end/denom);
  for(const q of [Q(0),Q(1,7),Q(5,12),Q(1)]){
    const v=unrotated.six([exactInterval(q),I.rat(1,3),I.rat(-1,11)],I.rat(0),h);
    const e=exactAt(q,tau);
    for(let j=0;j<6;j++)for(let xyz=0;xyz<3;xyz++){
      if(!contains(v.world[j][xyz],e[j][xyz]))throw Error('independent Rodrigues time comparison failed');
      comparisons++;higherTimeChecks++;
    }
  }
}
return {independent_exact_rational_Cox_de_Boor_comparisons:comparisons,
 all_six_spatial_jets:true,point_queries:points.length,
 time_degree:5,independent_exact_Rodrigues_time_comparisons:higherTimeChecks,
 point_queries_crossing_rational_knots:cellCrossings,
 maximum_point_interval_width:maxPointWidth,
 nonzero_box_radial_cells:box.cells,
 scope:'literal nonzero dyadic basis fixture; no parent or surface proof'};

}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run()));

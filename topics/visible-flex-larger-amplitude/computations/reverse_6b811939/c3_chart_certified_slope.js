'use strict';
const A=require('./threefold_interval_v2'),P=require('./c3_finite_cap_enclosure'),C=require('./c3_cap_height_band'),B=require('./c3_two_release_case'),T=require('./c3_two_chart_case');
function run(get){
 const o=B.opts,k=T.options.k,j=T.options.j,x=get('true-chart').z,cap=C.input,abs=a=>A.max([a[1],-a[0]]);
 const old=A.add(P.exact(get('target').L),A.sub(P.exact(cap.N[2]),P.exact(o.cut)));
 const L=A.add(old,A.mul(P.exact(cap.lambda),A.sub(P.exact(cap.S[2]),P.exact(o.south))));
 const ih=A.div(A.frac(k+3),L),at=(i,p)=>i<0||i>=k?A.zero:P.exact(x[i*2*j+p]);let bounds=[0n,0n,0n,0n];
 for(let i=0;i<=k;i++){let row=[0n,0n,0n,0n];for(let m=1;m<=j;m++){for(let k0=0;k0<2;k0++){const p=2*m-2+k0,v=at(i,p);row[2*k0]+=abs(A.mul(ih,A.sub(v,at(i-1,p))));row[2*k0+1]+=abs(A.mul(A.frac(3*m),v));}}bounds=bounds.map((b,i)=>A.max([b,row[i]]));}
 const [es,ep,as,ap]=bounds.map(b=>[b,b]),a=A.sub(A.unit,es),b=A.sub(A.unit,ap);if(a[0]<=0n||b[0]<=0n)throw Error('diagonal derivative sign');const d=A.sub(A.mul(a,b),A.mul(ep,as));if(d[0]<=0n)throw Error('material Jacobian sign');
 return {L:A.out(L),derivativeUpper:bounds.map(v=>A.out([v,v])[1]),lower:A.out(d)[0],numerator:String(d[0]),denominator:String(A.B)};
}
module.exports={run};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2];console.log(JSON.stringify(run(n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')))));}

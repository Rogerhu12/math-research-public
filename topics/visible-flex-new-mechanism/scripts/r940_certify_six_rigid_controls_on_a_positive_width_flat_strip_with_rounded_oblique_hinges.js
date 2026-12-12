'use strict';

function certifyRoundedHinges() {
  const precision = 10n**36n;
  function floor(x,y) { return x>=0n ? x/y : -((-x+y-1n)/y); }
  const ceil = (x,y) => -floor(-x,y);
  function rational(x,y=1) {x=BigInt(x)*precision;y=BigInt(y);return [floor(x,y),ceil(x,y)];}
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
  function mul(a,b) {const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(p.reduce((a,b)=>a<b?a:b),precision),ceil(p.reduce((a,b)=>a>b?a:b),precision)];}
  const zero=rational(0),one=rational(1),alpha=rational(1,40),thickness=rational(1,25),space=rational(3,25),half=rational(1,2);
  const moments=[],shape=[0n,0n,0n,10n,-15n,6n];let polynomial=[1n];
  for(let j=0;j<=17;j++) {
    moments.push(polynomial.map((c,i)=>rational(c,i+1)).reduce(add));
    const next=Array(polynomial.length+5).fill(0n);
    for(let i=0;i<polynomial.length;i++)for(let k=3;k<6;k++)next[i+k]+=polynomial[i]*shape[k];
    polynomial=next;
  }
  function trigIntegral(odd,extra,constant=false) {
    let result=zero,power=one,factorial=1n;
    for(let k=0;k<=15;k++) {
      if(k%2===Number(odd)){
        const coeff=mul(power,rational(1,factorial)),term=mul(coeff,constant?one:moments[k+extra]);
        result=(k%4<2?add:sub)(result,term);
      }
      power=mul(power,alpha);factorial*=BigInt(k+1);
    }
    const tail=mul(power,rational(1,factorial))[1];return[result[0]-tail,result[1]+tail];
  }
  const sin=trigIntegral(true,0,true),cos=trigIntegral(false,0,true),ic=trigIntegral(false,0),is=trigIntegral(true,0),jc=trigIntegral(false,1),js=trigIntegral(true,1);
  const axisData=[[0,1,1],[3,4,5],[-3,4,5],[4,3,5],[0,1,1],[-4,3,5]];
  const identity=()=>[[one,zero,zero],[zero,one,zero],[zero,zero,one]],dot=(x,y)=>x.map((a,i)=>mul(a,y[i])).reduce(add);
  const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
  const plus=(a,b)=>a.map((x,i)=>add(x,b[i])),minus=(a,b)=>a.map((x,i)=>sub(x,b[i])),scale=(k,v)=>v.map(x=>mul(k,x));
  const vm=(A,v)=>A.map(row=>dot(row,v)),trans=A=>A[0].map((_,i)=>A.map(row=>row[i])),mm=(A,B)=>A.map(row=>trans(B).map(col=>dot(row,col)));
  let rotation=identity(),translation=[zero,zero,zero];const columns=[];
  for(let i=0;i<axisData.length;i++) {
    const [ax,ay,den]=axisData[i],a=[rational(ax,den),rational(ay,den),zero],b=[a[1],neg(a[0]),zero],d=cross(a,b),p=[mul(space,rational(i+1)),zero,zero];
    const local=identity().map((row,i)=>row.map((x,j)=>add(add(mul(cos,x),mul(sub(one,cos),mul(a[i],a[j]))),mul(sin,cross(a,identity()[j])[i]))));
    const t=scale(thickness,plus(scale(sub(ic,mul(half,add(one,cos))),b),scale(sub(is,mul(half,sin)),d)));
    const dt=scale(thickness,plus(scale(sub(mul(half,sin),js),b),scale(sub(jc,mul(half,cos)),d)));
    const n=vm(rotation,a),moment=plus(vm(rotation,plus(cross(p,a),minus(dt,cross(a,t)))),cross(translation,n));
    columns.push([...n,...moment]);
    translation=plus(translation,vm(rotation,plus(minus(p,vm(local,p)),t)));rotation=mm(rotation,local);
  }
  function determinant(A) {
    if(A.length===1)return A[0][0];
    return A[0].map((a,j)=>{const rest=A.slice(1).map(r=>r.filter((_,i)=>i!==j)),term=mul(a,determinant(rest));return j%2?neg(term):term;}).reduce(add);
  }
  const det=determinant(trans(columns));
  if(det[0]<=0n&&det[1]>=0n)throw Error('Unresolved six-hinge determinant');
  return {precision:String(precision),determinant:det.map(String),angle:[1,40],width:[1,25],spacing:[3,25],axes:axisData};
}

if (require.main === module) console.log(JSON.stringify(certifyRoundedHinges(), null, 2));
module.exports = { certifyRoundedHinges };

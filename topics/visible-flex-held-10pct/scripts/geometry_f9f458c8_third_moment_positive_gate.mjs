function thirdMomentGate(N){
 const S=10n**15n,floor=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y),ceil=(x,y)=>-floor(-x,y);
 const I=(l,u=l)=>[l,u],q=(n,d=1)=>[floor(BigInt(n)*S,BigInt(d)),ceil(BigInt(n)*S,BigInt(d))],one=q(1),z=q(0);
 const add=(a,b)=>I(a[0]+b[0],a[1]+b[1]),neg=a=>I(-a[1],-a[0]),sub=(a,b)=>add(a,neg(b));
 const min=(x,y)=>x<y?x:y,max=(x,y)=>x>y?x:y;
 const mul=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return I(floor(p.reduce(min),S),ceil(p.reduce(max),S));};
 const div=(a,b)=>{if(b[0]<=0n)throw Error('Nonpositive divisor');return mul(a,I(floor(S*S,b[1]),ceil(S*S,b[0])));};
 const sq=a=>{const u=max(a[0]*a[0],a[1]*a[1]),l=a[0]<=0n&&a[1]>=0n?0n:min(a[0]*a[0],a[1]*a[1]);return I(floor(l,S),ceil(u,S));};
 const sqrt=x=>{if(x<=0n)return 0n;let v=1n<<BigInt(Math.ceil(x.toString(2).length/2)),w=(v+x/v)/2n;
   while(w<v){v=w;w=(v+x/v)/2n;}return v;};
 const root=a=>{const k=sqrt(a[1]*S);return I(sqrt(a[0]*S),k+(k*k<a[1]*S?1n:0n));};
 const A=div(q(2),root(q(3))),pi=I(3141592653589793n,3141592653589794n),upperA1=q(31,250);
 // lambda, gamma and mu are exact rational multipliers, fixed before quadrature.
 const sets=[
   {name:'all_positive_radius',l:q(3,50),R:null,L:q(48142,100000),g:q(6715,100000),u:q(288,10000)},
   {name:'radius_at_most_six',l:q(423,5000),R:q(6),L:q(46281,100000),g:q(3545,100000),u:q(642,100000)},
   {name:'radius_at_most_five',l:q(423,5000),R:q(5),L:q(45739,100000),g:q(3009,100000),u:q(371,100000)},
   {name:'second_at_most_six',second:true,l:q(423,5000),R:q(6),L:q(40713,100000),g:q(4812,100000),u:q(4822,100000)},
   {name:'second_at_most_five',second:true,l:q(423,5000),R:q(5),L:q(42430,100000),g:q(2804,100000),u:q(3243,100000)}];
 const num=a=>a.map(String),goals=[q(137,1000),q(139,1000),q(141,1000),q(711,5000),q(142959706,1000000000)];
 const dx=q(1,N),half=q(1,2),C=y=>mul(y,sub(mul(q(4),sq(y)),q(3))),T3=c=>mul(c,sub(mul(q(4),sq(c)),q(3)));
 const res=[];
 for(const o of sets){
   const F=y=>{const c=C(y),term=o.second?sub(one,mul(q(2),sq(c))):T3(c);return add(add(mul(A,y),mul(o.L,c)),mul(o.g,term));};
   let maxVal=-S,integral=z;
   for(let i=0;i<N;i++){
     const y0=sub(q(i,N),half),y1=sub(q(i+1,N),half),y=I(y0[0],y1[1]),m=sub(q(2*i+1,2*N),half),cr=I(C(y1)[0],C(y0)[1]),
       Cprime=sub(mul(q(12),sq(y)),q(3)),dterm=o.second?mul(q(-4),cr):sub(mul(q(12),sq(cr)),q(3)),der=add(A,mul(Cprime,add(o.L,mul(o.g,dterm)))),
       bound=add(F(m),mul(der,sub(y,m)))[1];
     maxVal=max(maxVal,bound);
     if(o.R&&bound>o.u[0]){
       const density=div(q(3),root(sub(one,sq(y))));integral=add(integral,mul(mul(dx,I(0n,bound-o.u[0])),density));
     }
   }
   if(o.R===null&&maxVal>o.u[0])throw Error('Unbounded-density dual is not pointwise valid');
   const intrinsic=mul(pi,add(mul(sub(one,o.l),o.u),mul(q(4),mul(o.L,upperA1)))),
       B=div(add(intrinsic,o.R?mul(sub(o.R,o.l),integral):z),q(6)),coeff=div(mul(o.second?q(35,2):q(40),mul(o.g,pi)),q(6));
   res.push({name:o.name,lower_radius:num(o.l),upper_radius:o.R?num(o.R):null,lambda:num(o.L),gamma:num(o.g),mu:num(o.u),
     unshifted_polynomial_upper:String(maxVal),positive_part_integral_upper:String(integral[1]),intercept_upper:String(B[1]),...(o.second?{negative_second_coefficient_abs:num(coeff),required_a2_upper:goals.map(g=>({G:num(g),upper:String(div(sub(I(B[1]),g),coeff)[1])}))}:{third_coefficient:num(coeff),required_a3:goals.map(g=>({G:num(g),lower:String(div(sub(g,I(B[1])),coeff)[0])}))})});
 }
 return {N,scale:String(S),sets:res};
}
function allThirdMomentGates(){return {scope:'Necessary physical sixth and ninth harmonics a2 and a3 in the original odd-sum support gauge. Continuous half-angle density and any number of support modes.',native_first_guard:'0<a1<.124',levels:[2048,8192,32768].map(thirdMomentGate)};}
console.log(JSON.stringify(allThirdMomentGates(),null,2));

// Exact Bernstein H1 costs for C2 seam corrections of the stored R633 waves.
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g];};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>mul(a,Q(b[1],b[0]));
const pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
const sum=a=>a.reduce(add,Q(0));
const equal=(a,b)=>a[0]*b[1]===b[0]*a[1];
const gates=[];function check(ok,label){if(!ok)throw Error(label);gates.push(label);}
const choose=(n,k)=>{let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a;};
const gram=(n,i,j)=>Q(choose(n,i)*choose(n,j),BigInt(2*n+1)*choose(2*n,i+j));
const inner=(a,b)=>sum(a.flatMap((x,i)=>b.map((y,j)=>mul(mul(x,y),gram(a.length-1,i,j)))));
const derivative=b=>Array.from({length:b.length-1},(_,i)=>mul(Q(b.length-1),sub(b[i+1],b[i])));
const d=[Q(0),Q(1,7),Q(2,7),...Array(5).fill(Q(0))];
const a=[Q(0),Q(0),Q(1,42),...Array(5).fill(Q(0))];
const v=[inner(d,d),inner(d,a),inner(a,a)];
const r=[inner(derivative(d),derivative(d)),inner(derivative(d),derivative(a)),inner(derivative(a),derivative(a))];
for(const [kind,got,want] of [['value',v,[Q(16,3003),Q(1,3432),Q(1,60060)]],
                             ['derivative',r,[Q(20,143),Q(1,156),Q(1,2574)]]]){
 for(let i=0;i<3;i++)check(equal(got[i],want[i]),kind+' Gram '+i);
 check(sub(mul(got[0],got[2]),mul(got[1],got[1]))[0]>0n,kind+' positive determinant');
}
for(const [name,b,jets] of [['d',d,[0,1,0]],['a',a,[0,0,1]]]){
 let z=b;
 for(let k=0;k<3;k++){check(equal(z[0],Q(jets[k])),name+' left jet '+k);check(z[z.length-1][0]===0n,name+' other-end jet '+k);z=derivative(z);}
}
// Matrix stores its three symmetric entries. sign=+1 for a left endpoint.
function matrix(h,n,sign){
 const t=Q(1n+BigInt(n)**2n);
 return [add(mul(h,r[0]),mul(mul(t,pow(h,3)),v[0])),
         mul(Q(sign),add(mul(pow(h,2),r[1]),mul(mul(t,pow(h,4)),v[1]))),
         add(mul(pow(h,3),r[2]),mul(mul(t,pow(h,5)),v[2]))];
}
const matvec=(A,x)=>[add(mul(A[0],x[0]),mul(A[1],x[1])),add(mul(A[1],x[0]),mul(A[2],x[1]))];
const dot=(x,y)=>sum(x.map((a,i)=>mul(a,y[i])));
const quad=(A,x)=>dot(x,matvec(A,x));
function optimum(L,R,l,r){
 const S=L.map((x,i)=>add(x,R[i])), b=matvec(L,l).map((x,i)=>add(x,matvec(R,r)[i]));
 const det=sub(mul(S[0],S[2]),mul(S[1],S[1]));
 check(det[0]>0n,'joint positive determinant');
 return [div(sub(mul(S[2],b[0]),mul(S[1],b[1])),det),
         div(sub(mul(S[0],b[1]),mul(S[1],b[0])),det)];
}
const cases=[[Q(1,10**4),Q(1,10**12),0],[Q(1,10**12),Q(1,10**4),1065],
             [Q(1,10**7),Q(3,10**6),12288]];
for(const [hL,hR,n] of cases){
 const L=matrix(hL,n,-1),R=matrix(hR,n,1),l=[Q(7,11),Q(-13,17)],r=[Q(-3,5),Q(19,23)];
 const z=optimum(L,R,l,r),cost=x=>add(quad(L,x.map((v,i)=>sub(v,l[i]))),quad(R,x.map((v,i)=>sub(v,r[i]))));
 const p=[add(z[0],Q(2,3)),add(z[1],Q(-5,7))],S=L.map((x,i)=>add(x,R[i]));
 check(equal(sub(cost(p),cost(z)),quad(S,p.map((v,i)=>sub(v,z[i])))),'exact completed square');
 check(cost(z)[0]>=0n,'nonnegative minimum');
 const avg=l.map((v,i)=>div(add(v,r[i]),Q(2)));
 check(sub(cost(avg),cost(z))[0]>=0n,'mean no better than optimum');
}
console.log('R633_EXACT_HERMITE_GRAMS '+JSON.stringify({gates:gates.length,
 value:v.map(x=>x[0]+'/'+x[1]),derivative:r.map(x=>x[0]+'/'+x[1]),
 physicalModes:cases.map(x=>x[2]),scope:'local material H1; no claim of small full repair'}));

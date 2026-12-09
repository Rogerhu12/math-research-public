// R173. Common 3-edge, coupled dyadic spectra, both 5-sphere averages and the quartic old reading.
function mod(a, n) {
  return ((a % n) + n) % n;
}
function times(r, s) {
  const [a,b,c,d] = r, [e,f,g,h] = s;
  return [a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
          a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f];
}
const bar = g => [g[0], -g[1], -g[2], -g[3]];
function assert(ok, name) {
  if (!ok) throw Error(name);
}
const hu=[];
for(let i=0;i<4;i++) for(const a of [-1,1]) {
  const h=[0,0,0,0]; h[i]=a;hu.push(h);
}
for(let s=0;s<16;s++) hu.push([0,1,2,3].map(i=>(s>>i)&1 ? 0.5 : -0.5));
const deltas=[[1,-1,0],[1,1,0],[0,1,-1],[0,1,1],[-1,0,1],[1,0,1]];
function inHurwitz(v) {
  return v.every(Number.isInteger) || v.every(x=>Number.isInteger(x-0.5));
}
function basisValue(v,D) {
  const ans=new Set();
  for(const u of hu) {
    let z=times(bar(u),v); z[0]-=1; z=z.map(x=>x/2);
    if(!inHurwitz(z)) continue;
    const trace=-D.reduce((sum,x,j)=>sum+x*z[j+1],0);
    assert(Number.isInteger(trace),'integral trace');
    ans.add((-1)**mod(trace,2));
  }
  assert(ans.size===1,'independent Hurwitz unit lift');
  return [...ans][0];
}


const states=[];
for(let k=0;k<2;k++)for(let j=0;j<2;j++)for(let i=0;i<2;i++)states.push([1+k,2*i+k,2*j+k,k]);
const paired=[1,0,3,2,5,4],active=[1,2,5],val=(v,j)=>basisValue(v,deltas[j]);
for(const v of states)for(let j=0;j<6;j++)assert(val(v,paired[j])===(-1)**v[3]*val(v,j),'actual twist at two');
const chi=j=>states.map(v=>val(v,j));
const cm=(a,b)=>a.map((v,i)=>v*b[i]),C=deltas.map((D,j)=>chi(j)),freq=new Map(C.map((v,i)=>[String(v),i]));
assert(freq.get(String(cm(C[1],C[2])))===5,'toric plane');
const Fplus=Array.from({length:6},()=>Array(6).fill(0)),Fminus=Fplus.map(x=>x.slice());
for(let i=0;i<6;i++)for(let j=0;j<6;j++){
 const left=Number(active.includes(i)&&active.includes(j)),right=Number(active.includes(paired[i])&&active.includes(paired[j]));
 Fplus[i][j]=left+right;Fminus[i][j]=left-right;
 assert(Fplus[i][i]===0||Fplus[i][i]===1,'diagonal weights');
}
for(let i=0;i<6;i++)for(let j=0;j<6;j++){
 assert(Fplus[i][i]===1&&Fplus[i][j]===Fplus[paired[i]][paired[j]]&&Fminus[i][j]===-Fminus[paired[i]][paired[j]],'fiber pairing');
 if(i!==j&&i!==paired[j]){const s=freq.get(String(cm(C[i],C[j])));assert(s!==undefined,'sum label available');if(Fplus[i][j])assert(active.includes(s),'three actual target weights');}
}
for(const t of [3,-3]){const a=(265+31*t)/2,b=-(299+35*t)/2;assert(val([a,b,-b,-b],1)===1,'actual dyadic old translate');}
const gu=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)if((a+b)%2)gu.push([a,b,0,0]);
assert(String(deltas.map(D=>gu.reduce((v,z)=>v+basisValue(z,D),0)))==='0,0,8,8,0,0','Gaussian torus');
const m=(a,b)=>[a[0]*b[0]+73*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(k,a)=>a.map(x=>k*x),plus=(a,b)=>a.map((x,i)=>x+b[i]);
const A=[265,31],B=[-299,-35],L=plus(m(A,A),scale(3,m(B,B))),tt=[0,1];
assert(String(m(tt,plus(m(A,A),scale(-3,m(B,B)))))===String(scale(-5,L))&&String(m(tt,scale(2,m(A,B))))===String(scale(-4,L)),'rational second torus');
const normA=(L[0]**2-73*L[1]**2)/16;assert(normA===27*73,'exact support of old translate');
for (const n of [1,2,4,8]){let pairs=[];for(let y=1;146*y*y<=3**n;y++){const x=Math.sqrt(3**n-146*y*y);if(Number.isInteger(x)&&(x%3||y%3))pairs.push([x,y]);}assert(n===8?String(pairs)==='65,4':!pairs.length,'order eight at three');}
// F25 with t^2=3; code a+5b represents a+b t.
const f=(a,b=0)=>mod(a,5)+5*mod(b,5),all=Array.from({length:25},(_,j)=>j);
const add=(x,y)=>f(x%5+y%5,Math.floor(x/5)+Math.floor(y/5)),neg=x=>f(-x%5,-Math.floor(x/5)),sub=(x,y)=>add(x,neg(y));
const mul=(x,y)=>f(x%5*(y%5)+3*Math.floor(x/5)*Math.floor(y/5),x%5*Math.floor(y/5)+Math.floor(x/5)*(y%5));
const bar5=x=>f(x%5,-Math.floor(x/5)),norm=x=>mul(x,bar5(x)),inv=x=>{const y=all.find(a=>mul(x,a)===1);assert(y!==undefined,'inverse in F25');return y;};
const lsign=x=>[1,4].includes(x)?1:-1;
const mm=(a,b)=>a.map(row=>[0,1].map(j=>add(mul(row[0],b[0][j]),mul(row[1],b[1][j])))),su=(a,b)=>a.map((r,i)=>r.map((x,j)=>add(x,b[i][j]))),sm=(k,a)=>a.map(r=>r.map(x=>mul(k,x))),adj=a=>[[a[1][1],neg(a[0][1])],[neg(a[1][0]),a[0][0]]];
const E=[[1,0],[0,1]],ii=[[2,0],[0,3]],jj=[[0,1],[4,0]],rr=su(ii,sm(4,su(jj,mm(ii,jj)))),uu=su(ii,jj),ww=sm(4,mm(su(sm(f(5),E),sm(4,rr)),uu));
const h=su(sm(f(1,1),E),sm(f(-6),uu)),a=sm(inv(2),su(sm(f(265,31),E),sm(f(-299,-35),rr))),g=mm(a,h);
const p1=[...all,25],p5=[0,1,2,3,4,25],z=l=>l===25?[1,0]:[l,1],code=v=>v[1]?mul(v[0],inv(v[1])):25;
const mv=(a,x)=>a.map(row=>add(mul(row[0],x[0]),mul(row[1],x[1]))),line=(a,l)=>code(mv(a,z(l)));
const C3=new Set(p5.map(l=>line(g,l)));assert(C3.size===6&&p5.every(l=>!C3.has(l)),'disjoint actual local circles');
const tor=a=>[...Array(5)].flatMap((_,i)=>[...Array(5)].map((_,j)=>su(sm(i,E),sm(j,a)))).filter(v=>sub(mul(v[0][0],v[1][1]),mul(v[1][0],v[0][1]))!==0);
const eL=[[4,1],[1,1]],eM=[[1,1],[f(-2,1),f(-2,-1)]];
for(const [A,B,k,n] of [[rr,eL,6,5],[ww,eM,4,-1]]){
 const torus=tor(A);
 for(const l of p1){const orb=new Set(torus.map(v=>line(v,l))),inside=[...orb].filter(x=>C3.has(x)).length;
  const slope=line(adj(B),line(adj(g),l)),axis=slope===0||slope===25;
  const predicted=1+n*Number(axis)+(axis?0:lsign(norm(slope)));
  assert(k*inside===predicted*orb.size,'every physical neighbor coefficient');
 }
}
{
const norm=v=>v.reduce((s,x)=>s+x*x,0),m0=[0,-5,5,-13],gg=[[1,0,0,0]],cand=[];
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++)if(norm([a,b,c,d])===11)cand.push([a,b,c,d]);
for(let j=1;j<=3;j++){const H=cand.map(v=>times(gg[j-1],v)).find(v=>!v.every(x=>x%11===0)&&times(times(bar(v),m0),v).every(x=>x%11**j===0));gg.push(H)}
const p=5,I=2,A=(v)=>(v%5+5)%5,inv=x=>[1,2,3,4].find(y=>A(x*y)===1);
const mat=([a,b,c,d])=>[[A(a+b*I),A(c+d*I)],[A(-c+d*I),A(a-b*I)]];
const mv=(g,z)=>g.map(row=>A(row[0]*z[0]+row[1]*z[1]));
const lines=Array.from({length:6},(_,i)=>i<5?[i,1]:[1,0]),code=z=>z[1]?A(z[0]*inv(z[1])):5;
const S=mat(m0);const ev=e=>lines.find(z=>{const x=mv(S,z);return x.every((v,i)=>v===A(z[i]*e))});
const plus=ev(1),minus=ev(4);
const reps=Array(6);
for(const c of [2,-2])for(const n of [1,2,3]){const v=[1,0,0,0];v[n]=c;const g=mat(v),col=g[0][0]||g[1][0]?0:1;reps[code([g[0][col],g[1][col]])]=v;}
const rows=gg.map(g=>[1,2,3,4].map(x=>{const z=plus.map((v,j)=>A(x*v+minus[j])),to=code(mv(mat(bar(g)),z)),v=times(bar(reps[to]),bar(g));return [1,3,4].reduce((s,j)=>s+basisValue(v,deltas[j]),0)*([1,4].includes(x)?1:-1)}));

for(let j=1;j<4;j++){assert(gg[j-1].every(Number.isInteger)&&times(bar(gg[j-1]),gg[j]).every(v=>v%11**(j-1)===0),'integral right steps');}
const totals=rows.map(r=>r.reduce((s,x)=>s+x,0));assert(String(totals)==='0,-4,0,4','actual fixed quartic');console.log(JSON.stringify({old3FactorNorm:normA,circle5:[...C3],allNeighbors:26,dyadicStates:states.length,quarticRows:rows,quarticSums:totals}));}

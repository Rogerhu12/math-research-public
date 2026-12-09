// R171. Actual old and auxiliary checks for the second circle.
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


const oldMarks=[];
for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let k=0;k<2;k++)oldMarks.push([1+k,2*i+k,2*j+k,k]);
const ru=[];for(const a of [1,3])for(let b=0;b<4;b++)ru.push([a,b,b,0]);
for(const v of oldMarks)for(let j=0;j<6;j++){
  const mean=ru.reduce((s,w)=>s+basisValue(times(v,w),deltas[j]),0);
  assert(mean===(j===1?8*basisValue(v,deltas[1]):0),'full dyadic projector');
}
const s=[0,-5,5,-13],u=[0,1,1,0],w5=[0,17,56,15];
assert(String(times([73,...s.slice(1).map(x=>-3*x)],u))===String(w5.map(x=>2*x)), 'descent orientation');
assert(times(w5,w5)[0]===-146*25 && String(times(w5,s))===String(times(s,w5).map(x=>-x)),'square and orthogonality');
const redForms=[];
for(let A=1;3*A*A<=584;A++)for(let B=-A;B<=A;B++){
  const C=(B*B+584)/(4*A);if(!Number.isInteger(C)||C<A||((A===C||Math.abs(B)===A)&&B<0))continue;
  let g=(a,b)=>b?g(b,a%b):Math.abs(a);if(g(g(A,B),C)!==1)continue;redForms.push([A,B,C]);
}
assert(redForms.length===16&&redForms.filter(([A,B,C])=>!B||A===C||A===Math.abs(B)).length===2,'class group');
const n146=[8,32].map(c=>{let v=0;for(let x=-8;x<=8;x++)for(let y=-9;y<=9;y++)for(let z=-8;z<=8;z++)if(4*x*x+y*y+c*z*z===73)v++;return v;});
assert(String(n146)==='32,12','Tunnell reference');
const fixed=(()=>{
const p=73,mod=x=>(x%p+p)%p,all=Array.from({length:p},(_,j)=>j);
const root=n=>all.find(j=>mod(j*j-n)===0),I=root(-1),u=root(-2);
const inv=x=>all.find(y=>mod(x*y)===1),leg=x=>root(x)===undefined?-1:1;
const rows=[];for(let a=-8;a<=8;a++)for(let b=-8;b<=8;b+=2)for(let c=-8;c<=8;c+=2)for(let d=-8;d<=8;d+=2){
 if((a%4+4)%4!==1||a*a+b*b+c*c+d*d!==p)continue;
 let [x,y]=[mod(a+b*I),mod(-c+d*I)];if(!x&&!y)[x,y]=[mod(c+d*I),mod(a-b*I)];
 const X=mod(y+(u+I)*x),Y=mod((u-I)*x-y);
 const t=Y?mod(X*inv(Y)):null;
 rows.push([t,(-1)**((b+c)/2)]);
}
const S=rows.filter(([t])=>t!==null&&t!==0).reduce((acc,[t,w])=>acc+leg(t)*w,0); return [I,u,rows.length,new Set(rows.map(v=>v[0])).size,S,rows.filter(([t])=>!t)];
})();
assert(String(fixed)==='27,12,74,74,-16,,1,0,1','fixed old period');
{
const q=157,m=13,d=219;
const mod=(x,n=q)=>(x%n+n)%n;
function pow(a,n){let v=1;a=mod(a);for(;n;n=Math.floor(n/2),a=mod(a*a)) if(n%2)v=mod(v*a);return v;}
const inv=a=>{assert(mod(a)!==0,'nonzero denominator');return pow(a,q-2);};
const leg=a=>{const x=pow(a,(q-1)/2);return x===q-1?-1:x;};
const el=Array.from({length:q},(_,i)=>i),I=el.find(x=>mod(x*x+1)===0),rho=el.find(x=>mod(x*x+3)===0);
const gen=el.find(x=>x>1&&new Set(el.slice(1).map((_,i)=>pow(x,i))).size===q-1);
const log=new Map(el.slice(1).map((_,i)=>[pow(gen,i),i%m]));
const J=x=>{const e=log.get(mod(x));assert(e!==undefined,'log on the unit group');return e;};

const E=(a,b=0)=>[mod(a),mod(b)],add=(a,b)=>E(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>E(a[0]-b[0],a[1]-b[1]),mul=(a,b)=>E(a[0]*b[0]-d*a[1]*b[1],a[0]*b[1]+a[1]*b[0]);
const conj=x=>E(x[0],-x[1]),N=x=>mod(x[0]*x[0]+d*x[1]*x[1]),div=(x,y)=>{const a=mul(x,conj(y));return E(a[0]*inv(N(y)),a[1]*inv(N(y)));};
const tau=E(0,1),t=div(tau,E(rho)),equal=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const mm=(X,Y)=>X.map(row=>[0,1].map(j=>add(mul(row[0],Y[0][j]),mul(row[1],Y[1][j]))));
const M0=[[E(1),E(0)],[E(0),E(1)]],Mi=[[E(I),E(0)],[E(0),E(-I)]],Mj=[[E(0),E(1)],[E(-1),E(0)]],Mk=mm(Mi,Mj);
const sum=(a,b)=>a.map((r,i)=>r.map((v,j)=>add(v,b[i][j]))),scale=(x,a)=>a.map(r=>r.map(v=>mul(x,v)));
const S=sum(sum(scale(E(-5),Mi),scale(E(5),Mj)),scale(E(-13),Mk)),U=sum(Mi,Mj),R=scale(div(E(1),t),S);
const Z=scale(E(inv(2)),sum(sum(scale(E(205),M0),scale(E(-128),R)),scale(t,sum(scale(E(24),M0),scale(E(-15),R)))));
const H=sum(scale(add(E(1),t),M0),scale(E(-6),U)),B=mm(H,Z);
const W=scale(E(inv(5)),sum(sum(scale(E(17),Mi),scale(E(56),Mj)),scale(E(15),Mk)));
const C=scale(div(E(inv(10)),t),sum(scale(E(73),M0),scale(E(-3),S))),Y=sum(M0,C);
assert(mm(Y,U).every((r,i)=>r.every((v,j)=>equal(mul(t,v),mm(W,Y)[i][j]))),'fixed extra frame');
const lines=[];
for(let l=0;l<=q;l++){const x=l===q?E(1):E(l),v=l===q?E(0):E(1),z=B.map(row=>add(mul(row[0],x),mul(row[1],v)));if(N(sub(mul(z[0],conj(z[1])),mul(z[1],conj(z[0]))))===0)lines.push(l);}
assert(lines.length===2,'shifted circle fixed points');
for(const D of [d,2]) {
 const eta=E(0,el.find(j=>mod(d*j*j-D)===0)),a0=Array(m).fill(0),a2=Array(m).fill(0);
 const counts=Array.from({length:q},()=>Array(m).fill(0));
 for(const a of el)for(const b of el){
  const x=E(a,b),k=N(x);if(k===0||k===1)continue;
  const X=mul(eta,sub(x,E(1))),V=add(x,E(1));
  const det=sub(mul(X,conj(V)),mul(V,conj(X))),gauge=div(det,tau),g=add(mul(X,X),mul(E(D),mul(V,V)));
  assert(!gauge[1]&&equal(g,mul(E(4*D),x)),'physical quadratic form');
  const arg=mod(gauge[0]**2*inv(N(g))),expected=mod((k-1)**2*inv(4*d*D*k));
  assert(arg===expected,'shared orbit weight');counts[k][J(arg)]++;
 }
 for(const k of el.slice(1)){if(k===1)continue;const idx=mod(-J(4*d*D)-J(k)+2*J(k-1),m);a0[idx]++;a2[idx]+=leg(k);}
 for(const k of [1,gen]){
   const actual=Array(m).fill(0);for(const a of el.slice(1)){const b=mod(k*a*a);for(let i=0;i<m;i++)actual[i]+=counts[b][i]/(q+1);}
   assert(actual.every((v,i)=>v===a0[i]+leg(k)*a2[i]),'split-unit projector');
 }
}
console.log(JSON.stringify({q,m,intersections:lines,dyadicStates:8,forms:redForms.length,selfInverse:2,rankReference:n146,old73:fixed[4]}));
}

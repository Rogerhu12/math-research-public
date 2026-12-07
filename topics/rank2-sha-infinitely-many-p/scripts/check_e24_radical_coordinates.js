"use strict";
// Absolute power-basis verification. Only the shipped coordinate table is read.
const expected = require("./data/e24_native_radical_coordinates.json");
// Basis order: delta^a r^b t^c u^d v^e; r^2=3,t^3=3t^2-1,u^3=2,v^2=2r.
const deg=[2,2,3,3,2], dim=72, rows=[], matrix=[];
function idx(a,b,c,d,e) {
  return a+2*(b+2*(c+3*(d+3*e)));
}
for(let e=0;e<2;e++)for(let d=0;d<3;d++)for(let c=0;c<3;c++)for(let b=0;b<2;b++)for(let a=0;a<2;a++)rows.push([a,b,c,d,e]);
function gcd(a,b) {
  a=a<0n?-a:a;
  b=b<0n?-b:b;
  while(b) {
    const t=a%b;
    a=b;
    b=t;
  }
  return a;
}
function reduced(n,q=1n) {
  if(!q)throw Error("zero denominator");
  let g=q<0n?-q:q;
  for(let x of n) {
    if(g===1n)break;
    if(x)g=gcd(g,x);
  }
  if(q<0n)g=-g;
  if(g!==1n) {
    q/=g;
    n=n.map(x=>x/g);
  }
  return {n,q};
}
function atom(k,x) {
  const n=Array(dim).fill(0n);
  n[k]=BigInt(x);
  return reduced(n);
}
const C=n=>atom(0,n),zero=C(0),one=C(1),delta=atom(1,1),r=atom(2,1),t=atom(4,1),u=atom(12,1),v=atom(36,1);
const scal=(z,m,n=1)=>reduced(z.n.map(x=>x*BigInt(m)),z.q*BigInt(n));
const plus=(z,w)=> {
  let g=gcd(z.q,w.q);
  return reduced(z.n.map((x,i)=>x*(w.q/g)+w.n[i]*(z.q/g)),z.q*(w.q/g));
};
const neg=z=>scal(z,-1),minus=(z,w)=>plus(z,neg(w)),eq=(z,w)=>z.q===w.q&&z.n.every((c,i)=>c===w.n[i]);
const omega=scal(minus(delta,one),1,2),om2=minus(neg(one),omega);
const ts=[[[0,1]],[[1,1]],[[2,1]],[[2,3],[0,-1]],[[2,9],[1,-1],[0,-3]]];
for(const A of rows) {
  const mr=[];
  for(const B of rows) {
    let [a,b,c,d,e]=A.map((x,i)=>x+B[i]);
    let g=1;
    if(e>=2) {
      e-=2;
      b++;
      g*=2;
    }
    if(d>=3) {
      d-=3;
      g*=2;
    }
    if(b>=2) {
      b-=2;
      g*=3;
    }
    if(a>=2) {
      a-=2;
      g*=-3;
    }
    mr.push(ts[c].map(([j,k])=>[idx(a,b,j,d,e),BigInt(g*k)]));
  }
  matrix.push(mr);
}
function mul(z,w) {
  const n=Array(dim).fill(0n);
  for(let i=0;i<dim;i++)if(z.n[i])for(let j=0;j<dim;j++)if(w.n[j]) {
    const c=z.n[i]*w.n[j];
    for(const [k,m] of matrix[i][j])n[k]+=m*c;
  }
  return reduced(n,z.q*w.q);
}
function pow(z,i) {
  let x=one;
  while(i) {
    if(i%2)x=mul(x,z);
    z=mul(z,z);
    i=Math.floor(i/2);
  }
  return x;
}
const width=[1,2,4,12,36];
const conjs=[];
for(let k=0;k<5;k++) {
  const tab=[];
  for(let j=0;j<dim;j++) {
    let f=atom(j,1),h=rows[j][k];
    if(h) {
      if(k===0||k===1||k===4) {
        if(h===1)f=neg(f);
      }else if(k===3) {
        f=mul(f,h===1?omega:om2);
      }else {
        const tp=plus(plus(neg(pow(t,2)),scal(t,2)),C(2));
        f=mul(atom(j-h*width[k],1),pow(tp,h));
      }
    }
    tab.push(f);
  }
  conjs.push(tab);
}
// Apply the indicated relative field conjugation. Higher layers are absent when taking a norm.
function sigma(z,k) {
  let n=Array(dim).fill(0n),q=1n;
  for(let i=0;i<dim;i++)if(z.n[i]) {
    const f=conjs[k][i];
    if(f.q>q) {
      n=n.map(x=>x*(f.q/q));
      q=f.q;
    }
    for(let j=0;j<dim;j++)if(f.n[j])n[j]+=f.n[j]*(q/f.q)*z.n[i];
  }
  return reduced(n,q*z.q);
}
// Invert successively by the quadratic/cubic norm in the five field layers.
function inv(z) {
  for(let k=4;k>=0;k--) {
    if(z.n.some((c,i)=>c&&rows[i][k])) {
      const w=sigma(z,k),a=deg[k]===3?mul(w,sigma(w,k)):w,N=mul(z,a);
      if(N.n.some((c,i)=>c&&rows[i][k]))throw Error("norm failed "+k);
      return mul(a,inv(N));
    }
  }
  return reduced(one.n.map(x=>x*z.q),z.n[0]);
}
const div=(z,w)=>mul(z,inv(w));
function check(ok,name) {
  if(!ok)throw Error(name);
}
const nP=P=>P&&[P[0],neg(P[1])],curve=P=>!P||eq(pow(P[1],2),plus(pow(P[0],3),one));
function add(P,Q) {
  if(!P||!Q)return P||Q;
  let m;
  if(eq(P[0],Q[0])) {
    if(eq(P[1],neg(Q[1])))return null;
    m=div(scal(pow(P[0],2),3),scal(P[1],2));
  }else m=div(minus(Q[1],P[1]),minus(Q[0],P[0]));
  const x=minus(minus(pow(m,2),P[0]),Q[0]);
  return [x,minus(mul(m,minus(P[0],x)),P[1])];
}
function sm(P,k) {
  if(k<0)return sm(nP(P),-k);
  let R=null;
  while(k) {
    if(k%2)R=add(R,P);
    k=Math.floor(k/2);
    if(k)P=add(P,P);
  }
  return R;
}
const rot=P=>P&&[mul(omega,P[0]),P[1]],cm=(P,m,n)=>add(sm(P,m),sm(rot(P),n));
const same=(P,Q)=>!P||!Q?P===Q:eq(P[0],Q[0])&&eq(P[1],Q[1]);
const D=[C(-1),zero],R=[zero,one],A=[C(2),C(-3)];
const P4=[minus(r,one),scal(mul(mul(r,minus(r,one)),v),1,2)];
const Q=[mul(pow(u,2),t),div(scal(pow(t,3),-9),minus(pow(t,3),C(2)))];
check(curve(P4)&&curve(Q)&&same(sm(P4,2),D)&&same(sm(Q,-3),R),"basis points");
check(same(cm(Q,1,2),[neg(pow(u,2)),neg(delta)]),"oriented delta division");
const Y0=add(cm(P4,1,2),sm(Q,2)),beta=scal(delta,2);
check(same(sm(Y0,6),nP(A)),"base mark");
// The signed dyadic top. Its derivative is needed at the unique translate h=A.
function fd(P,der) {
  const [x,y]=P,g=minus(minus(C(2),pow(x,2)),scal(x,2));
  if(!der)return div(g,y);
  return minus(scal(plus(x,one),-4),div(mul(scal(pow(x,2),3),g),pow(y,2)));
}
function kh(Hlift,der) {
  let a=zero;
  for(let j=0;j<3;j++)a=plus(a,mul([one,om2,omega][j],fd(add(Hlift,sm(R,j)),der)));
  return div(a,der?pow(beta,2):beta);
}
// Divide two sections with the same multiplier by the group-law secant.
function ratio(H,hl) {
  if(!H)return one;
  if(same(H,A))return div(kh(hl,true),minus(Y0[0],C(2)));
  const P=nP(H),m=same(P,A)?C(-2):div(minus(P[1],A[1]),minus(P[0],A[0]));
  const line=minus(minus(Y0[1],A[1]),mul(m,minus(Y0[0],A[0])));
  return neg(div(mul(kh(hl,false),minus(Y0[0],add(P,A)[0])),line));
}
function miller(P) {
  const [x,y]=P;
  return div(pow(plus(pow(plus(x,one),2),scal(y,3)),2),plus(x,one));
}
// The ratio of the two fixed spectral factors is psi5*psi6/(psi7*psi2*psi3).
function psiEval(P) {
  const [x,y]=P,z=pow(x,3),p2=scal(y,2),p3=mul(scal(x,3),plus(z,C(4))),
  p4=mul(scal(y,4),minus(plus(pow(z,2),scal(z,20)),C(8)));
  const p5=minus(mul(p4,pow(p2,3)),pow(p3,3));
  const p6=mul(div(p3,p2),minus(mul(p5,pow(p2,2)),pow(p4,2)));
  const p7=minus(mul(p5,pow(p3,3)),mul(p2,pow(p4,3)));
  return div(mul(p5,p6),mul(p7,mul(p2,p3)));
}
const h3=[[0,0,1],[0,0,0],[2,1,2]],vals=[];
const m0=miller(Y0);
for(let n=0;n<2;n++)for(let m=0;m<2;m++)for(let a=0;a<3;a++)for(let b=0;b<3;b++) {
  const hl=add(cm(P4,m,n),cm(Q,a,b)),h=cm(hl,2,4),Y=add(Y0,h);
  const z=ratio(h,hl);
  check(eq(mul(m0,pow(z,6)),miller(Y)),"Miller ratio "+[m,n,a,b]);
  const w=scal([one,om2,omega][h3[a][b]],(-1)**(m*n));
  vals.push({index:[m,n,a,b],z:mul(w,z),w:mul(mul(w,z),psiEval(Y))});
}
check(eq(vals.reduce((s,m)=>plus(s,m.z),zero),zero),"full opposite centre");

function integers(z) {
  return Array.from({length:6}, (_,j) => z.n.slice(12*j,12*j+12).map(x => {
    check(72n*x % z.q === 0n,"denominator 72");
    return Number(72n*x/z.q);
  }));
}
check(vals.length===expected.length,"table length");
for (let i=0;i<vals.length;i++) {
  const row={mark:vals[i].index, v:integers(vals[i].z), w:integers(vals[i].w)};
  check(JSON.stringify(row)===JSON.stringify(expected[i]),"table row "+i);
}
function relativeNorm(z,k) {
  const w=sigma(z,k);
  return deg[k]===2 ? mul(z,w) : mul(z,mul(w,sigma(w,k)));
}
function realConjugates(z) {
  const values=[];
  for (const a of [z,sigma(z,1)]) values.push(a,sigma(a,2),sigma(sigma(a,2),2));
  return values;
}
function characteristic(z) {
  let a=[one];
  for (const x of realConjugates(z)) {
    const next=Array(a.length+1).fill(zero);
    for (let i=0;i<a.length;i++) {
      next[i]=minus(next[i],mul(x,a[i]));
      next[i+1]=plus(next[i+1],a[i]);
    }
    a=next;
  }
  for (const c of a) check(c.q===1n && c.n.slice(1).every(x=>x===0n),"unit polynomial");
  check(eq(a[0],one) && eq(a[6],one),"unit polynomial endpoints");
  return a.map(c=>Number(c.n[0]));
}
const realNorms=vals.map(z=>[z.z,z.w].map(x=>relativeNorm(relativeNorm(x,4),3)));
const byColumn=[0,1].map(k=>{
  const unique=[];
  for(const q of realNorms) if(!unique.some(a=>eq(a,q[k]))) unique.push(q[k]);
  check(unique.length===6,"relative norm count");
  return unique;
});
const characteristicRows=byColumn.map(rs=>rs.map(characteristic));
const p=71n,modulus=p*p;
function residue(a,m) {return (a%m+m)%m;}
function modPower(a,n,m) {
  let result=1n;
  while(n>0n) {
    if(n%2n)result=result*a%m;
    a=a*a%m;n/=2n;
  }
  return result;
}
const rRoots=[256n,4785n],tRoots=[585n,1735n,2724n];
for(const x of rRoots)check(residue(x*x-3n,modulus)===0n,"sqrt(3) lift");
for(const x of tRoots)check(residue(x**3n-3n*x*x+1n,modulus)===0n,"cubic lift");
function fermatVector(z) {
  const out=[];
  for(const rRoot of rRoots)for(const tRoot of tRoots) {
    let a=0n;
    for(let c=0;c<3;c++)for(let b=0;b<2;b++)a+=z.n[4*c+2*b]*rRoot**BigInt(b)*tRoot**BigInt(c);
    for(let i=0;i<dim;i++)if(i%2 || i>=12)check(z.n[i]===0n,"nonreal relative norm");
    const value=residue(a*modPower(z.q,p*(p-1n)-1n,modulus),modulus);
    const power=modPower(value,p-1n,modulus)-1n;
    check(power%p===0n,"Fermat quotient integrality");
    out.push(Number(residue(power/p,p)));
  }
  return out;
}
function modularRank(matrix,p) {
  const a=matrix.map(x=>x.map(BigInt));
  let rank=0;
  for(let j=0;j<a[0].length;j++) {
    const k=a.findIndex((v,i)=>i>=rank && residue(v[j],p)!==0n);
    if(k<0)continue;
    [a[rank],a[k]]=[a[k],a[rank]];
    for(let i=rank+1;i<a.length;i++) {
      const x=a[i][j],y=a[rank][j];
      a[i]=a[i].map((v,n)=>residue(y*v-x*a[rank][n],p));
    }
    rank++;
  }
  return rank;
}
const unitRows=byColumn.map(rs=>rs.map(fermatVector));
check(modularRank(unitRows[1],p)===5,"five independent real units");
check(modularRank(unitRows[0],p)===4,"four independent real units");
const vColumns=expected.map(row=>row.v.flat()),wColumns=expected.map(row=>row.w.flat());
check(modularRank(vColumns,p)===35,"independent rational columns");
function rationalRank(matrix) {
  const a=matrix.map(r=>r.map(BigInt));
  let rank=0;
  for(let j=0;j<a[0].length;j++) {
    const k=a.findIndex((r,i)=>i>=rank && r[j]!==0n);
    if(k<0)continue;
    [a[k],a[rank]]=[a[rank],a[k]];
    for(let i=rank+1;i<a.length;i++)if(a[i][j]!==0n) {
      const x=a[i][j],y=a[rank][j];
      const row=a[i].map((v,n)=>y*v-x*a[rank][n]);
      let g=0n;for(const c of row)g=gcd(g,c);
      a[i]=g?row.map(c=>c/g):row;
    }
    rank++;
  }
  return rank;
}
check(rationalRank([...vColumns,...wColumns])===43,"combined rational rank");
const choices=[0,1,2,3,4,9];
const basisMinor=choices.map(i=>Array.from({length:6},(_,j)=>{
  const z=vals[i].z, n=Array(dim).fill(0n);
  for(let h=0;h<12;h++)n[h]=z.n[12*j+h];
  return reduced(n,z.q);
}));
let det=one;
for(let i=0;i<6;i++) {
  let k=basisMinor.findIndex((row,j)=>j>=i&&!eq(row[i],zero));
  check(k>=0,"six-dimensional span");
  if(k!==i){[basisMinor[k],basisMinor[i]]=[basisMinor[i],basisMinor[k]];det=neg(det);}
  const pivot=basisMinor[i][i];det=mul(det,pivot);
  for(let j=i+1;j<6;j++) {
    const q=div(basisMinor[j][i],pivot);
    for(let h=i;h<6;h++)basisMinor[j][h]=minus(basisMinor[j][h],mul(q,basisMinor[i][h]));
  }
}
check(det.q===1728n && JSON.stringify(det.n.slice(0,12).map(Number))===
  "[-15,-15,11,7,33,27,-17,-19,-6,-12,2,8]","exact sixth minor");
console.log(JSON.stringify({rows:vals.length,radicalRank:6,rationalRank:35,
  combinedRationalRank:43,characteristicRows,fermat71:unitRows}));

# 四、八、十二阶固定系数的字典递推证书

本文是 `2026-12-07-all-fixed-index-neighbors-and-nearly-full-rank-of-the-original-orbit.md` §3 的可执行附件。在 $P_4=0$ 且 $g\ne0$ 的分支，把权归一化为 $f=g=1$ 后有 $Y=24-6X$。以下程序在 $\mathbf F_{101}$ 按 $4f^2\partial_Z$ 迭代，生成 $4^{k-1}P_k$。此处的 $101$ 只是检验两个固定整数多项式在特征零互素的证明素数。两多项式的实际次数分别是 $3,5$，模 $101$ 仍是 $3,5$，常数非零末余式证明其整结式非零。本程序保存可复现实现，曾用相同递推得到原稿所列输出，本次再次执行得到下列结果。

```javascript
function certificate() {
// The sole field in this certificate is F_101. Polynomials are stored low term first.
const mod = n => (n % 101 + 101) % 101;
function trim(p) {
  while (p.length && p[p.length-1] === 0) p.pop();
  return p;
}
function remainder(a,b) {
  const p = a.slice();
  let inverse = 1;
  while (mod(inverse*b[b.length-1]) !== 1) inverse++;
  while (p.length >= b.length) {
    const j = p.length-b.length;
    const c = mod(inverse*p[p.length-1]);
    for (let i=0;i<b.length;i++) p[j+i]=mod(p[j+i]-c*b[i]);
    trim(p);
  }
  return p;
}
function derivative(poly) {
  const out = new Map();
  function add(indices,value) {
    if (!value) return;
    const key = indices.join(',');
    const coefficient = mod((out.get(key)||0)+value);
    if (coefficient) out.set(key,coefficient); else out.delete(key);
  }
  for (const [key,k] of poly) {
    const [a,b,c,d] = key.split(',').map(Number); // f,g,X,Y
    add([a+1,b+1,c,d],4*a*k);
    add([a+3,b-1,c+1,d],-b*k);
    add([a+2,b,c-1,d+1],8*c*k);
    add([a+2,b,c+2,d-1],12*d*k);
  }
  return out;
}
function specialize(poly) {
  const acc = [];
  for (const [key,k] of poly) {
    const [a,b,c,d]=key.split(',').map(Number);
    let t=[k];
    for (let i=0;i<d;i++) {
      const next=Array(t.length+1).fill(0);
      for (let j=0;j<t.length;j++) {
        next[j]=mod(next[j]+24*t[j]);
        next[j+1]=mod(next[j+1]-6*t[j]);
      }
      t=next;
    }
    while (acc.length<c+t.length) acc.push(0);
    for (let j=0;j<t.length;j++) acc[j+c]=mod(acc[j+c]+t[j]);
  }
  return trim(acc);
}
let poly=new Map([['2,0,0,0',1]]);
const result={};
for (let k=1;k<=12;k++) {
  if ([4,8,12].includes(k)) result[k]=specialize(poly);
  if(k<12) poly=derivative(poly);
}
let a=result[12], b=result[8];
const chain=[];
while (b.length) {
  const c=remainder(a,b);
  if(c.length) chain.push(c);
  a=b; b=c;
}
return {specializations:result,euclidean:chain};
}
console.log(JSON.stringify(certificate()));
```

实际输出

```json
{"specializations":{"4":[],"8":[36,28,25,91],"12":[14,54,41,5,97,97]},"euclidean":[[100,66,46],[78,75],[5]]}
```

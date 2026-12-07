# A fourth-power condition at either contact of square \(c_4\)

Let \(E/\mathbf Q\) be non-CM and let \(c_4(E)\) be a rational square. Write \(J(E)=m/n\) in lowest terms, \(n>0\). If either
\[
 \forall q\ge5,\quad 4\mid v_q(m),
 \qquad\text{or}\qquad
 \forall q\ge5,\quad 4\mid v_q(m-1728n)                         \tag{1}
\]
(the indices \(q\) are primes), then every \(p>37\) has full residual image. The denominator is arbitrary. This complements the two conditions with exponent three in R2106. Neither contact is required to be a fourth power at two or three.

## The two power equations

Use the signed, coprime coordinates from the [two cubic-contact calculation](2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md) and the [two Cartan fields and all-depth pole calculation](2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md):
\[
 S=a+b,\quad D=a-b,\quad t=D/S,\qquad J={432S^2\over ab},\qquad
 J-1728={432D^2\over ab}.
\]
Here \(abSD\ne0\); \(S=0\) and \(D=0\) are the excluded CM values \(0,1728\). At every \(q\ge5\) the two reduced contact numerators have exponents \(2v_q(S)\) and \(2v_q(D)\). A hypothetical exceptional prime \(p>37\) forces the true Cartan field to be \(I=\mathbf Q(i)\) or \(M=\mathbf Q(\sqrt{-3})\). If \(2\mid ab\), then \(v_2(ab)=1\) and \(K=I\). Every prime \(q\ge5\) dividing \(ab\) is a pole with \(p\mid v_q(ab)\) and \(q\equiv\pm1\bmod p\). Also \(v_3(ab)\le3\).

Consequently \(a=A x^p,\ b=B y^p\), where \(A,B>0\) are their coprime positive two- and three-parts and \(xy\) is odd and prime to three. Depending on (1) take \(S\) or \(D\), using \(-y\) for the difference and simultaneous negation of the two signed \(p\)-th powers if the selected contact is negative. The resulting primitive equation is
\[
                   A x^p+B y^p=Cz^2,\qquad C\in\{1,2,3,6\}.
\]
Term order is free. These signs choose the auxiliary equation; the original local tests always use the same \(E_t:Y^2=X^3-3X+2t\) up to quadratic twist. The three integers \(Ax,By,Cz\) are pairwise coprime. The case \(|xy|=1\) has \(|ab|\mid432\), hence \(J\) is integral and R2106 applies. When \((ab,6)=1\), \(A=B=1\), and Bennett–Skinner Theorem 1.1 itself rules out both equations for \(p>37\). More generally, on this same residual branch either signed contact can have positive squarefree kernel in \(\{1,2,3,5,6,10,11,13,17\}\) with the same conclusion.

For the others use Bennett–Skinner's curve
\[
 F:\quad Y^2=X^3+2CzX^2+C B y^p X.
\]
Only cases (i) and (ii) of their Section 2 occur. In (i), the two signed odd summands are opposite modulo four, so one can be chosen to satisfy their normalization. In (ii), select the even coefficient as \(B\) if the coefficient pair is even. Lemmas 2.1, 3.2 and 3.3 give a newform of trivial character and weight two of **exact** level
\[
       N=2^\alpha\prod_{r\mid C}r^2\prod_{r\mid AB}r
\]
with \(\alpha=5\) in the all-odd case and \(\alpha=6\) when \(2\parallel AB\) or \(2\parallel C\). The displayed products include two. All coefficients are \(p\)-power free and \(p\nmid ABC\). Thus the remaining levels and admissible fields are

| Original parameter | Auxiliary levels | Original field |
|---|---|---|
| \(2\mid ab\) | \(128,384,1152\) | \(I\) |
| \(2\nmid ab,\ 3\mid ab\) | \(96,768\) | \(I\) or \(M\) |

See [Bennett–Skinner, *Ternary Diophantine Equations via Galois Representations and Modular Forms*, Theorem 1.1 and Sections 2–3](https://doi.org/10.4153/CJM-2004-002-2).

## The original and the auxiliary trace at the same prime

Take \(q=5,7,11,13,17,19,23,29,31,37\) which is inert in the **original** \(K\). There is no pole at these primes since \(q<p-1\). When \(S\) is a unit at \(q\), the good model \(E_t\) has trace zero by the outer Cartan sign and Hasse. The possible \(t\bmod q\) thus avoid \(\pm1\) and satisfy the explicit trace test below. When \(q\mid S\), the original potentially good reduction has \(j=0\). Over a totally ramified good-reduction extension, Frobenius of the unchanged residue field is still outside the Cartan because \(K_q\) is unramified quadratic. Its trace is therefore zero and \(q\equiv2\bmod3\). This also covers those \(S\) whose valuation is a multiple of three.

When \(Cz\) is a \(q\)-unit, \(F\) is the quadratic twist by \(Cz\) of a good curve
\[
     Y^2=X^3+2X^2+\frac{1+u}{2}X.
\]
For the first contact \(u=\pm t\) and for the second \(u=\pm1/t\). Both signs are already covered by iterating the original \(t\)'s: changing \(t\) to \(-t\) preserves the trace-zero condition by quadratic twisting. At \(q\mid Cz\), necessarily \(q\mid z\); the \(X\) coefficient is nonzero, giving one of the good quartic twists \(Y^2=X^3+dX\). For the first contact this is at \(t=\infty\), allowed only at \(q\equiv2\bmod3\); for the second it is at \(t=0\), when the original \(j=1728\) must be supersingular. At the opposite endpoint the auxiliary finite formula has \(u=0\). Taking absolute traces permits all quadratic twists. In particular both orientations give the singleton zero at \(q=7\); the respective absolute lists at \(5\) are \(\{2,4\}\) and \(\{0\}\).

## Verification at the five exact levels

The dimensions of the new spaces, in increasing order \(96,128,384,768,1152\), are \(2,4,8,16,20\). For example compute the genus of \(X_0(N)\) from its index, its elliptic points and its cusps, then subtract the old multiplicities \(\tau(N/d)\) for proper divisors \(d\). The 42 elliptic curves below are one original Cremona representative per rational isogeny class at those levels. The ten displayed primes distinguish all their systems within each level. Every one fails at least one required trace list for each possible field and contact. For rational coefficients, incongruent absolute traces here exclude every \(p>37\) because \(4\sqrt{37}<37\). This accounts for the *entire* spaces away from \(768\). The input equations come from Cremona’s allcurves table (Git blob identifier `baab5801d7f81e1d5c44f5eb5acf4f1e100bc90b`; a [branch link](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.00000-09999) is also available).

For the remaining eight dimensions we compute the characteristic polynomials on the whole complement, independently for \(T_5,T_7\). The definite algebra of discriminant three has the class-number-one maximal order \(\mathcal O=\mathbf Z[\omega]+\mathbf Z[\omega]j\), with \(\omega^2+\omega+1=0,\ j^2=-1,\ j\omega=\bar\omega j\). Its twelve units are exactly the norm-one elements (the norm is \(N(x)+N(y)\)). The order has reduced discriminant three; its one unit orbit accounts for the full mass \((3-1)/12=1/6\) with units modulo signs. At \(2^e\), let \(P_e(Z)\) be the characteristic polynomial of the indicated good Hecke operator on the functions on \(\mathcal O^\times\backslash\mathbf P^1(\mathbf Z/2^e)\). These functions carry the weight-two Brandt action with Eichler level \(2^e\), and the matrix for \(T_q\) counts each left unit class of norm-\(q\) elements once, acting on the projective point; no vertex stabilizer is divided out in this action on functions. The definite Jacquet–Langlands correspondence identifies its nonconstant systems with the \(3\)-new forms of level \(3\cdot2^e\). Locally at three the maximal order allows exactly unramified twists of Steinberg under transfer; there is no \(3\)-old term. The sole Eisenstein constant system has the same multiplicity one at all these levels. At two a cuspidal new system at conductor exponent \(j\le e\) occurs with multiplicity \(e-j+1\). Therefore the exact-level-\(768\) polynomial is
\[
                        P_8P_6/P_7^2 .
\]
The constant cancels and each lower exponent has net multiplicity zero. For the explicit projective-line and norm-element method see [Dembélé–Voight, *Explicit methods for Hilbert modular forms*, definite method](https://jvoight.github.io/articles/hmf-crm-bcn-053024.pdf).

The computation represents \(\omega\) by multiplication on the basis \(1,\omega\), and \(j\) by \(x\mapsto\beta\bar x\) with \(N(\beta)=-1\bmod 2^e\). These operators give the full matrix algebra over \(\mathbf Z/2^e\): modulo two, multiplication on \(\mathbf F_4\) and multiplication followed by conjugation are linearly independent two-dimensional spaces; lift by Nakayama. The norm bound gives \(|a|,|b|\le2\sqrt q\) for each Eisenstein pair. The two projective charts are \((x:1)\) and \((1:2y)\).

After exact division by the eight known rational linear factors at \(768\), each of \(T_5,T_7\) has polynomial \((Z^2-8)^2(Z^2-12)^2\). For \(K=I\) the trace at seven must reduce to zero, incompatible with either square \(8,12\). For \(K=M\) the squares of the allowed traces at five are \(0,4,16\), all distinct modulo \(p>37\) from \(8,12\). These are separate one-prime exclusions; no pairing of the two characteristic polynomials or of their eigenvectors is used. This finishes (1), including all signed parameters and all residual primes under consideration.

## Fixed computation

The JavaScript below was executed with exact integer matrices; its small finite-field point counts are also exact. It uses only the five fixed levels and ten auxiliary primes.

```javascript
const rows = [[96,"a",[0,1,0,-2,0]],[96,"b",[0,-1,0,-2,0]],[128,"a",[0,1,0,1,1]],[128,"b",[0,1,0,3,-5]],[128,"c",[0,-1,0,1,-1]],[128,"d",[0,-1,0,3,5]],[384,"a",[0,1,0,-3,-3]],[384,"b",[0,-1,0,2,-2]],[384,"c",[0,1,0,2,2]],[384,"d",[0,-1,0,-3,3]],[384,"e",[0,1,0,-6,-18]],[384,"f",[0,-1,0,-6,18]],[384,"g",[0,-1,0,-35,-69]],[384,"h",[0,1,0,-35,69]],[768,"a",[0,-1,0,-23,51]],[768,"b",[0,-1,0,1,3]],[768,"c",[0,1,0,-23,-51]],[768,"d",[0,1,0,-7,5]],[768,"e",[0,-1,0,-3,-9]],[768,"f",[0,-1,0,-7,-5]],[768,"g",[0,1,0,-3,9]],[768,"h",[0,1,0,1,-3]],[1152,"a",[0,0,0,-9,-10]],[1152,"b",[0,0,0,-6,-4]],[1152,"c",[0,0,0,-81,-270]],[1152,"d",[0,0,0,-6,4]],[1152,"e",[0,0,0,15,38]],[1152,"f",[0,0,0,6,20]],[1152,"g",[0,0,0,-21,34]],[1152,"h",[0,0,0,-21,-34]],[1152,"i",[0,0,0,-318,2180]],[1152,"j",[0,0,0,-318,-2180]],[1152,"k",[0,0,0,-57,-430]],[1152,"l",[0,0,0,-54,108]],[1152,"m",[0,0,0,-9,10]],[1152,"n",[0,0,0,-54,-108]],[1152,"o",[0,0,0,-81,270]],[1152,"p",[0,0,0,-30,52]],[1152,"q",[0,0,0,-30,-52]],[1152,"r",[0,0,0,15,-38]],[1152,"s",[0,0,0,6,-20]],[1152,"t",[0,0,0,-57,430]]];
const levels = [96,128,384,768,1152];
const primes = [5,7,11,13,17,19,23,29,31,37];
const mod = (x,n) => ((x % n) + n) % n;
function inverse(x,n) {
  for (let k = 1; k < n; k++) if (mod(x*k,n) === 1) return k;
  throw Error("nonunit");
}
function symbols(q) {
  const v = Array(q).fill(-1);
  v[0] = 0;
  for (let x = 1; x < q; x++) v[mod(x*x,q)] = 1;
  return v;
}
function trace(curve,q) {
  const [a1,a2,a3,a4,a6] = curve, chi = symbols(q);
  let total = 0;
  for (let x = 0; x < q; x++) {
    const disc = (a1*x+a3)**2 + 4*(x**3+a2*x*x+a4*x+a6);
    total -= chi[mod(disc,q)];
  }
  return total;
}
function traceLists(q) {
  const result = [new Set(),new Set()];
  function put(row,value) { result[row].add(Math.abs(value)); }
  function finite(t) { return trace([0,2,0,mod((1+t)*inverse(2,q),q),0],q); }
  function quartic(row) {
    for (let d = 1; d < q; d++) put(row,trace([0,0,0,d,0],q));
  }
  for (let t = 0; t < q; t++) {
    if (t === 1 || t === q-1 || trace([0,0,0,-3,2*t],q) !== 0) continue;
    put(0,finite(t));
    if (t) put(1,finite(inverse(t,q))); else quartic(1);
  }
  if (q % 3 === 2) { quartic(0); put(1,finite(0)); }
  return result.map(s=>[...s].sort((a,b)=>a-b));
}
const lists = Object.fromEntries(primes.map(q=>[q,traceLists(q)]));
const signatures = new Map(levels.map(n=>[n,new Set()]));
const misses = [];
for (const [n,label,curve] of rows) {
  const signature = primes.map(q=>trace(curve,q)).join(",");
  signatures.get(n).add(signature);
  const fields = [128,384,1152].includes(n) ? [-1] : [-1,-3];
  for (const field of fields) for (let side = 0; side < 2; side++) {
    const found = primes.some(q=>symbols(q)[mod(field,q)] === -1 &&
      !lists[q][side].includes(Math.abs(trace(curve,q))));
    if (!found) misses.push([n,label,field,side]);
  }
}
console.log("lists",JSON.stringify(lists));
console.log("distinct rational systems",levels.map(n=>signatures.get(n).size));
console.log("survivors",JSON.stringify(misses));
if (misses.length || levels.map(n=>signatures.get(n).size).join()!=="2,4,8,8,20")
  throw Error("rational verification");
function brandt(n,q) {
  const residue = x => mod(x,n);
  function product(a,b) {
    return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(residue);
  }
  const norm = (a,b) => a*a-a*b+b*b;
  const eisenstein = (a,b) => [a,-b,b,a-b].map(residue);
  let beta;
  for (let a=0; a<n && !beta; a++) for (let b=0; b<n && !beta; b++)
    if (residue(norm(a,b))===n-1) beta = [a,b];
  const j = product(eisenstein(...beta),[1,-1,0,-1]);
  function elements(m) {
    const found=[], bound=2*Math.floor(Math.sqrt(m))+2;
    for (let a=-bound;a<=bound;a++) for (let b=-bound;b<=bound;b++)
      for (let c=-bound;c<=bound;c++) for (let d=-bound;d<=bound;d++) {
        if (norm(a,b)+norm(c,d)!==m) continue;
        const x=eisenstein(a,b), yj=product(eisenstein(c,d),j);
        found.push(x.map((v,i)=>residue(v+yj[i])));
      }
    return found;
  }
  const units=elements(1), seen=new Set(), reps=[];
  for (const a of elements(q)) {
    if (seen.has(a.join())) continue;
    reps.push(a);
    for (const u of units) seen.add(product(u,a).join());
  }
  if (units.length!==12 || reps.length!==q+1) throw Error("Hecke cosets");
  function action(m,t) {
    const x=t<n?t:1, y=t<n?1:2*(t-n);
    const u=residue(m[0]*x+m[1]*y), v=residue(m[2]*x+m[3]*y);
    return v%2 ? residue(u*inverse(v,n)) : n+residue(v*inverse(u,n))/2;
  }
  const orbit=Array(3*n/2).fill(-1), points=[];
  for (let t=0;t<orbit.length;t++) {
    if (orbit[t]>=0) continue;
    const k=points.length;
    points.push(t);
    for (const u of units) orbit[action(u,t)] = k;
  }
  return points.map(t=>reps.map(a=>orbit[action(a,t)]));
}
function charpoly(adj) {
  const n=adj.length, coeff=[1n];
  let matrix=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
  for (let k=1;k<=n;k++) {
    const next=adj.map(row=>Array.from({length:n},(_,j)=>
      row.reduce((s,i)=>s+matrix[i][j],0n)));
    const tr=next.reduce((s,row,i)=>s+row[i],0n);
    if (tr%BigInt(k)) throw Error("trace denominator");
    const c=-tr/BigInt(k);
    coeff.push(c);
    for (let i=0;i<n;i++) next[i][i]+=c;
    matrix=next;
  }
  return coeff;
}
function multiply(a,b) {
  const c=Array(a.length+b.length-1).fill(0n);
  for (let i=0;i<a.length;i++) for (let j=0;j<b.length;j++) c[i+j]+=a[i]*b[j];
  return c;
}
function divide(a,b) {
  const rem=a.slice(), c=[];
  for (let i=0;i<=a.length-b.length;i++) {
    const value=rem[i]; c.push(value);
    for (let j=0;j<b.length;j++) rem[i+j]-=value*b[j];
  }
  if (rem.some(v=>v!==0n)) throw Error("polynomial remainder");
  return c;
}
for (const q of [5,7]) {
  const polys=[64,128,256].map(n=>charpoly(brandt(n,q)));
  let poly=divide(multiply(polys[0],polys[2]),multiply(polys[1],polys[1]));
  for (const [n,label,curve] of rows) if (n===768)
    poly=divide(poly,[1n,-BigInt(trace(curve,q))]);
  const factor=multiply([1n,0n,-8n],[1n,0n,-12n]);
  if (poly.join()!==multiply(factor,factor).join()) throw Error("new quotient");
  console.log("residual",q,poly.join(","));
}
```

The execution returned

```text
lists {"5":[[2,4],[0]],"7":[[0],[0]],"11":[[0,6],[0,6]],"13":[[2],[2]],"17":[[2,8],[6]],"19":[[2],[0]],"23":[[0],[0]],"29":[[4,8,10],[0,4]],"31":[[0,8],[0,10]],"37":[[2],[6]]}
distinct rational systems [2,4,8,8,20]
survivors []
residual 5 1,0,-40,0,592,0,-3840,0,9216
residual 7 1,0,-40,0,592,0,-3840,0,9216
```

The following independent PARI/GP reproduction runs through the five complete new spaces directly, using field norms. The preceding JavaScript supplies the reported executed certificate.

```gp
Q=[5,7,11,13,17,19,23,29,31,37];
trE(q,t)=-sum(x=0,q-1,kronecker(x^3-3*x+2*t,q));
trF(q,t)=abs(sum(x=0,q-1,kronecker(x^3+2*x^2+lift(Mod(1+t,q)/2)*x,q)));
tr4(q)=Set(vector(q-1,d,abs(sum(x=0,q-1,kronecker(x^3+d*x,q)))));
anNorm(t)=if(type(t)=="t_POLMOD",abs(norm(t)),abs(t));
{
T=matrix(2,#Q);
for(i=1,#Q,
  q=Q[i]; a=[]; b=[];
  for(t=0,q-1,
    if(t==1 || t==q-1 || trE(q,t)!=0,next);
    a=setunion(a,[trF(q,t)]);
    if(t,b=setunion(b,[trF(q,lift(Mod(1,q)/t))]),b=setunion(b,tr4(q)))
  );
  if(q%3==2,a=setunion(a,tr4(q)); b=setunion(b,[trF(q,0)]));
  T[1,i]=a; T[2,i]=b
);
Nlist=[96,128,384,768,1152];
for(z=1,#Nlist,
  N=Nlist[z]; basis=mfeigenbasis(mfinit([N,2],0)); dims=0;
  D=if(N==96 || N==768,[-1,-3],[-1]);
  for(fno=1,#basis,
    f=basis[fno]; dims+=poldegree(mfparams(f)[4]); v=mfcoefs(f,37);
    for(k=1,#D,for(side=1,2,
      g=0;
      for(i=1,#Q,
        q=Q[i]; if(kronecker(D[k],q)!=-1,next);
        u=v[q+1];
        g=gcd(g,anNorm(prod(j=1,#T[side,i],u^2-T[side,i][j]^2)))
      );
      if(g==0 || vecmax(factor(max(2,g))[,1])>37,error("survivor",[N,fno,D[k],side,g]))
    ))
  );
  print(N," dimension ",dims," all excluded")
)
}
```

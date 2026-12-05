# Both fixed old projections have a unit first-neighbour sum of squares for every sufficiently large split study prime

**Proved intermediate result.** Let $p\equiv1\bmod4$ be prime, $p\nmid 2\cdot3\cdot73\cdot137$. Use the fixed Hamilton algebra, the old test vectors, and the *unnormalized* toric weights of [R36](R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md). Normalize its dyadic vectors to the primitive integral vectors in (2) below. Let $x_a$, $a\in{\mathbb P}^1(\mathbb F_p)$, denote all the first neighbours of the standard vertex at $p$, with the two Gaussian axes included. With $V_d$ the original old-weighted function in R36, put
$$
 E_d(p)=\sum_a V_d(x_a)^2.
$$
Both axis summands vanish. For every sufficiently large such $p$,
$$
 \begin{aligned}
 E_{137}(p)&=(p+1)\frac{1262080}{9453}+O(\sqrt p),
 &p\nmid E_{137}(p),\\
 E_{219}(p)&=(p+1)\frac{1044480}{2701}+O(\sqrt p),
 &p\nmid E_{219}(p).
 \tag{1}
 \end{aligned}
$$
The constants in the error are absolute for these two fixed rows. The sphere in (1) retains the individual tame classes. R36 first sums those classes in its principal toric group ring. In particular (1) supplies a unit of an actual integer for each large split $p$, while the original augmentation coefficient $s_d$ and the infinitude of successful study primes are still open.

## 1. Fixed dyadic normalization

Write $H$ for the Hurwitz order with $i^2=j^2=-1,\ k=ij=-ji$. Its Hamilton quaternion algebra is split at every odd prime. The conductor exponent 5 of $f_{32}$ at 2 implies that the division-algebra representation is trivial on $1+\mathfrak P^4=1+4H_2$. The equality between the JL conductor and the least $n\ge1$ for which $1+\mathfrak P^{n-1}$ acts trivially is explicitly stated in Martin, *The basis problem revisited*, Trans. Amer. Math. Soc. 373 (2020), 4523–4559, §2.2 ([published article](https://doi.org/10.1090/tran/8077), [author text](https://kimballmartin.github.io/papers/basis-prob.pdf)). Use the unmarked spherical space at every odd place and invariance under ${\mathbb Z}_2[i]^\times$. The order $H$ has right ideal class number one by its norm-Euclidean algorithm. For the integral dyadic-unit representatives, the finite double quotient is
$$
 H^\times\backslash(H/4H)^\times/({\mathbb Z}[i]/4)^\times .
$$
Representatives in the order used below are $1,\ 1+i+k,\ 1+2j,\ 1+i+j$. Their orbit sizes are $48,48,48,48$. The $3$- and $5$-Hecke operators on these four values, and the permutation for $1+i$, are
$$
 T_3=\begin{pmatrix}0&2&0&2\\2&0&2&0\\0&2&0&2\\2&0&2&0\end{pmatrix},
 \qquad
 T_5=\begin{pmatrix}2&0&4&0\\0&2&0&4\\4&0&2&0\\0&4&0&2\end{pmatrix},
 \qquad w=(2\ 4).
$$
Here global left multiplication by $(1+i)^{-1}$ returns the dyadic idele multiplied on the right by $1+i$ to a unit. Odd components of this global element are units. The test lines in R36 have respectively $+$ and $-$ character at $1+i$, and $a_5(f_{32})=-2$. The two primitive normalizations are therefore
$$
 \Phi_+=(1,0,-1,0),\qquad\Phi_-=(0,1,0,-1).
 \tag{2}
$$
Changing the common sign of either line has no effect on (1).

Every first-neighbour right ideal of norm $p$ has a unique integral generator $\alpha=x+yi+zj+wk$ with $x\equiv1\bmod4$ and $y,z,w$ even. Indeed $H^\times$ maps onto the 12 units of $H/2H$ (its kernel is $\{\pm1\}$). An odd-norm generator can therefore be right-adjusted to lie in $1+2H$, hence in integral coordinates. Multiplying an integral odd-norm quaternion by a half-integral Hurwitz unit gives half-integral, nonintegral coordinates. Exactly the eight Lipschitz units preserve integrality. An integral norm $1\bmod4$ has one odd coordinate, which the eight units place uniquely in the real coordinate with sign $1\bmod4$. Neighbours are the $p+1$ image lines of the rank-one reductions in $H/pH=M_2(\mathbb F_p)$.

On integral odd-norm representatives both (2) transform under this $\alpha$, or its inverse, by
$$
             \sigma(\alpha)=(-1)^{(z+w)/2}.
 \tag{3}
$$
In fact $\alpha$ commutes with every integral quaternion modulo $4H_2$, as commutators of integral quaternions are divisible by 2 and $\alpha\equiv1$ modulo 2 in Lipschitz coordinates. Right multiplication by $1+2i,1+2j,1+2k$ acts on the four representatives by $\mathrm{id},(1\ 3)(2\ 4),(1\ 3)(2\ 4)$, respectively. This computation descends on the subset represented by integral units: for an integral representative equal to $u r v$ modulo $4H_2$, commute $\alpha$ with $r,v$, so its right action has the stated representative class. These three elements generate the required residues of $\alpha$. Formula (3) will square out; assigning the sign before doing so preserves the original odd-level vector.

## 2. The two actual old rows

For $d=137$ put $\mathcal Q_d=\{137\}$, and for $d=219$ put $\mathcal Q_d=(3,73)$. Let $X_d=\prod_{q\in\mathcal Q_d}\mathbb P^1(\mathbb F_q)$. At a split $q$, fix one root $I^2=-1\bmod q$ and identify $i$ with $\operatorname{diag}(I,-I)$ and $j$ with $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. The old translated spherical test gives the orbit of $(1:1)$ and its weight is $v_q(u)=(u/q)$ for $u\in\mathbb F_q^\times$, with both axes weighted zero. At 3 use $i=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $j=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$. Its torus moves the line $(1:0)$ through all four lines. The nontrivial quadratic on $\mathbb F_9^\times/\mathbb F_3^\times$ is the character of the norm on $\mathbb F_3^\times$, so its weight at $(u:1)$ is $((1+u^2)/3)$, and at infinity it is 1. Changes of split coordinates or old base direction allowed by R36 just reindex the old functions compatibly or multiply a whole row by a sign. Set $v_d=\bigotimes v_q$.

For $y\in X_d$, take the norm-$d$ right ideal specified by the local image line at each $q\mid d$ and no changes at other primes. Concretely its reduction at $q$ consists of matrices with both columns in $y_q$. Its index in $H$ is $d^2$, so a right generator $\delta_y$ has norm $d$; it can be chosen integral by the preceding unit argument. Define
$$
 W_d(y)=\Phi_{\pm}(\delta_y^{-1}\ {\rm at}\ 2).
$$
The sign in (2) is $+$ for 137, $-$ for 219. Changing the generator on the right changes its inverse by a left Hurwitz unit at 2. The inverse and the quaternion conjugate have the same projective value because $d$ is an odd central unit.

Let $(\rho(g)W)(y)=W(g^{-1}y)$, and use the sum inner product. The old weights are inserted on the left of the local old test translation, as in R36. At the moving neighbour represented by $\alpha$, left multiplication by $\alpha^{-1}$ changes $y$ to $\alpha^{-1}y$. Then left multiplication by $\delta_{\alpha^{-1}y}^{-1}$ removes those old neighbours, leaving dyadic value at $\delta_{\alpha^{-1}y}^{-1}\alpha^{-1}$. The remaining odd local components are spherical units. Thus exactly
$$
 V_d(x_\alpha)=\sigma(\alpha)\,
     \langle v_d,\rho(\alpha\bmod d) W_d\rangle .
 \tag{4}
$$
There is no factor $1/2$ in (4); the unit quotient in R36 that produces the $1/2$ occurs when summing over the moving torus. Each old torus class used here is counted once. At a Gaussian axis $\alpha\in\mathbb Z[i]$, its old action preserves $v_d$ up to sign. Because $\langle v_d,W_d\rangle=0$, both terms are zero.

All entries of $W_{137}$ and $W_{219}$ are $1$ or $-1$. The sum of $W_{137}$ is $-22$. For $W_{219}$ the sums over each complete 73-direction row, in the order $0,1,2,\infty$ at 3, are $(6,-6,-6,6)$; each of the 74 column sums over 3 is zero. Both fixed inner products $\langle v_d,W_d\rangle$ vanish. The verifier below constructs every entry from the norm-$d$ ideals, checks no entry is omitted or repeated, and constructs the dyadic matrices independently of any study $p$.

## 3. Equidistribution with specified determinants

For completeness we give a coset-theta proof, so a product-modulus Cayley-graph hypothesis is unnecessary. Take $M=4d$, $L=M\mathbb Z^4$, quadratic form $Q(x)=\sum x_i^2$ and bilinear form $2x\cdot y$. For $\delta\in\mathbb Z^4/M\mathbb Z^4$ write $\theta_\delta=\sum_{x\equiv\delta\bmod M}q^{Q(x)}$. Let $h$ be any element of $\prod_{q\mid d}\mathrm{SL}_2(\mathbb F_q)$. It acts on the old residue $H/dH$ by left multiplication. Prescribe identity at 2. Lift each odd matrix modulo $q^2$ with determinant 1 (one cofactor is a unit), using $H/q^2H=M_2(\mathbb Z/q^2)$; this also follows from splitness at odd $q$. By CRT, the resulting left action is an isometry on the discriminant module
$$
 A=(\mathbb Z/2M^2)^4,\qquad Q_A(t)=\frac{\sum t_i^2}{4M^2}\pmod1 .
$$
Indeed the matrix preserves the norm modulo $4M^2$ by taking identity at the full dyadic part and norm-one left multiplication at each odd part. It fixes 0 and sends the integral coset $2M\delta$ in $A=L'/L$ to $2M h\delta$. Here $h\delta$ means the CRT transform of the old residues fixing $\delta\bmod4$.

The vector-valued theta of $L$ transforms by the weight-two Weil representation of $A$. Each isometry of $A$ commutes with its $S,T$ operators, by preservation of the quadratic form and of its associated Fourier pairing; the constant vector at the standard cusp is $e_0$. At every translated cusp its constant vector is consequently fixed by $h$. The difference $\theta_\delta-\theta_{h\delta}$ is a cusp form on $\Gamma(4M^2)$. Since its exponents are integral it is also invariant under $T$, so it lies on $\Gamma_1(4M^2)$. See Scheithauer, *The Weil representation of $SL_2(\mathbb Z)$ and some applications*, IMRN 2009, 1488–1545, introduction and Proposition 4.3 ([author text](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf)). Decompose into the fixed newforms and their old degeneracy translates. Deligne, *La conjecture de Weil I*, Theorem 8.2 ([published text](https://www.numdam.org/item/10.1007/BF02684373.pdf)), gives
$$
 [q^p](\theta_\delta-\theta_{h\delta})=O_d(\sqrt p).
$$
The constant can be taken simultaneous for the finitely many choices of $\delta,h$. Only $p\nmid 2d$ is in use.

For each of the admitted primary classes modulo 4, the old invertible matrices of **specified determinant $p\bmod q$** form one orbit of this product of special linear groups. Hence the counts in all those residue cells agree up to $O_d(\sqrt p)$. Adding the finitely many dyadic classes and using the exact $p+1$ primary generators gives, for any fixed function $F$ of the old projective reductions,
$$
 \sum_{N\alpha=p\ {\rm primary}} F(\alpha\bmod d)
 = (p+1)\operatorname{Avg}_{\det=p} F+O_{d,F}(\sqrt p).
 \tag{5}
$$
This average is uniform on the product of the prescribed determinant cells; on projectivization each is the appropriate $\mathrm{PSL}_2(\mathbb F_q)$ coset. No determinant square-class restriction on $p$ has been discarded.

## 4. The fixed means

Write $S_q=\mathbb C[\mathbb P^1(\mathbb F_q)]^0$ for the orthogonal complement of the constants. The special linear projective action is doubly transitive: inside the stabilizer of infinity the translations already act transitively on the affine points. Its permutation representation therefore has endomorphism dimension two, and $S_q$ is irreducible of dimension $q$, including $q=3$. The exterior tensor product $S=\bigotimes_{q\mid d}S_q$ is irreducible for the product group, has dimension $d$, and contains $v_d$. Write $W_d^{\mathrm{eff}}$ for the orthogonal projection of $W_d$ into $S$. Every fixed determinant representative preserves $S$ isometrically. Schur averaging over the indicated coset gives
$$
 \operatorname{Avg}_{\det=p}
  |\langle v_d,\rho(g)W_d\rangle|^2
 =\frac{\|v_d\|^2\|W_d^{\mathrm{eff}}\|^2}{d}.
$$
For 137 the norms squared are $136$ and $138-22^2/138$. For 219 they are $4\cdot72=288$ and $296-4\cdot6^2/74$: the zero column sums put $W_{219}$ in $S_3$ in the first variable, and subtracting the four row means then projects to $S_{73}$ in the second. These are exactly the two fractions in (1). They are strictly between 133 and 134, and 386 and 387, respectively. Applying (5) to the square in (4) proves (1), as any multiple of $p$ would make $E_d(p)/p$ an integer tending to the indicated noninteger.

## Fixed finite verifier

The following code only uses norms $3,5,137,219$, independent of the variable $p$. Writing out `W1.W` and `W2.W` prints the two fixed old vectors in affine-residue order with infinity last in each variable.

```javascript
// Node.js, or any ECMAScript 2020 interpreter.
const mod = (x, m) => (x % m + m) % m;
const key = v => v.join(",");
const adj = ([a,b,c,d]) => [a,-b,-c,-d];
// All quaternion coordinates in the following dyadic functions are doubled.
function mul([a,b,c,d], [e,f,g,h]) {
  return [a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
          a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e].map(x => x/2);
}
const times2 = v => v.map(x => 2*x);
const lipschitz = [];
for (let i=0; i<4; i++) for (const s of [-2,2]) {
  const e=[0,0,0,0]; e[i]=s; lipschitz.push(e);
}
const units = [...lipschitz];
for (let m=0; m<16; m++)
  units.push([0,1,2,3].map(i => (m>>i)&1 ? 1 : -1));
const tor = [];
for (let a=0;a<4;a++) for (let b=0;b<4;b++)
  if ((a+b)%2) tor.push([2*a,2*b,0,0]);
function residue([a,b,c,d]) {
  return key([(a-d)/2,(b-d)/2,(c-d)/2,d].map(x => mod(x,4)));
}
function state(t) {
  const keys=[];
  for (const u of units) for (const v of tor)
    keys.push(residue(mul(mul(u,t),v)));
  return keys.sort()[0];
}
const reps=[[1,0,0,0],[1,1,0,1],[1,0,2,0],[1,1,1,0]].map(times2);
const keys=reps.map(state);
const idx = t => keys.indexOf(state(t));
const count=[0,0,0,0];
for (let k=0;k<256;k++) {
  const [a,b,c,d]=[0,1,2,3].map(j => (k>>(2*j))&3);
  const t=[2*a+d,2*b+d,2*c+d,d];
  if (t.reduce((s,x)=>s+x*x,0)%8===4) count[idx(t)]++;
}
// One member per orbit of the eight Lipschitz right units.
function sphere(n) {
  const list=[], seen=new Set(), r=Math.floor(Math.sqrt(n));
  for (let a=-r;a<=r;a++) for (let b=-r;b<=r;b++)
    for (let c=-r;c<=r;c++) {
      const h=Math.sqrt(n-a*a-b*b-c*c);
      if (!Number.isInteger(h)) continue;
      for (const d of h ? [h,-h] : [0]) {
        const t=times2([a,b,c,d]);
        const k=lipschitz.map(u=>key(mul(t,u))).sort()[0];
        if (!seen.has(k)) { seen.add(k); list.push(t); }
      }
    }
  return list;
}
function hecke(n) {
  return reps.map(r=>{
    const h=[0,0,0,0];
    for (const t of sphere(n)) h[idx(mul(adj(t),r))]++;
    return h;
  });
}
function projectiveImage([a,b,c,d],q) {
  if (!mod(a,q) && !mod(c,q)) { a=b; c=d; }
  if (!mod(c,q)) return q;
  for (let x=0;x<q;x++) if (!mod(c*x-a,q)) return x;
}
function matrix([x,y,z,w],q) {
  if (q===3) return [x+z-w,-y+z+w,y+z+w,x-z+w];
  let i=1; while ((i*i+1)%q) i++;
  return [x+i*y,z+i*w,-z+i*w,x-i*y];
}
function leg(x,q) {
  if (!mod(x,q)) return 0;
  for (let t=1;t<q;t++) if (!mod(t*t-x,q)) return 1;
  return -1;
}
function weight(u,q) {
  if (q===3) return u===q ? 1 : leg(1+u*u,q);
  return u===q ? 0 : leg(u,q);
}
function fixedRow(d) {
  const Q = d===137 ? [137] : [3,73];
  const phi = d===137 ? [1,0,-1,0] : [0,1,0,-1];
  const W=Array(Q.reduce((n,q)=>n*(q+1),1)).fill(null);
  let dot=0;
  for (const t of sphere(d)) {
    const u=Q.map(q=>projectiveImage(matrix(t.map(x=>x/2),q),q));
    const k=u.reduce((n,x,j)=>n*(Q[j]+1)+x,0);
    if (W[k]!==null) throw new Error("repeated old direction");
    W[k]=phi[idx(adj(t))];
    dot+=W[k]*u.reduce((n,x,j)=>n*weight(x,Q[j]),1);
  }
  if (W.some(w=>Math.abs(w)!==1)) throw new Error("missing/sign");
  return {W,dot};
}
const W1=fixedRow(137), W2=fixedRow(219);
const sum = a=>a.reduce((s,x)=>s+x,0);
const w=reps.map(t=>idx(mul(mul([2,-2,0,0],t),[2,2,0,0]).map(x=>x/2)));
const rowSums=[0,1,2,3].map(k=>sum(W2.W.slice(74*k,74*(k+1))));
const colSums=Array.from({length:74},(_,j)=>sum([0,1,2,3].map(k=>W2.W[74*k+j])));
const memo={count,T3:hecke(3),T5:hecke(5),w,root:[W1.dot,W2.dot],
            sum137:sum(W1.W),rowSums,colSums:[...new Set(colSums)]};
const primaryActions=[[1,2,0,0],[1,0,2,0],[1,0,0,2]].map(q=>
  reps.map(t=>idx(mul(t,times2(q)))));
const expected={count:[48,48,48,48],T3:[[0,2,0,2],[2,0,2,0],[0,2,0,2],[2,0,2,0]],T5:[[2,0,4,0],[0,2,0,4],[4,0,2,0],[0,4,0,2]],w:[0,3,2,1],root:[0,0],sum137:-22,rowSums:[6,-6,-6,6],colSums:[0]};
if(JSON.stringify(memo)!==JSON.stringify(expected)) throw new Error("finite table mismatch");
if(JSON.stringify(primaryActions)!=="[[0,1,2,3],[2,3,0,1],[2,3,0,1]]") throw new Error("primary action mismatch");
console.log(memo,primaryActions);
```

# Cubic factors at every retained divisor of the true pole class and tests on the original good fibers

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。完整源 blob `d549e495ae7bafab8d72b64e45aec5067fd0267a`。

Let $E/\mathbf Q$ be non-CM, with nonintegral $0<J=j(E)<1728$, $v_2J\ge4$ and $v_3J\ge3$. Write $H=\operatorname{den}(J)>1$, $m_J=HJ>0$, $t=2-J/432$, and $F=\mathbf Q(\sqrt{J(J-1728)})$. Take any product $P$ of actual original attained normalizer prime powers $p^{h_p}$, $p>37$. These primes may have different Cartan fields. Use the single signed pole ideal class of [the original class theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md), of order $b\mid P$, with $u+u^{-1}=t$. Put $m=P/b$. Changing the choice of global root to its inverse inverts the ideal class and preserves $b$.

Assume $m_J$ is an integer cube. This is automatic if any actual $p=1\bmod3$ occurs, whether or not it is retained in $m$, by [R15, (1.2)](../results/R15-ramification-splitting-and-cube-numerator.md). Let $L$ be the largest divisor of $m$ supported on the primes not dividing $m_J$. Every $p=1\bmod3$ is retained in $L$ at its full $m$-depth by R15. For **every** $n\mid L$ there is a canonical trace $x_n=\operatorname{Tr}_{F/\mathbf Q}(u^{1/n})=a_n/c_n$, where $c_n>0$ and $(a_n,c_n)=1$. The cube root in the conclusion below is an ordinary rational integer:

$$
\begin{gathered}
 c_n^n=H,\qquad 432(2c_n-a_n)=(12w_n)^3,\quad
       2c_n-a_n=4w_n^3,\quad 0<w_n^3<c_n,\\
 Q_n=c_n^{(n-1)/2}\left(1+\sum_{i=1}^{(n-1)/2} T_i(x_n)\right)
               \in\mathbf Z^3,\qquad
       m_J=(12w_n)^3 Q_n^2 .                                      \tag{1}
\end{gathered}

$$
Here $T_i(z+z^{-1})=z^i+z^{-i}$; this is the monic trace recurrence $T_0=2,T_1=X$. When $n=1\bmod3$, the unscaled polynomial value $Q_n/c_n^{(n-1)/2}$ is a rational cube. The integer in (1) is the entire symmetric sum, including its sign and all literal prime factors, even when $n$ is composite. No exception at a coefficient, at two or three, or at an overlapping primitive factor is left in (1).

In particular, fix any $p^{h_p}\parallel P$ with $p=1\bmod3$. Each of the following failures forces $p^{h_p}\mid b$, all on the same ordinary class.

* If $v_3J\ge6$, then retaining even one $p$-layer requires $p=1\bmod9$. If $v_3J=3$ and $t=3$ or $6\bmod9$, it requires $p=1\bmod4$.
* If $q>3$ divides $m_J$ and either $q$ ramifies in $F$ or $p\nmid q-\chi_F(q)$ at an unramified $q$, retaining $p$ requires that $p$ be a cube modulo $q$. This includes every positive $J$-contact $q<p-1$, including ones of even valuation. At a ramified $q$ there is no size condition. Only $q=1\bmod3$ can yield a failure from this last cubic test.
* At any prime $q>3$ with $(q,H)=1$, $t\ne\pm2\bmod q$ and $(n,q^2-1)=1$, use $U$ for either root of $X^2-tX+1$ in $\mathbf F_{q^2}$ and $e=n^{-1}\bmod\operatorname{ord}(U)$. Every $n\mid L$ must satisfy

$$
    H^{\,1-n}\frac{2-t}{\,2-T_e(t)\,}\ \in\mathbf F_q^{\times3}.  \tag{2}

$$
The factor $H^{1-n}$ may be dropped when $n=1\bmod3$ or when the original $J$ is itself a rational cube. Formula (2) only uses the original $J,n$ and the test prime. No knowledge of $F$, its class group, a cubic root, or a choice of orientation is needed to compute its value. Conversely, a failed test at a proposed $n\mid P$ supported on primes away from $m_J$ implies that $n\nmid P/b$.

On the four class-number-one exact-comparison branches $K=\mathbf Q(\sqrt{-d})$, $d=19,43,67,163$, take the subproduct

$$
 L_1=\prod_{\substack{p\mid P,\ p=1\bmod3\\K_p=K}}
                      p^{\,v_p(P/b)}

$$
when the actual curve has the common $E[p]\simeq A[p]$ comparison with the fixed maximal-order CM curve of the branch. We only need one true such comparison in a row to identify the indicated ordinary reductions of $E$; thus the same tests in that row apply to *all* divisors of $P/b$ supported on original coefficients $1\bmod3$, even if other comparands exist. The small-place hypotheses above hold automatically on the four five-domain branches of the original pole-class theorem. The real interval hypothesis is retained.

Here is a simultaneous finite conclusion. In each row every prime factor of $L_1$, counted with multiplicity, meets the indicated tests. For the budget column, reduce residues modulo sign; the possible nontrivial pairs are unordered and the entry bounds the number of these factors over the entire $L_1$, including repeated primes.

| $d$ | Tests on each $p\mid L_1$ | Further shared budget on $L_1$ |
|---|---|---|
| 19 | $p\bmod31\in\{\pm1,\pm3,\pm10,\pm12,\pm14\}$ | At most two factors outside $\{\pm1\}\bmod31$; the only possible pairs are $\{3,10\}$ and $\{14,14\}$ modulo sign. |
| 43 | $p=\pm1\bmod5,\ p=\pm1\bmod7,\ p\bmod17\in\{\pm1,\pm2,\pm6,\pm8\}$ | At most two outside $\{\pm1\}\bmod17$; the only possible pairs are $\{2,8\}$ and $\{6,6\}$ modulo sign. |
| 67 | $p=\pm1\bmod5,\ p=1,7\bmod9$ | At most one factor $7\bmod9$. |
| 163 | $p=\pm1\bmod5,\ p=1,4\bmod21$ | At most one factor $4\bmod21$. |

For example, on the $d=43$ branch the full actual layers at every $p=1\bmod3$ with $p\not\equiv\pm1\bmod5$ or $p\not\equiv\pm1\bmod7$ must divide $b$ together. Among factors allowed by these two congruences and the level-17 residue test, if five actual primes counted with their original depths are nontrivial modulo sign at 17, at least three of those prime occurrences must enter $b$. The pair condition specifies which two can remain outside. These are restrictions on the actual input for unbounded coefficient primes. They require no scan of original primes and no count of hypothetical curves.

## 1. An integral cube factor with exact content

The signed valuations at the two places of $F$ above each true pole give $(u)=\mathfrak b^P$; all other places are units since $t$ is integral there. This includes 2 and 3 by the hypotheses. The class order $b$ gives $u=\epsilon z^m$. The field $F$ is imaginary, and its group of units has order prime to $m$. Absorb $\epsilon$ into $z$; its norm is one because $N(u)=1$. Thus for every $n\mid m$ there is $z_n=z^{m/n}\in F$ with $u=z_n^n$. It is unique for the chosen $u$, since $F$ contains no nontrivial $n$-th root of unity. Changing $u$ to its conjugate changes $z_n$ to its inverse and preserves $x_n$. The true pole ensures that none of these roots is a root of unity. Their traces lie in $(-2,2)$. Since $T_n$ is monic integral of degree $n$, the reduced denominator of $t=T_n(a_n/c_n)$ is precisely $c_n^n$. The reduced denominator of $t$ is $H$: the genuine poles are outside six and $J/432$ is integral at both omitted small primes. In particular $(c_n,6)=1$.

For odd $n$, put $D_n(X)=1+\sum_{k=1}^{(n-1)/2}T_k(X)$. The Laurent identity

$$
 D_n(z+z^{-1})=z^{-(n-1)/2}(1+z+\cdots+z^{n-1}),\qquad
        2-T_n(X)=(2-X)D_n(X)^2                                 \tag{3}

$$
holds over the integers, including $z=1$ by evaluation. Thus $D_n(2)=n$. Write $c=c_n,a=a_n,f=(n-1)/2$. The integer $Q_n=c^fD_n(a/c)$ is prime to $c$, since $D_n$ is monic. Multiplying (3) by $432 c^n$ gives the exact positive factorization $m_J=432(2c-a)Q_n^2$.

We verify coprimality of its two factors under $(n,m_J)=1$. At $r=2,3$, a unit root $z_n$ has reduction of order dividing $r^2-1$, even when the quadratic field ramifies. Every prime of $n$ exceeds 37, so the geometric sum is nonzero at such a residue: at $1$ it equals $n$, and elsewhere a zero would require nontrivial order dividing $n$. Thus $2,3\nmid Q_n$. At $r>3$ dividing $432(2c-a)$, $c$ is a unit, $a/c=2\bmod r$, and (3) gives $Q_n=c^f n\bmod r$. Hence a common prime would divide both $m_J$ and $n$. The displayed factors are coprime, and their product is a cube. Therefore each valuation of $Q_n$ is divisible by three; the sign has a rational integer cube root. Also $432(2c-a)$ is a positive cube. As $432=2^4 3^3$, valuation at two gives $2c-a=4w^3$ for a positive integer $w$. The upper bound $w^3<c$ follows from $a/c>-2$. This proves (1).

The original condition $p=1\bmod3$ gives $p\nmid m_J$ as well as the cube numerator; it does not presume good reduction away from the actual poles. If any stated test forbids $n=p$, it forces $p\nmid P/b$, or equivalently $p^{h_p}\mid b$ for the full original $p$-depth. The same reasoning applies simultaneously at different coefficients.

## 2. The local cubic symbol and the exact small-place table

At a prime $q>3$ dividing $m_J$, both $u$ and $z_p$ are units, and $u\equiv1$ at every place over $q$. At an unramified $q$, the reduction of $z_p$ has order dividing $q-\chi_F(q)$: at split primes it is in $\mathbf F_q^\times$, while at inert primes conjugation raises to $q$ and inverts it. If $p\nmid q-\chi_F(q)$, the equation $z_p^p\equiv1$ forces $z_p\equiv1$. At ramified primes conjugation fixes the residue field and inverts $z_p$, giving a reduction of order at most two, with the same conclusion. Thus $x_p=2\bmod q$. Formula (3) gives $Q_p=c_p^f p\bmod q$. Here $f$ is divisible by three for $p=1\bmod3$, and $c_p$ is a unit, proving the assertion. The small-$q$ claim follows from $q+1<p$. For $q>3$ with $t\ne\pm2\bmod q$ instead, the two roots are distinct. Taking the $n$-th power is injective on the residue group when $(n,q^2-1)=1$, so $x_n=T_e(t)\bmod q$. From (3), $Q_n^2=c_n^{n-1}(2-t)/(2-x_n)$. Since $c_n^n=H$ and $n^2=1\bmod3$, the cubic class of $c_n^{n-1}$ is that of $H^{1-n}$. Squaring is an automorphism of the quotient by cubes; this proves (2).

For completeness one can get the full ternary test without dividing by $2-x_n$. If $n\mid L,\ n=1\bmod3$, then $D_n(x_n)$ is a cube and is a 3-adic unit. Consequently its reduction is $1$ or $-1\bmod9$. The following entries list *forbidden actual traces $t=2-J/432\bmod9$*, already taking the image under $T_n$. All are for $n$ odd:

$$
\begin{array}{c|c}
 n\bmod36 &\text{forbidden }t\bmod9\\\hline
 1&\varnothing\\
 7,31&2,3,5,6\\
 13,25&2,5\\
 19&3,6
\end{array}                                                        \tag{4}

$$
To certify the table, for each of the nine possible $x=x_n\bmod9$ start $(A,B,D)=(2,x,1)$ and iterate

$$
  (A,B,D)\longmapsto(B,xB-A,D+B)\pmod9.

$$
After $k$ steps this records $A=T_k(x),B=T_{k+1}(x)$ and $D=D_{2k+1}(x)$, and $AB-x=T_{2k+1}(x)=t$. For $x=0,\ldots,8$, the respective periods of this triple are $4,6,9,12,6,9,12,2,3$, each dividing 36. Enumerate $n=1,7,\ldots,67$ representing the classes $1\bmod6$ modulo 72, and retain the traces $AB-x$ for which $D=\pm1$; the two lifts modulo 72 of each class modulo 36 have the same permitted traces. This gives exactly (4). If $v_3J\ge6$, then $t=2\bmod9$. Under $p=1\bmod3$, the surviving $p$ are $1\bmod9$. The second stated ternary test follows from the rows for $t=3,6$. All these arguments refer to the original $J$. The intermediate $432(2-x_n)$ with its cube numerator in (1) has no assumed exceptional representation.

## 3. Four actual maximal-order reductions and the common divisor budget

On each of the four CM-comparison branches $A$ has the maximal order of $\mathbf Q(\sqrt{-d})$ and $j(A)=j_d^3$, with $j_d=-96,-960,-5280,-640320$ respectively. These $j(A)$ are negative; the original $J$ is in the positive interval of this theorem. Their reductions in this argument come from genuine torsion comparison. For each used $q$ below, $q=(t_0^2+d)/4$ with $t_0$ odd, $4\sqrt q<41$, and $q$ is prime split in the CM field, distinct from all its exceptional inert coefficients. The original curve is potentially good at $q$. Indeed a split true pole under the full comparison would require a CM Frobenius scalar $\pm1\bmod p$, hence $q\ge(p-1)^2$, for each such $p$; all test $q\le97$. A local quadratic twist suffices on these tame places: the projective inertia at $q\ne p$ is trivial on $E[p]$ by $A[p]$, and finite tame potentially good inertia acts faithfully there. After good reduction its Frobenius agrees with the trace of $A$ up to sign by Hasse and $4\sqrt q<p$. A twist sign is harmless for the endomorphism order.

The CM Frobenius generates the full maximal order since its discriminant is $-d$ (coefficient of $(1+\sqrt{-d})/2$ equal to $\pm1$ in the ordinary Weil number). The same is true in the ordinary reduction of $E$. Its geometric endomorphism ring must contain that maximal order and has rank two, hence is the maximal order. Its class number one then gives $J=j(A)\bmod q$. This is the $v=1$ case of [the maximal ordinary reduction lemma](../results/R2119-maximal-ordinary-reduction-from-all-prime-power-factors-of-the-original-level.md); it uses $q\ne p$ and the original comparison, with no converse claim from a residue condition. In particular an arbitrary original pole or a CM parameter alone would not supply these specializations.

For each row let $M_q=\operatorname{ord}(U)$ and let $\mathcal A_q\subset(\mathbf Z/M_q)^\times$ be the residues $s$ for which $(2-t)/(2-T_{s^{-1}}(t))$ is a cube in $\mathbf F_q^\times$. The table writes residue sets either modulo $M_q$ or equivalently by listing the representatives up to sign. The following eight rows suffice:

$$
\begin{array}{rr|rrrr|l}
d&t_0&q&J\bmod q&t\bmod q&M_q& \mathcal A_q\ \text{modulo sign}\\\hline
19&15&61&8&37&31&1,3,10,12,14\\
43&3&13&8&8&7&1\\
43&9&31&1&18&5&1\\
43&15&67&5&13&17&1,2,6,8\\
67&3&19&8&15&10&1\\
67&9&37&36&5&9&1,2\\
163&3&43&1&23&21&1,4\\
163&9&61&34&44&10&1
\end{array}                                                        \tag{5}

$$
The prime factors of $q^2-1$ in these rows are all $\le31$; direct factoring gives the required coprimality to $P$ in (2). Since $n=1\bmod3$ for every $n\mid L_1$, no denominator phase enters here. Thus for every divisor $n$ of the same $L_1$ its class modulo sign belongs to each set in the appropriate rows of (5). The ordinary reductions are unconditional at these fixed probes for every $p>37$ in a true comparison. There is no lower threshold involving the particular curve or its height.

For reference this integer code verifies (4) and (5). It enumerates only finite residue rings and divisors of fixed group orders. The auxiliary primes and orders do not range over candidate exceptional primes.
```javascript
const mod=(x,m)=>(x%m+m)%m;
function pow(x,e,m) {
  let b=1;x=mod(x,m);
  while(e){if(e%2)b=b*x%m;x=x*x%m;e=Math.floor(e/2)}
  return b;
}
function trace(x,e,m) {
  let a=2,b=mod(x,m);
  for(const bit of e.toString(2)){
    const c=mod(a*b-x,m);
    if(bit==="0"){a=mod(a*a-2,m);b=c}
    else{a=c;b=mod(b*b-2,m)}
  }
  return a;
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function inv(a,m){
  for(let b=0;b<m;b++)if(a*b%m===1)return b;
  throw Error("nonunit");
}
for(const n of [1,7,13,19,25,31,37,43,49,55,61,67]){
  const allowed=new Set();
  for(let x=0;x<9;x++){
    let a=2,b=x,c=1;
    for(let k=0;k<(n-1)/2;k++)[a,b,c]=[b,mod(x*b-a,9),mod(c+b,9)];
    if(c===1||c===8)allowed.add(mod(a*b-x,9));
  }
  console.log(n,Array.from({length:9},(_,i)=>i).filter(i=>!allowed.has(i)));
}
for(const [d,j0,ts] of [[19,-96,[15]],[43,-960,[3,9,15]],
                          [67,-5280,[3,9]],[163,-640320,[3,9]]]){
  for(const a of ts){
    const q=(a*a+d)/4,J=pow(j0,3,q),t=mod(2-J*inv(432%q,q),q);
    let M=1;
    while(trace(t,M,q)!==2)M++;
    const A=[];
    for(let s=1;s<=M/2;s++)if(gcd(s,M)===1){
      const v=mod((2-t)*inv(mod(2-trace(t,inv(s,M),q),q),q),q);
      if(pow(v,(q-1)/3,q)===1)A.push(s);
    }
    console.log(d,a,q,J,t,M,A);
  }
}
```

Here is the complete finite multiplication step behind the budgets, so that testing a product does not silently substitute for testing each divisor. Reduce modulo sign by sending $s$ to the smaller of its representatives $s,M-s$. In the modulus-31 group the four allowed nonidentity entries are $3,10,12,14$; the only pairs of these whose product is allowed are $\{3,10\}$ and $\{14,14\}$. Neither admissible pair extends to any triple having every subproduct allowed: $14^3$ is outside, and adding another $3$ or $10$ would force a forbidden square. At modulus 17 the allowed nonidentity entries $2,6,8$ have the only pairs $\{2,8\}$ and $\{6,6\}$; $6^3$ is outside and the squares of $2,8$ are outside. At modulus 9 the only class outside the identity is $2$ modulo sign and its square is not allowed. At modulus 21 the analogous class is $4$, also with forbidden square. Since every prime factor and every product of chosen occurrences divides the same $L_1$, these four finite computations prove all shared budgets. They bound the *total* number of retained nonidentity occurrences even when an arbitrary number of other coefficients pass trivially.

## 4. The genuine own-coefficient correction for a cube numerator

The general threshold $p=1\bmod3$ in the table assures both $p\nmid m_J$ and the absence of a denominator character. To handle other original coefficients on the cube-numerator stratum, at every $p^j\mid P/b$ put $n=p^j$ and retain the same $a,c,Q_n$ as in (3), even if $p\mid m_J$. Then the exact necessary condition is

$$
                   Q_n=p^{j\,{\boldsymbol 1}_{p\mid m_J}}\, y^3
                       \quad(y\in\mathbf Z).                          \tag{6}

$$
Indeed when $p\mid m_J$, $p$ is not a pole and $u\equiv1$ over $p$. The reduction of $z_n$ has $p$-power order in a finite residue multiplicative group, hence is 1. At either place above $p$, in the normalization $v(p)=1$ one has $v(z_n-1)\ge1/2>1/(p-1)$ since the field degree is at most two. The binomial expansion of $(1+y)^p-1$ has leading valuation $1+v(y)$ in this range; iteration gives $v(z_n^{p^j}-1)-v(z_n-1)=j$. In (3) all other factors are units at $p$, giving $v_p Q_n=j$. Every prime of $Q_n$ different from $p$ is coprime to $432(2c-a)$ as before, so its valuation is divisible by three. This proves (6) with the exact power, including $p\equiv2\bmod3$ at its own supersingular zero contact, if such a coefficient occurs.

At any eligible $q\ne p$ in (2), write $\delta=p^{j{\boldsymbol 1}_{p\mid m_J}}$. For $n=p^j$ the right test becomes

$$
       \delta^{-2}H^{1-n}\frac{2-t}{2-T_e(t)}
                          \ \in\mathbf F_q^{\times3}.                 \tag{7}

$$
Thus if $J$ is a rational cube the $H$-factor disappears at *every* original coefficient, with the exact own-coefficient factor left when needed. If $n=1\bmod3$ but $p=2\bmod3,\ p\mid m_J$, dropping that $\delta$ even at an admissible test prime would not be justified. These formulas allow a single untouched original quadratic field and arbitrary prime support and sign fields; they do not assert a uniform bound on its class number or the remaining residue classes.


## 原量词与整数证书核对

root全文核对并重跑完整模九表、八个CM好纤维及全部允许二元/三元子积。所有原接触重数都保留；整数 $Q_n$ 的全部素因子在 $n\mid L$ 时均入立方，不把不知重数的 primitive divisor 当作一次素因子。原系数本身接触 $J=0$ 时以 §4 的 $p^j$ 精确修正，不使用普通单位行。每一个子积都来自同一 $P/b$ 的真实全局根，故有限表的预算约束全部被保留的素因子发生次数，包括同一素数的重复深度。高阶类群及同时通过这些测试的原素仍未一般排除。

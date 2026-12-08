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


## 5. An absolute budget on all retained prime occurrences on the four actual CM branches

Keep the interval, denominator and small-place hypotheses of this result, and take $d=19,43,67,163$. Put $k=\mathbf Q(\sqrt{-d})$. Let $\mathcal P_d$ be any collection of the original attained nonsplit-Cartan coefficients $p>37$ with $p=1\bmod3,\ K_p=k$, for which the genuine comparison with the maximal-order curve $A$ of §3 holds through the attained power $p^{h_p}$. A quadratic twist of the CM curve is allowed separately at each coefficient. These are actual comparisons on the four exact-CM branches. Take $P$ and its single signed ideal-class order $b\mid P$ as above, with $p^{h_p}\Vert P$ for the selected coefficients. Write

$$
    L_d=\prod_{p\in\mathcal P_d}p^{v_p(P/b)} .

$$
Then **$\Omega(L_d)<10^{12}$** on each of the four branches, where multiplicity is counted. In particular all but an absolutely bounded number of the occurrences in the attained level from these coefficients enter the order of the same ordinary ideal class. This includes arbitrarily large coefficient primes in any residue class compatible with the original input. The bound concerns their number with multiplicity. The size of a single prime and the size of the ambient class group are separate questions.

Every selected $p$ is inert in $k$, a property of the original CM comparison on these branches. Indeed $p$ is good for a quadratic twist of $A$ when $p\ne d$; an ordinary split $p$ has projective inertia of order $p-1>2$ in a split torus, which cannot occur in the nonsplit normalizer with its given inertia. At $p=d$, the unique CM ideal of norm $d$ defines a Galois-stable cyclic subgroup of $A[d]$, since the ramified ideal is fixed by conjugation. The original full nonsplit-normalizer action on $E[d]$ is irreducible, ruling out this case. Equivalently this inertness follows from the defining original branch. We use $(p/d)=-1$ below. Each $p$ is prime to $m_J$ by R15, and the occurrence of any such coefficient makes $m_J$ an integer cube by the same result. If the collection is empty the claim is immediate.

### The genuine fibers and their complete short lists

The probes are the following triples $(q,t_0,v)$, each with $4q=t_0^2+dv^2,\ q=1\bmod3$.

$$
\begin{array}{r|rrr}
 d&q&t_0&v\\\hline
19&74261311&17235&1\\
67&427186909&41337&1\\
163&4155523&4077&1\\
43&721164181&53709&1\\
43&612339781&49491&1\\
43&820335619&57283&3\\
43&986382676267&1986336&2
\end{array}

$$
Let $Q$ be the largest $q$ for the selected $d$. If every selected $p^{h_p}\le Q+1$, each pair $(p,i)$ with $1\le i\le h_p$ contributes a different positive integer $p^i\le Q+1$. Consequently $\Omega(L_d)\le Q+1<10^{12}$. This covers every possible true pole among the probes, without using a Hasse cutoff in place of the pole cutoff. Otherwise fix one selected $p_0^{h_0}>Q+1$, denoted by $D$. The same $D$ identifies every fiber used below. In the common full-level specialization one may instead use the common comparison and its pole criterion. The single-coefficient argument also accommodates differing twist choices.

Each $q$ is split in $k$ and hence $q\ne p_0$. A true pole would have $q=\pm1\bmod D$: after the Tate quadratic twist the eigenvalues in the genuine representation on $D$-torsion are $1,q$. In the outside coset the trace vanishes; in the inside nonsplit Cartan an element preserving a primitive eigenline with eigenvalue 1 is scalar 1, since the eigenvector is a unit of the unramified quadratic algebra over $\mathbf Z/D$. These conclusions are invariant under the untwisting sign. Thus $D>q+1$ rules out every such pole. The integral $J$ at $q>3$ gives potentially good reduction. Inertia on $E[D]$ is scalar of order at most two by comparison, since $A$ has a good quadratic twist at the probe. Good reduction after this local quadratic twist follows either by the criterion used in §3 or by faithfulness on the finite inertia group, whose order is prime to $p_0>37$. The twisted Frobenius trace of $E$ agrees with that of the corresponding good twist of $A$ modulo $D$. Their actual traces therefore agree since $4\sqrt q<D$. The number $q$ splits as the two principal prime ideals generated by conjugates of $(t_0+v\sqrt{-d})/2$; the only units in $\mathcal O_k$ are $\pm1$. Hence this is an ordinary fiber and its Frobenius order has conductor $v$ in $\mathcal O_k$, for either trace sign. Its geometric endomorphism ring has conductor $f\mid v$.

For $v=1$ the maximal order has class number one and the only reduced invariant is $j(A)$, as in §3. For $v=\ell=2,3$, the list comprises $j(A)$ and the invariants of the $\ell+1$ cyclic $\ell$-neighbors of a model of this maximal invariant over $\overline{\mathbf F}_q$. To see exhaustion directly when $f=\ell$, identify its endomorphism order with $\mathbf Z+\ell\mathcal O_k$, write $\omega=(1+\sqrt{-d})/2$, and set $\alpha=\ell\omega$. The action of $\alpha$ on $E_q[\ell]$ has square zero by the quadratic equation of $\omega$, but is nonzero because otherwise $\alpha$ factors through multiplication by $\ell$, giving $\omega$ as an endomorphism. Its image and kernel are one line. Quotient by this line. With the two rational Tate spaces identified through the quotient isogeny, the enlarged Tate lattice is $L'=L+\ell^{-1}\alpha L=L+\omega L$. Here the identification of the kernel with the added points in $\ell^{-1}L/L$ is valid because $\ell\ne q$. This lattice is stable under $\omega$. On the quotient the conjugated quasi-endomorphism $\omega$ has denominator dividing $\ell^2$: the initial denominator is $\ell$, and the inverse isogeny is its dual divided by $\ell$. The numerator $\ell^2\omega$ kills the full $\ell^2$-torsion since $\omega L'\subset L'$. Factoring it through multiplication by $\ell^2$ makes $\omega$ an actual endomorphism. The quotient is maximal and the dual isogeny gives the asserted list.

For direct computation use $y^2=x^3+Ax+B$ at the maximal invariant $j$, with $A=3k_0,\ B=2k_0,\ k_0=j/(1728-j)$. Each $x=e$ of a nonzero 2-point satisfies $e^3+Ae+B=0$. Translation followed by the usual kernel-$(0,0)$ quotient gives $a_2'=-6e,\ a_4'=-3e^2-4A$. For the order-3 kernel generated by the pair with common abscissa $e$, the division equation is $3e^4+6Ae^2+12Be-A^2=0$. Vélu's sums for this pair give $A'=-9A-30e^2,\ B'=-27B-42Ae-70e^3$. For instance the sums subtracted from $A,B$ are $5\cdot2(3e^2+A)$ and $7\cdot2(5e^3+3Ae+2B)$. The certificate gives as many distinct roots as the degrees and evaluates the displayed quotients. No cycle or rational direction is discarded. In every listed fiber $t=2-j/432$ is different from both $2,-2\bmod q$.

### Local roots when coefficient primes divide the probe group orders

Let $U$ be the reduction of the global $u$ in a place of the imaginary field $F$ above a probe, and put $M=\operatorname{ord}(U)>1$. Here $F$ is unramified because $t^2-4$ is a unit at $q>3$. For the roots in (1), choose the global $L_d$-th root and call its reduction $Z$. These roots are units since $u$ is a unit. They belong, after choosing the place, to the cyclic group of order $R=q-1$ in the split case or $R=q+1$ in the unramified quadratic case: in the latter this is the norm-one condition. In particular $Z^{L_d}=U$. The two choices of the initial root $u$ preserve all the traces below.

Put $B_0=\prod_q(q^2-1)$, over the probes for this $d$, and put $L'=L_d/\gcd(L_d,B_0)$. The loss has $\Omega(L_d/L')\le\Omega(B_0)$. For every $n\mid L'$ the reduction of the global $n$-th root is exactly

$$
                 Z^{L_d/n}=U^{\,n^{-1}\bmod M}.                 \tag{A}

$$
To check this even at deep original primes dividing $q^2-1$, write $a=v_l(L_d), w=v_l(\operatorname{ord}Z),h=v_l(M)$. Then $h=\max(0,w-a)$ and $w\le v_l(R)$. If $h>0$, then $a=w-h\le v_l(q^2-1)$; the entire $l$-part of $L_d$ has disappeared from $L'$, so $n$ is prime to $M$. If $h=0$, then $w\le\min(a,v_l(R))\le v_l(L_d/n)$. Thus $Z^{L_d/n}$ has trivial $l$-part for every $l\nmid M$. For $l\mid M$, its order has $l$-valuation exactly $h$, since $v_l(L_d/n)=a$. The cyclic group has a unique subgroup of order $M$; taking the $n$-th power is an automorphism there and proves (A). In particular the bound on the discarded layers is uniform even if the original level at a divisor of $q^2-1$ is arbitrarily deep.

Since all prime factors of $L'$ are $1\bmod3$ and prime to $m_J$, each $n\mid L'$ is covered by (1), and $D_n(\operatorname{Tr}u^{1/n})$ is a rational cube. The identity $2-T_n(x)=(2-x)D_n(x)^2$, reduced using (A), gives

$$
  (2-t)/(2-T_{n^{-1}\bmod M}(t))\in\mathbf F_q^{\times3}.
                                                               \tag{B}

$$
All the denominators are units since $M>1$. Define $\mathcal A_q\subset(\mathbf Z/M)^\times$ by this test for the actual fiber.

### No cyclic subgroup with the two original coefficient signs survives all probes

For a prime $p\mid L'$ let $\sigma$ denote the 2-primary projection of $p$ in the multiplicative group modulo the least common multiple of the actual $M$'s. This is defined since $p$ is prime to every such $M$ by (A). It is a power of $p$, and its reductions at intersecting prime-power components agree. For example it is $p^e$ where $e=1$ modulo the 2-part of the group exponent and $e=0$ modulo its odd part. Original $p=1\bmod3$ forces $\sigma=1\bmod3$ whenever this component occurs. Original $(p/d)=-1$ forces $\sigma=-1\bmod d$ whenever it occurs, as $d=3\bmod4$. If $\langle p\bmod M\rangle\subset\mathcal A_q$ at every actual probe, then $\langle\sigma\bmod M\rangle\subset\mathcal A_q$ at all of them. The following finite check contradicts this necessity.

For $d=19,67,163$ there are respectively 8, 4 and 4 candidate 2-primary residues compatible with the two original signs; none has every power in $\mathcal A_q$. For $d=43$, the first single-fiber probe admits precisely one stable 2-primary residue and forces $\sigma=-1\bmod11$. The next admits just one and forces $\sigma=-1\bmod13$. At $q=820335619$ each one of the five possible actual invariants admits only the identity 2-primary residue. Thus $\sigma=1\bmod23$ for every case. At the last probe every one of the four possible fibers includes either the 11- and 23-components or the 13-component. Among residues consistent with the forced signs, respectively $2,2,4,2$ remain before testing. None has its cyclic subgroup in the corresponding $\mathcal A_q$. The earlier signs used here are simultaneous signs of the same original $p$, independent of which possible neighbor occurs. Every test in this argument is on an actual fixed auxiliary reduction, and no original coefficient prime is enumerated.

List the prime occurrences in $L'$ in any order. At each probe start with $S_q=\{1\}$, then replace $S_q$ by $S_q\cup p S_q$ for the next occurrence $p$. At each stage only genuine divisors $n\mid L'$ have been used, so $S_q\subset\mathcal A_q$ by (B). If no set grew at one step, multiplication by $p$ would stabilize each finite $S_q$, which contains $1$. This would give $\langle p\bmod M\rangle\subset\mathcal A_q$ at every probe, just excluded. At least one cardinality therefore increases at each step and

$$
  \Omega(L_d)\le\sum_q\big(\Omega(q^2-1)+\varphi(M_q)-1\big)
       \le\sum_q\big(\lfloor\log_2(q^2-1)\rfloor+q+1\big)<10^{12}.

$$
For the four-probe row $\sum q=988536515848$, and each logarithm is below 80; the single-probe rows are smaller. This proves the assertion in both size ranges for the true comparisons.

### Reproducible finite calculation

The executable JavaScript below uses BigInt throughout the modular arithmetic. Each row lists $d,q,v$, all neighbor abscissae, and then a tuple $(j,t,M,[(l,l^a)])$ for each possible invariant. Exact orders follow from the monic trace recurrence: $T_m(t)=2$ precisely when $U^m=1$ in the residue field. Primality is checked by exhaustive trial division, so the certificate uses no pseudoprime assumption. The cyclic 2-Sylow of each odd prime-power unit group is generated by the odd part power of any unit whose half-Euler power is $-1$; the only even prime powers in the data are 2 and 4. The last two columns of the printed rows are the numbers of candidate and stable residues.

```js
const rows=[[19n,74261311n,1n,[],
[[73376575n,2050n,7426131n,[[3n,3n],
[19n,361n],
[6857n,6857n]]]]],
[67n,427186909n,1n,[],
[[181531605n,340736002n,106796727n,[[3n,9n],
[67n,67n],
[177109n,177109n]]]]],
[163n,4155523n,1n,[],
[[62370n,519298n,2077761n,[[3n,3n],
[7n,7n],
[163n,163n],
[607n,607n]]]]],
[43n,721164181n,1n,[],
[[557592362n,2048002n,24038806n,[[2n,2n],
[11n,11n],
[43n,43n],
[25411n,25411n]]]]],
[43n,612339781n,1n,[],
[[339943562n,2048002n,10205663n,[[13n,13n],
[43n,43n],
[18257n,18257n]]]]],
[43n,820335619n,3n,[622035054n,522773458n,787794955n,528403390n],
[[755935238n,2048002n,136722603n,[[3n,3n],
[23n,23n],
[1981487n,1981487n]]],
[357702761n,156782765n,410167809n,[[3n,9n],
[23n,23n],
[1981487n,1981487n]]],
[716885781n,163547023n,410167809n,[[3n,9n],
[23n,23n],
[1981487n,1981487n]]],
[363027227n,77015588n,410167809n,[[3n,9n],
[23n,23n],
[1981487n,1981487n]]],
[461178256n,485057271n,410167809n,[[3n,9n],
[23n,23n],
[1981487n,1981487n]]]]],
[43n,986382676267n,2n,[87134315006n,759700409449n,139547951812n],
[[985497940267n,2048002n,246595669067n,[[11n,11n],
[23n,23n],
[974686439n,974686439n]]],
[394996798837n,727456196600n,986382676266n,[[2n,2n],
[3n,3n],
[13n,13n],
[12645931747n,12645931747n]]],
[943430771120n,290077666185n,986382676268n,[[2n,4n],
[11n,11n],
[23n,23n],
[974686439n,974686439n]]],
[972029290722n,11449691592n,986382676266n,[[2n,2n],
[3n,3n],
[13n,13n],
[12645931747n,12645931747n]]]]]];
function assert(ok) {
  if (!ok) throw Error("certificate failed");
}
function mod(x,m) {return (x%m+m)%m;}
function inv(x,m) {
  let a=mod(x,m),b=m,u=1n,v=0n;
  while (b) {const k=a/b; [a,b]=[b,a-k*b]; [u,v]=[v,u-k*v];}
  assert(a===1n); return mod(u,m);
}
function pow(x,n,m) {
  let y=1n; x=mod(x,m);
  while (n) {if (n&1n) y=y*x%m; x=x*x%m; n>>=1n;}
  return y;
}
function isPrime(n) {
  if (n<2n || n%2n===0n) return n===2n;
  for (let a=3n; a*a<=n; a+=2n) if (n%a===0n) return false;
  return true;
}
function tr(t,n,q) {
  let a=2n,b=t;
  for (const bit of n.toString(2)) {
    const c=mod(a*b-t,q);
    if (bit==="0") {a=mod(a*a-2n,q); b=c;}
    else {b=mod(b*b-2n,q); a=c;}
  }
  return a;
}
function twoPart(l,w) {
  assert(isPrime(l)); let v=w; while(v%l===0n) v/=l; assert(v===1n && w>=l);
  if(l===2n) {assert(w<=4n); return w===2n ? [1n] : [1n,3n];}
  const phi=w/l*(l-1n); let odd=phi;
  while(odd%2n===0n) odd/=2n;
  let g=2n; while(pow(g,phi/2n,w)!==w-1n) ++g;
  const a=pow(g,odd,w), out=[]; let u=1n;
  do {out.push(u); u=u*a%w;} while(u!==1n);
  assert(BigInt(out.length)*odd===phi); return out;
}
function fam(q,J,v,roots) {
  const k=mod(J*inv(1728n-J,q),q), A=3n*k%q, B=2n*k%q, out=[J];
  assert(roots.length === (v===1n ? 0 : Number(v+1n)));
  assert(new Set(roots).size===roots.length);
  for(const e of roots) {
    let j;
    if(v===2n) {
      assert(mod(e**3n+A*e+B,q)===0n);
      const a=-6n*e,b=-3n*e*e-4n*A;
      j=256n*(a*a-3n*b)**3n*inv(b*b*(a*a-4n*b),q);
    } else {
      assert(v===3n && mod(3n*e**4n+6n*A*e*e+12n*B*e-A*A,q)===0n);
      const a=-9n*A-30n*e*e,b=-27n*B-42n*A*e-70n*e**3n;
      j=1728n*4n*a**3n*inv(4n*a**3n+27n*b*b,q);
    }
    out.push(mod(j,q));
  }
  return out;
}
const jBase={19:-96n,43:-960n,67:-5280n,163:-640320n};
const traceBase=[17235n,41337n,4077n,53709n,49491n,57283n,1986336n];
for (const [index,entry] of rows.entries()) {
  const [d,q,v,roots,probes]=entry;
  assert(isPrime(q) && 4n*q===traceBase[index]**2n+d*v*v && q%3n===1n);
  const curves=fam(q,mod(jBase[d]**3n,q),v,roots);
  assert(probes.length===curves.length);
  for (const [i,[J,t,M,factors]] of probes.entries()) {
    assert(J===curves[i] && mod(432n*(2n-t)-J,q)===0n && mod(t*t-4n,q)!==0n);
    assert(tr(t,M,q)===2n && new Set(factors.map(([l])=>l)).size===factors.length);
    let residues=[0n],m=1n;
    for(const [l,w] of factors) {
      assert(M%w===0n && tr(t,M/l,q)!==2n);
      let ys=twoPart(l,w);
      if(l===3n) ys=ys.filter(x=>x%3n===1n);
      if(l===d) ys=ys.filter(x=>x%d===d-1n);
      if(index===6) {
        if(l===11n || l===13n) ys=ys.filter(x=>x%l===l-1n);
        if(l===23n) ys=ys.filter(x=>x%l===1n);
      }
      const both=[];
      for (const x of residues) for (const y of ys)
        both.push(x+m*mod((y-x)*inv(m,w),w));
      m*=w; residues=both;
    }
    assert(m===M);
    const stable=residues.filter(sigma=>{
      let r=1n;
      do {
        r=r*sigma%M;
        const tt=tr(t,inv(r,M),q);
        const ratio=mod((2n-t)*inv(2n-tt,q),q);
        if (pow(ratio,(q-1n)/3n,q)!==1n) return false;
      } while(r!==1n);
      return true;
    });
    if(index===3 || index===4) {
      const l=index===3?11n:13n;
      assert(stable.length===1 && stable[0]%l===l-1n);
    } else if(index===5) {
      assert(stable.length===1 && stable[0]===1n);
    } else assert(stable.length===0);
    console.log(String(d),String(q),String(M),residues.length,stable.length);
  }
}
```

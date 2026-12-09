# The full odd rational content of the original Gaussian point and the finite denominator of its invariant

Let $B:y^2=x^3-dx$ be any rational quartic twist with $d\ne0$, let $R\in B(\mathbf Q)$ be nontorsion and write

$$
                 J=1728x(R)^2/d,\qquad D=\operatorname{den}(J).

$$
This includes the Gaussian point $(c_4,c_6)$ on the original model with $d=1728\Delta/c_4$. There is an absolute effective constant $A$ such that for **every** literal rational division $R=[n]S$ one has

$$
                               n^2\le A(1+\log D).
\tag{1}

$$
In particular this bounds the whole odd part of the divisibility of the free class of $R$, not merely a single large prime. For $n\ge2$, if $\log D\le C_0 n^2\log(2n)$, one also has the effective recovery

$$
       0\le h(J)-\log D=\log^+|J|
                  \ \le\ C_{C_0}(\log(2n))^9 .
\tag{2}

$$
Here $\log^+ x=\max(0,\log x)$ for the displayed height identity. No exceptional-prime or Cartan condition is needed for these estimates.

The [prime-to-six denominator theorem](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md) concerns the original *Mordell* point on a sextic twist, where the rational invariant is a cube of a normalized abscissa. We give the Gaussian proof on its own quartic twist and use a direct two-case archimedean argument for the required initial height estimate. The plain integrality of a point on a minimal rational twist and the integrality of the normalized quotient $1728x(R)^2/d$ are different conditions. For comparison, [Ingram, *Multiples of integral points on elliptic curves*, J. Number Theory 129 (2009), 182–208](https://arxiv.org/abs/0802.2651), gives a different large-index statement for integral multiples on minimal curves.

## 1. Normalization and an initial height estimate without division polynomials

Choose $\alpha^4=d,\ K=\mathbf Q(\alpha)$, with $[K:\mathbf Q]\le4$. Send $B$ to the fixed integral curve

$$
                A_I:y^2=x^3-x,\qquad
                  (x,y)\longmapsto (x/\alpha^2,y/\alpha^3).

$$
Write $P,Z$ for the images of $S,R$, so $[n]P=Z$. All complex conjugates of either normalized abscissa have the same absolute value, since embeddings change the root by a fourth root of unity. The nonarchimedean parts of the usual absolute Weil heights satisfy

$$
 h_f(x(P))\le h_f(x(Z))\le L,\qquad
                   L=\tfrac12\log D+\tfrac12\log1728 .
\tag{3}

$$
Indeed $x(Z)^2=J/1728$; at every negative valuation of $x(P)$ the point is formal on the integral equation of $A_I$, and $[n]$ cannot decrease the positive valuation of its parameter. This latter implication holds even at two and at primes dividing $n$.

On the fixed curve there is an effective $C$ with

$$
                 |h(x(U))-2\widehat h(U)|\le C .

$$
It follows from the resultant comparison for the fixed $x$-duplication map and telescoping. There also exists an absolute effective $c_0>0$ with $\widehat h(P)\ge c_0$: bounded degree and the first estimate leave finitely many points with height at most one, by enumeration of the minimal polynomials of the abscissae and then the two ordinates. Torsion is detected by repeating a doubling iterate; for nontorsion a sufficiently high iterate has $x$-height above $C+1$. Parallel iteration and certified height estimates therefore give a positive computable lower bound, exactly as in §2 of the prime-to-six theorem.

Fix a centered period parallelogram of $A_I(\mathbf C)$. On a fixed small disk about zero the abscissa $x(u)$ of a point in its complex uniformization satisfies
$a|u|^{-2}\le|x(u)|\le b|u|^{-2}$, with $a,b>0$. Outside that disk in the centered parallelogram $x$ is bounded. All constants are effective, for example by the convergent Weierstrass series on the fixed square lattice. Thus there is a constant $C_1$ such that if $|x(P)|>C_1n^2$, one can choose the elliptic parameter $u$ of $P$ with both $u$ and $nu$ in the fixed small disk. In this case $\log^+|x(Z)|\le\log^+|x(P)|+C_2$. Since the absolute archimedean values agree at every embedding, (3) and the fixed $x$-height comparison imply

$$
                2n^2\widehat h(P)\le L+2\widehat h(P)+C_3 .
\tag{4}

$$
If instead $|x(P)|\le C_1n^2$, then (3) gives $2\widehat h(P)\le L+2\log(2n)+C_4$. In particular for all $n\ge2$

$$
                     \widehat h(P)\ll 1+L+\log n .
\tag{5}

$$
This first estimate avoids any goodization constants at two and any assumption on a varying elliptic logarithm in the small complex disk case.

## 2. The finite part of the height

To prove (1) one may assume $L\ll n^2$, and to prove (2) one may assume $L\ll_{C_0}n^2\log(2n)$. In both arguments (5) bounds $\widehat h(P)$ by a fixed power of $n$. Let $u_P,u_Z$ be elliptic logarithms in the centered period parallelogram. With fixed periods $\omega_1,\omega_2$,

$$
 u_Z=nu_P+a\omega_1+b\omega_2\ne0,
                 \qquad |a|,|b|\ll n.

$$
Apply [Bosser–Surroca, *Upper bound for the height of $S$-integral points on elliptic curves*, Theorem 4.2, pp. 6–7](https://arxiv.org/pdf/1208.2693#page=6), their two-period form of [David, Mém. Soc. Math. France 62 (1995), Theorem 2.1 and the first remark on p. 11](https://www.numdam.org/item/10.24033/msmf.376.pdf#page=12). Use $r=1$, the two algebraic points $P,(0,0)$ of $A_I$, their coefficients $n,0$, and the two genuine period coefficients $a,b$. The field degree is at most four. The height product in that theorem is $\max(1,\widehat h(P))$, the coefficient factor is $O(\log(2n)\log\log(3n))$, and the other height factor is $O((\log(2n))^6)$ by (5) and the assumed polynomial bound for $L$. In particular

$$
          \log^+|x(Z)|\le
             C_5(\log(2n))^8\max(1,\widehat h(P)).

$$
The Laurent double pole at zero and compactness away from it justify passing from the nonzero complex logarithm to the abscissa. Again all archimedean values have the same absolute value. Consequently

$$
   2n^2\widehat h(P)\le
       L+C_6+C_5(\log(2n))^8\max(1,\widehat h(P)).
\tag{6}

$$
For $L\ll n^2$, the effective positive minimum absorbs the error into $n^2\widehat h(P)$ once $n$ is large, proving (1). For $L\ll_{C_0} n^2\log(2n)$ the same absorption first gives $\widehat h(P)\ll_{C_0}\log(2n)$; then $\log^+|J|\le\log1728+2\log^+|x(Z)|$ gives (2). For the finitely many integers $2\le n$ below the absorption threshold, (4)–(5) already bound $\widehat h(P)$ effectively under the assumed bound on $L$; use $h(J)=4n^2\widehat h(P)+O(1)$ and enlarge the constant in (2). The restriction $n\ge2$ is necessary in (2), since $n=1$, $D=1$ allows unbounded $J$. All effective constants refer to the fixed $A_I$ and bounded algebraic degree. No rank, regulator or discriminant of a varying field occurs in (6).

There is no odd rational torsion on $B$. For a proposed odd prime divisor $l$ of rational torsion choose a good $q\equiv3\bmod4,\ q\equiv1\bmod l,\ q\ne l$ by Dirichlet's theorem; the twist has trace zero by cancellation at $x,-x$. Then $l\nmid q+1$, contradicting prime-to-$q$ torsion injection. Thus an odd divisor of the free class is a literal divisor after moving a rational torsion summand, since odd multiplication is an automorphism of the rational torsion. This proves the stated whole odd-content assertion. The effective constant has not been evaluated numerically.

## 3. Original-input consequences

Together with the prime-to-six Mordell theorem, (1) proves that **both true rational marks are $p$-primitive** for every sufficiently large actual $p$ on an integral invariant, without a height, spectral, coefficient-contact or residual digit hypothesis. The same holds for $\log D=o(p^2)$ along any sequence of large actual $p$. For the finitely many Gaussian torsion invariants, treated in the inherited-contact theorem, the non-CM exceptional primes are bounded; no torsion point is used as a Kummer generator. The [simultaneous Kummer theorem](R2119-inherited-contacts-and-simultaneous-kummer-extensions-for-two-rational-cm-marks.md) now supplies its two independent modules at every depth. In the own-unit $p\equiv11\bmod12$ row the [local-digit theorem](R2119-the-two-local-digits-and-ordinary-division-extensions-at-an-original-unit-invariant.md) supplies the ordinary group $(\mathbf Z/p^b)^4$ after its prescribed reference, at every $b$, split at $pD$, with neither primitiveness left as an extra premise. An ordinary class quotient still need not vanish.

More generally any **single-Gaussian-leg** lower bound for $H/n^2$ of size $O(\log p)$ from the [quadratic-squareclass and balanced-residue tests](R2119-a-height-cost-for-simultaneous-division-of-the-two-rational-marks-at-an-inert-coefficient-prime.md) passes to $\log D/n^2$ up to $o(1)$ when $n=p^t$. Work with $\log D=O(n^2\log p)$, since larger denominators already suffice; by (2), $H-\log D=O((\log(2n))^9)=o(n^2)$. For example if $D_2\gg p^\kappa$ for some fixed $\kappa>0$, global Gaussian $p^t$-division forces $\log D\ge p^{2t}(\kappa\log p-O(1))$. If $D_2$ grows faster one may retain its actual value in the logarithmic range of the original test; this example only asserts the displayed bound for fixed $\kappa$.

There is a further single-leg test retaining the fourth-power class. For an odd $n$, the rational two-isogeny descent on $B$ preserves $[x(R)]_2=[x(S)]_2$. Therefore

$$
              J/J_I=(x(R)/x(S))^2\in\mathbf Q^{\times4},
              \qquad J_I=1728x(S)^2/d .

$$
For an actual coefficient prime with $n=p^t$, in every fixed range $H/n^2=O(\log p)$, the source $J_I$ is integral by the strengthened denominator argument in the linked tests: any surviving large pole retains its actual depth at least $p$. Hence, with $r_q\in\{0,1,2,3\}$ the residue of $v_qJ$ modulo four,

$$
 U_4=\prod_{\substack{q\ge5\\v_qJ>0}}q^{r_q}
       \ \mid J_I,\qquad H/n^2\ge\log U_4-C .

$$
This retains the factor $q^2$ when $v_qJ\equiv2\bmod4$; the squarefree numerator alone would lose it. The same finite-height recovery just proved transfers this test to $\log D/n^2$ in the logarithmic range. In particular any missing-orbit input for which $\log U_4>(1/2+\epsilon)\log p$, with fixed $\epsilon>0$, has a $p$-primitive Gaussian mark for sufficiently large $p$. This is a test on the original positive numerator, with no chosen substitute twist.

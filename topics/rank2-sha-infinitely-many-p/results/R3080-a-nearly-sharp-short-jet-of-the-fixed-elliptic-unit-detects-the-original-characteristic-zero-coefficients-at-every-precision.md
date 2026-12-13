# R3080 — A nearly sharp short jet of the fixed elliptic unit detects the original characteristic-zero coefficients at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-nearly-sharp-short-jet-of-the-fixed-elliptic-unit-detects-the-original-characteristic-zero-coefficients-at-every-precision.md)。以下保留全部证明正文。

# A nearly sharp short jet of the fixed elliptic unit detects the original characteristic-zero coefficients at every precision

Use the fixed $E:y^2=x^3+225$, a sufficiently large split ordinary prime $p$, the compatible connected torsion points $T_n$, and [the deep-unit reconstruction](../notes/2026-12-13-one-global-unit-modulo-p-at-a-single-deep-division-point-determines-the-characteristic-zero-original-taylor-jet-to-arbitrary-precision.md). Work over the completed unramified integer ring $I$ with $O_n=I[\zeta_{p^n}]$ and maximal ideal $\mathfrak P_n$. For $3\le l\le p-1$ set
$$
                       k=1+(p-1)l.
$$
For every $a\ge1$ it suffices to know the fixed algebraic unit at a single point to precision
$$
         F_1(T_{a+1})\pmod{\mathfrak P_{a+1}^{(k+1)p^{a-1}}}
       \quad\text{to determine}\quad C_p(X)\pmod{(p^a,X^l)}.             \tag{1}
$$
In particular for the entire usual primary test one needs only the first $(4p-2)p^{a-1}$ coefficients of the **fixed rational function** $F_1$ at the origin in the Néron parameter, evaluated at the chosen division point. The previous modulus $pO_{a+1}$ has length $(p-1)p^a$. The absolute valuation sufficient in (1) is $(k+1)/(p(p-1))$, independent of the depth. In the local transform problem with arbitrary integral input measures, precision $\mathfrak P_{a+1}^{kp^{a-1}}$ can already give identical input residues for distinct jets modulo $(p^a,X^l)$. The last statement concerns the local reconstruction map; it does not vary the global $F_1$.

## Precision before primitive interpolation

Write $\gamma=1+p$, $T=\gamma(1+X)$, $f_i=\Phi_{p^i}(T)$, $M=\prod_{i=1}^a f_i$, $m=\deg M=p^a-1$ and $L_i=I[[X]]/(f_i)$. The changes of the normalized top logarithm allowed by (1) lie in $\mathfrak P_{a+1}^{(k+1)p^{a-1}}$, because the absolute valuation of the input error is greater than $1/(p-1)$. Projecting to the tame character $\theta$ preserves this error ideal. The relative different of $O_n/O_{n-1}$ for $n\ge2$ has exponent $(p-1)p^{n-1}$, by differentiating the integral generator's polynomial $Z^p-\zeta_{p^{n-1}}$. The codifferent trace formula gives
$$
             \operatorname{Tr}_{n/n-1}\mathfrak P_n^s
                      =p\,\mathfrak P_{n-1}^{\lfloor s/p\rfloor}.
$$
Using the CM norm as in the deep-unit reconstruction, the error in the undepleted reading at level $i+1$ therefore lies in
$$
                   p^{a-i}\mathfrak P_{i+1}^{(k+1)p^{i-1}}.
$$
The automorphisms relating the successive torsion generators preserve the ideals.

Pass to the primitive reading by applying $1-\operatorname{Tr}_{i+1/i}/p$. For $i\ge2$ the exponent inside the displayed power is divisible by $p$, so the bound is unchanged. For $i=1$, after removing the scalar $p^{a-1}$ the trace divided by $p$ lies in the $\theta$-part of $\mathfrak P_1^{\lfloor(k+1)/p\rfloor}$. Here $\lfloor(k+1)/p\rfloor\ge2$, and the possible orders in the $\theta$-part of $O_1$ are $1\bmod(p-1)$. The order in $O_1$ is therefore at least $p$, or the term is zero. After embedding in $O_2$ it contributes at depth at least $p^2>k+1$. The same bound is consequently preserved for $i=1$.

By the [primitive integral transform and its valuation filtration](../notes/2026-12-13-one-physical-elliptic-unit-logarithm-generates-the-integral-primitive-cyclotomic-reading-at-every-wild-depth.md), an error in the primitive input is carried back to an error in $L_i$ of the form
$$
   p^{a-i}(p A_i+X^{b_i}B_i),\qquad A_i,B_i\in I[X],\qquad
   b_1=l,\quad b_i=p^{i-1}-1+l\quad(i\ge2).                            \tag{2}
$$
Indeed the jump at $d=l-1$ at level two is precisely $k$, strictly less than $k+1$. For $i\ge2$ the jump at $d=b_i-1$ is at most $pd+p$ by the explicit jump formula. This is at most $p^i+p(l-1)$, strictly less than $(k+1)p^{i-1}$ for $p>5$ and $l\ge3$. These $d$ lie below the primitive rank $(p-1)p^{i-1}$. Distinct increasing initial orders give (2), including the case in which the primitive reduction is entirely zero. This is a statement modulo $f_i$.

## A denominator in the polynomial remainder

Use the rational projectors $D_i=\prod_{j>i}f_j/p$, $e_1=D_1$ and $e_i=D_i(1-f_i/p)$ for $i\ge2$. The terms $p^{1+a-i}A_i$ of (2) contribute zero to the desired low coefficients by the deep-unit reconstruction. For the remaining terms form
$$
                       J=\sum_{i=1}^a p^{a-i}e_i X^{b_i}B_i.
$$
The image of $J$ modulo $X^l$ is zero over the fraction field. The polynomial $pJ$ is integral. Modulo $p$ its $i=1$ term vanishes. For $i\ge2$ the reduction of $p^{a-i+1}e_i$ is a nonzero constant times $X^{p^a-p^{i-1}}$, since the only surviving term is $-\prod_{j=i}^a f_j$ and $f_j$ reduces to a unit times $X^{(p-1)p^{j-1}}$. After multiplication by $X^{b_i}$ the degree is at least $m+l$.

Divide $pJ=MV+W$ in integral polynomials with $\deg W<m$. Reduction gives $\bar W=0$ and $X^l\mid\bar V$, because $\bar M$ is a unit times $X^m$. Thus the rational remainder $W/p=J-(M/p)V$ is integral. In $I[X]/X^l$, $V$ is divisible by $p$ and $M$ is $p^a$ times a unit by the previous reconstruction. This remainder vanishes modulo $(p^a,X^l)$. Changes of representatives of (2) have zero rational remainder. For exact readings the interpolating remainder equals the integral Weierstrass remainder of $C_p$, so (1) follows.

For the assertion about the fixed rational function, $z_0(T_{a+1})$ is a uniformizer by the integral formal isomorphism. The Taylor series of $F_1$ in $z_0$ is integral at sufficiently large good primes. Its truncation to the stated length gives exactly the residue in (1). In particular a nonzero quadratic or cubic coefficient at any precision implies $\operatorname{corank}\Sha(E/\mathbf Q)[p^\infty]=0$ by the original ordinary bound and parity.

## A lower bound for the local information requirement

To compare the two exponents use the normalized local transform of the test series $B(X)=p^{a-1}X^{l-1}$. On each level $n\ge1$ take $\alpha_n=\sum_{b\in\mu_{p-1}}b^{-1}\zeta_{p^n}^{b}$ and $x=\gamma^{-1}\sigma-1$, with $\sigma$ the $\gamma$-action. Define the undepleted reading by
$$
 U_1=B(x)\alpha_1,\qquad
 U_n=B(x)\alpha_n+p^{-1}[\pi/p]U_{n-1}\quad(n\ge2).
$$
Here $[\pi/p]$ is the scalar automorphism and $\pi=\psi(\mathfrak p)$. The primitive summands have zero relative trace in all levels $n\ge2$, so this tower satisfies exactly the same norm and depletion rules. In $U_{a+1}$ the level-two summand has absolute valuation $k/(p(p-1))$ by the primitive valuation filtration. Each level $i+1$ with $i\ge2$ contributes a term divisible by $p^{i-1}$. The bottom term has valuation $l-2+1/(p-1)$ because $\sigma$ is trivial there and $\alpha_1$ is a uniformizer. All other terms therefore have strictly greater valuation than the level-two term. The indicated estimates include the case $a=1$ with no higher term.

It follows that $U_{a+1}$ has exact $\mathfrak P_{a+1}$-order $kp^{a-1}$. Its exponential is a local unit at exactly this distance from one since the absolute valuation is greater than $1/(p-1)$. The top logarithm transforms back to the distinct jet $p^{a-1}X^{l-1}$, whereas the unit one gives zero. For $l=4$ this obstruction has order $(4p-3)p^{a-1}$. It leaves a gap of only $p^{a-1}$ between the two lengths across all depths.

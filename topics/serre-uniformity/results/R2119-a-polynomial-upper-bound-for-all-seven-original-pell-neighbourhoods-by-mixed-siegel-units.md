# A polynomial upper bound for all seven original Pell neighbourhoods by mixed Siegel units

Let $p\ge167$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$ in one of [the seven Pell rows](R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md), with the actual nonsplit normalizer marking at four. Thus $J=t^3\in\mathbf Z$, $t=4s(4-s^3)$, and
$$
   s+1+w\sqrt d=(u+\sqrt d)\epsilon^n,\qquad
   (u+\sqrt d)^2=2\epsilon,\qquad
   [K][K_3]=[h],\qquad [D][K_3]=[3d].
$$
Here $n\in\mathbf Z$, $K$ is the Cartan quadratic field at $p$, $D$ is the binary sign field, and $K_3$ the rotation field of the partition of the four three-lines. Use $H=\log|J|$ and let $R_{cp}$ denote the ordinary regulator of $\mathbf Q(\sqrt{cp})$. Select $c$ according to
$$
\begin{array}{c|c|c|c}
 d&h&c\ (p\equiv1\bmod4)&c\ (p\equiv3\bmod4)\\\hline
 3&1&3&3\\
 6&1&6&3\\
 11&33&11&11
\end{array}
$$

**Theorem.** In all seven rows, with absolute effective constants,
$$
      \boxed{\quad 1+|n|\ \asymp\ 1+H\
             \ll p R_{cp}\log p\ll p^{3/2}(\log p)^2 .\quad}        \tag{1}
$$
More precisely let
$$
 (N,B)=
 \begin{cases}
 (12p,96(p^2-1)) & p\equiv1\bmod4,\\
 (3p,8(p^2-1)) & p\equiv3\bmod4.
 \end{cases}
$$
Above $H\ge C p\log p$, for an absolute effective $C$, there is an integer $m>0$ satisfying
$$
    0<\left|mR_{cp}-6B\,|2n+1|\log\epsilon\right|
                 \ll p^3\exp(-H/N).                                \tag{2}
$$
In particular this gives a two-logarithm test at the individual coefficient prime. It does not assert an absolute bound on $p$.

## 1. A quadratic unit with the actual three and four markings

For each required level $r=p,3$ or $4$ identify $E[r]$ with the corresponding rank-two unramified quadratic algebra so that its Cartan acts by multiplication. At three the partition stabilizer is the projective nonsplit normalizer, and its rotation sign cuts out $K_3$ by [the computation on the four lines](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md), §1. At four the Cartan sign is the binary permutation sign since the Cartan reduces to the group of order three and the other coset to transpositions. Let $Q_r$ be the norm form in the selected identification. For $r$ odd let $\chi_r$ be the Legendre character modulo $r$, and take $\chi_4$ to be the nontrivial character modulo four.

For a point $v\in E[N]$ of exact order $N$, use its primitive components $v_r$ at the pairwise coprime factors $r$ in $N$, and give it weight
$$
                          W(v)=\prod_{r}\chi_r(Q_r(v_r)).
$$
These weights are signs. A multiplier has determinant its norm, and composition with quadratic conjugation changes the determinant by $-1$ while preserving the norm multiplier. Hence for $\sigma\in G_{\mathbf Q}$ the weight changes by the product of the $\chi_r$ of the determinants and the actual Cartan signs at those factors with $\chi_r(-1)=-1$.

In the case $p\equiv3\bmod4$, the determinant characters give square class $(-p)(-3)=3p$ by the Weil pairing and quadratic reciprocity. The additional signs give $[K][K_3]=[h]$. In the case $p\equiv1\bmod4$, the determinant characters give $[(-4)(-3)p]=[12p]$ and the additional signs give $[D][K_3]=[3d]$. In both cases,
$$
                      W(\sigma v)=\chi_{cp}(\sigma) W(v),
$$
where on the right $\chi_{cp}$ denotes the quadratic Galois character of the field in the theorem.

For a primitive point $v$ let $u_v$ be the Siegel function to exponent $12N$ on the elliptic curve marked by $v$. Thus, in the complex uniformization with $v=(a\tau+b)/N$, it is $g_{(a/N,b/N)}(\tau)^{12N}$. We use [Bilu–Parent, *Runge's method and modular curves*, Propositions 4.1–4.2 and §2.2](https://arxiv.org/pdf/0907.3306). In particular $u_v$ transforms by the action on the torsion vector, so its value on this rational $E$ satisfies $\sigma(u_v)=u_{\sigma v}$. Equivalently the full-level function for a vector descends under its stabilizer to the curve of a point of order $N$, and evaluation commutes with changing the marked point. The function and $(1-\zeta_N)^{12N}u_v^{-1}$ are integral over $\mathbf Z[j]$. Since $N$ has at least two distinct prime factors, $\Phi_N(1)=1$ and $1-\zeta_N$ is a unit. Thus at our integral $J$ all these values are algebraic units. It follows that
$$
                 U=\prod_{v\text{ of exact order }N}u_v^{W(v)}
$$
is a unit in $\mathbf Q(\sqrt{cp})$, with its nontrivial conjugate equal to its inverse. In particular $\log|U|$ is an integral multiple of $R_{cp}$.

## 2. Exact leading term at the real cusp

Use a fundamental domain period $\tau$, write $q=e^{2\pi i\tau}$, and use the primitive coordinates $(a,b)\bmod N$ of §1. All local norm forms below are in these coordinates. The changes to the original Cartan frames are invertible, and even a unit scalar from the choice of component projection is harmless. Let
$$
      e_r=\chi_r(Q_r(0,1)),\qquad e=\prod_r e_r.
$$
The sum of the local weights over $b$ for fixed $a$, omitting nonprimitive pairs, is
$$
 \begin{cases}
 e_r(r\mathbf 1_{r\mid a}-1) & r=p,3,\\
 e_4(4\mathbf 1_{4\mid a}-2\mathbf 1_{2\mid a}) & r=4.
 \end{cases}                                                     \tag{3}
$$
For odd $r$, if $a=0\bmod r$ the $r-1$ allowed terms are identical. For nonzero $a$ the quadratic polynomial in $b$ has nonzero discriminant by anisotropy, and completing the square gives the character sum $-e_r$. This uses $\sum_b\chi_r(b^2-t)=-1$ for $t\ne0$, by counting factorizations of $t$. For $r=4$, the coefficients of $a^2,ab,b^2$ are all odd since the reduction is the anisotropic binary form over $\mathbf F_2$. For odd $a$ the terms at $b,b+2$ cancel. For even $a$ only the two odd $b$ occur, with sign $e_4$ at $a=0\bmod4$ and $-e_4$ at $a=2\bmod4$.

The $q$-order of $u_v$ is $6N B_2(a/N)$, with $0\le a<N$ and $B_2(X)=X^2-X+1/6$. The sum of $B_2(a/N)$ over $a$ divisible by $f\mid N$ is $f/(6N)$. Thus multiplying the local formulas (3) and summing shows that the signed $q$-order of $U$ is
$$
               e\prod_{r=3,p}(r^2-1)
                     \prod_{r=4,\ r\mid N}(4^2-2^2)=eB ,
$$
where the second product is one for $4\nmid N$. All leading factors have modulus one except those for $a=0$, whose absolute values before the $12N$ power are $|1-\zeta_N^b|$. Their weights are all $e$ for $b$ prime to $N$. Consequently their total absolute leading coefficient is $\Phi_N(1)^{12Ne}=1$.

For $|q|^{1/N}\le 1/2$ the remaining logarithm of each Siegel function in absolute value is $O(|q|^{1/N})$ after removing its leading monomial and coefficient. Indeed its product factors have arguments of absolute values $|q|^{k+a/N},|q|^{k+1-a/N}$ for $k\ge0$, with the exponent zero term removed. Summing the two geometric series and using $|\log|1-z||\le2|z|$ suffices. There are at most $N^2$ vectors. Since $j=q^{-1}+O(1)$ in the fundamental domain, $\log|q|=-H+O(e^{-H})$ when $H$ is large. We have proved
$$
                    \big||\log|U||-BH\big|
                              \ll p^3 e^{-H/N}.                    \tag{4}
$$

## 3. The other logarithm and its normalization

Let $X=\epsilon^{|2n+1|/2}$. Since $(u+\sqrt d)^2=2\epsilon$ and $u^2-d=-2$, the first Pell coordinate $x=s+1$ has
$$
                          |x|=(X-X^{-1})/\sqrt2 .
$$
Now $J=-64(x-1)^{12}(1-4/(x-1)^3)^3$. As $X$ grows,
$$
                     H=12\log X+O(X^{-1})
                       =6|2n+1|\log\epsilon+O(e^{-H/12}).          \tag{5}
$$
The constants cancel because $64=(\sqrt2)^{12}$. Equations (4) and (5) give the upper bound in (2), with $m=|\log|U||/R_{cp}>0$ for $H\ge Cp\log p$. The two real quadratic fields $\mathbf Q(\sqrt d)$ and $\mathbf Q(\sqrt{cp})$ are distinct, since $p\ge167$. Equality of the two logarithmic terms would give a common rational unit of absolute value greater than one. This proves the strict lower inequality of (2).

## 4. Effective upper bound

Let $\varepsilon_{cp}>1$ be a fundamental unit, so $R_{cp}=\log\varepsilon_{cp}$, bounded away from zero for real quadratic fields. The two logarithms in (2) are in a field of degree four. Their multiplicative arguments have logarithmic heights $R_{cp}/2$ and $(\log\epsilon)/2$, respectively, with $\epsilon$ in the fixed three-element list. Both integer coefficients are $O(p^2(1+H))$ by (4) and (5). Thus the main lower bound of [Baker–Wüstholz, *Logarithmic forms and group varieties* (1993)](https://doi.org/10.1515/crll.1993.442.19) gives
$$
         \log\left|mR_{cp}-6B\,|2n+1|\log\epsilon\right|
                         \ge -C'R_{cp}\log(p(2+H))
$$
for an absolute effective $C'$. Comparison with (2) yields
$$
                   H\ll p R_{cp}\log(p(2+H)).
$$
This also holds below the threshold in (2). For the positive fundamental discriminant $\Delta$ of $\mathbf Q(\sqrt{cp})$, Dirichlet's class number formula gives $2h_\Delta R_{cp}=\sqrt\Delta L(1,\chi_\Delta)$ with the ordinary class number. Periodicity and partial summation give $L(1,\chi_\Delta)\ll\log\Delta$, and $\Delta\ll p$. Hence $R_{cp}\ll\sqrt p\log p$. Substitution first gives $H\ll p^3$ by monotonicity of $H/\log(p(2+H))$ for large $H$, then $\log(p(2+H))\ll\log p$. This proves (1).

# A rational matrix for both reductions and the growth of its arithmetic rows

Let $E:y^2=x^3+225$. On its scalar-five coordinate curve $E_1:y^2=x^3+1$ keep the Néron parameter $z$, the sigma function with $\sigma'(0)=1$, and the degree-ninety unary theta section
$$
 U(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)=\sum_{n\ge0}u_nz^n .
$$
Here $P_{225}$ is the [degree-fourteen polynomial, (2)](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). It specifies the dyadic, ternary and quinary tests of the primitive curve. The section is invariant under $\mu_6$, starts with $35z^6$, and has the full lattice $\Lambda$ of the indicated Néron differential as its theta lattice. For each $k,m\ge1$ set
$$
 \begin{aligned}
  r&=6k,\qquad D_k=r^2-1,\qquad c_k=90[z^r]\log(\sigma(z)/z),\\
  Z_{k,m}&=\frac{D_k^{2m-2}}2\left((2m)!\,u_{2mr}
                                  -4m!\,c_k^m u_{mr}\right).
 \end{aligned}                                                     \tag{1}
$$
These are rational numbers defined before a prime is chosen. The first column is the [two-weight curvature correction](2026-12-10-the-same-curvature-corrected-two-weight-coefficient-at-ordinary-and-inert-primes.md). If $p=6k\pm1$ is a sufficiently large prime and the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, then for **every** $m\ge1$,
$$
 v_p Z_{k,m}\ \ge\
 \begin{cases}
  1+3v_p(m), &p=6k-1,\\
  1+2v_p(m)+v_p(m!), &p=6k+1 .
 \end{cases}                                                       \tag{2}
$$
All finite collections of distinct rows of (1) are linearly independent over $\mathbf C$, even after discarding any finite set of columns. In both types of reduction the growth of the entries at $m=p^a$ determines whether the entire usual primary group is finite. We specify the factorial at the ordinary prime below. The dependence on the curve in this statement includes its rank two, the original comparison of primitive central values, and the nonvanishing of its mixed height at the split primes.

## The signed difference at an inert prime

Suppose $p=6k-1$. Write $b=pc_k$. The [full inert-order formula, (1), (5)](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives $b\in\mathbf Z_p^\times$ and a restricted series $M(X)$ such that
$$
 M(m)=m!c_k^{-m}u_{mr},\qquad
 M(0)=0,\qquad
 M'(0)\ne0\ \Longleftrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty .
$$
The full comparison uses the original signed Bockstein and the rank-zero reference in the signed square. In particular finiteness concerns the usual group, including when its order is divisible by $p$. Formula (1) becomes the exact identity at every $m$,
$$
 Z_{k,m}=\frac12D_k^{2m-2}c_k^{2m}\{M(2m)-4M(m)\}.                \tag{3}
$$
The multiplier outside the braces has valuation $-2$, since $D_k=p(p+2)$ and $v_p(c_k)=-1$.

In the Newton series for $M$ the term indexed by $j$ is $(X)_jc_k^{-j}w_{jr}$, where $w_i=[z^i]\exp(-c_kz^r)U$ and $v_p(w_i)\ge-\lfloor i/(5(p-1))\rfloor$. For $j\ge3$ the coefficient $c_k^{-j}w_{jr}$ has valuation at least three. Indeed $j=3$ has zero floor, and for $j\ge4$ the ratio $(p+1)/(5(p-1))$ is at most $1/4$ for $p\ge11$. The valuations tend to infinity with $j$. Each falling factorial has integral monomial coefficients, so every monomial of degree at least three in the entire $M$ has coefficient in $p^3\mathbf Z_p$. The contribution of degree two cancels identically in (3). It follows that for a restricted integral $H_p$ one has
$$
 M(2X)-4M(X)=-2M'(0)X+p^3 X^3H_p(X).                              \tag{4}
$$
This proves the first bound in (2). If the usual primary group is finite, (3)–(4) give for every sufficiently large $a$
$$
                v_p Z_{k,p^a}=a+v_p(M'(0))-2.                       \tag{5}
$$
Conversely the infinite-primary bound at $m=p^a$ is at least $3a+1$. Thus the distinction in (5) requires no a priori unit assumption about $M'(0)$.

## The primitive ordinary row and its two factorials

Now $p=6k+1$. The additive-coordinate calculation of [the first curvature digit, (4)](2026-12-10-the-same-curvature-corrected-two-weight-coefficient-at-ordinary-and-inert-primes.md) gives $pc_k\equiv-90d_k\bmod p$, with $d_k=[t^k](1+t)^{-1/2}$ an ordinary unit. Also $D_k=p(p-2)$. We use the [ordinary interpolation in the original Néron frame, (5)](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). For $j>0$ put $h_{jr}=(jr)!\,u_{jr}$. There is one fixed bounded integral Katz series $A(T)$ for this prime and an argument $v$ satisfying $v_p(v-1)=1$ such that
$$
                     v_p A(v^j-1)=2v_p h_{jr}.                       \tag{6}
$$
The CM period is a unit. The two terms subtracted from one in the primitive Euler factors have positive valuation $jr$ at the chosen ordinary place. The fixed algebraic scale and its fixed geometric power are units after omitting finitely many primes. Equation (6) holds for all positive $j$ at each remaining split prime. It does not use complete splitting of the scale field.

The original rank gives $A\in(T)^2$, and if the usual primary group is infinite one has $A\in(T)^4$. Thus $v_p h_{jr}\ge 2+2v_p(j)$ in the latter case. Write $s_p(n)$ for the sum of base-$p$ digits of $n$. Since $j(p-1)>0$ is divisible by $p-1$, its digit sum is a positive multiple of $p-1$. Legendre's identity gives
$$
                  v_p((jr)!)=j-\frac{s_p(jr)}{p-1}.                  \tag{7}
$$
Before combining the two terms, their valuations in (1) are precisely
$$
 \begin{aligned}
 &v_p((2m)!)-2+\frac{s_p(2mr)}{p-1}+v_p h_{2mr},\\
 &v_p(m!)-2+\frac{s_p(mr)}{p-1}+v_p h_{mr}.
 \end{aligned}                                                       \tag{8}
$$
The term $-2$ in the second line includes $v_p(c_k^m)=-m$. Substitution of the infinite-primary bound into each line proves (2).

Write $d_p=\operatorname{ord}_0 A$. This order is finite. In fact the complex argument below shows some $u_{jr}\ne0$ on every positive multiple progression of $r$, and (6) gives a nonzero value of $A$. By the [ordinary mixed-height comparison, (10)](2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md), $d_p=2$ precisely for a finite usual primary group. The $p$-adic analytic order at zero now gives
$$
 v_p h_{p^a r}=v_p h_{2p^a r}
      =\tfrac12d_p(a+1)+\tfrac12v_p([T^{d_p}]A)
$$
for all sufficiently large $a$, using $v_p(v^{p^a}-1)=v_p(v^{2p^a}-1)=a+1$. Both digit sums in (8) then equal $p-1$. The first factorial in (8) has strictly larger valuation than the second for $a\ge1$. The valuation of their difference equals that of the second term. Consequently
$$
 v_p\left(\frac{Z_{k,p^a}}{(p^a)!}\right)
    =\frac{d_p}{2}(a+1)+\frac12v_p([T^{d_p}]A)-1
                  \quad(a\ \text{sufficiently large}).              \tag{9}
$$
Thus the asymptotic slope after removing the displayed factorial is one precisely when the usual primary group is finite. For the inert prime, (5) uses $Z_{k,p^a}$ itself.

## The complex order on every fixed progression

We prove the needed archimedean fact directly for the original theta section. The quasi-periods of the hexagonal lattice satisfy $\eta(\lambda)=\pi\bar\lambda/\operatorname{area}(\Lambda)$. This follows from the cubic automorphism and Legendre's period relation. For $a\in\mathbf C$ write
$$
 (T_aF)(z)=\exp\left(-c\bar a z-c|a|^2/2\right)F(z+a),\qquad
               c=90\pi/\operatorname{area}(\Lambda)>0 .
$$
The sigma translation formula and the ellipticity of $P_{225}(\wp^3)$ give $T_\lambda U=\chi(\lambda)U$ for $\lambda\in\Lambda$, with $|\chi(\lambda)|=1$. Thus $e^{-c|z|^2/2}|U(z)|$ is bounded and periodic. The same statement holds for $F_j(z)=U(\zeta_r^j z)$ with lattice $\Lambda_j=\zeta_r^{-j}\Lambda$. The $\mu_6$ symmetry makes the arithmetic-progression projector
$$
 P_k(z)=\frac1k\sum_{j=0}^{k-1}F_j(z)
                  =\sum_{m\ge0}u_{rm}z^{rm}.                        \tag{10}
$$
For $0\le i<j<k$, the rational spans of the two rotated lattices intersect only at zero. Indeed the ratio of any two nonzero elements of $\Lambda$ belongs to $K=\mathbf Q(\sqrt{-3})$. A coincidence would put $\zeta_r^{j-i}$ in $K$, whose roots of unity form $\mu_6$.

Here are details ensuring that (10) has order two, even if values on individual rays cancel. For each $i$ consider finite sums of translates $T_bF_i$. The operators $T_\lambda$, $\lambda\in\Lambda_i$, act on each summand through eigenvalues of modulus one, because their commutator with $T_b$ is the scalar $\exp(\pm2ic\,\mathrm{Im}(\bar b\lambda))$. Operators from two basis vectors of $\Lambda_i$ commute, since $c\,\operatorname{area}(\Lambda_i)=90\pi$. Any such finite sum therefore decomposes in the simultaneous eigenspaces of the lattice basis. Eigenspaces with different pairs of eigenvalues are linearly independent.

Choose a nonzero $a\in\Lambda_j$ with $i\ne j$. The character of the commutator with the two basis vectors of $\Lambda_i$ has infinite order. If it had finite order, both symplectic pairings $c\,\mathrm{Im}(\bar a\lambda)/\pi$ would be rational. Expressing $a$ in the real basis of $\Lambda_i$ and using $c\,\operatorname{area}(\Lambda_i)/\pi=90$ would put $a$ in its rational span. On the simultaneous lattice eigencharacters $T_a$ therefore acts by a translation of infinite order. No nonzero finite sum of these eigencomponents can be a $T_a$-eigenvector, because its finite nonempty support would have to be invariant under that translation. In particular $T_a-s$ is injective on this space of finite sums for every $s\in\mathbf C$.

To isolate the term from $\Lambda_0$ in (10), treat $j=1,\ldots,k-1$ successively. After the previous operators are applied, each summand is still a finite sum of translates for its own lattice. For $a\in\Lambda_j$ the finitely many eigenvalues on its current $j$-sum may be killed by the product of the corresponding $T_a-s$. On the current $\Lambda_0$-sum every one of these factors is injective. After this finite procedure the resulting function consists of nonzero $\Lambda_0$-terms alone. Use polynomials in the translations for the two basis vectors of $\Lambda_0$ to isolate a single nonzero simultaneous eigencomponent. This result has unitary automorphy on $\Lambda_0$. Its absolute value multiplied by $e^{-c|z|^2/2}$ is periodic and nonzero somewhere. Evaluation at translates of that point shows that it has order two. The initial function $P_k$ has order at most two by its Gaussian bound. Finite translations, multiplication by exponentials of linear functions, and finite sums preserve the bound of order at most $\max(1,\rho)$ for functions of order at most $\rho$. Consequently $P_k$ also has order exactly two.

The coefficient formula for the order of an entire function now yields
$$
 \limsup_{m\to\infty}\frac{\log|u_{rm}|}{m\log m}=-\frac r2,
 \qquad
 \limsup_{m\to\infty}\frac{\log|u_{2rm}|}{m\log m}=-r,               \tag{11}
$$
with $\log 0=-\infty$. To see that $c_k\ne0$, put $\wp(z)=z^{-2}+\sum_{n\ge1}a_nz^{6n-2}$. On $E_1$, $a_1=g_3/28=-1/7$. For $n\ge2$, the equation $\wp''=6\wp^2$ gives
$$
 ((6n-2)(6n-3)-12)a_n=6\sum_{i=1}^{n-1}a_i a_{n-i}.
$$
The multiplier on the left is positive, so $(-1)^n a_n>0$ for every $n$. From $(\log(\sigma/z))''=-\wp+z^{-2}$ one obtains $c_k=-90a_k/((6k)(6k-1))\ne0$.

In the first term of (1) Stirling's formula and (11) give upper logarithmic slope $2-r$, measured relative to $m\log m$. For the second the exact upper slope is $1-r/2$. The factors $D_k^{2m-2}$ and $c_k^m$ contribute only $O_k(m)$. Since $r\ge6$, the second slope is strictly greater than the first. Along a subsequence approaching the second upper slope the first term has a negligible ratio. Thus
$$
           \limsup_{m\to\infty}\frac{\log|Z_{k,m}|}{m\log m}
                            =1-3k .                                  \tag{12}
$$
In any nontrivial finite linear combination of distinct rows, take the smallest row index with a nonzero coefficient and a subsequence realizing its upper slope. Every other term is smaller by an exponential in $m\log m$ along that subsequence. The combination cannot vanish eventually. This proves the asserted row independence and shows that a nonzero finite minor exists on every finite row set, even with all column indices above any prescribed cutoff.

The local divisibilities in (2) cover the entire row attached to each prime. The complex proof furnishes no uniform upper bound on the column indices of a witnessing minor as the row set grows. In particular (12) and the row divisibilities alone do not give infinitely many primes with finite usual primary group.

# R2709 — One divided polynomial on the prime shell and linear-weight recovery of the ordinary angular logarithm at all depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-divided-polynomial-on-the-prime-shell-and-linear-weight-recovery-of-the-ordinary-angular-logarithm-at-all-depths.md)。以下保留全部证明正文。

# One divided polynomial on the prime shell and linear-weight recovery of the ordinary angular logarithm at all depths

Use the strong ray, fixed level, and sections $T_h$ of [the half-range return](../notes/2026-12-12-two-fixed-level-cusp-form-sequences-and-a-half-range-rankin-cohen-return-for-the-complete-ordinary-first-digit.md). In this note use $\rho$ for an old residue instead of $h$. In particular $p=\pi\bar\pi$, $\pi\equiv1\bmod720$, $u=\bar\pi$ in the direction completion at $(\pi)$, $a_p=u+\pi$ and $d$ is the common clearing factor. Restrict to sufficiently large such $p$, with the fixed exclusions of the ordinary comparison. We recover the same $\Lambda_p^*$ at **every precision** from the single norm-$p$ shell. The two sequences use the fixed tame level $3\cdot720^2$ and are defined before selecting any prime.

For $g=D(a,b)$ of norm $m=Na+Nb\equiv1\bmod720$ write $\rho=g\bmod720$. On homogeneous polynomials use the linear functional
$$
 {\cal M}_\rho(X^iY^j)=
                (\partial_1^i\partial_2^j T_\rho)(0,0).
$$
For even $n\ge6$ define
$$
 \begin{split}
 P_{g,n}(X,Y)&=
 \frac{(Na\,X-abY)^n-(Nb\,X+abY)^n}{n(Na+Nb)},\\
 D_n(q)&=\sum_g {\cal M}_\rho(P_{g,n})q^{Na+Nb},\qquad
 J_n(q)=\sum_g w(g)b^n q^{Na+Nb}.
 \end{split}                                                        \tag{1}
$$
The two sums use exactly the norm restriction above. The numerator is divisible by $Na+Nb$ as a polynomial: putting $Z=Nb\,X+abY$ gives
$$
             P_{g,n}=\sum_{i=1}^n\frac{(-1)^i}{i}\binom{n-1}{i-1}
                              m^{i-1}X^i Z^{n-i}.                   \tag{2}
$$
Thus $D_n$ is a quasimodular form of weight $2n$ and depth at most $n-1$. Indeed after the old residues are fixed, each term is an old binary theta product with monomial $(ab)^j$, acted on by a total of $n-1-j$ Fourier derivatives from $m$ and $Nb$. The theta factors have weight $j+1$, including $j=0$. The other form $J_n$ is the cusp form of weight $n+2$ used in the half-range return.

For $r\ge1$, $n=r(p-1)$, form the actual coefficient
$$
             A_p(r)=[q^p]\left(a_p^{-r}D_n+
                                    \frac{2}{np}J_n\right).
                                                                    \tag{3}
$$
These numbers are integral at the direction place. For a desired precision $H\ge1$ put
$$
 K=\max\{j\ge1:j-v_p(j)\le H\},\qquad
 R=1+\lfloor K/(p-1)\rfloor,\qquad
 e_r=(-1)^{r-R}\binom{r-1}{R-1}\binom{R+K-1}{r}.
$$
Then
$$
 \boxed{\quad
   \sum_{r=R}^{R+K-1}e_r A_p(r)\equiv
      12u(1-p/u^2)\frac{\log_p(1+p)}{p}\,\Lambda_p^*
                                                  \pmod{p^H}.\quad}  \tag{4}
$$
In particular $K=H$ for $H\le p-2$, and always $K\le H+\lfloor\log_p(2H)\rfloor$, since $v_p(j)<j/2$ for $p\ge5$ and the defining inequality implies $j\le2H$. All $n$ in (4) satisfy $K<n\le pK$. For the first digit the new $[q^p]D_{p-1}$ agrees modulo $\pi$ with the actual Rankin–Cohen coefficient $[q^p]B_{p-1}$ of the half-range return. The Igusa period is absent at arbitrary depth.

## A logarithm on each first image

Write $T=d\lambda(S_A\boxtimes S_C-S_C\boxtimes S_A)$ and $\mu,\mu_\rho$ for the physical ordinary measures of $T,T_\rho$. They are integral in a common unramified coefficient ring at our primes. The derivative of the common Igusa chart is denoted by $v$, so $\int X^iY^j\,d\mu_\rho=v^{-i-j}{\cal M}_\rho(X^iY^j)$ and $v^{p-1}\equiv a_p\bmod p$. For the latter equality use the Frobenius of $E_1$ as in [the cyclic Taylor calculation](../notes/2026-12-12-a-single-sequence-of-cyclic-taylor-determinants-for-the-entire-split-product-and-its-exact-complex-defect.md); its trace agrees with $a_p$ on this ray.

We spell out the normalizations at the direction place. For a norm-$p$ matrix $g$ write
$$
             L_1=\bar a X-bY,\quad L_2=\bar b X+aY .
$$
The [ordinary covariance (13)](R1451-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-three-original-logarithmic-periods.md) says that $\mu_\rho(C)=u\,\mu((\bar g/u)C)$ for every compact open $C$ in the standard lattice. Here $\bar g$ denotes entrywise conjugation, the old action is $W(\bar g)$, and the two coordinates of $\bar g(X,Y)^t$ are $L_1,L_2$. For $ab\ne0$ the only possible image direction modulo $p$ outside the origin satisfies $L_1+(b/a)L_2=0\bmod p$. In particular both forms are units or both nonunits. Write $E_g=\{L_2\in\mathbf Z_p^\times\}$. Its mass is exactly $w(g)$: the complement maps onto $p\mathbf Z_p^2$ after applying $\bar g/u$, and this latter set has mass zero. Indeed the same covariance with the old-trivial scalar $(\pi/u)I$ gives
$$
                 \mu((\pi/u)C)=u^{-2}\mu(C)
$$
and the total mass of $\mu$ is zero. Each of the $p-1$ unit directions occurs twelve times. Thus with $l(z)=\log_p(z)/\log_p(1+p)$,
$$
 \sum_{Ng=p,\ ab\ne0}\int_{E_g} l(L_1/L_2)\,d\mu_\rho
            =12u\int_{(\mathbf Z_p^\times)^2}l(X/Y)\,d\mu .         \tag{5}
$$

The integral on the right is $(1-p/u^2)\Lambda_p^*$. Here is a direct check including the sign. For the primitive slope $j\bmod p^k$ of [the repeated shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md), covariance at determinant valuation $k$ gives
$$
               w_k(j)=u^k\mu\{X+jY\equiv0\bmod p^k\}.
$$
Indeed the conjugate matrix image is the annihilator of the original line under the dot product, by the norm identity and equality of lattice indices. The center of the swapped tensor gives the conjugate reading by (7) there. Consequently
$$
 u^{-k}\sum_{j\bmod p^k}^{\times}w_k(j)l(j)
 \equiv
     \sum_{i=0}^{k-1}(p/u^2)^i
            \int_{(\mathbf Z_p^\times)^2}l(X/Y)\,d\mu\pmod{p^{k-1}}.
$$
For a common exact valuation $i<k$, the $p^i$ solutions are the lifts of $-X/Y$ from level $k-i$. Their logarithms sum to $p^i l(X/Y)$ modulo $p^{k-1}$ by the product of unit lifts. The change by $(\pi/u)^i$ gives $u^{-2i}$. If both coordinates vanish modulo $p^k$, the sum over all units is zero modulo $p^{k-1}$. The sign costs nothing as $l(-1)=0$. The limit on the left is $\Lambda_p^*$ by (1) of the repeated shell, proving the claim.

## The divided characteristic-zero values and the precision cutoff

At norm $p$, (2) has integral coefficients since $i-1\ge v_p(i)$. The moments are integral. For the $J_n$ term the axes have weight zero and $\sum_g w(g)=0$ on this shell. All remaining $b$ are units and $b^n-1$ is divisible by $np$ locally, proving the integrality in (3).

For $g$ off the axes and $(X,Y)\in E_g$, put
$$
       U=\frac{v^{p-1}}{a_p}(aL_1)^{p-1},\qquad
       V=\frac{v^{p-1}}{a_p}(bL_2)^{p-1}.
$$
Both belong to $1+p{\cal O}$ in the coefficient ring. By homogeneity the integral giving the contribution to $a_p^{-r}[q^p]D_n$ has integrand
$$
                          \frac{U^r-V^r}{r(p-1)p}.                  \tag{6}
$$
Outside $E_g$ both products $aL_1,bL_2$ are divisible by $p$. On the axes this also holds everywhere, since the only possibly nonzero product is $pX$. These contributions have valuation at least $n-1-v_p(n)\ge H$ for the range in (4). This explains the shift of the first interpolation index.

For any $U,V\in1+p{\cal O}$ the expansion
$$
 \frac{U^r-V^r}{rp}
       =\sum_{j\ge1}
          \frac{(U-1)^j-(V-1)^j}{jp}\binom{r-1}{j-1}
$$
holds on positive integers, and at zero by continuous extension. The omitted part for $j>K$ vanishes modulo $p^H$ everywhere on $\mathbf Z_p$ since $j-1-v_p(j)\ge H$. What remains is a polynomial of degree $<K$, whose value at zero is given by the integral Lagrange coefficients $e_r$ at the specified consecutive integers. At zero (6) is therefore read as
$$
               \frac1p\log_p(aL_1/(bL_2)).
$$
Here the possibly nonrational factor $v^{p-1}/a_p$ cancels before the logarithm is used. The same argument applied to $U=b^{p-1}, V=1$ gives the interpolated contribution of $2[q^p]J_n/(np)$ as $2\sum_g w(g)\log_p b/p$, omitting the axes.

Since $\mu_\rho(E_g)=w(g)$, the scalar term from the first logarithm is $\sum_g w(g)\log_p(a/b)/p$. It cancels the second contribution exactly by exchange of $a,b$. What remains is (5) multiplied by $\log_p(1+p)/p$, as required. Taking $H=1$ in (4) gives
$$
             12u^2\Lambda_p^*
               \equiv [q^p]D_{p-1}-2a_p[q^p]J_{p-1}/p\pmod\pi ,
$$
proving the asserted agreement with the classical bracket.

The factor in (4) is a unit. Thus some nonzero reading in (4) is equivalent to finiteness of the whole usual primary for this $p$, by [the ordinary comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md). For the infinitude problem one must still prove a nonzero reading for infinitely many distinct study primes.

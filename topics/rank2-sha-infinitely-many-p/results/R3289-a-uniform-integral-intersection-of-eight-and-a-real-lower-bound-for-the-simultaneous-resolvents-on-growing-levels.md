# R3289 — A uniform integral intersection of eight and a real lower bound for the simultaneous resolvents on growing levels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md)。以下保留全部证明正文。

# A uniform integral intersection of eight and a real lower bound for the simultaneous resolvents on growing levels

Keep the [simultaneous resolvent construction](../notes/2026-12-13-two-fixed-cusp-arcs-on-full-integral-homology-and-the-exact-common-denominator-of-rational-resolvent-intersections.md) for the [curve of conductor $N=24300$](../notes/2026-12-13-a-single-absolute-discriminant-in-degree-twice-a-prime-detects-the-usual-selmer-excess.md). One can make both input cycles fixed combinations of arcs with the following extra properties, uniformly in $M=Nqr$. Write
$$
 W=(1-W_q)(1-W_r)(T_7-8)\{0,\infty\},\qquad
 Y(y)=\{y,-y\}.
$$
At all the levels used below,
$$
                 |\langle W,Y(1/13)\rangle|=8.                    \tag{1}
$$
One can choose a single $Y^\circ=Y(1/13)+C Y(x/d)$ that tests the primitive line at every sufficiently large study prime as before, with $C=16$ or $32$, and
$$
      8\le |h_M|\ll 1,\qquad
      h_M=\langle W,Y^\circ\rangle\equiv8\bmod 16.                 \tag{2}
$$
In particular no unknown first nonzero moment of the resolvent is needed. For the one-prime operator $R_t$ of that construction write
$$
    I_t(z)=\langle (R_t^2+z)^{-1}W,Y^\circ\rangle .
$$
There are arbitrarily large admissible primes $t$ giving **simultaneously**
$$
 \left|(t-1)^2 I_t((t-1)^2)-h_M\right|\ll\frac{\log M}t,
 \qquad
 \operatorname{den}(I_t((t-1)^2))_S=
                 \prod_{p\in S} p^{(2a_p-s_p)_+}.                 \tag{3}
$$
All implied constants are independent of $S$, depths and level. Here $D=\prod_{p\in S}p^{a_p}$, $s_p=\ell\Sha(E/\mathbf Q)[p^{a_p}]$, and the denominator is reduced. In particular the **whole** reduced denominator is $\gg t^2$ for $t$ larger than a fixed large multiple of $\log M$. The same nonvanishing and growth, with a denominator factor specified below, survive the pairwise gcd construction.

## The geometric intersection

Impose $q,r\equiv-1\bmod 13d$ with $d$ fixed prime to $13\cdot 7N$, and take $q,r>13d+7$. As in the earlier construction, choose $0<x/d<1/2$ with nonzero primitive odd old symbol. To arrange the coprimality, restrict the period homomorphism on $\Gamma_0(N)$ to the finite-index subgroup $\Gamma_0(7\cdot13N)$. It stays nonzero since every element has a positive power in that subgroup. Translate the resulting endpoint by an integer and use oddness; the symbol on a path to infinity is periodic and vanishes at $0$ and $1/2$. The congruences on $q,r$ remain available by the same disjointness argument. All the arcs used as tests have both endpoints of cusp type zero.

With the standard representatives of $T_7$,
$$
             (T_7-8)\{0,\infty\}=\sum_{i=1}^6\{i/7,0\}.
$$
For $m=1,q,r,qr$, all lifts of the transform by $W_m$ of the $i$-th arc are represented by the matrices
$$
          \begin{pmatrix}ma&b\\Mc&me\end{pmatrix},
                    \qquad mae-(M/m)bc=1 .
$$
Their endpoint vectors are $U=(mai+7b,Mci+7me)$ and $V=(b,me)$ with determinant $im$. Compare a fixed lift of the test arc with vectors $Z_\pm=(\pm x,d)$, using also $(x,d)=(1,13)$. At a transverse interior intersection the endpoints alternate on the real projective line. The two products on the left in
$$
 \det(U,Z_+)\det(V,Z_-)-\det(U,Z_-)\det(V,Z_+)
                   =\det(U,V)\det(Z_+,Z_-)
$$
then have opposite signs. Each of the four integral factors is nonzero and has absolute value at most $2imxd$. Adding and subtracting the determinants gives
$$
       |U_2|,|V_2|\le 2imd,\quad |b|\le 2imx,\quad
       |Mc|\le16md,\quad |e|\le 2id .
$$
This bounds the number of intersections by a constant depending only on the fixed test arc. Indeed $e\ne0$ since $M/m>1$, and for fixed $c,e$ the determinant equation fixes $b$ modulo $m|e|$, then determines $a$. Coincident lifts cannot occur. For $m>1$ the moved endpoints have denominator divisible in lowest terms by each prime of $m$ (the first coordinates are units there). For $m=1$ the determinants of the two pairs of primitive endpoint vectors have different absolute values, $i$ and $2xd$; one may take $d>3$ here by choosing the nonzero period on a still smaller fixed subgroup or, directly, choosing $d$ prime to $6$ as above and using oddness. Each pair of closed arcs contributes at most one additional crossing on closing inside a small disk at a common cusp. This proves the uniform upper bound.

For $(x,d)=(1,13)$ the inequality for $Mc$ forces $c=0$, hence $m=1$, and the only possible lifts are integer translates. Just the untranslated arc crosses for every $1\le i\le6$. With the ordered tangents of the winding arc and test arc and the complex orientation all six signs are negative: the first arc is travelling to the left and down at the crossing, the second to the left and up.

It remains to account for closure at zero on the compact surface. Use the cusp parameter $\exp(2\pi i z/M)$ after transporting the cusp to infinity by the inverse of
$$
            \begin{pmatrix}a&f\\ b&Mk\end{pmatrix},
               \qquad aMk-bf=1,
$$
for an endpoint $a/b$ with $(b,M)=1$. This matrix belongs to $\Gamma_0(M)\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The direction in turns is the resulting real coordinate of the other endpoint divided by $M$, modulo one. At $i/7$ in the direction of $0$ the real coordinate is $-Mk/7+1/(7i)$, with $k=(Mi)^{-1}\bmod 7$ running through $1,\ldots,6$. At zero it is $-7/i$. For the two endpoints $\pm1/13$ the coordinates are $-9M/13+1/26$ and $-4M/13-1/26$ respectively, since $M\equiv3\bmod13$.

Close each arc by a chord from its arrival direction to its departure direction. The test chord runs from $9/13-1/(26M)$ to $4/13+1/(26M)$, vertically upwards. The six winding chords run from near turn one to turns $1-k/7+1/(7iM)$. Precisely $k=3,4$ cross, both from right to left, giving two more negative signs. The other transforms do not meet this cusp. The chord replacement is legitimate because the removed parts lie in disks and each closed arc has the same absolute class after replacement. This gives (1). The odd functional on $Y^\circ$ is a unit on the selected primitive lines by the earlier path comparison, since at most one of the two choices of $C$ makes $F_E^-(1/13)+C F_E^-(x/d)$ zero. Exclude the finite prime divisors of its nonzero numerator and denominator. Integrality now proves (2).

## A uniform Hodge bound

For completeness, integration of a holomorphic differential of Petersson norm one along any fixed rational cusp arc has size $O(\sqrt{\log M})$ whenever the integral is taken at level $M\ge 2$. Decompose the arc into finitely many unimodular edges and transport each to the imaginary axis. For the upper end let $w\le M$ be the cusp width in this coordinate and write the differential as $\sum_{n\ge1} b_n e^{2\pi i nz/w}dz$. The strip $0\le\Re z<w$, $\Im z>1$ embeds modulo translations, because the group is conjugated by an integral unimodular matrix. Thus
$$
              \sum_{n\ge1}|b_n|^2\frac{w^2}{4\pi n}e^{-4\pi n/w}\le1 .
$$
By Cauchy-Schwarz the square of the integral from $2i$ to infinity is bounded by a constant times $\sum_{n\ge1}e^{-4\pi n/w}/n=O(\log(2w))$. Use inversion at the lower end. On the intervening compact interval the disk mean-value inequality gives an absolute bound, since a fixed compact enlargement has bounded overlap under the full modular group. This proves the claimed estimate. Real harmonic forms are real parts of holomorphic differentials with comparable norms. By duality, the Hodge norms of both cycles are $O(\sqrt{\log M})$, since the moving involutions are isometries and the original winding difference is a fixed sum of arcs. The intersection form is bounded by the product of these norms.

The fixed polynomial $P$ has uniformly bounded operator norm by the good Hecke bounds, and $\|R_t\|\ll\sqrt t$ by the same bounds. For $z>0$, spectral calculus therefore gives
$$
        |z I_t(z)-h_M|
              \le \|Y^\circ\|\,\|W\|\,\|R_t^2(R_t^2+z)^{-1}\|
              \ll t\log M/z .
$$
Choose $t\equiv1\bmod D^2$ as allowed by the one-prime theorem, retaining the exact valuations of the distinguished eigenvalues. Then $v_p((t-1)^2)\ge4a_p$ and the earlier scalar calculation proves (3). A nonzero rational of absolute value at most $C'/z$ has denominator at least $z/C'$.

Finally let $n$ be any squarefree product of primes outside $S$. Choose $0\le k<n$ with $(t-1)^2+D^4 k\equiv1\bmod n$, and take
$$
                      z=((t-1)^2+D^4k)/n .
$$
The same proof gives (3) with left error $O(n\log M/t)$ for $z I_t(z)$, unchanged study part and whole denominator $\gg t^2/n$ for $t\gg n\log M$ with sufficiently large constant. Every prime of $n$ is excluded from that denominator by invertibility of $nR_t^2+((t-1)^2+D^4k)$ there. Iterating with all previous external primes produces the exact pairwise gcd while maintaining the real lower bound. This does not by itself give any lower bound greater than one for the study part of those large denominators.

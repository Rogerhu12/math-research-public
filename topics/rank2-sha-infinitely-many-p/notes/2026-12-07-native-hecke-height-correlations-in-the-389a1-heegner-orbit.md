# Native Hecke height correlations in the 389a1 Heegner orbit

Let $Y=Y_\ell$ be the fixed conductor-$\ell$ Heegner point of [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md) over $H=K[\ell]$, $K=\mathbf Q(\sqrt{-7})$. Let $\langle A,B\rangle=(\widehat h(A+B)-\widehat h(A)-\widehat h(B))/2$. As $\ell\to\infty$ through good inert primes, put $H_\ell=\widehat h(Y_\ell)$. Then $H_\ell\asymp\log\ell$. This follows from the fixed finite maps $j,\varphi$ on $X_0(389)$, the standard height comparison on a curve, and the conductor formula for stable CM Faltings height: the correction to the maximal order for this prime conductor is $(1/2-1/(\ell+1))\log\ell$. The comparison between $h(j)$ and $12h_F$ costs $O(\log(2+h(j)))$ on integral singular moduli. All these points have potentially good reduction. One may equally use the CM-height estimate in [R150](../results/R150-sixteen-fields-and-complete-class-st-jets.md). [Barquero-Sanchez et al., *Faltings heights of CM elliptic curves and special Gamma values*](https://doi.org/10.1007/s40993-017-0077-7)

At any fixed good rational prime $r$ split in $K$, choose one of its prime ideals. It induces a class $g_r$ in $\operatorname{Gal}(H/K)$ for each $\ell\ne r$. For any finitely many distinct such $r$ and fixed integers $k_r$, one has
$$
 \frac{\langle Y,(\prod_r g_r^{k_r})Y\rangle}{H_\ell}
  =\prod_r c_r(|k_r|)+O_{\{r,k_r\}}(H_\ell^{-1/2}),\qquad
 c_r(0)=1,\quad c_r(1)=\frac{a_r}{r+1},\quad
 c_r(k)=\frac{a_{r^k}-a_{r^{k-2}}}{r^{k-1}(r+1)}\ (k\ge2).
\tag{1}
$$
This evaluates the actual marked correlation; the measured points on the left are individual translates and are not independently averaged over all $r$-neighbors.

Indeed set $d=\prod r^{|k_r|}$. Complex multiplication provides a point $z_\ell$ on the single fixed $X_0(389d)$ with components the original $389$-structure and the horizontal cyclic $d$-isogeny given by the chosen ideals or their conjugates according to the signs. The split ideal of one orientation raised to a power has cyclic quotient, and the different prime factors are coprime. Thus for the two $d$-degeneracies and $F_i=\varphi\pi_i$, one has $F_1(z_\ell)=Y$, $F_2(z_\ell)=(\prod_r g_r^{k_r})Y$ up to simultaneous inversion of the ideal-action convention, which does not affect the calculation. Write $D_\varphi=\deg\varphi$, $I_d=\prod_{r^k\parallel d}r^{k-1}(r+1)$. The maps $F_i$ have degree $I_dD_\varphi$. Their degree pairing gives
$$
      \deg(F_1+F_2)=2D_\varphi\big(I_d+B_d\big),\qquad
      B_d=I_d\prod_r c_r(|k_r|).
\tag{2}
$$
For example this follows by pushing and pulling invariant differentials and integrating their Petersson norm. The cross term is the action on the $\varphi$-line of the correspondence summing cyclic subgroups of order $d$. For $r^k$ the usual weight-two operator $T_{r^k}$ sums all subgroups of order $r^k$. The noncyclic ones are exactly those containing $E[r]$, and dividing out by this scalar correspondence gives all subgroups of order $r^{k-2}$ with the usual same weight-two normalization (the scalar acts trivially under weight-two slash). Hence the cyclic eigenvalue is $a_{r^k}-a_{r^{k-2}}$ when $k\ge2$. At $r$ it is $a_r$, and coprime degrees multiply. This proves (2).

On the fixed curve $X_0(389d)$ the height of a degree-zero divisor is $O_d(1+\sqrt{h_A})$ for any fixed ample height $h_A$. In fact a degree-zero class is represented by pairing the Abel–Jacobi image with a fixed Jacobian point; Cauchy–Schwarz for the canonical height gives that estimate up to $O(1)$. Apply it to the difference of the pullbacks of the symmetric degree-one target bundle under $F_1+F_2$ and an appropriate rational multiple of $F_1^*$ of that bundle. Taking $h_A=\widehat h(F_1(z_\ell))+O_d(1)$, allowable by finiteness of $F_1$, gives
$$
 \widehat h((F_1+F_2)(z_\ell))=
 \frac{\deg(F_1+F_2)}{\deg F_1}H_\ell+O_d(1+\sqrt{H_\ell}).
$$
Finally $\widehat h(F_2(z_\ell))=H_\ell$ by Galois conjugacy. This proves (1). At the ramified prime $7$ the same argument applies once, since the distinguished $7$-ideal is cyclic, with $h=g_7$ the order-two involution. Here $a_7=-5$ and $I_7=8$. In particular
$$
 \widehat h((1+h)Y_\ell)=\tfrac34 H_\ell+O(\sqrt{H_\ell}).
\tag{3}
$$
The point on the left is exactly the one preserving the original second quotient in the [ramified-seven note](2026-12-07-the-fixed-ramified-seven-trace-and-the-original-second-heegner-quotient.md).

## The resulting continuous spectral measure

Let $h_\chi=\|e_\chi Y\|^2$ for the Hermitian extension of the Néron–Tate metric on the complexified point lattice. It is nonnegative, $\sum_\chi h_\chi=H_\ell$, and the weighted moments of the tuples $(\chi(g_r))_r$ are precisely (1). The normalized weighted measures therefore converge weakly, by trigonometric polynomial approximation on the compact torus, to the product of probability measures having Haar densities
$$
        w_r(z)=\frac{r-1}{r+1}\,
                  \frac{(r+1)^2-a_r^2}{|r-a_rz+z^2|^2}
                   \qquad(|z|=1).
\tag{4}
$$
To verify (4), use $c_r(k+1)=(a_r/r)c_r(k)-r^{-1}c_r(k-1)$ for $k\ge1$, including the initial $k=1$. The coefficients are absolutely summable by the good-prime Euler roots of modulus $\sqrt r$. Their one-sided generating series is
$$
 C(z)=\frac{1-a_r z/[r(r+1)]}{1-a_r z/r+z^2/r}.
$$
Simplification of $C(z)+C(\bar z)-1$ gives (4). The denominator never vanishes on the unit circle. This also gives vanishing in the limit of the largest single relative character weight. For $r=2$, which splits in $K$, $a_2=-2$ and $w_2(1)=1/15$; the limiting density near the trivial angular value is positive.

The height bound can be applied to the original degree-$p$ trace. Take the simultaneous large-factor inputs of the [CM Taylor note](2026-12-07-cofinite-cm-taylor-nonvanishing-and-the-varying-divisors-of-the-389a1-orbit.md), with $\ell+1=mp$, $p\to\infty$ and $p\nmid m$. The class $g_2$ generates the quotient of order $p$ after excluding the same small-divisor primes from the linearization sieve: otherwise its order would divide $m$, forcing $(\bar\alpha_0/\alpha_0)^m=1\bmod\ell$ for the norm-two generator $\alpha_0=(1+\sqrt{-7})/2$. Use $\tau=g_2$ in that quotient, $Q=\operatorname{Tr}_{C_m}Y$, and $D_i=\sum_{j=0}^{p-1}\binom ji\tau^j$. The nontrivial characters of the quotient have weights $m^2 h_\chi$ in $Q$, and its trivial component vanishes by the norm relation. Define
$$
        Z_1=D_1Q/p,\qquad
        Z_2=(D_2-(p-1)D_1/2)Q/p
$$
in the rational point lattice with its canonical quadratic form; no integral division is assumed. On a nontrivial character with $z=\chi(g_2)$ the multipliers relative to $Q$ are $1/(z-1)$ and $-z/(z-1)^2$, respectively, by the original group-ring identities. Consequently
$$
          \widehat h(Z_j)=o(p^{2j}m^2 H_\ell), \qquad j=1,2.
\tag{5}
$$
Indeed for a fixed small arc $|z-1|<\delta$ the total relevant $h_\chi/H_\ell$ is bounded by the full angular mass there, with limsup $O(\delta)$ from (4). For any nontrivial $p$th root, $|z-1|^{-2j}=O_j(p^{2j})$. The complementary arc contributes at most $\delta^{-2j}$ after division by $m^2H_\ell$. Divide by $p^{2j}$, take the limsup and then $\delta\downarrow0$. Equations (3)–(5) give actual horizontal Hecke correlations and attenuation of the worst inverse-difference norm. Their error and resolution do not bound these rational heights below the positive minimum for nontorsion integral points in $E(K^{\rm ab})$, and they do not decide the integral second derivative.

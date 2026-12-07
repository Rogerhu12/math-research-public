# The two-division sign on the directed three-division curve of an original rational cube

Let $J=t^3$ be the rational $j$-invariant of a non-CM elliptic curve over $\mathbf Q$ and let $p>37$ be an exceptional prime. Write $\varepsilon=\chi_K$ for the original Cartan sign, $D_K=|\mathrm{disc}(K)|$, $T=t-12$ and $B=t^2+12t+144$. The non-CM assumption excludes $T=0$. For $i=0,1$ form the actual quadratic character
$$
             \omega_i=\chi_T\varepsilon^i,\qquad
 S_i=\mathrm{cond}(\omega_i)/p^{\mathbf1_{p\mid\mathrm{cond}(\omega_i)}}.
$$
The trivial character has conductor one. For each $i$ any one of these conditions suffices:
$$
 \begin{split}
 &3\nmid S_i,\\
 &T>0\ \text{and }2\nmid S_i,\\
 &T<0\ \text{and }2\mid S_i .
 \end{split}                                                        \tag{1}
$$
For sufficiently large $p$, an absolute constant $c>0$ then gives
$$
 S_i\le c p^2/\log^4(2p)\Longrightarrow J\in\mathbf Z,\qquad
             S_iD_K^{3/2}\gg p^2/\log^{20}(2p).                     \tag{2}
$$
In particular, on any fixed square class $t-12\in d\mathbf Q^{\times2}$ with $3$ unramified in $\mathbf Q(\sqrt d)$, integrality holds for large $p$ and $D_K\gg_d p^{4/3}/\log^{40/3}(2p)$. The same holds for fixed $d$ satisfying one of the last two conditions of (1) with $i=0$. The first case includes $d=1$, where the tested Mordell–Weil character is $\chi_{-3}$ on one fixed original source. The constants asserting a bound for $p$ require additional control of $D_K$. R2009 already bounds $p$ for any fixed $K$ of class number greater than one. The quadratic character $\chi_T$ can differ from both original rows $\operatorname{sgn}(E[2])$ and $\operatorname{sgn}(E[2])\varepsilon$ of R1947. [Original two-division sign rows](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md). [Moving Hecke matrix on those rows](2026-12-07-a-hecke-moment-matrix-for-every-positive-original-sign-row.md). [The two ramified level-three rows](2026-12-07-petersson-on-the-two-ramified-three-signs-of-an-original-rational-cube.md).

## The point and the quadratic character

Let $k=\mathbf Q(\sqrt{J-1728})$ and $L=\mathbf Q(\sqrt{-3B})$. The character of $k$ is the sign $\delta$ of the original action on $E[2]$. The original projective image at three when $J$ is a rational cube is dihedral and $L$ is its Cartan sign. On the normalization of
$$
 \big(X(2)/A_3\big)\times_j X_{\mathrm{ns}}(3)\times_j X_{\mathrm{ns}}(p)
$$
take the original point with its indicated orientations. It is rational over $H=kLK$, elementary abelian of degree at most eight. The three deck involutions $w_2,w_3,w_p$ are defined over $\mathbf Q$. The action on the chosen point is by $\delta,\chi_L,\varepsilon$, respectively. Take the character component of $(1-w_2)(1-w_3)(1+(-1)^i w_p)$ on the original point's degree-zero cuspidal difference, or multiply the point by the degree of a rational cusp divisor before subtracting it. For the Mordell–Weil group tensored with $\mathbf Q$ it is the quadratic character $\vartheta_i=\delta\chi_L\varepsilon^i$. The same calculation applies if two orientation fields coincide, since it computes the product for each element of the actual Galois group. We use
$$
   \delta\chi_L\chi_{-3}
   =\chi_{(J-1728)(-3B)(-3)}
   =\chi_{(t-12)B^2}=\chi_T .                                      \tag{3}
$$
This equality uses the same original $t$ at all three levels.

At two take the finite sign representation of $\mathrm{GL}_2(\mathbf F_2)$, the depth-zero supercuspidal type of conductor exponent two. At $p$ take $V_\mu=\operatorname{Ind}(\mu,\mu^{-1})$ with $\mu(-1)=(-1)^i$, $\mu^2\ne1$, and its genuine nonsplit-Cartan vector. At three the desired line belongs to the finite representation $\mathrm{St}_3\otimes(\eta_3\circ\det)$, $\eta_3=(\,\cdot\,/3)$. The function $\eta_3(Nz)$ on the four lines of $\mathbf F_9$ has two values $1$ and two $-1$. The determinant twist makes it invariant under the nonsplit Cartan. The normalizer involution switches its sign. Terms at two and $p$ have the indicated deck signs too. The physical form can be written
$$
 g=(h\otimes\bar\mu)\otimes\chi_{-3},\qquad
 L(g\vartheta_i,1)=L((h\otimes\bar\mu)\omega_i,1).
$$
The extra fixed twist does not alter the finite sign at two or the principal type at $p$. Underlying systems $h$ come from level $4p$ or from the true Steinberg part at three of level $12p$, always with nebentype $\beta=\mu^2$. Both possibilities contain the displayed physical line at three, as checked below. [Arithmetic three-sign and cusp](2026-12-07-the-directed-three-division-torus-for-cubes-with-ramified-three-sign.md).

## When the level-$4p$ mother has positive sign

Put $a=\mathbf1_{p\mid\mathrm{cond}(\omega_i)}$, $\nu=\mu\eta_p^a$ and $\omega_0=\omega_i\eta_p^a$, where $\eta_p=(\,\cdot\,/p)$. The conductor of $\omega_0$ is $S_i$. The self-dual system to be tested is $(h\otimes\bar\nu)\omega_0$. For a level-$4p$ mother with the prescribed type at two, the local calculation of R1923 gives sign $+$ precisely when the second or third condition of (1) holds. In detail the odd-conductor table requires $\omega_i(-1)=\mu(-1)$, the even-conductor table requires $\omega_i(-1)=-\mu(-1)$, and $\omega_i(-1)=\operatorname{sgn}(T)(-1)^i$. This computation allows $p$ in the original conductor, and $3$ can divide $S_i$ in this paragraph. In the positive case the moving-index moment on $4p$ applies to this actual character $\omega_i$ without changing its proof. Its only uses of the character are the sign, its conductor, and primitivity after removal of $p$. Its leading constant is $8\pi/3$ in the full-level Petersson area normalization.

The unramified component at three of $h\otimes\bar\mu$ has finite-level-three module $1\oplus\mathrm{St}$. The determinant twist by $\chi_{-3}$ produces exactly the required $\mathrm{St}\otimes(\eta_3\circ\det)$ subspace. To compare its integral cusp coefficient, start with the scaled unramified form $f(\tau/3)$ on principal level three and project to a nontrivial frequency of the translation by one. Its appropriate first Fourier coefficient is the normalized $a_1(f)=1$, up to the fixed differential scale at three. This projection removes the trivial summand. On the four lines $\infty,0,1,2$ the target vector can be written $(1,1,-1,-1)$; both nontrivial frequencies on the three-cycle give $2$ times a third root of unity, up to sign. The two coordinate functionals on a fixed nontrivial frequency are proportional by this finite calculation, since that frequency in the finite Steinberg representation has dimension one. Transporting the ordered cusp permutes the four lines and leaves both nontrivial coefficients of this form. All frequency projectors and changes of fixed level-three marks have integral denominators supported at $2,3$. The construction does not divide by a difference of Satake parameters. In particular $a_3(f)=0$ causes no loss. The term on the remaining multiplicative neighbor at a Tate cusp starts at exponent $9$ on the principal-three parameter; it does not affect the first coefficient. The argument uses the directed-three curve: its involution acts by $-1$ on the displayed vector.

## When the level-$4p$ mother has negative sign

The first condition of (1) is now assumed, so $\omega_0$ is unramified at three. Work on level $12p$ with the same $\beta$ and the same finite sign at two. Include the full old subspace from $4p$ initially. The trivial-center system $h\otimes\bar\nu$ has a normalized involution $W_3$. On the $3$-new part it is a Steinberg representation twisted by an unramified $\lambda$, and $s=W_3=-\lambda(3)$. Inserting level three changes the global sign, relative to the level-$4p$ computation, by $s\omega_0(3)$. Its other local constants are fixed by the prescribed two and $p$ types and by $\omega_0$. Choose $s=-\omega_0(3)$. This sign gives a positive functional equation on the chosen half of the full space after twisting, with AFE scale $\sqrt3$ times the scale at $4p$. The AFE keeps all powers of three. The two degeneracy images of any $4p$ mother have identically zero central Mellin value after this twist, because the old form has negative sign and twisting is unramified at three. Every supporting eigensystem of this projected functional thus has true Steinberg type at three. The twist by $\chi_{-3}$ gives the physical type and its nonzero cusp coefficients as above.

For completeness let $K_N^{(1)}$ and $K_N^{(W)}$ denote the ordinary and exact-divisor-three Petersson kernels with nebentype $\beta$, in the full-area normalization. On the odd endpoints $m,n$ the joint projector is obtained by applying the normalized Fricke half to the two-sign kernel
$$
                 K_{12p}^{(1)}-\tfrac23 K_{6p}^{(1)} .
$$
Indeed the two projections at two are the mod-two transposition projectors of R1921, in a tower with fixed level away from two. The action at three commutes with them. The embedding, trace and degeneracy maps at two intertwine the same adelic normalizer at three. On replacing adelic representatives by classical matrices the corresponding cross terms acquire at most fixed phases: their choice can depend on which of the two raw levels is used. Thus the joint kernel has identity part one half of the displayed difference and cross part a bounded combination of $K_{12p}^{(W)}$ and $K_{6p}^{(W)}$. Neither cross term has a Petersson diagonal. For either value of $N$, its moduli satisfy $(c,3)=1$, $N/3\mid c$; the second Kloosterman argument is multiplied by $\bar3\bmod c$. The proof by the lower-right entry of the double-coset representative, and the $p$-adic two-Gauss completion, are exactly those in the two-row Petersson lemma. If even coefficients are removed, the fixed factors $2$ and $\bar3$ do not change the estimates or the bound on the exceptional zero frequency. The characteristic length is comparable to $pS_i$. [Two-sign projectors of R1921](../results/R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md). [The cross-cusp and old Mellin calculation](2026-12-07-petersson-on-the-two-ramified-three-signs-of-an-original-rational-cube.md). [Le Fourn, Proposition 12](https://arxiv.org/pdf/1506.08723).

In both sign cases, for $m=1,rs,r^2$ prime to $6pS_i$ and $m\le p^2$, the resulting moment on the supporting mothers has diagonal term
$$
 C\,\bar\nu(m)\omega_0(m)e^{-2\pi m/x}/\sqrt m
$$
and error $O(\sqrt{m S_i}\log^2(2p)/p)$. Here $x\asymp pS_i$, with $C=8\pi/3$ in the positive-old case and $4\pi/3$ in the negative-old case. Exact-order prime-to-six degeneracies are unnecessary; for the finite-cusp existence argument any bounded set of the small characters $\mu$ can be omitted. On the positive-old case only the original old mothers are counted. On the negative-old case the true new mothers supply the whole functional.

## Denominators, heights and scope

At an original pole $q$ one has $q>p+1$ and $3p\mid v_q(\mathrm{den}\,J)$. The field $H$ is multiquadratic; at this odd $q$ it has ramification index at most two. The parameter on the full oriented source can be taken with valuation $v_q(\mathrm{den}\,J)/(6p)\ge1/2$, after an unramified extension and at most a quadratic ramifier. The three fixed physical factors contribute the nontrivial two-frequency, a three-coefficient $\pm2\zeta_3^j$, and the usual bare $p$-Mellin sum. The middle factor has just been checked for the old and new cases. The full two-level sign is the genuine nontrivial character of the two-element unipotent group. Both low factors are units at $q$. Each supporting system on the indicated quadratic component has zero rational rank by Kato and algebraicity of the conjugate central values. Its physical differential annihilates the projected torsion in cuspidal differences. The formal integration on this depth-$1/2$ disk reads exactly the first coefficient: for $n\ge2$, $n/2-v_q(n)>1/2$ at $q>p+1$. Alternatively the formal kernel over the indicated field is torsion-free. For $S_i\le c p^2/\log^4(2p)$, the moment at $m=1$ produces a support at every allowed $\mu$. On the same $q$-cusp $\gg p^{1/3}$ bare Mellin coefficients of the specified parity are nonzero modulo $q$. This contradicts their simultaneous vanishing. [Support bound on one parity](2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

Suppose now that $S_iD_K^{3/2}\le c' p^2/\log^{20}(2p)$ with $c'$ sufficiently small. Integrality was just proved. Take $R=\sqrt{D_K}\log^5(2p)$ and the type of exact order $p-1$ when $i=1$, or $(p-1)/2$ when $i=0$. The Hecke matrix on the primes in $(R/2,R)$ avoids $6pS_i$. Its squared Hilbert–Schmidt error from $M_1 I$ is $O(k^2/R^2+k^2 R^2 S_i\log^4(2p)/p^2)=o(k)$, where $k\asymp R/\log R$. At least $k/2$ actual systems of this same type support the quadratic rank-zero projection. At the archimedean cusp the two and three factors are fixed nonzero units up to bounded absolute constants. The bare $p$ factor has the same nonzero conic mean square on the full exact-order orbit as for the two individual sources. The number of systems per type is $O(p)$ at either of the fixed-away-from-$p$ mother levels. Projection by the short rational Hecke correspondence and the cusp-period estimate of R2062, on this same level-$6p$ graph, therefore give
$$
                   1+h(J)\ll p^2\log^2(2p)/R .
$$
Here the two additional Linnik primes may be taken $1\bmod 6p$ in different classes modulo an auxiliary prime; their sizes are polynomial in $p$. A Frobenius sixth power fixes the cusp field and $H$ on torsion when the chosen primes are away from the ramification of $H$. More directly their squares fix the root-of-unity cusp fields for these primes and all three signs; in case a prime ramifies in $H$ its unramified Frobenius lift still squares to the identity on the abelian exponent-two field. The two Eichler–Shimura polynomials kill the whole torsion contribution, one prime treating the other's primary part; their logarithmic norm is $O(\log p)$. Applying R2065(2) on the same integral original point gives $1+h(J)\gg p^2/(\sqrt{D_K}\log^2(2D_K))$, a contradiction. The discriminant range of this lower bound holds because the assumed product bound gives $D_K\le p^{4/3}$. [Original source, smallest period and Hecke estimate](../results/R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). [Two good Hecke operators](2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md). [Original lower bound](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).

For example $v_3(T)=2$ gives $v_3(B)=3$, since $B=(T+18)^2+108=27(4+3(2+T/9)^2)$. Here $\delta$ ramifies at three, $L$ does not, and $\chi_T$ is unramified at three, so the first condition of (1) applies with $i=0$ even when $K$ is unramified at three. If $v_3(T)\ge3$ is odd and $K$ is unramified then the same formula makes both $B$ and $T$ have odd valuation at three. Such a point requires the appropriate dyadic sign condition in (1) for this argument. Arbitrarily large squarefree conductors in $T$ or $K$ remain outside the uniform exclusion obtained from (2).

# A Gaussian carry formula with one denominator for the complete first joint quaternionic coefficient in a dyadic prime interval

**Status. Proven intermediate result. Both original finiteness goals remain open.**

Let $K=\mathbf Q(i)$ and $E':y^2=x^3+30003x$. Use the ordinary split study ray, the same two marked toric characters and the same spherical vector as in [the joint toric moment](https://github.com/Rogerhu12/math-research-public/commit/5352d1fca01ceecda133b0f66eab7ba47ded61b1). Take $p$ sufficiently large. Thus $p=\pi\bar\pi$ with $\pi$ the primary generator at the chosen embedding. Write $\mathfrak p=(\pi)$, $h=p-1$, and normalize $v_{\mathfrak p}(p)=1$. The integer $S_2(p)$ includes every ratio unit modulo $p^2$, both old genus signs and the centering by half the principal-unit coordinate of $-3$. If $p\nmid S_2(p)$, the usual $p$-primary groups of both original curves $E_{137}$ and $E_{219}$ are finite.

We give a different characteristic-zero lift of the entire residue expression in [the fixed-tame-level harmonic theta formula](https://github.com/Rogerhu12/math-research-public/commit/494a899e2b1c3b00b781c9e4aa1c7ecbde127341), below called R168. For $P<p<2P$ there is a **single rational integer** $D_P$, prime to every sufficiently large prime in that interval, with $\log D_P=O_X(P)$. Our explicitly specified lifts $T_\pi$ all lie in one fixed number field $K_0$. The elements $D_PT_\pi$ are algebraic integers and satisfy
$
 \max_{\sigma:K_0\hookrightarrow\mathbf C}
       \log^+|\sigma(D_PT_\pi)|=O_X(P),\qquad
 T_\pi\equiv \bar\pi^2\,{96d_\phi\kappa^2\over a_p(E')}\,S_2(p)
                 \pmod{\mathfrak P},                         \tag{1}
$
at the chosen good prime $\mathfrak P$ over $\mathfrak p$. Here $X$ is the one fixed full-two cover of the tame modular curve in R168, $\phi:X\to E'$ is its actual modular map, $d_\phi$ its degree, and $\kappa\,dx/(2y)$ its normalized differential. Heights, denominators and norms in what follows are ordinary number-field quantities. The special fibre comparison is only at the specified study embedding. A vanishing at both conjugate places is not presumed.

## The Gaussian lift

Use the half-open fundamental square $\mathcal F=[-1/2,1/2)+i[-1/2,1/2)$. For $x\in\mathbf Z[i]$ write $[x]_\pi$ for the representative of $x\bmod\pi$ in $\pi\mathcal F$. Its nonzero representatives form a set $R_\pi$ of cardinality $p-1$. They satisfy $0<N(s)\le\lfloor p/2\rfloor$. In fact a rational half-edge equality cannot occur here because the real and imaginary coordinates of $x/\pi=x\bar\pi/p$ have odd denominator.

For $A\in\mathbf Z[i]$ with $\pi\nmid A$ set
$
 s_r=[Ar]_\pi,\qquad c_r={Ar-s_r\over\pi},\qquad
 L_\pi(A)=\sum_{r\in R_\pi}{c_r\over s_r}.
                                                               \tag{2}
$
Multiplication by $A$ permutes $R_\pi$ modulo $\pi$. Consequently we have the exact identity in $K$
$
 A^{p-1}=\prod_{r\in R_\pi}\left(1+\pi{c_r\over s_r}\right).
$
All the denominators are units at $\mathfrak p$. Expansion to first order and $p=\pi\bar\pi$ give
$
 {A^{p-1}-1\over p}\equiv {L_\pi(A)\over\bar\pi}
         \pmod{\mathfrak p}.                                  \tag{3}
$
This is the Gaussian square-lattice version of the finite product proof used for classical Fermat-quotient sum formulas. For the rational antecedent see [Lerch, Math. Ann. 60 (1905), 471–490](https://dml.cz/handle/10338.dmlcz/501571). Equation (3) and its particular denominator below follow directly from the displayed product.

The **same** integer $J_P=\operatorname{lcm}(1,\ldots,\lfloor P\rfloor)$ clears $L_\pi(A)$ for every $A$ and every $P<p<2P$. Indeed $1/s=\bar s/N(s)$ and $N(s)\le\lfloor p/2\rfloor\le\lfloor P\rfloor$. No such denominator is divisible by a prime in the interval. The elementary Chebyshev estimate gives $\log J_P=O(P)$. Also
$
 |c_r|\le (|A|+1)/\sqrt2,\qquad
 \sum_{s\in R_\pi}|s|^{-1}\le C\sqrt p,\qquad
 |L_\pi(A)|\le C(|A|+1)\sqrt p.                              \tag{4}
$
For the second inequality, group nonzero Gaussian integers in the disk of radius $\sqrt{p/2}$ into successive unit-width annuli. An annulus of radius $k$ contains $O(k+1)$ points by the unit-square covering. The estimates hold at the other complex embedding as well, by conjugating the entire sum and taking absolute values.

## All cusp occurrences in the actual residue

In the notation of R168 put $n=(p-1)/2$. On the fixed modular curve use $G_n$ of its (13), $\xi$ its specified characteristic-zero representative of $\phi^*[\nu]$, and $P_\infty(\xi)$ the fixed polar primitive at the single designated cusp. R168(14) evaluates $\frac{96d_\phi\kappa^2}{a_p(E')}S_2(p)$ by
$
 \sum_{c\ {\rm cusp}}\operatorname{res}_{c}(G_n\omega_2)
 -\operatorname{res}_\infty\!\big(P_\infty(\xi)
                   (\mathcal C\omega_1+\omega_2)\big).         \tag{5}
$
In the first term the second column occurs at every cusp. The last term samples the second column at fixed indices and the first at $p$ times fixed indices, with precisely the Tate widths and the Cartier normalization in R168. At this designated cusp the coefficients selected by Cartier are in $\mathbf F_p$. No assertion that every transformed cusp coefficient is in $\mathbf F_p$ is needed. All the lattice norms required in (5) are $O_X(p)$; this includes the first-column indices in the last term.

At each cusp use the fixed-number-field old finite Fourier matrices, old lattice translates and harmonics specified in R168. Retain the first-column old function $w$, the second-column old function $w^\pi(\gamma)=w(\gamma\pi)$, all their transformed coefficients, and the width in the Kodaira–Spencer differential. The set of possible $w^\pi$ is fixed and finite. Each individual pair $(U,V)$ of transformed Gaussian coordinates has a common positive integer denominator $d_0$ independent of $p$, the cusp and the column. We take $p\nmid d_0$. Keep precisely those pairs with $\pi\nmid (d_0U)(d_0V)$. At a retained pair put
$
 C_\pi(U,V)=2L_\pi(d_0U)-2L_\pi(d_0V)-L_\pi(3),\qquad
 B_\pi(U,V)=C_\pi(U,V)^2.                                    \tag{6}
$
Assign $B_\pi=0$ at all other pairs. In the residue lift, replace the original divided harmonic weight by $B_\pi$ at each occurrence, leaving all old scalar weights outside it. Use the exact characteristic-zero jets of $G_n,P_\infty(\xi)$, and in the last first-column term use the same operation of taking the $p$-multiple exponent in the designated cusp expansion. This finite prescription is $T_\pi$.

For a unit $a$ write $q_p(a)=(a^h-1)/p$ in $K_{\mathfrak p}$. Modulo $\mathfrak p$ this value is additive under multiplication. Hence the two $q_p(d_0)$ terms cancel and (3) identifies $C_\pi/\bar\pi$ with $2q_p(U)-2q_p(V)-q_p(3)$. On a pair of units the weighted residue in R168 is precisely the square of this last expression: with $I=U^h$, $J=V^h$, one has
$
 {(I^2-3^hJ^2)\over p}\equiv 2q_p(U)-2q_p(V)-q_p(3),\qquad IJ\equiv1
       \pmod{\mathfrak p}.
$
On a nonunit pair the original harmonic $(UV)^h (U^{2h}-3^h V^{2h})^2/p^2$ vanishes modulo $\mathfrak p$. Thus (6) differs from the whole original reduced weight by the single common scalar $\bar\pi^2$. Its reduction belongs to $\mathbf F_p$, so this factor is unchanged even in the chosen Cartier coefficient extraction. This proves the congruence in (1). In particular neither axis is dropped by an inferred toric mass cancellation. The two full columns, the old characters and the two different roles of the cusp at infinity are retained.

## Joint finite-place and archimedean cost

Fix once the number field of the indicated geometric cusps, the integral Weil transformations, the modular map and $\xi$, enlarging it by $K$. The constant $d_0$ absorbs all old Gaussian lattice denominators. In the norm range of (5), $|U|+|V|\le C_X\sqrt p$ at both embeddings of $K$. Thus (4) bounds the archimedean size of every $B_\pi$ by $O_X(p^2)$, with common denominator $J_P^2$. The correction $3^{p-1}-1$ in the power lift is now read by the very same sum at the fixed unit $3$; its size at infinity has no additional exponential cost. The replacement computes the same reduced weight after the local division by $p^2$. It does not claim that the unreduced characteristic-zero polynomial divided by $p^2$ equals (6).

For precision on the remaining denominators use R168(12)–(14). The logarithms of all archimedean sizes and of a common denominator for the required selector jets are $O_X(p)$. More precisely its polynomial part uses a fixed power of $6\cdot 2^n\operatorname{lcm}(1,\ldots,n)$. The expansions of the finitely many fixed rational functions $x,\xi/dx$ and its first two $x$-derivatives contribute a divisor of $D^{O_X(p)}$ for a fixed positive integer $D$. The bound holds simultaneously at all cusps and embeddings, by the fixed Puiseux branches, common fixed-width Tate parameters, geometric coefficient bounds and convolution of at most $O_X(p)$ fixed factors established there. The fixed polar primitive and all width constants may be included in $D$. In the theta expansions, Poisson summation on the fixed old discriminant module gives the old finite Fourier matrices independently of $p$, and the harmonic Fourier phases on the two columns have $i^{-6h}=1$. In a convention with a fixed algebraic change of scale, powers of old units and old-denominator factors to exponent $O_X(p)$ still have a common divisor of $D^{O_X(p)}$ and size $\exp(O_X(p))$. Formula (6) is used on the Gaussian coordinates after the fixed dual quadratic-form identification in R168.

Choose fixed integers $D,c,d>0$, increasing the preceding $D$ and constants as needed. One may take
$
 D_P=D^{\lceil cP\rceil} J_P^{\,d}.
$
The two extra powers of $J_P$ from (6) are included in $d$. Since $n<P$, $P<p<2P$, and all primes dividing $D$ are fixed, this integer is a unit at all study primes in the interval as soon as $P$ is large. In the $O_X(p)$ Fourier window there are only polynomially many lattice points, coefficient multiplications, cusps and residue terms. At all archimedean embeddings the factors from (6) have polynomial size and the rest cost at most $\exp(O_X(P))$. This proves the integral and height assertions in (1). The constants depend on the actual fixed old setting, not on the number of study primes in the interval.

This construction replaces the earlier $h\log p$ harmonic contribution in this specific common-cusp lift by $O_X(\log p)$ per harmonic value at infinity and $O(P)$ in one common clearing denominator. It keeps the $O_X(P)$ selector cost. Individually the original integer $S_2(p)$ of course already had a simple polynomial size bound from its uncompressed spherical sum. The improvement concerns the full low-window characteristic-zero residue representation and its common denominator. If the usual-primary nonvanishing test fails throughout the interval, (1) gives $\mathfrak P\mid D_PT_\pi$ for each bad $p$. These are congruences on differently indexed entries. We do not have a single nonzero characteristic-zero minor with all the corresponding divisibilities, or a nonvanishing conclusion as $p$ varies.

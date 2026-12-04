# R29 — The undepleted central Robert grid and the true point coordinate

**Status: proved, intermediate result.** This retains the original two marked rows; it does not prove a nonzero low augmentation coefficient or the problem's infinitely-many-primes assertion.

Fix one R17 row and ratio field, with cyclic $p$-primary group $P$ of order $n=p^a$. Keep the R14 Fourier convention and the original marked curves. Write $b=1,d=137$ or $b=3,d=219$, $l=d/b$, $D=5d$, $K=\mathbf Q(i)$. The actual points after the full kernel trace and R5 transport satisfy $Y_F=JY_G$ in $E_D(A_Q)\otimes\mathbf Q$, with $J\in K[P]$ integral at both study embeddings. Denote group inversion by $\#$. For $a=d,b$, let

$$
 C_{a,Q}=\sum_{u\in\mathbf F_Q^\times}[u]^{-1}\sum_{v\in\mathbf F_Q^\times} b_{a,0}([uv]T_1+[v]T_2).
$$

Here $[u]$ is the image in $P$; $b_{a,0}$ is the actual fully smoothed and oddified Robert logarithmic derivative at the square in the R14 differential frame. This uses the full $Q-1$ sums, including the diagonal trace, without a study-prime unit-mass projection. Let $[h]$ be R14's relative old-conductor translation. Write $c_d$ for the calibration in R67 common-800 (2) and $C_0$ for the common normalization of #17 R5 (7). In the original R14 charts the weight-zero scalar is $c=(C_0 l c_d^2)^{-1}$. The two R5 scales are $\beta_F=\sqrt D/5^{1/4}$ and $\beta_G=\sqrt D/(5bd)^{1/4}$, both positive real. Then

$$
 (J^\#)^2 C_{b,Q}=c(\beta_G/\beta_F)^2[h]C_{d,Q}\quad\text{in }\overline{\mathbf Q}[P]. \tag{1}
$$

The scalar is fixed independently of the auxiliary and study primes. The square in the original study completion for its depleted mass is proved in #55 R37; (1) removes its two local operators.

## An ordinary check prime

Choose a positive integer $N$, prime to the sufficiently large original study prime $p$, that carries all the fixed old levels and the necessary dyadic precision. Let $H/\mathbf Q$ be the finite Galois closure of the compositum of $K$, the fixed fields of the parametrizations, charts, differential scalings and old marks, $\mathbf Q(\sqrt d,\sqrt b)$, the real fourth roots of $5$ and $5bd$, and the full $NQ$-division fields of the fixed Gaussian curves. It contains the actual marked $Q$-quotient values: quotient the fixed CM source by the indicated $Q$-kernel, transport all its prime-to-$Q$ marks, and evaluate the fixed maps. The fixed fields exclude finitely many study primes. At every remaining good $p$, their additional $NQ$-torsion is finite étale since $p\nmid NQ$. Hence the compositum and its Galois closure are unramified at every place over $p$. Since $\mathbf Q(\mu_n)$ is totally ramified at $p$, its intersection with $H$ is $\mathbf Q$. By Chebotarev choose a good rational prime $t$ splitting completely in $H$ and acting by a primitive residue class on $\mu_n$. This check prime is chosen separately for each fixed $p,Q,P$.

Then $t$ is ordinary for the Gaussian curves, the Frobenius $\pi_t$ acts trivially on the full $E_1[NQ]$, and $\pi_t\equiv\bar\pi_t\equiv1\bmod NQ$. Both $\chi_d(t)$ and $\chi_b(t)$ are one. The fourth-root splitting identifies both $A_5,A_{5bd}$ with $E_1$ over $\mathbf F_t$, giving the same $a_t$. Finally every nontrivial character value of the $E_D$ reference-log resolvent is nonzero. Indeed all the orbit points are $\mathbf Q_t$-rational, and $\Phi_{p^j}$ is irreducible over $\mathbf Q_t$ for all $1\le j\le a$. Group the coefficients by residues modulo the order $p^j$ of the character. A zero would force equality of two disjoint, nonempty sums of logarithms since $\Phi_{p^j}(X)=\sum_{k=0}^{p-1}X^{kp^{j-1}}$. The corresponding difference of sums of points would be torsion, contradicting their rational independence from the true R17 basis.

At the check embedding the exact R13 ordinary-positive supplement (1) yields

$$
 \mathbb K_{a,t}(0)=(1-\bar\pi_t^{-1})^2 C_{a,Q}.
$$

Before taking the slope group its two permutations are $[\bar\pi_t^{-1}]$ and $[\pi_t]$ on the auxiliary marks. Both fix the full marks here, and the old sign $\chi_a(t)$ equals one. The norm proof for the actual smoothed logarithmic derivative works for both rows. It is evaluated at nonzero $Q$-marks, without requiring the reference value at the origin to vanish. The common scalar is nonzero.

On the point side the full based root formula of R14/R17 at each nontrivial character is

$$
 \mathbb H_{x,t}(0)=(t+1-a_t(E_1))\frac{\beta_x}{t}\sum_j[\sigma^j]\log_{E_D,t}(\sigma^jY_x),\qquad x=F,G.
$$

Indeed both horizontal operators fix every old and new mark. The common nonzero elliptic scalar is $\#E_1(\mathbf F_t)$. The old logarithm acquires $\beta_x$ under the R5 scale, by pullback of $dx/(2y)$. A slope-independent base constant contributes only to the norm component. The ratio of the two displayed resolvents is $J^\#$, and the reference can be cancelled by the preceding argument.

The squared R14 identity is valid at every positive $4\mid m$ in characteristic zero. Set $m=(t-1)t^j\to0$ in $\mathbf Z_t$. The proof on the R14 ordinary weight disk, using the appropriate $m!C_a^m$ moment factors and boundedness on the excluded residue disk, gives its unit-weight identity at $t$ for the same $P,Q$. The scalar weight character tends to one. This characteristic-zero passage needs only good ordinary $t$ prime to the tame level including $Q$; it is the original prime $p\mid Q-1$ that specified $P$. Substituting the last two displayed formulas cancels all the $t$-dependent terms. Both sides of (1) are algebraic and the check embedding is injective. We have (1) at every nontrivial character.

At augmentation the full primitive grid is all of $E[Q]$ minus the two axes plus the origin. The genuine three CM norms give

$$
 C_{a,Q}(1)=(1-\chi_a(Q)\lambda)(1-\chi_a(Q)\bar\lambda)\,b_{a,0}(O).
$$

The physical numerator has $b_{d,0}(O)=0$ by the original central formula and $L(E_d,1)=0$; also $J(1)=0$. This proves the remaining character equality and (1) in the full group ring. All the raw coefficients are integral at the study primes outside the fixed exceptional set by the good model and separation of the prime-to-$p$ marks from the old poles. The fixed reference $b_{b,0}(O)$ is a unit by R49. On the ordinary R17 family $\lambda\bmod\mathfrak p\ne\pm1$, and on the R16 variant $\chi_b(Q)=+1$, $\lambda\equiv\bar\lambda\equiv-1\bmod\mathfrak p$. Thus both reference norm factors are units at both places, and $C_{b,Q}$ is an actual integral group-ring unit there.

## The primitive central ratio and its phase

For every nontrivial $\gamma$ the raw lattice computation of R14 works also at $m=0$. Start with the absolutely convergent Hecke regularization of the weight-one lattice sum. Splitting its residue modulo $Qf_a$ imposes exactly the two nonzero $Q$-conditions independently of $m$. The physical smoothing in R14 is the original rational-integer smoothing of each row (R29 of #14 and #16 R20 (2)). Its scalar multiplication fixes the ratio of the two labels. Its nonzero central multiplier with the original oddification and frame is fixed on each row. The norm-five ideal in the separate Euler-system comparison does not replace this physical smoothing. Continuing the regularization to the central exponent therefore gives $C_{a,Q}(\gamma)=\mathfrak c_a Q\gamma(h_0)L_I(1/2,\rho\chi_a\gamma)$ with the same $h_0$ on both rows. The fixed ratio $\mathfrak c_d/\mathfrak c_b=C_0 l^{3/2}$ comes from the conductor, period and smoothing calculation of #17 R5 (7): at weight $m$ its $C_0 l^{1-4m}$ multiplies $l^{m+1/2}L_d(m)/L_b(m)$. These are the factors in the lattice formula before evaluating the $L$-values and their comparison does not divide by the untwisted numerator at zero. The common $Q$ and same new-label phase cancel. Using $(\beta_G/\beta_F)^2=(bd)^{-1/2}=b^{-1}l^{-1/2}$, (1) becomes

$$
 b c_d^2\gamma(h)^{-1}J^\#(\gamma)^2=
 \frac{L_I(1/2,\rho\chi_d\gamma)}{L_I(1/2,\rho\chi_b\gamma)}. \tag{2}
$$

The reference character value is nonzero since $C_{b,Q}$ is a unit in the study group ring. At the trivial character (2) also holds, by the known rank-zero reference and rank-two numerator central values.

For each of the two characters in (2), its induction to $\mathrm{GL}_2/\mathbf Q$ is cuspidal: the nonzero angular infinity type distinguishes the inducing character from its conjugate. Its central character is trivial: $\rho|_{\mathbf A_\mathbf Q^\times}=\chi_I$, the norm-quadratic pullback and anticyclotomic character restrict trivially, and the determinant of induction contributes the second $\chi_I$. Its exterior-square partial $L$-function is therefore zeta. Lapid–Rallis, Theorem 1, gives a nonnegative central value for this symplectic cuspidal representation. The positive infinity gamma convention gives the same sign for the finite $L$-value. Hence the reference is strictly positive. Each Fourier value of $\sqrt b\,c_d[h^{-1/2}]J^\#$ is real and its square is exactly the primitive ratio in (2), including zero values. The half-translation is unique since $P$ is of odd order. Writing $B^*=\sum\overline{b_g}[g]^{-1}$, this real-spectrum element equals its $*$-image. Applying group inversion gives

$$
 J^*=(c_d/\bar c_d)[h]J. \tag{3}
$$

The scalar and translation determine the phase of the actual coordinate. They impose the same condition on a zero coefficient. On the strong family simultaneous usual badness still forces each raw normalized square to have augmentation order at least six modulo $p$. No nonzero fourth-degree coefficient on that family has been deduced.

## Sources

- [R13 ordinary-positive supplement (1)](R13-supplement-ordinary-positive-auxiliary-jets.md).
- [R14 main](R14-paired-split-auxiliaries-and-linear-heegner-elements.md), [ordinary weight disk](R14-supplement-the-full-ordinary-central-weight-disk.md), and [actual-point supplement](R14-supplement-the-actual-paired-point-and-fixed-rank-one-descent.md).
- [R17 actual-reference-basis supplement](R17-supplement-the-actual-reference-orbit-is-an-integral-basis.md).
- [#14 R49](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md), [R67 common-conductor-800 (2)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md).
- [#17 R5 (7)](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md).
- [Issue #55](https://github.com/Rogerhu12/math-research-public/issues/55), R37, for the already registered study-adic depleted identity.
- E. Lapid and S. Rallis, *On the nonnegativity of $L(1/2,\pi)$ for $\mathrm{SO}_{2n+1}$*, Annals of Mathematics 157 (2003), 891–917, [Theorem 1](https://annals.math.princeton.edu/2003/157-3/p05).

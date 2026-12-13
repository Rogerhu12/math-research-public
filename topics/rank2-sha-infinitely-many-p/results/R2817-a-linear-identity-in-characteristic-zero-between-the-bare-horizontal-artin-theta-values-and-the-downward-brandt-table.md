# R2817 — A linear identity in characteristic zero between the bare horizontal Artin theta values and the downward Brandt table

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md)。以下保留全部证明正文。

# A linear identity in characteristic zero between the bare horizontal Artin theta values and the downward Brandt table

Use $K,A,B,C,\Omega$ and the downward table of [R2684](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Fix the old test for the exchanged split torus of [R2964](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md), with spherical vectors away from the old places and the new markings. Use fixed old CM periods throughout. We use the **untwisted toric weight** $\mu_B$ and move the entire varying angle to the weight-one representation. The new levels are $\Gamma_0(q^2)$ at the marked primes. This gives a comparison of actual values before reduction modulo any study prime.

Let $p$ be sufficiently large of either CM type. Let $\Sigma$ be a finite set of good split primes regular for $A,C$ at $p$, with $\Delta=\prod_{q\in\Sigma}C_{n_q}$, $n_q=p^{b_q}\mid q-1$, $b_q\ge1$. Use the angle of an ideal in the convention of R2684. Let $Z_\Sigma$ be the fixed old $\mu_B$-period evaluated on the following group-ring Fourier series on the canonical horizontal subgroups:
$$
 \sum_{\mathfrak a}\Omega(\mathfrak a)[\mathfrak a]_\Delta Q^{N\mathfrak a},
 \qquad (\mathfrak a,\prod_{q\in\Sigma} q)=1,                            \tag{1}
$$
where the old conductor is also omitted. Thus at a full-support character $\eta$ this is the period of the normalized newform $\theta(\Omega\eta)$, and at every missing letter both factors are deleted. The angle here is the anticyclotomic ratio, with no squaring. A fixed finite old coefficient field suffices for the CM evaluations of the coefficient forms: the level subgroups at the new primes are canonical, the character at the new level is trivial, and the old markings are fixed. These arrays are integral at $p$ outside fixed exceptions by the expansion principle, as in [R2939](../notes/2026-12-13-one-characteristic-zero-lift-of-all-tame-first-readings-and-a-single-conjugate-prime-ideal-clearing-its-cm-denominators.md). This applies to each coefficient of (1), by expanding in the characters in characteristic zero including the depleted missing letters.

At $q$ put $b_q^\circ=\sqrt q\,\mu_{B,q}(a(q))$ in the split torus coordinate $a(y)=\operatorname{diag}(y,1)$ used for the linear Mellin functional. It is one of the two arithmetic roots of $B$, and we write $b=b_q^\circ$ in local formulas. Thus $b\bar b=q$. Let $N_q$ be the sum of the elements of $C_{n_q}$. Set
$$
  D_\Sigma=\left(\prod_{q\in\Sigma}\bar b_q^\circ\right)Z_\Sigma,\qquad
  \mathcal D_\Sigma=\sum_{S\subseteq\Sigma}
       D_S\prod_{q\in\Sigma\setminus S}
           \frac{(q-1)b_q^\circ}{q n_q} N_q.                             \tag{2}
$$
Use the natural coordinate inclusions. Let $\gamma_\Sigma$ be the reversal label of R2684, (5), and put $T'_\Sigma=[\gamma_\Sigma^{1/2}]T_\Sigma$ using the unique square root in the odd group. Make the downward choices separately at each prime, so the reversal labels project compatibly.

There is a fixed nonzero algebraic $c$, independent of the primes and depths, and a sign $s_p$ independent of the support and depths for this $p$, such that
$$
                         \boxed{\ \mathcal D_\Sigma=s_p c T'_\Sigma.\ }     \tag{3}
$$
In particular on **one** letter the bare value itself satisfies $\bar b Z_{\{q\}}=s_p c[\gamma_q^{1/2}]T_{\{q\}}$, since $D_\varnothing=0$. This is equality of individual coefficients in characteristic zero. It also gives the exact value on every full-support character on any number of letters. No varying Hecke projector or branch-by-branch sign is left in (3).

## Absolute values and phases on full support

At full support the new local representation is a principal series with both inducing characters ramified of conductor one, inverse to each other since $q$ splits. Its conductor is two. The normalized Whittaker diagonal is $1_{\mathbf Z_q^\times}(y)$, since the local Euler factor is one. The toric weight is unramified at $q$. Thus the split Mellin integral is one. In the product of the Rankin norm and Waldspurger formulas in the normalization spelled out in R2964 the local adjoint, Kirillov norm and zeta factors cancel, leaving the squared Mellin value divided by the local Rankin factor. The latter is one as both $\psi_A\eta$ and $\psi_C\eta^{-1}$ are ramified there. The global adjoint cancels as well. The old factors are fixed, since the odd angle is trivial at $2,3,5$. Consequently $|Z_\Sigma(\eta)|^2$ is a fixed positive constant times
$$
                     L(\psi_A\eta,1)L(\psi_C\eta^{-1},1).
$$
This also follows by exchanging the inducing and toric characters as in R2964, now with fixed toric weight. The constant includes the fixed CM period conversions. Comparing with R2684, (7), we have
$$
                   |D_\Sigma(\eta)|^2=c_1 |T'_\Sigma(\eta)|^2           \tag{4}
$$
for one fixed $c_1>0$. The factor $\prod q$ on the downward side is precisely the squared norm of the multiplier in (2).

We give the phase comparison since absolute values alone would not identify the linear readings. Use the rational normalizer $j$ on the split algebra given by conjugation on the rational basis of $K$ in the regular representation. At the good primes it preserves the maximal-order lattice and at marked primes it interchanges the two integral eigenlines. At infinity take the CM-adapted frame. Complex conjugation of the normalized weight-one theta vector is given by right reflection at infinity, before applying old test operators. Indeed its Fourier coefficients are real by pairing conjugate ideals (the angular and cubic characters are inverted together). On the classical component this is $\overline{g(-\bar z)}=g(z)$, and the finite rational reflection $\operatorname{diag}(-1,1)$ is in the level fixing the normalized vector. The adelic identity follows by left rational invariance and the single classical component for the newvector level with unrestricted determinant. One can choose the infinite reflection to be the one given by $j$ in the adapted frame, up to a fixed rotation scalar. For old linear combinations conjugate their coefficients.

Consequently conjugating the torus integral and applying left rational $j$ replaces the inverted torus variable by its conjugate and restores the weight $\mu_B$, with right action by $j$ at the finite primes. Indeed $\mu_B(\bar t)=\mu_B(t)^{-1}$ since the restriction to rational ideles is $\chi_K$ and is trivial on norms. The infinite reflection is cancelled up to a fixed scalar. At good unmarked places $j$ is spherical. At old places this replaces a fixed old test by another fixed test, giving a fixed ratio on the one-dimensional local toric functional by multiplicity one. This statement compares functionals on vectors and also applies at a zero global period. At a marked prime write $j$ as a left diagonal torus factor times
$$
                W_{q^2}=\begin{pmatrix}0&1\\q^2&0\end{pmatrix}
$$
up to diagonal units. The diagonal factor has ratio $q^2$ up to units. The normalized Fricke sign is $+1$ by the local product of the epsilon factors of inverse characters with odd unit part, as in R2939. The left torus factor contributes $\mu_{B,q}(a(q))^{-2}$ by the change of variable in the linear period. Thus
$$
       \overline{Z_\Sigma(\eta)}
             =u_0\prod_{q\in\Sigma}(\bar b_q^\circ/b_q^\circ)
                     Z_\Sigma(\eta),\qquad
       \overline{D_\Sigma(\eta)}=u_0 D_\Sigma(\eta),                    \tag{5}
$$
where $u_0$ is fixed. In (5) the conjugation is of the complex value at the indicated character. Nonvanishing at a calibration example shows that the fixed ratio is nonzero. For the downward side R2684 gives $\overline{T'_\Sigma(\eta)}=\epsilon T'_\Sigma(\eta)$ with the fixed old sign $\epsilon$. Equations (4) and (5) give
$$
                         D_\Sigma(\eta)^2=c^2T'_\Sigma(\eta)^2,
                 \qquad c^2=\epsilon c_1/u_0 .                         \tag{6}
$$
One nonzero full-support calibration from R2684 makes $c$ algebraic, for instance by taking the ratio there. This fixes $c$ once, and we exclude any primes at which it is not a unit.

## Why the missing letters require an additive correction

When $q$ is missing from a character, write $z=\Omega(\mathfrak q)\eta(\mathfrak q)$ with the old coordinates only. The split spherical diagonal Mellin series of the Artin form has the two factors with parameters $z,z^{-1}$. Deleting both gives the diagonal unit characteristic function. By equivariance of the same linear functional, or the quotient of these Mellin series as in R2964, the deletion on $Z$ is
$$
                      (1-bz/q)(1-bz^{-1}/q).
$$
There is no change of the fixed torus volume. On $D$ the resulting multiplier is
$$
  \bar b(1-bz/q)(1-bz^{-1}/q)
       =a_q(B)-z-z^{-1}-\frac{q-1}{q}b .                               \tag{7}
$$
The first three terms are the exact R2684 downward deletion. In (2) the extra term with $q$ omitted contributes precisely $(q-1)b/q$ on a missing letter and zero on a live letter. For several missing letters the subset sum multiplies out independently, since only the live coordinates enter each $z$. Thus $\mathcal D_\Sigma$ has exactly the downward deletions, also zero at total augmentation. The same holds for $T'_\Sigma$ since the reversal label projects. Formula (6) therefore gives $\mathcal D_\Sigma^2=c^2(T'_\Sigma)^2$ on the entire group ring in characteristic zero. The correction in (2) is integral at $p$ because $n_q\mid q-1$.

## One sign in the actual integral arrays

Fix any support $\Sigma$. Work over a single sufficiently large finite coefficient DVR at $p$ containing the fixed old fields and $c$. Adjoin a fresh regular split letter $v_j$ of order $p^j$ whose first alternating obstruction is nonsingular on $\operatorname{Sel}_p(A/\mathbf Q)$, for arbitrarily large $j$ as in [R2912](../notes/2026-12-12-a-single-scalar-for-all-initial-cubic-brandt-moments-and-their-genuine-cm-poincare-pfaffians-at-arbitrary-tame-depth.md). Lift the two arrays $\mathcal D/c,T'$ to polynomials in $Y=\sigma_{v_j}-1$ over the fixed ring $R=O[\Delta]$. Coefficientwise compact extraction gives $x,y\in R[[Y]]$ with $x^2=y^2$, since $(1+Y)^{p^j}-1$ tends to zero in the maximal-ideal topology. Their specializations at zero are the two old arrays times the **same** unit of $R$, by (7), regular deletion and compact extraction of the deletion elements. By R2912 the reduction of $y$ modulo the maximal ideal of $R$ has finite order $k=\dim\operatorname{Sel}_p/2$ in $Y$. Indeed the old letters delete by units, and for $p^j>k$ the first surviving coefficient on the fresh axis has order $k$. The translation in $T'$ does not change this order.

In each DVR component of the normalization of $R$ we must have $x=y$ or $x=-y$. All components reduce to the same residue series after residue-field inclusion, as the old group elements all reduce to one. The reduction of $y$ is nonzero and the residue characteristic is odd. Hence the signs agree, and injectivity into the normalization gives $x=\pm y$ over $R$. Setting $Y=0$ and cancelling the common unit proves (3) on this support. This equality of algebraic coefficients is independent of the chosen local embedding. For any two supports take their union, using the larger depth at a common letter. Projection to a smaller positive depth is compatible also for $N_q/n_q$. Deletion of extra regular letters multiplies the two arrays by the same units. Thus all nonzero comparisons have the same sign for this $p$, as asserted.

At one letter the equality transports arbitrary additive angular tests, including the centered logarithm test in R2939, to a translated downward integer table with a fixed scalar. It does not prove nonvanishing of that logarithm modulo the desired growing order.

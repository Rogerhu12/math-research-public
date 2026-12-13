# R2821 — One sign across all study primes and a linear identity of the canonical wild CM measure with the ordinary Brandt measure

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-sign-across-all-study-primes-and-a-linear-identity-of-the-canonical-wild-cm-measure-with-the-ordinary-brandt-measure.md)。以下保留全部证明正文。

# One sign across all study primes and a linear identity of the canonical wild CM measure with the ordinary Brandt measure

Keep the old test and all orientations of [R2817](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md). Use the same old operations also on the canonical ordinary measure of [R2955](../notes/2026-12-13-the-original-wild-central-order-in-one-overconvergent-weight-one-cm-reading-at-the-study-prime-itself.md). There is **one** nonzero algebraic number $c_*$ independent of the study prime, angular depths and conductors such that:

* The corrected tame arrays of R2817 satisfy $\mathcal D_\Sigma=c_* T'_\Sigma$ for every sufficiently large $p$ of either type on all the regular supports there.
* For every sufficiently large split prime $l$, on the pure wild angular group $1+l\mathbf Z_l$,
$$
                            Z_l=c_* W_l .                               \tag{1}
$$
Here $Z_l$ is the canonical weight-one CM measure, with the unmodified toric weight $\mu_B$, and $W_l$ is the explicit ordinary regularization of the half-translated downward Brandt sums given below. Both vanish at the center. In particular their first coefficients in the same angular coordinate have this exact linear relation. The normalization uses the same fixed choices even if the complex test at empty support has period zero.

The argument compares the signs through a third split prime. We use mod-$p$ nonvanishing of a Rankin value varying up the third-prime tower. The Rankin version is useful also for inert $p$.

## The two measures with an extra fixed twist

Allow as a fixed twist $\chi$ either the trivial character or a full-support character of a fixed regular tame product of R2817. Take $l$ split away from that product, the angular order and the old data. Use the orientation at a place above $l$ at which the new horizontal subgroup is canonical multiplicative. Write $b=b_l^\circ$, $u=\bar b$, $a=a_l(B)=b+u$, so $bu=l$. Here $u$ is the unit root: the split slot whose subgroup is used in the horizontal degeneracy has arithmetic multiplier $b$ of positive Lie valuation. Equivalently, $V_l$ on weight one at the multiplicative subgroup evaluates the quotient with the differential pulled back to the original one, divided by $l$ (as seen at the Tate cusp). The horizontal isogeny has differential the generator of that slot times an old unit, so this is the factor $b/l=1/u$ in the deletion formula. Exchanging the labeling of the two split slots exchanges the chosen place.

Let $T_m(\chi)$ denote the downward sum with the fixed tame character, additional conductor $l^m$, and projection onto the pure wild quotient $\Gamma_m$ of size $l^{m-1}$ for $m\ge1$. Use $T_0(\chi)$ for the original value. Choose a coherent downward ray off the split apartment. The reversal labels of R2684 project compatibly along it: the normalizer takes the ray to a second such ray, and the split torus unit transporting the ends transports every truncation. We may choose one unit since the ends off the two horizontal lines at the chosen vertex have unit ratios. Use the half-translated sums $T'_m(\chi)$ throughout. Extra transporting units at $l$ have trivial old angular and cubic value.

Let $\operatorname{tr}$ denote projection on coefficients by summing over the fibers and $\operatorname{inf}$ copying the lower coefficient to each lift. Set $z=\Omega(\mathfrak l)\chi(\mathfrak l)$. Then
$$
\begin{split}
 T'_1&=(a-z-z^{-1})T'_0,\\
 \operatorname{tr}T'_2&=aT'_1-(l-1)T'_0,\\
 \operatorname{tr}T'_{m+1}&=aT'_m-\operatorname{inf}T'_{m-1}\qquad(m\ge2).
\end{split}                                                            \tag{2}
$$
The first line is horizontal subtraction. Each downward vertex subsequently has one reverse edge and $l$ forward edges. The reverse edges at depth one return the old vertex $l-1$ times, whereas from depth two on they give the previous coefficient repeated on the fibers. This proves (2), including the projection killing the tame part at $l$. Translation by compatible half labels commutes with these operations.

Put
$$
 W_{\chi,m}=u^{-m}(T'_m-u^{-1}\operatorname{inf}T'_{m-1})\quad(m\ge2),
 \qquad W_{\chi,1}=u^{-1}(T'_1-(l-1)u^{-1}T'_0).
$$
These give a bounded measure by (2), since $a-l/u=u$. On a primitive character $\nu$ of conductor $l^m$, $m\ge2$, its value is $u^{-m}T'_m(\chi,\nu)$. Its augmentation is
$$
               (1-z/u)(1-z^{-1}/u)\,T'_0(\chi).                        \tag{3}
$$
Write $W_l=W_{1}$ with the subscript $1$ here denoting the trivial fixed twist.

For $Z_{\chi,l}$ use the theta series of R2955 with the extra fixed angular factor $\chi$, keeping the fixed tame horizontal levels of $\chi$. The same integral expansion on the canonical branch gives a bounded measure: the fixed extra levels are prime to $l$ and all additional coefficients are roots of unity. Its augmentation is $(1-z/u)(1-z^{-1}/u)Z_0(\chi)$ by the double deletion in R2817. For comparison put $F_\chi=(\prod_{q\mid\operatorname{cond}\chi}\bar b_q^\circ)Z_{\chi,l}$, taking one factor for each rational prime of the tame support.

## The identity up to one sign on each wild axis

For every nontrivial wild $\nu$ of conductor $l^m$ we have
$$
                       F_\chi(\nu)^2=c^2 W_\chi(\nu)^2,                 \tag{4}
$$
with the same $c^2$ as in R2817. We check the higher-conductor local constants. On the split modular side the diagonal newvector still has sequence $1_{\mathbf Z_l^\times}$. The two inducing unit characters are inverse of odd order, so their normalized Fricke sign is one also at conductor $2m$. The reversal in R2817 uses diagonal ratio $l^{2m}$ instead of $l^2$, contributing $(u/b)^m$. Thus the multiplier making the fixed conjugation phase on the horizontal value is $u^m$.

On the downward side the spherical coefficient at distance $i$ is $\phi_i$. Nonunit torus shells integrate to zero as before. For a primitive unit character of depth $m$, the only contributions to the unit integral are the ratios equal to one modulo $l^m$ and those of exact distance one step earlier in the unit filtration. Their combined integral is $(1-\phi_2)/((l-1)l^{m-1})$: on shallower shells the character sums vanish, while the last annulus has negative the integral on the kernel neighborhood. The normalization is the same as at depth one and the squared unaveraged index increases by $l^{2m-2}$. Thus the factor $l$ of R2684 becomes $l^m$. This uses the [depth-one matrix coefficient computation](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md), §3. The absolute values and the two reversals now give (4) with no $m$-dependent phase. All the assertions at finite characters are equalities of algebraic numbers after normalization.

As the measures have bounded coefficients over a fixed finite extension at $l$, equality of their squares on all nontrivial finite characters implies equality of the power series. Indeed by Weierstrass preparation a nonzero integral series has only finitely many zeros in the open unit disk. Their coefficient ring is a domain. Hence $F_\chi=\pm c W_\chi$ with one sign on the whole axis whenever $W_\chi\ne0$. If $T'_0(\chi)\ne0$, (3) forces the sign to be exactly that of the original tame character. Neither factor in (3) is zero, by the complex absolute value of $u$. This argument also shows that a single very deep wild specialization may be compared to the original sign without reducing the original nonzero period modulo $l$.

## Wild values that are units at an exterior prime

For each sufficiently large fixed $p\ne l$, at any fixed place over $p$, all sufficiently deep pure wild values $T'_m(1,\nu)$ are $p$-units. Here $l$ is fixed while $m$ grows. We give the period argument to handle both types of $p$ without imposing ordinarity at the exterior prime.

Apply [Burungale–He–Tian–Ye, Theorem 4.19, condition (D) in §4.4 and §3.4](https://arxiv.org/pdf/2508.19706) separately to the self-dual characters $\psi_A,\psi_C$ with their auxiliary $\chi_0=1$. Their tower prime is our split $l$ and their coefficient prime is our $p$. Condition (D) is empty for this $\chi_0$, and $p$ avoids $2lD_{K/\mathbf Q}$. Both signs are positive and stay positive on the split tower. The theorem gives units for the two **Rankin** products
$$
        L(\psi_D\nu,1)L(\psi_D\nu^{-1},1)
                  \qquad(D=A,C)
$$
with their respective optimal quaternionic periods and the fixed discriminant factor. This is the product form by base change and conjugation of ideals. One does not need the single-Hecke-value period theorem at an ordinary coefficient prime.

For clarity about uniformity of the fixed factors, the quaternionic periods for these two fixed forms can be taken fixed up to $p$-units outside a fixed finite set: the fixed algebraic test vector in the definite lattice is primitive there after clearing its fixed denominator and excluding the divisors of one nonzero coordinate. Its finite pairing is fixed, and the tower prime enters no old normalization (see also Remark 3.10 and §4.3 in that paper). Equivalently calibrate the product comparison at one fixed deep nonzero wild example, whose existence follows from the same theorem. Multiplying (4)'s downward absolute-value formulas for $\nu,\nu^{-1}$ gives $l^{2m}$ times these two Rankin products times a fixed nonzero factor, algebraic after normalizing by the two fixed quaternionic periods by this calibration. Away from its fixed divisors the product of the four downward values, including their complex conjugates, is therefore a unit. Every factor is integral, being a finite sum with fixed integral table and root-of-unity weights, so each is a unit. This proves the assertion and in particular ensures $W_l\ne0$.

## Comparing the two signs

For a large $p$ choose a regular tame character $\chi$ of $p$-power order with nonzero downward value. A single letter suffices by R2912, using a nonsingular first matrix and angular depth with $p^j>\dim\operatorname{Sel}_p/2$, and then taking a nonzero character value. Choose $l$ split outside the fixed exceptions and this conductor, different from $p$. At a chosen place above $p$ reduce the mixed comparison for $\chi\nu$ at a deeply ramified pure wild $\nu$ of $l$-power order. All the $p$-power labels in $\chi$ reduce to one. This reduction is legitimate on the horizontal side by the integral Fourier series with both deletions at each marked prime and the prime-to-$p$ horizontal levels. On the downward side it is ordinary reduction of the integral table, including the half labels.

The mixed value after this reduction is the pure wild value times the old tame deletions evaluated at $\nu$. Those deletions agree for the two sides modulo $p$: by (7) of R2817 the discrepancy at $q$ is $(q-1)b_q^\circ/q$, zero modulo $p$. For each such $q$ the common deletion
$$
        a_q(B)-\Omega(\mathfrak q)\nu(\mathfrak q)
                 -\Omega(\mathfrak q)^{-1}\nu(\mathfrak q)^{-1}
$$
is a unit at this place for all sufficiently large $m$. Indeed the image of $\mathfrak q$ in the pure wild tower at $l$ has infinite order: the ratio of a generator to its conjugate cannot be a root of unity since the two ideals are distinct. Removing the Teichmüller part leaves a nontrivial principal unit. Thus $\nu(\mathfrak q)$ has unbounded $l$-power order as the primitive depth grows, retained modulo $p$. A fixed quadratic over the residue field cannot vanish on these values eventually.

The preceding unit result gives a nonzero common reduction after the deletions. Therefore the sign of the mixed axis, already fixed by its tame augmentation, equals the sign of the pure wild axis, since $p$ is odd and $c$ is a unit there. For any two large study primes take the same auxiliary $l$ disjoint from the two chosen tame supports. Their signs in R2817 coincide. Conversely any sufficiently large split $l$ can be paired with one fixed calibration prime and tame support away from it, excluding only a fixed finite set. This proves the two claims with one $c_*$.

The result is an exact, prime-independent linear comparison. Establishing that the common first coefficient is nonzero at infinitely many different study primes is still required.

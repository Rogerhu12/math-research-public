# R3502 — One absolute cycle at full level and all its cyclic quotient maps recover the entire original cusp row on the old elliptic curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-absolute-cycle-at-full-level-and-all-its-cyclic-quotient-maps-recover-the-entire-original-cusp-row-on-the-old-elliptic-curve.md)。以下保留全部证明正文。

# One absolute cycle at full level and all its cyclic quotient maps recover the entire original cusp row on the old elliptic curve

Let $X=X_0(32)$ be the elliptic modular curve with origin $\infty$, $k$ its normalized form, $\chi=(\,\cdot\,/41)$, and $f=k\otimes\chi$ the form of the congruent-number curve $E_{41}$ of rank at least two. The fixed oriented genus-one cusp paths, the two independent rational points and their integral Kummer markings are from the [absolute cycle at level 32](../notes/2026-12-14-one-integral-closed-cycle-on-the-genus-one-modular-curve-for-the-rank-two-twist-at-41-and-the-two-distinct-hecke-intersection-degrees.md). Take a good auxiliary prime $q$ away from $2,7,41$, with $7$ a square modulo $q$. Fix $M=p^a\mid q-1$ with sufficiently large $p$ split in $\mathbf Q(i)$, a surjection $j:\mathbf F_q^\times\to\mathbf Z/M$, and let $A=\mathbf Z/M$.

On the single connected complex modular curve $X'=X(\Gamma_0(32)\cap\Gamma(q))$ there is an integral absolute class $C$ with the following property. Its $q+1$ ordinary cyclic quotient maps to $X$ send it, modulo $M$ and a common scalar unit, to one zero coordinate and the complete list
$$
 U(h)=\sum_{y\in\mathbf F_q}w(y)Z_{y+h},\qquad h\in\mathbf F_q,
 \qquad w(y)=\binom{j(y)}2\ (y\ne0),\quad w(0)=0.                 \tag{1}
$$
Here $Z_y$ is the entire integral physical cusp loop at old label $1\bmod41$ and new label $y$. The native quotient in (1) gives $U(0)=40^2\chi(q)vH_q(f;j)u_+$, with the same fixed nonzero rational period ratio $v$ and primitive real generator $u_+$ as at level 32. If $j(p)$ is a unit, these genuine absolute pushforwards recover **every** $Z_y\bmod M$, with no loss at any depth. The unit condition holds on a positive-density subfamily at each fixed depth and prescribed original two-point Kummer marking. The old physical loops on that family can have a fixed unit-intersecting symmetrization at a chosen numerator. Consequently at least one of the **complete weighted sums** (1) has a nonzero real component modulo $p$ on that family.

There is also a native projector. Averaging $C$ by the order-$q$ unipotent deck subgroup fixing the native quotient produces the tuple
$$
                  \big(U(0),-U(0)/q,\ldots,-U(0)/q\big)             \tag{2}
$$
up to the same unit. Its entire tuple of images vanishes precisely when the original $H_q(f;j)$ vanishes modulo $M$. Thus the other shifts which recover the full row do not by themselves prove that the projector (2) has a nonzero old image.

## The zero entry and additive mean

For $\gamma(x)=\{\infty,x\}$, viewed on $X$, put $S(Y)=\sum_{v=0}^{39}(-Y)^v$ and $S(Y)^3=\sum_m b_mY^m$. For every $y\in\mathbf F_q$, including zero, choose $u\equiv1\bmod41$ and $u\equiv y\bmod q$. Then
$$
                    Z_y=\sum_m b_m\,\gamma(7^m u/(41q)).
$$
Its endpoints cancel over $\mathbf Z$. At $y=0$ the sum becomes $\sum_m b_m\gamma(7^m v_0/41)$ with $v_0\equiv q^{-1}\bmod41$. More generally for any $v_0$ prime to 41 this expression vanishes in absolute integral homology. In the old Fourier transform $S^3$ at zero new augmentation annihilates every old character except $\chi$, since $7$ has order forty and $\chi(7)=-1$. The surviving class is real because $\chi$ is even. Its real period is a multiple of $L(f,1)=0$ by the primitive Gauss identity, and periods detect the rank-one real absolute lattice. This gives $Z_0=0$.

For the sum over all nonzero new numerators, reindexing them at each $m$ again leaves the exact old $\chi$-projection. The surviving period is proportional to the augmentation at $q$ of the $f$-symbol, which equals $(a_q(f)-2)L^{\rm alg}(f,1)$ in the good prime normalization. Equivalently sum the Fourier expansion at all nonzero residues and use the ordinary Hecke relation. The sum is real by the same old evenness. Hence $\sum_{y\in\mathbf F_q}Z_y=0$ in integral absolute homology. This statement uses the augmentation before reduction.

## The single full-level lift

For $t\in\mathbf F_q$ set $M_t=\left(\begin{smallmatrix}1&t\\0&q\end{smallmatrix}\right)$, and put $M_\infty=\operatorname{diag}(q,1)$. They define maps $D_t:X'\to X$ since the full level at $q$ makes conjugation of its group integral, and the old level condition on the bottom-left entry is preserved. Their kernel lines modulo $q$ are $\langle(-t,1)\rangle$ and $\langle(1,0)\rangle$, respectively. Two such determinant-$q$ integral matrices with the same kernel line, which are upper triangular and invertible modulo 32, differ on the left by $\Gamma_0(32)$. Indeed their relative product is integral by the kernel condition, has determinant one, and is upper triangular at 32. Here and below congruences on representatives $t$ yield the same left coset.

For each $m,y$ take $\alpha=7^m(u-1)/41\bmod q$ and choose $s_m^{-2}=7^m\bmod q$. Lift the base path $\gamma(7^m/41)$ by the action of an element $\gamma_{m,y}\in\Gamma_0(32)$ reducing modulo $q$ to
$$
       \begin{pmatrix}0&-s_m^{-1}\\s_m&s_m\alpha\end{pmatrix}.
$$
One may prescribe identity modulo 32 by surjectivity of integral $\operatorname{SL}_2$ onto $\operatorname{SL}_2(\mathbf Z/(32q))$. Take the sum of these lifted relative paths with integer weights $b_m\widetilde w(y)$ for arbitrary integral representatives of $w(y)$. Denote the result by $B$.

For finite $t\ne0$, the inverse of $\bar\gamma_{m,y}$ takes $(-t,1)$ to $(-s_m\alpha t+s_m^{-1},s_mt)$. Thus $M_t\gamma_{m,y}$ has the same left coset as $M_\beta$ for $\beta=\alpha-7^m/t\bmod q$. It sends the base path to $\gamma((7^m+41\beta)/(41q))$. The numerator is $7^m(u-41/t)$ modulo $q$ and $7^m$ modulo 41. Consequently the pushforward at $t$ is $U(-41/t)$ modulo $M$. At $t=\infty$ the kernel calculation gives $\beta=\alpha$, hence $U(0)$. At $t=0$ the kernel is carried back to $\langle(1,0)\rangle$, so the resulting path is $\gamma(q7^m/41)$ independently of $y$. Its sum over $m$ vanishes by the integral old central calculation above. These calculations compare the oriented paths through left cosets. In particular they preserve all absolute periods which a mere comparison of endpoints would lose.

For an integral closed class choose a prime $\ell\equiv1\bmod32q$ with Frobenius $-I$ on $X[p]$. It exists since over $\mathbf Q(i)$ the split $p$-Cartan is generated by inertia at the two places over $p$, and the given cyclotomic extension is unramified there. On the cusps of $X'$ the operator $T_\ell$ acts as $(1+\ell)$. Indeed its $\ell+1$ left cosets can be represented by determinant-$\ell$ matrices congruent to identity modulo $32q$. For the corresponding standard local lines modulo $\ell$, choose integral determinant-one changes of frame congruent to identity modulo $32q$ and start with $\operatorname{diag}(\ell,1)$. Each matrix takes a primitive cusp vector to one with common divisor either $1$ or $\ell$. After making it primitive its residue modulo $32q$ is unchanged. Primitive cusp vectors agreeing modulo this modulus give the same principal-level cusp, hence also the same cusp on $X'$. Thus
$$
                         C=(T_\ell-(1+\ell))B
$$
has zero integral boundary and defines an absolute class. The prime-to-$q$ Hecke operator commutes with each of the cyclic quotient maps. This follows also on isogenies by quotienting by their coprime cyclic subgroups in either order. The images calculated for $B$ are closed on $X$; for the common integer weight lifts this follows as each image at fixed $y$ is a $b_m$-weighted sum with both endpoints fixed. On $H_1(X,\mathbf Z)$ the Hecke action is the scalar $a_\ell(k)$. The common factor on the tuple is $a_\ell(k)-(1+\ell)\equiv-4\bmod p$.

## Integral inversion at every depth

Use the additive Fourier transform over $\overline{\mathbf F}_p$, with primitive $q$-th root $\zeta$. For $t\ne0$ and $J=j\bmod p$ we have
$$
 \widehat w(t)=\sum_{x\ne0}\binom{J(x)-J(t)}2\,\zeta^x .
$$
As a polynomial in $J(t)$ this has degree two and leading coefficient $-1/2$, since $\sum_{x\ne0}\zeta^x=-1$. Frobenius gives $\widehat w(pt)=\widehat w(t)^p$. If one nontrivial Fourier coefficient vanished and $J(p)\ne0$, the same polynomial would vanish at every $J(t)+nJ(p)$, exhausting $\mathbf F_p$. This is impossible for $p>2$. At the trivial character the sum is $(q-1)M^{-1}\binom M3$ as an integer with the factor $(q-1)/M$ understood first; this is $0\bmod M$ for $p>3$. Additive correlation by $w$ therefore induces an automorphism on the additive augmentation ideal over $\mathbf F_p$ (reflection of the Fourier labels just permutes them). Its determinant on the free augmentation summand over $A$ is consequently a unit. Since $\sum Z_y=0$ integrally, the tuple (1) recovers the entire original absolute row over $A$. Real symmetrization on the *target homology* commutes with this linear inversion.

The simple-pole [two-axis additive-spectrum result](../notes/2026-12-14-the-fixed-simple-pole-cm-source-has-full-additive-spectrum-at-almost-every-auxiliary-conductor-and-the-translated-mixed-logarithms-span-the-whole-two-axis-subspace.md) concerns another physical source. The present inversion uses only the elementary transform of the one actual second-order angular weight, and all its outputs arise from one integral class on this full-level modular curve. Compare also the [level-eleven Farey computation](../notes/2026-12-07-a-rank-two-level-eleven-twist-and-the-full-farey-coefficient.md) and the [full-level isogeny maps at the variable study prime](../notes/2026-12-13-a-saturated-lattice-of-all-full-level-isogeny-maps-and-detection-of-every-affine-weight-on-the-actual-cm-frames.md). The frame here is at the fixed auxiliary conductor $q$ for each calculation, and its entire output lies in the genus-one old target.

## Compatibility with the original Kummer marking

In the [marked physical-loop construction](../notes/2026-12-14-a-prime-to-p-cover-of-the-rank-two-twist-and-unit-intersecting-cusp-loops-in-its-old-jacobian-factor-in-every-prescribed-angular-bin.md) one may take the initial fixed $q_0\equiv1\bmod 8\cdot41\cdot7$, since the fixed-source parity moment works for every sufficiently large $q_0$. Thus $7$ is a square throughout the later progression. Take that construction's one or more fixed physical labels $u_b$, each a prime $2\bmod p$, with a fixed nonzero integral symmetrization $z_0$. Impose its fixed ray, the original $M$-torsion identity, any prescribed two-point marking there, and freely assigned angular readings of the $u_b$ as in that construction.

We can impose also $j(p)\ne0\bmod p$. Set $K=\mathbf Q(i)$ and adjoin to the full $M$-torsion field over $K$ the fixed cyclotomic ray. The resulting base $B_0$ is abelian over $K$ and contains $\mu_p$. The radical extension $K(\mu_p,p^{1/p})/K(\mu_p)$ is of degree $p$ by the valuation of $p$ at a place above $p$, and its full Galois closure over $K$ is nonabelian by the cyclotomic action on translations. Hence its degree remains $p$ over $B_0$. Over $B_0$ the elementary quotients of the original point translations have the two CM characters, whereas the radical has the cyclotomic character, their product. These three characters are distinct on the full residual Cartan, which remains freely accessible on fixing the old ray by inertia at the two split $p$-places. The point translations are abelian over $B_0$, so a common nontrivial quotient with the degree-$p$ radical would force this third character in their reduction. The extra $M$-radicals of the $u_b$ cannot alter this independence: tame inertia at each fresh $u_b$ is full on its own radical and trivial on all the other radical and point extensions after passing to $B_0$. Indeed the old ray's ramification degree there is prime to $p$. This proves that one can prescribe nontrivial Frobenius on the $p$-radical while keeping all those earlier choices. Chebotarev gives positive density for each fixed set of conditions and a compatible choice of markings. The marked $Z_{u_b}+c Z_{u_b}=z_0$ is a unit outside finitely many fixed $p$. Integral inversion now shows that the real symmetrization of some $U(h)$ is nonzero modulo $p$.

## The unipotent average

The cover of the base with full $q$-frame has deck action of $\operatorname{PSL}_2(\mathbf F_q)$ on the oriented source, permuting the $q+1$ cyclic quotient maps by its usual action on the kernel lines. This follows from the same left-coset test for $M_t\gamma$. Take the unipotent subgroup of order $q$ fixing the native line $\langle(1,0)\rangle$. Its action on the other $q$ lines is simply transitive. The $A$-linear projector $q^{-1}\sum_{g}g$ fixes the native entry and averages the rest. The sum of the entire tuple is zero by (1) and $\sum Z_y=0$. This proves (2). Averaging instead around the exceptional zero line makes the whole tuple zero. At any other line the same operation reads the corresponding shifted weighted sum. In particular a unit shifted image supplies an independent intersection in the old elliptic curve upon symmetrizing there and taking its quarter-turn as in the physical-loop construction. This does not identify a unit shifted image with the native line fixed in (2); the infinitude of primes with nonzero native coefficient remains open.

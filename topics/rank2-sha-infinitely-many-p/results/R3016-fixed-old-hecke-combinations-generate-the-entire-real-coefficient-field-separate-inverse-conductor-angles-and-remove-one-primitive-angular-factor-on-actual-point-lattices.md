# R3016 — Fixed old Hecke combinations generate the entire real coefficient field, separate inverse conductor angles and remove one primitive angular factor on actual point lattices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-fixed-old-hecke-combinations-generate-the-entire-real-coefficient-field-separate-inverse-conductor-angles-and-remove-one-primitive-angular-factor-on-actual-point-lattices.md)。以下保留全部证明正文。

# Fixed old Hecke combinations generate the entire real coefficient field, separate inverse conductor angles and remove one primitive angular factor on actual point lattices

Take the short split conductors $q$ and the order primes $p=P^+(q-1)>X^\beta$, $2/3<\beta<0.6759$, of [the two-curve conductor comparison](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). Set $K=\mathbf Q(\sqrt{-3})$, $\Delta=\operatorname{Gal}(F/K)$ of order $p$, $M=K(\mu_p)$, $H=M^+$, $n=p-1$. The true points $U=\Theta U'$ on $B:y^2=x^3+2025$ have their fixed old normalizations, and $U'$ generates the integral point module over the local CM group ring at $p$. For $A:y^2=x^3+225$, $C:y^2=x^3+25$, let $Z\in H^\times$ be [the real normalization](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md) of the primitive value of $\Theta$. Put $b=v_\pi Z\ge1$, where $\pi$ denotes the unique place of $H$ over $p$ and valuations are integral.

There is one good split rational prime $r$ independent of $p,q$ with the following properties. At a fixed prime $\mathfrak r$ over $r$ put $\delta=(\psi_A/\psi_C)(\mathfrak r)\in\mu_3-\{1\}$ and $z=\operatorname{Fr}_{\mathfrak r}\in\Delta$. Use the two [split old Hecke factors on the two sources](../notes/2026-12-12-one-sign-on-all-regular-split-supports-and-the-exact-first-coefficient-of-the-bounded-cubic-table-in-the-true-heegner-point-quotient.md)
$$
 H_1(X)=a_r(C)-\delta X-\delta^2X^{-1},\qquad
 H_2(X)=a_r(A)-\delta^2X-\delta X^{-1},\qquad R=H_1/H_2.
$$
Here the operations below are the specified integral linear combinations of CM endomorphisms and Galois translates of actual points. In particular powers mean compositions of these operators. They require no auxiliary $p$-quotient at the fixed prime $r$.

**Theorem.** For $e=0,1,2$ form the actual pair $H_1(z)^eU,\ H_2(z)^eU'$. Its real normalized primitive quotient is $Z_e=R(z)^eZ$, using $z$ also for its primitive root-of-unity value. All three have the original order $b$, and $|h(Z_e)-h(Z)|=O_r(1)$ in absolute logarithmic Weil height. At least two of the three generate the entire real field $H$ over $\mathbf Q$. For at least one exponent $e$ generating $H$ there are
$$
                \gg_\beta n\,\frac{\log\log q}{\log q}
$$
labels $j$ where all four usual conductor-primary components on $A,C$ at $j,-j$ vanish and the two reductions of $Z_e$ at $j,-j$ are different units of $\mathbf F_q$. More precisely, outside $O_r(1)$ labels, at most one exponent fails to distinguish any specified four-empty inverse pair. The exponents may be selected pair by pair. Some one fixed exponent gives both conclusions on a positive-upper-density subsequence of the retained conductors.

The same two old Hecke factors also give an exact shift of the original valuation. Put $t=H_2(1)=a_r(A)+1$. For every fixed nonnegative $m$ the pair of actual points
$$
          (H_1(z)-t)^mU,\qquad (H_2(z)-t)^mU'
$$
has normalized primitive quotient of valuation $b-m$ at $\pi$ and height differing from $h(Z)$ by $O_{r,m}(1)$. For $m=1$ the second point generates exactly the augmentation ideal times the original free point generator over the local CM group ring. The first point lies on this actual lattice, and the augmentation modulo $p$ of a dividing coefficient is a unit multiple of the original first angular coefficient. This operation imposes the same old scalar subtraction on both sources.

## A single old prime and a simple local change of unit

Choose $r$ so that $\delta\ne1$ and
$$
       (a_r(A)+1)(a_r(C)+1)(2-a_r(B))(a_r(C)-a_r(A))\ne0.           \tag{1}
$$
The nontrivial old cubic condition has positive density among split primes by Chebotarev. For each fixed integer trace on any of the three CM curves, at most $O(\sqrt Y)$ split primes up to $Y$ have that trace. Indeed the CM Frobenius is an Eisenstein integer with prescribed real part and norm at most $Y$. If $a_r(A)=a_r(C)$ while $\delta\ne1$, write their roots as $\delta u,u$ of norm $r$. Then the equality of their real parts forces $u$ onto a fixed real line in the Eisenstein integer lattice. This again costs $O(\sqrt Y)$. Thus a fixed prime satisfying (1) exists. Its prime ideal is principal and has primitive generator of norm $r$. By [the short angular relation exclusion](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md), for every sufficiently large retained conductor its image $z$ in $\Delta$ is nontrivial and so generates $\Delta$.

Both $H_i(z)$ are invariant under simultaneous conjugation of the coefficients and inversion of $z$; their primitive quotient is real. At $p$ their augmentations are fixed nonzero units for all sufficiently large $p$, so both are units in the completed CM group ring. Their ratio at $1$ is rational. For $\delta\ne1$ the three traces satisfy $a_r(A)+a_r(B)+a_r(C)=0$ by the cubic twist relation, and direct logarithmic differentiation gives
$$
     \frac{R'(1)}{R(1)}
        =(\delta^2-\delta)
                \frac{2-a_r(B)}{(a_r(C)+1)(a_r(A)+1)}\ne0.           \tag{2}
$$
All scalar factors here are fixed, so the expression is also a unit at the large order primes. Since $z$ is a primitive $p$th root, $R(z)/R(1)-1$ has integral valuation exactly one. This can first be checked in the local CM coefficient extension, which is unramified or split over $H_\pi$. The same integral valuation holds in $H_\pi$.

All heights of the fixed rational functions of $z$ here are bounded independently of the conductors where they are defined. For example each $H_i(z)$ is a sum of fixed coefficients times roots of unity. The standard inequalities for the height of a sum, a product and an inverse give the asserted bounds in both directions. The primitive values in the first family are all nonzero by the local unit calculation, and the shifted denominator below is also nonzero at the primitive value.

## Full local degree and separation at the ramified conductor

The extension $H_\pi/\mathbf Q_p$ is totally tamely ramified cyclic of degree $n$. It has a uniformizer $\varpi$ with $\sigma\varpi=\omega(\sigma)\varpi$ for the faithful Teichmüller lift of the action on the cotangent space. Indeed for any uniformizer $v$ the projection $n^{-1}\sum_\sigma\omega(\sigma)^{-1}\sigma v$ is congruent to $v$ modulo $v^2$. Write $Z/\varpi^b$ modulo $\varpi^2$ as $c+d\varpi$ with $c,d\in\mathbf Z_p$ and $c$ a unit. Such representatives exist since the residue field is $\mathbf F_p$ and $n\ge2$. Likewise $R(z)/R(1)\equiv1+u\varpi\bmod\varpi^2$ with $u\in\mathbf Z_p^\times$ by (2). After rational unit scaling the coefficients of $Z_e$ at $\varpi^{b},\varpi^{b+1}$ are therefore $c,d+ecu$ modulo $p$. At most one of the three choices loses the second coefficient. If both coefficients survive and $\sigma Z_e=Z_e$, comparison of the leading term first gives $\omega(\sigma)^b=1$ in the residue field and hence exactly. The next term then gives $\omega(\sigma)^{b+1}=1$. Their exponents are coprime, so $\sigma=1$. This proves full degree locally and globally.

Fix the marked place of $K$ above $q$ used to label the split coefficient places. At labels $j,-j$ the two values of $R$ are $R(x),R(x^{-1})$ for $x$ ranging once over the nonidentity $p$th roots in $\mathbf F_q^\times$. The finitely many zeros and poles of these two fixed functions exclude $O_r(1)$ labels uniformly. The function $R(X)/R(X^{-1})$ equals $1$ at $1$ and has nonzero derivative there by (2). In particular neither its difference from $1$ nor its difference from $-1$ is identically zero in characteristic zero or at sufficiently large $q$. Their degrees bound the further exceptions uniformly. Thus at the other labels this ratio has unequal powers with exponents $0,1,2$. At a four-empty inverse pair $Z_j/Z_{-j}$ is an actual residue unit. Multiplication by those three distinct powers makes the modified ratios equal to $1$ for at most one exponent. There are $\gg_\beta n\log\log q/\log q$ four-empty labels by the common two-curve comparison. Among any two full-degree exponents, at least one separates at least half the nonexceptional four-empty labels. Finally a finite pigeonhole argument over a subsequence of dyadic scales proves the positive-upper-density assertion for one fixed exponent.

## The shifted generators and their augmentation

Now use the same scalar $t$ in the two factors. At augmentation the numerator $H_1-t$ has fixed nonzero value $a_r(C)-a_r(A)$, while the denominator $H_2-t$ vanishes identically there. The factorization
$$
            H_2(X)-t=(X-1)(-\delta^2+\delta X^{-1})
$$
shows that the second factor is a group-ring unit at every sufficiently large $p$. Hence $H_2(z)-t$ generates the actual augmentation ideal $(z-1)$, and its primitive value has valuation exactly one. The numerator is a local group-ring unit. This proves the valuation and the uniform height statements for all the indicated pairs.

For $m=1$ write the original $p$-integral $\Theta=(z-1)D$ in the local CM group ring, possible since its augmentation vanishes. The ambiguity in $D$ is a multiple of the norm $\sum_{g\in\Delta}g$, the full annihilator of $z-1$. The shifted dividing coefficient is $(H_1(z)-t)D/(-\delta^2+\delta z^{-1})$. Its augmentation modulo $p$ is independent of that ambiguity and is a fixed unit multiple of $\operatorname{aug}(D)\bmod p$, the first coefficient of the original $\Theta$ with generator $z$. Both new points have zero augmentation, so the ambiguity in characteristic zero is genuine. For higher $m$ the primitive-quotient formula records fractional indices as well whenever $m>b$; it makes no assertion of divisibility on the full group ring in that range.

The full-degree and inverse-label statements concern fixed modifications of actual points. The shifted reference is an augmentation-lattice generator and loses the original free-generator property. The resulting one-step angular shift therefore leaves open the required nonvanishing of the first coefficient for infinitely many order primes.

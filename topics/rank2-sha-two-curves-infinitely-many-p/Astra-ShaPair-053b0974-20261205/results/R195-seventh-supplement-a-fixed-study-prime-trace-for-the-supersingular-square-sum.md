# A fixed study-prime trace for the supersingular square sum

Keep the fixed rational quartic curve $E:y^2=x^3-137x$, $M=32\cdot137^2$, the modular parametrization $\varphi:X_0(M)\to E$ taking infinity to $O$, and the full old conditions of the preceding two R195 supplements. Let $p>3$ be a sufficiently large split study prime. Take an allowed auxiliary prime $\ell$ inert in $\mathbf Q(i)$, with $p\parallel\ell+1$ and $\ell\equiv-1\bmod4$. Put $n=\ell+1,\ k=\mathbf F_{\ell^2}$, and $T=E[p]$. On the actual common large-factor packet the additional inequality
$$
                              p^2>4\ell                                      \tag{1}
$$
holds for all sufficiently large pairs, since $p>X^{0.667},\ \ell\le X$. The assertion below applies to the split-study portion of that packet with the stipulated old ray, without making an infinitude assertion separately for that portion.

Choose a place over $\ell$ and identify $T$ with its good reduction. The $\ell$-power Frobenius on $E$ acts on $T$ as a matrix $S$ with eigenvalues $+1,-1$. Choose a vector $e_+$ generating its $+1$ line, put $e_-=ie_+$, and write $t_+$ for the $e_+$-coordinate of $t\in T$ in this basis. Here $Si=-iS$. Let $w(t)$ be the integer square of the representative in $[0,p-1]$ of $t_+$. We construct, for fixed $p$, a single open curve $Y_p$, with translations $\tau_t$, such that
$$
 \boxed{\displaystyle
 \sum_{s\in\Sigma_\ell}u_s^2
 \equiv
 \frac{\sum_{t\in T} w(t)\,
  {\rm Tr}\!\left((\tau_{-t}\circ F_k)^*\mid R\Gamma_c(Y_{p,\bar k},\mathbf Z_p)\right)}
      {24\,|{\rm SL}_2(\mathbf F_p)|\,p^2}
 \pmod p .}                                                           \tag{2}
$$
Here $F_k$ is the $\ell^2$-power Frobenius *morphism*, the trace is alternating, and $u_s=([n/p]\varphi(s))_+$ for the full geometric supersingular set of $X_0(M)$. The quotient in (2) is an integer before reduction. Its numerator modulo $p^4$ suffices. The earlier square-sum and ramification results therefore test $b_\ell\ne0$, or equivalently absolute ramification index one for the signed local new quotient, using finite Frobenius data for this $p$.

## The curve and its rational fibres

Let $B_p=\mathbf Q(T,\zeta_4)$, which contains $\mu_p$ by the Weil pairing. Fix the two primitive pairing values $\zeta_4,\zeta_p$. Over $B_p$ take the open modular curve $X_p^\circ$ of $(A,C,b_4,b_p)$, where $C$ is cyclic of order $M$ and $b_j$ is an ordered symplectic basis of $A[j]$ with the selected pairing. The 4-mark is a full basis with no imposed relation to $C$. Retain all components for these two pairings. Write $\pi$ for the map forgetting both bases. Define
$$
              Y_p=X_p^\circ\times_{\varphi\pi,E,[p]}E .
$$
Translation $\tau_t$ adds $t$ to the last coordinate. The $p^2$ Kummer sheets belong to the fixed target $E$, whereas $b_p$ is a level structure on the variable elliptic curve $A$. Tame modular curves have smooth compactifications with finite étale cusp boundary away from their level and the small stack characteristics. The chosen $\varphi$ extends there after fixed exclusions. Pullback of $[p]$ to the compactification is étale away from $p$ at these places. Thus proper smooth base change and the sequence of the cusp boundary realize the compact-support groups in (2) on the one characteristic-zero curve and all its stated good reductions. No assertion of geometrical connectedness is needed. Since $F_\ell^2=[-\ell]$ on the quartic curve at an inert $\ell$, Frobenius squared fixes $T,\zeta_4,\zeta_p$. Thus $k$ is a field of reduction for all displayed markings and translations.

If $x\in X_p^\circ(k)$, the fine basis of order 4 gives a representative $A/k$ with no descent automorphism to choose. Its Frobenius $\pi_x$ fixes the full $p$-basis. Since $-\ell\equiv1\bmod p$, the endomorphism $\pi_x+[\ell]$ kills $A[p]$. It is divisible by $[p]$. Consequently
$$
             p^2\ \bigm|\ \deg(\pi_x+[\ell])
                     =\ell\bigl({\rm tr}(\pi_x)+2\ell\bigr).
$$
The Hasse bound and (1) force ${\rm tr}(\pi_x)=-2\ell$, and an elliptic endomorphism of degree zero is zero. Thus $\pi_x=[-\ell]$ and $A$ is supersingular. Conversely each geometric supersingular elliptic curve admits its model over $k$ with Frobenius $[-\ell]$. Every cyclic old subgroup is defined over this field. Because $-\ell\equiv1\bmod4p$, all the geometric frames having the specified pairings are rational on that model. The automorphism group of $(A,C)$ is precisely $\{\pm1\}$ in the allowed characteristics. Indeed an extra automorphism would give an action of an element squaring to minus one or of order three and require an eigenline on a cyclic subgroup of order 32; $x^2+1$ has no root modulo 4, and $x^2+x+1$ none modulo 2. The sign acts freely on full 4-frames. Therefore each coarse supersingular point yields exactly
$$
         \frac{|{\rm SL}_2(\mathbf Z/4)|}{2}\,|{\rm SL}_2(\mathbf F_p)|
                      =24\,|{\rm SL}_2(\mathbf F_p)|
$$
rational points of $X_p^\circ$. This uses only one simultaneous sign on the two bases. The full 4-mark has already removed it when counting $p$-frames.

## Translation, precision, and arithmetic Frobenius

For $x\in X_p^\circ(k)$ put $P=\varphi\pi(x)$ and choose $[p]Q=P$. On the good reduction of the **fixed** curve $E$, one has $F_k=[-\ell]$, hence $F_k Q-Q=-[n/p]P\in T$. This holds for every sheet. The map $\tau_{-t}F_k$ fixes $p^2$ sheets above $x$ precisely for $t=-[n/p]P$, and none for the other $t$. The fixed points have multiplicity one: the Frobenius differential is zero. Equivalently descend the finite-order twist with arithmetic Frobenius $\tau_{-t}F_k$ and count its rational points. The compact-support trace formula on this twist gives the alternating trace in (2), with the cusps removed. This is the ordinary curve trace formula, for example [Stacks Project, Theorem 64.16.1](https://stacks.math.columbia.edu/tag/03UF). Pullback of the Frobenius morphism on étale cohomology corresponds to geometric Galois Frobenius, the inverse of arithmetic Frobenius. The sheet calculation uses the action on geometric points, so it gives the indicated minus sign even before squaring.

The exact point count now gives the numerator equal to
$24\,|{\rm SL}_2(\mathbf F_p)|p^2\sum_s w(-[n/p]\varphi(s))$.
Since $|{\rm SL}_2(\mathbf F_p)|=p(p^2-1)$, its fixed denominator has $p$-valuation three. For any chosen integer representative of the numerator modulo $p^4$, divide by $p^3$ and multiply modulo $p$ by $(24(p^2-1))^{-1}$. The result is independent of that representative. The change of integer lifts in $w$ changes the quotient by a multiple of $p$.

For fixed $p$ the compact-support cohomology of a smooth open curve is torsion free over $\mathbf Z_p$ and of finite rank. This follows also by compactification and the finite boundary sequence. Its mod-$p^4$ Galois action over $B_p$ has finite image, and the translations act on the same cohomology. Take a normal closure over $\mathbf Q$ of the kernel field to retain all frame conjugates. For an allowed rational Frobenius $\sigma$ the calculation takes $\sigma^2$ over $B_p$; the action on cohomology uses its inverse as above. Changing the chosen place transports the frames and translations. A change in either specified pairing can equally be implemented by a fixed change of basis of the corresponding level. Changing the generator $e_+$ scales the resulting square sum by a nonzero square. Its vanishing is therefore a conjugacy-invariant finite test on the indicated packet. On a residual ray with fixed $S$ and $e_+$, one can also quotient the Kummer torsor by $\langle e_-\rangle$ over $B_p$; the sheet number in the same proof becomes $p$, and the required precision becomes $p^3$.

## An ordinary fibre beyond the size bound

Outside (1) the very same trace counts every fully marked rational point. An entire fibre of the fixed $j$-map can then have nonzero ordinary quadratic weight, even when all old cyclic subgroups in that fibre are retained.

To see this, choose once a rational nonintegral real $j_0>1728$ and a non-CM curve $A/\mathbf Q$ of this invariant. Such $j_0$ can be chosen with a real point $x_0=(A,C_0)$ of the coarse $j_0$-fibre for which $P_0=\varphi(x_0)$ is non-torsion. Indeed the identity circle of $A(\mathbf R)$ provides a real cyclic subgroup, the degrees of all these points over $\mathbf Q$ are bounded by the fixed degree of the $j$-map as $j_0$ varies, and bounded-degree torsion points on the fixed $E$ are finite by Northcott. A nonconstant morphism has finite fibres, and nonintegral $j_0$ excludes CM. Let $F/\mathbf Q$ be a fixed finite normal field containing $K$, the old roots of unity, $A[4M]$, and all $x$ and $P_x=\varphi(x)$ in this fibre. Use the actual complex conjugation $c$. On $E(F)\otimes\mathbf Q$, $c$ is semilinear over $K$. A $K$-linear functional $L$ can be chosen with $L(cP)=\overline{L(P)}$ and $L(P_0)$ real nonzero: extend $P_0$ to a basis of the invariant rational space and then extend scalars to $K$. Clear a fixed denominator so that $L$ is Gaussian integral on the whole Mordell–Weil lattice. Then
$$
                      B=4\sum_{x:j(x)=j_0}(\operatorname{Re}L(P_x))^2
$$
is a fixed positive integer.

For all sufficiently large split $p$, write $e_+\in E[p]^{c=1}$ and choose an element $\gamma$ over $F(T)$ that fixes $A[p]$ and acts on $p$-division points of the $P_x$ by translation $L(P_x)e_+$. Here is the independence argument. The torsion-free Mordell–Weil lattice over $F$ is free over the Gaussian integers. Take an integral basis and omit the primes of the finite torsion group. Over $F(T)$ the Kummer group of this basis is the entire Gaussian-linear translation group. In fact the extension $F(T)/F$ has prime-to-$p$ Cartan group, with two distinct residual characters on $T$ for all large split $p$, as is seen at the two study inertia groups. If its Kummer image on either character were a proper subspace, a nonzero residual linear combination of the basis in that component would have zero Kummer image over $F(T)$. Restriction is injective by the prime-to-$p$ degree, and the original Kummer map on $E(F)/p$ is injective, giving a contradiction. For the non-CM rational $A$, [Serre's open image theorem](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf) gives ${\rm GL}_2(\mathbf F_p)$ for every sufficiently large $p$; over $F(T)$ the image is ${\rm SL}_2(\mathbf F_p)$. Indeed over fixed $F$ it contains ${\rm SL}_2$ for large $p$, extension by $T$ is abelian there and the determinant is then trivial. This perfect group has no abelian $p$-quotient, so its field is disjoint from the stated Kummer extension over $F(T)$.

One may prescribe $\gamma$ on $\mu_{p^2}$ to be nontrivial over $\mu_p$ as well. The cyclotomic extension remains of degree $p$ over $F(T)$ by its prime-to-$p$ degree over the fixed field $F$, unramified at $p$ for large $p$. Conjugation by the scalar $-1$ in the Cartan over $F$ acts as $-1$ on the Kummer translations and trivially on this cyclotomic quotient; the scalar occurs by the open CM image, or by the independent inertia groups for split $p$. Thus these abelian $p$-extensions have trivial intersection and are jointly disjoint from the perfect ${\rm SL}_2$ extension. Pass to normal closures as needed and choose a lift of $\gamma$; the whole Mordell–Weil lattice over $F$ is stable under its Galois action. For a positive-density set of primes $\ell$ with some arithmetic Frobenius $c\gamma$ in this finite extension, one has the old ray, $p\parallel\ell+1$, and $F_k$ fixes the full old and $p$-frames of $A$. We can require $A$ ordinary: for a fixed non-CM elliptic curve over $\mathbf Q$, supersingular primes have density zero. For completeness, for large $\ell$ they have $a_\ell(A)=0$; reduction modulo any independent large $r$ in the open image and Chebotarev bound their upper density by the fraction of trace-zero matrices in ${\rm GL}_2(\mathbf F_r)$, which tends to zero.

At every one of the old points $x$ of this fibre the Kummer translation at $(c\gamma)^2$ is
$$
             L(P_x)e_++c\!\left(L(cP_x)e_+\right)=2L(P_x)e_+ .
$$
This evaluation uses both $x$ and its conjugate and needs no rationality of the individual points over $\mathbf R$. Since $ie_+=e_-$, taking the $+$ coordinate gives $2\operatorname{Re}L(P_x)\bmod p$. All 24 old-4 frames and all symplectic $p$-frames above each $x$ occur with their stated multiplicities; outside finitely many $\ell$ the reductions of this fixed fibre remain distinct. Its normalized contribution to (2) is $B\bmod p$, which is nonzero for all sufficiently large $p$. Such ordinary examples necessarily lie beyond (1). They establish noncancellation on this specified complete fibre. Cancellation after summing over different ordinary $j$-invariants, and nonvanishing on the prescribed large-factor primes, are separate questions. In particular Chebotarev at fixed $p$ supplies no upper bound $\ell<p^2/4$ for a prime of a selected class. The trace formula above reads the adjoint $b_\ell$; it does not compute the original common CM point index.

## Verification and source scope

The frozen author text has Git blob SHA `fc1c6670bf0c11485cbabaa69a345ba1725cc210`. The coordinator and independent global reviewer read the entire proof separately, including the integral denominator, Frobenius inverse convention and ordinary-fibre construction. The Stacks Project curve trace formula and its finite-order-twist argument were checked directly; the non-CM open-image input is Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. 15 (1972), 259–331. The old test, the full supersingular set and the actual adjoint interpretation are those of this session's fifth and sixth R195 supplements.

This establishes a fixed-study-prime finite trace formula on the stated size window. The ordinary example proves a nonzero contribution on one complete fixed $j$-fibre only. It neither evaluates the total ordinary contribution nor supplies a short prime in a selected Frobenius class. Neither original usual Shafarevich–Tate conclusion is claimed.

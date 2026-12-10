# R1622 — A connected Cartan cover testing the rational CM divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-connected-cartan-cover-and-the-rational-cm-divisors-detecting-the-simultaneous-heegner-residues.md)。以下保留全部证明正文。

# A connected Cartan cover and the rational CM divisors detecting the simultaneous Heegner residues

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$, and fix $\phi:X_0(N)\to E$ over $\mathbf Q$ with $\phi(\infty)=0$. Let $\ell\nmid N$ be inert in $K$. Put $m=\ell+1$, and let $M$ be any squarefree divisor of $m$ with sufficiently large odd prime factors. Let $Y$ be the projective full-$\ell$ level cover of $X_0(N)$: a basis at $\ell$ is taken modulo simultaneous scalars. Its labeling group is $\operatorname{PGL}_2(\mathbf F_\ell)$, acting on the $\ell+1$ lines. Fix a nonsplit Cartan $T=\langle t\rangle$ of projective order $m$ and put $X=Y/T$. We work on the compactified modular curves. The standard full level with varying Weil pairing, followed by division by scalars, gives this model over $\mathbf Q$. The group $T$ interchanges the two geometric determinant components of $Y$, since the finite-field norm surjects onto the determinants modulo squares. The curve $X$ is geometrically connected.

There is a geometrically connected finite étale $E[M]$-torsor
$$
                               \mathcal Z\longrightarrow X             \tag{1}
$$
defined over $\mathbf Q$. At every imaginary quadratic $F$ in which $2,3,5$ split and $\ell$ is inert, take an optimal Heegner level marking and an aligned nonsplit Cartan marking. Let $x_F$ be the resulting conductor-one point of $X$ over the Hilbert class field $F[1]$. At the primes of $M$ allowed for $F$ in [the simultaneous rational Heegner residue](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md), one has
$$
 \operatorname{cor}_{F[1]/\mathbf Q} \mathcal Z(x_F)
                 = 2\,\delta_M\mathcal P_\ell(F)
                         \quad\hbox{in } H^1(\mathbf Q,E[M]).        \tag{2}
$$
Here and below one can restrict $M$ to those primes when evaluating at a particular $F$. The torsor and the geometric calculations themselves are independent of $F$. Formula (2) involves the entire Hilbert orbit. A component of $\mathcal P_\ell(F)$ nonzero modulo $p$ implies that the usual $\Sha(E/\mathbf Q)[p^\infty]$ vanishes.

## Integral descent and the full local rank

For every projective line $d$ let $\phi_d:Y\to E$ be $\phi$ applied after the corresponding cyclic $\ell$-isogeny. The original $N$-level is transported across the isogeny. One has an exact identity of maps to $E$,
$$
                               \sum_d\phi_d=0.                         \tag{3}
$$
Indeed the sum is the old Hecke action with eigenvalue $a_\ell=0$. Its possible additive constant is zero by evaluation at the old cusp at infinity, where all the quotient maps go to the same old cusp. On the Tate curve this follows from the quotients with parameters $q^\ell$ and $\zeta_\ell^j q^{1/\ell}$. The old multiplicative cyclic $N$-subgroup remains multiplicative for all of them.

Choose $d_0$ and write $\phi_j=\phi_{t^j d_0}$, with $\phi_j(t y)=\phi_{j+1}(y)$. Define
$$
                    A(y)=\sum_{j=0}^{m-1}j\phi_j(y).
$$
From (3) one obtains $A(ty)-A(y)=m\phi_0(y)$. On the pullback $[M]R=A(y)$ over $Y$ the map
$$
                   (y,R)\longmapsto(ty,R+[m/M]\phi_0(y))             \tag{4}
$$
preserves the equation and commutes with every $E[M]$ translation. Its $m$-th power is the identity by (3). The map $Y\to X$ is a $T$-torsor also on the compactification. There are no elliptic stabilizers at level $\Gamma_0(N)$ since $4\mid N$ and $9\mid N$. The remaining geometric inertia on the full level at a cusp has order $\ell$, prime to $m$. Finite étale descent along this $T$-torsor now gives (1). Over the cusps of $X$ above the old infinity, the lift $R=0$ is preserved by (4), giving a rational trivialization there.

We verify all the geometric nondivisibilities required in this descent calculation. At $p\mid M$, set $V_p=\mathbf F_p^{\mathbf P^1(\mathbf F_\ell)}$. On each geometric component of $Y$, the true differentials of the maps $\phi_d$ in good reduction give a map with kernel exactly the constant vector:
$$
 V_p/\mathbf F_p\mathbf 1\ \lhook\joinrel\longrightarrow\
                    H^0(Y_{\overline{\mathbf F}_p},\Omega^1) .       \tag{5}
$$
The right side may here be restricted to the component. Discard the fixed primes of the differential normalization of $\phi$. At the standard cusp take $Q=q^{1/\ell}$ and a primitive $\zeta_\ell$. Of the quotient terms, the infinite direction gives a series starting at $Q^{\ell^2}$ with terms in $Q^{\ell^2}$ only. The other terms give $f(\zeta_\ell^d Q)\,dQ/Q$, where $f=\sum a_jq^j$ is the normalized fixed newform, up to the same unit. Thus at any $s$ prime to $\ell$ the coefficient for weights $w_d$ is
$$
                         a_s\sum_{d\in\mathbf F_\ell}w_d\zeta_\ell^{ds}.
                                                                        \tag{6}
$$
On the given component the determinant-one diagonal relabelings multiply the frequency by any square modulo $\ell$. The frequency $s=1$ tests one square class. For the other choose a prime $s$ split completely in $\mathbf Q(E[M])$ and a quadratic nonresidue modulo $\ell$. Such primes exist because the quadratic subfield of $\mathbf Q(\zeta_\ell)$ ramifies at $\ell$, whereas the entire $M$-division field is unramified there. Then $a_s=2\bmod M$. These two tests cover every nonzero additive frequency on that one component, including when $p$ has small order modulo $\ell$. If (6) vanishes throughout, the weights on the $\ell$ finite directions are constant by Fourier inversion of order $\ell$. By (3) the remaining possible differential is just a multiple of the infinite neighbor. That differential is nonzero, as its first coefficient is a fixed unit times $\ell^2$. Thus the weights are all constant. This also proves (5) on either determinant component, over the algebraic residue field if the weights are extended. The arguments use the smooth integral modular model at $p\nmid N\ell$.

The vector $w_{t^j d_0}=j\bmod p$ belongs to
$$
      V_p^0/\mathbf F_p\mathbf1,\qquad
                  V_p^0=\{w:\sum_d w_d=0\},
$$
and is nonzero there. Its full projective linear orbit spans this $(\ell-1)$-dimensional space at every $p\mid M$. To see irreducibility upon extension of scalars, restrict first to the affine translation subgroup on the $\ell$ finite lines. Its nontrivial characters each occur once, and its fixed space in $V_p^0$ is precisely the constant line, since $\ell=-1\bmod p$. All nontrivial characters are permuted transitively by the affine dilations. Complete reducibility for translations holds since $\ell$ is a unit. This proves the assertion, and (5) realizes this rank in the true differentials of the old elliptic maps.

In particular $A$ on a geometric component of $Y$ cannot be a multiple of $p$ as a map to $E$, even after addition of a constant. Such a divisibility in characteristic zero would, by the Néron mapping property over a sufficiently large finite extension at $p$, force its reduced differential to vanish. Thus the geometric monodromy of $[p]^{-1}A$ is a nonzero subspace of $E[p]$. The component, the labels and the map can be taken over $\mathbf Q(\zeta_\ell)$. The residual representation remains irreducible over this field: the $p$-division field is unramified at $\ell$, while every nontrivial subfield of the prime cyclotomic field ramifies there. The geometric image, stable under this Galois action, is consequently all of $E[p]$. The prime factors of $M$ are distinct, so for $[M]^{-1}A$ the geometric translation image is all of $E[M]$ on that component. It is then also all of $E[M]$ for (1) downstairs.

## The CM specialization and the Jacobian row

The projective $\ell$-frame at an $F$-CM elliptic curve is defined over $F[\ell]$ above $F[1]$. Indeed CM reciprocity on the projective frame gives the quotient $(\mathcal O_F/\ell)^\times/\mathbf F_\ell^\times$, and the kernel is the ring class subgroup of conductor $\ell$. The extra units $\pm1$ are scalars. The aligned $T$-orbit of frames is defined over $F[1]$. Choose the generator $\sigma$ of the relative ring class group corresponding to the labeling in (4). The list $\phi_j(y)$ of points at one such frame is exactly $\sigma^jP[\ell]$ for the original marked $\ell$-neighbor, with the permitted choice of generator. Evaluation of (1) after extension to $F[\ell]$ is therefore the Kummer class of $D P[\ell]$. After corestriction from $F[1]$ to $F$, restriction back to $F[\ell]$ gives the Kummer class of the full Hilbert sum $DY$, by commutation with the sum over the cosets. The restriction map on $H^1(F,E[M])$ is injective as in the cited rational-residue theorem. Thus the corestriction to $F$ is precisely the descended Kolyvagin class. Its further corestriction to $\mathbf Q$ doubles the rational class because this class is positive under conjugation. This proves (2).

One can equivalently work with a fixed homomorphism of finite Galois modules and ordinary rational divisor classes. Let $J=\operatorname{Jac}(X)$, let $D_0$ be the reduced sum of the cusps over the old cusp at infinity, and put $b=\deg D_0=\ell-1$. Indeed on a geometric component the map $X\to X_0(N)$ has degree $|\mathrm{PSL}_2(\mathbf F_\ell)|/((\ell+1)/2)=\ell(\ell-1)$. All its cusp widths above infinity are $\ell$ since unipotent inertia acts freely on the Cartan cosets. In particular $b$ is a unit modulo $M$. The geometrically connected torsor (1) gives a surjective Galois map
$$
                                U:J[M]\longrightarrow E[M].          \tag{7}
$$
Here the finite abelian quotient of the geometric fundamental group of exponent $M$ is $J[M]$, via the Jacobian Kummer cover and an Abel–Jacobi basepoint. This identification on geometric classes is independent of that basepoint and is Galois-equivariant.

Put $j_b(x)=[b x-D_0]\in J$. As classes of torsors on $X$,
$$
                 \mathcal Z=b^{-1}j_b^*\!\left(U_*[M]_J\right)       \tag{8}
$$
with scalar in $\mathbf Z/M$. Indeed both sides induce the same geometric homomorphism by the action of $j_b$ on the Jacobian. Their difference comes from the ground field by the low-degree Hochschild–Serre sequence. Evaluating at the rational zero-cycle $D_0$ kills it: the left has the specified zero section above the cusps and the right evaluates to the Kummer class of $b D_0-b D_0=0$. A constant difference evaluates to $b$ times its class, hence is zero. Specializing (8) gives the single rational Jacobian divisor formula
$$
  2b\,\delta_M\mathcal P_\ell(F)
    = U_*\,\delta_M\!\left[
         b\,\operatorname{Tr}_{F[1]/\mathbf Q}x_F
                    -2 h_F D_0\right].                               \tag{9}
$$
This is a common finite Galois-module row for all the permitted fields $F$, with no new denominator at any $p\mid M$.

For each such $p$ the row $U\bmod p$ does not come from reduction of a rational homomorphism $J\to E$. We spell out the old multiplicity in this statement. By weight-two multiplicity one and the newvector theorem at the exact old level $N$, the rational $E$-quotient occurs with multiplicity one on $X$: away from $\ell$ the old invariant line is the newvector line, while the unramified local representation at $\ell$ on full projective level has compact type the functions on $\mathbf P^1(\mathbf F_\ell)$. This last description is just the compact realization of the unramified principal series. The nonsplit $T$ acts transitively there, so its characteristic-zero invariant subspace is one-dimensional, generated by the ordinary spherical vector. Equivalently the remaining $\ell$-new constituents on the Cartan quotient cannot be the fixed characteristic-zero newform of conductor $N$. As $\operatorname{End}_{\mathbf Q}E=\mathbf Z$, $\operatorname{Hom}_{\mathbf Q}(J,E)\otimes\mathbf Q$ is generated by the pullback of $\phi$. That map is $p$-primitive on the full level since its differential at the old cusp starts with a unit times $\ell Q^\ell dQ/Q$. If its reduction on $J[p]$ were a scalar multiple of the row (7) with a nonzero scalar, then on the component of $Y$ the Kummer class of $A$ would agree geometrically with a scalar multiple of the Kummer class of the old base map. Subtracting the two maps would give a geometrically $p$-divisible map up to translation, and hence a zero reduced differential. Yet all the prime-to-$\ell$ coefficients of the base pullback vanish at the cusp, while (6) for $w$ has a nonzero such coefficient. This contradiction proves the claim.

Changing the projective labels by a general group element changes the torus used in (4) as well. The rank $\ell-1$ in (5) gives geometric independence of the resulting maps; it does not assert independence of their Hilbert traces at one fixed CM point. Formula (9) isolates the additional arithmetic requirement: the Kummer class of at least one of those rational CM divisor classes must have nonzero image in the specific finite row $U\bmod p$. Geometric surjectivity in (7) alone cannot supply that marked value.

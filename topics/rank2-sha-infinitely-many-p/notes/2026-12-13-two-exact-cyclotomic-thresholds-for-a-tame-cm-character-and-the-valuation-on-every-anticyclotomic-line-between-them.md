# Two exact cyclotomic thresholds for a tame CM character and the valuation on every anticyclotomic line between them

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p$ any sufficiently large split study prime and $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Choose the $s$ inert auxiliary primes $q_i$, independent old and Tate-dual localization rows $\ell_i$, and distinct genuine tame ray factors as in the [full-support reflection-field theorem](2026-12-13-the-first-layer-where-all-inert-marks-ramify-determines-the-entire-usual-primary-in-every-higher-reflection-field.md). Each $\ell_i$ is a rational covector up to a nonzero scalar. Write $a_i=v_p(q_i+1)$ and choose any tame angular character $\eta$ nontrivial at every $q_i$, with local orders $p^{b_i}$, $1\le b_i\le a_i$. Set $B=\max b_i$, $e=\phi(p^B)$, $m_i=p^{B-b_i}$ and $\mathcal O=\mathbf Z_p[\zeta_{p^B}]$ for either chosen split CM line, with $\varpi=\zeta_{p^B}-1$. A harmless unramified coefficient extension is allowed when evaluating the Katz measure. Use the valuation $v_p(p)=1$.

Write $K^c,K^-$ for the cyclotomic and anticyclotomic $\mathbf Z_p$-extensions of $K$. Consider arbitrary finite characters $\nu_c,\nu_-$ of their respective Galois groups, with $\nu_c$ of order $p^n$ (including $n=0$). Write $G_{\eta\nu_c\nu_-}$ for the entire usual CM discrete Selmer on the corresponding rank-one coefficient of the integral Serre tensor twist of $E$. Use a uniformizer $\pi'$ of the common coefficient field of all three characters when taking its socle; $k$ denotes the corresponding residue field.

**Primitive twists.** Under the old residual cohomology identification, one has
$$
 G_{\eta\nu_c\nu_-}[\pi']
     =k\otimes_{\mathbf F_p}
       \bigcap_{\,i:\ n<a_i+b_i}\ker\ell_i .
 \tag{1}
$$
The same assertion holds with the dual CM determination, including inversion of characters where required. In particular the dimension is exactly $\#\{i:n\ge a_i+b_i\}$, regardless of the anticyclotomic order. The whole discrete Selmer is zero whenever $n<\min_i(a_i+b_i)$ and has nonzero socle at every larger $n$ beginning with the first equality.

Let $\mathcal L_\eta(\nu_c,\nu_-)$ be the ordinary Katz value interpolating the primitive complex center for $\psi\eta\nu_c\nu_-$ at $1$, with the fixed minimal CM period, its usual local interpolation factors at $p$, and no deleted good Euler factors. Reversing the reciprocities of both finite variables gives the same valuation formulas. Define
$$
 u_i=1/\phi(p^{b_i}),\qquad
 z_i(n)=
 \begin{cases}
  a_i,& n<a_i,\\
  1/\phi(p^{n+1-a_i}),& n\ge a_i .
 \end{cases}
$$
Throughout the entire closed range $n\le\min_i(a_i+b_i-1)$,
$$
             v_p\big(\mathcal L_\eta(\nu_c,\nu_-)\big)
                         =\sum_{i=1}^s u_i .
 \tag{2}
$$
This includes equality $z_i(n)=u_i$ at arbitrarily many marks. For every $n\ge\min_i(a_i+b_i)$ one instead has the strict inequality
$$
        v_p\big(\mathcal L_\eta(\nu_c,\nu_-)\big)>
                               \sum_i\min(u_i,z_i(n)).
 \tag{3}
$$
A zero value has valuation $+\infty$. In particular the anticyclotomic Katz power series for $\psi\eta$ has $\mu$ in $p$-valuation units equal to $\sum_i u_i$ and Weierstrass degree zero. Every nontrivial purely anticyclotomic $\nu_-$ of order $p^t$ satisfies
$$
  v_p\big(L(1,\psi\eta\nu_-)/\Omega_K\big)
           =\sum_i u_i-\tfrac12(t+1).
 \tag{4}
$$
At the trivial wild character the value without interpolation factors has valuation $\sum_i u_i$. Thus on this family the integer $c_{\psi\eta}$ in [Burungale–He–Kobayashi–Ota, Theorem 1.3(a)](https://arxiv.org/pdf/2408.13932#page=4) is identically zero and their deep-layer valuation holds from the first nontrivial layer. Equation (2) also covers non-self-dual cyclotomic twists.

**Actual wild fields.** Keep $\eta$ fixed and do not change its native coefficient lattice. Put $N_t=K^-_t$, $C_n=K^c_n$ for the respective degree-$p^t$ and degree-$p^n$ fields, and let $A_\eta$ be the discrete coefficient of the fixed $\psi\eta$ line. There is an isomorphism
$$
 \operatorname{Sel}(C_nN_t,A_\eta)^{\operatorname{Gal}(C_nN_t/N_t)}
 \simeq\bigoplus_{i:\ n\ge a_i}
       (\mathcal O/\varpi^{m_i})[\operatorname{Gal}(N_t/K)] .
 \tag{5}
$$
It is induced by localization and thus does not require a choice of the generators $\ell_i$, apart from choosing a generator in each local cyclic module. Conjugate CM coefficients satisfy the same formula. In particular the entire usual group over $N_t$ is zero for every $t$, and over $C_nN_t$ it is zero exactly for $n<\min_i a_i$. If all $a_i=a$ and all $b_i=b$, then for each of the $b$ levels $a\le n\le a+b-1$ every separated wild character factor has zero entire Selmer but the actual field Selmer of $A_\eta$ is finite and has a nonzero fixed subgroup (5). Its finite group belongs entirely to usual $\Sha$ since all the characteristic-zero wild factors have rank zero. The integer $b$ is arbitrary: one can prescribe $v_p(q_i+1)=a\ge b$ on all the independent inert rows by Chebotarev at precision $p^{a+1}$.

## The residual lines and their two ordinary study-place conditions

A finite anticyclotomic character is trivial at every rational inert principal ideal outside its conductor. At $v_i=(q_i)$ the order of the wild cyclotomic Frobenius multiplier is
$$
    p^{k_i},\qquad k_i=\max(0,n+1-a_i),
$$
because the cyclotomic Frobenius there is $q_i^2\in1+p\mathbf Z_p$ of depth exactly $a_i$. Every other tame character factor is trivial at $v_i$, and the $i$th angular character is trivial on the rational uniformizer by the product formula. Hence the unramified multiplier on that uniformizer is the old good scalar $-q_i$ times a root of order $p^{k_i}$. Dividing by $q_i^2$ for the tame cohomology action gives the same depth. For $k_i>0$ this depth is $1/\phi(p^{k_i})$; for $k_i=0$ the old depth is $a_i$. The inertia multiplier differs from one to depth $u_i$.

The local invariant length in valuation units is $\min(u_i,z_i(n))$. On the residue line the usual connecting cocycle divides both the Frobenius difference and the tame-generator difference by an element of this exact valuation. Its tame value is nonzero if $z_i(n)\ge u_i$, including equality. If $z_i(n)<u_i$, the tame value vanishes and the Frobenius value is a unit. Consequently the residual condition is transverse to the old unramified line exactly when $k_i\le b_i$, and otherwise equals the old line. The condition is independent of the choice of tame or Frobenius generator: a nonzero restriction to inertia is intrinsic.

At each place above the split ordinary $p$, the residual usual condition agrees with the old one for every finite wild twist. The CM line at its connected ordinary place has full local $H^1_f(V)=H^1(V)$ for the twisted rational representation. Indeed the one-dimensional representation is de Rham of positive Tate weight in the convention for $T_pE$ (one-dimensional $D_{\rm dR}/\mathrm{Fil}^0$), and the dual Tate-twisted representation has zero invariants. Its residual dual invariants vanish as well because the old ordinary unit root is nontrivial modulo $p$. Thus local $H^2$ of the integral lattice vanishes, and the full discrete and residual local conditions also result. At the opposite étale place the rational finite space is zero by the Bloch–Kato dimension formula, and there are no residual invariants in the discrete coefficient, so the residual condition is zero. Finite $p$-power twists preserve the two Hodge–Tate weights and both nonanomalous residual characters, without any hypothesis of good reduction for the individual wild twist. Nonanomalousness follows from the rational three-torsion point and $p\equiv1\bmod 3$, as shown in [the fixed-curve anticyclotomic relation theorem](2026-12-13-an-actual-tame-extension-of-the-fixed-curve-scales-every-integral-relation-in-its-ordinary-anticyclotomic-selmer-module.md).

All other good places have the usual unramified finite condition and the old additive places contribute zero. The old dual rows are independent at any subset of the $s$ marks: relaxing that subset adds no residual global classes by finite Poitou–Tate. The new residual group is therefore the strict old kernel at precisely the transverse places. Residual global invariants are zero, so the residual finite Selmer equals the socle of the entire group. This proves (1). In particular the CM rank-zero converse applies to every character in the region (2). [Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5).

## Characteristic-zero equality including every boundary face

Use the ordinary integral Katz measure at the old fixed arithmetic weight on the product of the $s$ actual tame cyclic groups and $\Gamma_c\times\Gamma_-$. On the factor with prescribed prime-to-$p$ old type, the residual arithmetic character is nontrivial, so the integral measure has no pole. Equivalently use the compatible partial elliptic-unit measures with fixed old conductor and then their Mellin transform. Its complex-period normalization is fixed once, and the ordinary $p$-adic period for weight one is a unit. On full tame support its evaluations are the $\mathcal L_\eta$ above. Deleting an extra good prime gives its primitive Euler element on the quotient omitting that tame coordinate. These are the standard integral Katz construction and its Euler distribution relations. [Katz interpolation in two variables, §9](https://link.springer.com/article/10.1007/s40316-026-00273-2) and [the integral finite ray Euler specializations](2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md).

Write $X_i=g_i-1$ for generators of the tame factors and $Y_c,Y_-$ for the wild group parameters. The raw measure $\Theta_{[s]}$ omits the Euler factors at every $q_i$. In the face $X_i=0$ its extra omitted Euler element is
$$
 E_i(Y_c)=1+q_i^{-1}[\mathrm{Fr}_{(q_i)}]^{\pm1}.
$$
Indeed $\psi((q_i))=-q_i$, the norm is $q_i^2$ and the other tame and anticyclotomic multipliers are exactly trivial there. Reciprocity only changes the displayed exponent. At a cyclotomic character of order $p^n$ its valuation is $z_i(n)$. For each $J\subseteq[s]$ write $\Theta_J$ for the corresponding raw measure with only the tame marks in $J$. Use polynomial representatives of degree below the tame group order separately in every variable. Collecting monomials according to their exact tame support gives an identity
$$
 \Theta_{[s]}=\sum_{J\subseteq[s]}
    \left(\prod_{i\in J}X_i\right)
    \left(\prod_{i\notin J}E_i(Y_c)\right) W_J(X_J,Y_c,Y_-).
 \tag{6}
$$
Here $W_J$ is precisely the part of $\Theta_J$ with support all of $J$, divided by $\prod_{i\in J}X_i$. In fact projecting away all indices outside $J$ gives $\Theta_J\prod_{i\notin J}E_i$, and collection of exact-support monomials on those remaining variables proves (6). This argument takes place over the integral two-variable coefficient ring. It proves the same expansion for each $\Theta_J$ by retaining only subsets of $J$.

The decisive coefficient facts are
$$
        W_{[s]}(0)\in\mathcal O^\times,\qquad
                   W_J(0)\in\mathfrak m\ \ (J\subsetneq[s]),
 \tag{7}
$$
where all variables, including both wild variables, are set to zero and $\mathfrak m$ is the coefficient maximal ideal. To see this, work first on $\Theta_J$ at trivial wild character and specialize *all active tame coordinates* to a character of order $p$ at each mark. Every $X_i$ then has valuation $1/(p-1)$ and each omitted Euler element on a proper subface has valuation $a_i\ge1$. Thus all subface terms of the expansion of $\Theta_J$ have valuation strictly larger than $|J|/(p-1)$, irrespective of their integral coefficients. On the full part of this $J$ the $|J|$ old rows and dual rows are independent; the transverse conditions leave residual dimension $s-|J|$. The local component lengths in the $\zeta_p-1$ valuation are one per mark and the remaining fixed period and local factors are units. The ordinary Euler factors at $p$ are also units by nonanomalousness. If $\Theta_J$ has a nonzero center, rank-zero equivariant BSD therefore gives valuation at least $(|J|+s-|J|)/(p-1)$, strictly above the subfamily minimum when $J$ is proper. If it vanishes, that strict inequality holds as well. For $J=[s]$ the residual Selmer is zero, so the value equals the minimum exactly by rank-zero converse and equivariant BSD. At $J=\varnothing$ the original center vanishes. This proves (7), since a coefficient is a unit at such root parameters exactly when its constant coefficient is a unit. [Burungale–Flach, Theorem 1.2](https://arxiv.org/pdf/2206.09874#page=6) and [the original integral local and period comparison](2026-12-13-supersingular-inert-mark-minima-and-independent-exact-cm-central-values-along-the-same-prime-arithmetic-progressions-at-distinct-study-primes.md).

At any of the roots in the theorem $v_p(X_i)=u_i$. When all $z_i\ge u_i$, (7) makes the $J=[s]$ term of (6) the unique term of lowest valuation, including at boundary equalities. If some $z_i<u_i$ the full term is strictly above the sum of the componentwise minima, and every proper term is also strictly above by (7). This proves (2)–(3). Setting $Y_c=0$ in (6) proves integrally that the one-variable $\mathcal L_\eta(1,\cdot)$ divided by an element of valuation $\sum_i u_i$ is a unit power series, since all $a_i>u_i$.

For a nontrivial anticyclotomic character of order $p^t$, the local conductor at each split place has exponent $t+1$, because $K$ has class number one and the global unit group has order prime to $p$. In the weight-one ordinary Katz interpolation the nontrivial local Gauss factor converting the primitive center to the bounded measure has valuation $(t+1)/2$; the old ordinary factors from unramified twists and the fixed $p$-adic period are units. For the Gauss valuation, the primitive local character on units has $p$-power order and its Gauss sum and the inverse-character sum have equal $p$-valuation by conjugating the local roots of unity by $-1$ (the additive character is inverted too, harmless by changing the summation variable). Their product has absolute $p$-valuation $t+1$. This gives (4). Equivalently the Katz normalization follows from the split interpolation in the proof of [Burungale–He–Kobayashi–Ota, Theorem 1.3(a)](https://arxiv.org/pdf/2408.13932#page=4). On the trivial wild character both Euler factors are units. Their invariant $\mu_p(\psi\eta)$ equals $\sum u_i$ directly by their equation (1.2): at each new inert prime the smallest nonzero difference of an inertia value from one is of valuation $u_i$, and the fixed old conductor has unit differences for large $p$.

## A different threshold on the actual integral field

Over $N_t$ the fixed integral $A_\eta$ has zero entire Selmer, as does its Cartier dual. At $K$ this is the full-support calculation. Over $N_t$ one uses exact descent of invariants, because the marked places split completely, the nonanomalous ordinary conditions descend at $p$, and at other places inertia is unchanged with zero unramified restriction kernel. Every nonzero discrete primary module with a finite $p$-group action has nonzero invariants. This is the same descent used for the relative norm factors in [the integral fixed-curve module theorem](2026-12-13-an-actual-tame-extension-of-the-fixed-curve-scales-every-integral-relation-in-its-ordinary-anticyclotomic-selmer-module.md).

All global $A_\eta$ invariants vanish in $C_nN_t$. Inflation-restriction thus identifies invariant global cohomology upstairs with the entire global cohomology over $N_t$. The finite-level localization to local quotients of the discrete coefficient over $N_t$ is an isomorphism: the kernel is its zero usual Selmer and the cokernel pairs with the zero compact dual Selmer by Poitou–Tate. Consequently the invariant group on the left of (5) is exactly the direct sum of the local restriction kernels on the usual quotients. At $p$ they vanish by nonanomalous ordinary descent. At unmarked good places they vanish by the unramified restriction argument, and at old bad places by the inertial fixed-vector calculation.

At each marked place the usual discrete condition is zero. The cyclotomic extension is unramified of local degree $p^{k_i}$, with $k_i=\max(0,n+1-a_i)$. Since inertia is unchanged, a class in the local restriction kernel must be unramified. The inertia invariant module of $A_\eta$ is the cyclic $\mathcal O/\varpi^{m_i}$ and Frobenius acts trivially there, since the old scalar $-q_i$ is one modulo $p$ and $m_i<e$. Unramified degree-one cohomology is this module and unramified restriction multiplies it by the local residue degree. Thus the restriction kernel is zero for $n<a_i$ and the entire $\mathcal O/\varpi^{m_i}$ for $n\ge a_i$, already at the first residue degree $p$. The marked primes above each $q_i$ in $N_t$ form a regular orbit and all their residue fields and local coefficients may be identified by transport along this free orbit. This proves (5).

The $b$-level example follows by combining (1), (5), and rational character decomposition of the Weil restriction: every character in the finite rectangle has zero rational Selmer, so the actual group is finite and the Mordell–Weil contribution is zero. The exact congruence $v_p(q_i+1)=a$ can be imposed with the old residual rows by lifting the required reflection on the CM division representation to act cyclotomically by $-1+p^a u$ with $u$ a unit, preserving the prescribed residual Kummer translations. The scalar $-I$ still separates the translations from the higher abelian CM division kernel, and Chebotarev supplies the rational primes.

Equation (5) concerns the single fixed integral lattice after scalar extension of the base field. Formula (1) concerns the integral lattices of the individual twists over $K$. Their thresholds differ by the actual tame inertia exponent $b_i$. Across varying $p$ the number $s$ of independent tame marks is still supplied by the original residual Selmer group. The valuation law does not remove this dependence.

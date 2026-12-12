# R2656 — The unsquared Selmer Pfaffian in the actual two-source Heegner point lattice at short split conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md)。以下保留全部证明正文。

# The unsquared Selmer Pfaffian in the actual two-source Heegner point lattice at short split conductors

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$ and $C:y^2=x^3+25$. Write $P_1,P_2$ for the two independent rational points on $A$ and $Q=(-9,36)$ for the point on $B$. Use the original two maps, old cubic sums and exchanged normalization of [R2012](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md). Let $s$ be a good rational prime split in $K$. For any sufficiently large prime
$$
                    p\mid s-1,\qquad p>\sqrt s+1,                    \tag{1}
$$
let $L_s/K$ be the degree-$p$ ring class subextension of conductor $90s$, $G=\langle\sigma\rangle$ its group, and $U_s,U'_s$ the two actual traces into $B(L_s)$, with fixed denominators allowed as in R2012. Put $O=\mathcal O_{K,\mathfrak p}^{\wedge}$ for one prime of $K$ above $p$, $R=O[G]$ and $T=\sigma-1$. Either splitting type of the study prime is allowed.

The two traces satisfy
$$
\begin{split}
 B(L_s)\otimes\mathbf Z_p&=(\mathcal O_K\otimes\mathbf Z_p)[G]U'_s
                       \quad\text{freely},\qquad \Sha(B/L_s)[p^\infty]=0,\\
 U_s&=\Theta_s U'_s,\qquad
              (\Theta_s)=\bigl(\operatorname{Pf}(N_s)\bigr)
                        \quad\text{in }R,                           \tag{2}
\end{split}
$$
where in the second equality we take the indicated CM component. Here $N_s$ is the **original** integral alternating usual Selmer presentation of $A$ on this ring class quotient in [R2421](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md). Its size is $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. The previously known square of the arithmetic presentation and the two-source central-value comparison combine here into equality of **unsquared integral ideals on the true common point lattice**. The formerly used active condition $\operatorname{Fr}_{\mathfrak s}|A[p]=1$ fails everywhere in (1).

## Automatic local conditions and the two actual points

Put $\delta=\delta_s\in\mu_3$ for the action of the Frobenius on the old isomorphism $C\to A$. The CM Frobenii satisfy $\pi_A=\delta\pi_C$ and $\pi_B=\delta\pi_A$. For each $D=A,B,C$, neither eigenvalue of $\pi_D$ modulo $p$ is $1$. Indeed its norm is $s\equiv1\bmod p$, so one such eigenvalue would force both to equal one. The CM coefficient algebra modulo $p>3$ is étale, hence $\pi_D-1\in p\mathcal O_K$. This would imply $p^2\mid N(\pi_D-1)=\#D(\mathbf F_s)$, contrary to Hasse's bound in (1). In particular each residual local $H^1$ at either place above $s$ is zero by the local Euler characteristic and duality.

The exchanged norm to $K$ is $(a_s(A)-\delta-\bar\delta)Q$. Its multiplier is a $p$-unit. Otherwise the characteristic roots modulo $p$ would be $\delta,\bar\delta$ since the norm is $1$. One of $\pi_B,\pi_C$ would then have residual eigenvalue $1$. The argument also covers $\delta=1$. The analogous original norm multiplier $a_s(C)-\delta-\bar\delta$ is a unit by the same test with cyclically permuted curves. The original old point is zero in the $p$-completion, so $N_G U_s=0$.

The invariant Selmer argument of [R2016, §1](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) now works with these units. At both primes above $s$ the residual local cohomology just vanished. At all remaining primes the same unramified restriction and the fixed bad-place conditions apply. There is no global residual torsion over this $p$-extension: any nonzero $p$-group representation in characteristic $p$ has an invariant vector, and residual torsion over $K$ is zero. Thus $\operatorname{Sel}_p(B/L_s)^G=(\mathcal O_K/p)Q$ and $\operatorname{Sel}_p(C/L_s)^G=0$. The latter gives $\operatorname{Sel}_p(C/L_s)=0$. On the former the two vectors $U'_s,\sqrt{-3}U'_s$ have independent norm vectors. Their two regular chains attain the full dimension bound $2p$ from the two-dimensional invariant space. Kummer and Nakayama give the first line of (2), and the unique integral point quotient $\Theta_s$, with zero augmentation. It is rational in the sense of R2016 since these translated points also give a basis after tensoring with the rational CM field.

## The original marked element and integral extraction of its square root

For every nontrivial character $\chi$ of $G$, the two-source height comparison is
$$
  |\Theta_s(\chi)|^2=D_0\,\frac{L_K(\psi_A\chi,1)}{L_K(\psi_C\chi,1)},
       \qquad L_K(\psi_C\chi,1)L'_K(\bar\psi_B\chi,1)\ne0.         \tag{3}
$$
Indeed the exchanged trace is free, so all its character projections are nonzero. The primitive Yuan–Zhang–Zhang comparison of R2016, §§2–4, uses the old maps and the equal normalized local integrals $s/(s-1)^2$. Those calculations for characters ramified at both split places apply without any condition on the residual eigenvalues. The old local characters and signs are the same since $\chi$ has odd order prime to six. The two angular Euler deletions at the trivial character for $C$ are $p$-units by the absence of eigenvalue one. Its original central value is a fixed unit after the fixed exclusions. Therefore its integral Robert array $Z_C^-$ is a unit in the local group ring. The two genuine augmentations for $A$ and $\Theta_s$ vanish. On each nontrivial character (3) compares the original marked $A$ array $Z_A^-$ with $\Theta_s\Theta_s^\dagger Z_C^-$ up to an explicit group ring unit. Here $\dagger$ conjugates the CM coefficients and inverts group elements. The Betti translates, smoothing factors and study Euler units are precisely those in [R2017, §2](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). That section uses the active condition for the original $C$ Euler units, here furnished instead by (1). Fourier inversion, including the augmentation equality, gives
$$
                        (Z_A^-)=(\Theta_s\Theta_s^\dagger).         \tag{4}
$$
This $Z_A^-$ uses the two ray letters pushed to the antidiagonal and the functional on the marked CM component; it is the angular marked element of R2421, with the same deleted conductor factors. Changing the allowed differential units, smoothing or Artin conventions preserves the comparison when the group labels are changed consistently in both realizations.

Complex conjugation on the actual old system gives $cU_s=b\rho U_s$ for a fixed norm-one CM scalar $b$ and a group translate $\rho$. The old-character-line proof in R2017, §1, only uses the downward split orbit and the fixed old maps. Write $cU'_s=HU'_s$ in the full CM group ring. Then $HH^\dagger=1$ by freeness of $U'_s$, hence $H\Theta_s^\dagger=b\rho\Theta_s$. It follows componentwise from (4) and R2421 that
$$
                 (\Theta_s^2)=(\operatorname{Pf}(N_s)^2).          \tag{5}
$$
If a coefficient extension is used for the periods, the equality of ideals descends by faithful flatness. Both displayed generators are integral in $R$ and have zero augmentation. For the Pfaffian this follows because the augmentation has a kernel of rank at least two from the rational points.

Evaluation at $\sigma=\zeta_p$ identifies the augmentation ideal $I$ of $R$ with $\lambda O[\zeta_p]$, $\lambda=\zeta_p-1$. Indeed $I=(\sigma-1)R$, evaluation is onto the indicated ideal, and its kernel on $R$ is generated by the norm, with nonzero augmentation $p$. The coefficient ring is unramified at $p$, so $O[\zeta_p]$ is a DVR. Applying (5) in it gives identical valuations, including simultaneous zero. If the elements are nonzero, the ratio of their values is a unit of this DVR. Lift it along $R\to O[\zeta_p]$; its nonzero residue makes the lift a unit of the local ring $R$. Injectivity on $I$ now gives (2). This uses no square-root choice in a character field.

## Finite primitive groups and the exact generator count

Fix $0<\varepsilon<1/3$ and assume in addition $p>s^{2/3+\varepsilon}$. Every nontrivial $\chi$ at this conductor has nonzero $L_K(\psi_A\chi,1)$ by [R2104](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md): the kernel on the angular group has size at most $(s-1)/p$ and the sign is positive. Hence the actual point projections in (3) are all nonzero. For a chosen primitive specialization set
$$
          m_s=v_\lambda(\Theta_s(\chi)), \qquad
          \mathcal H_\chi=H^2(C_G\otimes^{\rm L}_{R,\chi}O[\zeta_p]),
$$
with $C_G$ the compact usual complex of R2421. The group $\mathcal H_\chi$ is the finite dual usual Selmer group in the corresponding dual CM orientation. Changing the compatible orientation amounts to relabeling the primitive characters. The same finite/singular local comparison as in R2421 applies after the coefficient map: the auxiliary places are residually acyclic, the study extension is unramified (split completely at an inert study prime), and the finite and singular local lattices are free summands with trace-dual bases. There are no local or global exceptional invariant terms after the fixed exclusions. Alternatively dualize the specialized two-term complex by compact Poitou–Tate. Its residual degree-one and degree-two dimensions equal $d$ over the residue field of $O$. Since $\det N_s(\chi)$ is nonzero by (2)–(3), Smith reduction gives
$$
       \operatorname{length}_{O[\zeta_p]}\mathcal H_\chi=2m_s,
       \qquad
       \dim_{O/\mathfrak p}\mathcal H_\chi/\lambda\mathcal H_\chi=d.
                                                                    \tag{6}
$$
Indeed the specialized matrix is alternating of size $d$, with all entries in the maximal ideal. In particular $m_s\ge d/2$. Equivalently $m_s$ is the exact $I$-adic content of the actual $U_s$ measured in the whole free $B$ point lattice on this component: its image belongs to $I^k U'_s$ precisely for $k\le m_s$. Inside the norm-zero lattice $I U'_s$ the corresponding content is $m_s-1$. This shift is necessary. A single $m_s=1$ gives $d=2$ and hence $\Sha(A/\mathbf Q)[p^\infty]=0$. A nonzero but deeper point component gives the weaker lower bound on its length in (6).

In fact $m_s\le(p-1)/2$ on these subquadratic pairs for all sufficiently large $s$. Put $e=(p-1)/2$ and $\tau=\sum_{a=1}^{p-1}(\frac ap)\sigma^a$. On the nontrivial character factors $\tau$ has $\lambda$-valuation $e$ by the quadratic Gauss identity, and $\tau^\dagger\tau=p$ on the norm-zero space. If $m_s\ge e+1$, then $U_s\in\tau I U'_s$ in the full $p$-completed point lattice: the two valuations agree at a split $p$ by the conjugation formula, and on $I$ division by $\tau$ at the primitive character keeps the value in $\lambda O[\zeta_p]$. Consequently $\tau^\dagger U_s/p$ is $p$-integral in that point lattice. Away from $p$ its only possible denominators are the fixed old map denominators. Clearing those once gives an actual nontorsion point over $L_s$. Its canonical height is at most a fixed multiple of $\widehat h(U_s)/p$ by the same Gauss identity and Galois invariance of the height. The original trace has height $\ll ((s-1)/p)^2\log(2s)$: there are a bounded old multiplicity times $(s-1)/p$ conjugate images, each of height $O(\log(2s))$ by the fixed-map and isogeny height bound for the conductor-$s$ CM points. The triangle inequality for the square root of the canonical height gives the stated square of the number of terms. Hence the new height is $O(s^2\log(2s)/p^3)=o(1)$, contradicting the positive lower bound on nontorsion canonical heights of $B$ over $K^{\rm ab}$. This is the quadratic Gauss and Baker–Silverman argument from [the earlier middle-derivative calculation](../notes/2026-12-10-a-nonzero-middle-cyclic-derivative-and-the-simultaneous-lattice-of-the-prime-order-heegner-traces.md), applied to the actual common-target point. In particular the true finite primitive group in (6) has length at most $p-1$.

There are many unconditional instances of (2)–(6). Fix $0<\varepsilon<.67-2/3$ and a residue class $1\bmod 6$ for $s$. Applying the fixed-progression large-factor argument in [the split acyclic conductors, first counting section](../notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md) to this progression gives $\gg X/\log X$ pairs with $s\le X$, $p>X^{.67}$, and $\gg X^{.67}/\log X$ distinct $p$. After discarding small fibers, each retained $p$ has at least $X^{\eta/2}$ conductors for a fixed $\eta>0$. The counting proof there allows any fixed reduced progression; its earlier choice imposing inertia in $K$ served its different modular-curve construction. For the present choice $s$ splits in $K$. The cyclic fields at different conductors for one $p$ are jointly disjoint over $K$ by their private tame inertia. Thus the nonzero actual $B$-point projection and (6) hold in many independent finite fields at the same $p$ and for unbounded $p$.

R2016 already gives the two-source ratio on active conductors, R2104 supplies the primitive analytic nonvanishing, and R2421 gives the alternating angular matrix on regular conductors. The new identification is its unsquared Pfaffian as the ideal of the **actual two-source point quotient** on a full short prime-order orbit. Formula (6) places the exact integral point content and the original residual dimension in the same finite primitive group. The argument has not shown $m_s=1$, or given a uniform upper bound on the original additional directions along this family.

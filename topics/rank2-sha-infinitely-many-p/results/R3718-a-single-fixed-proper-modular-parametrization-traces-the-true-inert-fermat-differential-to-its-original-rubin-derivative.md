# R3718 — A single fixed proper modular parametrization traces the true inert Fermat differential to its original Rubin derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md)。以下保留全部证明正文。

# A single fixed proper modular parametrization traces the true inert Fermat differential to its original Rubin derivative

Let $q=19$ or $37$, $E_0$ the conductor-$27$ elliptic newform quotient attached to $f_0=\eta(3z)^2\eta(9z)^2$, and $p$ a sufficiently large inert prime in $K=\mathbf Q(\sqrt{-3})$. The actual form $\mathcal H_{q,p}$ constructed from the ordinary weight-one branches in the [noncritical projection theorem](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md) is an **overconvergent holomorphic cusp form** of weight two. Its differential has residue zero on *each* supersingular annulus. It defines a unique class on a fixed proper modular curve $X=X_0(N)$, and there is a single fixed morphism $\Phi:X\to E_0$ over $\mathbf Q$ for which
$$
 \Phi_*[\mathcal H_{q,p}\,dQ/Q]
    =-\frac{\deg\Phi}{qc_M}\frac{288\log_p\gamma}{p\delta}
                                   B'_q(0)[\omega_0]
                 \quad\text{in }H^1_{\rm dR}(E_0/\mathbf Q_p)\otimes K_p .       \tag{1}
$$
Here $N$ depends only on $q$, $\omega_0$ is a fixed Néron differential, and $c_M$ is the fixed differential constant of the chosen conductor-$27$ modular parametrization. We use the marking $\delta=\omega-\bar\omega$ and the actual norm-one generator and signed toric derivative of the cited theorem. The coefficient outside $B'_q(0)$ is a $p$-unit for every sufficiently large inert $p$. In particular the trace is in the Hodge line at every such $p$, and it vanishes precisely when the original signed derivative vanishes.

One may also choose a fixed rational combination of tame Hecke correspondences $P_0$ on $X$ so that the overconvergent differential $P_0\mathcal H_{q,p}\,dQ/Q$ has a global overconvergent primitive on the ordinary curve if and only if $B'_q(0)=0$. This formulation uses the full characteristic-zero derivative. The earlier [two-step Cartier and highest-pole computation](../notes/2026-12-07-two-cartier-steps-and-a-fixed-weight-two-test-for-the-original-cubic-derivative.md) treats the first residue digit by a different construction on a special fibre. The maps below are fixed before choosing any study prime and there is no multiplication by $p+1$ in (1).

## The reflected weight family and the first holomorphic jet

Use the notation $C=\chi,\bar\chi$, $G_C(s)=(g_{C,+}(s)+g_{C,-}(s))/2$, and $L_C\ne0$ of the noncritical projection theorem. Thus $G_C(s)$ is an overconvergent family of odd weight $1+s$ on a disc about zero, the mean of the two normalized ordinary branches. At zero $G_C(0)^{[p]}=F_C^{[p]}$. The superscript denotes actual $p$-depletion. Set
$$
     \mathcal T_C(s)=
     (\langle z\rangle^{s}1_{\mathbf Z_p^\times}(z))\star G_C(-s),
$$
where $\star$ is the locally analytic Gauss–Manin action of [Graham–Pilloni–Rodrigues Jacinto, Theorems 1 and 2.11](https://doi.org/10.1112/S0010437X25102479). This is initially a nearly overconvergent family. In their torus weight convention the starting weight is $(1-s;s/2)$; the action changes it by $(2s;-s)$, giving exactly the same weight $(1+s;-s/2)$ as $G_C(s)$. Its $p$-prime Tate coefficient of degree $n$ is $\langle n\rangle^s a_n(G_C(-s))$ and its other coefficients are zero.

In fact $\mathcal T_C(s)$ is overconvergent holomorphic on a smaller weight disc. For every positive integer $t$ in the disc divisible by $p-1$, the operation is $\nabla^t$ on the $p$-depleted row of weight $1-t$. The Bol operator maps overconvergent forms of weight $1-t$ to overconvergent forms of weight $1+t$ with Fourier expansion $\theta^t$, $\theta=Q\,d/dQ$. This is [Coleman, *Classical and overconvergent modular forms*, Proposition 4.3](https://www.wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf). It holds for the overconvergent input at the negative reflected weight. The Bol image and $\nabla^t G_C(-t)^{[p]}$ have the same Tate expansion, and both are in finite nearly holomorphic filtration. The injection of every finite filtered piece into Katz expansions identifies the two; see also the proof of Theorem 7.16 in §7.2.1 in Graham–Pilloni–Rodrigues Jacinto.

For clarity, passage in weight here concerns vanishing in the unipotent frame variable, not a uniform bound for the norms of the Bol operators as $t$ grows. The family before specializing is a single section on a strict frame neighbourhood with coefficients in the affinoid algebra of a small closed disc. More precisely Proposition 5.4 supplies a common output neighbourhood for a fixed input neighbourhood and a fixed locally analytic function space with affinoid coefficients. On a small closed weight disc the functions $1_{\mathbf Z_p^\times}\langle z\rangle^s$ lie in one such space. Propositions 6.5 and the descriptions of the filtration in §6.2–6.3 identify the zero unipotent degree piece with the overconvergent bundle. Locally trivialize the torsor over the graded Hodge frames. Expansion in the unipotent frame coordinate is convergent on a still smaller frame neighbourhood. Its degree-positive coefficients, equivalently its vertical derivative in characteristic zero, vanish at all the indicated integer specializations. Indeed holomorphic overconvergent forms pull back from the graded frames. Shrinking to a strict subneighbourhood for one specialization does not affect that vanishing on the original local connected polydisc: restriction to a smaller open ball is injective on analytic functions. One can work with the standard torsor neighbourhoods of §6.1–6.3 of the cited paper, whose components all meet the Igusa tower. The indicated integers accumulate at zero. The identity principle in the weight variable makes the same coefficients vanish on the weight disc. Descent along the unipotent fibre now gives a section on the graded frame neighbourhood, which is precisely an overconvergent holomorphic family. This argument never restores an Euler direction at $p$.

The following divided difference therefore has a removable singularity at zero within the overconvergent family of weight $1+s$:
$$
                    \frac{G_C(s)^{[p]}-\mathcal T_C(s)}{s}.
$$
Its value at zero, calculated at the Tate curve, has $p$-prime coefficients $2a_n(G'_C(0))-\log_p(n)a_n(F_C)$. By the full Euler-factor identity (3) of the noncritical projection theorem, including the actual factors at three and $q$, this is exactly $L_C K_C$, where
$$
                    K_C=\frac16\sum_{p\nmid Na} C(a_1)\log_p(a/\bar a)Q^{Na}.
$$
Thus $K_C$ is an overconvergent holomorphic cusp form of weight one, killed by $U_p$. Cuspidality also follows directly along the construction: the original families are cuspidal, both finite correspondences in depletion preserve cuspidality, and integral Bol differentiation preserves vanishing at every cusp. The same specialization argument applies at every cusp. All operations building $\mathcal H_{q,p}$ from these two rows are now products and finite tame correspondences on holomorphic forms. Consequently $\mathcal H_{q,p}$ is genuinely holomorphic overconvergent. This conclusion concerns the depleted row; inversion of the missing inert Euler factor would be a different operation.

## All supersingular residues vanish

Choose a fixed $N$ divisible by $27q^2$ and by the bounded tame level of the earlier construction. Its weight-two output has trivial nebentype, so it gives an overconvergent differential $\alpha=\mathcal H_{q,p}\,dQ/Q$ on $Y$, the ordinary part of the compactified modular curve. All cusp residues are zero. The normalized $U=U_p^\circ$ descends to the rigid de Rham cohomology of $Y$. In weight two it is the Verschiebung with $UF=FU=p$ for the relative $p$-Frobenius $F$; take coefficients by scalar extension. Coleman’s Theorem 5.4 identifies the normalized Fourier operator with Ver and Theorem 5.1 gives Frob times Ver in weight parameter zero. Equivalently canonical Frobenius gives $pV_p$ on differentials and $UV_p=1$ at the Tate curve. Nilpotent exact terms do not change the cohomological identity.

The residue sequence for the smooth compact curve gives
$$
 0\longrightarrow H^1_{\rm rig}(X_{\mathbf F_p})
 \longrightarrow H^1_{\rm rig}(Y)
 \xrightarrow{\operatorname{res}}\bigoplus_{x\ {\rm ss}} K_p(-1)
 \longrightarrow H^2_{\rm rig}(X_{\mathbf F_p}),
$$
with descent if the individual points have not been made rational. At each supersingular annulus Frobenius pullback multiplies the residue by $p$ and permutes the ends. This local degree formula is the final step of the proof of Coleman’s Theorem 5.2. At a cusp the Tate parameter likewise has pullback of order $p$, up to a permutation of the cusp labels. Lemma 5.3 gives the joint boundary dimension, the number of cusp and supersingular ends minus one. Thus $U=pF^{-1}$ has slope zero on the entire residue module. Passing through a fine tame cover and taking invariants gives the same statement for the coarse curve. Equivariant passage from overconvergent differentials to this finite-dimensional cohomology and its residues commutes with finite slope decompositions: on the compact model the slope complementary to a finite cutoff has exponentially decaying iterates after the corresponding normalization. Alternatively this is Coleman's description of the parabolic kernel immediately preceding his Theorem 5.2. By (1) of the noncritical projection theorem the whole slope-zero component of $\mathcal H_{q,p}$ vanishes. Hence each geometric annular residue of $\alpha$ vanishes individually. The unique proper class lifting $[\alpha]$ can be viewed in $H^1_{\rm dR}(X/\mathbf Q_p)\otimes K_p$ by smooth proper comparison. On this fixed finite-dimensional space, away from the displayed $f_0^{[3q]}$ class, only slope one for $U$ can remain: the Weil slopes for $F$ on a proper curve are between zero and one, and the preceding theorem excluded every $U$-slope less than one. Thus the complementary proper class, if nonzero, lies in the Frobenius unit-root space.

## One fixed target map

Take a nonconstant modular parametrization $\pi:X_0(27)\to E_0$ over $\mathbf Q$, sending the cusp $\infty$ to the origin, and write $\pi^*\omega_0=c_M f_0\,dQ/Q$. For $d=1,q,q^2$ let $\pi_d$ be its composition with the corresponding degeneracy from $X_0(N)$. Its differential pulls back with factor $d$ and argument $Q^d$. Define the morphism
$$
                         \Phi=q\,\pi_1-a_q(f_0)\pi_q+\pi_{q^2}
$$
by the group law on $E_0$. Since $f_0$ is already depleted at 3, its good Euler polynomial at $q$ gives
$$
                       \Phi^*\omega_0=q c_M f_0^{[3q]}\,dQ/Q.
$$
In particular $\Phi$ is nonconstant and has fixed positive degree. Away from finitely many primes it has good reduction and its proper cohomological trace commutes with Frobenius. All Frobenius slopes of $E_0$ at the inert $p$ are $1/2$, since $a_p(f_0)=0$. The possible complementary Frobenius unit-root class therefore has zero trace. On the displayed class $\Phi_*\Phi^*$ is multiplication by $\deg\Phi$. Combining these facts with the noncritical projection theorem proves (1).

The trace can be tested by any fixed de Rham covector on the two-dimensional $H^1_{\rm dR}(E_0/\mathbf Q)$ taking value one on $[\omega_0]$. Equivalently fix a class of the second kind on $E_0$ pairing to one with $\omega_0$, and cup the proper source class with its pullback. This gives the scalar in (1), by the projection formula, using the same algebraic test at all study primes.

## A global ordinary primitive

The good tame Hecke operators on $H^1_{\rm dR}(X/\mathbf Q)$ separate the $f_0$-isotypic summand from the finitely many other newform systems, with the old copies in that summand left together. Semisimplicity and the rational coefficients of $f_0$ give a fixed polynomial $P_0$ with rational coefficients in finitely many good Hecke correspondences that induces this idempotent on proper cohomology. The correspondences preserve the ordinary locus at each sufficiently large $p$. The $f_0$-isotypic summand is a sum of copies of $H^1(E_0)$, all of slope $1/2$. Consequently
$$
 [P_0\alpha]=-\frac{288\log_p\gamma}{p\delta}B'_q(0)
                              [f_0^{[3q]}\,dQ/Q].
$$
The proper class on the right is nonzero when $B'_q(0)\ne0$, by the trace calculation. When it vanishes the class of $P_0\alpha$ in $H^1_{\rm rig}(Y)$ also vanishes. Since $Y$ is a smooth affine curve, its dagger de Rham complex computes this cohomology. Thus the differential is exact with a single global overconvergent analytic primitive, uniquely determined by giving its value at $\infty$. For value zero its expansion is $\sum_{n\ge1}a_n(P_0\mathcal H_{q,p})Q^n/n$. Conversely the existence of this primitive forces the proper class and the derivative to vanish.

For each fixed finite set of indices, the coefficients before division by $n$ here are, for all large $p$, fixed rational linear combinations of $\log_p W_q(m)$ at finitely many indices independent of $p$: the fixed tame polynomial only uses finitely many indices for each coefficient, and for large $p$ the coordinate norms in those finite shells are $p$-units. This observation does not identify the whole primitive with a rational or algebraic function. Proving that the fixed proper trace in (1) is nonzero for infinitely many inert primes remains open.

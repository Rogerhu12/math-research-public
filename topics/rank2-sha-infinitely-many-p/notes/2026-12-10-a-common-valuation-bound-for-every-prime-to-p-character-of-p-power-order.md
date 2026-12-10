# A common valuation bound for every prime-to-p character of p-power order

Let $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, fix a generator $\Omega_E$ of the original period lattice and fix a sufficiently large inert study prime $p$. Write $k=\mathcal O_K/p$, $s=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$ and $r=2+s$. For any finite-order Hecke character $\theta$ of $K$ of exact order $p^j>1$ and conductor prime to $30p$, set $L=K(\zeta_{p^j})$, $\pi=\zeta_{p^j}-1$, $v_\pi=\varphi(p^j)v_p$. Then
$$
                 v_\pi\left(L(\psi_E\theta,1)/\Omega_E\right)\ge r.      \tag{1}
$$
All prime divisors of the conductor and all local orders are allowed. In particular $\theta$ can be anticyclotomic, a Dirichlet character pulled back by norm, or neither. The convention for a zero value is $+\infty$. For each fixed $j$ equality is attained by the [two-inert-prime pencil](2026-12-10-the-exact-central-value-valuation-on-the-two-inert-prime-pencil.md).

There is a sharper individual lower bound. Let $S_\theta$ consist of the finite places where $\theta$ is ramified. Put $p^{j_v}=|\theta(I_v)|$, and let $\alpha_v$ be the good arithmetic CM Frobenius on $T_pE$. With any lift of Frobenius at $v$, put
$$
 c_v=\min\{p^{j-j_v},v_\pi(\alpha_v\theta(\operatorname{Fr}_v)-1)\},
 \qquad
 h=\operatorname{rank}_k
     \left(\operatorname{Sel}_p(E/K)\to
                         \bigoplus_{v\in S_\theta} H^1_f(K_v,E[p])\right).
$$
Choose the labeling of the primitive multiplicity factor so its Tate character is $\psi_E\theta$. Conjugating all entries or relabeling the cyclic generator gives the corresponding conjugate value. Then
$$
                 v_\pi\left(L(\psi_E\theta,1)/\Omega_E\right)
                         \ge r+\sum_{v\in S_\theta} c_v-h.             \tag{2}
$$

## Residual conditions and components

Let $D/K$ be the cyclic extension cut out by $\theta$, and $A/K$ the kernel of the relative trace from the degree $p^j$ Weil restriction of $E$ to the degree $p^{j-1}$ subrestriction. The primitive lattice $I=(\sigma^{p^{j-1}}-1)\mathbf Z[\operatorname{Gal}(D/K)]$ gives $A[\pi]\simeq E[p]$, with $\operatorname{End}_K(A)=\mathcal O_L$, as in the two-prime calculation. Its period comparison with $\Omega_E$ works also when $D/K$ is unramified at $p$ without being split: pass to the finite unramified completion of $D$ over $K_p$. Good Néron models commute with this étale extension. On the split model the differential and Betti lattices still both use $I^\vee$. The ratio of the chosen integral lattice generators is a unit after this extension and thus has valuation zero at the original place. This is equivalently computed over the ring obtained by extending the unramified scalars of the DVR $\mathcal O_{L,\pi}$; the trace dual of $I$ is present on both sides. All character conjugates have the same unit comparison. The point torsion and dual point torsion have no $p$-part, already by the unchanged prime-to-$p$ inertia scalar at a prime of bad reduction of $E$.

At the primes outside $S_\theta$, the $\pi$-Kummer condition on the diagonal $E[p]$ is the original finite condition. At $p$ both abelian varieties have good reduction. The generic fiber isomorphism on the finite flat kernels extends over $\mathcal O_{K_p}$ by full faithfulness in absolute ramification degree one, less than $p-1$. For an abelian scheme the integral Kummer image is the flat $H^1$ of the isogeny kernel: the torsor obstruction in $H^1$ of the abelian scheme vanishes over the Henselian ring with finite residue field. This identifies the two conditions without dividing by the unramified extension degree. The other places are good unramified places or old places with zero residual cohomology. The sum of the two original rational signs over $K$ gives $\dim_k\operatorname{Sel}_p(E/K)=r$. Classes zero at every member of $S_\theta$ thus give a subspace of $\operatorname{Sel}_\pi(A/K)$ of dimension $r-h$.

For $v\in S_\theta$ inertia acts on the multiplicity line with character of order $p^{j_v}$. The connected reduction is unipotent by potential good reduction and absence of rational inertia invariants on $V_p A$. Over the strict Henselization the $p$-primary component group is therefore the full invariant torsion and is isomorphic to $\mathcal O_{L,\pi}/\pi^{p^{j-j_v}}$. Frobenius acts there as multiplication by $\alpha_v\theta(\operatorname{Fr}_v)$, so its rational group has length exactly $c_v$. Changing the lift of Frobenius has no effect modulo the displayed power. The dimension of the **original** finite local condition at this place is $h_v=\dim_k E(k_v)[p]$, equal to one when $\alpha_v\equiv1\bmod p$ and zero otherwise. Since $\theta$ has $p$-power order, $c_v\ge h_v$ in every case. In particular $\sum c_v\ge\sum h_v\ge h$.

If the central value is nonzero, Burungale–Flach, Theorem 1.2, gives rank zero and the ideal identity. The residual Selmer subgroup just constructed lies in $\Sha(A/K)[\pi]$. The only possible nonzero $p$-primary component groups are those explicitly computed at $S_\theta$. This yields (2) and hence (1). When using the cohomological character in that theorem, the left hand side is written with the conjugate Hecke character. Its complex-conjugate period differs by a CM unit, and the action of coefficient conjugation on the local scalar does not change $c_v$: $\alpha_v\in K$, $\pi$ is the unique prime over $p$, and the congruence is carried to the conjugate congruence. More generally any generator of the primitive character orbit gives the same lengths, by coefficient-field conjugation and the unit period comparison.

For example, for a primitive Dirichlet character of conductor prime to $30p$ and order $p^j$, automorphic induction converts (1) into the same lower bound for the ordinary twisted central value of $E/\mathbf Q$. A Gauss sum of this character, if present in the modular-symbol normalization, is a $p$-unit: it and its conjugate counterpart are integral and their product is the conductor up to a root of unity. The bound also applies to the anticyclotomic character used at a split prime in the tame theta element. Formula (1) alone does not determine which rational split primes attain the minimum in a prescribed direction.

The period and ideal conventions, including the dual variety, are those of [Burungale–Flach, Definition 1 and Theorem 1.2](https://arxiv.org/pdf/2206.09874).

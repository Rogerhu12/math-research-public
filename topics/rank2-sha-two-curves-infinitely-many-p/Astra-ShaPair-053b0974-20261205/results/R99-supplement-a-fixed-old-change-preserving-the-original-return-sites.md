# An old change of test preserving the simultaneous Hamilton return sites

Take $d=137,219$, $d_*=\operatorname{lcm}(137,219)=3\cdot73\cdot137$, $q=\lambda\bar\lambda$ any sufficiently large good split prime, $\alpha=\lambda^J$, $U_J=(\mathbf Z[i]/\alpha)^\times$, and $B=\operatorname{Im}\alpha$. As in the R99 self-row supplement, $X_{d,J}(c)=(C/e_d)V_d(x_J(c))$ is the **complete** integral diagonal on $U_J$, $e_{137}=1,e_{219}=-1$. The two rows have augmentation zero and are invariant under inversion. Write $I_J$ for the integral augmentation ideal. Use the Gaussian-return sites of R99, including all the boxes in its cylinder supplement. More explicitly a site admits a presentation
$$
        c=y/x\bmod\alpha,\qquad x,y\text{ units at }\lambda,\quad
        s=Nx+Ny,\quad q\nmid s,\quad 4d_*s\mid B.                 \tag{1}
$$
The argument makes no claim about other accidental zeros of the two original tables.

## Two actual unaveraged tests

For $d=137$ use $\delta_d=3+8i$ of norm 73. For $d=219$ use $\delta_d=11+4i$ of norm 137. Let $r=N\delta_d$, $\gamma=\delta_d/\bar\delta_d$. In particular $dr\mid d_*$. With $F_d$ the original signed one-variable Jacobi section on the doubled Gaussian lattice, form the single fixed section
$$
           \widetilde F_d(z)=F_d(\delta_d z)-F_d(\bar\delta_d z).
$$
Both terms have degree $4dr$ and the same multiplier: for a lattice translation $h$ the Weyl factor uses $4d\overline{\delta_d h}\,\delta_d z=4dr\bar h z$, and the same identity holds with the conjugate. The integral Hermitian space of the pair has form $4dr\,\mathrm{diag}(1,1)$. Multiplication by $\delta_d$ in both entries identifies its *rational* Hermitian space with that of the original self row. The integer lattice and old test are allowed to change. The only rational prime added to the degree of either row already divides $d_*$.

Use the same complete division grid and the same common normalization as for the self row. On the arithmetic lift $z\in(\bar\alpha/\alpha)\mathbf Z[i]$ used in the R99 Gaussian-return proof, multiplication by either $\delta_d$ or $\bar\delta_d$ stays on this lattice and preserves the required degree-normalized Gaussian factor since their norms agree. Thus the arithmetic values on the grid are the actual differences at $\delta_d z$ and $\bar\delta_d z$, with the same row factor. A common unit change of division generator for the new degree reindexes the full grid. Expand the product of the two $\widetilde F_d$'s at $az,caz$ in the complete sum over *all* $a\bmod\alpha$. The two diagonal sums are each $X_{d,J}(c)$; reindex by $\delta_d$ or $\bar\delta_d$ for the cross terms. This gives the following equalities, with $[g]$ denoting group translation:
$$
 \widetilde X_{d,J}(c)
     =2X_{d,J}(c)-X_{d,J}(\gamma c)-X_{d,J}(c/\gamma),\qquad
 \widetilde X_{d,J}=(1-[\gamma])(1-[\gamma^{-1}])X_{d,J}.       \tag{2}
$$
Equivalently these are signed sums of the three original Hamilton evaluations $C V_d(x_J(\cdot))/e_d$ in the first identity. No choice of phases of a new abstract eigenvector enters (2).

Both tests vanish on every site (1). Indeed the two shifted slopes are represented by $(\bar\delta_d x,\delta_d y)$ and $(\delta_d x,\bar\delta_d y)$. Their norm sum is $rs$; hence $4d\,rs\mid B$ and $q\nmid rs$. The one-dimensional return test for the actual original $F_d$ vanishes on both. The argument also follows by applying the return to the section of degree $4drs$ obtained by restricting the new tensor to $(xz,yz)$. It preserves in particular every return site in every prescribed simultaneous box, with exactly the original lengths and levels.

The entries in (2) lie in a fixed finite subset of $\mathbf Z$. Translation by $\gamma$ commutes with both summing over children and pulling back a parent, since its residue is a compatible unit at every level. Consequently the two changed tests satisfy the exact same complete diagonal child identity as the original tests, with coefficients $\lambda+\bar\lambda,-1$ and the same zero root (including the first-level augmentation). This is an assertion about the actual good-prime Hecke recurrence. No equality of the ramified test vectors is asserted.

Nevertheless, unconditionally at every such $q,J$, one has
$$
           2\widetilde X_{d,J}\in I_J^4.                          \tag{3}
$$
Indeed inversion acts by $-1$ on $I_J/I_J^2$, since $[u^{-1}]-1\equiv-([u]-1)$. As $X_{d,J}=X_{d,J}^\#$ has augmentation zero, $2X_{d,J}\in I_J^2$. The two integral factors in (2) lie in $I_J$. Both statements take place in the full integral group ring; they need no sieve or assumption on the two usual primary groups.

These are nonzero test families. At each fixed sufficiently large split $q$, R99's full-tower supplement, last paragraph, uses R49 and R87 to show that each original principal $M_d$ is a nonzero bounded series. Its self-product $M_d(T)M_d((1+T)^{-1}-1)$ is then nonzero at every primitive wild character of sufficiently large conductor. The inflated parent in the exact diagonal stabilization is killed there. Also $\gamma$ is non-torsion in the chosen completion, since different Gaussian prime divisors occur above $r$; its principal unit part has finite nonzero logarithmic valuation. Thus at sufficiently high primitive conductors both difference factors in (2) are nonzero. The fourth-ideal containment and the geometric harmonic boxes consequently hold for actual nonzero complete traces having the same good recurrences. Their conjunction detects no failure of fourth-ideal divisibility in the absence of information fixing the original old test.

## Exact effect of the prescribed sites on one trace map

A separate integral check quantifies what the sites alone impose across levels. Let $S_J$ be all the sites (1). Each is represented by a primitive Gaussian pair of squared norm $\le T=q^{J/2}/(4d_*)$, by removing any common factor. In a given residue fibre modulo $\lambda^k$, two distinct sites have $xy'-yx'\ne0$ divisible by $\lambda^k$. Their chordal distance in $\mathbf P^1(\mathbf C)$ is therefore at least $q^{k/2}/T$, since it is the determinant absolute value divided by the product of the vector norms. The normalized spherical area of a chordal ball of radius $r\le1$ is $r^2$. If the separation exceeds one at most one point occurs; otherwise disjoint open balls of half the stated radius show that each fibre contains at most
$$
                   \max(1,4T^2/q^k)
$$
sites. For $k=J-1$, $J\ge2$, the union of $S_J,gS_J,g^{-1}S_J$ for any unit $g$ thus uses at most $3\max(1,q/(4d_*^2))<q$ children of any parent for $q\ge5$. Each parent has an allowed child. Put its prescribed integral parent mass on one such child and put zero on all the other children. This gives an integral right inverse to child summation on the submodule of functions whose centered second $g$-difference vanishes at all of $S_J$. The map preserves total mass. Applying it at each level to $(\lambda+\bar\lambda)Q_{J-1}-\operatorname{Inf}Q_{J-2}$ imposes precisely the original child law and all these zero second differences on integer lifts of any given two augmentation-zero coarse layers. When the coarse inputs are invariant under inversion one may impose the same symmetry over $\mathbf Z_q$ by averaging with inversion, since $S_J$ is inversion-stable and $q$ is odd. This right inverse places no uniform house bound on its lifts. Formula (2) provides the separate actual Hamilton example with bounded entries and fixed geometric source.

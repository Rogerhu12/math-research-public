# R6. The exact obstruction to uniform height contraction at the first augmentation step

**Status: proved.** This is an exact limitation of uniform height bounds from augmentation depth alone, not a vanishing theorem for the original arithmetic class.

Let $p$ be an odd prime, let $O=\mathbf Z[\zeta_p]$, and put $\pi=\zeta_p-1$, $e=p-1$. Suppose $P$ is a torsion-free $O$-module and $S\in\pi^rP$, $0\le r\le e$. A nonzero element $B\in O$ makes $BS/p$ a point of $P$ for all such $P,S$ if and only if $B/p=a/\pi^r$ with $a\in O$. Necessity follows on taking $P=O$ and $S=\pi^r$. Sufficiency follows by multiplication. In a real Néron–Tate space with unitary $C_p$-action, the squared height bound for this operator, uniform over spectral weights on the faithful subspace, has factor $\max_t|\sigma_t(B/p)|^2$, where $\sigma_t(\zeta_p)=\zeta_p^t$. Each conjugate pair is a real isotypic plane, so a uniform bound for unspecified weights must allow weights concentrated on any one pair.

The genuine [height bound for the original near-midpoint circle classes](../../../rank2-sha-infinitely-many-p/results/R1082-a-height-bound-for-independence-in-sha-of-near-midpoint-original-circle-classes.md) handles a deep augmentation in its own prime cyclic layer by a balanced quadratic Gauss operator. The proposition below determines the exact best factor at smaller depth when one knows only integrality and allows arbitrary weights.

**Proposition.**

If
$$
                        p^r<2^{(p-1)/2},
$$
then among nonzero admissible multipliers the best uniform height factor in the preceding paragraph is **exactly one**, attained already by $B=p$. This includes $r=1$ for every prime $p\ge7$.

Indeed write $B/p=a/\pi^r$, $a\in O$, and take $a\ne0$. Let $F=\mathbf Q(\zeta_p)^+$, $d=(p-1)/2$. If every complex conjugate of $B/p$ has absolute value strictly less than one, both elements
$$
             A=a\bar a,\qquad C=(\pi\bar\pi)^r-a\bar a
$$
are totally positive algebraic integers in $F$. Their norms are positive rational integers. Multiplying the real inequalities $A_t+C_t\ge2\sqrt{A_tC_t}$ over all $d$ real places gives
$$
        p^r=N_{F/\mathbf Q}((\pi\bar\pi)^r)
             \ge2^d\sqrt{N_F(A)N_F(C)}\ge 2^d,
$$
a contradiction. Thus $\max|B_t|/p\ge1$. If the maximum equals one, equality at a single embedding forces $(\pi\bar\pi)^r-a\bar a=0$ as an algebraic number. Then $|N_{\mathbf Q(\zeta_p)/\mathbf Q}(a)|=p^r$, and total ramification at $p$ gives $(a)=(\pi)^r$. It follows that $a/\pi^r$ is a unit with all conjugates on the unit circle, hence a root of unity. In particular, at first depth and $p\ge7$, strictly moving a vector by any other admissible uniform operator forces expansion at some archimedean place. The assertion allows arbitrary spectral weights; information about the actual weights of the specified arithmetic point could change a bound for that point.

For completeness, the root-of-unity step uses only integrality: the characteristic polynomials over $\mathbb Q$ of all powers of a unit whose conjugates have absolute value one have integer coefficients bounded by the fixed binomial coefficients. There are finitely many such polynomials and thus finitely many possible roots. Two powers coincide, proving that the unit is a root of unity. Also $p<2^{(p-1)/2}$ for $p\ge7$: it holds at $7$, and the ratio of the right side to the left increases for real $p\ge7$. The excluded multiplier $B=0$ would erase the vector and is not a divisibility test.

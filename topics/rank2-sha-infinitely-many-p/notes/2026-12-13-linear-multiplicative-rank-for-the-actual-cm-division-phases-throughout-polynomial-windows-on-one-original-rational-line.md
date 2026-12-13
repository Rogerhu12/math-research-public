# Linear multiplicative rank for the actual CM division phases throughout polynomial windows on one original rational line

Fix independent original rational points $P,Q$ on $A:y^2=x^3+225$, and write $W_j=P+[j]Q$. For the degree-one split prime $(\pi)$ over $p$ use the actual division phase
$$
                 B_\pi(W_j)=\Psi_\pi(W_j)/\Psi_{\bar\pi}(W_j)
                                      \in K^\times,\qquad
                            K=\mathbf Q(\sqrt{-3}),
$$
with the conjugate normalizations of the [private reduction theorem](2026-12-13-private-primitive-reduction-at-the-residue-level-inside-one-prescribed-rational-congruence-class-and-multiplicative-independence-of-its-actual-division-phase.md). For every fixed real $A_0>0$, on a relative-density-one set of ordinary primes, at both markings, **simultaneously** for all integers $(\log p)^2\le J\le p^{A_0}$ one has
$$
 \operatorname{rank}_{\mathbf Z}
    \langle B_\pi(W_j):J<j\le2J\rangle\bmod\mu_\infty
     \ \ge\ \frac J2-O_{P,Q,A_0}\left(
            \frac{J(\log p)^4}{\sqrt p}+\sqrt{\log p}\right).          \tag{1}
$$
In particular $J=p$ gives at least $p/2-O(\sqrt p(\log p)^4)$ independent genuine phases from the same fixed original rational lattice. Their logarithms at the study prime have the same lower bound on their dimension over the algebraic numbers. For each *fixed* finite family of $m$ rational points pairwise CM-independent modulo torsion, the analogous lower bound on relative density one is $\lceil m/2\rceil$. The rank estimate tolerates unrestricted overlap between opposite signed poles; ruling that overlap out is unnecessary here.

## Distinct one-sided divisors in the moving window

Use the absolute local weights $n_v$ over $K$. At the good exterior places define
$$
   u_{j,v}=
   \begin{cases}
    n_v\ell_v([\pi]W_j),&\operatorname{Ann}_{\mathcal O}(\widetilde W_j)
                                  =(\pi),\\
    0,&\text{otherwise,}
   \end{cases}
   \qquad T_j=\sum_v u_{j,v}.
$$
We may discard fixed old places and the places above $p$. The corresponding negative divisor has entries $u_{j,\bar v}$ since $W_j$ is rational, and the two supports for each $j$ are disjoint. On these places the normalized valuation vector of the actual phase is $u_{j,v}-u_{j,\bar v}$ (taking positive valuation for a zero); if $W_j$ is formal the equal pole orders cancel and the ratio is a local unit.

Uniformly at a given $p,J$, except for $O_{P,Q}(\sqrt{\log p})$ indices in $J<j\le2J$,
$$
                            T_j\gg_{P,Q}pJ^2.                         \tag{2}
$$
For clarity the archimedean contribution to $[\pi]W_j$ is $O(pJ^2/\log p)$ outside those indices. If two of its complex points are within $\exp(-pJ^2/\log p)$ of $O$, the fixed-field height bound for their difference $[\pi(j-j')]Q$ gives $|j-j'|\gg J/\sqrt{\log p}$. This gives the assertion by packing at the two embeddings. Outside the primitive places the finite-place depths cost $O(\hat h(W_j)+\log p+1)=O(J^2+\log p)$. Away from the old and study places, such a positive depth requires $W_j$ already formal, with the same depth. At the two study places the reduced group has no $p$-torsion by the rational three-torsion and Hasse; the extra depth is at most one. At a fixed good-reduction extension of an old place, multiplication by $\pi$ is a formal unit and invertible on the fixed finite reduction group for large $p$, so the same bound by the original height applies. The identity $\hat h([\pi]W_j)=p\hat h(W_j)$ and $\hat h(W_j)\asymp_{P,Q} J^2$ finish (2).

We estimate the total overlap of the **positive** primitive divisors:
$$
          L_{\pi,J}=\sum_v\left(\sum_{J<j\le2J}u_{j,v}
                                  -\max_{J<j\le2J}u_{j,v}\right).
$$
On $X<p\le2X$ and for any integer $J\le C X^{A_0}$ one has
$$
              \sum_\pi L_{\pi,J}
                    \ll_{A_0,P,Q,C} X^{3/2}J^3+XJ\log(2J).          \tag{3}
$$
The same estimate with an absolute constant change holds for the longer prefix $1\le j\le 4J$.

To prove it, work at a place $v$ with at least two nonzero entries. It is a split exterior place above a rational prime $l$: a rational $W_j$ of exact one-sided annihilator cannot have an inert rational residue characteristic, since Frobenius would also kill it by $\bar\pi$. Put $e=\operatorname{ord}([\pi]\widetilde Q)$ in the reduced group, taking $e=1$ if this point is zero. All relevant $j$ lie in one class modulo $e$, and $e\le J$. The residue group is prime to $l$ by the three-torsion and Hasse as above; in particular $l\nmid e$. Let $(m_v)$ be the exact annihilator ideal of the reductions of $P,Q$. Then $(\pi)$ divides $(m_v)$, and $m_v\mid\pi e$. The first assertion holds since a combination has exact annihilator $(\pi)$; the second follows by killing both $[\pi]\widetilde Q$ and $[\pi]\widetilde P=-[j\pi]\widetilde Q$ by $e$. Put $b_v=\min(\ell_v([m_v]P),\ell_v([m_v]Q))$. As $v$ divides neither $(\pi)$ nor $(e)$, the local depths at $[e\pi]P,[e\pi]Q$ have the same minimum $b_v$.

Choose $j_*$ attaining the largest positive depth. If $[e\pi]P$ is strictly shallower than $[e\pi]Q$, every participating $[\pi]W_j$ has depth at most $b_v$, by multiplying by $e$ and the ultrametric inequality. Otherwise $[e\pi]Q$ has depth $b_v$. For $j\ne j_*$ in the participating class the ultrametric inequality and the isometric logarithm give
$$
              \ell_v([\pi]W_j)
                   \le b_v+v_l((j-j_*)/e)\log l.
$$
The number of nonwinning indices is at most $J/e$. Their extra valuation terms sum to at most $2J\log l/(e(l-1))$ by summing the factorial valuations of the positive and negative differences after division by $e$. They vanish for $l>J$. At most two places lie over any rational $l$, so after summing with absolute weights these terms cost $O(J\log(2J))$ per $\pi$.

For the $b_v$ terms recall the [exact-annihilator estimate](2026-12-13-common-denominators-at-all-eisenstein-indices-and-uniform-additive-projective-height-on-two-original-rational-lines-up-to-the-fourth-root-range.md)
$$
                          \sum_{Nm_v\le H}n_v b_v\ll_{P,Q}H^{3/2}.
$$
When $D/2<e\le D$ we have $N m_v\le2XD^2$, and each $v$ can occur for only $O_{A_0,C}(1)$ prime ideals $\pi$ in the whole dyadic interval: all must divide its one fixed $m_v$, whose norm is at most $2XJ^2$. Thus this part of the sum costs $O_{A_0,C}(J X^{3/2}D^2)$ after the factor $J/e$. Sum over the dyadic $D\le2J$ to prove (3).

Take dyadic $J$ and apply (3) to the prefixes just described. Markov's inequality excludes $O(X/(\log X)^4)$ marks per scale to achieve $L_{\pi,J}\ll\sqrt X J^3(\log X)^4$. Using $O_{A_0}(\log X)$ scales gives relative density zero of exceptions. For any intervening window, its loss is at most that of the containing larger prefix, since the sum minus the maximum of nonnegative entries is nondecreasing under adjoining columns. The bound therefore holds simultaneously with the stipulated power range after a fixed factor. Complex conjugation permits both markings at once.

## From positive disjointness to signed multiplicative rank

Discard the $O(\sqrt{\log p})$ exceptional columns in (2) and denote the remaining number by $m$. At each place with a positive entry assign it to a column of largest positive weight, breaking ties arbitrarily. The resulting disjoint sets $S_i$ are contained in the positive support of their respective columns. Define $m$-by-$m$ real matrices
$$
       C_{ij}=T_j^{-1}\sum_{v\in S_i}u_{j,v},\qquad
       D_{ij}=T_j^{-1}\sum_{v\in S_i}u_{j,\bar v}.
$$
The positive matrix has column sums one, and the negative matrix has column sums at most one. The diagonal of $D$ is zero by disjointness of the two primitive supports for each point. The total missing diagonal weight of $C$ is at most $L_{\pi,J}/\min_j T_j$. Consequently
$$
       \operatorname{tr}(C-D)\ge m-O\big(J(\log p)^4/\sqrt p\big),
                 \qquad \|C-D\|_{1\to1}\le2 .
$$
Each eigenvalue has absolute value at most two and the number of nonzero eigenvalues with multiplicity is at most the rank. The trace bound gives (1) for the real rank. The matrix is obtained from the actual signed valuation matrix by local weighting, row aggregation and nonzero column rescaling. Its rank is therefore bounded above by the multiplicative rank modulo roots of unity, as asserted.

For a fixed family of pairwise CM-independent points the same proof uses $T_j\asymp p$ on relative density one by the fixed prime-index theorem. The positive loss is at most the sum of pairwise minima, each $O(\sqrt p(\log p)^2)$ by that theorem. Thus the trace tends to $m$, while the norm bound remains two, which yields the integer lower bound $\lceil m/2\rceil$ for sufficiently large retained primes.

Finally each phase has global norm one by conjugation. At a split study marking a norm-one element of $K^\times$ with zero Iwasawa logarithm is torsion: in $\mathbf Q_p$ it is a power of $p$ times a Teichmüller root, and the equality is algebraic; norm one forces the exponent to be zero. Thus the logarithms of a multiplicatively independent subset are rationally independent. Raising local units to clear residual factors after removing any powers of $p$, the Baker–Brumer theorem gives linear independence over $\overline{\mathbf Q}$. These logarithms are values of the actual division-function phases. To control the original central order one would still have to exhibit a specific nontrivial fixed-endpoint identity involving that logarithmic space.

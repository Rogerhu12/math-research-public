# An unconditional average gcd bound for CM prime multiples of independent original points and additive height for their joint projective readings

Let $A:y^2=x^3+225$ with CM ring $\mathcal O=\mathbf Z[\omega]$ and CM field $K$. Suppose $Q_1,\ldots,Q_r$ are algebraic points independent over $\mathcal O$ modulo torsion, $r\ge2$. They and the endomorphisms are defined over one fixed number field $L$, which we may enlarge to have good reduction everywhere at finite places. Let $\ell_v$ denote the nonnegative local height at a finite place for $(O)$ in a good model, with absolute local weights $n_v=[L_v:\mathbf Q_l]/[L:\mathbf Q]$. Put
$$
       D_{\rm gcd}(\pi)=\sum_{v\nmid\infty}n_v
                           \min_{1\le i\le r}\ell_v([\pi]Q_i).
$$
This is the height of the common denominator, counting the full common depth at every place, in the convention for $(O)$. For the generators of the degree-one split prime ideals of norm $X<p\le2X$, taken once per ideal,
$$
                  \sum_\pi D_{\rm gcd}(\pi)\ll_{A,L,Q_i}X^{1+1/r}.   \tag{1}
$$
Unit associates do not affect these local heights. Thus on relative density one among the split primes,
$$
       D_{\rm gcd}(\pi)\le p^{1/r}(\log p)^2,\qquad
       \sum_{v\nmid\infty}n_v\ell_v([\pi]Q_i)
                 =p\hat h_{(O)}(Q_i)+O_{Q_i}((\log p)^3)             \tag{2}
$$
for each $i$. The first bound and the second estimate can hold at both markings simultaneously. Over the rank-two original rational curve, independent rational points remain independent over $\mathcal O$ modulo torsion: conjugate a CM relation and subtract to extract a rational-integer relation, then use the rational rank. No form of an abc or gcd conjecture is needed. The number-field average here uses the prime CM index and the $2r$ integer directions. For related gcd results over function fields see [Barroero, Capuano and Turchet, *Greatest common divisor results on semiabelian varieties and a conjecture of Silverman*](https://doi.org/10.1007/s40993-023-00494-2).

## The common local depths inject into short genuine relations

Discard for a moment the fixed finite places where every $Q_i$ reduces to $O$. At a remaining place $v$, if the common depth for $\pi$ is positive, every $\widetilde Q_i$ lies in the reduction of $A[\pi]$ as a kernel. At least one reduction is nonzero. The rational prime below $v$ can equal $p$: in the connected case the reduction kernel has no nonidentity geometric point, and otherwise $[\pi]$ is étale there. In every possible case $[\pi]$ is étale at $v$. Moreover there is **at most one prime ideal $(\pi)$** in all the summations having positive common depth at that $v$. Two different prime ideals are comaximal, and their simultaneous kernels on the reduction intersect trivially by Bézout in $\mathcal O$.

Let the maximum common formal congruence at such $v$ be $[\pi]Q_i\equiv O\bmod\mathfrak q^b$ for every $i$. The images of $Q_i$ modulo $\mathfrak q^b$ then belong to the kernel group of $[\pi]$ on that finite ring. Because $[\pi]$ is étale this kernel injects by reduction into its geometric points, of cardinality $p$. This follows equally from the invertible action on the kernel of reduction at each infinitesimal step. Hence the map
$$
            \mathcal O^r\longrightarrow
                 A(\mathcal O_L/\mathfrak q^b),\qquad
            \mathbf c\longmapsto\sum_i[c_i]Q_i
$$
has image of order at most $p$. A box in the $2r$ integer coordinates of $\mathcal O^r$, with side length $C_r X^{1/(2r)}$, has more than $2X$ points. Taking the difference of two points of the same image supplies a nonzero relation $\mathbf c_v$ with
$$
 \max_i|c_{v,i}|\ll_r X^{1/(2r)},\qquad
                 Q(\mathbf c_v):=\sum_i[c_{v,i}]Q_i
                                        \equiv O\bmod\mathfrak q^b.  \tag{3}
$$
All these points $Q(\mathbf c_v)$ are nontorsion by independence. The common local depth costs at most $\ell_v(Q(\mathbf c_v))$. For a fixed vector $\mathbf c$, charge all places choosing it to the finite-place denominator of its single global point. The uniqueness of $(\pi)$ at each $v$ means this charge is incurred only once over the full interval. That denominator is bounded by $\hat h_{(O)}(Q(\mathbf c))+O_A(1)$, since the archimedean Green functions are bounded below. By the quadratic pairing and CM isogeny scaling it is $O_{Q_i}(1+\sum_i|c_i|^2)$. The number of candidate vectors is $O_r(X)$, each of cost $O_{Q_i}(X^{1/r})$. This proves (1) apart from the fixed places. For those places and all sufficiently large $p$ the multiplier is a formal unit, so each contributes the same fixed depth as the original points; their total summed contribution is $O(X/\log X)$. The first assertion of (2) now follows by Markov's inequality on dyadic intervals and the prime ideal theorem. Projecting either exceptional set to rational primes still leaves relative density zero.

## A complex packing bound without an elliptic logarithm estimate

For any nontorsion $Q$ in a fixed number field, any fixed complex embedding and any fixed torsion target $U$, one has
$$
 \sum_{X<N(\pi)\le2X}\max\big(0,-\log\operatorname{dist}([\pi]Q,U)\big)
                                                       \ll_Q X\log(2X). \tag{4}
$$
In fact the same upper bound permits all nonzero Eisenstein integer multipliers in the annulus. To prove it, first observe $\log^+(1/\operatorname{dist}([\beta]Q,O))\ll_Q1+|\beta|^2$ for every nonzero $\beta$. The singularity of the algebraic $x$-coordinate and its fixed-field absolute height give this inequality, since $h(x([\beta]Q))=2|\beta|^2\hat h_{(O)}(Q)+O(1)$. For a fixed torsion target use $[\pi]Q-U$ in the fixed compositum with $U$ to get an individual bound $O_{Q,U}(X)$. If two distinct $\pi,\pi'$ land within $e^{-u}$ of $U$, subtraction gives $\operatorname{dist}([\pi-\pi']Q,O)\le2e^{-u}$ in the translation-invariant metric. Thus the corresponding lattice elements are separated by $\gg_Q\sqrt u$ for $u$ above a fixed constant. Packing disjoint disks inside the Eisenstein disk of radius $O(\sqrt X+\sqrt u)$ bounds their count by $O_Q(1+X/u)$ for $1\le u\ll X$. Integrating the bound proves (4). The finite number of complex embeddings is harmless. Their total contribution to the height at $O$ is $O((\log p)^3)$ on relative density one, again by Markov and the prime ideal theorem. Subtract it from $\hat h_{(O)}([\pi]Q)=p\hat h_{(O)}(Q)$ to obtain the second assertion of (2).

For two original independent points this proves that after dividing their two finite-place denominator ideals by their gcd, **each residual ideal has log norm of order $p$** in absolute height normalization on relative density one. It forces distinct divisibility depths. Common support at unequal depths is allowed, so a claim about disjoint radical support would need a separate control of repeated prime factors.

## Height of the actual independent-center vector

Fix independent original centers $P_1,\ldots,P_r$ and for each a fixed nonempty finite set $\mathcal B_i$ of nonassociate nonzero CM multipliers. Write
$$
 D_i=\left|\bigcup_{a\in\mathcal B_i}[a]^{-1}
                 \operatorname{Supp}(\operatorname{div}_\infty G)\right|.
$$
For just one center include the two fixed baseline rows of the [uniform projective comparison](2026-12-13-uniform-projective-height-for-all-short-cm-multipliers-at-once-and-the-fourth-power-growth-of-their-distinct-pole-divisor.md), with at least one nonzero reference value. This can be ensured by taking a fixed positive multiple of that center. The full naked projective vector of their actual ordinary masses satisfies, on relative density one,
$$
 h\big([m_{[a]P_i}(\pi)]_{i,a}\big)
     = p\sum_i D_i\hat h_{(O)}(P_i)
                        +O_{A,P_i,\mathcal B_i}\big(\sqrt p(\log p)^2\big). \tag{5}
$$
The sum in (5) is unconditional even when the two original independent rational points and all data are kept fixed as $p$ varies.

In detail take $X_i=[\pi]P_i$. At each place put $B_{i,v}=\log^+\max_{a\in\mathcal B_i}|G([a]X_i)|_v$. The sum of these local blocks, with the local weights, is $p\sum_iD_i\hat h_{(O)}(P_i)+O(1)$ by the one-line comparison for each reference-padded block, with all $\mathcal B_i$ fixed. Passing from their sum to their maximum loses a nonnegative amount bounded by $\sum_{i<j}\min(B_{i,v},B_{j,v})$. At infinity this is $O((\log p)^3)$ on relative density one by (4) on the finitely many fixed pole targets. At finite places the fixed rational function comparison bounds $B_{i,v}$ by
$$
 \sum_{T\in\mathcal U_i}\ell_v(X_i-T)+O_v(1),\qquad
             \mathcal U_i=\bigcup_{a\in\mathcal B_i}[a]^{-1}\mathcal D,
$$
with $O_v(1)=0$ outside a fixed set. Choose one fixed integer $M$ killing all these pole sections. Multiplication by $M$ does not decrease the finite-place depth in a good formal group, so every summand is bounded by $\ell_v([\pi M]P_i)$. Hence the finite-place losses are bounded by a fixed multiple of the pairwise gcd heights for the independent pairs $[M]P_i,[M]P_j$, plus $O(1)$. By (1) with $r=2$, their sum is $O(\sqrt p(\log p)^2)$ outside relative density zero. Finally subtract the actual reference readings multiplied by $\lambda_\pi=\bar\pi t_f(\pi)$ at height cost $O(1+\log p)$, and remove the reference coordinate using the two baseline rows at the same cost, exactly as in the uniform projective comparison. This proves (5). In this fixed finite family all translated measures are integral away from finitely many primes, so the formula concerns actual ordinary mass coordinates there.

The independent-point common denominators in (1) are attached to CM Frobenius multiples, whereas the unshifted primitive source has zero unit mass at every study prime. An application to the usual primary would need an identity or inequality constraining its logarithmic second moment by these common denominators.

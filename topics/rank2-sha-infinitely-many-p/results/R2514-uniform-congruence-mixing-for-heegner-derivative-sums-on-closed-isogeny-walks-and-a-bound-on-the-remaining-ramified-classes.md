# R2514 — Uniform congruence mixing for Heegner derivative sums on closed isogeny walks and a bound on the remaining ramified classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-uniform-congruence-mixing-for-heegner-derivative-sums-on-closed-isogeny-walks-and-a-bound-on-the-remaining-ramified-classes.md)。以下保留全部证明正文。

# Uniform congruence mixing for Heegner derivative sums on closed isogeny walks and a bound on the remaining ramified classes

Use $E:y^2=x^3+225$ and all the data of [the fixed split-prime cyclic norm theorem](../notes/2026-12-12-unit-heegner-derivative-norms-on-cyclic-groups-of-unbounded-study-prime-power-order-at-one-fixed-split-ideal-prime.md). Thus the study prime $p$ is sufficiently large with $p\nmid\#E(\mathbf F_{p^2})$, $m\ge1$, and the two actual conductors $q,r$ are inert in the target CM field and $-1\bmod p^m$. The initial marked primes consist of $b$ ramified primes, one extra ramified prime, and $2n$ horizontal split primes. The fixed good edge prime $\ell\ge7$ has square residue classes modulo $q,r$; the uniform choice $\ell=7$ remains possible across $p,m$ by taking $q,r\equiv1\bmod28$.

There is an **absolute integer $C$**, independent of $p,m,q,r,\ell,b,n$, such that for every sufficiently large $a$ all the exact order, unit norm and saturated regular-module conclusions of the preceding theorem hold for maximal fields $F$ having at most $C$ ramified rational primes beyond the prescribed ones. In particular, write $A\simeq C_2^b$ for the marked ramified subgroup and $s$ for the ideal class above the same fixed $\ell$. The order of $s$ modulo $A$ is $2p^a$. Then
$$
         [\operatorname{Cl}(F)[2]:A\times\langle s^{p^a}\rangle]
                                                                \le 2^C.             \tag{1}
$$
The complete norm over $A\times\langle s^2\rangle$ of the physical two-prime Heegner derivative has a unit reading in $W(\mathbf F_{p^2})/p^m$, with the simultaneous translated identity matrix of the preceding result. The order-two quotient in (1) has uniformly bounded rank even as $a$ grows, the edge prime stays fixed, or the study prime varies. The [ordinary Frobenius subgroup theorem with split translates](../notes/2026-12-12-prescribing-the-hilbert-traces-on-complete-ramified-ideal-subgroups-and-boxes-of-split-ideal-translates.md) previously bounded the number of other ramified primes for the ordinary-source Frobenius construction. Here one must combine the sieve with the additive labels on **entire nonbacktracking walks** of unbounded length at a single fixed split prime and Hilbert action of exact growing study-prime-power order.

## Relative spectral bound for the accumulated values

Let $X$ be the fixed finite definite quaternion graph with the refined local frames and terminal conditions used in the fixed split-prime theorem, before adjoining sieve primes. The corresponding parity graph has vertices $C_0\times\{0\}$ and $C_1\times\{1\}$ for the two norm components visited by successive $\ell$-steps, with two labeled copies when the components coincide. It is connected and $(\ell+1)$-regular as proved there. The physical table $f$ takes values in the finite abelian group $V=W_m^{2^{b+2n}}$ and is onto on both parity sides. The marked initial point and all framings are fixed. For a squarefree $d$ supported outside all the fixed primes, enlarge the graph to $X_d$ by full projective frames modulo $d$, and take the corresponding two parity components above those old sides. The maps of directed-edge graphs are covers: at any vertex the kernels of the outgoing isogenies are unchanged by the added frames, and prime-to-$\ell$ frames transport uniquely. The old projective automorphisms modulo scalars are trivial. The fibers are uniform on each side and of the same size on both sides by regularity.

Use normalized counting measure on vertices or directed edges, and write $J_t,J_h$ for isometric pullback from vertices by tail and head. The weighted nonbacktracking transition on the enlarged directed edges for each Fourier component of the two additive sums is
$$
       P_w u(e)=w(y)\frac1\ell\sum_{\substack{\operatorname{tail}(e')=y\\
                                                       e'\ne\bar e}}u(e'),
                    \qquad y=\operatorname{head}(e).
$$
Here $|w(y)|=1$ and $w$ is pulled back from the *old* vertices, with the two alternating characters on their parity sides. The old pullback space on directed edges and its orthogonal complement are invariant under $P_w$ and its adjoint. Indeed both forward and backward averaging commute with pullback under the cover, as does the old multiplier. The analogous notation for old and new vertex spaces refers to all pullbacks and their full orthogonal complement in the indicated parity graph; no assumption of irreducibility of a particular automorphic constituent is involved.

Put $r_0=1/\ell$ and $\rho=2\sqrt\ell/(\ell+1)$. On $J_t g$ the transition is exactly $J_h(wg)$. On the orthogonal complement of $J_t$ it is $-w(y)u(\bar e)/\ell$, since the complete outgoing sum there is zero at every vertex. This part lands orthogonally to $J_h$, and its norm is exactly $r_0$ times the original norm. On the new vertex space the angle between the two vertex pullbacks satisfies
$$
                \|\operatorname{proj}_{J_t} J_h g\|\le \rho\|g\|.                    \tag{2}
$$
Indeed $J_t^*J_h$ is the ordinary adjacency divided by $\ell+1$. On the norm classes the only eigenvalues of absolute value one on the two parity sides are represented by constants and alternating constants, both already old. Every other automorphic component is bounded by $\rho$ by Jacquet–Langlands and Deligne at this good prime, uniformly in $d$. To see this directly on selected components, extend functions by zero to the other norm components; in the coincident-component case separate even and odd under exchanging the parity copies. Orthogonality to the old pullbacks implies orthogonality to each relevant norm-constant vector. Multiplication by $w$ preserves old and new vertex spaces.

For a new edge function write $u=J_t g+u^\perp$ orthogonally; $g$ is new by taking its scalar products with the old vertex functions. After applying one weighted transition to $J_tg$ and then a second, inequality (2) and the exact two singular values from the previous paragraph give norm at most
$$
                   \sqrt{r_0^2+(1-r_0^2)\rho^2}\,\|g\|.
$$
The twice-evolved $u^\perp$ has norm at most $r_0\|u^\perp\|$. Cauchy–Schwarz on these two bounds proves the uniform estimate
$$
        \|P_w^2 u\|\le\sqrt{(1-r_0^2)\rho^2+2r_0^2}\,\|u\|
                              \le\ell^{-1/10}\|u\|\qquad(\ell\ge7).                  \tag{3}
$$
For the last inequality it suffices that $4+2/\ell\le\ell^{4/5}$, which holds starting at seven. The same estimates allow different old unitary weights in the two steps. Thus $h$ steps at even length on the new part save the factor $Q^{-1/20}$, $Q=\ell^h$. The exponent is independent of the old table size and the depth. This uses the spectral bound on the vertex spaces together with the exact nonbacktracking singular-value computation on the edges; a one-step norm bound on the entire new edge space would be false.

## Level of distribution for the discriminant

Let $\mathcal A_h$ be the multiset of closed, cyclically nonbacktracking walks with the prescribed pair of physical sums, old endpoint data and initial point. Give each such walk its discriminant $T^2-4Q$, where the composite endomorphism $\pi$ has norm $Q$ and trace $T$ up to sign. Write $X_h=|\mathcal A_h|$. For even $h$ tending to infinity the finite old graph convergence gives
$$
                                      X_h\gg_{\rm fixed} Q.
$$
This assertion uses no varying-level limit. Let $S$ be the full finite set of fixed primes, including $\ell$ and $2,3,5,p$. For squarefree $d$ prime to $S$,
$$
 \#\{C\in\mathcal A_h:d\mid T(C)^2-4Q\}
   =g(d)X_h+O_{\rm fixed}(Q^{1-1/20}d^3),\qquad
          g(d)=\prod_{\lambda\mid d}\frac{2\lambda}{\lambda^2-1}.                   \tag{4}
$$

Here are details of both terms. Fix starting $d$-frames. For a given old terminal returning to that underlying marked source, the relative projective matrix on each added frame is in the determinant-square class at even $h$. On the relevant norm component the fiber runs over the entire product of the local determinant-square groups: right multiplication by the independent projective special linear groups changes no norm class and is transitive on that fiber. At $\lambda\mid d$ divide by a determinant square root. In $\operatorname{SL}_2(\mathbf F_\lambda)$, exactly $\lambda^2$ matrices have each of traces $2$ and $-2$: after subtracting the scalar, count the zero nilpotent plus the nonzero nilpotents with their common image and kernel a single line. Thus discriminant zero has the displayed fraction, unchanged by projective central signs. The fiber average of the final indicator is exactly $g(d)$ times the original terminal indicator. The condition forbidding reversal of the initial edge at the seam depends only on its old kernel and the old ending edge, so it pulls back as well.

To use (3), decompose in the two finite Fourier characters for the additive coordinates and expose the first incoming edge of the counted path. The old projection of the discriminant endpoint indicator gives $g(d)$ times the exact old count, including its actual finite-length convergence error. Its new part has normalized $L^2$ norm at most one. With fixed starting frames, pointwise evaluation costs at most the square root of the number of directed edges, which is $O_{\rm fixed}(d^{3/2})$ since $|\operatorname{PGL}_2(\mathbf Z/d)|\le d^3$. The possible last unpaired step, choices of first edge, and the prescribed sums at fixed endpoints introduce only fixed factors. One can either use arrival sums and correct by the initial and terminal readings, or use departure sums from the start; those corrections are old multipliers. Apply (3), multiply by the total number of paths $(\ell+1)\ell^{h-1}$ and Fourier invert. This proves the weaker stated error $O_{\rm fixed}(Q^{1-1/20}d^3)$. In particular the unknown mixing rate of the physical labels on the old level is never multiplied by the number of sieve moduli.

## An absolute bound for all unmarked ramification

Use level of distribution $Y=Q^{1/200}$. The sum over squarefree $d\le Y$ of the errors in (4) is $O_{\rm fixed}(Q^{19/20}Y^4)=o(Q/(\log Q)^2)$. The dimension of this sieve is two, uniformly in the fixed set $S$, because $g(\lambda)=2/\lambda+O(\lambda^{-3})$. Removing primes of $S$ decreases the upper dimension product; all primes smaller than seven that could cause small-prime exceptions already lie in $S$. Take a sufficiently large absolute $u$ in the lower-bound fundamental lemma of sieve and set $z=Y^{1/u}$. Its main term is bounded below by a fixed positive multiple of
$$
                    X_h \prod_{\substack{\lambda<z\\ \lambda\notin S}}
                                                  (1-g(\lambda))
                                      \gg_{\rm fixed} Q/(\log Q)^2.
$$
The standard lower weights are supported on squarefree $d\le Y$ and bounded by one in absolute value. This gives the same lower bound for walks having no unprescribed prime $\lambda<z$ dividing $T^2-4Q$. See [Friedlander–Iwaniec, *Opera de Cribro*, fundamental lemma and beta sieve](https://doi.org/10.1090/coll/057) or the [ordinary-source application](../notes/2026-12-12-prescribing-the-hilbert-traces-on-complete-ramified-ideal-subgroups-and-boxes-of-split-ideal-translates.md).

For $\lambda\ge z$, outside $S$, use the integer factorization $(T-2\sqrt Q)(T+2\sqrt Q)$. Both factors are nonzero and have no common prime outside $2\ell$. If $\lambda^2$ divides their product, one factor is a multiple of $\lambda^2$. There are $O(\sqrt Q/z+Q^{1/4})$ such possible integer traces by the interval estimate. The optimal-embedding and class-number bound of the fixed split-prime theorem gives $O_{\rm fixed}(\sqrt Q(\log Q)^2)$ paths per trace, before even imposing the phase restrictions. Hence the entire loss is $o(Q/(\log Q)^2)$. The surviving $\gg_{\rm fixed}Q/(\log Q)^2$ paths have the maximal local embedded order at every unprescribed prime. At the fixed primes the terminal frame prescriptions supply maximality, the desired local types, and the old marking just as in the preceding proof.

The remaining unprescribed prime factors of the fundamental discriminant are all at least $z=Q^{1/(200u)}$. Its absolute value is at most $4Q$, so an absolute integer $C=\lceil201u\rceil+2$ bounds their number for sufficiently large $h$. The thresholds in $h$ may depend on all the fixed data. Taking $h=2p^a$ and imposing the same even-unit and odd-zero matrix conditions on the table gives the exact order of $s$ modulo $A$, the complete unit $p^a$-norm readings, and the saturated regular module, by the preceding theorem.

For the odd fundamental discriminants here genus theory gives $\dim_{\mathbf F_2}\operatorname{Cl}(F)[2]=\omega(|\operatorname{disc}(F)|)-1$. There are $b$ designated ramified primes and the single extra ramified one. Since $s^{p^a}$ adds a further independent involution to $A$, this proves (1). The result bounds the index in the exponent-two subgroup only. In fact the full class-group index is large in this construction. At $2,3,5$ the trace-discriminant valuations are exactly $2v_l(z_l-z_l^{-1})$ as in the endpoint data of the fixed split-prime theorem; everywhere else the endomorphism-order discriminant is fundamental locally. Thus $T^2-4Q=24^2\operatorname{disc}(F)$. As $|T|<2\sqrt Q$ and $\sqrt Q$ is an integer, this gives $|\operatorname{disc}(F)|\gg\sqrt Q$. In particular $h\ll \log |\operatorname{disc}(F)|$ uniformly for $\ell\ge7$. The divisor bound gives $|\operatorname{Cl}(F)[2]|\ll_\epsilon|\operatorname{disc}(F)|^\epsilon$, and Siegel's imaginary quadratic class number lower bound then gives
$$
 [\operatorname{Cl}(F):\operatorname{Cl}(F)[2]\langle s\rangle]
                  \gg_\epsilon|\operatorname{disc}(F)|^{1/2-\epsilon}.
$$
The constant in this last estimate is ineffective, and $\epsilon$ may be adjusted to absorb the logarithm. The bounded residual ramification, despite the exact unit cyclic norm, still leaves these other Hilbert classes to be included for the original rational Sha criterion.

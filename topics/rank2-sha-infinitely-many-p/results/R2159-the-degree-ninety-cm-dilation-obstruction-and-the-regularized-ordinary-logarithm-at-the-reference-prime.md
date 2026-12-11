# R2159 — The degree-ninety CM dilation obstruction and the regularized ordinary logarithm at the reference prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-degree-ninety-cm-dilation-obstruction-and-the-regularized-ordinary-logarithm-at-the-reference-prime.md)。以下保留全部证明正文。

# The degree-ninety CM dilation obstruction and the regularized ordinary logarithm at the reference prime

Let $K=\mathbf Q(\sqrt{-3})$, $\Lambda=\Omega_\infty\mathcal O_K$ and $E=E_1$. Write $V_d$ for the space of holomorphic theta sections of the old symmetric line $\mathcal O_E(dO)$ in the sigma frame; throughout $d$ is a positive even integer. A linear combination is taken over the algebraic numbers in this frame unless specified otherwise. Dilation is the entire function $S(az)$, $0\ne a\in\mathcal O_K$, of degree $dNa$. Use $C=s_{225}\in V_{90}$, $C(0)=0$, and its unit measure $\nu$ on the chosen good ordinary ray. We establish two restrictions on possible finite dilation identities for $C$.

* If the input degrees have no rational factors split in $K$, then $C$ cannot be a finite sum of differences $S_i(a_i z)-S_i(b_i z)$ of sixth-root invariant inputs. Here the $S_i$ may have nonzero values at zero, and all CM scales are permitted.
* In arbitrary even degree, such an identity with all $S_i(0)=0$ is impossible, including scales divisible by the reference prime $19$. More generally an identity with arbitrary values at zero would give an exact algebraic linear form in toric logarithms for the genuine completed ordinary readout. Its known nonzero value at $19$ would then force a nonzero readout for every sufficiently large prime on the strong split ray. This last statement is an implication from an actual identity.

## Different final degrees and different split directions

First suppose all the bare sections have one degree $d$ with no split prime divisor. For nonassociate $a_i\in\mathcal O_K$, the spaces of functions $S_i(a_i z)$ are linearly independent in the following direct-sum sense: $\sum_i S_i(a_i z)=0$ implies all $S_i=0$. Inputs here need not be sixth-root invariant. For a general family organize associates into one summand by rotation of the input.

Separate the final degrees $dNa_i$. Every summand of a given final degree $D$ belongs to the same symmetric rigidified line on $E$ in the sigma frame. Under $z\mapsto z+n\lambda$, $0\ne\lambda\in\Lambda$, its multiplier has absolute value $\exp(D(n^2|\lambda|^2/2+n\operatorname{Re}(z\bar\lambda))/\mathscr A)$, with $\mathscr A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. At any fixed $z$ the largest degree dominates as $n\to+\infty$ unless its grouped section has value zero there. Iteration separates all degrees as actual entire functions.

It remains to treat $Na_i=N$ fixed. Common ideal factors over inert or ramified rational primes are the same for all $a_i$ and can be divided out before arguing, replacing the variable by its common CM multiple. The class number is one. Assume therefore all $\ell^k\Vert N$ are split; each is odd and does not divide $d$. In the theta group of the line of degree $dN$ the group $E[\ell^k]$ has a nondegenerate commutator pairing, since the other factor of $dN$ is prime to $\ell$. In the two CM directions its additive group is $(\mathbf Z/\ell^k)^2$. Its finite Heisenberg representation with the given central character has one irreducible model, the functions on $\mathbf Z/\ell^k$ with translation and modulation in the respective directions. This finite statement also follows by diagonalizing the modulations and letting translations permute their characters simply transitively. The section space decomposes into that model times a multiplicity space. For the different $\ell$ the factors commute, giving the tensor product of their models with a common multiplicity space.

If $r_\ell=v_{\mathfrak l}(a_i)$ at the chosen prime over $\ell$, $\ker[a_i]$ at $\ell$ has translation part of order $\ell^{r_\ell}$ and modulation part of order $\ell^{k-r_\ell}$. The pullback $S_i(a_i z)$ is fixed by the canonical linearization over this kernel. On an odd-order isotropic subgroup the symmetric splitting is unique: two such splittings differ by a character invariant under inversion, hence of order at most two. In the Schrödinger model use the usual symmetric Weyl operators (the half pairing is defined since $\ell$ is odd). On this coordinate isotropic subgroup the pairing between the indicated translation and modulation coordinates is trivial. Its fixed line is therefore
$$
             \mathbf C\cdot{\bf1}_{\ell^{k-r_\ell}\mathbf Z/\ell^k}.
$$
Indeed the modulations impose this support, and the translations are transitive there. The $k+1$ lines have independent spanning indicators by their nested supports of successively distinct sizes. For different $a_i$ modulo units the vector of the $r_\ell$ is different, as their ideals are distinguished by those valuations. The corresponding tensors of these independent indicators are independent even after adjoining arbitrary coefficients in the multiplicity space. Thus each summand vanishes separately. Surjectivity of $[a_i]$ gives $S_i=0$.

In particular within one such bare degree no nonzero sixth-root invariant section lies in the span of any differences of sixth-root invariant sections of that degree, even when the final degrees differ: group an alleged relation by scales modulo units, use the direct-sum assertion, then add the resulting zero coefficient sections. Each difference cancels on adding, leaving the original section.

The same exclusion holds when the bare degrees $d_i$ are different, provided none contains a split prime divisor. The final degree of each term from $d_i$ lies in its class modulo $NK^\times$ in $\mathbf Q_{>0}^\times$. The preceding period-growth separation discards classes different from that of $90$, including both members of every difference in such a class. Take $D$ to be the least common multiple of $90$ and the remaining $d_i$. The norm condition forces equal parity of their valuations at each inert prime. Hence $D/d_i$ and $D/90$ are norms of integral CM elements: inert exponents are even, ramified exponents are unrestricted, and the class number is one. Choose $c_i$ of norm $D/d_i$ and use $f_i(z)=S_i(c_i z)$, and similarly $f_C$ for $C$. All bare degrees are now the same $D$, still free of split prime divisors. The new scales are $a_i/c_i,b_i/c_i$, or $1/c_C$ on the left. Clear all their denominators by a single change of variable. The direct-sum proof and addition of coefficient sections as above give $f_C=0$, a contradiction. For unrestricted bare degrees one can already have literal overlaps $S'(z)=S(az)$ at equal final degree; the no-split hypothesis in this direct-sum argument matters.

## Complete the ordinary logarithm at the reference prime

Fix a good split prime $p$, including $19$. Choose the connected prime $\pi$ and opposite prime $u=\bar\pi$, $q=\pi/u$, $g=q^{-1}$. Let $\mu_S$ be the full bounded ordinary measure with Amice transform $S(\Omega\log(1+T))$. This is defined for every algebraic $S\in V_d$ after clearing a fixed scalar denominator. Indeed the ordinary sigma in the Néron parameter is integral, and each section is a linear combination of $\sigma^d x^a y^b$ with $2a+3b\le d$ and $b=0,1$, integral in that parameter up to fixed denominators. This argument also applies when $p\mid d$. Put $m(S)=\mu_S(\mathbf Z_p^\times)$ and $H(S)=\int_{\mathbf Z_p^\times}\log_p x\,d\mu_S$, with $\log_p p=0$.

Define $T_s:V_d\to V_d$ by the zero-cylinder transform
$$
 (T_s S)(q^s z)=\int_{p^s\mathbf Z_p}\exp(zx/\Omega)d\mu_S(x)
       =p^{-s}\sum_{v\in g^s\Lambda/(\Lambda\cap g^s\Lambda)}
                                      (\mathsf t_v S)(z),               \tag{1}
$$
where $\mathsf t_v S(z)=\exp(-d(z\bar v+|v|^2/2)/\mathscr A)S(z+v)$ in the complex presentation of the algebraic germs. The finite character filter for $p^s\mathbf Z_p$ averages over the connected subgroup $E[\pi^s]$. The displayed $v$ are precisely its special lifts, with $g^s$ of norm one. In the translated germ the logarithmic correction is $-d\bar v/\mathscr A$ and the constant uses the connected torsion sigma frame $\exp(-d|v|^2/(2\mathscr A))$. These are the connected version of [the finite opposite-ray formula](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) and [the connected translation calculation](../notes/2026-12-11-a-fixed-meromorphic-section-measure-and-the-full-two-variable-fourier-kernel-of-the-original-ordinary-logarithm.md). Equivalently for $S=\sigma^d R$ apply the degree-one connected sigma translation $d$ times and translate the rational factor $R$ by the same point, continuing through any meromorphic-coordinate poles. This proves (1) for a general even $d$ without inverting $d$ modulo $p$ or using a nondegenerate polarization Fourier inversion. It uses just the zero-label additive character average. The special torsion frames, logarithmic derivatives and the CM comparison are algebraic in the fixed marked frames.

For clarity the finite sum in (1) is invariant under the degree-$d$ theta shifts of $g^s\Lambda$. On this norm-one rotate of the period lattice the shift cocycle is trivial for even $d$. The shifts on the intersection with $\Lambda$ fix $S$, so the sum is indeed independent of representatives. Substitution $z=g^s w$ gives an ordinary degree-$d$ section on $\Lambda$ as asserted. Formula (1) identifies the measure of $T_sS$ with $[q^{-s}]_*(\mu_S|_{p^s\mathbf Z_p})$. Applying that identity again gives $T_s=T_1^s$.

All complex eigenvalues of $T=T_1$ have absolute value at most $p^{-1/2}$, even for $p\mid d$. Use the Gaussian model norm in $L^2$ with normalized area on the common sublattice $\Lambda\cap g^s\Lambda$, of index $p^s$ in both lattices. Under shifts by $\Lambda$, $\mathsf t_v S$ has character given by the Weil commutator with $v$. Two characters agree exactly when $d(v-v')\in\Lambda$, by the unimodular period pairing. These commuting unitary shifts give orthogonality for distinct characters; every translate has norm $\|S\|$. The quotient of lifts in (1) is cyclic of order $p^s$. Each character occurs at most $p^{v_p(d)}$ times. Cauchy–Schwarz within an equal-character block and orthogonality between blocks give
$$
                         \|T_s S\|_2^2\le p^{v_p(d)-s}\|S\|_2^2 .
$$
The normalized common-lattice norm equals the norm on the original lattice for $S$, and the norm on its rotated lattice for the averaged section. Applying the bound to powers of an eigenvector proves the spectral assertion. In particular $1-T$ is invertible on the algebraic space, and remains so under the marked $p$-adic embedding.

Define the generating series for all shells by
$$
 \begin{split}
 \mathscr M_S(X)&=\sum_{s\ge0}X^s\ \mu_S(p^s\mathbf Z_p^\times),\\
 \mathscr H_S(X)&=\sum_{s\ge0}X^s
                    \int_{p^s\mathbf Z_p^\times}\log_p x\,d\mu_S(x).
 \end{split}
$$
They are rational in $X$, regular at $1$. Indeed their shell coefficients are respectively $m(T^sS)$ and $H(T^sS)+s\log_p(q)m(T^sS)$ by (1). The only denominators needed are powers of $\det(1-XT)$. Moreover $m(S)=S(0)-(TS)(0)$ by the total mass, so
$$
                         \mathscr M_S(1)=S(0).
$$
These values are evaluations of rational continuations; ordinary convergence of the shell sums at $1$ is unnecessary. For every nonzero integral $a\in\mathcal O_K$ the Amice dilation law and a shift of shell indices give
$$
 \mathscr H_{S(a\,\cdot)}(X)=
      X^{v_p(a)}\{\mathscr H_S(X)+\log_p(a)\mathscr M_S(X)\}.
$$
Here $v_p(a)$ is taken in the chosen split embedding. Thus the complete readout satisfies
$$
 \mathscr H_{S(a\,\cdot)}(1)=\mathscr H_S(1)+S(0)\log_p a               \tag{2}
$$
for all these $a$, including nonunits at this prime.

For the genuine $C$, $TC=e_{C,p}C$ by its actual old trace, $C(0)=0$ and $e_{C,p}\ne1$. Consequently $\mathscr H_C(1)=H(C)/(1-e_{C,p})$. At $p=19$ this is nonzero by [the exact fixed-prime curvature calculation](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md): its trivial-tame Mellin branch has linear coefficient of valuation exactly one. Thus (2) excludes every finite expression $C=\sum_i(S_i(a_i z)-S_i(b_i z))$ with $S_i(0)=0$, with no restrictions on their even degrees. If different final degrees occur, the period-growth separation makes the equality an equality in the direct sum of the section spaces; the evaluations on those finitely many summands can be added. One can equally apply the shell generating functions by linearity to the full equality of germs.

With arbitrary masses, such an identity would instead give on every good split study prime
$$
        \frac{H(C)}{1-e_{C,p}}=\sum_i S_i(0)\log_p(a_i/b_i).           \tag{3}
$$
At $19$ the right hand side would therefore be nonzero. At every sufficiently large study prime all the fixed ratios are local units. If the algebraic linear form in (3) vanished there, the $p$-adic analytic subgroup theorem for the torus would put its coefficient vector in the algebraic span of the global multiplicative relations modulo roots of unity among the $a_i/b_i$. Indeed its functional then annihilates the Lie algebra of the connected cyclic closure, as in [the horizontal rigidity criterion](../notes/2026-12-11-horizontal-rigidity-of-algebraic-differential-readings-and-the-independent-logarithms-in-the-actual-ordinary-shell.md). Such relations still annihilate the logarithms at $19$ even if some arguments are nonunits there, since $\log_{19}$ is additive on products also in that case. This contradicts the reference readout. Equation (3) would thus give the usual-primary finiteness criterion for all sufficiently large primes of the strong ray. The algebraic restrictions above and this sufficient condition do not produce such an identity.

# R3274 — Positive traces with moving Fricke marks, a unit in the actual original residual projection, and two separate weights after all fixed moments have stabilized

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-positive-traces-with-moving-fricke-marks-a-unit-in-the-actual-original-residual-projection-and-two-separate-weights-after-all-fixed-moments-have-stabilized.md)。以下保留全部证明正文。

# Positive traces with moving Fricke marks, a unit in the actual original residual projection, and two separate weights after all fixed moments have stabilized

Use the fixed curve $E:y^2=x^3+225$, its conductor $N$, $K=\mathbf Q(\sqrt{-3})$ and the two absolute integral cycles $c,d$ of the [three-path winding theorem](../notes/2026-12-13-the-old-cubic-normalizer-three-integral-winding-paths-and-a-stable-positive-first-moment-for-the-native-cm-base-change-contributions.md). The auxiliary level $M$ is squarefree with all its $m$ prime factors inert in $K$, away from the fixed level and correspondences. If $J$ is *any* subset of these prime factors and $\epsilon_v\in\{\pm1\}$ for $v\in J$, set
$$
          D_{J,\epsilon}=\prod_{v\in J}\frac{1-\epsilon_v W_v}{2}.
$$
It selects the native signs $U_v=\epsilon_v$ there. Let $P$ be any fixed integer polynomial in good Hecke operators away from the level, and set
$$
          Z_{J,\epsilon}(P)=(D_{J,\epsilon}c,P^2 d)_{X_0(NM)}.
$$
Then
$$
          0\le Z_{J,\epsilon}(P)\le C_{N,P},\qquad
                      2^{|J|}Z_{J,\epsilon}(P)\in\mathbf Z,               \tag{1}
$$
uniformly in $M,m,J$ and the signs. This is positivity for the *whole signed intersection*, even in the presence of oldforms at the primes of $N$. In particular any nonzero such moment with a bounded number of observed marks is a $p$-unit at all sufficiently large $p$, uniformly in the moving primes. For an arbitrary fixed good polynomial in place of $P^2$ the absolute bound and the denominator assertion persist.

For the marked native levels in the [two-branch prescription](../notes/2026-12-13-independent-prescription-of-both-entire-finite-sha-groups-on-fixed-cm-quadratic-twists-and-arbitrarily-separated-positive-atoms-at-one-deeply-congruent-native-level.md), let $Q_0$ be its initial marked set and $q,r$ its last two inert primes. Select the prescribed signs on $Q_0$ and the **original residual good Hecke system** of $E$ at the study prime $p$. For $1\le b<a$ and $P(E)\in\mathbf Z_p^\times$, the actual residual component of this partially signed moment is a $p$-unit. If one specifies both last marks as positive, its valuation becomes exactly $2b$; if one specifies both negative, its valuation is zero. In particular this residual coarsening is known to be nonzero even before any other residual systems are summed.

For fixed $p$ there are also genuine examples in which the number of marked primes tends to infinity. At each level two native atoms have nonzero real weight, their designated $p$-adic weights have valuations zero and $2b_n\to\infty$, their good Hecke systems converge to the original $E$, and their ordered sign labels converge coordinate by coordinate to the **same** infinite list. A single subsequence makes every fixed good integral Hecke moment with any finite list of these moving sign coordinates exactly stationary. We do not identify a limit of individual real embeddings with the old form; the assertion about convergence of good eigenvalues uses the distinguished $p$-adic embeddings.

## Local positivity for the complete old blocks

Let $f$ be a normalized primitive form of conductor $n\mid NM$. In its old block at $NM$ the two raw winding functionals on each normalized weight-two translate $u f(uz)$ differ from the native functionals by the factors $1$ and $\kappa(u)$ respectively. The latter is zero for $3\mid u$, with the native quadratic central value understood with its Euler factor at 3 removed. At good $t$ the fixed boundary correction on both cycles is scalar. Old Petersson Gram matrices for these translates factor into the prime-power matrices times an overall positive index and the native Petersson norm. We give the sign of their two-functional contraction explicitly. The underlying orthogonal basis with its holomorphic normalization is given by [Blomer–Milićević, §5, equation (5.6) and the following lemma](https://arxiv.org/pdf/1404.7845).

Fix $\ell$, let $r=v_\ell(NM/n)$, put $D=\mathbf1_{\ell\nmid n}/\ell$, $H=a_\ell(f)/\ell$, and $h=H/(1+D)$. Ignore the overall positive norm and write $f_j=\ell^j f(\ell^j z)$ in this local calculation. The orthogonal vectors and squared norms are
$$
 \begin{array}{c|c}
 f_0&1\\
 f_1-h f_0&1-h^2\\
 f_j-H f_{j-1}+D f_{j-2}\quad (j\ge2)&(1-D^2)(1-h^2).
 \end{array}
$$
Here $|h|<1$ by the local weight-two bounds, including at bad primes, and $0\le D<1$. Each vector contributes the product of its two evaluations divided by the displayed norm.

When $\kappa(\ell)=1$, these evaluations coincide, and the local sum is positive. When $\kappa(\ell)=-1$, the first two contributions are $1,-1$ when present. The contribution of $j\ge2$ is
$$
     (-1)^j\frac{(1+D)^2-H^2}{(1-D^2)(1-h^2)}
                          =(-1)^j\frac{1+D}{1-D}.
$$
Thus the full local factor equals $1$ at $r=0$, zero at odd $r$, and $(1+D)/(1-D)>0$ at even $r\ge2$. For $\ell=3$ the second functional vanishes on all $f_j$ with $j\ge1$. Only the first three terms of the orthogonal basis can contribute. Their partial sum is $1$ at $r=0$, $1/(1+h)$ at $r=1$, and
$$
                       \frac{1}{(1-D)(1+h)}
$$
at $r\ge2$. This too is positive. These are local Gram factors before the positive index of the level change. In particular compensation by negative old packets is unnecessary.

The primitive product $L(f,1)L^{(3)}(f\otimes\kappa,1)$ is nonnegative by Waldspurger with the positive deleted Euler correction at 3. If $f$ misses an auxiliary $v\mid M$, its local exponent difference is one. Without a Fricke selection its contribution is zero by the preceding computation. With a Fricke selection at that $v$ it is still zero: the two evaluation vectors $(1,1)$ and $(1,-1)$ belong to the opposite, Petersson-orthogonal eigenspaces of the old Fricke interchange. Applying a projector to one of the two vectors preserves orthogonality. Consequently all nonzero packets are native at every auxiliary prime. At each such prime the specified $W_v$ is then already a scalar on the entire remaining old block. Hence $D_{J,\epsilon}$ just keeps or deletes these nonnegative packets. The value of $P$ is real and its square preserves nonnegativity. The fixed good polynomial's absolute eigenvalue is bounded independently of $M$ by the weight-two bounds at its finitely many indices. The unsigned absolute whole winding intersection is uniformly bounded by the cited three-path theorem. These facts give the bound (1), and clearing the ordinary Fricke projectors gives its denominator. The same argument with the absolute value of a fixed test proves the last assertion of (1).

## The actual original residual component and two last signs

Apply the two-branch construction with $Q_0$ of size $2s$, $s=\dim\operatorname{Sel}_p(E)$, and depth $a\ge2$. It gives true Selmer zero in both $\kappa$-related initial signed structures. On the last pair $q,r$ it gives the two positive linking entries of valuation $b$ and zero for the two initial structures respectively. Let $e_{\mathfrak m}$ denote the good Hecke idempotent over $\mathbf Z_p$ for the residual traces of $E$, ignoring auxiliary $U_v$. The actual summand is defined by applying this idempotent on compact homology; it commutes with all the selected Fricke operators. Approximation by good Hecke elements or the finite-algebra idempotent decomposition gives the same summand.

After fixing the $Q_0$ signs, the residual part of any nonzero spectral contribution comes from the four characteristic-zero native systems with the four possible last signs. To verify this assertion, systems old at any auxiliary factor have zero contribution by the preceding orthogonality, including after the good residual localization. They can be grouped by their entire good systems since these are scalar on old blocks. At the old primes there is no conductor drop for the given residual representation at sufficiently large $p$. The original inertia type is determined among potentially good types at this fixed conductor for all such $p$ (there are finitely many inertial types and their finite images have order prime to large $p$). A potentially multiplicative lift at a fixed formerly potentially good prime with the same residual inertia is likewise excluded: its semisimplified inertia must be scalar, and after removing that character the Frobenius eigenvalue ratio would be the fixed norm of the prime or its reciprocal modulo $p$. The eigenvalues for the original potentially good representation have the same complex absolute value, excluding this congruence at all sufficiently large $p$. At $p$ the good ordinary distinguished type is forced by the residual finite-flat representation. For each of the four complete choices at the auxiliary primes we are therefore in the native signed deformation problem with ring $\mathbf Z_p$. It supplies exactly one characteristic-zero system at the specified embedding (and its degree-one coefficient completion). This proves the assertion about remaining atoms, using multiplicity one at the native level.

At mixed final signs each of the two initial structures switches just one new prime. The single-relaxation calculation gives residual Selmer dimension one. The finite quotient of its full discrete Selmer group by the divisible subgroup has its elementary factors in pairs by the perfect alternating determinant self-duality at odd $p$. Its divisible corank must therefore be odd, and is precisely one. The native ordinary specialization used in the previous paper gives zero at the complex center. This verifies vanishing of the mixed contributions without comparing any old local root numbers.

Let $\alpha_{++},\alpha_{--}$ denote the true nonzero spectral contributions for the two equal-sign branches. Formula (2) of the cited construction gives $v_p(\alpha_{++})=2b$ and $v_p(\alpha_{--})=0$. Write $P_+,P_-$ for evaluation of $P$ on the corresponding systems. Both reduce to $P(E)$ modulo $p^a$. Thus the actual residual projected moment after fixing $Q_0$ is
$$
               P_+^2\alpha_{++}+P_-^2\alpha_{--}\ \in\mathbf Z_p^\times.  \tag{2}
$$
Its two complete refinements have respectively valuations $2b,0$. In particular (2) concerns the residual projection itself, even though the residual idempotent is not a rational Fricke correspondence of bounded denominator.

There is a complementary consequence on the full positive refinement. Fix $p$ and $P(E)\in\mathbf Z_p^\times$; then $m=2s+2$ is fixed while $a,b$ can grow. By positivity the complete $(+,+)$ signed *whole* moment has a nonzero contribution from the constructed form, so it lies in $(0,C_{N,P}]$ and has denominator dividing $2^m$. Its valuation is consequently at most $\log_p(2^m C_{N,P})$. Once $2b$ exceeds this bound, (2) shows that some **different good residual packet** contributes with valuation at most this bound. Indeed every residual-idempotent summand of this signed intersection is $p$-integral, and otherwise their sum could not have such small valuation. This works after each fixed good test $P^2$ with $P(E)$ a unit. The claim is a statement about a complete residual packet, and does not choose an individual native eigenvalue inside that other packet.

## All fixed finite marked tests on one subsequence

Keep $p$ fixed. At the $n$th stage first choose the initial lists $Q_0$ and then insert $n$ additional pairs of inert primes before the last two slots. Give these additional pairs positive original signs. In the first initial structure arrange their relaxation linking matrix to consist of unit alternating blocks, with all off-block entries zero, using the private-inertia construction in the preceding paper. Its switched Selmer through depth $a$ is still zero; the opposite structure retains its old finite conditions at these slots and also still has zero Selmer. These two updated initial structures are complementary on the now larger initial marked set. The proof using the two independent old rational-point readings for the final pair applies unchanged: the sum in its reciprocity identity simply ranges over all initial positive markers. Thus the final two forms have the groups and weights of (2) for any $1\le b<a$. Fix the ordering of the initial $2s$ signs once, and append all extra positive slots and then the final two slots.

Choose $a_n,b_n\to\infty$ and make the smallest new prime tend to infinity, with $M_n\to1$ in $\widehat{\mathbf Z}$ as in the preceding construction. The two forms have the same sign at every fixed indexed position for all sufficiently large $n$, and their good eigenvalues tend to those of $E$ at each fixed good prime at the selected $p$-adic embeddings. Every fixed test using a finite set of indexed sign positions, any fixed choices of those signs and any fixed integral good Hecke polynomial has bounded absolute value by (1) and denominator dividing the fixed $2^{|J|}$. Consequently it takes values in a finite set along this sequence. There are countably many such tests. Successively choose infinite subsequences on which the successive tests are constant, and take the diagonal subsequence. Each individual test is eventually exactly constant there. For tests without sign conditions the earlier geometric residue-class argument gives eventual constancy on the original sequence already. The genuine positive atoms on the subsequence continue to have valuations $0,2b_n$. Thus all these fixed marked moments and convergence of fixed Hecke coordinates coexist with the asserted separation of the two native weights.

The conclusions give units in both a whole signed trace and a specified residual coarsening, and an explicit mechanism by which a refinement can lose that unit. They allow a growing number of initial marks depending on the original residual Selmer and do not give a bounded-marker finiteness witness for the fixed original curve at infinitely many primes.

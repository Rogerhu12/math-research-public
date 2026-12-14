# The entire primary group of each deep single-inert rank-one twist as a symplectic quotient and a density test for the original curve

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large $p\equiv1\pmod{360}$. Use one ordinary CM line and $D=\mathbf F_p[[S]]$ on the wild anticyclotomic axis. From the [original alternating elementary divisor theorem](2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md) write the nonunit blocks of the residual ordinary differential as
$$
 A=\bigoplus_{i=1}^k\begin{pmatrix}0&S^{b_i}\\-S^{b_i}&0\end{pmatrix},
 \qquad b_1\ge\cdots\ge b_k>0,\qquad B=\sum_i b_i.
$$
Thus $2k=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, and $k\ge1$. The original positive Katz measure has scalar content zero in valuation units and Weierstrass degree $2B$. Put $M=\operatorname{coker} A$ with its perfect alternating linking pairing induced by $A^{-1}$ into $\mathbf F_p((S))/D$. Each elementary block gives two copies of $D/(S^{b_i})$.

Take a good inert rational prime $q$ with $v_p(q+1)=1$ and any nontrivial order-$p$ angular character $\eta$ at $(q)$. Set $\varpi=\zeta_p-1$ and $\mathcal O=\mathbf Z_p[\zeta_p]$. Let $X_q$ be the dual usual Selmer group of its native CM line on the wild anticyclotomic $\mathbf Z_p$-extension. Put $X_{q,\mathrm{fin}}=H^0_{(\varpi,S)}(X_q)$, its maximal finite Iwasawa submodule. Let $\mathcal R_q$ be the cyclotomic height regulator of the rank-one anticyclotomic compact Selmer and its dual, normalized by removing its scalar content. The Weierstrass degree of this regulator is intrinsic under changes by units. Relative densities refer throughout to the good inert primes of the indicated exact depth.

**Single-mark theorem.** The finite Frobenius row of $q$ specifies an element $e_q\in M$ up to compatible coordinates and unit rescaling. With transported row generators these elements have the uniform law, and all cyclic-submodule-invariant predicates have their resulting natural densities. Let $R_q$ be the length of the cyclic module $D e_q$. For every native anticyclotomic character $\nu$ of order $p^t$ satisfying
$$
                              p^{t-1}\ge b_1+1,
 \tag{1}
$$
the primitive negative twist $\psi\eta\nu$ has usual Selmer of corank exactly one. Its entire reduced finite module is, up to the coefficient identification in (1),
$$
                             e_q^\perp/D e_q .
 \tag{2}
$$
In particular, on applying Fan–Wan's rank-one converse and Gross–Zagier–Kolyvagin to the corresponding CM modular factor, the twist has analytic rank one and (2) is the **entire usual finite primary** on that CM component. The old untwisted-in-the-tame-direction genuine positive twist $\psi\nu$ has full finite primary $M$. The identification (2) gives an isomorphism type from compatible graph bases; no pullback morphism between two different modular varieties is needed. The single threshold (1) works for every shallow mark, angular exponent and primitive wild label at the stated order.

The two exact size formulas are
$$
 \begin{split}
  \log_p|\Sha_{\psi\eta\nu}[p^\infty]|&=2(B-R_q),\\
  \lambda(\mathcal R_q)&=2R_q+
                      2\log_p|X_{q,\mathrm{fin}}[\varpi]|.
 \end{split}                                                     \tag{3}
$$
The first line denotes the selected native component, including its full finite $\mathcal O_t$-module structure in (2), where $\mathcal O_t=\mathbf Z_p[\zeta_{p^t}]$. In particular $2R_q\le\lambda(\mathcal R_q)\le2B$. No hypothesis excluding a finite submodule is used. Its correction is a property of the integral rank-one Iwasawa module and can be missed by using a pseudo-isomorphism to compute its residual elementary divisors.

One has
$$
           \Pr(R_q\le u)=p^{-2\sum_i(b_i-u)_+}\qquad(u\ge0).
 \tag{4}
$$
Thus the high-layer finite groups of the **one-prime rank-one twists** alone recover every original $b_i$ from their sizes and frequencies: the largest observed half-length is $B$, then (4) and successive differences recover the multiplicities. Unlike the [two-prime positive-degree distribution](2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md), no independent geometric random variable remains in the finite rank-one $\Sha$ lengths.

There is an upper bound using only the actual regulator. For every $u\ge0$ the relative upper density of marks with $\lambda(\mathcal R_q)\le2u$ is at most the right side of (4). In particular
$$
   \overline{\operatorname{dens}}\{q:\lambda(\mathcal R_q)=0\}
                          \ \le\ p^{-2B}.
 \tag{5}
$$
A lower estimate **strictly exceeding $p^{-4}$** for this upper density at a given study prime would therefore imply $B=1$, $2k=2$ and $\Sha(E/\mathbf Q)[p^\infty]=0$. Equivalently one can restrict to the shallow marks where two fixed independent generators of the original Mordell–Weil lattice have zero finite reductions. Within that density-$p^{-2}$ subfamily a relative upper density strictly above $p^{-2}$ for the unit regulator suffices. This test uses the primitive regulator on the rank-one line, not the product of regulator and torsion characteristic ideal: the latter always has degree $2B$.

## The alternating quotient over the residue power series ring

Use the [finite coefficient graph and local comparison](2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md). Adding a single inert transverse condition borders the old matrix over $D$ by a column $x$ and its negative transpose:
$$
                 C=\begin{pmatrix}A&x\\-x^t&0\end{pmatrix}.
 \tag{6}
$$
Other invertible paired blocks can be removed. The graph construction prescribes $x$ uniformly at any finite precision $D/(S^H)$ by Chebotarev on a free relaxed cohomology basis. The extra cyclotomic condition $v_p(q+1)=1$ is imposed on the Frobenius scalar and leaves the translation action unchanged. We take $e_q=[x]\in M$, which only needs precision $b_1$. Different choices of scalar at the marked local line multiply $e_q$ by a unit and preserve its perpendicular, cyclic module and length.

For completeness consider $C$ over $D$ before specializing a wild character. A vector $(v,c)\in D^{2k}\oplus D$ is in the rational image of $C$ if and only if $c=-x^t A^{-1}v$. In fact a rational preimage is then $(A^{-1}v,0)$, and the choice of the last input coordinate cannot change the formula since $x^t A^{-1}x=0$. Such an integral output exists over a given $v$ exactly when $[v]\in e_q^\perp$. Quotienting by integral images from the first $2k$ inputs passes to $v\bmod A D^{2k}$ and quotienting by the last input further divides by $D e_q$. Thus the torsion submodule of $\operatorname{coker} C$ is (2), and the free rank is one. The linking pairing is perfect, so the perpendicular has index $|D e_q|$ in $M$. This gives length $2(B-R_q)$. Its largest elementary exponent is at most $b_1$ as it is a subquotient of $M$.

Take $H=b_1+1$. At the true wild character of (1) the reductions of the coefficient and the finite local conditions through $\varpi_t^H$, with $\varpi_t=\zeta_{p^t}-1$, agree with (6) over $D/(S^H)$. Choose the generator coordinate corresponding to the given character; another primitive choice gives the usual automorphism. The order-$p$ angular character is trivial at such precision, while its propagated condition at its own place is the transverse line. This is exactly the local comparison proved in the cited graph theorem, including the full/zero ordinary lines at the split study prime. The true native complex is self-dual of odd alternating size. Its corank is at least one by alternation. At precision $H$ the residual graph has just one full truncated factor, with every other factor strictly shorter than $H$. The true module therefore has precisely one free dual factor and all shorter elementary factors prescribed by (2). The original positive comparison with no transverse marks gives $M$ by the same argument and an even matrix of full rank. This proves the assertions on actual Selmer groups. In characteristic zero the rank-one identification by points uses [Fan–Wan, Theorem 1.1, March 2026 preprint](https://arxiv.org/pdf/2304.09806#page=2), as in the [rank-one CM orbit comparison](2026-12-13-every-prescribed-old-residual-line-supports-a-free-anticyclotomic-selmer-module-and-a-point-of-nonzero-cyclotomic-height-at-every-wild-character.md). A pure algebraic corank and reduced finite-group statement precedes that use.

For a uniform element of $(D/(S^{b_i}))^2$ the condition $S^ue_i=0$ has probability $p^{-2(b_i-u)_+}$. Multiplication over the independent paired coordinates proves (4). The maximum and all other allowable length statements follow directly, independent of a change among the nonzero angular exponents.

## The exact correction to the rank-one regulator

Put $L=\mathcal O[[S]]$. Use the [native alternating transverse complex](2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) for $\eta$ on the anticyclotomic axis, with a square odd alternating differential $N$ over $L$. Its terminal module is $X_q$, up to exchange of the two conjugate dual determinations. Indeed the compact local condition at the inert mark is the two-term complex with differential $\eta(\sigma)-1$, identified with the truncation of full local cochains through degree one. It contains all local compact $H^1$ there (torsion) and its discrete dual gives the zero usual condition with all degree-zero invariants retained. The mark splits in the wild tower. At the study primes the two complementary full and zero conditions descend exactly by nonanomalousness and have no extra local degree-zero term. Global invariants vanish. Compact Poitou–Tate therefore gives the usual discrete Selmer dual in degree two. At $\varpi=0$ the complex gives (6) up to invertible blocks and basis changes. This last assertion also follows at all $D/(S^H)$ by the finite graph construction. In particular the generic corank over $L$ is one: at least one maximal even minor is nonzero already over $D$, and the odd alternating determinant vanishes.

Let $w$ be the vector of signed submaximal Pfaffians of $N$. In the regular local UFD $L$ choose their greatest common divisor $g$ and write $w=g v$, with the entries of $v$ having no common height-one divisor. Let $J=(v_i)$, which is either the unit ideal or of finite colength. The kernel of $N$ over $L$ is exactly $Lv$: it spans the kernel generically and its coordinates have no common prime divisor, so a fractional multiplier carrying it into $L^m$ belongs to $L$. At every height-one localization alternating Smith reduction shows that the length of the torsion part of the cokernel is twice the valuation of $g$. Equivalently the maximal nonzero minors generate the ideal of all products $w_iw_j$, since the adjugate of an odd alternating matrix is the outer product of its signed sub-Pfaffians up to a common sign. Thus
$$
                 \operatorname{char}_L((X_q)_{\mathrm{tors}})=(g^2).
 \tag{7}
$$
The native and residual ranks agree, so $\varpi\nmid g$. The greatest common order of the reduced Pfaffian coordinates over $D$ is $B-R_q$: this is half the length of the torsion part in (6), by the same alternating Smith calculation. Put $j_q=\operatorname{length}_D L/(J,\varpi)$. It follows that
$$
                         \lambda(g)=B-R_q-j_q .
 \tag{8}
$$

To identify $j_q$, use the free resolution
$$
       0\longrightarrow L\xrightarrow{v}L^m
          \xrightarrow{N}L^m\longrightarrow X_q\longrightarrow0 .
$$
Dualizing yields $\operatorname{Ext}^2_L(X_q,L)=L/J$. Local duality for the two-dimensional complete regular local ring identifies this Ext group with the Matlis dual of $H^0_{(\varpi,S)}(X_q)$. Reduction of the finite Ext module modulo $\varpi$ is dual to the $\varpi$-kernel on that finite submodule. Consequently $j_q=\log_p|X_{q,\mathrm{fin}}[\varpi]|$. This also shows why a general no-finite-submodule theorem for a torsion Iwasawa module would not settle the issue for this rank-one module. For comparison, the positive-corank result of [Hatley–Lei, Theorem 5.1](https://arxiv.org/pdf/2009.03772#page=11) imposes its admissibility and relative $\Sha$ hypotheses; no such assumption is made here.

At a single shallow mark the [one-shallow derivative identity](2026-12-13-independent-positive-katz-measures-from-one-omitted-inert-prime-and-the-exact-distribution-of-normalized-negative-height-degrees.md), with empty deep support, reads
$$
  \overline{\partial_Y\mathcal L_{\psi\eta}(0,S)}
                    =\overline{E'_q(0)}\,\overline{\mathcal L_\psi(0,S)} .
$$
It uses just the Euler projection and holds irrespective of the rank of the base residual Selmer after the change. The scalar is nonzero. The derivative is therefore nonzero with degree $2B$. Arnold's ordinary anticyclotomic height formula, in [Burungale, §4, equation (4.3)](https://arxiv.org/pdf/1304.4298#page=15), identifies its ideal after inverting $p$ with the torsion characteristic ideal times the rank-one regulator. We use the fixed tame branch at $q$ prime to $p$ and good ordinary split $p$ with $p\nmid h_K=1$. Possible bounded-exponent differences at tame ramified places have zero degree after rationalization. An equality of such rationalized one-variable ideals gives equality of normalized Weierstrass degrees; units after inverting $p$ change an integral generator by a scalar power of $\varpi$ and an integral unit. Base change to the unramified Katz coefficient ring preserves degree. Hence (7)–(8) give $\lambda(\mathcal R_q)=2B-2\lambda(g)=2R_q+2j_q$, as claimed.

Finally, the event $\lambda(\mathcal R_q)\le2u$ is contained in $R_q\le u$ even if variation of the finite submodule has no known natural density. This proves the upper-density bound, including (5). If $R_q=0$, the column in (6) belongs to $A D^{2k}$, whence its residue at $S=0$ vanishes on all old rational residual classes. The same Chebotarev evaluation on the two independent old point classes alone gives relative density $p^{-2}$ for their common zero; this justifies the conditional version following (5). An independent lower density for unit rank-one regulators on the indicated single-prime family has not been proved here. The estimate (5) only gives its upper bound.

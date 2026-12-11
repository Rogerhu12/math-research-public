# Fixed receiving factors with nondivisible Tate–Shafarevich classes of full tower order

Assume the noncyclic second projective field. Use the hypotheses and fixed data of [the principal tower estimate](R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports.md) and [the trace theorem](R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower.md). Thus
$$
 K_m=\mathbf Q(\mathbf P E[p^m]),\quad H_m=K_mF,\quad F=\mathbf Q(\mathbf P E[r^N]),
 \quad \Delta_m=\operatorname{Gal}(K_m/\mathbf Q),\quad
 \Gamma_m=\operatorname{Gal}(K_m/K_1).
$$
Keep one indicated sibling type $W$ of rank $w$ and count multiplicities of $W$. Write $s_m=p^{m-1}$, $n=p+1$, $b=|\Delta_1|w$. For an admissible receiving prime $t$ let $Q_{t,m}$ denote the image of the $p$-finite additive space $X_m^f$ of the trace theorem under the natural map to
$$
   \operatorname{Hom}_{\operatorname{Gal}(F/\mathbf Q)}
      \left(W/p,\ \left(\Sha(H_m,J_t)[p]/p\Sha(H_m,J_t)[p^2]\right)_{\mathfrak m_t}\right).
$$
Here $\mathfrak m_t$ denotes the actual fundamental system. This notation $Q_{t,m}$ is for nondivisible classes, unrelated to the external Mordell–Weil quotient.

**Theorem.** There exist an index $i$ and $p$ distinct **fixed** receiving primes $t_z$ indexed by $\mathbf F_p$, each selectable from a positive-density Chebotarev set, such that for every $m\ge i$ and every pair of distinct chosen primes $t,u$,
$$
          \dim Q_{t,m}+\dim Q_{u,m}
              \ \ge\ b\left(\frac12-\frac3w-\frac4n\right)s_m^3 .          \tag{1}
$$
In particular any one such pair gives an unconditional lower bound of order $s_m^3$ for the indicated nondivisible classes of its product at **every** sufficiently high layer. At each layer all but at most one of the individual receivers attain at least half the bound. At least $p-1$ of the same fixed receivers attain that half bound at infinitely many layers.

More precisely the primes can be chosen so that at each $m\ge i$ all but at most one of them satisfy, simultaneously for **every** $1\ne g\in\Gamma_m$,
$$
       \dim (g-1)^{\lfloor\operatorname{ord}(g)/3\rfloor} Q_{t,m}
                             \ \ge\ (b/20)s_m^3                          \tag{2}
$$
for sufficiently large $p$. These claims involve no alternative with a Mordell–Weil rank and no conjectural finiteness assumption.

## 1. The part coming by corestriction from arbitrarily high levels

Use the groups $X_m$ of additive characters on the chosen multiplicity with ramification allowed at $p,r$ and the finite denominator primes, as in the principal tower estimate. Recall its $U=\varprojlim\Gamma_m$, $R=\mathbf F_p[[U]]$, $R_m=\mathbf F_p[\Gamma_m]$, and the fixed finitely generated left module $L$ with $X_m^\vee=R_m\otimes_R L$. Write $k\ge b/2$ for its rank in §§2–3 there. We use also the spaces $X_m^0\subset X_m$ unramified outside $p$ over $H_m$, and $X_m^f\subset X_m^0$. In particular
$$
        \operatorname{codim}_{X_m^0}X_m^f\le (2b/n)s_m^3                    \tag{3}
$$
by the exact cost at $p$ in §1 of the principal tower estimate. Define
$$
              Y_i=\bigcap_{m\ge i}\operatorname{cor}_{m/i} X_m
                                      \ \subset X_i .
$$
The maps agree with corestriction on the $W$-valued classes over $K_m$ by prime-to-$p$ auxiliary descent and the double coset formula.

We claim
$$
       Y_i\subset X_i^0,\qquad
       \operatorname{codim}_{X_i}Y_i=O(s_i^2),\qquad
              \operatorname{cor}_{m/i}Y_m=Y_i\quad(m\ge i).                 \tag{4}
$$
The last assertion follows by stabilization of descending images at any fixed finite level. For the inclusion, over a denominator prime $\ell$ the residue degrees grow without bound in the tower. Indeed, after at most a quadratic extension, Tate uniformization gives the unramified ratio of the two diagonal characters with Frobenius value $\ell$ in the projective representation. It has infinite order. At $r$ the same residue conclusion holds for infinite projective Frobenius, and otherwise the whole chosen multiplicity has zero local image by the supersingular inertia argument of §1 of the principal tower estimate. Whenever the relative residue degree becomes divisible by $p$, corestriction kills the possible ramification of every additive character at that place. Under reciprocity it tests on the included local units, and all residue units from the smaller field are $p$-th powers upstairs by the finite-field orders. The principal units at these primes are uniquely $p$-divisible. This proves the inclusion, simultaneously at all relevant places for sufficiently high $m$ over the fixed $i$.

For the codimension, the map $L\to R^k$ in §3 of the principal tower estimate gives on duals a map
$$
                      (R_i^\vee)^k\longrightarrow X_i
$$
of cokernel dimension $O(s_i^2)$. Its image consists of universal corestrictions. Here are the transition details. Write $P=\ker(\Gamma_m\to\Gamma_i)$, and $N_P=\sum_{g\in P}g$. The dual of corestriction on $X_i$ is induced by
$$
        R_i\otimes_R L\longrightarrow R_m\otimes_R L,\qquad
                       1\otimes x\longmapsto N_P\otimes x .                 \tag{5}
$$
In the notation of (6) of the principal tower estimate this is transfer on the abelianizations of the kernel groups. For an element $x$ of the lower kernel $K(i)$, take representatives $a$ for $K(i)/K(m)$ and write $xa=a' y_a$, $y_a\in K(m)$. The derivation rule gives
$$
                d y_a=(\bar a')^{-1}(dx+\bar x\,da-da')
$$
at level $m$. Summing cancels the last two terms because $(\bar a')^{-1}\bar x=\bar a^{-1}$ there, leaving $N_P dx$. This proves (5) using the exact multiplicity identification. For a free $R$-module the analogous maps are injections, with surjections on duals. Naturality gives the middle assertion of (4).

## 2. Retaining the residual action

We need a large-rank **trace** of an alternating form, not just a large-rank form. Put $N_0=\Delta_1$, of order $d_0$ prime to $p$. Choose the splitting in §2 of the principal tower estimate for the whole finite group $\operatorname{Gal}(H_1/\mathbf Q)=\operatorname{Gal}(F/\mathbf Q)\times N_0$, possible by the identical finite splitting and compactness argument. Thus $L$ has a semilinear $N_0$ action for conjugation on $U$, and the identification with $X_i^\vee$ is $\Delta_i=\Gamma_i\rtimes N_0$-equivariant. Conjugation on the derivation symbols realizes the actual action. On the auxiliary group the chosen lift acts as already used there, and the $N_0$ lift fixes $F$.

Let $D_R$ be the division ring of fractions of $R$. Both Ore conditions were verified by the common multiple argument of §3 of the principal tower estimate. We use the elementary Ore localization facts that elements can be written as left or right fractions, finitely many denominators on one side can be cleared together, and $R$ embeds since it is a domain. In particular $D_R\otimes_R L$ has dimension $k$ over $D_R$ by the two opposite maps of §3 there. Each element of $N_0$ acts also on $D_R$.

No nonidentity element acts by an inner automorphism of this division ring. Indeed the leading homogeneous symbol for the augmentation filtration of $R$ extends multiplicatively to $D_R^\times$ by taking the quotient of symbols. This is well defined by common denominators and the polynomial associated graded domain of §3 there. Every inner automorphism preserves the symbols since their values commute. But the $N_0$ action on degree one is faithful: on the first congruence layer it is conjugation on trace-zero matrices by the residual projective normalizer.

Consider the skew group ring $\mathcal D=D_R\rtimes N_0$. It is a simple ring. In a nonzero two-sided ideal choose an element of smallest support and normalize the identity coefficient to one by multiplication by units. Commuting with any element of $D_R$ gives smaller support, hence zero. Any other nonzero term would then implement an inner action of its group element, impossible. Every finite-dimensional left module over this ring (dimension over $D_R$) is semisimple, since a $D_R$-linear projection to a submodule may be averaged over $N_0$. There is just one isomorphism type of simple module: different isotypic parts of the left regular module would be two-sided ideals by stability under right multiplications, and any simple module is a quotient of the regular module.

Consequently the module $D_R\otimes_R L$ contains $2q$ independent regular $\mathcal D$-summands, where $2q$ is the largest even integer at most $k/d_0$. In fact the regular module and the given module are sums of the same simple module, so their dimensions suffice for comparison. Choose their generators, clearing denominators on the left individually to obtain elements $e_1,\ldots,e_{2q}\in L$. Their $N_0$-translates remain independent over $D_R$ since each translate is just multiplied by a nonzero scalar in clearing a denominator. We get maps
$$
              \mathbf F_p[\Delta_i]^{2q}\longrightarrow X_i^\vee
$$
sending the identity in each copy to $e_j$ at level $i$, with kernel dimension $O(s_i^2)$. Indeed the full list of $N_0$-translates can first be completed to a maximal independent list over $R$ among a finite generating list enlarged by them. The kernel estimate in §3 of the principal tower estimate applies to that entire list. The maps are equivariant for the full $\Delta_i$ by construction.

## 3. A trace of large rank on $Y_i$

Dualize the maps of §2 and restrict to $Y_i$, obtaining a $\Delta_i$-equivariant map
$$
                 f_i:Y_i\longrightarrow (\mathbf F_p[\Delta_i]^\vee)^{2q}
$$
of cokernel dimension $O(s_i^2)$ by (4). On the right pair the first $q$ copies with the last $q$ copies, using the alternating form given by the sum of the wedges of the corresponding coordinate functionals at every group element. This is nondegenerate and is the $\Delta_i$-trace of the same wedges at the identity alone. Pull back the identity wedges by the map defined on $X_i^0$ and take their trace. On $Y_i$ the rank is at least
$$
                         2q d_0 s_i^3-O(s_i^2).
$$
Indeed restriction of a bilinear form to a subspace loses at most twice the codimension, and pulling back a form from the image does not decrease its rank. Since $2q d_0>k-2d_0$, choose $i$ sufficiently large that this rank is at least
$$
                                (k-3d_0)s_i^3 .                            \tag{6}
$$
Apply the trace theorem at this **one** index $i$. It supplies fixed primes $t_z$ such that every nonzero difference $D_{tu,i}$ on $Y_i$ has at least the rank in (6). All conditions imposed on the receiving primes are now fixed, independently of the higher layers.

## 4. Propagation and nondivisibility

Take a pair $t,u$ as above. Choose vectors $v_1,\ldots,v_h\in Y_i$ giving an invertible matrix for $D_{tu,i}$ on them, with $h\ge(k-3d_0)s_i^3$. This is possible by alternation. Over $K_m$ choose corestriction preimages $v_{j,m}\in Y_m$ by (4), and put $P=\operatorname{Gal}(K_m/K_i)$. By (1) of the trace theorem,
$$
                D_{tu,m}( N_P v_{j,m},v_{l,m})=D_{tu,i}(v_j,v_l).
$$
Here restriction after corestriction is the norm operator. The $h$ norm vectors are therefore independent modulo the radical of $D_{tu,m}$ on $X_m^0$. The map from $\mathbf F_p[P]^h$ to that quotient sending the free generators to the $v_{j,m}$ is injective: its kernel is $P$-stable by invariance, and every nonzero module for the finite $p$-group has a nonzero fixed vector, whereas the fixed vectors of the source are spanned by the norm vectors. Thus
$$
              \operatorname{rank}(D_{tu,m}|X_m^0)
                                     \ge (k-3d_0)s_m^3 .
$$
By (3) the rank after restriction to $X_m^f$ is at least $(k-3d_0-4b/n)s_m^3$. The latter pairing is $B_{t,m}-B_{u,m}$. Each restricted rank is bounded above by $\dim Q_{t,m}$ or $\dim Q_{u,m}$ by the lift obstruction of the trace theorem. This gives (1) since $k\ge b/2$ and $d_0=b/w$. The two assertions about half this bound follow because any two receivers strictly below it at the same level contradict (1).

For (2), all but at most one receiver at each $m$ satisfy the stronger half bound
$$
                     \dim Q_{t,m}\ge (k-3d_0-4b/n)s_m^3/2 .
$$
For $g$ as in (2) put $c=\lfloor\operatorname{ord}(g)/3\rfloor$. On the dual regular module of $\Gamma_m$, the kernel of $(g-1)^c$ has dimension $c s_m^3/\operatorname{ord}(g)$. Hence on $X_m^f$ this kernel has dimension at most $k s_m^3/3+O(s_m^2)$ uniformly, by (5) of the principal tower estimate. On the equivariant quotient $Q_{t,m}$ the kernel dimension is at most the same, since the operator's cokernel surjects onto that of the quotient and kernel and cokernel have equal dimensions. Subtract to get
$$
       \dim(g-1)^c Q_{t,m}
                       \ge (k/6-3d_0/2-2b/n)s_m^3-O(s_m^2).
$$
As $w$ is at least of order $p^{10}$ and $k\ge b/2$, this gives (2) for large $p$ by taking the initial $i$ sufficiently large at the outset.

The proof does not show that the same single receiver attains the half bound at every height. The lower bound for each fixed pair at every height avoids any choice of a new receiving level as $m$ grows.

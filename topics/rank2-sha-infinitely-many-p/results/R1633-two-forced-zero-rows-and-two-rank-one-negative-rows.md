# R1633 — Two forced zero rows and two rank-one negative rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-separating-the-rank-one-and-higher-rank-negative-heegner-rows-by-exact-intervals-and-small-reductions.md)。以下保留全部证明正文。

# Separation of the rank-one and higher-rank negative rows on the actual Heegner rectangles

**Proved.** For $E:y^2=x^3+225$, write $E_d:y^2=x^3-225d^3$ in this note for the twist by $-d$. Put $F_d=\mathbf Q(\sqrt{-d})$. Each of the fields below is split at $2,3,5$. We have
$$
\begin{array}{c|c}
 d&\text{conclusion}\\ \hline
 71,\ 239 & \operatorname{ord}_{s=1}L(E_d,s)=
             \operatorname{rank}E_d(\mathbf Q)=1,\quad\Sha(E_d/\mathbf Q)\text{ finite}\\
 311,\ 1511 & \operatorname{rank}E_d(\mathbf Q)\ge3 .
\end{array}
$$

## Exact intervals and finite-field witnesses

The four $d$ are primes congruent to $7\bmod8$, $2\bmod3$ and $\pm1\bmod5$. The conductor is $24300d^2$ and the sign is $-1$ by quadratic twisting. With $c=\pi/(45d\sqrt3)$, folding the completed integral and using quadratic reciprocity gives
$$
 L'(E_d,1)=2\sum_{n\ge1}\frac{a_n(E)(n/d)}n E_1(cn),
 \qquad E_1(x)=\int_x^\infty e^{-t}\,\frac{dt}t .
$$
In particular the following outward intervals certify the first two claims about the central derivatives:
$$
 27.589<L'(E_{71},1)<27.599,\qquad
 31.210<L'(E_{239},1)<31.225 .
$$

The [interval script](../scripts/certify_original_225_minus_1511_derivative.py) uses exact integral Fourier coefficients from PARI/GP ellan, $1\le n\le M=\min(610d,900000)$, and [the rational interval routines](../scripts/certify_a102_actual_conductor.py). It encloses $\pi$ by Machin's identity and alternating arctangents, $\sqrt3$ by integer square roots, and $e^{-t}$ by Taylor bounds at $t/1024$, reciprocal and repeated squaring. On a mesh interval $[a,b]$ the integral lies between $(e^{-a}-e^{-b})/b$ and $(e^{-a}-e^{-b})/a$. The mesh starts at $2^{-17}$ rounded down to the fixed scale $10^{-80}$; the step ratio is $10001/10000$ rounded up, with last endpoint $120$. Use monotonicity at the two outside mesh nodes for each argument and bound the final integral by $e^{-120}/120$. With $m=M+1$ the omitted Fourier tail is at most $4 e^{-cm}/(cm(1-e^{-c}))$ using $|a_n|\le2n$. This is below $2.1\cdot10^{-8}$ for the two displayed twists. Their rank and finiteness now follow by Gross–Zagier–Kolyvagin. The intervals for the other two twists contain zero; the lower rank bounds below do not infer vanishing numerically.

For $d=1511$ and $d=311$ respectively take these ordered triples of points on $E_d$:
$$
\begin{aligned}
 & (36264,6849363),\
 (9949935/841,22876872420/24389),\
 (23715,3544170);\\
 & (6220,483605),\
 (58779/25,9865542/125),\
 (1278210/361,1330397355/6859).
\end{aligned}
$$
Substitution gives the stated equations. The witnesses $(r,u,\text{row})$ are
$$
\begin{array}{c|ccc}
1511 &(11,1,100)&(23,18,101)&(41,34,111)\\
311 &(11,9,101)&(23,2,011)&(41,28,001).
\end{array}
$$

For $r\equiv2\bmod3$ in the table, $u$ is the unique root modulo $r$ of $x^3-225d^3$. Use the character on the reduced curve given by the quadratic character of $x-u$, recording a nonsquare as $1$. This is a homomorphism into $\mathbf F_2$: the rational function has divisor $2[(u,0)]-2[O]$, or evaluate a secant line at $u$ to see that the product of the three factors is a square. At $O$ use the trivial value and at $(u,0)$ use the square class of $3u^2$ (also obtained from the tangent convention). None of the listed evaluations needs a special value. The row determinants are odd. Since $225d^3$ is not a rational cube there is no rational 2-torsion; thus torsion has zero image, and independence in the free quotient modulo two proves the rank lower bounds.

The reproduced intervals, coordinates and finite-field rows are in [Actions run 48590593182, job 149309082532](https://github.com/Rogerhu12/math-research-public/actions/runs/48590593182/job/149309082532) with the script and parameters above. Output SHA-256: `d7d2995ec911a0c027107b60140f863558fd8cae2bc7ba18f32f576c2cc25333`. The PARI rank search only supplies candidate points; the proof of independence needs only the displayed arithmetic.

## What the distinct negative ranks force on the same quotient

Take a fixed progression divisible by $6\cdot71\cdot239\cdot311\cdot1511$ in the [published comparison](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md). For each of these four fixed fields a fixed nontorsion negative point is locally primitive at the retained conductor, after dropping $O(X^{.99})$ conductors by the height argument of [R1630](../notes/2026-12-10-many-small-quadratic-fields-and-many-independent-conductors-reading-the-same-heegner-scalars.md). This deletion preserves the power multiplicity assertion for $p$. All four Cartan points are nontorsion by [the growing discriminant window](../notes/2026-12-10-nontorsion-of-every-original-cartan-trace-in-a-growing-quadratic-discriminant-window.md).

For $d=311,1511$ the [alternating scalar theorem](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md) forces the entire scalar $c_{F_d,p}$ to vanish at every sufficiently large $p$ because the negative Selmer corank is at least three. Thus all one-prime rational residues at all allowed powers are zero, even outside these families. The genuine Cartan points on the family have **positive finite** uniformizer orders. In particular the simple negative point $(-24,3\sqrt{-1511})$ in R1630 reads a forced zero and cannot itself prove the main infinitude.

For $d=71,239$ the negative Selmer corank is one and its entire Tate–Shafarevich primary is zero for large $p$. The actual first residue on any retained conductor vanishes exactly when the corresponding scalar is a nonunit. There is no rank-forced negative vanishing for these two rows. Nontorsion by itself would have failed to distinguish them from the previous two.


## 补证：The exact negative index and full quadratic primaries

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-negative-rank-correction-and-the-entire-quadratic-primary-over-the-same-dihedral-fields.md)。以下保留全部证明正文。

# The negative rank correction and the entire quadratic primary over the same dihedral fields

**Proved.** Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a large pair $(\ell,p)$ of [R1625](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) and its degree-$p$ cyclic extension $D/K$ with reflection subfield $k$. Let $F$ be any imaginary quadratic field split at $2,3,5$ and inert at $\ell$, of fundamental discriminant $\Delta$ with $|\Delta|\le\ell^{1/3}$. Set $A=E^{(\Delta)}$. Assume $A(\mathbf Q)\to A(\mathbf F_\ell)/p$ is nonzero. Write
$$
 S=\operatorname{Res}_{k/\mathbf Q}A,\qquad H=\ker\operatorname{Tr},\qquad H'=S/A,
$$
and
$$
 T=\Sha(A/\mathbf Q)[p^\infty],\quad B=\Sha(A/k)[p^\infty],
 \quad C=\Sha(H'/\mathbf Q)[p^\infty],\quad V=B/\operatorname{res}T .
$$
Put $r=\operatorname{rank}A(\mathbf Q)$, $d=\operatorname{corank}_{\mathbf Z_p}T$. Then on $p$-completion $A(k)=A(\mathbf Q)$; restriction $T\to B$ is injective. The groups $C,V$ are finite, with $\lambda C\subset V\subset C$, and
$$
 \boxed{\ \dim C[\lambda]=r-1+\dim T[p],\qquad
        \log_p[C:V]=r-1+d,\qquad
        V/\lambda C\simeq T/pT.\ }                                  \tag{1}
$$
The final isomorphism is canonical by trace. All dimensions here are over $\mathbf F_p$ and $\lambda$ is the uniformizer place of R1626. In particular the index is exactly $p^{r-1}$ if and only if the whole original primary of this twist is finite, not necessarily trivial.

## Proof

The augmentation factors of $S$ are the quadratic twists of those in [R1626](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md), with forms corresponding to $\psi_E(\chi_\Delta\circ N_{K/\mathbf Q})\theta$ for nontrivial characters of $\operatorname{Gal}(D/K)$. Their common orbit has a nonvanishing central value by (1) of the [growing discriminant theorem](../notes/2026-12-10-nontorsion-of-every-original-cartan-trace-in-a-growing-quadratic-discriminant-window.md). Hence $H,H'$ have rank zero and finite Tate–Shafarevich group by the rank-zero case of [S.-W. Zhang, *Arithmetic of Shimura curves*, 2010, Theorem 4.3.2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9141-crmnote.pdf#page=16), over $\mathbf Q$. The prime-to-$p$ isogeny induced by $\sqrt{-3}(\sigma-\sigma^{-1})$ and the uniformizer map $q:H\to H'$ are unchanged by quadratic twisting. Their residual module $A[p]$ remains absolutely irreducible by scalar twisting. Therefore $H'(\mathbf Q)$ has order prime to $p$. Since $A(k)/A(\mathbf Q)$ injects into it we obtain the asserted equality of completions, and the exact sequence for $S\to H'$ gives injectivity of restriction on $T$.

The Selmer condition comparison in [R1625](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md) works here without a moving exceptional prime. At the old primes the twist is split, and $p\nmid\Delta$ by the bounds on $p$ and $\Delta$. At $v\mid\Delta$, inertia acts on $A[p]$ through the nontrivial sign, so $H^0$ is zero and then $H^1$ is zero by local duality and Euler characteristic.

At $\ell$ Frobenius changes sign but still has trace zero and square $-\ell$, with the same tame inertia calculation. Thus the new residual Selmer group is the strict kernel of the original localization. The rank-zero quotient has no rational contribution, which gives the first equality in (1).

At the added bad primes $A(\mathbf Q_v)$ has trivial $p$-completion by the same inertia calculation. The local norm quotient is again zero except at $\ell$, where it is one-dimensional and filled by global points. Write $\beta:B\to C$ for the projection and $\alpha:\Sha(H/\mathbf Q)[p^\infty]\to B$ for the inclusion map. The two exactness arguments of [R1627](../notes/2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md) now give
$$
 \ker\beta=\operatorname{res}T,\qquad
 \ker(\operatorname{Tr}:B\to T)=\operatorname{im}\alpha .
$$
Indeed local restriction away from $\ell$ has zero kernel and global reciprocity against the nonzero rational row kills the only remaining localization of a lift. In the second assertion a global lift to $H^1(\mathbf Q,H)$ can be made locally trivial by matching its local norm boundary at $\ell$ with a rational point. Hence $V=\operatorname{im}\beta$ contains $\beta\alpha(\Sha(H)[p^\infty])=\lambda C$ and is finite.

Trace is onto $T$. To see this, $B_{\rm div}=\operatorname{res}T_{\rm div}$ since $V$ is finite and $T$ cofinite. Thus restriction is still injective modulo divisible subgroups. The adjoint map in the perfect finite Cassels–Tate pairings is trace, so trace surjects modulo $T_{\rm div}$. It already contains $pT$ by restriction followed by trace, proving surjectivity. Consequently
$$
             V/\lambda C=B/(\operatorname{res}T+\ker\operatorname{Tr})
                 \simeq T/pT.
$$
Since $\dim T/pT=\dim T[p]-d$ and $|C/\lambda C|=|C[\lambda]|$, this finishes (1).

## The four actual rows

On the family of [R1633](../notes/2026-12-10-separating-the-rank-one-and-higher-rank-negative-heegner-rows-by-exact-intervals-and-small-reductions.md), at $\Delta=-71,-239$ we have $r=1$, $T=0$. Thus $C[\lambda]=0$, whence $C=B=0$. Also $\Sha(A/D)[p^\infty]=0$: split the quadratic extension $D=kK$ into its two signs, and use the rational $3$-isogeny between a $j=0$ curve and its $-3$ twist. Therefore for $M=k,D$ we obtain
$$
 \Sha(E/M)[p^\infty]\ \xrightarrow{\;\sim\;}\ \Sha(E/MF)[p^\infty]
$$
by restriction, since the negative primary is precisely that for $A/M$. The added negative Mordell–Weil summand on $p$-completion is the fixed rational twisted line for $k$ and that line and its CM translate for $D$.

At $\Delta=-311,-1511$ the finite $C$ instead has $\lambda$-torsion dimension at least two and the index is at least $p^2$ solely from the known rational points. These lower bounds coexist on the very same fields with the complete vanishing for the other two negative twists. None of them bounds the index in the untwisted positive factor.

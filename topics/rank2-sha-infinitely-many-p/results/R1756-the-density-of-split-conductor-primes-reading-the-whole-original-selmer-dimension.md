# R1756 — The density of split conductor primes reading the whole original Selmer dimension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-density-of-split-conductor-primes-reading-the-whole-original-selmer-dimension.md)。以下保留全部证明正文。

# The density of split conductor primes reading the whole original Selmer dimension

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be sufficiently large and inert. Put $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $r=\dim_{\mathbf F_p}S$. Fix $a\ge1$. Condition on the rational primes $q$ split in $K$, congruent to $1\bmod p^a$, and with $\alpha=\operatorname{Fr}_q|_V\ne1$. Their absolute density is $p/(2(p^2-1)p^{a-1})$. For these primes the conditional density at which **all** the primitive ring class characters $\theta$ of conductor $q$ and order $p^j$, $1\le j\le a$, have nonzero central value of exact uniformizer-valuation
$$
                 v_{\zeta_{p^j}-1}(L(\psi_E\theta,1)/\Omega_E)=r
$$
is
$$
                     \prod_{i=1}^{r/2}(1-p^{1-2i}).                    \tag{1}
$$
The absolute density of the excluded failures within the conditioning set is $O(p^{-a-1})$ uniformly in $r$. The conditional density of success simultaneously on the **entire** $C_{p^a}^2$ split ray quotient, including the one-sided fields, is at least $(p-4)/(2(p-1))$.

## Distribution of the two governing matrices

Use the [split-prime construction](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md), with $J=[\sqrt{-3}]$. Its cochains have coefficients $\mu_p$ and $\mu_p\otimes\varepsilon_K$, and may all be chosen unramified outside $\Sigma=\{2,3,5,p,\infty\}$. Indeed the residual Selmer cocycles are unramified elsewhere. Their cup on inertia-free places vanishes locally, and at the places in $\Sigma$ the local obstruction vanishes by the local Selmer pairing of the construction. The kernel of global-to-local in degree two with either coefficient vanishes: over $K$ it is dual to the everywhere unramified characters of $p$-power order trivial locally at $\Sigma$, and $h_K=1$. Restriction has degree two prime to $p$. Thus the cochains already exist on the group unramified outside $\Sigma$. In the anticyclotomic direction the ring class character splits at every finite place of $K$ over $\Sigma$: at the inert rational primes the ideals have rational generators, and above $3$ the square of the prime ideal has rational generator, with $p$ odd.

For the simultaneous count, normalize the reduced characters at the selected split prime by the residue symbol $u\mapsto \bar u^{(q-1)/p}$. In the norm direction use the rational residue, and in the anti direction the ratio between conjugates. The local norm-character restrictions at $\Sigma$ are unramified and determined by the Frobenius in
$$
 W=K(\mu_{p^a},\sqrt[p]{2},\sqrt[p]{3},\sqrt[p]{5},\sqrt[p]{p}).
$$
This follows by the $p$th power residue symbol for each fixed rational generator. At $q$, the local pairing of this ramified character with any unramified character is evaluation at Frobenius up to the common reciprocity sign: the given character on residue units is the tame Kummer character of a uniformizer, up to that sign. Changing the generator rescales the corresponding matrix by a unit.

Write $L_0=\mathbf Q(E[p])$. Its group over $K$ is the full nonsplit Cartan $k^\times$, $k=\mathbf F_{p^2}$. Fix the Frobenius on $W$ compatibly with the cyclotomic congruence, and on $L_0$ prescribe any norm-one $\alpha\ne1$. Since $W/K(\mu_p)$ is a $p$-extension and $L_0/K(\mu_p)$ is prime to $p$, the scalar $-1$ on $L_0$ has a lift fixing $W$. As in the governing-field proof, evaluations on $G_{L_0W}$ fill $\operatorname{Hom}_{\mathbf F_p}(S,V)$: restriction is injective on the original residual classes by the central scalar, and a proper evaluation space would admit a nonzero annihilating tuple by the absolutely irreducible rational residual representation (equivalently use both CM scalars and conjugation). Conjugation by an element $h$ of this group changes all evaluations at a representative $\gamma$ of the prescribed Frobenius by $(1-\alpha)x(h)$, up to sign convention. This is an invertible change in $V$. Every evaluation fiber is therefore conjugate to the one where $x(\gamma)=0$ for all $x\in S$. Counting an intrinsic property of primes on that fiber introduces no loss depending on $r$.

On the zero-evaluation fiber the commutators translate the two matrices by all of
$$
         \operatorname{Sym}_r(\mathbf F_p)\oplus\operatorname{Alt}_r(\mathbf F_p).
$$
Indeed with the Weil pairing $e$ the two increments on a pair of different basis vectors are given by $e(v,w)$ and $e(Jv,w)$, up to units and sign. For $v\ne0$ these form independent linear functionals in $w$. On a diagonal the increment on the symmetric part is $-2e(v,w)$. Choosing evaluations supported on the desired basis vectors gives independent translations at every entry, while fixing all earlier finite fields. The cochain matrices are consequently uniform and independent conditional on the fixed $W$-fiber.

For the norm direction it remains to account for a possibly nontrivial unramified local character at $\Sigma$. On the two-step module with action $(u,v)\mapsto(gu,gv+\xi(g)gu)$ there is the invariant perfect symmetric pairing
$$
                ((u,v),(t,w))\longmapsto e(v,t)-e(u,w).
$$
At the good prime $p$ the finite flat models of the two-step torsion and their pairings extend over the unramified integers; full faithfulness for finite flat groups in absolute ramification index one applies. Local finite lifts exist by the isogeny Kummer surjection from points modulo the square to points modulo the first isogeny. The local finite pairing is zero since the flat cup is in $H^2_{\rm fl}(\mathbf Z_p,\mu_p)=0$. The other local conditions are unramified or have zero residual local cohomology. Pair global cochain lifts and subtract the paired local finite lifts. The remaining local terms are the two reversed defect pairings with a minus sign between them. Global reciprocity therefore gives symmetry of the actual obstruction. Its difference from the cochain Frobenius matrix is fixed on each $W$-fiber: the restrictions of $\xi$ at $\Sigma$ are fixed, hence the complete marked local two-step sequences and finite lifts can be kept fixed, while outside $\Sigma$ and $q$ every term is unramified. At $q$ one has zero residual local cohomology on $V$ since $\alpha-1$ is invertible, and the local Frobenius comparison above gives the cochain evaluation. This proves that the true symmetric matrix is a fixed translate times a unit. The anti obstruction has no local correction at the old places. Both actual matrices thus have the stated joint distribution.

## Translating the count to central values

For a primitive trace factor the residual Selmer dimension is $r$ per CM component, with no conductor Tamagawa contribution as $\alpha-1$ is invertible. The first obstruction is independent, up to a nonzero scalar, of the chosen lift of the reduced character to any of the indicated exact orders. Its nonsingularity is equivalent to exact central valuation $r$. In the nonsingular case this is the [primitive trace-kernel and CM ideal calculation](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md). Conversely a nonzero central value implies rank zero and finite primary, and the same ideal identity computes its valuation by its length. A nontrivial residual class lifting one further layer then increases that length strictly above $r$. If the central value vanishes the reading fails by definition.

The number of invertible alternating forms in even dimension $r$ divided by the number of alternating forms is (1), using $|\operatorname{GL}_r|/|\operatorname{Sp}_r|$. The norm-one Cartan has order $p+1$ and $p$ allowed nonidentity elements; adjoining $\mu_{p^a}$ adds degree $p^{a-1}$, giving the claimed absolute density. In particular $1-\prod_i(1-p^{1-2i})\le p/(p^2-1)$.

For the full pencil the two pure axes have singularity probabilities bounded by $1/(p-1)$ and $p/(p^2-1)$ respectively (count kernel lines, or use the alternating product). On a mixed slope the matrix over $k$ is, up to invertible coordinate scalings, $AC+(\delta/3)BB_0$, $\delta^2=-3$. This is uniform on the Hermitian matrices because symmetric and alternating real parts are independent and $\bar\delta=-\delta$. For a fixed $k$-line the probability that a random Hermitian matrix kills it is $p^{-(2r-1)}$, as one sees in a basis starting on that line. Summing over lines gives at most $p/(p^2-1)$. The two slopes with opposite mixed coefficient have transpose matrices, hence the same singularity event. There are $(p-1)/2$ such pairs. The union bound gives the stated $(p-4)/(2(p-1))$. These densities vary the conductor $q$ for fixed $p$, and do not imply that $r=2$ for any new study prime.
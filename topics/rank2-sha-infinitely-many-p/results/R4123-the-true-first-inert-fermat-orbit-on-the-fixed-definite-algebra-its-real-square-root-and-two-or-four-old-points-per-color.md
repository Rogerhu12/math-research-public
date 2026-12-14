# R4123 — The true first inert Fermat orbit on the fixed definite algebra, its real square root and two or four old points per color

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md)。以下保留全部证明正文。

# The true first inert Fermat orbit on the fixed definite algebra, its real square root and two or four old points per color

Let $\ell>3$ be inert in $K=\mathbf Q(\sqrt{-3})$ and put $e=\ell+1$, $H=\mathbf Q(\mu_e)^+$. Fix the embedding and the order-$e$ character $\theta(\alpha)=\operatorname{Teich}_\ell(\alpha/\bar\alpha)$ of the [first CM isogeny orbit](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md). Keep $q=19,37$ and the old rank-two cubic character $\nu=\nu_q$. For $k=1$ or any conjugate label of that comparison fixing the old data, put
$$
 \Psi_k((\alpha))=\bar\alpha\,\epsilon(\alpha)\theta(\alpha)^k,\qquad
 L_{\xi,k}=L_K(\Psi_k\xi,1),\qquad \xi=1,\nu,\bar\nu .
$$
Here $\epsilon(\alpha)\alpha=D((\alpha))$ is the primary generator in the conductor-$27$ convention. The labels have $(k,e)=1$, $k\equiv1\bmod3$, so the first expression is independent of multiplying the generator by a unit. All $L$-values in this notation use primitive finite conductors. In particular the two other old Euler deletions used to put all rows on one old modular curve have been restored where appropriate.

There are $U_{q,k}\in H$ satisfying
$$
      U_{q,k}^2=\frac q9\,\frac{L_{\nu,k}L_{\bar\nu,k}}{L_{1,k}^2}.       \tag{1}
$$
They are actual ratios of definite toric sums on **one quaternion algebra ramified at $3,\infty$**, including when the moving factor is a depth-zero supercuspidal at $\ell$. At the marked embedding, for all large inert primes,
$$
           2v_\ell(U_{q,1})=v_\ell\bigl(\mathcal R_{q,\ell}(\rho^{-1})\bigr), \tag{2}
$$
with infinity allowed. The right side is the original positive-root Rubin ratio at the inverse horizontal weight, with its stipulated common local period and its marked tame norm-one character. For both curves (2) is finite on a set of inert primes of relative density one by the first-orbit theorem cited above.

### The local representation and its marked residue

The form $f_k=\theta(\Psi_k)$ has weight two, trivial central character and good Hecke eigenvalues in $H$. Indeed conjugating an ideal conjugates its coefficient; on rational integers the finite part is the quadratic character of $K$. On the marked local embedding one has the *exact* identity on ideals prime to $3\ell$
$$
                 \Psi_1((\alpha))=D((\alpha))\,
                       \frac{\theta(\alpha)}{\alpha/\bar\alpha}.
$$
In particular $a_s(f_1)\equiv a_s(F_1)\pmod\ell$ at every good prime $s$, where $F_1$ is the original conductor-$27$ cubic. At $3$ the changed Hecke character has the same finite unit character as $D$, and in comparing the active and passive toric tests $\nu_3$ is trivial. At $\ell$ every old twisting cubic is unramified and trivial on the rational uniformizer.

At $\ell$ the local inducing character is tame of conductor one with regular residual character $\theta^k$ or its inverse. Its depth-zero cuspidal type $\tau$ on $\mathrm{GL}_2(\mathbf F_\ell)$ has degree $\ell-1$. On the nonidentity elements of $T=\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times$ its character is $-\theta^k(t)-\theta^{-k}(t)$. Consequently $\dim\tau^T=((\ell-1)+2)/(\ell+1)=1$. Inflating to the compact group gives a $K_\ell^\times$-fixed vector, since the center acts trivially and the uniformizer is rational. Local toric dichotomy chooses the split quaternion algebra at $\ell$. Outside $3,\ell,\infty$ the passive data are spherical, and changing the test at split $q$ preserves the local algebra. The trivial character at infinity requires the definite algebra; parity of the ramification set now gives exactly $3,\infty$. This uses the usual depth-zero correspondence and the cuspidal character table, for example [Bushnell and Henniart, *The Local Langlands Conjecture for GL(2)*, Chapters 6 and 12, and its tame correspondence](https://doi.org/10.1007/3-540-31511-X).

The marked type also has an explicit integral constraint. In characteristic $\ell$ its semisimplification, for $k=1$, is
$$
                    {\bf1}\ \oplus\ (\det)\operatorname{Sym}^{\ell-3}.
$$
This can be checked without a choice of extension lattice by Brauer characters. On scalars both sides have degree $\ell-1$ and trivial central character. On a regular split semisimple pair with ratio $x\ne1$, the symmetric-power character times determinant sums the powers $x^1,\ldots,x^{\ell-2}$, with sum $-1$. On a nonsplit torus element put $x=\alpha^{\ell-1}$. The weights of the second summand are $x^2,\ldots,x^{\ell-1}$, so adding the trivial character gives $-x-x^{-1}$. These are all the regular semisimple cases, and the symmetric power of this highest weight is simple. In particular for every $g\in\mathrm{GL}_2(\mathbf F_\ell)$ the matrix coefficient of the projector onto the $T$-invariant line satisfies
$$
   \operatorname{Tr}\!\left(\frac1{\ell+1}\sum_{t\in T}\tau(tg)\right)
                            \equiv1\pmod\ell .                          \tag{3}
$$
Here one takes an integral lattice at the marked place. Reduction commutes with this projector, since $|T|$ is a unit; traces are additive in a composition series. The second constituent has no $T$-invariants. Equation (3) includes non-semisimple $g$.

### The signed color sums

Use the same local test vector on the $K_3^\times$-fixed and $K_\ell^\times$-fixed lines for both periods. These are the nonsplit conductor places in Definition 1.7 of [Cai, Shu and Tian, *Explicit Gross–Zagier and Waldspurger formulae*](https://doi.org/10.2140/ant.2014.8.2523). All good places have their spherical test, with the active $q$-vertex a single off-apartment neighbor of the passive vertex. The simultaneous eigenline of definite functions is defined over $H$, by the rational compact and toric invariance conditions and multiplicity one. Choose one such vector. Its passive period $P_0$ is its value on the unique class of $\mathcal O_K$. This period is nonzero: the totally passive old weight-one section has a nonzero value at the base ($L(D,1)\ne0$). Its first $\rho$-projected $b_1H_0$ value has the same nonzero leading term of order $1/e$ as the rank-zero companion in the first-orbit calculation. This also gives nonvanishing for the permitted angular conjugates by field automorphism. Removing passive old Euler deletions preserves nonvanishing.

The formula of Cai, Shu and Tian, Theorem 1.8, or its parallel-weight-two version Theorem 1.10, compares the $\nu$-period $P_\nu$ and $P_0$. Their automorphic norms agree under translation of the spherical vector at $q$. At $\ell$ the representation, local toric character, invariant vector and its norm are identical in the two applications, as are the old data at $3$ and the infinite data. Hence the ratio is $9/q$ times $|P_\nu/P_0|^2$, by the change of ring class conductor and the unit index $3$ at conductor one. This is the same conductor factor as in the [classical weight comparison](../notes/2026-12-14-one-rational-definite-period-gives-the-global-square-class-of-the-two-conjugate-fermat-central-values-at-every-large-classical-weight.md). The two base-change factors now have the *same* first-orbit label $k$, because the angle was put into the inducing character of $f_k$, with $\nu$ alone in the toric test.

In the fixed model $B=K+KJ$, $J^2=-1$, the rational normalizer acts by a sign on each of the two fixed lines at $3,\ell$ and fixes the passive good vertices. The product sign is $+1$ since $P_0\ne0$. It takes the active neighbor at $q$ to a translate by a split torus unit. As in the classical weight comparison this implies $\overline{P_\nu}/P_\nu\in\mu_3$ when $P_\nu\ne0$, with phase determined by the neighbor, also valid as a linear identity when $P_\nu=0$. Choosing the translated origin of its three colors makes $P_\nu$ real. The values lie in $H(\mu_3)$, so this gives $U_{q,k}=P_\nu/P_0\in H$ and proves (1).

More explicitly, let $C_0,C_1,C_2\in H$ be the sums of the unweighted definite values on the three fibers of the cubic character on $\operatorname{Pic}(\mathcal O_q)$, after this cyclic choice. The class group has order $(q-1)/3$ and the fibers have respectively two elements per color for $q=19$, four per color for $q=37$. The real normalization gives $C_1=C_2$ by comparing the two cubic Fourier sums; the same equality follows from the normalizer directly if $P_\nu=0$. The two horizontal $q$-neighbors at the passive point both give $P_0$ since the maximal CM order has class number one. The remaining $q-1$ vertices cover the outgoing classes three times by the action of the CM units modulo rational units. Thus the *unnormalized weight-two* Hecke eigenvalue gives
$$
 C_0-C_1=P_0U_{q,k},\qquad
 3(C_0+2C_1)=(a_q(f_k)-2)P_0.                                        \tag{4}
$$
The local coefficient $a_q(f_1)$ is the trace of the explicit $\Psi_1(\mathfrak q)$ above. In particular at the marked place $v_\ell(U_{q,1})\ge2$ implies $C_j/P_0\equiv(a_q(f_1)-2)/9\bmod\ell^2$ for all three colors.

### A common integral scale and the distinguished place

Take a fixed algebraic CM differential on $F_1$ with lattice $\Omega\mathcal O_K$ and compatible full old frames. Put $Z_{\xi,k}=(\ell/\Omega)L_{\xi,k}$ in the lattice Eisenstein convention of the first-orbit comparison. A common fixed algebraic change of period changes all three by the same factor. Each $Z_{\xi,k}$ is, up to a fixed-denominator scalar and a root of unity from the old frame, the finite Fourier sum of the primitive old weight-one section evaluated at the actual $\ell+1$ quotient curves with differential normalized by pullback to the source. This follows from partitioning lattice vectors by their residue line; the vectors divisible by $\ell$ contribute zero for the primitive angle. Complex common lattice normalizations, including any fixed convention in $\Omega$, are made once so that these sums are algebraic. Using primitive old level on each row restores the passive Euler factors before forming (1).

A single integer $D_0>0$, independent of $\ell,k$, makes all three $D_0 Z_{\xi,k}$ algebraic integers. Indeed the finitely many fixed old sections extend integrally after clearing fixed denominators on the integral old modular models. At the fixed old places one may pass to a fixed extension where the CM source has good reduction and then a further extension for the quotient and its marked points. The quotient at primes away from $\ell$ is a prime-to-residue-characteristic isogeny and preserves a primitive differential. At $\ell$, for primitive Néron differentials write $\phi^*\omega_t=c_t\omega_0$; $c_t$ is integral. The weight-one evaluation on $\omega_t/c_t$ is $c_t$ times the integral evaluation on $\omega_t$. The old level at this place is prime to $\ell$. These arguments also apply to all geometric conjugates; the Fourier coefficients are roots of unity. Consequently
$$
                    3D_0\, U_{q,k} Z_{1,k}
                 \quad\hbox{is an algebraic integer}.                  \tag{5}
$$
Its square is $q(D_0 Z_{\nu,k})(D_0 Z_{\bar\nu,k})$. Thus (5) controls external denominators of an actual square root without dividing by a small conjugate of the passive period.

At the marked embedding the passive and companion first-orbit Fourier sums have identical valuation, by their nonzero constant old sections and the leading term of $b_1$ on the orbit. The common horizontal Frobenius and Fourier normalization factors therefore cancel. Restoring an Euler factor at a fixed omitted split prime $r$ also costs a unit for all large $\ell$ at this embedding: the reduction of $\Psi_1(\mathfrak r)\xi(\mathfrak r)$ is the fixed $D(\mathfrak r)\xi(\mathfrak r)$ and has complex absolute value $\sqrt r$, so its difference from $r$ is a fixed nonzero algebraic integer. The active/passive ratio of old frame phases is a unit. This gives $v_\ell(Z_{1,1})=v_\ell(Z_{\bar\nu,1})$ and identifies $v_\ell(Z_{\nu,1}/Z_{\bar\nu,1})$ with the right side of (2). Equation (1) now proves (2).

Since $\ell\equiv-1\bmod e$, it splits completely in $H$. For a large $\ell$ at which the integral Rubin quotient has central order at least four, the parameter $\rho^{-1}$ lies in $1+\ell\mathcal O_{K,\ell}$, so (2) imposes precisely the divisibility $v_\ell(U_{q,1})\ge2$ needed in (4). An observed valuation one of $U_{q,1}$ forces central order two and the finiteness conclusion of the [signed definite comparison](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md). The other primes of $H$ over $\ell$ correspond to other angular embeddings. Equations (1) and (5) do not identify their valuations with the marked one.

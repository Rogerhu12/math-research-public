# Exact local multiplicative descent at every good exceptional level

Use the hypotheses and notation of [the simultaneous elementary divisors](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md), with good reduction at $p$ up to quadratic twist. Take the good twist. Fix one of the indicated $W_l/p$ and count multiplicities throughout. Let $S_i$ be the saturated integral marking lattice through distance $i$, $\bar S_i$ its reduction in $\bar S=\bigcup_i\bar S_i$, and $\mu$ the multiplicative projection. Put
$$
             n=p+1,\quad s=p^{m-1},\quad S(i)=\frac{p^i-1}{p-1}.
$$
Let $H_m=\mathbf Q(\mathbf P E[p^m],\mathbf P E[r^N])$. Every element of $\mu\bar S$ fixed over $H_m$ has a unique descent with $\mu_p$ coefficients, by inflation-restriction and the absence of $p$-th roots of unity in this tower. Here invariance and descent can be taken through a sufficiently large finite stage, since the classes and the action tested are continuous. Call it finite at $p$ if at every place above $p$ its localization belongs to the Kummer image for the degree-$p$ isogeny $h$ with kernel $\mu_p$ on the fundamental factor. Apply this test on the entire sibling copy.

**Theorem.** The finite multiplicative descents are exactly
$$
                \mu\bar S_{m-1},\qquad
                \dim \mu\bar S_{m-1}=2s-1 .                                \tag{1}
$$
This is the multiplicative condition complementary to the additive test in [the adjoint Weil–Châtelet calculation](R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md). The assertion concerns the indicated tower of actual maps. It imposes no hypothesis on Mordell–Weil points outside their span.

## 1. Integral lower bound

By §§1–3 of the elementary-divisor theorem the multiplicative space is the sum of the root line $\mathbf F_p\beta_0$ and the Steinberg module of locally constant functions on the boundary modulo constants, as a module for the integral projective group. A forward ball indicator gives $\gamma_{vw}=\beta_w-\beta_v$. The kernel of $\mu$ is the union $B$ of the nested derivative spaces $B_i$. The actual evaluations are faithful. The auxiliary group is independent and has prime-to-$p$ order with absolutely simple, pairwise distinct sibling types. Thus a localization kernel on these copies is tested by scalar combinations evaluated on every sibling input.

Let $\tau$ generate the wild projective inertia. By [the two cyclic blocks](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md), §1, it acts in cycles of length $s$ over each initial line on sphere $m$, and commutes with the tame cyclic group $I$ of order $n$ acting regularly on those initial lines. Write $T=\tau-1$. The same cycle calculation as in (4) of the elementary-divisor theorem gives $B^{\tau^s}=B_m$. Indeed the derivative lines at any larger distance are permuted transitively over each vertex of sphere $m$, and the derivative of that vertex is a nonzero invariant supported on the orbit.

Write $\mathcal L_m$ for the undivided sphere lattice. Its reduction is $n$ blocks of length $(p-1)s$ for $T$, with $\tau^s$-invariants precisely $B_m$, by [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md), §§1–3. In particular
$$
      B\cap\bar S_{m-1}= B_m\cap\bar S_{m-1}
                         =\overline{\mathcal L}_m\cap\bar S_{m-1}.
$$
The index of $S_{m-1}+\mathcal L_m$ in $S_m$ has exponent at most $p$. In fact the sum of the first $p$ powers of $\tau^s$ acts by $p$ on the first rational summand and kills the second, and each lattice separately is saturated. The intersection dimension is therefore the base-$p$ logarithm of that index, by reducing the inclusion modulo $p$. With $e_i$ the index logarithm in the elementary-divisor theorem per sibling copy, it equals
$$
                    e_m-e_{m-1}=(p-1)s-1 .
$$
The last equality follows by subtracting the formulas $e_i=c_i+e_{i-2}$ there. Since $\dim\bar S_{m-1}=ns-2$ by the rational ranks, the dimension in (1) follows. All of this space is finite since the saturated maps through distance $m-1$ can be evaluated over $H_m$ itself.

## 2. Local conditions and the cyclic blocks

Use $K_i=K_0(\mathbf P E[p^i])$ over a sufficiently large unramified base as in the two-block theorem. The absolute index is $n p^{i-1}$. The local tower is cyclic on its wild part, and $\tau^{p^a}$ has lower break $nS(a+1)$ whenever nonidentity. We may enlarge the unramified base for each finite test.

Here is the finite condition over a local field $F$ of absolute index $nd$ in such a calculation, $d$ a power of $p$, containing the initial good-model field. The localized factor is the height-two formal group of [the first derivative calculation](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md), §4, and $h$ has derivative order $2d$. Its Kummer image in $F^\times/F^{\times p}$ is precisely the image of
$$
                                 U_{pd+1}=1+\mathfrak m_F^{pd+1}.           \tag{2}
$$
Indeed after adjoining $\mu_p$ and dividing breaks by the tame index, a nontrivial $h$-class has break at most $2pd/(p-1)-1$, by the formal reduction and break calculation in §3 of the two-block theorem. Ordinary Kummer theory gives break $pnd/(p-1)-k$ at maximal unit depth $k$, with $k=0$ for a nonunit valuation class. This proves necessity. The threshold $pnd/(p-1)$ is nonintegral. Below it the positive depths occurring are exactly the orders prime to $p$, with one residue field per grade, by elimination of $p$-th powers. Above it the logarithm gives divisibility. Hence the dimension of the right side of (2) is $2d$ times the residue degree, by counting the prime-to-$p$ orders in $(pd,pnd/(p-1))$. The formal isogeny has this same index logarithm by its derivative and $\mu_p(F)=1$ (use the logarithm on a sufficiently deep subgroup and count cosets). This proves equality.

For the upper bound allow all $\tau^s$-invariants of $\mu\bar S$ and test locally over $K_m$ on every sibling input. This suffices since global descents restrict to these tests. The subspace passing the tests is stable by $\tau,I$, which fix the auxiliary data. In the boundary description a function invariant modulo constants under $\tau^s$ has
$$
                       f(\tau^s z)-f(z)=c
$$
for one common constant $c$. The orbits of the closed subgroup generated by $\tau^s$ are exactly the level-$m$ balls, by transitivity at every deeper finite level. Functions with $c=0$ give the sphere permutation space modulo its constant. The extra direction is realized on sphere $m+1$ by an affine coordinate along the cycles. Consequently over a splitting field each nontrivial tame weight has one $T$-block of length $s$. In the trivial weight the length $s-1$ block is extended to length $s$ since $T^{s-1}f$ for a slope-one function has nonzero image modulo constants (its next difference is the constant one). For $s=1$ the slope itself gives the length-one block. There is also the separate finite line $\beta_0$. For the trivial weight one may average the chosen slope over $I$ since the slope is $I$-invariant. In the following we always subtract the root line first.

Each pair of inverse weights $j,-j$, $1\le j<n/2$, is one block over $\mathbf F_{p^2}$ when viewed over $\mathbf F_p$, since $p\equiv-1\bmod n$. For $j=0,n/2$ use $\mathbf F_p$. Thus a stable subspace is an initial segment from the bottom in each block. This follows also from the ideals of the truncated polynomial ring in $T$. We test all elements of a bottom simple tame space when estimating its depth.

## 3. Bottom depths

For $1\le j\le n/2$ the bottom is the indicated isotype of the first differences $\gamma_x=\beta_{1,x}-\beta_0$. On some sibling input a bottom element has exact unit depth $j$ over $K_1$. Indeed §1 of [the multiplicative sphere relations](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md) tests the coefficient at $t^{j(p-1)-1}dt$, with top power $b^{j-1}$ a nonzero multiple of the $j$-th Fourier moment on the initial lines. Here $t^{p^2-1}=p$ and the residues $a_x^{p-1}$ in that proof form a common multiple of the $n$-th roots of unity. A generator of tame inertia acts on them by the corresponding primitive character, so this moment detects the stated pair. No smaller positive depth occurs in that pair since only residues $\pm j\bmod n$ occur in its unit grades.

The trivial bottom of the long block is represented, for compatible second leaves, by
$$
                          \theta=T^{p-2}\sum_x\beta_{2,x}.
$$
It is fixed by $\tau$ since $\sum_x\gamma_x=0$, and we can choose the leaves $I$-equivariantly. It has depth $p^2-1$ over $K_2$ for some sibling input by §§3–4 of the same sphere calculation. Those sections use only the local degree-$p$ cyclic extension at this step, which holds here irrespective of the global first congruence group. Its descent to $K_1$ is a nonunit for this test. Indeed every unit over $K_1$ has break at most $n+2/(p-1)$ after the tame normalization. The inverse Herbrand function makes this at most $n+2p/(p-1)$ over $K_2$, strictly smaller than the break for the displayed class. These observations already prove the upper bound when $m=1$ using (2).

For $m\ge2$ the displayed bottom tests have exact depths $p^m+D_j$ over $K_m$, with
$$
     D_j=\begin{cases}
         2S(m)-2p-3 & j=0,\\
         2S(m)-p-3 & j=1,\\
         2S(m)-p-2+j & 2\le j\le n/2.
     \end{cases}                                                          \tag{3}
$$
In fact the ordinary Kummer threshold there is $p^m+2S(m)+2/(p-1)$. For $j\ge2$ the original break $pn/(p-1)-j$ is below $n$ and stays fixed. For $j=1$ the break $n+2/(p-1)$ becomes $n+2p/(p-1)$ at the first step and stays fixed thereafter. For $\theta$ the break over $K_2$ is $2p+3+2/(p-1)$, below the next jump. These are the inverse Herbrand rules after tame base change as in §3 of the two-block theorem, and no equality with a jump occurs.

## 4. The upper bound with all skipped grades

Put $\epsilon=(-1)^{m-1}$ and $L=2(s-\epsilon)/n$. The length passing (2) in the long block of each split weight, indexed by the pair representative $0\le j\le n/2$, is at most
$$
             h_0=L+\epsilon-1,\qquad
             h_j=L-\mathbf 1_{\{m\ {\rm even},\ j=1\}}\quad(j>0).           \tag{4}
$$
Otherwise the tested bottom element would be $T^{h_j}u$ with $u$ passing (2) in that isotype. Each unit grade on $K_m$ has tame weight its depth modulo $n$ up to a common sign: the scalar on the uniformizer raised to $s$ is the initial tame character, and $s\equiv\pm1\bmod n$. Thus the depth of $u$ is at least $p^m+d_j$, where
$$
\begin{array}{c|ccc}
             & j=0 & j=1 & j\ge2\\ \hline
 m\ {\rm odd}& 1 & 2 & j+1\\
 m\ {\rm even}& 2n-1 & n-2 & j-1 .
\end{array}
$$
For even $m$ the first candidate at $j=0$ is skipped since $p^m+p$ is divisible by $p$.

Write $m=2k+1$ or $2k+2$. The base-$p$ digits of $h_j$, starting with the units, are $k$ successive pairs $(p-2,1)$, prefixed for even $m$ by the digit $0,1,2$ according as $j=0,1,\ge2$. Write the digits as $h_{j,i}$ and their sum as $a$. Each operator $T^{p^i}=\tau^{p^i}-1$ increases unit depth by at least $n S(i+1)$ by lower ramification. Hence the nominal total increase is
$$
          C=\sum_i h_{j,i}nS(i+1)=\frac{n(ph_j-a)}{p-1}.
$$
Substitution into (3) gives
$$
                           D_j-C\le d_j+(k-1)n .                            \tag{5}
$$

At each of the $a$ operations the nominal increase is $1\bmod p$ and $0\bmod n$. Take the smallest possible next depth, skipping a $p$-multiple to the next allowed residue modulo $n$. This greedy lower bound remains valid under extra cancellation because rounding upward to an admissible depth is monotone. If the bound reaches the Kummer threshold the output is already zero. Otherwise the first skip occurs within $p-1$ operations. For a pair of distinct weights the gaps between successive allowed residues alternate $g,n-g$, both even and between $2$ and $p-1$. After jumping by $g$ the next skip occurs after $p-g$ operations, and the following one after another $g-1$. Thus each further pair takes $p-1$ operations and adds $n$ to the nominal increase. In a self-inverse weight the gap is $n$ and each further skip takes $p-1$ operations. Since $a\ge k(p-1)$ the added cost is strictly larger than $(k-1)n$, also for $k=0$. This contradicts (5) and proves (4).

Counting inverse pairs twice, self-inverse weights once and the separate root line once, the bounds sum to $2s-1$. Together with §1 this proves (1), and equality holds in every block. In particular the local upper bound on the entire space of cyclic invariants uses only the good local tower, the special auxiliary paths and the modular-unit identities. It needs no global image hypothesis on a comparison curve used for that bound.

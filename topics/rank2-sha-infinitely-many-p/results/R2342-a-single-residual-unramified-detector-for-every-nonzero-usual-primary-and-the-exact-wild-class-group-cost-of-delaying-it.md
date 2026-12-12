# R2342 — A single residual unramified detector for every nonzero usual primary and the exact wild class-group cost of delaying it

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-residual-unramified-detector-for-every-nonzero-usual-primary-and-the-exact-wild-class-group-cost-of-delaying-it.md)。以下保留全部证明正文。

# A single residual unramified detector for every nonzero usual primary and the exact wild class-group cost of delaying it

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and the sufficiently large primes $p$ splitting completely in $K(E[20])$. Choose $\mathfrak p\mid p$ and use the notation of [R2338](../notes/2026-12-12-two-everywhere-unramified-marked-towers-with-the-same-old-point-layers-detect-positive-usual-corank-beyond-both-old-points.md). In particular $F_m=K(E[\pi^m])$, $A$ is the abelianization of the free one-sided pro-$p$ group over $F_\infty$, $I\subset A$ is the image of the connected local decomposition group, $\gamma$ generates $\Gamma=\operatorname{Gal}(F_\infty/F_1)$, $u=\psi(\gamma)$, and $e_1$ is the original tame projector. Write $q=p^k$, $S=\{\mathfrak p\}$, and $s=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$.

**Theorem.** If the whole usual $p$-primary group is nonzero, one everywhere unramified cyclic degree-$p$ extension of $F_{1+a}$, completely split over $2,3,5,p$, has the following property. A true residual Selmer ray class, after transfer to this extension, has nonzero image modulo the transferred ray classes of both rational Mordell–Weil generators. The integer $a$ can be any nonnegative integer with $\gamma^{p^a}=1$ on $e_1A/p$. A single successful test suffices to witness a nonzero $\Sha[p]$. Vanishing of all these quotient images proves that the entire usual primary group is zero. This applies also to a finite nonzero primary group.

There is a version on any prescribed low scalar level which does not require knowing $a$. Put
$$
              d_m=\dim_{\mathbf F_p}e_1\big(\mathrm{Cl}(F_m)/p\big).
$$
If no single residual marking of the indicated kind gives a nonzero transferred Selmer image modulo the two old images on $F_m$, and $s>0$, then
$$
 \begin{split}
          d_{m+1}&\ge 1+s+(s-1)p^{m-1},\\
          d_m-d_{m-1}&\ge(s-1)(p-1)p^{m-2}\qquad(m\ge2).          \tag{1}
 \end{split}
$$
More precisely at least $s-1$ Jordan blocks of $\gamma-1$ on the original finite elementary unramified quotient defined below have length strictly greater than $p^{m-1}$. For example, if $d_2-d_1<p-1$, every nonzero primary already admits a single degree-$p$ detector over $F_2$. Formula (1) uses rational prime $p$ and actual class groups at specified wild levels.

At every precision $q$ use all of the **usual finite Selmer group**, including classes without a compatible integral lift. At base $F_{k+a}$, some finite list of everywhere unramified cyclic degree-$q$ markings completely split over the same places has joint transferred image modulo the diagonal old plane of length at least
$$
                   \max\{0,\ell(\Sha(E/\mathbf Q)[q])-k\}.          \tag{2}
$$
Here and below $\ell$ denotes $\mathbf Z_p$-length. The loss $k$ is uniform in $k$ and $p$. In particular if $\Sha[q]$ contains $(\mathbf Z/q)^h$ with $h\ge2$, two such markings agreeing through any specified $b\ge1$ initial layers with the old strict point mark give a joint quotient element of order at least
$$
                 p^{\max(0,k-\lfloor k/h\rfloor-b)}
                   \qquad(1\le b\le k).                            \tag{3}
$$
One of the two markings is the actual strict point mark. In (2) and (3) the other finite rows need not come from one fixed infinite row as $k$ varies. R2338 provides fixed integral rows for positive divisible corank with a prime-dependent constant in the exponent. Here the finite ordinary module retains its possible finite torsion, the estimate has no prime-dependent depth loss, and positive divisible corank is unnecessary. The ordinary Artin/Jordan formula of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md) reads the same-level ordinary root pairing. The distinct test in (1) concerns actual one-sided ray transfers to level-dependent unramified markings, with the old images removed, and uses ranks of *successive* ordinary scalar fields.

## The complete finite radical and a cyclic local image

Set
$$
   A_k=e_1(A/qA),\qquad I_k=\mathrm{image}(e_1 I\to A_k),\qquad
   B_k=A_k/I_k,\qquad Z=\gamma-u .
$$
The subscript $k$ on $I_k$ always means its image; no saturation takes place. As proved by the local free pro-$p$ group calculation in R2338, $e_1I$ is cyclic over $\mathbf Z_p[[\Gamma]]$. Thus $I_k$ is cyclic over $(\mathbf Z/q)[[\Gamma]]$. The endomorphism $Z$ of the finite group $I_k$ has kernel and cokernel of the same order. Its cokernel is cyclic over $\mathbf Z/q$, since imposing $\gamma=u$ specializes the entire coefficient algebra to $\mathbf Z/q$. Consequently
$$
                         \ell(I_k[Z])\le k.                         \tag{4}
$$
This argument works on the image of the local group even when its saturation has additional residual generators.

Let $\mathcal V_k$ be the finite usual Selmer group in the opposite CM slot, identified by quadratic restriction and projection with the rational usual $p^k$-Selmer group. Indeed $p$ is odd and conjugation interchanges the two CM summands, with compatible local conditions. Its old subgroup $\mathcal M_k$ comes from $E(\mathbf Q)/q$ and has order $q^2$. The quotient is $\Sha(E/\mathbf Q)[q]$. At every $m\ge k$ the genuine opposite radical and the inverse ray coordinate $\delta_{m,k}^{-1}$ of R2338 give an injection
$$
                   v_k:\mathcal V_k\lhook\joinrel\longrightarrow A_k[Z].
                                                                         \tag{5}
$$
For clarity, contraction with a generator of $E[\pi^k]$ puts the restricted class in $F_m^\times/F_m^{\times q}$. Restriction is injective since $T'/q$ becomes $\mu_q$ with no global invariants over $F_m$. Its valuations are divisible by $q$: away from the exceptional set use unramifiedness, and at an exceptional place the permutation module of primes has no $e_1$ component because the scalar decomposition group contains a nontrivial tame scalar, as in R2152. At the connected place of the first slot, $T'/q$ is étale and nonanomalous, with zero finite local subgroup. The class is therefore locally a $q$th power there. It gives a genuine one-sided virtual unit, whose locally trivialized ray root is injective by the vanishing unit defect for $F_m$ in [R2326](../notes/2026-12-12-exact-ray-capitulation-of-the-reflected-selmer-classes-and-its-stabilization-through-the-wild-tower.md). The operator $\delta_{m,k}^{-1}$ is the inverse of $\bar v\mapsto(g_m-1)v/q$ on $(A/q)^{g_m}$, with $g_m=\gamma^{p^{m-1}}$. Its compatibility with field extension makes (5) independent of the chosen $m\ge k$. Tame and wild equivariance of the actual contraction place it in $A_k[Z]$. No integral lift of the class is used.

Write $Y_k$ for the image of $\mathcal V_k$ in $B_k$ and $P_k$ for the image of its old subgroup. The natural surjection
$$
                    \Sha(E/\mathbf Q)[q]\longrightarrow Y_k/P_k
$$
has kernel of length at most $k$. In fact its kernel is the image, modulo the old group, of those elements of $\mathcal V_k$ whose coordinate lies in $I_k[Z]$. This proves the assertion by (4)–(5). For $k=1$ it gives
$$
      \dim Y_1\ge 1+s,\qquad \dim Y_1/P_1\ge s-1.                  \tag{6}
$$
The integer $s$ is even: the divisible corank is even by the ordinary parity result for this rank-two curve, and the nondivisible quotient has an alternating perfect Cassels–Tate pairing at odd $p$. A nonzero primary has nonzero $p$-torsion, hence $s\ge2$.

## Reading the ordinary finite quotient by transferred ray roots

For $m=k+a$, $g_m$ acts trivially on $A_k$. Indeed $\gamma^{p^a}=1\bmod p$ on its indicated integral tame component, and taking successive $p$th powers raises the congruence level by at least one. Any row $\nu:B_k\to\mathbf Z/q$ is then stable under $g_m$. A primitive row defines a cyclic degree-$q$ extension of $F_m$: set its value to zero on the common scalar lift chosen in the connected decomposition group in R2338. It splits at that place because it kills $I$. At every other place it is unramified, and at the other exceptional places a nontrivial tame scalar centralizes the translation decomposition subgroup in its residue-field action, forcing that subgroup to vanish. R2338 proves for its actual one-sided transfer $j_\nu$ the exact readout
$$
        \rho_\nu\big(j_\nu c_{m,k}(y)\big)=\nu(v_k(y)\bmod I_k)
                        \quad\text{in }\mathbf Z/q.                \tag{7}
$$
The proof applies to finite primitive rows: its group-transfer step uses only the index-$q$ subgroup, its transfer and inclusion with product $q$, equivariance under $g_m$, and $A^{g_m}=0$. Thus a row belonging to a finite torsion quotient gives (7) without being lifted to a linear functional on $B_\infty/\mathrm{torsion}$.

For $k=1$, (6) lets us choose a nonzero functional on $B_1$ vanishing on $P_1$ and nonzero on $Y_1$ as soon as $s>0$. It is automatically primitive, and (7) gives the single detector. If $s=0$ all of $\mathcal V_1$ comes from the old plane, so every quotient image vanishes.

For arbitrary $k$ the dual of a finite abelian group of exponent $q$ in $\mathbf Z/q$ separates all its elements. Choose a finite generating list of the dual of $B_k$, denoted by $\nu_i$. Let $x$ be the original primitive old strict point row on $B_k$. Add to $\nu_i$ a multiple $t_i x$ so that the sum is primitive: among $t_i\bmod p$ at most one can give zero mod $p$ as a row, since $x$ is nonzero mod $p$. Together with the marking $x$, all resulting fields have full degree $q$. Subtracting $t_i$ times the $x$ readout from the $i$th readout gives $\nu_i$ on the joint image. Their vector is injective on $Y_k$ and carries the old images to the embedded $P_k$. This proves (2) by (4).

If $(\mathbf Z/q)^h\subset\Sha[q]$ and the exponent of $Y_k/P_k$ is $p^t$, the kernel of the displayed surjection contains $p^t(\mathbf Z/q)^h$, of length $h(k-t)$. Therefore $t\ge k-\lfloor k/h\rfloor$. There is a row on $B_k/P_k$ whose value on one element of $Y_k/P_k$ has order $p^t$. For example choose an injective character on the cyclic subgroup generated by an order-$p^t$ element, extend it to $B_k/P_k$ in $\mathbf Q_p/\mathbf Z_p$, and use the exponent bound $q$ to identify its values with $\mathbf Z/q$. Pull this row back as $\nu$. The markings $x$ and $x+p^b\nu$ are primitive and have the same first $b$ layers. The difference of their two readouts vanishes on the old subgroup and reads $p^b\nu$, giving (3).

## The exact cost of demanding a shallower residual base

Now take $k=1$. Write $W=B_1$, $N=\gamma-1$ on $W$, and $h_m=p^{m-1}$. The finite operator $N$ is nilpotent. Without any depth assumption on $m$, every row on $W/N^{h_m}W$ is invariant under $g_m$ and yields the unramified split marking of degree $p$ if nonzero. In fact
$$
                    d_m=\dim W/N^{h_m}W.                            \tag{8}
$$
To verify this identify the dual of the right side with the space of original tame-weight row characters of the unramified class group of $F_m$. A row extends to $G\rtimes\Gamma_m$ by zero on the chosen scalar lift, and the preceding decomposition argument proves it is everywhere unramified. Conversely an unramified row of the indicated weight on $F_m$ kills the entire connected decomposition group. Its inertia is already killed, and a nontrivial tame scalar in the decomposition group acts trivially on the unramified residue quotient. The row therefore kills the chosen scalar lift and $I$. Restriction to $G$ determines it uniquely since $\Gamma_m$ has trivial tame action, and imposes precisely $g_m$-invariance. In characteristic $p$, $g_m-1=N^{h_m}$. This proves (8), including for $m=1$.

Let $Y=Y_1\subset\ker N$ and $P=P_1$. If the images of $Y$ and $P$ in $W/N^{h_m}W$ differ, a single nonzero row vanishing on the latter old image detects a genuine new class by (7), now at $F_m$. Consequently absence of a detector implies
$$
            \dim(\ker N\cap N^{h_m}W)
                   \ge\dim(Y\cap N^{h_m}W)
                   \ge\dim Y-\dim P\ge s-1.                        \tag{9}
$$
Each Jordan block of length greater than $h_m$ contributes exactly one to the left side. The number of all blocks is $\dim\ker N\ge\dim Y\ge 1+s$. A block of length $n$ contributes $\min(n,h_j)$ to $d_j$ by (8). Every long block in (9) contributes at least $h_m+1$ to $d_{m+1}$, and contributes exactly $h_m-h_{m-1}$ to $d_m-d_{m-1}$ when $m\ge2$. These facts prove (1). More explicitly the space of possible hidden invariant vectors at $F_m$ has dimension exactly the number of blocks longer than $h_m$; (9) only charges the number required by the original residual classes beyond the two old points.

No estimate here shows that all the transferred quotient images vanish on infinitely many study primes, or forces a sufficiently small wild increment together with such vanishing at those primes.

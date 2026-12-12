# R2364 — A controlled local period at the study prime removes one moving point mark and the entire ray modulus

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-controlled-local-period-at-the-study-prime-removes-one-moving-point-mark-and-the-entire-ray-modulus.md)。以下保留全部证明正文。

# A controlled local period at the study prime removes one moving point mark and the entire ray modulus

Let $E/\mathbf Q$ be a fixed CM curve, $K$ its imaginary quadratic field of class number one, $r=\operatorname{rank}E(\mathbf Q)\ge1$, and $p=\pi\bar\pi$ a sufficiently large good nonanomalous split prime, with the connected orientation of [R2348](../notes/2026-12-12-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md). Write $e\ge1$ and $R=\mathbf Z/p^e$. Take an oriented degree-one good prime $\lambda$ of $K$ over $\ell\ne p$, completely split in $F_e=K(E[\pi^e])$ and with nontrivial opposite character modulo $p$. The linear conditions alone will be called the linear phase. At each such $\ell$ fix a local generator $z_\ell$ of $H^1(\mathbf Q_\ell,E)[p^e]$. This group is cyclic of order $p^e$: at a split $\ell$ the opposite line contributes nothing, while the connected Frobenius is $1\bmod\pi^e$. Multiplying $z_\ell$ by a unit does not change any existence or order result below.

We allow a second local component at $p$. We ask for an actual torsor with localization $z_\ell$ at $\ell$, with local period dividing $p^a$ at $p$, and locally soluble everywhere else. Global period is unrestricted. Set
$$
 \begin{aligned}
 \mathcal S &= \varprojlim_m\operatorname{Sel}_{p^m}(E/\mathbf Q),
      &W&=E(\mathbf Q)\otimes\mathbf Z_p,\qquad
      s=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],\\
 \lambda_p&:\mathcal S\longrightarrow E(\mathbf Q_p)^\wedge_p
                                      \simeq\mathbf Z_p,
      &\lambda_p(\mathcal S)&=p^u\mathbf Z_p,\qquad
       \lambda_p(W)=p^v\mathbf Z_p .
 \end{aligned}
$$
The inverse system uses the usual lowering maps on the torsion coefficients and the superscript denotes $p$-adic completion. The local pro-$p$ point group is free of rank one since $p$ is nonanomalous. A rational nontorsion point still has nontorsion image over $\mathbf Q_p$, so $0\le u\le v<\infty$. The saturated kernel $W^0=\ker(\lambda_p|W)$ has rank $r-1$. Impose the additional moving mark that its image in $W/p^eW$ be $\pi^e$-divisible at $\lambda$, in the sense that all its Kummer classes evaluate to zero there. It is enough to choose $r-1$ actual rational points representing a basis of this finite image. They can depend on $p,e$.

Among these marked primes in the linear phase, the exact relative density is
$$
                       p^{-e(s+1)+\min(e,(a-u)_+)}.                     \tag{1}
$$
With unrestricted compensation at $p$ the density is $p^{-es}$, already attained at $a=e+u$, hence also at the explicit old-point cap $a=e+v$. The density using just the linear phase, without the additional $r-1$ marks, is
$$
                       p^{-e(r+s)+\min(e,(a-u)_+)}.                     \tag{2}
$$
When the cap is unrestricted, both conditions have an ordinary ideal interpretation: for any $w\mid\lambda$ in $F_e$, its extension to some $F_{e+c}$ vanishes in the scalar quotient of the **ordinary** class group there. The modulus used for the corresponding only-at-$\ell$ assertion of [R2356](../notes/2026-12-12-one-place-torsors-of-unbounded-period-are-exactly-eventual-principal-relations-in-the-single-cm-ray-tower.md) can thus be dropped when compensation at $p$ is permitted. The ordinary quotient itself and its integral transition structure are due to [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md) and [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md).

## Local duality with one compensating component

The exact Kummer inverse limits give
$$
                  0\longrightarrow W\longrightarrow\mathcal S
                       \longrightarrow T_p\Sha(E/\mathbf Q)
                                  \longrightarrow0.                     \tag{3}
$$
The transitions on the Mordell–Weil quotients are onto. The two ends in (3) are free, of ranks $r$ and $s$, so $\mathcal S$ is free of rank $r+s$ and $W$ is saturated. Denote by $f_\ell\in\operatorname{Hom}(\mathcal S,R)$ the functional obtained by evaluating a compact Selmer class locally against $z_\ell$, identifying $R$ with $(p^{-e}\mathbf Z)/\mathbf Z$. Local duality identifies the entire $p$-primary Weil–Châtelet group at $p$ with $\mathbf Q_p/\mathbf Z_p$ after the choice of the indicated local basis. Its pairing against $\mathcal S$ is given by multiplication of the local coordinate by the integral row $\lambda_p$.

For a finite tuple of local $p$-primary Weil–Châtelet classes, existence of a global class with exactly that tuple and zero elsewhere is equivalent to its annihilating $\mathcal S$ in the sum of the local pairings. This is the Cassels dual exact sequence; the finite-level version and passage to the unrestricted period can also be seen directly. Choose a common level $m_0$ for the local classes. For $m\ge m_0$, finite Selmer-structure duality globalizes the tuple with global exponent at most $p^m$ exactly when it annihilates the image of $\operatorname{Sel}_{p^m}$ in $\operatorname{Sel}_{p^{m_0}}$ under lowering. At level $m_0$ these decreasing images eventually stabilize and equal the image of the compact inverse limit by finiteness and compactness. This proves the equivalence and produces a torsor of finite $p$-power global period. See also the [generalized Cassels–Tate dual exact sequence](https://www.intlpress.com/site/pub/files/_fulltext/journals/mrl/2009/0016/0005/MRL-2009-0016-0005-a006.pdf).

Write $\Lambda=p^{-u}\lambda_p:\mathcal S\to\mathbf Z_p$, which is primitive. The allowed period-$p^a$ compensators yield exactly the subgroup of the $\Lambda$-line of order $p^{(a-u)_+}$ in $\operatorname{Hom}(\mathcal S,\mathbf Q_p/\mathbf Z_p)$. Thus $f_\ell$ can be compensated if and only if it belongs to the subgroup of that line of order
$$
                              p^{\min(e,(a-u)_+)}.                      \tag{4}
$$
The minus sign needed in global reciprocity changes no subgroup. This also gives the minimum possible local period at $p$ for every individual $\ell$. It is one for $f_\ell=0$. If $f_\ell$ lies on the line and has exact order $p^j>1$, the minimum equals $p^{u+j}$. No finite choice works off the line. In particular a nonzero minimal compensating period detects the loss $u$ integrally. The restriction to caps therefore records more than just the unbounded assertion.

## Moving marks and the actual ordinary class relation

The image of $\mathcal S$ at level $e$ is its free quotient $\mathcal S/p^e\mathcal S$. To see the kernel, view finite Selmer classes inside the $p^\infty$-Selmer group using vanishing of global invariant $p$-torsion, and identify $\mathcal S$ with the Tate module of that group. Equivalently apply the Kummer sequences and (3). The image is precisely the stable reduction of the higher Selmer images. Via projection to the connected slot over $K$, uniform Chebotarev translation evaluation of these classes fills $\operatorname{Hom}(\mathcal S,R)$, already over the connected division field. The proof is the single-curve argument of [R2360](../notes/2026-12-12-one-rational-place-simultaneously-tests-distinct-study-primes-and-fixed-cm-twists-without-a-degree-loss.md): restriction from $K$ injects the finite Selmer space since the division group is abelian with a nontrivial scalar modulo $p$, and evaluation is full by finite duality. The opposite residual phase is independent by its separate inertia. Relative to a compatible choice of the finite torsion basis and the prime upstairs the resulting functional is uniform; changing generators only multiplies the functional by a unit, preserving all the subgroups counted here.

The annihilator of $W^0$ has size $p^{e(s+1)}$ since $W^0$ is a direct summand in $\mathcal S$. The entire compensating line lies inside it. Counting (4) in that annihilator gives (1), and counting it in the full group gives (2). The large-cap threshold reads the slope with one fewer genuine point mark than the test in which the only permitted bad place is $\ell$. It also shows that in the finite case $s=0$ every prime with the reduced marks succeeds, with the uniform local cap $p^{e+v}$.

Here is the ordinary class group test more explicitly. Put
$$
 B_m^0=\mathrm{Cl}(F_m)/(p^m,\delta-\psi_m(\delta):
                         \delta\in\operatorname{Gal}(F_m/K))
                                \mathrm{Cl}(F_m).
$$
Use the large nonanomalous primes with the old-place exclusions in R2152 and R2352; at each fixed bad place the needed nontrivial residual decomposition action holds after finitely many exclusions. These papers identify $B_m^0=C/p^m C$ with norm as reduction, for a finitely generated $\mathbf Z_p$-module $C$. Its finite dual is the usual one-slot subgroup with zero localization at the study places and the designated old places. The old local pro-$p$ point groups vanish there for all sufficiently large $p$. Of the two study places of $K$, the local Kummer condition of the one slot at the opposite place is zero, by nonanomalous reduction. At the connected place it is the single rank-one point localization over $\mathbf Q_p$. Conjugation supplies the discarded slot when returning to the rational curve. Consequently the inverse limit of the finite strict groups under lowering equals
$$
                   \operatorname{Hom}_{\mathbf Z_p}(C,\mathbf Z_p)
                                  =\ker(\lambda_p:\mathcal S\to\mathbf Z_p).
                                                                        \tag{5}
$$
On the class-group side the lowering map on characters is reduction of their values and descends along $C/p^{m+1}C\to C/p^mC$. Equivalently it is dual to extension of ideals. Indeed if $j_m$ denotes ideal extension and $N_m$ norm, $j_mN_m=p$ on $B_{m+1}^0$, by the trace of the last $p$ scalars. Extension is defined on the scalar quotients since its image is fixed by the last Galois subgroup and hence killed by $p^m$ there. Norm is onto. It follows that $j_m$ is multiplication by $p$ from $C/p^mC$ to $C/p^{m+1}C$. Local Kummer restriction gives the same character transitions. Thus (5) retains the strict condition at the level of compact groups even when finite strict images do not lift along the whole tower.

The unrestricted row test (4) is exactly that $f_\ell$ vanish on $\ker\lambda_p$ modulo $p^e$, because $\Lambda$ is primitive. On (5), Artin evaluation at $w$ is $f_\ell$ up to one fixed local unit. Hence the scalar ordinary class of $w$ in $C/p^e C$ has zero image in $(C/C_{\rm tors})/p^e$. Writing a lift of this class in free plus finite coordinates shows this is equivalent to
$$
            [w\mathcal O_{F_{e+c}}]=0\quad\hbox{in }B_{e+c}^0
                         \quad\hbox{for some }c\ge0.                  \tag{6}
$$
In particular one may take $c$ at most the exponent length of $C_{\rm tors}$. Condition (6) concerns the displayed scalar quotient of the ordinary class group. It may be written as $w\mathcal O_{F_{e+c}}=(z)\mathfrak a^{p^{e+c}}\delta(\mathfrak b)/\mathfrak b^b$, with $\delta$ a generator of the cyclic division group and $\psi_{e+c}(\delta)=b$ in $\mathbf Z/p^{e+c}$; $z$ has no ray congruence. The derivation uses the new local compensation description to interpret the already known ordinary quotient.

## Several different study primes on a single rational torsor

Let $P$ be any finite collection of the allowed split primes, choose $e_p\ge1$, and put $N=\prod p^{e_p}$. At a single oriented good moving prime above $\ell$ impose the common linear phases and, for each $p$, the $r-1$ strict point marks above. Seek one $E$-torsor whose local period at $\ell$ is $N$, with local periods dividing $p^{a_p}$ at the individual study primes $p$ and trivial at all other places. The torsor can have arbitrary finite global period. The relative density is exactly
$$
             \prod_{p\in P}
              p^{-e_p(s_p+1)+\min(e_p,(a_p-u_p)_+)}.                  \tag{7}
$$
Across distinct $p$ the joint evaluations are independent by the derived-group and separate-inertia proof of R2360, applied before imposing the strict point marks. Taking and summing the primary components proves that the separate local specifications yield a single torsor on the original curve. In particular $a_p=e_p+v_p$ for each $p$ gives $\prod p^{-e_ps_p}$, and equivalently one may require simultaneous eventual (6) for all $p$.

For rank two and squarefree $N$, the strict rational-point marks for all $p$ can be supplied by just one actual rational point. Choose a Mordell–Weil basis $P_1,P_2$ and identify the primitive kernel of the normalized row $p^{-v_p}\lambda_p|W$ at level one with a line in $\mathbf F_p^2$. Choose integral coefficients whose pair is a nonzero generator on each line by the Chinese remainder theorem. The resulting $Q_N=xP_1+yP_2$ supplies exactly one connected division mark at all $p$. The relative degree of its common marking field over the connected linear division fields is precisely $N$ by full Kummer evaluation and the nonzero projections. The original single-curve threshold from (9) in R2360 applies to (7) at the given caps; in particular, unbounded $N^2$ times this density on squarefree $N$ would produce infinitely many finite usual primary groups for the same fixed rank-two positive-sign curve. The existence of a horizontal excess over this threshold remains open.
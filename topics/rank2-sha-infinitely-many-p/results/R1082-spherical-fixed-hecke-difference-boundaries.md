# R1082：原CM球向量的固定Hecke差分与有限有理差分方程边界

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

承接[固定Hurwitz–Bernoulli原阶比较](R1082-fixed-hurwitz-bernoulli-original-order.md)。那里真实四Hecke退化给全整序列，却不能返回原球向量。本篇证明两个更精确的限制：不存在有限层Hecke差分原函数，且实际线性化坐标内不存在有限有理线性差分方程。它们不提供原BDP低阶非零。

Use the original elliptic curve $E:y^2=x^3-137^2x$, its rational modular parametrization $\phi$ and the conductor-one $\mathbb Q(\sqrt{-7})$ point $x_0$ on $X_0(N)$ with the full $\Gamma_0(N)$-orientation. Put $\ell=11$ and $\alpha=2+\sqrt{-7}$, of norm $\ell$. In the lattice defining $x_0$, multiplication by $\alpha$ is a rational matrix $h$ fixing the complex uniformizing point. Its component at $\ell$ translates by one vertex on the split apartment of the tree of $\operatorname{PGL}_2(\mathbb Q_\ell)$. Indeed $\mathcal O_{-7}\otimes\mathbb Z_\ell=\mathbb Z_\ell\times\mathbb Z_\ell$, the marked maximal-order lattice decomposes in the two summands, and $\alpha$ is a unit on one and a uniformizer on the other. At all other finite primes it preserves the lattice and the original tame level, including the chosen cyclic subgroup at each divisor of $N$. The good prime $\ell$ is inert in $\mathbb Q(i)$, so $a_\ell(f_E)=0$. This follows directly from its CM character, or from the curve involution on $x^3-137^2x$ over $\mathbb F_\ell$ since $-1$ is a nonsquare there.

Write $v$ for the norm-one $\operatorname{PGL}_2(\mathbb Z_\ell)$-invariant vector in the unitary local representation of $f_E$, and $g$ for the operator of $h$ on it. Either choice of translation direction gives the same formulas below. The adelic realization of the pulled-back holomorphic differential along the actual rational branch gives $g^iv$ at $\ell$ with the unchanged outside vector. This uses differentials: a branch $z\mapsto hz$ pulls back $f_E(hz)d(hz)$, so the Jacobian factor is included. Summing the $\ell+1$ pullbacks at weight two is the classical Hecke operator $T_\ell$ with eigenvalue $a_\ell$. In adelic terms left rational translation moves $h$ to the finite right action, and the outside components act trivially on the level vector. A change to the opposite adelic convention replaces $g$ by $g^{-1}$ throughout.

Use the Hermitian form linear in the first variable. Its spherical coefficient $F(d)$ is a function of the tree distance. The adjacency eigenrelation gives
$$
 F(0)=1,\qquad (\ell+1)F(1)=0,\qquad
 F(d-1)+\ell F(d+1)=0\quad(d\ge1).
$$
Consequently
$$
 \langle g^j v,v\rangle=F(|j|),\qquad
 F(2a)=(-1/\ell)^a,\qquad F(2a+1)=0 .
 \tag{1}
$$

## A fixed Hecke translate cannot supply the original vector as a finite difference

On the smooth local representation define
$$
 \mathcal P(w)=\sum_{j\in\mathbb Z}\langle w,g^jv\rangle .
 \tag{2}
$$
It converges absolutely. Each smooth vector is a finite linear combination of translates of $v$ by irreducibility, and for a fixed translate based at a vertex $x$, the distances from $x$ to $h^jo$ grow as $|j|+O_x(1)$. Equation (1) bounds every resulting series geometrically. Unitarity and reindexing give $\mathcal P((g-1)w)=0$, while
$$
 \mathcal P(v)=1+2\sum_{a\ge1}(-1/\ell)^a
               =\frac{\ell-1}{\ell+1}=\frac56\ne0 .
 \tag{3}
$$
Thus $v$ is not in $(g-1)$ of the smooth representation, and in particular is not a third finite difference in it. The conclusion also applies if a putative finite-level automorphic supplier were allowed additional components: first project to the isotypic cuspidal representation of $f_E$ and pair all outside-$\ell$ factors with its fixed vector. These operations commute with $g$ and retain smoothness. Equivalently only the $\ell$-cyclic cuspidal representation enters (2).

The exact trace from the common length-three level illustrates the distinction. The full oriented non-backtracking paths from the base vertex have cardinality $(\ell+1)\ell^2$. The average of its $i$th-vertex map, $0\le i\le3$, is the spherical average at distance $i$, since each permitted prefix has equally many extensions. Projecting the differential of the algebraic third difference of $\phi$ to the original level therefore gives, after dividing this trace by its degree,
$$
 (F(3)-3F(2)+3F(1)-F(0))\,\phi^*\omega
       =(-1+3/\ell)\phi^*\omega=-\tfrac8{11}\phi^*\omega .
 \tag{4}
$$
The trace in (4) includes every branch and changes the marked CM centers. It does not transfer a single-center Taylor vanishing law through all branches. In the $\ell$-split ring-class tree the descending vertices at exact conductor $\ell^i$ above a conductor-one maximal-order horizontal orbit have actual Picard masses $(\ell-1)\ell^{i-1}$ for $i\ge1$. For example at conductor $\ell$ the two horizontal terms of the Hecke neighbor sum have to be removed before taking this packet. Formula (4) does not identify one character of this packet with the original source.

## No finite rational linear difference equation in the actual linearizing coordinate

Let $W$ be the fixed horizontal coordinate of the original local self-isogeny as in the Taylor construction, normalized by $W=s+O(s^2)$, with $W(hz)=\delta W(z)$, $\delta=\alpha/\bar\alpha$ or its reciprocal. On the upper half-plane the coordinate is a nonzero constant times $(z-z_0)/(z-\bar z_0)$: the latter is a diagonalizing coordinate for the elliptic real matrix $h$ at its fixed point, and uniqueness of a linearizing coordinate with prescribed derivative follows formally because $\delta$ has infinite order. Let $G(W)=\int_{x_0}^x\phi^*\omega$ be the normalized analytic primitive, continued to the upper half-plane by integration. For every finite set of distinct $i\in\mathbb Z$ the functions $1,G(\delta^i W)$ are linearly independent over $\mathbb C(W)$.

First the differentials $g^iv$ for distinct $i$ are linearly independent over constants. Their Gram matrix has kernel $F(|i-j|)$. The absolutely convergent Fourier series of this kernel is
$$
 \sum_{j\in\mathbb Z}F(|j|)e^{ij\theta}
 =\frac{1-\ell^{-2}}
        {1+2\ell^{-1}\cos(2\theta)+\ell^{-2}}>0.
 \tag{5}
$$
Integration against the squared absolute value of a nonzero trigonometric polynomial proves strict positive definiteness for every finite set, so every constant relation among their integrals and $1$ is zero after differentiation and then evaluation.

Now suppose $\sum_i R_i(W)G(\delta^iW)+R_*(W)=0$ for rational functions. Choose one nontrivial parabolic element at the cusp infinity in the intersection of the finitely many conjugate levels on which all the differentials are holomorphic cusp differentials. Such an element exists since all $h^i$ are rational and the levels are commensurable. All integrals are fixed by this element: their period around this cusp vanishes because their local cusp expansions have zero constant term as differentials in $dq/q$. Let $m$ be its Möbius action in the actual coordinate $W$. Applying its powers leaves every primitive unchanged and replaces all coefficient arguments by $m^k(W)$. For any generic value of $W$, these arguments are infinitely many distinct points. Hence the rational function of an independent variable $Z$
$$
 \sum_i R_i(Z)G(\delta^iW)+R_*(Z)
$$
vanishes identically. Evaluation at every ordinary $Z$ now gives constant linear relations on an open set of $W$, and the preceding independence forces all $R_i(Z),R_*(Z)$ to vanish. This proves the asserted independence. In particular the actual primitive does not furnish a scalar finite-order linear $\delta$-difference module over $\mathbb C(W)$ whose algebraization could be invoked. The proof is specific to this genuine original local Hecke action, and supplies no nonvanishing of a central $p$-adic coefficient by itself.
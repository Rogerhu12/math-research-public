# R1748 — Exact largest cyclic capitulation and smallest point norm at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md)。以下保留全部证明正文。

# Exact largest cyclic capitulation and smallest point norm at every depth

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and the sufficiently large primes $p$ split in $F$ and $\mathbf Q(\sqrt{-3})$. Use the cyclic degree-$p^B$ split fields $D/F$ of [the orbit index theorem](../notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md) on which the conductor trace $P_D$ spans a rational orbit of dimension $p^B-1$. Write $G=\langle\sigma\rangle$, $N=\sum_{g\in G}g$, $M_L=E(L)^\wedge_p$, and
$$
 T=\Sha(E/\mathbf Q)[p^\infty]=\Sha(E/F)[p^\infty],\qquad
 C_D=\ker(T\to\Sha(E/D)[p^\infty]),\qquad
 U_D= NM_D/p^B M_F .
$$
The identification uses the vanishing of the negative primary. Define $w_*=\frac12\operatorname{length}T$, with value $\infty$ if the group is infinite.

For **every** $B\ge1$,
$$
 \boxed{\quad
    \max_D\operatorname{length} C_D=\min(B,w_*),\qquad
    \min_D\operatorname{length} U_D=B-\min(B,w_*) .
       \quad}                                                       \tag{1}
$$
For each field the two lengths sum to $B$. Even the restriction kernel on the entire $p$-primary Weil–Châtelet group equals $C_D$. For each prescribed maximum depth one may attain (1) and the index minimum simultaneously in one cyclic tower at all depths up to that maximum. No small-dimension hypothesis is needed. When $T$ is finite, at an attaining field the point norm modulo $p^B M_F$ can be taken to be cyclic, generated for $B>w_*$ by $p^{w_*}$ times a primitive rational point vector with any prescribed nonzero residual direction.

In particular the original usual primary is finite precisely when at some depth **every** such full orbit field has a point with norm outside $p^BM_F$. Conversely, if $T$ is infinite there are full orbit fields at every depth where every point norm lies in $p^B M_F$, also after excluding any finite set of conducting primes. The proof uses only the ordinary graph, point saturation and elementary duality over a cyclic order.

## The residual image of the full trace kernel

Put $z=(\sigma-\sigma^{-1})/2$, $R=\mathbf Z_p[G]/(N)$ and $R_0=R/zR=\mathbf Z/p^B$. Use the alternating matrix of [the actual point formula](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md) at wild augmentation. Write $\mathcal A$ for its lift over $\mathbf Z_p[[v]]$ with $v=\sigma-1$, $A_0=\mathcal A(0)$, and
$$
       L=\ker(\mathcal A:R^{d+1}\to R^{d+1}),\qquad
       Y=\operatorname{im}(L\to R_0^{d+1}).
$$
The ring $R$ is the quotient by $\nu=((1+v)^{p^B}-1)/v$. Each nontrivial character has compact rank one, occupied by a point, by the actual point formula. Thus $L\otimes\mathbf Q_p$ is free of rank one over $R\otimes\mathbf Q_p$. Multiplication by $z$ is injective on $R$, so $L\cap zR^{d+1}=zL$. It follows that
$$
           Y\simeq L/zL,\qquad |Y|=p^B,\qquad
     Y\subseteq\ker(A_0\bmod p^B)=\operatorname{Sel}_{p^B}(E/F).     \tag{2}
$$
Indeed the determinant valuation of $z$ on $L$ equals that on $R$, which is $B$. The finite kernel equality uses the same graph in the original field. In particular the old completed point group modulo $p^B$ embeds in this kernel.

There is a fiber product presentation
$$
          \mathbf Z_p[G]=\mathbf Z_p\times_{R_0} R,
$$
by the two ideals $(v),(\nu)$ with intersection $(v\nu)$. The trace to $F$ on compact classes is the first projection. A vector in the compact kernel is a point exactly when its old projection is a point, since every other character is occupied with multiplicity one and the point subgroup is saturated. Consequently
$$
            U_D=Y\cap(M_F/p^B M_F).
                                                                    \tag{3}
$$
Also the trace-zero point module is $zL$ under the inclusion $R\simeq z\mathbf Z_p[G]$, sending a parameter $y$ to $zy$ with any lift to the full group ring. The image of $zM_D$ therein corresponds to the inverse image of the intersection (3) in $L$. The augmentation generators $z$ and $\sigma-1$ differ by a unit. Inflation-restriction and cyclic cohomology therefore identify the full Weil–Châtelet kernel with $Y/U_D$. Here passing from $E(D)$ to $M_D$ does not change this cohomology, since it is killed by $p^B$ and the cyclic resolution commutes with flat completion.

For the actual projection of $Y$ to $T[p^B]$, every image class dies in $D$. To see this, take $y\in L$ and a lift $\widetilde y$ to free parameters in $\mathbf Z_p[G]$. The vector $(N-p^B)\widetilde y$ lies in the integral matrix kernel, since $\mathcal A\widetilde y$ is a norm multiple. Its augmentation is zero, so it is a point. Modulo $p^B$ its parameter is exactly restriction of the class of $y$ in (2). This proves the claim. The image has order $|Y/U_D|$ by Kummer, so it is the entire Weil–Châtelet kernel. In particular the sum of the two lengths is $B$.

## A square of the norm polynomial

Suppose $T$ is finite and $w=w_*$. Put $A_0$ in the constant basis of the orbit index theorem. Its nonzero block $A'$ has pairs $p^{a_i}J_2$, $1\le i\le f$, with $\sum_i a_i=w$ and $J_2$ the standard two-dimensional alternating matrix. The full zero block is the old point space. We show $\operatorname{length} C_D\le w$.

For any two vectors in $L$ take formal lifts $u,u'$. Then
$$
                        u^{\rm t}\mathcal A u'\in(\nu^2).           \tag{4}
$$
Indeed $\mathcal A u,\mathcal A u'$ are divisible by $\nu$. Modulo $\nu$, the pairing of $u$ with $\mathcal A u'/\nu$ is zero after inverting $p$. On each field factor, if $u'$ is nonzero there, $u$ is its multiple and alternation gives the assertion. If $u'$ vanishes there, use the equal expression $-(u')^{\rm t}\mathcal A u/\nu$. Since $R$ is torsion-free over $\mathbf Z_p$, this proves (4).

For $\bar u\in Y$, denote the finite block of $u(0)$ by $u_f$. Then $p^{-B}u_f$ is in $(A')^{-1}\mathbf Z_p^{2f}$. Its class modulo $\mathbf Z_p^{2f}$ is well-defined and the kernel of this map on $Y$ is (3). The finite module
$$
                  (A')^{-1}\mathbf Z_p^{2f}/\mathbf Z_p^{2f}
$$
has a perfect alternating pairing $x^{\rm t}A'y$ modulo $\mathbf Z_p$, and length $2w$. Evaluation of (4) at zero shows that the image of $Y$ is isotropic for this pairing, since $\nu(0)=p^B$. Its length is at most $w$. This argument does not need to identify the pairing with any particular normalization of Cassels–Tate.

## The old point intersection on an attaining path

Use the alternating path of the orbit index theorem, with notation $f,w=\sum_{i=1}^f a_i,s_i,H,\widetilde I,I$ there, allowing $\delta$ to be positive. In particular
$$
 \widetilde I=(m_i:0\le i\le f),\qquad
                  m_i=p^{s_i} z^{2(f-i)},\qquad
                  H=\sum_{i=0}^f m_i h_i
$$
with formal columns $h_i$. Their constants reduce to nonzero multiples of the independent $x_{i+1}$ of that path. The first $f$ of these are independent modulo the residual compact positive kernel. The last lies in that kernel. We can take it outside the point plane if $\delta>0$, or in any prescribed line of the plane if $\delta=0$.

By (5) of that theorem each $y\in L$ is $rH$ with $rI\subseteq R$ in the rational order. Thus
$$
                     y(0)=\sum_i (r m_i)(0)\, h_i(0)\pmod{p^B}.     \tag{5}
$$
This is evaluation of the integral products $r m_i$ in $R_0$. If $\delta>0$ the columns on the right are independent modulo the point plane after reduction modulo $p$. Since the old point lattice is primitive in the free parameter module by residual injection, their span has zero intersection with the point lattice modulo $p^B$ by a unit minor. This gives $U_D=0$.

If $\delta=0$, $h_f(0)=p^{-w}H(0)$ belongs to the old point lattice. Indeed the matrix times $H$ is zero as a formal identity by the Pfaffian relation and cancellation of $z^{\delta+1}$. Thus $A_0 h_f(0)=0$ integrally. The zero block is entirely points, and $h_f(0)$ is primitive. The same independence argument for the other columns shows that the intersection in (3) is contained in the line of $h_f(0)$, with coefficients as in (5) for $i=f$.

Here the order of the last monomial $m_f=p^w$ in $I/zI$ divides $p^{\max(B-w,0)}$, for **every** $B$. In fact put $c=\max(0,w-B)$. In $\mathbf Z_p[[v]]$ one has
$$
                  p^c\nu\equiv p^{B+c}\bmod z\widetilde I.          \tag{6}
$$
To verify (6), use $v$ instead of $z$ in the monomial ideal since they differ by a unit. For $j\ge1$ the coefficient of $v^j$ on the left is divisible by $p^{B+c-v_p(j+1)}$ whenever present. If $j\ge2f+1$, $v^j$ already lies in $z\widetilde I$. Otherwise the required valuation is $s_{f-\lfloor(j-1)/2\rfloor}$. This holds because $w-s_{f-\lfloor(j-1)/2\rfloor}\ge\lfloor(j-1)/2\rfloor$ and $v_p(j+1)\le\lfloor(j-1)/2\rfloor$ for $p\ge5$. This proves (6). In $R$ we have $\nu=0$. Applying the integral map $I\to R$ of multiplication by $r$ now shows that $(r m_f)(0)$ in (5) is divisible by $p^{\min(B,w)}$. Conversely $H$ itself belongs to $L$ and gives $p^w h_f(0)$. Thus
$$
                U_D=\langle p^w h_f(0)\bmod p^B\rangle .
$$
The vector is positive since the last Pfaffian entry in (4) of the orbit index theorem had one extra degree. This proves the attainment in (1). All arguments apply to each lower depth with the same support and formal path, which proves the simultaneous assertion.

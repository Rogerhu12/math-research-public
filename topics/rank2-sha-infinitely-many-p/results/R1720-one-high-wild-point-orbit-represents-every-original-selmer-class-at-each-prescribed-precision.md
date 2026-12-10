# R1720 — One high wild point orbit represents every original Selmer class at each prescribed precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)。以下保留全部证明正文。

# One high wild point orbit represents every original Selmer class at each prescribed precision

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, and take sufficiently large good ordinary $p$ with $E(\kappa_v)[p]=0$ at $v\mid p$ in $F$. This includes all sufficiently large $p$ split in both $F$ and $\mathbf Q(\sqrt{-3})$. Indeed $E$ has a rational point of order three, so at such a prime the Hasse interval excludes a multiple of $p$ as the group order, since the only candidate is $p$ itself. Write $S=\operatorname{Sel}_p(E/\mathbf Q)$ and $d=\dim S$ even as before. Take $d\ge4$ and $b\ge1$.

Use the tame split field $D/F$ of [the codimension-three construction](../notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md) at this precision. Write $F_m$ for the degree-$p^m$ anticyclotomic layer in the ring class tower, $L_m=DF_m$ and $G_m=\operatorname{Gal}(L_m/F)$. Then for some $a$ depending on $D,p$ and **every** $m\ge a+b$, there exists a point $V\in E(L_m)$ of trace zero to $L_a$ such that
$$
 \boxed{\quad
    \operatorname{res}_{L_m/F}\operatorname{Sel}_{p^b}(E/F)
      =\left((\mathbf Z/p^b)[G_m]\cdot\operatorname{Kum}_{p^b}(V)\right)^{G_m}.
       \quad}                                                       \tag{1}
$$
In particular the whole $\Sha(E/F)[p^b]$ vanishes upon restriction to $L_m$. The same holds for the original rational primary at this precision. For the positive sign one may pass to the field fixed by a reflection, by averaging the point representatives at odd $p$ and using restriction and corestriction. The proof uses no nonvanishing assumption on a tame derivative or on its constant scalar. The field depends on the precision. The case $d=2$ already gives zero original primary by Kummer.

## Ordinary conditions and the wild group algebra

For finite abelian $p$-extensions as here, the [integral alternating graph presentation](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md) applies also over $L_m$, with the following local justification. At $v\mid p$ put $A_s=E[p^s]$ and let $A_s^+,A_s^-$ denote the connected submodule and the étale quotient for good ordinary reduction. Over every completion $B$ in the extension the finite local condition is
$$
                 \ker\left(H^1(B,A_s)\to H^1(B,A_s^-)\right).       \tag{2}
$$
The residual étale line has no invariants there, since a nontrivial residue eigenvalue stays nontrivial under a $p$-power residue extension. The connected line also has no invariants, by its cyclotomic inertia on the prime-to-$p$ part. The global-to-local notation here uses ordinary finite flat torsion, equivalently elliptic Kummer conditions. The Kummer image maps to zero on the étale quotient since the reduction group has no $p$-part and formal points admit division in the connected group over the algebraic closure. Conversely the kernel is isomorphic to $H^1(B,A_s^+)$ by the invariants assertion, of size $p^{s[B:\mathbf Q_p]}$ by local duality with the étale line and the local Euler characteristic. This is the size of the local point quotient by the formal group and absence of $p$-torsion, giving (2).

After induction to $F$, use (2) with the multiplicity module of the group algebra by Shapiro. It is functorial under projections. It pulls back under the socle inclusion because the quotient of the étale coefficient modules is filtered by the same residual étale line with no invariants. Thus the strict and graph injectivity arguments hold unchanged, and the finite conditions at the nonauxiliary places are self-dual by elliptic duality. The auxiliary test places can still be chosen split in $L_m$ and the division field through precision $s$, since the added abelian field has scalar weight zero. The specialization discarding just the wild part is the tame graph for $D$ at the same auxiliary set: project the relaxed solutions, which cover all the specialized parameters, and use uniqueness there. This specialization is trace on classes. At full augmentation the graph describes the original group over $F$.

Write $R_s=(\mathbf Z/p^s)[G_m]$, $\mathcal A_s$ for the resulting alternating matrix of odd size $d+1$, and $f_s$ for its signed vector of submaximal Pfaffians. The norm, parity and reduction conclusions of the integral construction apply. In particular $f_s$ gives an element $U_s$ of $\operatorname{Sel}_{p^s}(E/L_m)$.

## Why the Pfaffian is in the point space on every occupied character

Here we give a criterion that does not require an upper bound on the Selmer rank on a character. For every $x$ in the matrix kernel one has
$$
                          f_s\wedge x=0                              \tag{3}
$$
in the exterior square of the ambient free module over $R_s$. Indeed for each $i,j$, the vector $(f_s)_i e_j-(f_s)_j e_i$ belongs to the image of $\mathcal A_s$. Delete row and column $i$, and multiply the remaining even alternating submatrix by its Pfaffian adjugate, inserting zero in the deleted row of the multiplier. Up to the common sign the product on the other rows gives $(f_s)_i e_j$. The deleted row entry is $-(f_s)_j$ by the Pfaffian expansion. Alternatively this last identity follows by pairing with $f_s$ over the universal integral polynomial ring and cancelling the nonzero polynomial $(f_s)_i$, then specializing. Pairing with $x$ proves (3).

Take a subsequence as $s$ grows with compatible limiting reductions of the $U_s$ at every fixed precision, using finiteness. Denote the limit by $U$ in $K=T_p\operatorname{Sel}_{p^\infty}(E/L_m)$. For every $X\in K$ and any pair of $\mathbf Z_p[G_m]$-linear forms $\ell_1,\ell_2:K\to\mathbf Z_p[G_m]$ we have
$$
                   \ell_1(U)\ell_2(X)-\ell_2(U)\ell_1(X)=0.          \tag{4}
$$
Indeed $K/p^s$ embeds in the finite Selmer kernel, and each form modulo $p^s$ extends to the full ambient free $R_s$-module. To see this, compose with extraction of the identity coefficient and inclusion of $\mathbf Z/p^s$ in $\mathbf Q/\mathbf Z$ by division by $p^s$. Extend the resulting additive character by divisibility, and recover the equivariant map by using its evaluations at all inverse translates as the coefficients. Apply the two extensions to (3) with $x=X\bmod p^s$. At any fixed smaller precision the difference between $U_s$ and $U$ becomes zero along the subsequence, so the same is true after applying the extensions. More explicitly, the ambient graph parameter of a class reducing to zero is a multiple of that smaller power of $p$, since the parameter is a linear projection of the split local coordinates with compatible reductions. This proves (4) even though the auxiliary set may vary with $s$.

After tensoring with $\overline{\mathbf Q}_p$ these forms span the dual on each character factor by semisimplicity and clearing denominators. Hence the projection of $U$ is zero whenever the corresponding compact Selmer multiplicity is greater than one. On a factor of multiplicity one with a nonzero point the projected vector belongs to the point space. Thus **on every character admitting a nonzero point**, the component of $U$ belongs to the rationalized point space.

## A relative difference and its old fixed vectors

Choose $a$ as in [the high wild character theorem](../notes/2026-12-10-every-high-wild-character-over-a-fixed-tame-split-field-has-an-actual-point.md) for $D$. Let $\gamma$ generate the wild factor of $G_m$ and put
$$
                     z=\gamma^{p^a}-1,\qquad V'=zU .
$$
This kills all characters of wild order at most $p^a$. On every remaining character the preceding criterion applies. Therefore $V'$ is in $E(L_m)^\wedge_p$ by saturation of this lattice in $K$, since the quotient is $T_p\Sha(E/L_m)$ and is torsion-free. Its trace to $L_a$ is zero. No assertion that $U$ itself is a point on the lower characters is needed.

We verify the fixed vectors first for $zU_s$ reduced to precision $b$. Put $R=R_b$ and let $\lambda$ be any column over $R$ satisfying $\lambda^{\rm t}z f_s=0$ modulo $p^b$. Then
$$
               \lambda^{\rm t} f_s\in N_{L_m/L_a}R .
$$
Indeed the invariants of the regular representation under the subgroup generated by $\gamma^{p^a}$ are precisely its norm multiples. Upon projecting all wild variables to one, this multiple vanishes, since $p^{m-a}$ is divisible by $p^b$. The projected relation therefore annihilates the tame Pfaffian over the tame group ring. Applying (6) of the codimension-three construction to this tame relation shows that the full augmentation of $\lambda$ is in the image of the augmented alternating matrix. Consequently for every parameter $y$ of the augmented kernel, $\lambda^{\rm t}N_{L_m/F}y=0$. The perfect group-ring pairing and double annihilation argument there gives
$$
                      N_{L_m/F}y\in R\, z f_s .
$$
These vectors are precisely the restricted original classes, and conversely all fixed vectors of the finite kernel have this shape, as one sees in the split graph. Taking stabilized reductions proves (1) for the completed point $V'$. Finally choose an actual point in the integral trace kernel congruent to it modulo $p^b$, by flatness of completion on the finitely generated point groups. This proves (1). Over a reflection subfield the invariant positive combinations of the points descend after applying the sum with their reflection and inverting two modulo $p^b$. Restriction there is injective at this precision.

The fixed-vector equality detects actual capitulation, including on divisible classes. It supplies no bound independent of $b$ on the exponents killed by a fixed field, which would be needed to infer finiteness from such a bound.

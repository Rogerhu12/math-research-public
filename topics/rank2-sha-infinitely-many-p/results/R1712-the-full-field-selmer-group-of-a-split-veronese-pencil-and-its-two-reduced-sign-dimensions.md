# R1712 — The exact dimension of both signs on the full split Veronese field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-field-selmer-group-of-a-split-veronese-pencil-and-its-two-reduced-sign-dimensions.md)。以下保留全部证明正文。

# The full field Selmer group of a split Veronese pencil and its two reduced sign dimensions

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, $k=\mathbf F_p$, $d=n+2=\dim\operatorname{Sel}_p(E/\mathbf Q)$ even, $r=d-1<p$. Let $D/F$ be the bicyclic extension from two independent acyclic split directions. Assume the entries of the [Pfaffian vector](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md) on this pencil are a basis of the binary forms of degree $r$. This is the complete Veronese condition. Only the vector $P$ is used in this hypothesis, so the first actual trace polynomial $Y=A P$ may have a nonconstant factor.

Write $G=\operatorname{Gal}(D/F)$, $\delta=\operatorname{corank}\Sha(E/\mathbf Q)[p^\infty]$, and $C$ for $\Sha(E/D)[p^\infty]$ modulo its maximal divisible subgroup. Then
$$
       \boxed{\quad
       \dim\operatorname{Sel}_p(E/D)=p^2+d(d-1),\qquad
       \operatorname{tr}_{\pm}\operatorname{Sel}_p(E/D)=d-1,\quad}    \tag{1}
$$
where $\operatorname{tr}_{\pm}$ denotes the **integer** dimension of the positive sign minus the dimension of the negative sign for reflection. The reduced groups satisfy
$$
          \dim C^-[p]=\frac{d(d-2)}2,\qquad
          \dim C^+[p]=\frac{d^2}2-2-\delta .                         \tag{2}
$$
These statements use no assumption about which character components are realized by points. If $A$ is constant and nonzero, the negative formula holds for the entire negative usual primary at its $p$-torsion, with no divisible subgroup there.

## Factoring the alternating matrix

Use the [alternating presentation over the split group algebra](../notes/2026-12-10-an-alternating-matrix-over-the-full-split-group-algebra-with-the-prescribed-first-two-blocks.md). Take coordinates
$$
    u=(\sigma-\sigma^{-1})/2,\qquad v=(\tau-\tau^{-1})/2,\qquad
               R=k[u,v]/(u^p,v^p)
$$
for two generators, with inversion negating both variables. These are parameters by their independent linear terms. Lift the alternating matrix arbitrarily to an alternating matrix $B$ over $L=k[[u,v]]$ preserving the parities, so the first $d$ by $d$ block is even of order at least two and the last column is odd. Put $\mathfrak m=(u,v)$.

The vector $f$ of signed submaximal Pfaffians satisfies $B f=0$ by the alternating expansion. Its first $d$ entries have order at least $r$ with degree-$r$ parts a basis of $\mathfrak m^r/\mathfrak m^{r+1}$. Indeed the leading exterior product is the linear row wedged with the Pfaffian power of the quadratic block, which only uses that block on the row kernel. The last entry has order at least $d$. The first $d$ entries are odd and the last is even. Thus the first entries generate $\mathfrak m^r$, and a change of generators takes $f$ to
$$
              f_0=(u^r,u^{r-1}v,\ldots,v^r,0)^{\rm t}.
$$
We may do this preserving reflection. Express each of the first entries in the monomials with even coefficients by averaging, obtaining an invertible matrix by their initial forms. Express the last entry using odd coefficients. Thus $f=U f_0$ with $U$ invertible commuting with the semilinear reflection $\operatorname{diag}(1,\ldots,1,-1)\#$. Replace $B$ by $U^{\rm t} B U$ and use $f_0$ in its kernel.

Let $J$ be the $d$ by $d+1$ matrix with its first $r$ rows $v e_i^{\rm t}-u e_{i+1}^{\rm t}$ for $1\le i\le r$ and its last row $e_{d+1}^{\rm t}$. The rows are a free basis of the relations on $f_0$ over $L$. Indeed remove the last coordinate, reduce a relation modulo $v$ to see that its first coefficient is divisible by $v$, subtract the corresponding adjacent relation, and divide the remaining equality by $v$. Induction and independence give the claim. Since the columns of $B$ annihilate $f_0$ under transposition, $B=J^{\rm t} B'$ and $B'f_0=0$ by injectivity of $J^{\rm t}$. Applying the row statement again gives
$$
                               B=J^{\rm t} H J .                     \tag{3}
$$
Over the fraction field $J$ is surjective, so $H$ is alternating. It is invertible over $L$. Indeed deleting any column of $J$ and applying the Pfaffian congruence formula shows that the submaximal Pfaffians of (3) generate $\operatorname{Pf}(H)\mathfrak m^r$. Invertible congruence on $B$ preserves their ideal by the exterior-power formula, and that ideal was $\mathfrak m^r$. Thus the Pfaffian of $H$ is a unit. All rows of $J$ have target sign minus, since the variables are odd and the last source coordinate is negative. Uniqueness of (3) over the fraction field gives $H^\#=H$. In particular the factorization reduces equivariantly to $R$.

## The exact kernel, with signs

Denote the cokernel of $J$ by $Z$. The last row is split. On the other rows the sole relation among the columns over the power series ring is generated by $(u^r,\ldots,v^r)^{\rm t}$, since $v a_i=u a_{i+1}$ and $u,v$ are coprime. The corresponding graded resolution over $k[u,v]$ gives the Hilbert series
$$
              \frac{r-(r+1)T+T^{r+1}}{(1-T)^2}
                          =\sum_{j=0}^{r-1}(r-j)T^j .
$$
The same computation holds after completion. In particular $Z$ is killed by $\mathfrak m^r$ and reduction to $R$ leaves the cokernel unchanged. Its dimension is $L_0=r(r+1)/2$ and its signed trace is $-\sum_{j=0}^{r-1}(-1)^j(r-j)=-d/2$ since $r$ is odd.

Over $R$, pairing by extraction of $u^{p-1}v^{p-1}$ in a product is perfect and invariant under reflection. Hence $\ker J^{\rm t}$ has the same dimension and signed trace as $Z$ by duality. It is killed by $\mathfrak m^r$, so is contained in $(\mathfrak m^{2p-1-r})^d$, by the same monomial pairing. This lies in $\mathfrak m^r R^d$ since $r<p$. The latter submodule belongs to $\operatorname{im}J$ and is preserved by $H^{\pm1}$. Thus we have the short exact sequence of actual residual modules
$$
        0\longrightarrow\ker J\longrightarrow
        \operatorname{Sel}_p(E/D)\xrightarrow{\,HJ\,}
                             \ker J^{\rm t}\longrightarrow0 .         \tag{4}
$$
Here and in (4) the congruence change of basis is understood. The kernel on the left has dimension $p^2+L_0$. The signed trace on $R$ itself is one by the monomial basis. The domain of $J$ thus has trace $d-1$ and the target has trace $-d$. From its cokernel, the trace on $\ker J$ is $2d-1-d/2$. Adding the trace of the right term gives $d-1$, proving (1).

## The actual primary group

For every degree-$p$ quotient the Pfaffian vector is nonzero, so the dimensions of the first three liftable spaces are $d+1,d-1,1$. The primitive norm kernel consequently has Selmer corank at most one over its coefficient DVR. It has corank at least one by the [reflected alternating pairing](../notes/2026-12-10-a-free-cyclic-selmer-lattice-and-its-entire-divisible-defect-of-every-one-line-switch.md). In detail the reduced quotient has a perfect alternating pairing with self-adjoint rotation, hence an even number of cyclic factors by splitting off two maximal equal cyclic factors at a time. The residual dimension $d+1$ is odd. This argument uses just the norm-kernel polarization and reflection, and applies at acyclic conductors. Every nontrivial rational character orbit thus contributes one copy of its cyclotomic representation to the divisible Selmer group over $D$, regardless of point rank.

There are $p+1$ such orbits. Their combined dimension is $p^2-1$ and each has reflection trace zero since inversion interchanges distinct opposite characters. The original divisible group contributes $3+\delta$ with trace $1+\delta$. These dimensions and traces over $\mathbf Q_p$ give the exact integer dimensions and traces on the $p$-torsion of the divisible Selmer group, by the integral reflection idempotents. There is no residual point torsion over $D$. Subtracting from (1) gives total dimension $d(d-1)-2-\delta$ and signed trace $d-2-\delta$ on $C[p]$, proving (2). When $A$ is a nonzero constant, all $p+1$ orbits are realized by actual points by the [minimum differential theorem](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md). The only divisible usual subgroup then comes from the original positive part, as claimed.

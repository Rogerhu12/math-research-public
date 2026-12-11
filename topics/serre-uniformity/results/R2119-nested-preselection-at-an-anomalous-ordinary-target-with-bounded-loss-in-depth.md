# Nested preselection at an anomalous ordinary target with bounded loss in depth

Use the notation of [the ordinary anomalous computation](R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target.md), with $a_p(A)=\pm1$. Keep the all-types $I,b,N_n$ and the global notation of [the bounded overhead construction](R2119-nested-preselection-at-bounded-degree-overhead-and-root-discriminant-polynomial-in-the-torsion-level.md). Write $K_0=\mathbf Q_{p^2}$ and put $\epsilon=\dim_{\mathbf F_p}A(K_0)[p]\in\{0,1\}$. This dimension is at most one because the formal group has no torsion over $K_0$ and the $p$-part of the residue group has order $p$.

**Theorem.** The same nested constructions giving (1) and (2) of the bounded overhead result hold after replacing the initial torsion field $T_n$ by
$$
 \begin{array}{c|c|c}
 \text{quotient}&T_n^{\rm new}& [T_n^{\rm new}:T_n]\\ \hline
 \text{one row}&R_{n+\epsilon}&p^{2\epsilon}\\
 \text{full torsion}&
 \mathbf Q(A[p^{n+1}])^{\,1+p^n\mathbf F_p X}&p^3 ,
 \end{array}  \tag{1}
$$
where $X\in M_2(\mathbf F_p)$ has irreducible characteristic polynomial in a fixed target basis. More precisely there is a solvable Galois $F'/\mathbf Q$ of absolutely bounded degree and there are nested $M_n$ with
$$
 [M_n:F'T_n^{\rm new}]=N_n,\qquad \log\operatorname{rd}(\widetilde M_n)\ll n\log p .
$$
Every original layer contributes the same factors of exponent $p^{(n-t_j)^+}$ over $M_n L_u(E[a])$, after deleting all classes over $p$ and over true poles. In particular when $\epsilon=0$ the one-row construction has no degree loss from the anomalous residue. The construction is uniform in the original curve.

## 1. Choosing the marked basis in the presence of residue torsion

Use the same $F_*=\mathbf Q(\theta,p^{1/b})$, $\theta$, $F=K_0(p^{1/b})$ and pairs $P_t$ of the bounded overhead construction. Let $H=A_1(F)$ and $H_0=A_1(K_0)$. Only the unramified pair may change. The logarithm calculation for the formal points is unchanged. Inertia averaging decomposes the completed group into $A(K_0)^{\wedge p}$ and its complementary formal summand with logarithm $\bigoplus_{0<i<b}p^{i/b}O$, $O=\mathcal O_{K_0}$. Indeed the residue points are unchanged by inertia, the average is exact since $p\nmid b$, and on the formal group it is the average in the logarithm coordinates.

If $\epsilon=1$, leave both unramified formal points unchanged. Then $A(K_0)^{\wedge p}=H_0\oplus A(K_0)[p]$ by reduction. The same direct summand of order $p$ accounts for all the residue contribution over $F$. The selected points still give the formal bases (4) and (5) in the bounded overhead construction and are independent in $A(F)/p$. The remaining local torsion point will be handled separately.

If $\epsilon=0$, choose a nonzero residue point of order $p$ and lift its $x$-coordinate to $x_0=i+j\theta$ with $0\le i,j<p$. On the fixed short model take
$$
 P=(x_0,\sqrt{x_0^3+cx_0+d_0}).
$$
The square roots lie in $K_0$ by Hensel since the residual ordinate is nonzero. The radicand has norm bounded by a fixed power of $p$. The class of $pP$ in $H_0/pH_0$ is nonzero. Otherwise subtracting a point of $H_0$ from $P$ would give rational $p$-torsion over $K_0$ with nonzero residue. Choose one of the two old unramified formal points $Q$ such that $pP,Q$ are independent modulo $pH_0$. The pair $P,Q$ then gives a $\mathbf Z_p$-basis of $A(K_0)^{\wedge p}$ because it contains a basis of the formal part in its span and generates the residue quotient, and the completed group is torsion-free. Independence holds at every embedding, which acts on the two local points by a common unramified automorphism and possibly individual signs.

Use these two points in place of the old unramified pair. Together with the unchanged fractional pairs they give a $\mathbf Z_p$-basis of
$$
 A(K_0)^{\wedge p}\oplus\bigoplus_{\alpha\in I}p^\alpha O.
$$
The second summand uses the logarithm on the complement of inertia averaging. The same triangular proof as before applies after projecting off the unramified part. The displayed module is a direct summand of $A(F)^{\wedge p}$. Multiplying the fractional pairs by $p$ gives the corresponding lattice with exponents $1+\alpha$ there.

In either case form $F'$ by adjoining the indicated square roots and their conjugates over $F_*$. The splitting at $p$, bounded degree, solvability and ramification support estimate are unchanged. Independence modulo $p$ of the selected points holds by restriction to one place, so the joint global translation argument of the bounded overhead construction applies with no alteration.

## 2. Row characters

On $F'R_{n+\epsilon}$ take exactly the same invariant row evaluations of the selected points at depth $n$ for the unramified pair and $n-1$ for the fractional pairs. The degree is $N_n$ by global independence, which already holds over the full torsion tower. If $\epsilon=0$ the selected points with the specified multipliers span a lattice containing all marking classes. Thus vanishing follows directly by additivity of the row character, with no need for a formal division of $P$.

If $\epsilon=1$ the only additional input required locally is a point $Z\in A(K_0)[p]$. Choose its $p^n$-division $Y\in A[p^{n+1}]$. The row $\lambda_{n+1}$ is fixed over the new base, so $\lambda_{n+1}(\sigma Y-Y)=0$ for every local Galois element over the compositum with the original line field. Since $\sigma Y-Y\in A[p^n]$ and restriction of $\lambda_{n+1}$ there is $p\lambda_n$ under the natural inclusion, the row at depth $n$ vanishes. This works for every conjugate choice of row.

## 3. All target coordinates

The full-torsion subfield in (1) contains $\mathbf Q(A[p^n])$ and lies in $\mathbf Q(A[p^{n+1}])$, so these fields are nested. The kernel of torsion reduction is $1+p^n M_2(\mathbf F_p)$ by the full global image. This gives the factor $p^3$. At every place over $p$ the field in (1) already contains all target $p^{n+1}$-torsion locally. Indeed the local action preserves the primitive formal line modulo $p^{n+1}$. If $1+p^n zX$ preserves such a line with $z\ne0$, then $X$ preserves its reduction modulo $p$, impossible. This reasoning works for every conjugate of the selected subgroup.

Consequently the torsion input when $\epsilon=1$ has a local division. When $\epsilon=0$ the translations on the lifted $P$ at depth $n$ over this local base lie in the formal line. In fact if $[p^n]Y=P$, its reduction is killed by $p^{n+1}$ and is therefore rational over the residue field of the local base. All such special-fiber torsion points are reductions of geometric target torsion at that depth by the connected-étale sequence. Hence $\sigma Y-Y$ reduces to zero.

Now use the same two-coordinate projection $x+Cy$ on each pair as in the ordinary part of the bounded overhead construction. Its kernel meets the two copies of each local formal line trivially, so the preceding observation supplies precisely the missing condition at the new unramified pair. The relative degree stays $N_n$. In both the row and full cases all projections use compatible torsion coordinates. The proof of the ordinary class quotients and the ramification argument now apply verbatim, bounding the normal closure inside the field with target torsion of depth $n+1$ and the divisions of the selected points and their conjugates.

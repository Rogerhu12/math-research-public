# R2242. A finite-scale metric and curvature test for double waves

**Finite-scale sufficient test.** The R2238 waves do not require exact characteristic coordinates. Use smooth charts on the actual base $P$, with $G=G(P)$, second form $B$ and $S=G^{-1}B$. In each chart use a model $B_0=b(du\otimes dv+dv\otimes du)$ in the cell formula. Set
$$
 h=1/20000,\quad Q=A^2du^2+D^2dv^2,\quad
 Y=P+h^2W n+h^3dP(Z^\sharp).
$$
Sharps, operator norms, lengths and covariant differentiations in this test all use $G$. For example $Z$ is the two-component covector of R2238. Derivatives with subscript $f$ use the fast variables $(u/h,v/h)$ as independent arguments; those with subscript $s$ keep them fixed and use the base connection on tensor indices. An unsubscripted derivative uses the physical, composite fields.

Use the following exact quantities:
$$
 a=d_f W,\quad c=d_s W,\quad d=B(Z^\sharp,\cdot),\quad
 \alpha=h a+h^2(c+h d),\quad
 T=h^2[-WS+(D_f Z)^\sharp]+h^3(\nabla_s Z)^\sharp.
$$
Here the raised index is always the output index, so $(D_f Z)^\sharp v$ is the raised directional derivative in direction $v$. On a patch assume the following inequalities everywhere, with the R2238 strictly positive inverse denominator:
$$
 \begin{gathered}
 |B-B_0|\le10^{-4},\quad |B|\le3.0234,\quad |W|\le2,\quad |Z|\le6,\\
 |a|\le1,\quad |c|\le6,\quad |d|\le20,\quad
 |\nabla_s Z|\le6,\quad |T|\le10h^2,\\
 |B+D_f^2 W|\le2.99,\qquad
 |\nabla\alpha-D_f^2 W|\le300h,\qquad
 |\nabla T|\le100h .
 \end{gathered}
$$
Then on this patch
$$
 |G(Y)-G-h^2Q|<4.002\cdot10^{-12},\qquad
 \max_i|\kappa_i(Y)|<3.006,\qquad |Y-P|<5.001\cdot10^{-9}.
$$
The leading metric change along a coordinate direction for amplitude $.4$ is $.4$ ppb in that coordinate entry. The bounds are conditional on the displayed physical inequalities, including the slow derivatives.

### Exact identities and estimates

The Gauss and Weingarten formulas give $dY(v)=dP((I+T)v)+\alpha(v)n$. The fast cell identity of [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md) then gives
$$
 G(Y)-G-h^2 Q=
 2h^2 W(B_0-B)+2h^3\operatorname{sym}\big(\nabla_s Z+a\otimes(c+h d)\big)
 +T^TGT+h^4(c+h d)^{\otimes 2}.
$$
With symmetrization by averaging, its norm is bounded by
$$
 4h^2\,10^{-4}+2h^3(6+6.001)+h^4(100+6.001^2)<4.002\cdot10^{-12}.
$$
Orthogonality, or just the triangle inequality, gives the position bound from $2h^2+6h^3$.

Write $R=I+T$ and $\gamma=\alpha R^{-1}$. A normal vector is $n-dP(\gamma^\sharp)$. For any $G$-unit vector $v$, differentiate $dY(v)$ along a base geodesic tangent to $v$. Its scalar product with this normal vector is exactly
$$
 B(v,Rv)+(\nabla_v\alpha)(v)
 -\gamma\big((\nabla_v T)v-\alpha(v)Sv\big).
$$
The norm of the normal is at least one. Since $|\alpha|<1.001h$ and $|\gamma|<1.002h$, the normal curvature is bounded in absolute value by
$$
 \frac{2.99+300h+3.0234(10h^2)+1.002h(100h+1.001h\cdot3.0234)}
 {(1-10h^2)^2}<3.006.
$$
The denominator bounds the new squared tangent length from below. This proves immersion as well.

### Applying the test to a whole movie

Take a finite set of disjoint patch supports in each time section, with smooth compactly supported amplitudes, continuous in time with their spatial derivatives and vanishing at time zero. Assume smooth regular data on the supports, and extend $Q$ by zero elsewhere. On their complement retain $P$. As one sufficient application, let the base be within $.000079$ of the R2151 movie in position, with squared tangent lengths at most $(1.005)^2$ times those of R2151, and curvature at most $3.0234$ outside the patches. Then the global position and length bounds in R2194 hold for $Y$, and the tube and both displacement tests follow. For length use $|dY(v)|\le1+10h^2+1.001h$ for $G$-unit $v$. Suppose also $G\le1.001g_*$ for the common actual initial metric. If the base plus the leading correction satisfies
$$
 \|G+h^2 Q-g_*\|_{g_*}\le5.99\cdot10^{-12}
$$
over the entire movie, the physical metric error is below $10^{-11}$, since $5.99+1.001(4.002)<10$. This gives a numerical budget for the remaining global problem. The existence of such a base and supported amplitudes on the full movie is still required.

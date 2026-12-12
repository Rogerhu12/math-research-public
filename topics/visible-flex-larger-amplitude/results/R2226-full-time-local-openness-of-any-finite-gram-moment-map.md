# R2226. Full-time local openness of any finite Gram moment map

**Theorem.** Write $G(Y)=dY^T dY$ and let $P$ be any continuous movie of immersions in the strong spatial $C^2$ norm on a closed smooth material surface. Take any finite independent collection $L=(L_1,\ldots,L_m)$ of moments of continuous symmetric tensors, each obtained by integrating a contraction against a bounded measurable tensor density. Fix any finite set of marked points. There are $c,C>0$ such that for every continuous path $b:[0,1]\to\mathbb R^m$ with $\|b\|_\infty<c$ there is a movie $Y$ with
$$
 L(G(Y_t)-G(P_t))=b(t),\qquad
 \|Y_t-P_t\|_{C^2}\le C |b(t)|^{1/2}.
$$
It agrees with $P$ in fixed open neighborhoods of the marks and at all times with $b(t)=0$. No constant-rank assumption on the linearized moment map occurs.

In particular on **the full R2151 movie**, take $b(t)=-s L(G(P_t)-g_*)$. All the selected signed Gram discrepancies are multiplied by exactly $1-s$ for every sufficiently small positive constant $s$, at **every** time. The same physical initial map and metric are kept. Require the marks to include the waist diameter witnesses if desired. For sufficiently small $s$ the error is below $.39$ ppm, the reach exceeds $.330799$, and the displacement bounds exceed $.6636535$ and $.0653535$. Indeed use R2150, R2245 and the strict inequality $.3308(3.0229)<1$ in the short-chord transfer R2194, with the length factor tending to one. This also works starting from R2329 with smaller strict margins, retaining exactness on possibly smaller disks. The admissible size of $s$ may depend on the complete finite list. No rate independent of the list or conclusion about the pointwise supremum follows.

### Positive quadratic directions

Set $J_P(V)=dP^TdV+dV^TdP$. Choose smooth symmetric tensors $S_i$ with $L(S_i)=e_i$ by density and independence. Write $B_t=G(P_t)$. For small fixed $\delta>0$ all $B_t\pm\delta S_i$ are positive. For any chosen accuracy $\eta>0$ we can find finitely many real smooth scalar functions $f_{i,\pm,l}(t,\cdot)$, $1\le l\le m+1$, continuous in spatial $C^2$, vanishing near all marks. For each fixed index $\alpha=(i,\pm,l)$ they satisfy
$$
 |L(df_\alpha\otimes df_\alpha)-L(B_t\pm\delta S_i)|<\eta,\qquad
 |L(df_\alpha\odot df_\beta)|<\eta\quad(\alpha\ne\beta)
$$
uniformly in time. Here $\odot$ denotes the symmetric average.

To construct them approximate each positive tensor uniformly in coordinate charts by sums of constant positive matrices with scalar weights given by squares of a smooth spatial partition and continuous time weights. Use small space and time patches and normalize the squared partition to sum to one. Decompose the constant matrices into positive rank-one terms. Cut off disjoint small disks about the marks, incurring arbitrarily small moment error by bounded density. This gives finite sums of terms $a(t,x)^2\,d\phi^2$ with $a$ compactly supported in a chart, smooth in space and continuous in spatial $C^2$, and $\phi$ a linear coordinate phase. For each scalar function take the sum of
$$
 \sqrt{2}\,a(t,x)\sin(k\phi(x))/k
$$
over its terms. Choose the frequencies of **all** terms successively, increasing each enough to make its squared derivative give the desired moments and its cross products with all previously chosen terms arbitrarily small. This is the elementary Riemann–Lebesgue limit in its own chart, uniform on compact families of $L^1$ amplitudes by finite approximation. Terms involving $da/k$ tend to zero. This proves the two estimates and leaves a fixed finite spatial $C^2$ bound independent of the requested path.

### Continuous near-kernels

For a continuous $m$ by $m+1$ matrix on an open subset of the time interval and any strictly positive continuous tolerance there, there is a continuous unit vector field whose image norm is less than that tolerance. Indeed approximate by a locally finite polygonal matrix path within the variable tolerance. Perturb its vertices slightly to avoid the rank-deficient set on every segment. That set is a finite union of smooth rank strata of codimension at least two. From any full-rank vertex the forbidden endpoints lie in the cone through these strata, of measure zero by their dimensions. One can choose the vertices successively in both directions on each component. Normalize the vector of signed maximal minors. No limit of this unit vector is needed at an omitted endpoint.

### Exact moment equations

Let $\chi$ be one away from small mark disks, zero on smaller disks, with gradient $O(1/r)$ on annuli of radius $r$. Put $U_t=\chi P_t$. By bounded densities and area $O(r^2)$, $L(J_P(U)/2)$ differs from $L(B_t)$ by less than $\eta$ for small fixed disks. Fix a spatial unit vector $e$ in ambient space. Where $b\ne0$ set $a=4m|b|/\delta$ and $Z=P-aU/2$. In each group $(i,\pm)$ apply the near-kernel construction to the columns $L(J_Z(e f_{i,\pm,l}))$ with tolerance $\eta\sqrt a$. Denote the scalar linear combination with these unit coefficients by $v_{i,\pm}$. Their spatial bounds remain uniform. The quadratic estimates persist with at most a fixed dimension factor.

For $|x|\le 1/2$ set
$$
 V(x)=e\sum_{i,\pm}\sqrt{(1\pm x_i)/(2m)}\,v_{i,\pm},\qquad
 Y=Z+\sqrt a\,V(x).
$$
Dividing $L(G(Y)-B_t)$ by $a$ yields
$$
 -L(J_P(U)/2)+aL(G(U))/4+
 a^{-1/2}L(J_Z(V(x)))+L(G(V(x)))
 =(\delta/m)x+E_t(x).
$$
On this ball the error and its first $x$-derivative have norms bounded by $C_m\eta+C_U a$. This follows by expanding the finitely many products and using the bounded derivatives of the square roots. First fix $\eta$, then the disks and waves, then $c$ so small that both norms are below $\delta/(8m)$. The map $x\mapsto(m/\delta)(b/a-E_t(x))$ contracts the closed ball into itself and its unique fixed point varies continuously. Substitution gives the asserted equality. Extension by $P$ on the zero set is continuous in spatial $C^2$ by the uniform square-root estimate. This finishes the proof.

[Original sphere](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [Reach transfer](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) · [Exact material disks](R2329-whole-time-exact-material-disks-at-any-finite-set-on-the-thick-sphere.md).

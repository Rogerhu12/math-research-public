# R51 — The original primitive on oriented two-step correspondences and at all even tangent points

**已证明（中间结论）。** 原 primitive 在真实的两步定向对应上给一个常数。以同源传来的切向取正则值，每一偶壳正则值的平均都是原 $I_*$ 的显式倍数。若改用只依赖于 Weierstrass 判别式的代数切向，则精确出现 [R38](R38-gaussian-discriminant-units-and-independent-even-shell-corrections.md) 的独立椭圆单位对数。此结果给出相对标点公式；这里的单项微分在超奇异盘的 Gauss 边界不能亚纯延拓到尖点。

Take the actual $F=F_\theta$, $B=B_b$, $T=tU_b$, $X=T/B$, $z_b=27t^2/(4b^6)$ and $M=p+1$ of [R26](R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md) and [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md). Work at the same sufficiently large inert prime, in the single supported target disk of R27. Write $Y=FB$. Use the once-chosen branch $\log_p p=0$. The normalized primitive $I$ of $\omega=Y\,d\log X$ has $I(0)=0$ and its logarithmic continuation is exactly [R37](R37-original-central-annular-residues-and-theta-logarithmic-pairing.md), (9). The source of the first odd targets that give $I_*$ is the conjugate center, while the positive even poles in this original supported disk come from the tree rooted at its own center. These are the two actual markings distinguished in [R45](R45-ordinary-cm-weight-derivative-and-corrected-outer-boundaries.md). The evaluation of every primitive in this result is in the supported disk, including those at a return from the other component.

### Oriented correspondences, primitive constants and their exact local parts

At a source $x$ in the supported disk choose any excluded $p$-line $D_0$. From $x$ first use any of the other $p$ isogenies $q_D$; at its target exclude the genuine dual return, and use each of the $p$ remaining isogenies. Write $\beta x$ for the resulting $p^2$ marked grandchildren, counted with their branches. These choices are sheets of finite étale maps in characteristic zero and can always be made locally. Then, where the displayed values are regular,
$$
      \boxed{\quad p I(x)+\sum_{\beta} I(\beta x)=pM I_* .\quad}    \tag{1}
$$
More strongly, for *each* specified first isogeny $q_D$, including an excluded one if considered separately,
$$
               I(x)+\sum_{q'\ne q_D^\vee} I(q'q_D x)=M I_* .      \tag{2}
$$
Indeed all targets of the full outgoing fiber at $q_Dx$ have the same supported germ. R37 (10) proves that their trace of the original logarithmic primitive is $M I_*$ on the whole moving source disk: it sums analytic pieces and logarithms of the corresponding finite norms, cancels the local logarithmic residues and evaluates the resulting constant at the square source. In particular the constants here use the original branch and normalization. The return has underlying parameter $x$ and transported level the scalar $[-p]$ on its original labels by R37. This diamond acts by $\chi_{-4}(-p)=1$ on the full original vector. The primitive frames then give the original scalar germ $F$, the same $B,T,X$ and the same square center. Equality of the normalized primitives follows first on their initial disk and then from the fixed continuation (9); no new integration constant appears. When the intermediate marked disk differs from the chosen negative source by the same $[-p]$ scalar, apply this identically transported comparison to its entire fiber. This proves (2), then (1) by summing over $D\ne D_0$.

On the canonical outer domain one may take $D_0$ to be the canonical subgroup. Every noncanonical outgoing kernel reduces the Hodge height by $p$, and its dual return is the canonical line at the new point, as in R45. Thus if $U_{\rm geom}$ sums outgoing noncanonical kernels with no factor $1/p$ and with the intermediate determinant component retained, (1) reads $(U_{\rm geom}^2+p)I=pM I_*$. For the convention $U=p^{-1}U_{\rm geom}$ this gives $U^2(I-I_*)=-p^{-1}(I-I_*)$. The identity is valid as a correspondence on the logarithmic primitive; a bounded weight-zero Hecke module has not been supplied for this function.

There is a concrete relative divisor reading. Put $\Xi_x=p[x]+\sum_\beta[\beta x]$ and use the $M$ first odd targets $t_A$ of the conjugate center in the supported disk. Both $\Xi_x$ and $p\sum_A[t_A]$ have degree $pM$. For a degree-zero divisor in this disk define its integral of $\omega$ by the signed sum of the original primitive values. Formula (1) gives
$$
 \int_{\Xi_x-pM[0]}\omega=pM I_*,
 \qquad \int_{\Xi_x-p\sum_A[t_A]}\omega=0 .                       \tag{3}
$$
This specifies the relative markings and both ends. Differentiating (1) gives $p\omega+\sum_\beta\beta^*\omega=0$. In particular its absolute differential identity loses the integration constant: (3) retains it by using the square basepoint. This constructs a relative integration formula for the actual disk and its marked cycles, without asserting an extension to absolute cuspidal cohomology.

Here are its precise evaluations at poles. For any point $a$ at which a local parameter is $u=t-a$, write $I=r_a\log_p u+H_a(u)$ with $H_a$ analytic, and put $\operatorname{fp}_a I=H_a(0)$. At regular points use $r_a=0$. For any étale branch $\beta$ with $\beta(x_0)=a$,
$$
 \operatorname{fp}_{x_0}(I\circ\beta)
        =\operatorname{fp}_a I + r_a\log_p\beta'(x_0).            \tag{4}
$$
This follows by factoring $\beta(x)-a=\beta'(x_0)(x-x_0)(1+O(x-x_0))$ and using the fixed branch. Thus (1) at any $x_0$ has residue $p r_{x_0}+\sum_\beta r_{\beta x_0}=0$, and its finite part uses $p\operatorname{fp}_{x_0}I$ and precisely (4) on every child term. The same convention applies to (2) and (3) if some points in a cycle collide or acquire logarithms. All allowed tangent vectors here are nonzero, as required for a logarithmic finite part.

### Even-shell means with the two specified tangents

For an even vertex $v$ of depth $2h$ in the tree rooted at the supported square, vary the original source parameter $s$ near zero and use the actual branch $t_v(s)$, with $t_v=t_v(0)$. Write $r_v=Y(t_v)$. The identities in R37 imply $X(t_v(s))=X(s)$. The Wronskian $dX/dt=1/((1-z_b)B^2)$ and $X'(0)=1$ therefore give
$$
       t'_v(0)=(1-z_b(t_v))B(t_v)^2\ne0 .                         \tag{5}
$$
In particular the regularized coefficient
$$
       J_v=\operatorname{fp}_{t_v}I+r_v\log_p t'_v(0)
$$
is the finite part in the common $X$ coordinate at that even zero. For the depth-zero root take $J_0=0$, $r_0=0$.

For every odd vertex $w$ below an even vertex $v$, vary the whole path in the original source coordinate. In (2) at $w$, pulling the return along this path gives the same analytic parameter $t_v(s)$ as the grandparent, as explained above. If $u$ runs over the $p$ forward even children of $w$, taking the finite part in $s$ and applying (4) gives
$$
                  \sum_u J_u=M I_*-J_v .                          \tag{6}
$$
No $\log_p s$ survives: the full sum has zero derivative, or equivalently the coefficient relation here is $\sum_u r_u=-r_v$ by R37 (5). Write $e_n=M p^{n-1}$ for $n>0$ and $S_h=\sum_{|v|=2h}J_v$. There are $M$ first odd neighbors, so $S_1=M^2 I_*$. For $h\ge2$, every depth-$2h-2$ vertex has exactly $p$ forward odd children, and every depth-$2h-1$ vertex occurs once. Thus $S_h=M e_{2h-1}I_*-p S_{h-1}$. Solving this recurrence gives
$$
             \boxed{\qquad S_h/e_{2h}
                        =(1-(-p)^{-h})\,I_* ,\qquad h\ge1 .\qquad} \tag{7}
$$
Indeed the normalized means obey $s_h=(1+p^{-1})I_*-p^{-1}s_{h-1}$ with $s_1=(1+p^{-1})I_*$. The $(-p)^{-h}$ term is kept in the $p$-adic normalization.

For a tangential finite part on a vector $b\,\partial_t|_{t_v}$ use the convention $\operatorname{fp}_{b\partial_t} I=\operatorname{fp}_{t_v}I+r_v\log_p b$. Let $b_v=(1-z_b(t_v))^{5/6}$, using the root obtained by the convergent binomial series on the disk; it is a nonzero algebraic unit at every such node. By R38 $\mathcal U_v=\lambda_v^{12}(1-z_b(t_v))$ and $\lambda_v=(-p)^h B(t_v)$. Therefore (5) yields
$$
   \log_p t'_v(0)=\frac16\log_p\mathcal U_v
                           +\frac56\log_p(1-z_b(t_v)).
$$
Combining with (7), exactly on the original algebraic tangents,
$$
 \sum_{|v|=2h}\operatorname{fp}_{b_v\partial_t} I
      = e_{2h}(1-(-p)^{-h})I_*-\frac16\mathcal L_{2h},
   \qquad \mathcal L_{2h}=\sum_{|v|=2h}r_v\log_p\mathcal U_v .     \tag{8}
$$
In particular the left sides of (8), as $h$ varies for this fixed prime, span an infinite-dimensional vector space over $\overline{\mathbf Q}$ by R38. Otherwise adjoining the single constant $I_*$ would put all the independent $\mathcal L_{2h}$ in a finite-dimensional space. In (7) the chosen moving isogeny tangent cancels this independent correction exactly.

### A uniform regularized expression and the boundary of the disk

On the original disk form the logarithmic expression
$$
                         K=I-Y\log_p X,\qquad dK=-(\log_p X)\,dY.  \tag{9}
$$
At any positive even zero of $X$, the coefficient of the constant-order log in $I$ is $Y(t_v)$. Subtraction in (9) cancels it, and its remaining constant term is $J_v$ by (5). The other logarithmic terms are multiples of $(t-t_v)\log_p(t-t_v)$ by analytic functions, so this is a tangentially well-defined constant term, not a claim of ordinary analytic extension at $t_v$. At an odd zero of $B$, $I$ is analytic and $Y=FB$ vanishes, so the constant term there is $I(t_w)$. At the center it is zero. Along a regular moving full outgoing fiber $X$ at all the targets has the same value $\rho/X_{\mathrm{src}}$ by R26 and the continuation by analytic identities used in R37; here $\rho$ is the common nonzero one-step scalar. Moreover $\sum_C Y(t_C)=0$ by the one-step isogeny multiplier identities and the true $T_pF=0$. It follows that $\sum_C K(t_C)=M I_*$ on the same fibers and with the preceding finite-part convention at their singularities. A term $(t-a)\log_p(t-a)$ contributes no constant under an étale reparametrization. This gives a single regularized expression for both sets of endpoint readings.

Finally the bare differential $\omega$ cannot admit a meromorphic continuation through the Gauss boundary of this entire ordinary-coordinate open supersingular disk to a cusp. Indeed it has a simple pole of nonzero residue at every positive even node for all sufficiently large $p$ by R37. The valuations $v_p(t_v)=1/e_{2h}$ tend to zero as $h\to\infty$. These points approach the type-two boundary point of the residue disk in its Berkovich curve: inside this one residue branch, radii tending up to one approach that point. This also follows by testing polynomials in the disk parameter: roots of radius less than one are eventually farther toward the interior, and roots of radius at least one have the same absolute distance from each sufficiently outer point as their Gauss norm prescribes. Any meromorphic germ on an analytic neighborhood of the boundary point has only finitely many poles on a compact affinoid neighborhood contained there, by the one-dimensional noetherian affinoid property. The accumulating poles contradict this. An extension of the *summed trace*, whose singularities cancel, is a different question. Its constancy on the disk is already (1); a calculation of its numerical value at a fixed rational cusp would require an independent normalized global construction. Equations (3) and (7) do not prove that $I_*$ is nonzero.

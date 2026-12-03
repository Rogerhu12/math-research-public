# How much room is lost by freezing the tangent labels of the ordered normal balls?

**已证明。** For the complete closed surface, the difference between the true rolling-ball test and the convex ordered-pair test has two exactly measurable terms. At a thick exact bridge the loss in the available radius is at most quadratic in the distance of the position to the reference in $C^2$. The frozen meridian director also costs quadratically at an exact isometry. This is a local completeness statement for [the two whole-bridge cones (5) and (6)](R938-one-centered-primitive-of-the-latitude-tangent-builds-the-whole-two-ended-spindle-bridge.md).

## An exact reading at every pair

Let $X,Y:M\to\mathbb R^3$ be two registered $C^2$ embeddings of one closed compact material surface. Use $Y$ for the reference, $X$ for the trial, $a\ne b$, $D=X(b)-X(a)$ and $D_0=Y(b)-Y(a)$. Write $J=dX(a)$ and $J_0=dY(a)$. The unique tangent vector $\xi=J^\dagger D$ is characterized by the orthogonal projection $J\xi=P_{\mathrm{im}\,J}D$. Define $\xi_0=J_0^\dagger D_0$ in the **same** material tangent space. The following three quantities use the actual trial chord:
$$
 Q=\frac{2r|D-J\xi|}{|D|^2},\qquad
 L=\frac{2r|J(\xi-\xi_0)|}{|D|^2},\qquad
 E=\frac{|D-D_0|^2}{|D|^2}.
$$
The ordered rolling-ball test at radius $r$ is $Q\le1$. Its affine inner cone from $Y$ is **exactly**
$$
                  \sqrt{Q^2+L^2}+E\le1.                         \tag{1}
$$
Indeed $D-J\xi$ is normal and $J(\xi-\xi_0)$ is tangent, while $2D_0\cdot D-|D_0|^2=|D|^2-|D-D_0|^2$. Formula (1) separates a real ball penetration from the cost of the frozen tangent coefficient and the chord linearization. It works for reflected pairs and for pairs crossing any smooth join. If the trial has a collision then one uses the original undivided cone: $D=0$, $D_0\ne0$ makes its right side strictly negative.

## Uniformity up to the material diagonal

Suppose $X$ ranges in a sufficiently small $C^2$ neighborhood of a fixed $C^2$ embedding $X_*$. Measure $\delta=\|X-Y\|_{C^2}$ in a fixed finite smooth atlas, using matching coordinate neighborhoods at seams and regular Cartesian charts at poles. There exist finite constants $A,B$ depending on the neighborhood and atlas such that for every sufficiently small $\delta$ and every $a\ne b$,
$$
   |J(\xi-\xi_0)|/|D|^2\le A\delta,\qquad E\le B^2\delta^2.      \tag{2}
$$
For a close pair use a common convex chart and write $v=b-a$. For $F=X,Y$ put $R_F=F(b)-F(a)-dF(a)v$. The integral Taylor remainder gives $|R_F|\le C|v|^2$ and $|R_X-R_Y|\le C\delta |v|^2$. Since the least singular values of both differentials have uniform positive lower bounds there, the pseudoinverse is bounded and locally Lipschitz. Therefore
$$
 \xi-\xi_0=J^\dagger(R_X-R_Y)+(J^\dagger-J_0^\dagger)R_Y
              =O(\delta |v|^2).
$$
Also $|D|\ge c|v|$ and $|D-D_0|\le C\delta |v|$. These facts yield (2) for all close pairs, including label separations tending to zero. On the compact set of separated material pairs $|D|$ has a uniform positive lower bound by embeddedness of $X_*$ and closeness to it. The same conclusions follow directly there. No positive lower cutoff on chord length occurs in (2).

In particular, if $\operatorname{reach}(X)\ge R>0$, then every ordered cone at radius $r$ is satisfied whenever
$$
       r\sqrt{R^{-2}+4A^2\delta^2}+B^2\delta^2\le1.             \tag{3}
$$
Here the reach hypothesis on the *trial* supplies $Q\le r/R$ for all pairs. Thus the reference suffices for radii up to $(1-B^2\delta^2)/\sqrt{R^{-2}+4A^2\delta^2}=R-O(\delta^2)$. For a finite working list (1) gives an exact diagnostic on that list; unsampled pairs still require their own bounds. If the true full test has been certified independently for a trial, using this same trial as the next reference resets both losses to zero.

## Frozen metric and director

Keep one fixed $g=\lambda(t)^2dt^2+p(t)^2du^2$ throughout. On the bridge set $X_u=pe$ and $U=X_t$. First suppose $X^*e_{\rm Eucl}=g$. At every material point let $n$ be the unit vector in $e^\perp$ obtained by projecting $Y_t$ there and normalizing, and let $\theta$ be its angle to $U$. The projection is nonzero and $\cos\theta>0$ when $Y$ is sufficiently $C^1$ close to $X$. At the exact immersion, $|U|=\lambda$ and $U\cdot e=0$. The upper cone (5) then holds for every $\varepsilon>0$; the lower one is precisely
$$
         \lambda\sqrt{1-\varepsilon}\le U\cdot n
         \quad\Longleftrightarrow\quad \sin^2\theta\le\varepsilon .
$$
Since $\lambda$ has a positive minimum on the compact annulus, the director cost is at most $C\|X-Y\|_{C^1}^2$. For a convex subproblem $e$ is a fixed trial tangent template and this $n$ can be frozen using that template and $Y$. If a new template is chosen, project $Y_t$ again onto its new $e^\perp$.

Consequently for any fixed $r<R$ and $\varepsilon>0$, a thick exact symmetric bridge lies **strictly inside** both metric inequalities and satisfies every chord cone strictly away from the material diagonal, with uniform slack in the normalized inequality (1), for all sufficiently close references. The actual ordered-cone and metric inequalities persist for sufficiently close normalized trial positions in $C^2$ at that fixed center. For the chord claim, (2) is uniform, and the ordered normal quotient $|P_N D|/|D|^2$ varies uniformly continuously with the position in $C^2$: for nearby material pairs apply $P_N$ to the same order-two remainder and use $|D|\ge c|v|$, and use compact separation for the other pairs. Positive circumference with fixed $p$ and the true open collars can be imposed on the approximants by the already proved [regular $C^2$ circumference normalization and finite raw-field density](R938-C2-circumference-normalization-and-dense-raw-angular-fields.md). Centered unit tangents then recover the very same positions. The two scalar angular chart can be used when the exact bridge satisfies its nonvertical and winding hypotheses. The raw three-coordinate approximation has no such tangent-chart restriction.

This conclusion quantifies the local cost of using an earlier reference and an earlier meridian direction in a fixed-metric refinement. The star-shaped initial bridge currently has a certified positive tube and some fixed-metric error below one; no connected path has yet been found from that bridge to a thickness-$D/10$ exact isometry. In particular (3) cannot infer such a path or certify an uncertified trial's reach.
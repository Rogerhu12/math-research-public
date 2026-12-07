# A fixed affine change of space preserves a genuine closed isometric motion only when it is a similarity

**Theorem.** Let $M$ be a compact connected surface without boundary. Let $F_t:M\to\mathbb R^3$ be a family of $C^2$ immersions continuous in $C^1$, with one first fundamental form $g$. Suppose one fixed invertible affine map $x\mapsto A x+b$ gives a second family with one first fundamental form $g_A$. If $A^TA$ is nonscalar, every $F_t$ is globally congruent to $F_0$ with exactly the same material correspondence. Thus applying a fixed affine change of space to a genuinely nonrigid closed exact motion can preserve isometry only for a similarity. A similarity multiplies the diameter, reach and both displacement measures by its single scale factor. The statement applies even if one first chooses a continuously moving ambient frame for the original family.

Fix $t$ and put $L=A^TA$. On each material tangent plane the quadratic forms $dF_t^T dF_t$ and $dF_t^TLdF_t$ agree with their initial values. Translation plays no role. We use an orthonormal eigenbasis of $L$.

## Three distinct eigenvalues

Choose either local orientation and use it continuously in time for the unit normal $N_t$. On the ambient plane $N_t^\perp$, the trace and determinant of the restriction of $L$ are the trace and determinant of $g^{-1}g_A$. The trace is $\operatorname{tr}L-N_t^TLN_t$ and the determinant is $N_t^T(\operatorname{cof}L)N_t$. Hence the three linear functions of $((N_t)_1^2,(N_t)_2^2,(N_t)_3^2)$ with coefficients $1$, $\lambda_i$, and $\prod_{j\ne i}\lambda_j$ are constant in time. The last coefficient equals $\lambda_i^2-(\operatorname{tr}L)\lambda_i+\sum_{j<k}\lambda_j\lambda_k$, so the system is invertible by the Vandermonde determinant. Continuity gives $N_t=N_0$ on this chart, including where a component is zero.

The tangent-plane rotation from $dF_0$ to $dF_t$ therefore commutes with the restricted positive symmetric operator. At every point where its two eigenvalues are distinct, the identity component of this stabilizer is trivial. Consequently $dF_t=dF_0$ there. For $\lambda_1<\lambda_2<\lambda_3$, a scalar plane restriction must have its two eigenvalues equal to $\lambda_2$ by interlacing. Its plane lies in the zero set of
$$
(\lambda_1-\lambda_2)v_1^2+(\lambda_3-\lambda_2)v_3^2,
$$
which consists of two fixed planes. Each connected open component of the interior of this exceptional set is therefore planar in $F_0$ and $F_t$, with the same parallel tangent plane. Locally the maps between their planar charts are Euclidean isometries, so their differential differs by one constant rotation throughout each component. Every such component has a boundary point approached by nonexceptional points. Otherwise the entire compact connected surface would immerse into a plane as an open map. Continuity fixes the rotation to the identity. Thus $dF_t=dF_0$ everywhere, and only a translation remains.

## One simple eigenvalue

Let $e$ be the unit eigenvector for the simple eigenvalue, $h_t=e\cdot F_t$, and $P_t$ the orthogonal projection of $F_t$ into $e^\perp\simeq\mathbb C$. Subtracting the repeated eigenvalue times $g$ from $g_A$ shows that $dh_t\otimes dh_t=dh_0\otimes dh_0$. At any point where $dh_0\ne0$ the only choices are $dh_t=\pm dh_0$, and continuity fixes the plus sign. At the remaining points both vanish. It follows that $h_t=h_0+c_t$ and $dP_t^T dP_t=dP_0^T dP_0$ everywhere.

The rank of $dP_0$ is at least one because $F_0$ is an immersion. The Gram identity gives an oriented planar rotation $U:M\to SO(2)$ with $dP_t=U\,dP_0$. At a rank-two point its orientation agrees with time zero by continuity and constant rank. At a rank-one point there is a unique oriented rotation sending one nonzero projected tangent vector to its specified image; the Gram identity supplies the same answer on every tangent vector. Taking the complex ratio on any local tangent vector field with nonzero image shows that $U$ is $C^1$ across both ranks.

Choose a local angle $U=e^{i\theta}$. Exterior differentiation gives $d\theta\wedge dP_0=0$. If $d\theta\ne0$ at a point, it remains nonzero on a neighborhood where $dP_0$ has rank one. In local coordinates having $\theta$ as first variable, $P_0$ has the form $\gamma(\theta)$, with $|\gamma'|>0$. Each level of $\theta$ then maps into a straight line parallel to $e$ in space. The tangent plane contains $e$, so the operator norm of $dP_0$ in the induced metric is exactly one. On any such level this gives
$$
|d\theta|_g=1/|\gamma'(\theta)| .
$$
In particular the norm is locally constant and positive along the level. This also holds through the overlaps of the angle charts.

For completeness, follow on this open regular set the unit vector field determined by $dF_0(V)=e$. This is the $C^1$ field $\nabla_g h_0$ there. The trajectory stays on a level of the local angle, and $|d\theta|$ stays at its positive initial value. A finite-time endpoint exists in $M$ by compactness and unit speed. At the endpoint the continuous global norm of $U^{-1}dU$ is still positive, hence the trajectory extends. Consequently it continues for arbitrarily large time. Along it $h_0$ increases at speed one, contradicting compactness. Therefore $dU=0$ everywhere. The horizontal projection is a single material-preserving planar rigid motion across all of $M$ and the height has changed only by a constant. This proves the theorem.

## Quantitative check for the recent compact torus

For the finite torus clock of the neighboring project R1373–R1376, a stronger direct estimate applies to **every** affine image in its registered co-rotating frame, including approximate, nonisometric images. In that frame every material station moves by at most $.01015(2.749994)<.027913$. The initial closed surface has reach at least $.275$, so its bounded solid contains balls of every radius $r<.275$. The diameter of its affine image is at least $2r\|A\|$ by taking a major diameter of an image ball and maximizing and minimizing its direction on the bounding surface. Letting $r$ increase to $.275$ gives
$$
\frac{\delta_{\rm mat}(AF)}{\operatorname{diam}(AF_0)}
\le \frac{.01015(2.749994)}{.55}<.05075 .
$$
The frozen torus metric in R1373 has finite isometry group, which excludes adding a continuous family of its material isometries to these given trajectories. The quantitative estimate concerns this registered presentation and also scalings that commute with its removed ambient rotation. The exact theorem above allows all continuously moving choices of frame. A redesign of the original metric and underlying material motion is a separate construction. [Finite torus material and diameter certificate](../../visible-flex-larger-amplitude/results/R1374-an-embedded-ppm-clock-with-positive-image-change.md) · [Its complete normal tube](../../visible-flex-larger-amplitude/results/R1376-a-certified-full-time-normal-tube-for-the-ppm-clock.md) · [Its frozen intrinsic metric and finite isometry group](../../visible-flex-larger-amplitude/results/R1373-a-complete-clock-with-certified-uniform-ppm-metric.md)

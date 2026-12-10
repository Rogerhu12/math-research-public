# Normal-region continuation on the two actual rotational disks

On either fixed strictly positive disk ending at a sufficiently near cut of the [true spatial body](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md), normalize the spatial threefold axis, reflection planes and pole frame as for its rotational disk. Let $\varphi$ be normal longitude about the original axis, $z$ normal height and $z_b(\varphi)$ the measured graph at the cut, of mean $u=(\log w)'$ by the [area proof](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md). Take the spherical component containing the corresponding pole bounded by
$$
 z_\lambda(\varphi)=u+\lambda(z_b(\varphi)-u),\qquad 0\le\lambda\le1 .
$$
Prescribe the entire region, allowing angular parametrization to respond. From the rotation disk at zero there is a locally unique smooth branch of regular positive isometric disks. It is locally invertible at every smooth solution on the branch with normal map a diffeomorphism onto the intended closed region. The angle between the angular direction and its shape image has magnitude below $1.24$. If continuation stops before a regular solution at the actual target, maximum principal curvature must escape every finite bound on this fixed disk.

## Local inverse

Take the positive dihedral Codazzi tensors of the given determinant in $C^{m,\alpha}$, $m\ge3$. A local coordinate is the mixed curvature row $B$ at the rim, on either disk. Use the constant-line shear inverse of the [threefold disk proof](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md) with shift two at either pole. Indeed the polar model has orders $3,6,\ldots$ with arbitrary odd imaginary boundary part, index zero. A kernel element would have regular-frame boundary line winding $-2$, impossible by the reflected zero count. The sign of the radial slope is needed only for global estimates there.

Integrate the frames normalized at the pole, obtaining $C^{m+1,\alpha}$ dependence in the spatial variables. Use the even rim residual $z(N(\theta))-z_\lambda(\varphi(N(\theta)))$ with its constant removed in the fixed material measure. This evaluates a prescribed smooth function without differentiating an inverse of a varying angle. If the projected row vanishes then the residual constant is zero by equality of the signed areas since longitude still winds once. The given embedded normal projection persists locally.

By the [area variation](R634-the-area-preserving-variation-of-the-two-actual-closed-collars.md) the tangent of any such normal map is $X_h\circ N$, $X_h=J\nabla h$, for a unique odd Hamiltonian on its spherical region, by integrating the closed area contraction. The rotation vector $-(\nabla h+hn)$ gives the frame differential even with free boundary since it is zero at the normalized pole by symmetry. The remaining symmetric-shape equation is $\mathcal Lh=C:(\nabla^2h+hI)=0$ in that proof. Conversely every such solution gives a tangent in the Codazzi chart. Indeed the first-order frame preserves the connection, is orthonormal and has symmetric shape to first order. Differentiating its flat spatial connection gives linearized Gauss and Codazzi with determinant fixed. The inverse chart realizes that tangent and frame uniqueness identifies it with the given variation.

At the rim the unprojected differential is
$$
 \dot z-z_\lambda'\dot\varphi
   =\frac{d}{d\varphi}h(\varphi,z_\lambda(\varphi))
$$
composed with the current angle by $i_{X_h}(d\varphi\wedge dz)=-dh$. Given a projected even threefold variation, add its unique constant making its mean in longitude zero. Integrate in longitude starting at the first mirror to obtain the odd $C^{m+2,\alpha}$ Dirichlet value. The odd Dirichlet inverse of the variation proof gives the unique homogeneous solution in that same norm. This is a bounded inverse for the projected differential, proving local continuation by the implicit function theorem.

## Uniform obliqueness

Use original time orientation at both rims. The unknown inverse longitude $\theta(\varphi)$ is increasing of degree one and fixes both ends of each half sector by reflection and continuity from the rotation disk. With $f_{b,\varphi}=z_b-u$, $f_b(0)=0$, the [connection calculation](R634-a-single-generating-chart-through-the-two-real-folds.md) on the rim gives twist
$$
 \beta=u(\theta-\varphi)-\lambda f_b .
$$
The first-axis twist is zero by continuity and the discrete mirror choice. Put $\eta_\lambda=\arctan(z_\lambda'/(1-z_\lambda^2))$. Then $P/Q=\tan(\beta-\eta_\lambda)$ and $Q/|N_\theta|=\cos(\beta-\eta_\lambda)$ for the original scaled mixed and angular entries. By concavity $1-z_\lambda^2\ge\lambda(1-z_b^2)$, hence $\eta_\lambda=t\eta_1$ for some pointwise $0\le t\le1$. With actual inverse longitude $\theta_b$,
$$
 \beta-\eta_\lambda=
 u[\theta-(1-\lambda)\varphi-\lambda\theta_b]
 +(\lambda-t)\beta_b+t(\beta_b-\eta_1).
$$
The bracket is bounded by $\pi/3$. On the actual rims $|\beta_b|\le\arccos((a\cdot U)/|a|)$, and $|\beta_b-\eta_1|=\arctan(|P_b|/Q_b)$ by positivity and the branch choice. From the measured loop data and [slope intervals](R634-exactly-six-normal-height-crossings-at-either-physical-turn.md), on sufficiently close positive cuts we can use

|end|absolute slope|absolute twist|absolute ratio|
|---|---:|---:|---:|
|south|.065|.273|.896|
|north|.392|.522|.311|

Thus $|\beta-\eta_\lambda|<1.24$, $Q>.324|N_\theta|$ and $|P|<3Q$ without any principal curvature bound.

## The only possible loss

Suppose the shape norm stays bounded along a sequence approaching a putative endpoint. The minimum curvature on this fixed positive disk gives a positive lower bound on both eigenvalues. Normal frames and boundary angles are uniformly Lipschitz. The longitude derivative has positive uniform lower and finite upper bounds by the two-sided normal speed bounds and smooth regular prescribed graphs. The ratio of mixed to angular curvature $B/C_{\rm ang}$ is now uniformly Lipschitz on the material rim by the twist formula.

For clarity, in the outward oriented polar frame the complex coefficient $p=(A-C_{\rm ang})/2-iB$ satisfies $|p_{\bar z}|\le k_0|p_z|+C_0$ with $k_0<1$ uniform on a conformal collar by the positive Codazzi equation. Multiplication of the regular coefficient by a smooth nonvanishing factor there affects only lower terms. Change variable to $v=\log C_{\rm ang}+i B/C_{\rm ang}$. This is a bounded-distortion orientation-preserving change on the compact positive range, since $A=(K+B^2)/C_{\rm ang}$ and the determinant of $(C_{\rm ang},B)\mapsto(\Re p,\Im p)$ is $(1+(K+B^2)/C_{\rm ang}^2)/2>0$. Smooth metric dependence adds only bounded lower terms. Thus $v$ satisfies the same type of inequality by composition. Subtract $i$ times a uniformly Lipschitz extension of the rim ratio and reflect by conjugation across the straightened boundary. The local $W^{1,p'}$ estimate for some $p'>2$ and Morrey embedding give a uniform Hölder bound as in the [disk compactness argument](R634-the-full-relative-spectrum-and-all-axial-tensors-on-both-real-wings.md). Interior estimates use regular pole charts.

The frame ODE then gives a uniform $C^{1,\gamma}$ bound on the rim parametrization and its ratio for some $\gamma>0$. The scalar boundary condition $\Im v$ complements the first-order elliptic system. Schauder estimates and the ODE alternately give all fixed higher orders. A subsequence converges smoothly, including in the material coordinate. The limiting normal map has positive determinant and simple oriented boundary, hence is a diffeomorphism by degree. The local inverse at this limit continues the branch by uniqueness. This proves the alternative. By the [positive trace maximum](R371-global-full-curvature-charts-on-positive-rotational-disks.md) divergence of curvature can occur only with diverging rim trace. Its product with radius equals $Q(1+(P/Q)^2)+w^2K/Q$, so only two-sided control of the correspondence speed remains here.

Even at $\lambda=1$ the parametrization must coincide with the body's for a full physical join. If it does, the twist formula matches the frames, their angular derivatives give $P,Q$, and Gauss supplies the radial entry. Translation then matches the spatial trace.

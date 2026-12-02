# R227. A fixed rotational open core cannot extend the normalized keep collar

**Proved.** On the connected original positive-curvature annulus between the R209 rotational core and radius .265, no marked $C^2$ isometric immersion agrees both with that spatial core on its open macro part, up to a fixed rigid motion, and with the actual R221 normalized keep branch on an open neighborhood of the circle
$$
 r_*=\frac{2386478888256137}{9007199254740992},
$$
up to another fixed rigid motion. The inner condition is an extra spatial condition of R209. The R212 prescribed metric and genuine flat marked cuff leave that condition free. The asserted incompatibility concerns the exact R221 branch already constructed through its changes of curvature type.

## Local uniqueness for $C^2$ immersions in a positive region

Let $g$ be a $C^2$ metric of strictly positive curvature on a connected two-dimensional manifold. Two $C^2$ Euclidean isometric immersions $X,Y$ that agree on a nonempty open subset agree on the connected manifold. The maps use the same material coordinates. A fixed ambient congruence can be absorbed into $Y$.

In a coordinate disk with a local unit normal, the scalar height $z=e\cdot X$, for a constant vector $e$, satisfies
$$
 H_g z=(e\cdot\nu)\mathrm{II},\qquad
 \det H_g z=K\det g\, (|e|^2-g^{ij}z_i z_j).
$$
The first formula follows by resolving $X_{ij}$ into its tangent and normal parts. The Gauss equation used in the second also holds for $C^2$ immersions. Construct the $C^1$ spatial orthonormal frame from a $C^2$ intrinsic orthonormal frame pushed forward by $DX$ and its unit normal. For its matrix $F$, the connection form $F^TdF$ satisfies the flatness equation distributionally. Indeed, approximate $F$ in $C^1$ to obtain $d(F^TdF)=dF^T\wedge dF$ by commutation of distributional second derivatives, then use orthogonality. The tangential part is the prescribed Levi-Civita connection of $g$. Its curvature and the determinant of the continuous second form are continuous, hence the resulting Gauss identity is pointwise.

At any relative boundary point of the interior of the equality set, the first and second jets agree by continuity. Choose three linearly independent constant vectors $e$ sufficiently close to a common unit normal. For each vector, both height Hessians are uniformly definite with the same sign on a sufficiently small coordinate disk about the point. This follows from strict positive curvature at the point and continuity of both Hessians. Put $u=z_X-z_Y$, $s=(z_X+z_Y)/2$. In dimension two the cofactor is linear, so exact subtraction of the determinant equations gives
$$
 A^{ij}\partial_i\partial_j u+B^k\partial_k u=0,\qquad
 A=\operatorname{cof}(D^2s-\Gamma Ds),\qquad
 B^k=-A^{ij}\Gamma^k_{ij}+K\det g\,g^{kj}(\partial_j z_X+\partial_j z_Y).
$$
The row divergence of $\operatorname{cof}D^2s$ vanishes distributionally by commutation of mixed derivatives. The matrix $\operatorname{cof}(\Gamma Ds)$ has $C^1$ entries. Thus $\operatorname{div}A$ is bounded and the equation has the weak divergence form
$$
 -\operatorname{div}(A\nabla u)+[(\operatorname{div}A)-B]\cdot\nabla u=0 .
$$
Multiplying the entire equation by $-1$ if necessary makes the leading matrix bounded uniformly elliptic on the disk. Its drift is bounded. Extend the coefficients to the whole plane by the identity and zero drift outside the disk to meet the whole-plane convention for their bounds. The two-dimensional strong unique continuation theorem applies with divergence drift and zeroth coefficient zero, and the displayed nondifferentiated drift belongs to every finite $L^p$, $p>2$. Since $u$ vanishes on an open subset of the disk, it has an interior zero of infinite order and vanishes on the disk. See Giovanni Alessandrini, [*Strong unique continuation for general elliptic equations in 2D*, Theorem 1.1](https://arxiv.org/pdf/1004.4527), J. Math. Anal. Appl. 386 (2012), DOI 10.1016/j.jmaa.2011.08.029. The three independent heights give $X=Y$ throughout the disk. The nonempty open coincidence set is relatively closed, proving the assertion.

## Original signed physical witnesses

Write $E=1+w^2$ and $q=rww_r/E$. The metric $g=E\,dr^2+r^2d\theta^2$ has $K=q/(Er^2)$. Use the original quintic baseline and 13 signed macro windows bound in R215. Across each window endpoint $w$ is $C^2$ by the third powers at both ends of its added polynomial. Put
$$
 \rho=\frac{5902958103587057}{590295810358705651712},\qquad
 r_0=\frac{2951479051793529}{295147905179352825856}.
$$
The second number is the actual upper endpoint of the R209 rotational window. Exactly $r_0-\rho=1/590295810358705651712>0$. On 1,325 rational intervals respecting every macro endpoint, the original R215 metric enclosure gives
$$
 w>4.0646780266\,10^{-6},\qquad q>1.6521596189\,10^{-11}
 \qquad(\rho\le r\le 53/200).
$$
Thus the genuinely open inner rotational patch $\rho<r<r_0$ and the circle $r=r_*$ belong to the same positive component. All these test intervals lie on the original macro side.

Extend the R209 rotational map by $Y=(r\cos\theta,r\sin\theta,z_0+\int_r^{r_0}w(s)\,ds)$ throughout that annulus. Its angular-radial second fundamental component $m=\mathrm{II}_{r\theta}$ vanishes identically, including after any rigid motion. At $r_*$ the exact R221 chart has $n=\mathrm{II}_{\theta\theta}/r\ne0$ and $v=m/n$. In the original raw angle, the signed imaginary coefficient of its reference at frequency two is exactly $-6563656371622141/72057594037927936$. The R221 Taylor-cell 123 endpoint bounds the real-circle supremum of the complete $v$ error by $13111/10^6$. A Fourier coefficient has modulus at most the real-circle supremum. Consequently
$$
 |v_2|>0.07797803036878 .
$$
In particular $m$ is nonzero somewhere on the physical circle. Reversing the surface normal preserves the ratio. The fixed angle reparametrization also preserves the property that $m$ vanishes identically on a circle. Local uniqueness propagated throughout the connected positive annulus now contradicts the two spatial conditions.

Run `keep_positive_core_and_mode.py` with the R208 raw rim as `--raw`, the signed macro geometry as `--geometry`, the R209 `rotational-core-definition.json` as `--core`, the R221 `keep-characteristic-reference-barrier.json` as `--collar`, the R219 signed reference regenerated with its original generator as `--ref`, and a fresh `--out`. It checks the original coefficient, radius and R221 row, and encloses the entire radial interval by rational bounds. SHA-256 of its source and output are `f4c88233d288e87ab7d871e27d40b68d6b2d850206e7e1114dbea828b3f3b4d8` and `efa5d0127aae64c18eaab1507b8084d4d73ca651671571f4c5e79526d94b5e3b`. All five input identities are recorded in `keep-positive-core-and-mode.json`.

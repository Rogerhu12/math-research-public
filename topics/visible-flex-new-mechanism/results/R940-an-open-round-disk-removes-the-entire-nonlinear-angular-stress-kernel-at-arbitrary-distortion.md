# An open round disk removes the nonlinear angular stress kernel at arbitrary distortion

On the [complete two-center upper cap](./R940-two-certified-star-centers-and-one-isometric-waist-on-the-complete-macroscopic-142-link-motion.md), let $H$ be the candidate angular metric associated with an actual positive radial field and a single marked comparison metric. On the complementary open disk of the completed angular sphere take $H=\sigma$, the unit round metric. Assume the completed $H$ is smooth and positive definite. No comparison of its distortion to one is assumed.

Choose an orientation-preserving uniformizing diffeomorphism $F$ on the whole angular sphere, so that $A=F^*\sigma$ and $H=(1+a)A$. A centering or three-point choice fixes the initial conformal freedom; the result below concerns that actual choice. For $Y$ ranging over all round harmonics outside degree one form the signed loads
$$
             m_Y=\int Z_Y:(H-A).
$$
These are exactly the radial left-hand side minus the *full* spherical angular remainder in the [nonlinear stress identities](./R940-the-exact-nonlinear-spherical-stress-equations-on-the-full-moving-physical-cap.md), including the auxiliary disk if $F$ moves there.

**If every $m_Y$ vanishes, then $H=F^*\sigma$ on the whole sphere and $F$ agrees with one orthogonal rotation on the planted open round disk.** After removing that rotation the recovered actual angular map fixes the entire open disk and all of its boundary jets. Conversely a genuine angular isometry has all the loads zero when that isometry is taken for $F$. In the Hersch normalization every exact angular isometry is centered, and all centered uniformizing maps differ by a rotation, so this is an equivalence in that normalization. The assertion covers arbitrarily anisotropic positive $A$.

## Recovery on the planted disk

All covariant derivatives, traces and cofactors below use $\sigma$. For a scalar $f$ put $Q_f=\nabla^2 f+f\sigma$. In dimension two the cofactor is linear and self-adjoint on symmetric tensors. The numerator of $Z_Y$ is $-\operatorname{cof}Q_Y$. In degree one $Q_Y=0$ identically. Therefore zero loads imply
$$
        \int a\,\operatorname{cof} A:Q_f=0
$$
for every smooth scalar $f$, by convergence of its spherical harmonic series. In other words $L_A^*a=0$, where $L_A f=\operatorname{cof} A:(\nabla^2 f+f\sigma)$.

On the open auxiliary disk $A=\lambda\sigma$ for a positive smooth function $\lambda$, and $a\lambda=1-\lambda$. Testing with compactly supported functions there gives $\Delta\lambda=2(1-\lambda)$. Independently $A$ has curvature one, whence $\Delta\log\lambda=2(1-\lambda)$. These two identities imply
$$
       |\nabla\lambda|^2=B(\lambda),\qquad B(s)=2s(1-s)^2.
$$
Consider a point where this derivative is nonzero. In the gradient and perpendicular directions the Hessian is diagonal. Its eigenvalues are $u=B'(s)/2=1-4s+3s^2$ and $v=2(1-s)-u=1+2s-3s^2$, where $s=\lambda$. On the unit sphere the Bochner formula gives
$$
        0=v(u-v)+(B''(s)/2+1)B(s)=-6s(1-s)^2(s+2).
$$
Indeed, evaluate $\tfrac12\Delta B(s)=u(u+v)+B''B/2$ and also $\tfrac12\Delta |\nabla\lambda|^2=u^2+v^2-B$. The displayed equality forces $s=1$, which would give $B=0$. Thus the gradient vanishes throughout the open disk, and the equation for $\Delta\lambda$ forces $\lambda=1$ there.

The global formal adjoint $L_A^*$ has smooth coefficients and a uniformly positive definite principal part on the compact sphere. Expanding its divergence terms gives an ordinary scalar linear second-order elliptic operator with smooth lower-order coefficients. Weak unique continuation from the nonempty open disk gives $a=0$ on the connected sphere. On a connected open round disk an orientation-preserving local round isometry is the restriction of a rotation, by matching its value and derivative at one point and continuing along short round geodesics. All identities also hold on a narrower planted open set. Roundness is needed only somewhere on a genuine two-dimensional open set.

## Uniform finite testing on a compact class

Fix an actual material chart, an open planted disk, and a compact class of smooth completed input tuples $(H,F)$ in a topology that implies uniform convergence of $H,F,dF$. Assume the class is closed in that topology, each of its elements meets the preceding regularity and positivity conditions, and $H=(1+a)F^*\sigma$. For every desired positive upper bound $\eta$ on $\|a\|_\infty$, there are a finite degree $L$ and a tolerance $\delta>0$ such that
$$
         \max_{\ell\le L,\ \ell\ne1,m}|m_{Y_{\ell m}}|<\delta
              \quad\Longrightarrow\quad \|a\|_\infty<\eta
$$
throughout this class. A violating sequence with $L\to\infty$, $\delta\downarrow0$ would have a limit violating exact recovery. The same argument gives proximity of $F$ to a single rotation on a fixed compact subdisk in any derivative norm controlled by the compactness assumptions. Smooth class compactness, or a separate genuinely uniform regularity estimate with an admissible regular limiting class, is essential. The finite threshold here has no numerical value. It does not assert a uniform *linear* inverse near degenerating development charts.

For the original thick input this identifies a complete consistency test for the physical upper disk, with the lower disk obtained by reflection. Applying it requires an actual common $g$, a positive developed angular metric and a bound on the residual loads for the chosen physical radial field throughout the time interval. Actual normal curvatures, the waist repair at nonzero tolerance and its tube margin must be checked on the same recovered positions.

A [finite Gram test with a computable tail and differential-distortion constant](./R940-a-finite-matrix-gives-a-certified-full-spectrum-stress-inverse-on-the-physical-cap.md) evaluates the remaining inverse bound for an individual angular chart.

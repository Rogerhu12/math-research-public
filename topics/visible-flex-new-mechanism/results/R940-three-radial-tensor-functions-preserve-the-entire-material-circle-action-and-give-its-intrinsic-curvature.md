# Three radial tensor functions preserve the entire material circle action

**Status: proved.** The construction gives one positive rotational metric and an exact change to radial conformal coordinates. It enlarges the finite representation used on the retained nineteenth physical cap. It does not assert that this physical cap is isometric to the newly selected metric.

## A complete smooth rotational tensor

Write $q\in\mathbb R^2$, $s=|q|^2$, and let $\mathcal J$ be rotation by $\pi/2$. For three real $C^2$ functions on $[0,1]$ define
$$
L(q)=\alpha(s)I+\beta(s)(2qq^T-sI)
+\gamma(s)\{q(\mathcal Jq)^T+(\mathcal Jq)q^T\},
\qquad g(q)=\exp L(q).
$$
The matrix exponential is positive definite. All entries are $C^2$ at the pole because $q$, $\mathcal Jq$ and $s$ are polynomial coordinates. For every rotation $U$,
$L(Uq)=UL(q)U^T$ and $g(Uq)=Ug(q)U^T$, so the full continuous circle action is exactly isometric.

Every rotational $C^2$ symmetric tensor whose coefficient functions have this smooth polar form is included. In particular this represents both independent radial stretches and radial angular shear; it is not restricted to a scalar conformal factor in the current finite material coordinates.

On the unchanged open cap collar put
$$
\beta=\gamma=0,\qquad \alpha=\log(R^2/s).
$$
Then $g=R^2(dr^2/r^2+d\theta^2)$, exactly the original cylindrical metric with $\ell=-R\log r$. The functions can be blended to the interior with the existing $C^2$ quintic cutoff in $\ell$ and cubic splines in $s$. Near the pole that cutoff is identically one, so the logarithm in the collar never creates a pole singularity. Using the same tensor on the two caps joins to the original product waist. The material panel uses its existing metric on its fixed open footprint, with the unchanged cylindrical collars on all interfaces.

## Exact radial conformal coordinates and the unchanged motion

For $r>0$ write $u=s\beta(s)$, $v=s\gamma(s)$, $w=\sqrt{u^2+v^2}$, with $\operatorname{sinhc}(0)=1$. In the unit radial and angular frame,
$$
g=e^\alpha
\begin{pmatrix}
\cosh w+u\operatorname{sinhc}w&v\operatorname{sinhc}w\\
v\operatorname{sinhc}w&\cosh w-u\operatorname{sinhc}w
\end{pmatrix}.
$$
Let
$$
T=\cosh w-u\operatorname{sinhc}w>0,\qquad d=\log T.
$$
In coordinates $(r,\theta)$ the metric is $A\,dr^2+2B\,dr\,d\theta+C\,d\theta^2$, where
$$
C=r^2e^\alpha T,\qquad
B=re^\alpha v\operatorname{sinhc}w,\qquad
E:=A-B^2/C=e^\alpha/T.
$$
Define
$$
\psi(r)=\int_1^r \frac{B(t)}{C(t)}\,dt,\qquad
\xi(r)=\exp\left(\int_1^r\frac{dt}{tT(t)}\right).
$$
With $\vartheta=\theta+\psi(r)$,
$$
g=E\,dr^2+C\,d\vartheta^2
=\frac{C}{\xi^2}(d\xi^2+\xi^2d\vartheta^2).
$$
The map $\Psi(re^{i\theta})=\xi(r)e^{i(\theta+\psi(r))}$ is an orientation-preserving diffeomorphism of the disk. Indeed $\xi'>0$, $\xi(1)=1$, and $T=1+O(r^2)$ at zero gives $\xi(r)=c r\exp O(r^2)$ with $c>0$. Also $B/C=O(r)$, so the angular shift has a smooth even expansion in $r$. For $C^2$ coefficient functions the same assertions follow by integrating the continuous derivative formulas; $\Psi$ and its inverse are $C^2$ at zero. On the open original collar, $T=1$ and $B=0$, hence $\xi=r$ and $\psi=0$: the change is exactly the identity there.

The map $\Psi$ commutes with every material rotation. Consequently, for the actual global cap chart $Q$ and every phase rotation $U_t$,
$$
(\Psi\circ Q)^{-1}U_t(\Psi\circ Q)
=Q^{-1}U_tQ.
$$
Thus changing to these exact conformal coordinates preserves the entire actual circle action, every material trajectory and both displacement quantities. No new motion is obtained by a change of coordinates alone. The value here is that a finite cubic chart need not simultaneously represent the radial stretch and angular twist that the three new tensor functions already describe exactly.

The same argument extends over both closed caps and the product waist because $\Psi$ is the identity on an open collar. In particular it preserves the already specified moving-panel clock.

## Intrinsic curvature and area of this same tensor

Let $f=\alpha+d$, with subscripts $s$ denoting derivatives. In the orthogonal coordinates above, set
$$
J=r e^{f/2},\qquad \frac{d\ell}{dr}=e^{(\alpha-d)/2}.
$$
The identity $K=-J_{\ell\ell}/J$ gives, including its continuous pole limit,
$$
\boxed{
K=-2e^{d-\alpha}
\left[f_s+s f_{ss}+d_s(1+s f_s)\right].
}
$$
To check the formula directly,
$J_r/e^{(\alpha-d)/2}=e^d(1+s f_s)$ and
$J e^{(\alpha-d)/2}=r e^\alpha$. These identities require the derivatives of both anisotropic functions. The old scalar formula cannot be reused on a new nonscalar tensor. At the pole,
$$
K(0)=-2e^{-\alpha(0)}\{\alpha_s(0)-2\beta(0)\}.
$$
Since $\det g=e^{2\alpha}$ in Cartesian coordinates, the whole cap area is
$$
\operatorname{Area}_g=\pi\int_0^1 e^{\alpha(s)}\,ds .
$$
These give curvature and area tests of the exact new target before any attempt to fit it to the physical cap. Positivity of the tensor and an improved sampled Gram error alone do not imply that it admits the required thick embedding.

## Actual input and finite computation

The first direct pricing script is
[the three-function calculation](../scripts/r940_price_three_radial_tensor_functions_on_the_actual_nineteenth_world_and_Q64.py), with
[its complete parameters](../computations/20261208-price-the-complete-rotational-tensor-on-the-unchanged-nineteenth-world.json).

It restores the entire actual nineteenth world and actual Q64 derivatives from **48055523408**, complete parameter SHA-256
**2b367c78c4bca455b7f01eadbb1cab2eec81a25de21ba491c3019400539e54f5**,
and the exact waist table
**06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98**.
All physical coefficients, all material maps and all retained contact pairs stay fixed. The finite convex objective uses the operator norm of the difference of two logarithms only to select a candidate; its reported actual relative Gram is recomputed from $g^{-1/2}Gg^{-1/2}$. These quantities are not interchangeable. The candidate's intrinsic curvature and area are separately evaluated from the formulas above. This is not a completed common metric, a continuous curvature certificate or a flex completion.

# Recovering the tangent phase of a prescribed Gauss map on the full material annulus

## 1. The normal equation determines an unoriented tangent phase

Let $g=m(y)^2dy^2+D(y)^2dp^2$ on $[0,1]\times(\mathbb R/2\pi\mathbb Z)$, with positive $C^1$ coefficients. Fix an oriented $C^1$ orthonormal frame $(P,T,N)$ of $\mathbb R^3$ in the same material coordinates. Its last vector is a proposed Gauss map. For a regular $C^2$ spatial seed $A$, examples are its unit normal and $P=A_y/|A_y|$, $T=N\times P$. All first derivatives of this frame use only the two-jet of $A$. If a second measured shell proposes a different normal at the same material point, the directions have to be compared in the same spatial frame before changing $N$.

Write $\omega=T\cdot dP$, $d_0=D_y/m$ and $\lambda=d_0\,dp-\omega$. For a unit complex phase $z=e^{i\alpha}$ put
$$
 U=P\cos\alpha+T\sin\alpha,\qquad V=-P\sin\alpha+T\cos\alpha .
$$
The vector-valued one-form $\Theta=mU\,dy+DV\,dp$ has the prescribed Gram matrix and the proposed positive normal at every point. Its curl in the order $(p,y)$ has the following three components in the $(U,V,N)$ frame:
$$
 \partial_p(mU)-\partial_y(DV)=
     D(\alpha_y-\lambda_y)U+
     m(\alpha_p-\lambda_p)V+
     (C\cos\alpha-B\sin\alpha)N,
$$
where
$$
 C=D\, T\cdot N_y-m\,P\cdot N_p,\qquad
 B=D\, P\cdot N_y+m\,T\cdot N_p .
$$
Indeed $V\cdot dU=\omega+d\alpha$. The unit-length equations supply the two tangential components, and differentiating orthogonality to $N$ gives the last component. The equations make sense for local real lifts of a periodic $z$.

Let $r=B+iC$. On the open set where $r\ne0$, cancellation of the normal component requires exactly $z=\pm r/|r|$. A continuous choice of sign on one connected component is constant relative to $r/|r|$. Where $r=0$, the normal equation leaves the entire phase circle available. The two spin equations still apply there. In particular, division by $|r|$ followed by an arbitrary assigned value on its zero set could lose smooth solutions.

## 2. An integral compatibility test at the regularity of an actual measured surface

Suppose an oriented isometric immersion with this $N$ exists. Its normalized derivatives have local phase $\alpha$ in the given frame. On every piecewise $C^1$ material path $\gamma:x\to y$ its phase satisfies
$$
 z(y)=z(x)\exp\!\left(i\int_\gamma \lambda\right).
$$
Consequently every loop has spin period in $2\pi\mathbb Z$ and
$$
 \operatorname{Im}\left\{\overline{r(x)}\,r(y)\,
                 \exp\!\left(-i\int_\gamma\lambda\right)\right\}=0.
$$
The latter condition needs the continuous values of $r$ at its two endpoints and the continuous spin along the path. No derivative of $r$ or third derivative of the spatial seed appears. For a hard tangent phase $z_*$ at an initial point the stronger condition is $\operatorname{Im}\{\overline{z_*}\,r(y)e^{-i\int_\gamma\lambda}\}=0$. Two boundary phases fixed in the material coordinates require their actual complex ratio, including its sign. A constant rotation of the reference frame through $\sigma$, or a $C^1$ variable rotation, transforms $r$ to $e^{-i\sigma}r$, $z$ to $e^{-i\sigma}z$ and $\lambda$ to $\lambda-d\sigma$. Thus the tests do not depend on this choice of reference frame.

Conversely assume the periods of $\lambda$ around **all** loops belong to $2\pi\mathbb Z$. Choose the phase at one point and define it by the path integral. Path independence of its exponential and integration along short coordinate lines give a single $C^1$ unit phase with $dz=iz\lambda$, even with merely continuous $\lambda$. If the stronger normal test holds everywhere, the three curl components vanish. Integrating $\Theta$ then gives a single-valued $C^2$ immersion exactly when its vector period on a generator of the annulus vanishes. A full prescribed initial boundary circle with $DV$ equal to its registered derivative already supplies this zero period. The terminal position must still equal the integrated value up to precisely the rigid motions allowed for that cap. The spin, the three-component position period, the terminal placement and the joining second derivatives are separate conditions. This is an equivalence for the chosen Gauss map. There is no restriction here on the different Gauss map of another possible isometric embedding.

For smooth data $d\lambda=0$ recovers the signed Gauss-area condition $N\cdot(N_y\times N_p)=-\partial_y(D_y/m)$. This follows from $d\omega=-N^*\Omega$ for the unit sphere's oriented area form. The integral version avoids differentiating a merely continuous connection. In particular, suppressing the normal component on isolated cells need not repair the angular periods or tangential curl.

## 3. Fitting the normal and the phase before changing one physical surface

The exact squared curl divided by $mD$ is the sum
$$
 \frac Dm |z_y-i\lambda_y z|^2+
 \frac mD |z_p-i\lambda_p z|^2+
 \frac1{mD}\big(C\,\operatorname{Re}z-B\,\operatorname{Im}z\big)^2 .
$$
This identity follows term by term from §1 for $|z|=1$. The displayed expression itself is a positive quadratic form in the two real components of an unrestricted complex function and their derivatives. This permits a linear initial solve with the actual boundary phases. A relaxed zero of the phase field carries no candidate oriented frame. Any unit-valued refinement must measure the energy again. On a periodic grid the transport cost of an edge from $i$ to $j$ can be evaluated as $|z_j-e^{i\ell_{ij}}z_i|^2$ with $\ell_{ij}$ a specified real integral approximation to $\lambda$. The wraparound edge is part of this cost. Approximate edge quadrature, finite angle controls and an unconstrained relaxation give no continuous incompatibility conclusion.

The normal map itself is a trial variable. For a known $N$ and a compactly supported ambient field $H$, use $\widehat N=(N+H)/|N+H|$ wherever the denominator is positive. Both first derivatives of $\widehat N$ follow from the tangent-plane projection divided by that denominator. For example, at $H=0$ set $W=(I-NN^\top)H$. The actual signed area $J=N\cdot(N_y\times N_p)$ has derivative
$$
 \dot J=N\cdot(W_y\times N_p+N_y\times W_p).
$$
The omitted term $W\cdot(N_y\times N_p)$ is zero. An update fitting $J$ to $-\partial_y(D_y/m)$ must retain exposed hard normal traces. Matching the area alone imposes neither normal mixed compatibility nor a closed Cartesian primitive. A local gauge for $\widehat N$ is supplied by projecting a known material tangent onto its orthogonal plane and normalizing. A nonpositive chart margin requires a different chart or an explicitly unresolved sample.

Finally, take the two target derivatives $mU,DV$ from the same proposed normal and phase. The two-column projection in §7 of the equatorial transport result fits them by a *single* Cartesian field. The physical endpoint poses, hard annular traces and complete marked caps must be carried by that field. In particular a fitted angular derivative with nonzero mean cannot be the derivative of a periodic position. For the realized derivative error matrix $E=[X_y/m-U,\;X_p/D-V]$, the pointwise relative Gram error is at most $2\|E\|_{\rm op}+\|E\|_{\rm op}^2$. Finite integrated residual alone supplies no uniform bound of this form. The actual proposed position and its derivatives determine the new Gauss map, the two normal balls and the material displacement with both rigid chiralities.

[Equatorial transport, the true Cartesian primitive and its two-column fit](R935-registered-equatorial-Gauss-transport-from-the-whole-waist-to-the-folded-cap.md)

## 4. A measured large-displacement target with a new spatial shoulder

The six-rate calculation reached 53 operations with independent-grid Gram error 0.738491 and a finite-label material-displacement lower witness divided by its sampled initial diameter of $0.129347$. A distinct **rejected** full trial in its original archive attained finite material-witness to sampled-initial-diameter ratios above $0.3989$ on both work grids, with curvature products above 32 on each. These finite ratios are not lower bounds normalized by an upper bound for the continuous initial diameter. Use only the two cap poses of that trial as terminal data for a new shoulder. Its interior positions and its operation count do not enter the new surface.

Starting from the measured 53-operation shape, let $(R_0,t_0)$ be one actual cap pose and $(R_1,t_1)$ the corresponding archived large-step pose. Take a unit quaternion $q_*$ representing $R_1R_0^\top$ with nonnegative scalar part, $q_I=(1,0,0,0)$, and $v=t_1-R(q_*)t_0$. On the entire hemisphere set
$$
 q(y)=q_I+\ell\chi(y)(q_*-q_I),\qquad
 X_{\rm wide}=R(q/|q|)X+\ell\chi(y)v ,
$$
where $0\le\ell\le1$ and the fixed $C^2$ step $\chi$ is zero near the waist and one near the cap. Since $q_*\cdot q_I\ge0$, the squared norm of the convex combination is at least $(1-\ell\chi)^2+(\ell\chi)^2\ge1/2$ in exact arithmetic. The full fraction reaches the specified terminal rigid pose. The public calculation records the finite matrix and translation discrepancies against that actual target. It pins both hard plateaus of the incoming finite frame to shared literal quaternion/translation values and zero derivatives, compares the signed spatial derivatives with the original evaluated input, and uses the modified source identity throughout. No new operation is credited for this numerical boundary convention.

For each tested broad placement the program fits both columns of §3. It also fits the three second derivatives suggested by the same $N,U,V$ and the prescribed connection. In $(y,p)$ their tangential parts are $m_yU$, $D_yV$, $-DD_yU/m$. Their signed normal coefficients are $-mU\cdot N_y$, $-(D V\cdot N_y+mU\cdot N_p)/2$, $-D V\cdot N_p$. The middle coefficient averages the two available values and retains their actual difference. The fitting space contains independent translations of both complete terminal caps, extended across their shoulders, and periodic three-coordinate fields clamped away from the ends. The physical map on which the three Gram entries and all geometric quantities are reread has one set of derivatives throughout.

Different placements are alternative starts from the same measured 53. A broad placement and a repair fitted to it may be tested together as one proposed displacement from 53. The program compares their actual complete surfaces on two grids and credits only the ultimately selected lineage. It evaluates a third grid independently. Actual matched-material amplitude uses both components of the orthogonal group, and unlabelled shape change has its separate marked-circle test.

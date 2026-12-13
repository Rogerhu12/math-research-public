# Both Gauss curvature masses and all parallel volumes are fixed on the long-arm sphere

**Proved.** The [long-arm sphere with round sleeves from 5.90](R940-complete-round-sleeves-from-590-and-two-variable-width-plates-leave-one-disk-to-fill-on-the-long-arm-sphere.md) can satisfy two additional equalities, in the same continuous $C^2$ family:
$$
     \int K_-\,dA=19.5,\qquad
     \int K_+\,dA=19.5+4\pi,\qquad K_\pm=\max(\pm K,0).
$$
All the previous conclusions hold simultaneously. These include one common-metric disk of area greater than $31$, the two initial-distance tests on this disk, a fixed area form on the whole sphere, constant volume and total mean curvature, $D_0<9.9304$, reach greater than one and the final discrepancies above $3.052$ marked and $.487$ unmarked. The integral constraints are exact at a fixed finite spatial frequency. The full metric on the other disk remains open.

The proof uses the four unassigned curved sides of the two symmetric plates. A rank-one change of the second form there has a gain in the integral of $K_-$ that can be evaluated without knowing the varying planar edge curvature in detail.

## 1. Curvature on the four sides of the plates

We first calculate on the $C^{1,1}$ limit before smoothing. Use the notation of the linked proof, $b=1.005$, $H=2.4$, $c=H+b$, $R=2.017$, $r=R+m$, $1.12<l<1.235$, $t=\arcsin(l/r)<.659$. For an arclength edge $\gamma(s)$ of a plate write $\nu$ for its outward planar unit normal, $\gamma''=\kappa\nu$, and $E$ for the fixed normal of the plate plane. Its curved side is
$$
       X=\gamma+b N,\qquad N=\nu\cos\phi+E\sin\phi,\qquad
                        -\pi/2\le\phi\le\pi/2 .
$$
Over each smooth piece put $J=1-b\kappa\cos\phi>0$. The metric, principal curvatures of $dN$ and area density are
$$
       J^2 ds^2+b^2d\phi^2,\qquad
       \mu=\frac{-\kappa\cos\phi}{J},\quad 1/b,\qquad bJ .
$$
On one whole edge $\kappa=1/R$ along two arcs of length $Rt$ and $\kappa=-1/m$ along arcs of total length $2mt$. Thus $\int\kappa\,ds=0$, $\int\kappa_+\,ds=2t$ and $|\mu|\le 1/b$. The four curved sides contribute
$$
   A_{\rm sides}=8\pi b r t,\qquad
       \int_{\rm sides}K_-\,dA=\int_{\rm sides}K_+\,dA=16t.                \tag{1}
$$
The plane faces have zero curvature.

## 2. Bounds for the rest of the shell

Here is an estimate uniform over $0\le q\le .63$:
$$
                   2\pi\le\int_{\rm rest}K_-\,dA<8.20.                  \tag{2}
$$
The signed integral on the rest is $4\pi$ by (1) and the Gauss map degree of the parallel sphere. We bound the positive integral. Over interior points of the old helical strip the paired normal surfaces have $K\le0$. Indeed the original strip is ruled, and the parallel maps through the indicated distance have positive tangential Jacobians. The two tip vertices give hemispheres, contributing $4\pi$ together. The two vertices at $x=b$, $y=\pm H$ each give a spherical normal region of area $\pi$ since the two boundary tangents are perpendicular. All remaining exceptional point feet, including the pinch and tangential joins, have opposite tangent rays and therefore zero normal area. The straight parts of the edges have zero Gauss curvature.

For any smooth boundary curve of the old two-dimensional strip the normals range over a semicircle perpendicular to its tangent, centered at the exterior unit conormal $\nu$. For curvature vector $\boldsymbol\kappa$, its positive contribution per unit curve length is
$$
 \int(-\boldsymbol\kappa\cdot N)_+\,d\phi
                    =|\boldsymbol\kappa|-\boldsymbol\kappa\cdot\nu .      \tag{3}
$$
Indeed the Gauss determinant times the area density is $-\boldsymbol\kappa\cdot N$, by differentiating the unit normal in arclength and angle. The term from the rotation of the normal frame is a multiple of the angular derivative and drops out. The integral is obtained by adding the absolute value and the signed integrals and dividing by two.

We give the calculation on the upper half. Write $k=q/[H(1-.55/3)]$, $w=\theta'(y)=k(1-.55 y^2/H^2)$ and $a=w'(y)$. At $x=b$ the edge is $b n_\theta+yE$ with conormal $-n_\theta$. Its acceleration pairs nonnegatively with the conormal. The other component of the curvature vector times arclength has absolute value $b|a|\,dy/(1+b^2w^2)$. Formula (3) is therefore bounded in integral by $.55bk$.

On the curved boundary use $y=H\sin z$, $x=c-H\cos z$, $u=\cos z$, $v=\sin z$, $0\le z\le\pi/2$, and
$$
 P^2=1+x^2w^2,\quad B^2=1+x^2w^2u^2,\qquad
 n_1=u-Hu^2 xw^2,\quad n_2=2Hvu w+Hu^2ax-vwx .
$$
The velocity is $H(v n_\theta+u xw e_\theta+uE)$ with length $HB$. The acceleration divided by $H$ has components $(n_1,n_2,-v)$ in $(n_\theta,e_\theta,E)$. Its components on the conormal and the strip normal are respectively
$$
       A_1=\frac{uP n_1-v(n_2 xw-v)/P}{B},\qquad
       A_2=\frac{n_2+v xw}{P}.
$$
The first is positive, since
$$
  PB A_1=1+x^2w^2-Huxw^2\big(u^2(1+x^2w^2)+2v^2\big)-Hvu^2ax^2w,
$$
where $a\le0$ and $Huxw^2\le c^2 k^2/4<.301$. Also
$$
       A_2=\frac{Huv k}{P}\left(.9+2.2u^2-1.1cu/H\right),
$$
whose parenthesis lies in $[0,2]$. The contribution of (3) on this edge is
$$
 \int_0^{\pi/2}(\sqrt{A_1^2+A_2^2}-A_1)\frac{dz}{B}
                 \le\int_0^{\pi/2}2Huv k\,dz=Hk .
$$
After doubling, the total positive integral off the plate sides is between $6\pi$ and $6\pi+2(H+.55b)k$. This proves (2).

In particular on the unchanged limit,
$$
                  \int K_-\,dA<8.20+16(.659)<18.75.                    \tag{4}
$$
These integral estimates pass with vanishing errors to the smooth versions **before** the changes below. To see uniformity, take any sequence of clock values converging to a limit as the smoothing scales tend to zero. On compact subsets of the open pieces above, the distance to the core near the level is given by the corresponding regular foot parametrization. It is smooth there and varies smoothly in the spatial variables with continuous dependence on the moving parameters. This follows by local inversion, using the strict normal radius, with an interior direction of the normal cone on each edge and vertex patch. The same applies on the plane pieces and cylinders. Thus convolution gives convergence of two derivatives there. The seams of these finitely many pieces, the center lines and the additional cuts used in the smoothing have area zero in the limit. The axial modifications and the changes along the tapers shrink to lines. In common transverse graph charts the area densities are bounded and converge, and the curvatures are bounded uniformly. Dominated convergence gives the assertion, including for $K_-$ itself. The small corrections of the three parallel-volume coefficients on fixed patches make only $o(1)$ further changes.

## 3. Raising the negative integral by varying a single principal curvature

Set $\kappa_*=.997>1/b$. At each point of a side imagine replacing $\mu$ by the two values $\pm\kappa_*$ in proportions giving mean $\mu$. The resulting negative integral density relative to area is $(\kappa_*-\mu)/(2b)$. Its integral over the four sides is
$$
                  4\pi\kappa_* r t >4\pi\kappa_* (1.12)>14.0,           \tag{5}
$$
by (1) and $rt\ge l$. With (2) this would give a total over $20.28$. We realize this lower estimate to arbitrarily small loss using smooth displacements, retaining the strict curvature margin.

Use compact inner pieces of each of the circular edge arcs and of the $\phi$ interval. Smooth cutoffs $0\le\psi\le1$ equal one except near the ends and zero in smaller neighborhoods of the ends. They may be chosen in fixed fractions of the respective parameter intervals. Both $m$ and $t$ have positive minima by Section 1 of the preceding proof and compactness. The omitted parts and the transitions can thus be made arbitrarily small in area uniformly in $q$. All supports are separated from the retained disk. In particular the edge offsets have abscissas in the plate interval. On a first arc the abscissa relative to the start is $(R-b\cos\phi)\sin z$, and on the next arc the distance from the center is $(m+b\cos\phi)\sin z$. The latter is below $l$ since $m+b<r$. The same holds at the reflected end. The face and axial attachments, and all three correction patches, can be kept off these supports.

Let $p=(\kappa_*+\mu)/(2\kappa_*)$. On a circle of period one take $+\kappa_*$ on the interval $[0,p)$ and $-\kappa_*$ on its complement. Convolve in the circle variable with a fixed smooth nonnegative unit-mass kernel of very small support. The result $B(\xi,\mu)$ is smooth jointly in the periodic argument and $\mu$, has mean $\mu$ and takes values between the same bounds. The change in the averaged negative part from this smoothing is uniformly as small as desired. Take the periodic zero-mean solution
$$
                       W_{\xi\xi}=B(\xi,\mu)-\mu .
$$
On the sides of the actual smoothed surface use the $(s,\phi)$ coordinates by normal graph identification with the regular limiting pieces. Add to the position a displacement along its unit normal of signed size
$$
        -\lambda n^{-2} J^2\psi\, W(ns,\mu),\qquad 0\le\lambda\le1,        \tag{6}
$$
using the limiting factors $J,\mu$ on these compact pieces. Here $n$ is an integer chosen large after the cutoffs and the regular smoothing scales. The surfaces on these supports have uniformly bounded derivatives through any fixed order as the prior smoothing scales decrease, since they are in the smooth interiors.

The size and first derivatives of (6) tend uniformly to zero. Its Hessian has leading entry $-\lambda J^2\psi(B-\mu)$ in the $ss$ position, other entries $O(1/n)$. With the convention $dN$ the normal graph changes the shape operator to leading order by **minus** the raised Hessian. Thus in an orthonormal frame along the two coordinate directions of the limiting surface the principal matrix is, up to an arbitrarily small uniform error,
$$
              \operatorname{diag}\big(\mu+\lambda\psi(B-\mu),\,1/b\big).
$$
The comparison can be made in orthonormal frames by projecting the first direction to the new tangent space and completing with its orientation. The first entry is a convex combination of $\mu$ and $B$. All absolute curvatures remain strictly below one. Local normal-ball inequalities then hold uniformly with a strict margin on small coordinate neighborhoods by integration along projected segments. For pairs separated in the parameter surface the limiting tube of radius $b$ and first jet convergence give strict margins as in the axial installation. This proves a uniform tube of radius greater than one for sufficiently small prior scales and sufficiently large $n$.

At $\lambda=1$ the integral approaches the value from (5) to the losses from the chosen cutoffs and periodic smoothing. This follows by partitioning each $s$ interval into lengths $1/n$, freezing the other arguments within each and using uniform continuity. The remaining lengths at the two ends tend uniformly to zero. All losses can be chosen to give
$$
                 I(0)<19,\qquad I(1)>20,\qquad I=\int K_-\,dA,           \tag{7}
$$
including the unchanged part of the surface.

## 4. Holding the other quantities fixed and selecting a continuous amplitude

Use the three independent normal variations of the preceding proof for **each** $\lambda$, off the supports of (6). The volume, area and total mean curvature of the whole object converge uniformly to the unmodified targets by the parallel-volume argument there. Their first two $\lambda$ derivatives tend to zero. Indeed their first variations integrate the normal velocity against $1,2H_{\rm mean},K$ respectively. The velocity is $O(n^{-2})$ and its $\lambda$ derivative is $O(n^{-2})$. The curvature and area factors and their first $\lambda$ derivatives are bounded, by the explicit first and second spatial derivatives in (6). Thus on the correction patches the three small amplitudes which restore the targets have first two $\lambda$ derivatives tending to zero by the fixed invertible variation matrix. The inequalities (7) and the tube margin still hold.

There is an exact continuous selection for $I=19.5$ despite the absolute value. For fixed prior smoothing and large $n$ the density $K\,dA$ on every support of (6) has second $\lambda$ derivative $O(1/n)$ relative to fixed chart measure. To check it, write the density as the determinant of the second form divided by the square root of the metric determinant. The first derivatives of the position vary by $O(1/n)$, so the normal and metric factors vary by $O(1/n)$ also after one or two $\lambda$ derivatives. The position Hessian adds a matrix linear in $\lambda$ whose leading spatial matrix has rank one, in the $ss$ slot only. Its determinant has zero quadratic coefficient at leading order. All remaining terms and their first two $\lambda$ derivatives are bounded by $C/n$ after the constant and linear terms are removed. On the three correction patches the second derivative tends to zero by the preceding paragraph. Elsewhere the density is independent of $\lambda$.

Consequently $I(\lambda)+\eta_n\lambda^2$ is convex with $\eta_n\to0$, uniformly in the pose. Locally, take the maximum of zero and the negative density after adding the same small quadratic to both, then integrate. For $\eta_n<.2$, any point where $I=19.5$ has all later secant slopes for $I$ strictly positive. Indeed the convex function has incoming slope at least $.5$ from zero by (7), and removing the quadratic costs at most $2\eta_n$. Thus the root exists and is unique. Joint continuity in $q,\lambda$ and compactness imply continuity of this root in $q$.

Fix these finite choices. The cutoffs and normal graphs preserve continuity of the spatial $C^2$ family. They leave the rigid sleeves and the assigned disk unchanged. Since the changes can be taken arbitrarily small in first jets with the uniform strict tube, the initial slot and meridian estimates pass to the new family by exactly the limiting comparisons of the preceding proof. In particular the shrinking axial neighborhoods and the actual center geodesic in the first pose are left untouched. The adjustments fixing the material area form apply after choosing the amplitudes and are the identity on the assigned disk. This proves all assertions. Equality of the two curvature masses supplies integral conditions only. The curvature distribution over individual material points in the free disk is still uncontrolled.

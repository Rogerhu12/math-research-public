# Exact rational closure from a finite rotation jet, and the cubic polar obstruction to a degree-one denominator

For the [fixed-metric rotation equation](R935-the-global-Cayley-rotation-action-and-the-eighth-degree-reading-of-seventh-work.md) the Cayley coordinate satisfies
\[
 (dw-w\times dw)\times\wedge dX=0 .
\]
Here $d$ differentiates in the material variables. We give a constructive criterion under which a finite compatible jet yields an **exact** closed local isometry. We also decide the simplest rational class for the actual noncircular mixed $3,13$ initial field of the [analytic sixth-order sphere](R935-a-strictly-thick-analytic-mixed-sphere-with-a-complete-isometric-jet-through-degree-six.md).

## A common scalar denominator on the material sphere

Suppose the sphere has a genuine fixed-metric Cayley jet $w_1,\ldots,w_{2d}$ of spatial class $C^1$. This means that substituting $\sum_{n=1}^{2d}t^nw_n$ gives zero coefficients through degree $2d$ in the rotation equation. A spatially $C^2$ Gram jet of the same degree yields such rotations by the oriented frame construction in the action theorem. On each member of an open cover assume there exist $C^1$ real functions $h_1,\ldots,h_d$ satisfying the **pointwise linear vector equations**
\[
 w_n+\sum_{i=1}^d h_i w_{n-i}=0,\qquad d+1\le n\le2d .
\]
Write $D(t)=1+\sum_{i=1}^dh_it^i$ and let $N(t)$ be the terms through degree $d$ in $D(t)\sum_{i=1}^{d}t^i w_i$. Both polynomials have degree at most $d$, and $N/D$ agrees with the given $2d$-jet. Now its full rotation equation after multiplying by $D^2$ is
\[
 (D\,dN-N\,dD-N\times dN)\times\wedge dX=0.
\]
Its left side is a polynomial of degree at most $2d$ in $t$ at every material point. Its constant and all its coefficients through $2d$ vanish by the jet, including their material differentiations, because the coefficient fields agree identically on the patch. The displayed equation holds identically in the load. Different choices of local denominators give the same rational vector on overlaps: the two cross-multiplied numerators have degree at most $2d$ and their difference has zero jet through that degree. A finite cover by smaller relatively compact patches gives a uniform interval around $t=0$ on which all denominators are nonzero. Thus $R=\operatorname{Cayley}(N/D)$ is a global $C^1$ rotation field, analytic in load there. Integrating the closed one-form $RdX$ on the simply connected sphere gives an exact $C^2$ family on **one fixed material metric**. A nonrigid $w_1$ gives a nonrigid initial variation. Local embedding and a strict initial reach margin persist on a sufficiently small interval. These implications do not give a quantitative macroscopic displacement.

Equivalently this condition is necessary and sufficient for the *specified* jet to have an extension of the indicated rational type in the chosen Cayley/load/rigid gauge. On patches with a rank drop one needs a regular solution of the linear equations, not merely pointwise compatibility without continuity. For $d=3$, at points with
\[
 \Delta=\det(w_3,w_2,w_1)\ne0
\]
the degree-four equation uniquely determines the three $h_i$ by replacing one column at a time by $-w_4$. Calling the three determinants $H_i$, the two remaining vector residuals can be computed without division as $\Delta w_n+\sum_{i=1}^3H_iw_{n-i}$ for $n=5,6$. Their vanishing off the rank-drop locus must be joined with local $C^1$ solvability across that locus. On a constant-rank patch either a nonsingular minor or a local smooth pseudoinverse suffices. This criterion requires actual global coefficient fields or validated spatial representations. Finitely many point samples, scalar zero works, or a load curve of metrics do not establish the identities.

A related interpolation version uses exact loads. If a common polynomial numerator and denominator of degree at most $d$ produce isometric rotation fields for $2d+1$ distinct fixed loads, their closure polynomial vanishes identically. A Hermite combination of matching jets and exact loads gives the same conclusion when the total zero multiplicity is at least $2d+1$. In all cases the metric and the reference in the rotation equation are identical at the different loads.

## The degree-one class on the actual mixed sphere

For $d=1$ write $w(t)=t a/(1+t h)$. Substitution gives the necessary and sufficient equations
\[
 K_X a=0,\qquad (a\,dh+a\times da)\times\wedge dX=0 .
\]
The following exclusion allows any constant ambient rotation added to the first field, and imposes no symmetry on $h$. It uses the nonzero threefold pole coefficient and the nonzero horizontal anisotropy of the H120 mixed rays.

In a positive orthonormal tangent frame $(e_1,e_2,n)$ write $a=(u,v,w)$ and, using $K_Xa=0$, put $d_1a=Ae_1+Be_2,\ d_2a=Ce_1-Ae_2$. For the displacement with rotation $a$, its second-fundamental-form variation is
\[
 \dot{\mathrm{II}}=\begin{pmatrix}-B&A\\ A&C\end{pmatrix}
\]
in the convention $\mathrm{II}_{ij}=n\cdot D_i dX_j$. Flipping orientation changes the signs coherently. The first two tangential equations of the degree-two closure give $w h_1=vA-uB$ and $w h_2=uA+vC$; the normal equation gives $u h_1+v h_2+w(C-B)=0$. Multiply the last by $w$ and substitute. The following condition is necessary even at $w=0$:
\[
 \dot{\mathrm{II}}:\big(a_Ta_T^T+(a\cdot n)^2 I_2\big)=0. \tag{1}
\]
Adding an ambient constant to $a$ keeps $da$ and $\dot{\mathrm{II}}$ unchanged. A translation of the displacement has no effect on $a$.

Use Cartesian coordinates $x=(x_1,x_2)$ in the **physical horizontal plane** at the north tip. In these coordinates the reference graph and the corresponding first displacement have expansions
\[
 X=(x,H(x)),\quad H=H(0)-\tfrac{\kappa}{2}|A_0 x|^2+O(|x|^4),\quad
 Y=(U(x),\psi(x)),\quad U=O(|x|^4),\quad
 \psi=\psi_3+O(|x|^5),
\]
\[
 \psi_3=\Re\!\left(\gamma\,[(A_0x)_1+i(A_0x)_2]^3\right),\quad\gamma\ne0.
\]
Here $A_0=\operatorname{diag}(\sqrt{\sigma+q},\sqrt{\sigma-q})$ up to fixed horizontal orthogonal coordinates, $\kappa>0$ absorbs the circular pole normalization, and $q\ne0$. Indeed the circular north regular threefold height has nonzero $r^3$ leading coefficient and its horizontal displacement starts at degree four; its analytic regular radial series advances by even powers. The thirteenth harmonic starts at higher order. The fixed affine reference change uses $A_0$ to return to the circular horizontal coordinate and leaves the vertical component of the dual-affine displacement unchanged. The polar cap in H120 is smooth rotational at its tip with strictly positive quadratic coefficient. These statements use only the pole behavior, not the interpolating meridian or a value of its fifth work.

For the corresponding first rotation $a^0$ without an added rigid motion, the vertical components of $d_iY=a^0\times d_iX$ give **exactly**
\[
 (a^0_1,a^0_2)=(\psi_{x_2},-\psi_{x_1}) .
\]
For example, the second, horizontal component of $d_1Y$ is $a^0_3-a^0_1H_{x_1}$; since $dU=O(|x|^3)$ this gives $a^0_3=O(|x|^3)$. Thus $a_T^0=\pm J\nabla\psi_3+O(|x|^3)$ and $a^0\cdot n=O(|x|^3)$, where $J$ is a quarter turn in the physical tangent plane. The normal variation is $a^0\times n$, whose horizontal part is $O(|x|^2)$ and vertical part $O(|x|^3)$. In the material horizontal coordinates
\[
 \dot{\mathrm{II}}_{ij}=(a^0\times n)\cdot\partial_{ij}X+n\cdot\partial_{ij}Y
     =(\operatorname{Hess}\psi_3)_{ij}+O(|x|^3)
\]
using the up-pointing normal. Here $\partial_{ij}X$ is vertical, $n_{\rm hor}=O(|x|)$ and $\partial^2U=O(|x|^2)$. Passing to an orthonormal tangent frame multiplies the two coordinate columns by $I+O(|x|^2)$, so there is still **no quadratic term** in $\dot{\mathrm{II}}$. Constants of ambient rigid rotation make no change in this tensor.

Consider (1) for $a=a^0+c$, with arbitrary constant $c=(v_0,c_3)$. Write $H_2=-\kappa A_0^TA_0$ and $T(x)=\operatorname{Hess}\psi_3(x)$. The linear term of (1) is
\[
 T(x):(v_0v_0^T+c_3^2 I)=0 \quad \text{for all }x .
\]
The Hessians of a nonzero real harmonic homogeneous cubic in its circular coordinates span the two-dimensional space of symmetric trace-free matrices as the point varies. Hence $A_0(v_0v_0^T+c_3^2 I)A_0^T$ must be scalar. Equivalently $v_0v_0^T+c_3^2 I$ is proportional to $\operatorname{cof}(A_0^TA_0)$. If $c_3=0$, positivity of the latter matrix immediately forces $v_0=0$.

The quadratic term treats $c_3\ne0$. An orthonormal tangent frame has the expansions $E_i=e_i+(H_2x)_i e_3+O(|x|^2)$; the up normal is $n=e_3-(H_2x,0)+O(|x|^2)$. Thus to first order the components of $a_T$ and $a\cdot n$ are $v_0+c_3H_2x$ and $c_3-v_0\cdot H_2x$. Neither $a^0$ nor the expansion of $\dot{\mathrm{II}}$ contributes another quadratic term. Equation (1) therefore gives
\[
 -2c_3\,\operatorname{cof}T(x)(v_0,H_2x)=0\quad\text{for all }x.
\]
Put $y=A_0x$ and $\phi(y)=\Re(\gamma(y_1+iy_2)^3)$. The cofactor transformation for $T=A_0^T(\operatorname{Hess}\phi)A_0$ and $H_2x=-\kappa A_0^Ty$ reduces this identity to
\[
 (A_0^{-T}v_0)\cdot(\operatorname{Hess}\phi)y=0 .
\]
We used $\operatorname{cof}(\operatorname{Hess}\phi)=-\operatorname{Hess}\phi$ in two dimensions. Euler's identity gives $(\operatorname{Hess}\phi)y=2\nabla\phi$, and these gradients span the horizontal plane. Therefore $v_0=0$. The linear identity would then require $c_3^2 A_0A_0^T$ to be scalar. The two horizontal eigenvalues are distinct, so $c_3=0$ as well.

Finally with $c=0$ the degree-five term of (1) is
\[
 \operatorname{Hess}\psi_3(J\nabla\psi_3,J\nabla\psi_3).
\]
The normal-square term only starts at degree seven. Since $A_0 J A_0^T=(\det A_0)J$, the displayed homogeneous polynomial is $(\det A_0)^2\operatorname{Hess}\phi(J\nabla\phi,J\nabla\phi)$ in the $y$ coordinates. A rotation of $y$ makes $\phi$ a positive multiple of $\Re(y_1+iy_2)^3$. At $(y_1,0)$ with $y_1\ne0$ its gradient is horizontal along the first coordinate and its second-coordinate Hessian entry is a nonzero multiple of $-y_1$. The polynomial is nonzero. This contradicts (1) and excludes the degree-one rational class for this actual first field in every rigid first-order gauge.

The obstruction does not exclude the higher-degree common-denominator constructions. The pointwise degree-three recurrence is a genuinely stronger positive target for the known six-jet, but it is not established by existence of that jet. A load reparametrization, higher free kernel fields or higher rigid rotations may change its rational type and must be fixed or varied explicitly when testing it.

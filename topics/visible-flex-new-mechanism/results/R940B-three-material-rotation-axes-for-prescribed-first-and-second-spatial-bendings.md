# Three temporal rotation axes realizing a prescribed spatial first and second bending

This is an explicit positive extension of the [two-axis construction](R940B-finite-temporal-Fourier-coframes-and-their-material-rotation-axes.md). A genuine infinitesimal isometry and a compatible physical acceleration on a compact immersed surface can, after a common time scaling and a spatially constant rigid time motion, be matched pointwise by three globally regular material rotation axes. Their rotation product preserves all three tangent Gram entries at every time. Integrating these tangent planes into one physical position still requires the four higher closure equations below. The result does not construct a nonrigid exact closed family.

## Inverting the first two angular coefficients

Write $Q_a(t)$ for rotation through $t$ about a unit vector $a$. For $R_t=Q_a(t)Q_b(t)Q_c(t)$,
$$
 [w]_\times=\dot R_0,\quad [v]_\times=\ddot R_0-[w]_\times^2,\quad
 w=a+b+c,\qquad v=a\times b+a\times c+b\times c.
$$
Let $x=a\cdot b$, $y=b\cdot c$, $z=c\cdot a$, and $T=w\cdot v$. Expansion gives
$$
 S=(|w|^2-3)/2=x+y+z,\quad
 P=(|v|^2-3-2S+S^2)/4=xy-z,\quad
 T=\det(a,b,c).
$$
Indeed the mixed cross terms in $|v|^2$ are twice $(y-xz)+(xy-z)+(x-zy)$. Also $T^2=1+2xyz-x^2-y^2-z^2$. Substitution gives
$$
 z=\frac{T^2-1+S^2-2P}{2(P+S+1)},\qquad
 x+y=S-z,\qquad xy=P+z,
 \qquad P+S+1=(1+x)(1+y).
$$
On a branch with $P+S+1\ne0$ and distinct real roots choose the order of $x,y$ once. If $|x|<1$, a canonical triple with these invariants is
$$
 a_*=e_1,\qquad b_*=(x,\sqrt{1-x^2},0),\qquad
 c_*=\left(z,\frac{y-xz}{\sqrt{1-x^2}},\frac{T}{\sqrt{1-x^2}}\right).
$$
The determinant identity gives $|c_*|=1$. Compute $w_*,v_*$ from this triple. Their lengths and dot product agree with those of the desired pair $w,v$. If $w\times v\ne0$, form a positively oriented orthonormal frame from $w$, the component of $v$ perpendicular to $w$, and their unit cross product. The same construction on $w_*,v_*$ gives a unique proper rotation taking both canonical vectors to the requested pair. Apply it to all three canonical axes. All these operations are smooth wherever the denominators and discriminant obey the stated strict inequalities. The possible order exchange of $x,y$ is a discrete branch choice, independent of the orientation of material coordinates.

For a single explicit open set take $a_0=e_1$, $b_0=e_2$, $c_0=(0,3/5,4/5)$. Then
$$
 x_0=0,\quad y_0=3/5,\quad z_0=0,\quad T_0=4/5,\qquad
 w_0=(1,8/5,4/5),\quad v_0=(4/5,-4/5,8/5).
$$
All strict conditions hold; choose the smaller root for $x$. This gives a smooth right inverse on a common ordinary open neighborhood of $(w_0,v_0)$ in the six-dimensional space of ordered Cartesian vector pairs.

## Uniform global choice and actual closure

Suppose $dV=w_J\times dX$ and
$$
 dW=\big([w_J]_\times^2+[v_J]_\times\big)dX
$$
are the first two spatial derivatives of a formal physical bending at $X$. All fields are assumed sufficiently regular for these forms and for their claimed material derivatives. In particular continuous $w_J,v_J$ suffice for the uniform pointwise three-axis construction; $C^1$ fields give $C^1$ axes. This hypothesis on $W$ is substantive. The angular least-squares fit of an incompatible numerical $W$ need not satisfy the two displayed equations.

Scale the real bending time by $\alpha>0$ and apply a common ambient rotation with initial angular velocity $w_0$ and angular acceleration $v_0$. For example take the exponential of $t[w_0]_\times+t^2[v_0]_\times/2$ near zero. The new angular data are
$$
 w'=w_0+\alpha w_J,\qquad
 v'=v_0+\alpha w_0\times w_J+\alpha^2 v_J.
$$
The common rigid motion is used only to change these initial jets. The subsequent three-axis trajectory has its own fixed time law. Compactness makes both right-hand sides uniformly close to $(w_0,v_0)$ for sufficiently small positive $\alpha$. The smooth single branch of the first section therefore defines global spatial axes with precisely these velocities and accelerations. In particular both first closure equations and the actual known position derivatives, up to constant translations, are retained. A nonrigid $V$ remains nonrigid after this nonzero scaling and addition of a rigid velocity. This open six-dimensional inverse has no two-axis constraint of the form $w'\cdot v'=0$.

To specify the remaining equations let $u=\tan(t/2)$ and $P_a(u)=I+2u[a]_\times+u^2(2aa^\top-I)$. Multiply in the indicated order
$$
 P_a(u)P_b(u)P_c(u)=\sum_{j=0}^6 M_j u^j,\qquad R_t=(1+u^2)^{-3}\sum_j M_j u^j .
$$
Set $b_j=\binom{3}{j/2}$ for even $j$, and zero otherwise. The four unsolved equations are
$$
 d\big((M_j-b_jI)dX\big)=0,\qquad j=3,4,5,6.
$$
The equations for $j=1,2$ already follow from $M_1=2[w']_\times$, $M_2=3I+2([w']_\times^2+[v']_\times)$ and the known exact first and second position derivatives. On a sphere all closed vector one-forms have single-valued primitives. On other compact surfaces the periods of each remaining form must vanish independently. In either case, if primitives $B_j$ of $(M_j-b_jI)dX$ exist, with $B_1=2V'$ and $B_2=2W'$ up to translations, then
$$
 Y_t=X+\sum_{j=1}^6\cos^{6-j}(t/2)\sin^j(t/2)\,B_j
$$
has exactly the desired coframe. A numerical projection uses actual globally defined $B_j$ in the spatial dictionary. Its position is differentiable by construction; the residual between $dB_j$ and the desired differential remains to be controlled. The endpoint at $t=\pi$ is $X+B_6$, so a genuine accepted spatial endpoint can enter the joint solve together with the other, completely material-dependent position fields. Continuous embedding, reach and both rigid-removed amplitudes remain separate requirements.


## Matching any finite number of true rotation jets with increasing temporal degree

For each fixed positive integer $k$, at most $4k$ global unit-axis elementary rotations suffice, locally about the constant rotation path, to prescribe an arbitrary rotation jet through order $k$. This is a local assertion about time jets; it imposes no solution of the remaining global material closure equations.

For a fixed unit vector $e$, use the word
$$
 B_e(\theta)=Q_{a_0}(\theta)\cdots Q_{a_{k-1}}(\theta)Q_{-e}(\theta)^k.
$$
Its value is identically the identity when all $a_j=e$. Parametrize each variable axis by $a_j=(e+d_j)/\sqrt{1+|d_j|^2}$ with $d_j\perp e$. At the base point, a first variation of $a_j$ produces the left angular variation
$$
 Q_e(j\theta)\big(\sin\theta\, d_j+(1-\cos\theta)e\times d_j\big).
$$
This follows by differentiating its Rodrigues factor and multiplying the product by its inverse. Identify $e^\perp$ with an oriented complex line, so that $e\times d=i d$. The coefficient is $-i(e^{i(j+1)\theta}-e^{ij\theta})d_j$. Its $\ell$-th time derivative at zero is $-i\,i^\ell((j+1)^\ell-j^\ell)d_j$. For $\ell=1,\ldots,k$ the real finite differences are polynomials in $j$ of degrees $0,\ldots,k-1$ with respective leading coefficients $1,\ldots,k$. Evaluation at $j=0,\ldots,k-1$ is therefore an invertible Vandermonde change of basis. The $k$ freely varying axes cover every ordered set of the first $k$ infinitesimal rotation derivatives in $e^\perp$.

Now multiply two words, one for $e=e_z$ and one for $e=e_x$. Coordinates on the rotation-jet group at the identity are the first $k$ axial Taylor derivatives of the matrix logarithm. The preceding first variation is unchanged in these coordinates, since the base path is the identity for every time. For an arbitrary list of $k$ real three-vectors, put its horizontal components on the first plane and its remaining vertical components on the second. Invert the two fixed complex Vandermonde matrices. This specifies a real linear subspace of dimension $3k$ in the axis parameters on which the full jet map has identity differential in the indicated coordinates. The real analytic inverse function theorem on that subspace gives a single real analytic section in a neighborhood of the zero rotation jet. Every factor is globally defined in the material when this section is evaluated on a global jet field contained in that neighborhood. There are $2k$ elementary rotation factors per word, including the $k$ fixed ones.

For a global $k$-jet of actual positions satisfying the prescribed Gram equation through order $k$, orient an initial tangent frame locally and form the relative frame by adjoining the transported unit cross product. Over the truncated Taylor algebra a positive unit normal exists because the zeroth order immersion is regular. The Gram identities through order $k$ give an orthogonal proper relative frame through that same order. It is independent of the choice of material tangent basis and so defines a global rotation jet. For an approximate input its symmetric Gram error must instead be measured; a best orthogonal frame does not remove that physical defect. Replacing time by $\alpha\theta$ multiplies the $\ell$-th logarithmic derivative by $\alpha^\ell$. Compactness gives a common $\alpha>0$ putting the entire material field in the section's neighborhood. Applying the section therefore matches every one of the $k$ supplied physical differential coefficients exactly when they were compatible. The unprescribed coefficients of the resulting finite Fourier coframe must still be closed and, in positive genus, have zero periods. The degree bound increases with $k$; an unchanged degree-two trajectory cannot be used for this construction at all orders.

## A real physical numerator at a conjugate pair of material-dependent poles

The following choice in the full Cartesian position allows a genuinely non-polynomial time dependence even at a single additional conjugate pair. Let $u=\tan(\theta/2)$ and $a(p)=(3+n_z(p))/8$ on the material unit sphere. In particular $1/4\le a\le1/2$. Set $d=1+a\sin^2(\theta/2)$. The positive real-time denominator becomes
$$
 d=\frac{1+(1+a)u^2}{1+u^2},
 \qquad \zeta_\pm(p)=\pm i/\sqrt{1+a(p)}.
$$
Suppose that the rest of the physical position is a real trigonometric polynomial in $\theta$, hence is regular at these two values of $u$. At a regular value of $a$ a nonzero residue $C(p)/(u-\zeta(p))$ contributes $C\,d\zeta/(u-\zeta)^2$ to the material differential. Exact time-independent Gram forces $C\cdot C=0$ by the coefficient of $(u-\zeta)^{-4}$, with the complex bilinear dot product. A scalar real-vector field times just one real time numerator (and therefore a complex scalar times a real vector as its residue) must vanish there. Continuity extends this across the two material poles when the only material critical points are those of $n_z$. A single such numerator cannot provide nonzero pole freedom for an exact trajectory.

Use instead two independent real Cartesian fields in the actual position:
$$
 F_\theta=Y^{(3)}_\theta+
 \frac{\sin^4(\theta/2)}{d}\Big(\sin\theta\, Z(p)
       +(1-\cos\theta)\sqrt{1+a(p)}\,W(p)\Big).
$$
Here $Y^{(3)}$ is a real position with independently released third-harmonic spatial fields as well as the lower harmonics. At $\zeta_\pm$ the residues are nonzero scalar multiples of $W\mp iZ$, since $\sin\theta/(1-\cos\theta)=1/u$. The highest pole condition can now hold nontrivially, namely $W\cdot Z=0$ and $|W|=|Z|$. In particular $Z=f e_x$, $W=f e_y$ satisfies it for any real material scalar $f$, nonzero wherever $f\ne0$. On a material tangent $l$ to a regular level of $a$, the next required self-pairing is $d_l C\cdot d_l C=0$. Combined with $C\cdot d_l C=0$, this places $d_l C$ on the same complex null line when $C\ne0$; an isotropic plane for the complex dot product in dimension three has dimension at most one. The displayed fixed-direction seed satisfies this tangential leading condition too. Lower pole coefficients and the real Gram residual remain independent equations. Neither cancellation establishes an exact physical family.

Both added real fields vanish in the initial position and through the second time derivative there. At $u=\infty$ the actual position is finite and its value and material derivatives are freely affected at $\theta=\pi$ by the released Fourier and even numerator fields. At $u=\pm i$, where $\cos\theta$ and $\sin\theta$ themselves have poles, the physical degree-three Fourier part has two independent real highest-harmonic coefficients. The added fraction has order at most two there. Thus the real inputs can vary both components of the leading third-harmonic coefficient, which must still satisfy the complex Gram equations of the full trajectory. No finite-degree convergence assertion is inferred from counting these coefficients.

For a fixed material site, $d^2T$ is a trigonometric polynomial of degree at most five for the actual tangent matrix $T$, and $d^3F_{ij}$ has degree at most six. Write $U=d^2 T$ with tangent rows, $G=UU^\top$, $N=U_1\times U_2$, and $B_{ij}=N\cdot(d^3F_{ij})$. At a regular site $\det G=|N|^2>0$. The two-sided principal-curvature bound $|\kappa_i|\le1/\tau$ is equivalent to
$$
  (\det G)^2G-\tau^2 d^2 B\,\operatorname{adj}(G)\,B\succeq0 .
$$
This is obtained by squaring the whitened real symmetric shape operator $d\,G^{-1/2}B G^{-1/2}/|N|$. The matrix numerator has degree at most fifty. For the true ordered pair $(i,j)$ of distinct material labels put $d_{ij}=d_i d_j$ and $C=d_{ij}(F_j-F_i)$. Both signs of the rolling-ball inequality for source $i$ are equivalent to
$$
 |C|^4 |N_i|^2-4\tau^2 d_{ij}^2 (C\cdot N_i)^2\ge0 .
$$
Distinct image positions and the reverse ordered pair require separate checks. The displayed scalar numerator has degree at most forty. These degrees concern the complete time circle at fixed material labels. In the implementation one position and its six spatial data supply the Gram, regularity, shape and contact polynomials. Fourier interpolation with a second-derivative remainder gives time-cell estimates on those labels. Without outward error control and a proof for all material points, the numerical values remain floating estimates on the stated material sites.

## 5. Measuring and changing the integrable part of the full coframe

Let $R(p,\theta)$ be one product from section 3 with at most $N=4k$ equal-angle factors. Its spatial variation may be arbitrary in the admitted range. Write $T_0=dX$ and whiten by the tensor of the same frozen middle. Each Cartesian component of $R T_0$ is a real trigonometric polynomial of degree at most $N$ in $\theta$. A spatially varying exact orthogonal matrix gives pointwise correct Gram for this prescribed coframe. To use it in a position one must account for its exterior derivative and all spatial periods.

Here is a direct finite position projection with exact temporal integration at the selected spatial labels. Denote the half-angle parameter by $x=\tan(\theta/2)$. Choose a retained order $0\le j_0\le k$. For $1\le j\le j_0$ take $\psi_j=(\tfrac12\sin\theta)^j$ since $\tfrac12\sin\theta=x/(1+x^2)$. Its Taylor coefficient matrix through order $j_0$ is triangular with diagonal one. Multiply the row of functions by this matrix's inverse, yielding $f_j$ with $[x^i]f_j=\delta_{ij}$ for $1\le i,j\le j_0$. These functions vanish at both $0$ and $\pi$. Let $u_\lambda$ range through $\cos(m\theta)-1,\sin(m\theta)$ for $1\le m\le N$ and set
$$
d_\lambda=u_\lambda-\sum_{j=1}^{j_0} f_j[x^j]u_\lambda,\qquad
\chi=\sin^{2(\lfloor j_0/2\rfloor+1)}(\theta/2).
$$
Write $S(p)$ for a row of genuine smooth spatial scalars, whose product with a coefficient matrix lies in physical $\mathbb R^3$. Given true spatial position coefficients $Z_j$, the trial is
$$
Y=X+\sum_{j=1}^{j_0}\alpha^j f_jZ_j
       +\sum_\lambda d_\lambda S C_\lambda
       +\chi\left(E-X-\sum_\lambda u_\lambda(\pi)S C_\lambda\right).
$$
The last summand is optional. Including it locks the full prescribed endpoint $E$ and its spatial derivatives. Omitting it releases that endpoint. At order zero the sum of prescribed Taylor coefficients is empty. At every retained positive order the actual position coefficient in $x$ equals $\alpha^j Z_j$ on the complete material surface. Every position is a trigonometric polynomial of degree at most $N$ with exactly $Y(p,0)=X(p)$.

Use positive spatial weights and the same whitening at the chosen labels on both physical legs. Minimize the actual squared Frobenius norm of $dY-RdX$ integrated over the time circle. The integrand has degree at most $2N$, so the equal sum at $2N+1$ angles divided by $2N+1$ gives its exact angular average in exact arithmetic. Stack the weighted derivatives of $S$ in a spatial matrix $A$, place the time coefficients $d_\lambda$ (with the optional end correction) in a matrix $B$, and let $U$ contain the weighted target minus the fixed terms. The least-squares model for each Cartesian component is $ACB^T$. Its fitted value is the orthogonal projection $AA^\dagger U(BB^\dagger)$ when $BB^\dagger$ denotes the projection on the columns of $B$. Indeed the coefficient choice $A^\dagger U(B^\dagger)^T$ gives exactly that fitted value and the remainder is orthogonal to all $A\delta C B^T$. Thus coinciding interpolation functions or constants in the spatial dictionary do not prevent the constrained projection. The numerical calculation reports both observed ranks and minimizes in their resolved spaces. The energy so minimized is a true finite spatial coframe error attained by an actual position. Time integration of this scalar quadratic objective does not certify the time supremum of the Gram tensor or anything between the spatial labels.

The material rotation axes can now change on the same spatial dictionary. For one factor $Q_a$, write $J=(1-\cos\theta)$ and choose $\delta a\perp a$. If $v$ is a tangent row after all factors to the right and $r$ is its residual covector transported through all factors to the left, then
$$
r\cdot(\delta Q_a)v=\delta a\cdot
 \left[\sin\theta\,(v\times r)+J\big((a\cdot v)r+(a\cdot r)v\big)\right].
$$
This follows immediately from Rodrigues' formula. Summing both tangent rows, then contracting with the smooth material scalar fields, yields the spatial gradient for each axis. The derivative of the fitted Cartesian coefficients drops out by the above normal equations, at constant numerical rank when using a truncated numerical inverse. The material update $a\mapsto(a+\delta a)/\sqrt{1+|\delta a|^2}$ is globally regular for real $\delta a\perp a$. After a finite step the complete temporal position fit and its physical measurements change and are recomputed. At the geometric level, a small coframe residual in this finite norm imposes neither an upper bound on the whole spatial curl nor a bound on its true supremum. The independent unconstrained Cartesian step uses the actual first and second spatial derivatives for its Gram, normal curvature and both ordered rolling balls.

Polynomial-loop density for a single semisimple compact group is classical [Pressley and Segal, *Loop Groups*, Proposition 3.5.3](https://users.dm.unipi.it/maffei/didattica/male/lacci/libro/Cap3e4.pdf). The conditional finite computation here only uses a specified global field of actual material rotation axes, integration onto a shared set of spatial gradients, and changes of both sets of variables. No density statement for one loop supplies spatial compatibility for a materially parametrized family.

### A positive image witness after the first physical coefficient is released

On the actual projective middle, set $P=(1-z^2)(b+(1-b)z^2)$, $\rho=c\sqrt{P}/(1-\alpha_0z)$, $Z=(z-\alpha_0)/(1-\alpha_0z)$ with $c^2=1-\alpha_0^2$, and let $L=\operatorname{diag}(l_x,l_y,l_z)>0$ be the saved spatial scaling. The static spherical position is $L(\rho\cos p,\rho\sin p,Z)$. For a new actual first angular velocity $W$, the derivative of the centered complex third volume moment of $\ell=(L^{-1}X)_1+i(L^{-1}X)_2$ equals
$$
 \int_{-1}^1\int_0^{2\pi}\rho^3 e^{3ip}
 \big(l_y l_z\rho Z'\cos p,\ l_xl_z\rho Z'\sin p,\ -l_xl_y\rho\rho'\big)
 \cdot W(z,p)\,dp\,dz .
$$
In fact the bracket is $X_p\times X_z$, the outward area covector. The correction for the variation of the centroid is zero since the static centered $\ell^2$ moment vanishes by its second angular frequency. As in the [projective meridian calculation](R935-a-non-even-projective-meridian-with-the-same-jacobi-calibration.md), this component annihilates the tangent to the rigid orbit of the initial centered third tensor, by the zero angular averages of its rigid variations. The tensor orbit is a compact smooth orbit of $O(3)$. A nonzero derivative in this component excludes every sufficiently small nonzero physical angle from that orbit. Those nearby images are embedded because the middle is a compact smooth embedding and the positions vary in $C^1$. Thus some two images of the full path are incongruent, and at least one is incongruent to its actual initial image. A common physical clock flat through order two at the middle still traverses these small, nonzero angles.

In the released, unlocked trial $Y=X+\sum u_\lambda SC_\lambda$, the true angular first coefficient is $\sum_{m=1}^N m S C_{\sin m}$ and the physical endpoint at $\pi$ is $X-2\sum_{m\ {\rm odd}} S C_{\cos m}$. The endpoint correction, when present at retained order zero, has zero first derivative at the middle. Consequently each actual first coefficient and both legs of the unlocked endpoint can be evaluated from the archived binary coefficients using integer multiplicities. Exact angular integration in the moment formula retains only frequencies two and four in the first two spatial velocity components, and frequency three in the last. For the area rows one can use $Z'=c^2/(1-\alpha_0 z)^2$ and
$$
 \rho\rho'=\frac{c^2P'}{2(1-\alpha_0z)^2}
              +\frac{\alpha_0 c^2P}{(1-\alpha_0z)^3},
$$
including the two material poles. Bounding the remaining scalar integrals by rational latitude intervals gives either a separated actual moment or an unresolved value. Its nonzero conclusion is independent of both the required large marked displacement and the normal radius. The whole spatial diameter and both handed material alignments of the moved initial endpoint must be evaluated on its own physical field.


### Changing the material exterior derivative by an actual finite rotation

Write $A_i=R\,\partial_iX$ and $C=\partial_1A_2-\partial_2A_1$ in oriented local material coordinates. For a left angular variation $\delta A_i=\omega\times A_i$,
$$
\delta C=\omega\times C+(\partial_1\omega)\times A_2-(\partial_2\omega)\times A_1 .
$$
This follows by differentiating the two products. It uses the original first two spatial derivatives when $R$ is formed from the polar coframe of a physical $C^2$ position. The two mixed derivatives of $X$ cancel. The density $\det(L)C$ is the exterior derivative on the unit material area frame when $L$ is an oriented whitening of the two coordinate tangent rows.

A finite correction supplies all three physical components at each of the independent clocks $\sin\theta$ and $1-\cos\theta$. For a constant unit $e$ and a smooth real material field $d\perp e$, write
$$
W_e(d)=Q_{(e+d)/\sqrt{1+|d|^2}}(\theta)Q_{-e}(\theta).
$$
At $d=0$ this is the identity for every real $\theta$. Its left infinitesimal angular vector in the direction $d$ is
$\sin\theta\,d+(1-\cos\theta)e\times d$.
Indeed differentiation of the unit quaternion product at $d=0$ gives imaginary part
$\sin(\theta/2)\cos(\theta/2)d+\sin^2(\theta/2)e\times d$,
with zero scalar part. Doubling gives the angular vector.

For $U,V\perp e$ take $d_+=(U-e\times V)/2$, $d_-=(U+e\times V)/2$. The product $W_e(\epsilon d_+)W_{-e}(\epsilon d_-)$ has left angular derivative $\sin\theta\,U+(1-\cos\theta)V$. For arbitrary ambient fields $U,V$, split each into its horizontal part in $e_z^\perp$ and its vertical part in $e_x^\perp$. The product of these two four-factor corrections thus realizes the same derivative with eight globally regular unit axes. For any real step the product is an exact rotation and has temporal degree at most eight. All axes are the indicated single smooth functions of the original material fields, and their denominators have lower bound one.

Expand $U,V$ in genuine global material scalars, include their actual derivatives in the displayed formula for $\delta C$, and form the two-row finite dimensional least-squares problem on the same material set. When $R$ has degree $N$, the linearized curl has degree at most $N+1$; the true updated curl has degree at most $N+8$. At the selected spatial labels its full-time squared norm has exact equally spaced mean on respectively $2(N+1)+1$ or $2(N+8)+1$ angles in exact arithmetic. These are averages of the material exterior derivative. In a finite update they are accompanied by the constrained position fit, full spatial Gram, physical principal curvatures, ordered contact checks and marked endpoints. A change lowering the prescribed coframe curl can still worsen a physical measurement and need not be selected. Numerical singular values and temporal transforms remain finite-precision quantities.

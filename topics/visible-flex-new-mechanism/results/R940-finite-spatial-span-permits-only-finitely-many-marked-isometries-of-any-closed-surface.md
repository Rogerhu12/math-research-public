# Finite spatial span permits only finitely many marked isometries of any closed surface

**Proved.** Let $M$ be a connected compact surface without boundary and $V$ any finite-dimensional real vector subspace of $C^2(M,\mathbb R^3)$. For a fixed positive metric $g$ the set
$$
          \{F\in V:\ dF^T dF=g\}
$$
has only finitely many classes modulo direct Euclidean rigid motions, with material labels fixed. No genus, embeddedness, convexity, smooth time parameter or analyticity of the spatial basis is assumed. The same holds for an affine space by taking its linear span.

In particular any continuous exact flex with positive marked change has **infinite-dimensional linear span of its positions**, even allowing arbitrary time-dependent translations and rotations before testing the span. This applies to any finite sum of separated space and time functions, including trigonometric polynomials and rational functions with any fixed finite list of poles and multiplicities. The conclusion concerns the exact family. An approximation with growing spatial or temporal span is not excluded.

## Fixing the frame and passing to complex coefficients

Assume an immersion $X$ exists and take it for reference. Enlarge the space by all constant translations and all constant linear transformations of its members, keeping finite dimension. Normalize each map at one point $p$ to have $F(p)=X(p)$ and $dF_p=dX_p$. This is possible and unique in a direct rigid-motion class. We prove in fact that the **complex** solution set in the complexified enlarged space with these gauge conditions is finite. All dot and cross products used in the equations are complex bilinear extensions. Norms for estimates and compactness are ordinary positive Hermitian norms.

In a basis, the constraints are finitely many polynomial equations. Indeed the linear space of all polynomials of degree at most two in the finitely many coefficients is finite-dimensional, so take a basis of the span of the constraints at all points.

If the complex solution set is infinite there is a sequence of solutions with unbounded coefficient norm. Here is a field argument for this assertion. Start with a sequence on which some fixed coordinate takes distinct values. Over the countable field generated over the rationals by the coefficients of the finite equations, extract a diagonal subsequence on which each polynomial over that field eventually always vanishes or eventually never vanishes. The ideal of eventual vanishing is prime and contains the defining equations. The distinguished coordinate is transcendental in the fraction field of this quotient. Extend it to a transcendence basis by adding a subset of the remaining coordinate generators. Send the first one to an arbitrarily large transcendental complex number over the coefficient field, and the other basis elements successively to algebraically independent complex numbers, possible by countability at each stage. Extend the embedding to the finite algebraic extension using algebraic closedness of the complex numbers. The coordinate images solve all the equations. This gives the desired escaping sequence $F_j$.

## The rotational equations

Work on the connected oriented double cover if $M$ is nonorientable, lifting the equations and all maps. In an oriented orthonormal material frame $e_1,e_2$ define $R_j$ by sending
$$
              X_1,\ X_2,\ X_1\times X_2
       \quad\text{to}\quad
              (F_j)_1,\ (F_j)_2,\ (F_j)_1\times(F_j)_2
$$
where subscripts denote differentials on the frame. This gives a globally defined $C^1$ map into $\mathrm{SO}(3,\mathbb C)$ with $dF_j=R_j\,dX$. Let $\Omega_j$ be the complex vector-valued one-form defined by
$$
        dR_j=R_j[\Omega_j]_\times,\qquad [v]_\times w=v\times w .
$$
All $R_j$ range in a fixed finite-dimensional space of $C^1$ fields, since they are polynomial in the coefficients of $F_j$ with fixed field coefficients. All $\Omega_j$ range in a fixed finite-dimensional space of continuous forms, by $R_j^{-1}=R_j^T$.

Taking the exterior derivative of $dF_j$ gives
$$
             \Omega_j(e_1)\times X_2-\Omega_j(e_2)\times X_1=0 .
$$
Thus $\Omega_j$ is tangent to $X$ with trace zero as an endomorphism under $dX$. Moreover
$$
        d\Omega_j(e_1,e_2)=-\Omega_j(e_1)\times\Omega_j(e_2)
$$
is normal to $X$ by the product rule applied to $R_j^T dR_j$, distributionally for $C^1$ rotations. This tangentially projected curl equation is linear.

Take a sequence with coefficient norms tending to infinity and put $L_j=\|R_j\|_\infty$, $B_j=\|\Omega_j\|_\infty$. Both tend to infinity. Indeed bounded $L_j$ would bound $dF_j$ and then $F_j$ by the point gauge, contrary to finite-dimensional norm equivalence. Bounded $B_j$ would bound $R_j$ by integrating its linear system from $R_j(p)=I$ along paths of uniformly bounded length. Pass to a subsequence with
$$
 R_j/L_j\longrightarrow R_* \text{ in } C^1,\qquad
 \Omega_j/B_j\longrightarrow \Omega \text{ uniformly},\qquad
 F_j/L_j\longrightarrow F_* \text{ in } C^2.
$$
Here the last compactness follows from the same derivative and point bounds in finite dimension. We have $\|R_*\|_\infty=\|\Omega\|_\infty=1$ and
$$
 R_* R_*^T=R_*^T R_*=0,\qquad R_*[\Omega]_\times=0,\qquad
                                  dF_*=R_*\,dX .                        \tag{1}
$$
The middle identity follows by dividing the differential equation by $L_j B_j$. In particular $F_*$ cannot be constant. A nonzero row of $R_*$ is null and cannot annihilate the whole real tangent plane, whose orthogonal line is non-null.

## The limit rotation form is null even where the limit matrix vanishes

The form $\Omega$ still has tangent values, zero trace and vanishing tangential curl. At any point with $R_*\ne0$, every nonzero row $w^T$ of $R_*$ has $w\cdot w=0$. By (1), $w\times\Omega(v)=0$ for every material vector $v$. Thus the values of $\Omega$ lie on a single null line there.

This last conclusion, allowing also the zero form, holds **everywhere**. Indeed on the closure of any small open coordinate disk, renormalize $R_j$ by its supremum on that disk and pass to a further subsequence. The restrictions still lie in a fixed finite-dimensional space, so convergence holds in $C^1$ on the closed disk. The normalizing supremum need not diverge. If it stays bounded on a subsequence, the derivatives of $R_j$ there are bounded and hence so are the $\Omega_j$, giving $\Omega=0$ there. If it diverges, the first two identities of (1) hold for the new matrix limit and the **same** $\Omega$. The new limit is nonzero on some open part of the disk, giving the conclusion there. This proves it on a dense set, hence everywhere by the closed equations $\Omega(v)\cdot\Omega(w)=0$ for all $v,w$ in a complexified tangent plane of dimension two.

## A holomorphic quadratic differential

The continuous tensor $T(v,w)=dX(v)\cdot\Omega(w)$ is symmetric. In fact at a nonzero point $\Omega=(X_1\pm i X_2)\eta$, and trace zero implies $\eta(e_2)=\pm i\eta(e_1)$ with the corresponding sign. Hence in oriented conformal coordinates $z$ the tensor has pure type $(2,0)$ or $(0,2)$ at every nonzero point. Its two components $T_{zz}$ and $T_{\bar z\bar z}$ are respectively holomorphic and antiholomorphic. We include the low-regularity details below.

For the calculation take a conformal chart of class $C^1\cap W^{2,2}_{\rm loc}$ for the $C^1$ metric. Then $X$ in the new coordinates is also of this class. Write $\Omega_z,\Omega_{\bar z}$ for evaluations on coordinate vectors. Vanishing tangential curl gives
$$
 \partial_{\bar z}(X_z\cdot\Omega_z)
 = X_{z\bar z}\cdot\Omega_z + \partial_z(X_z\cdot\Omega_{\bar z})
                          -X_{zz}\cdot\Omega_{\bar z}=0.                \tag{2}
$$
This identity can be obtained by first using $\Omega_j/B_j$ and then passing to the uniform limit. For those forms the exterior derivative is continuous and normal, also in the new chart by pulling back $R_j^T dR_j$. Products with $X_z$ obey the weak product rule by approximation in $W^{1,2}$ and uniformly. In (2), the first term vanishes because $X_{z\bar z}$ is normal, the middle by the type of $T$, and the last because $X_{zz}$ has tangential part proportional to $X_z$ by conformality. These claims follow by differentiating $X_z\cdot X_z=0$ and its conjugate. The same computation interchanging $z,\bar z$ treats the other component. A continuous distributional solution of the Cauchy–Riemann equation is holomorphic, as is seen by local convolution.

Since $\Omega\ne0$ globally in the sense of not being identically zero, one component is nonzero somewhere. It has isolated zeros by the identity theorem and connectedness in the oriented conformal atlas. The other component vanishes on an open set, hence everywhere. If the surviving component is $T_{zz}$, the line of $\Omega$ is spanned by $X_{\bar z}$ wherever it is nonzero. All rows of $R_*$ are then proportional to $X_{\bar z}^T$ by (1). Thus $\partial_{\bar z}F_*=0$ there, and by continuity everywhere. In the other case $\partial_z F_*=0$ everywhere. Each coordinate of $F_*$ is a holomorphic or antiholomorphic scalar function on a compact connected surface, hence constant. This contradicts (1).

## Local coordinates used in (2)

Here are details of the chart input for completeness. Start with a real chart identified with a complex disk, with the metric Euclidean at its center. Write it as $a|d\zeta+\mu\,d\bar\zeta|^2$, $a>0$, $|\mu|<1$. The coefficient for $E\,dx^2+2F\,dx\,dy+G\,dy^2$ is
$$
              \mu=(E-G+2iF)/(E+G+2\sqrt{EG-F^2}).
$$
After shrinking and rescaling to a fixed disk and multiplying $\mu$ by a cutoff equal to one in the middle, its $C^1$ norm is arbitrarily small. Seek $z=\zeta+\mathcal C f$ with $\mathcal C$ convolution by $1/(\pi\zeta)$, so that $z_{\bar\zeta}=\mu z_\zeta$ is equivalent to
$$
                  f=\mu(1+\mathcal S f),\qquad
                  \mathcal S=\partial_\zeta\mathcal C.
$$
On functions supported in the fixed disk, $\mathcal S$ is bounded in $C^{0,\alpha}$ on the disk for $0<\alpha<1$. To recall the estimate, its principal value kernel $-1/(\pi\zeta^2)$ has zero integral on centered annuli. Subtract the central value on a disk of fixed large radius for the supremum bound and integrate $O(r^{\alpha-1})\,dr$. For a difference at distance $d$ subtract the respective central values within radius $3d$, contributing $O(d^\alpha)$. On the common far region use one subtracted value and the kernel difference bound $O(d/r^3)$, giving $O(d\int_{2d}^{\infty}r^{\alpha-2}dr)$. The mismatched inner annuli have comparable radii and contribute $O(d^\alpha)$, and a constant subtracted in only one integral contributes the same by annular cancellation. These estimates give the asserted bound. Contraction therefore gives $f$ with small Hölder norm, so $z$ is a local $C^1$ diffeomorphism close to the identity.

For the extra weak derivative, $\mathcal S$ has $L^2$ norm one on the plane by the quotient of the two complex derivative symbols. Difference quotients of the equation for $f$ are uniformly bounded in $L^2$ by absorbing the term with coefficient $\|\mu\|_\infty<1$ and using the bounded first derivatives and compact support of $\mu$. Thus $f$ and $\mathcal S f$ are locally $W^{1,2}$. The chart and its local inverse are $W^{2,2}_{\rm loc}$ by the first derivative inverse formula and local bi-Lipschitz bounds. This proves exactly the chart regularity used in (2). Oriented conformal chart transitions are holomorphic by the ordinary Cauchy–Riemann equations.

# Two realizations of one metric agree across finite analytic bands unless a whole first interface is asymptotic

**Proved.** Let $X,Y$ be registered $C^2$ immersions with the same first fundamental form. Suppose they agree after one rigid motion on a nonempty open polar piece. Both spatial parametrizations on each subsequent annular piece are real analytic on its connected interior and have one-sided real analytic extensions in common regular material charts where the separating arc is the coordinate line $s=0$ at the points used below. The subdivision is common and finite. If every separating interface contains even one point at which the normal curvature tangent to the interface is nonzero for $X$, the two complete immersions agree after the original rigid motion. The same conclusion applies to comparing any two times of a motion with this fixed metric. The shape of the metric may depend on both coordinates. The sign of its Gauss curvature may change within or between pieces.

This is a nonlinear two-immersion application of the classical analytic rigidity relative to non-asymptotic curves. The earlier R925 interface result compares an intrinsic Killing field with an ambient infinitesimal rigid field on one realized surface. Here the metric need have no Killing field and time differentiability of the pair is unnecessary. Ghomi and Spruck discuss the classical analytic theorem in Notes 3.3–3.4 and prove rigidity in the positively curved $C^{2,1}$ class even with prescribed positions on just a curve segment and their orientation condition. [R925 interface and nonrigid ports](R925-a-noncharacteristic-ambient-interface-and-two-nonrigid-circle-ports.md) · [Ghomi and Spruck, *Rigidity of Nonnegatively Curved Surfaces Relative to a Curve*](https://doi.org/10.1093/imrn/rny167)

## Propagation across one interface

Take the material interface $s=0$, with tangent coordinate $u$. Align the two immersions on the incident open side. Choose for both the unit normal determined by the same coordinate orientation after this alignment. At an interface point write their second form entries as $A=b_{uu}$, $B=b_{su}$, $C=b_{ss}$. By $C^2$ agreement the complete traces $A,B$ agree on the incoming curve. On a short arc around the point where $A\ne0$, the right-hand Gauss equation eliminates $C$ using
$$
 C=(K\det g+B^2)/A.
$$
The two right-hand equations of Codazzi, for either realization, are
$$
 \partial_s A=\partial_u B+\Gamma^k_{su}b_{ku}-\Gamma^k_{uu}b_{sk},
 \qquad
 \partial_s B=\partial_u C+\Gamma^k_{ss}b_{ku}-\Gamma^k_{us}b_{sk}.
$$
All coefficients on the new side are determined by the same metric. After substitution every transverse derivative of $(A,B)$ on the arc is determined recursively by its trace functions, their tangential derivatives, and the metric on the new side. The right-hand Taylor series are convergent in an open neighborhood of the arc point. Hence the second forms coincide there. With the same metric, second form and one actual position and frame on the arc, the Gauss–Weingarten ordinary differential equations on material paths give the same position on an open subset of the new piece. The real analytic identity theorem on that connected piece gives agreement throughout, regardless of any zero or sign change of $K$ farther inside. Iterate through the finite interfaces. Smoothness across a common interface alone does not give the one-sided convergent Taylor series used in this step.

## A closed latitude of fixed length

Suppose the common registration on an interface is $X_u=a(s)e$, $X_s=S(s,u)e+L(s,u)T$, with $(e,T)$ orthonormal and $L>0$. Differentiate $X_s$ in $u$ and $X_u$ in $s$, then take the component along $e$. This gives
$$
 L\langle e_u,T\rangle=S_u-a'.
$$
If the entire latitude is asymptotic, then $e_u$ is tangent to the surface and perpendicular to $e$, hence $e_u=(S_u-a')T/L$. In particular if $a'=0$ there, any extremum of the periodic shear $S$ is a zero of $e_u$. A closed section with positive ordinary space-curve curvature everywhere therefore has at least one noncharacteristic point there. This condition involves the actual curve and does not require normals from a flat or planar comparison. A more direct finite-front test only measures $\det(X_u,X_s,X_{uu})$ at a single chosen angle on each interface. The proof needs that determinant to be nonzero at one angle, with angles allowed to differ on different interfaces.

## Positive, negative and changing curvature without analyticity

There is a separate consequence on any connected **strictly positive** region when the chosen common metric is $C^2$. Suppose both immersions are $C^2$ and already coincide on an open subset. At a limit point of their region of agreement, the position, first and second jets agree by continuity. Take any of three linearly independent constant unit vectors $v$ close to the shared unit normal. Put $z_i=v\cdot X_i$, $\bar z=(z_1+z_2)/2$ and $w=z_1-z_2$. The Gauss formula gives the Darboux equation
$$
 \det_g\nabla^2 z_i=K(1-|\nabla z_i|_g^2).
$$
After a consistent choice of signs in a small neighborhood, both Hessians are definite of the same sign. For $A=(\Delta\bar z)g^{-1}-(\nabla^2\bar z)^{\sharp\sharp}$ the two-dimensional determinant difference yields
$$
 A:\nabla^2w+2K\langle\nabla\bar z,\nabla w\rangle=0,
 \qquad
 \operatorname{div}_g(A\,dw)+3K\langle\nabla\bar z,\nabla w\rangle=0.
$$
Indeed $\operatorname{div}_g A=-\mathrm{Ric}(\nabla\bar z,\cdot)^\sharp=-K\nabla\bar z$ in distributions. Mollifying $\bar z$ in local coordinates gives this commutation formula and passage to the weak equation with continuous $A$. After multiplication by a possible common sign and the smooth positive coordinate density, the principal matrix on a smaller neighborhood is bounded uniformly elliptic, and the first-order coefficient is bounded. Alessandrini's planar unique continuation theorem applies to this weak divergence-form equation. Since $w$ vanishes on an open subset, it vanishes throughout that neighborhood. Using three independent $v$ gives equality of the two maps there. An open and closed argument propagates through the connected strictly positive region. This uses agreement on an *open* initial patch. The earlier constant-curvature disk theorem also obtains starting data from the two second-form entries on a boundary arc. [Alessandrini, Theorem 1.1 and hypotheses (1.1)–(1.4)](https://arxiv.org/pdf/1004.4527) · [Registered round disk open-arc theorem](R938-open-arc-uniqueness-and-two-exact-annular-controls-for-the-whole-nonround-polar-rim.md)

On a strictly negative strip with $A\ne0$, the two Codazzi equations above have principal eigenvalues $(B\pm\sqrt{-K\det g})/A$. On a compact region where these are separated and the classical fields and coefficients are at least $C^1$ for the system, the usual difference-energy proof applies locally to complete noncharacteristic Cauchy data. In particular the principal matrix along one solution has a smooth positive symmetrizer, obtained from its left eigenvectors. The differences of the matrices multiplying the other solution's first derivatives contribute bounded zero-order terms. Periodicity removes the angular boundary term, and Gronwall gives zero difference. At a zero-curvature interface the two eigenvalues coincide, and for positive curvature this hyperbolic argument does not apply. A globally mixed smooth $C^2$ problem requires additional hypotheses.

The finite analytic obstruction is qualitative. It supplies no error floor for a single approximate measurement. When approximations converge to a genuine limit, its applicability requires the stated regularity and front conditions for the limit itself. For a new physical construction one may allow a genuinely changing positive polar disk with the same intrinsic metric, or an everywhere-asymptotic first interface, or a nonanalytic spatial continuation. A varying polar second jet does not by itself prove isometry on the disk or on the remaining sphere.

## The analytic fronts of the stored nonplanar sphere

**Certified on the initial immersion of run 47476173460.** Its two rounded cap bodies are fixed up to world pose. Their nonplanar bridge has thirty one-sided analytic pieces. Directed 100-bit evaluation of the true seven-harmonic material curve gives a point of nonzero circular normal curvature on every one of the thirty-one bounding latitudes, including both cap junctions. On the weakest of these circles the largest tested absolute curvature still exceeded $0.99502487562189$. Each witness uses the actual triple product divided by $|X_u\times X_s||X_u|^2$. The body position and its moving orthogonal frame cancel from the comparison. Seventeen exact angular nodes suffice to recover the first derivative of the finite unit tangent, its centered primitive, and the first radial derivative of that primitive.

Consequently *every* exactly isometric immersion of this fixed registered reference that agrees with a retained cap up to rigid motion and satisfies the stated one-sided analyticity on the same partition agrees with the reference on the whole bridge. If the second cap is also retained up to rigid motion its pose is then fixed by the registered rim and its first derivatives. No angular bandwidth bound on the competing immersion is needed. A separate issue is how well a nearby family can approximate a metric, or what metric another initial surface could carry. For the two particular stored endpoints, the independent area computation already supplies a quantitative obstruction under any reparametrization.

[Official run 47478993893, job 145545178917](https://github.com/Rogerhu12/math-research-public/actions/runs/47478993893/job/145545178917) · [all 527 directed readings](https://github.com/Rogerhu12/math-research-public/actions/runs/47478993893/artifacts/15914984593) · [independent area comparison](../notes/2026-12-05-47477143349-the-two-exact-endpoint-areas-of-the-center-reduced-spheres-exclude-a-common-metric-and-their-enclosed-volumes-differ.md). Trigger `86c56530339451c9b9c08d71887eb1c9be2ea7bd`, source `69395bda9ce3010d33c8d62b044376411feec468`, config SHA-256 `b6005599a9b022d219222a10ec652b7472045bf574b93a48b24a17102d3c2337`. The 35,691-byte summary has SHA-256 `fda1f417ec04aedc9f8d72c7bb6ee7214aa5031494da799f8080aabdd2692fa9` and the 8,513-byte ZIP has SHA-256 `5bfb816afad77a994839d7ab365c680cd1d1b1ecc4db7bf2c54df0a1306bf4a6`.

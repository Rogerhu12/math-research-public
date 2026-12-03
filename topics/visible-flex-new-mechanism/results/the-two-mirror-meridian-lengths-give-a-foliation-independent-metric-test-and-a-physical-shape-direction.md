# Two mirror meridians test a common metric before choosing new latitudes

Let an upper half of a marked three-mirror sphere have meridians $\gamma_0,\gamma_1$ in the two vertical mirror planes. Take one segment between two identified endpoint orbits, such as the complete upper half from waist to pole. Write $L_i$ for the Euclidean arc length **along** the physical meridian. The curves need not minimize intrinsic distance. Assume that the material quarter-turn carries one segment onto the other as an oriented curve, with the same material endpoints transported. This holds for every longitude shift on a chart with $\theta=0,\pi/2$ on the two planes and the same endpoint latitudes. It also holds on a subannulus whose boundary circles are fixed by both competing chart choices. Fixing auxiliary boundary circles is a condition of that subannulus test.

## A necessary bound independent of both clocks

Suppose one positive material metric $g$ satisfies $-\epsilon g\le F_h^*e-g\le\epsilon g$ at times $h=0,\pi/2$, with $\epsilon<1$. Use the *same material curve* at the two times, and call its $g$-length $l$. Length comparison gives $(1-\epsilon)l^2\le L_i^2\le(1+\epsilon)l^2$ for both $i$. Consequently

$$
\epsilon\ \ge\ \frac{|L_0^2-L_1^2|}{L_0^2+L_1^2}.
$$

This argument allows arbitrary $g$, angular or meridional reparametrizations in the stated class, and a nonconstant speed on each axis. For a marked family the lengths must belong to the actual marked curves. Marks can be kept away from both axial segments when the open transport patch permits that choice. The bound says nothing about a change of circle action that no longer carries these curves into one another.

For free meridional labels the bound is sharp for the *longitudinal component on the two curves*. Parametrize each segment by fractional arc length $s\in[0,1]$. Its one-dimensional metric is $L_i^2ds^2$. Taking $g_{\rm axial}=(L_0^2+L_1^2)ds^2/2$ attains the bound. Given regular $C^2$ physical curves in an original coordinate $t$, these new labels $s_i(t)=L_i^{-1}\int_{t_-}^t|\partial_t\gamma_i|$ are $C^2$ and strictly increasing. On the annulus,
$$
s(t,u)=\cos^2u\,s_0(t)+\sin^2u\,s_1(t),\qquad \theta=u
$$
is a single increasing latitude coordinate with the required mirrors. This interpolation solves only the longitudinal comparison. If $L_0=L_1$ and the two physical speeds are the same functions on fixed end collars in $t$, the $s_i$ agree on those collars, by integrating from the appropriate end. A common reparametrization of $s$ by a positive $C^2$ interval diffeomorphism restores $t$ there. One may use the inverse of $s_0$ on the entire interval. The chart is then the identity also near the pole whenever an entire polar collar was protected. If the hypotheses on the speeds fail, the free-label sharpness assertion does not enforce the old collar labels.

## A physical variation for the irreducible length difference

For a regular $C^2$ material meridian let $T$ denote its unit tangent. A $C^2$ change $Y_\tau=Y+\tau V$, supported away from its ends, satisfies
$$
L_i'(0)=\int_{\gamma_i}T\cdot \frac{dV}{d\ell}\,d\ell
       =-\int_{\gamma_i}V\cdot\frac{dT}{d\ell}\,d\ell.
$$
When the curve is fixed by a plane reflection that preserves the embedded surface and reverses its transverse tangent, it is a geodesic. Indeed its tangent acceleration has no component along $T$ by unit speed, and its component in the transverse tangent vanishes by reflection. Writing $dT/d\ell=\kappa_i N$ gives the derivative for the physical radial family $Y_\tau=e^{\tau f}Y$,
$$
L_i'(0)=-\int_{\gamma_i}f(Y\cdot N)\kappa_i\,d\ell .
$$
Here $\kappa_i$ is the signed normal curvature along the meridian with the *same* $N$ as the support $Y\cdot N$. A compactly supported smooth mirror-symmetric $f$ can meet one meridian while its support avoids the other and all protected patches, provided there is a free open subarc there. If $(Y\cdot N)\kappa_i$ is nonzero at an interior point of that arc, choose the support where its sign is fixed. Either sign of the derivative of $\log (L_0/L_1)$ can then be realized. Uniform strict geometric margins permit a sufficiently small such change. This is an available first variation. Integrating it to equality of the two lengths, keeping all geometric margins, and matching the full two-dimensional metric are further requirements.

The actual data needed are the two physical integrals $\int|Y_t|dt$ and, for a proposed shape direction, $\int f (Y\cdot N)\kappa_i |Y_t|dt$. Finite quadrature values estimate the test. To claim a numerical exclusion one must enclose the integrals, then choose the smaller absolute numerator and larger positive denominator allowed by those enclosures. Earlier material-latitude diagnostics establish a complementary obstruction that allows any longitude clock while holding the entire foliation fixed. [Sixteenth complete material calculation](../notes/R938-arclength-nearly-attains-the-fixed-leaf-obstruction-on-the-registered-sphere.md)

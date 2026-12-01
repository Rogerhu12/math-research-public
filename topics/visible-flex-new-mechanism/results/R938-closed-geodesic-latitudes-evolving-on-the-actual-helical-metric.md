# Closed geodesic latitudes evolving on the actual helical metric

On each analytic part of the [fixed helical cylinder](../scripts/r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density.py) write $p=R\phi$ with period $2\pi R$, $R=.105$, and
$$
 g=H^2\,ds^2+(dp+v\,ds)^2,\qquad
 H=1+R\,k(s)\sin(p/R),\qquad v=R(12/5)k(s).
$$
Here $k(s)$ is the genuine material curvature profile, with plateau $1/.212$. In an interior neighborhood of any plateau latitude there are embedded analytic closed annuli of this **same** metric whose central material circle is a prescribed sufficiently small nonplanar unit-speed perturbation of the planar circle. All ordered point-normal balls of radius $.094$ hold on a sufficiently narrow closed subannulus for the sufficiently small perturbations. This includes an analytic family through the circular tube. The construction controls all three first-form entries and uses a single physical position. It requires no artificial seam in $p$.

## A first-order Cauchy problem for a curved cylinder

The curves of constant $s$ in this metric are unit-speed geodesics. Indeed $g_{pp}=1$ and $\partial_p g_{sp}=0$ give $\Gamma_{pp}^i=0$. For any immersed realization on which such a curve has positive space curvature, let $T,N,B$ denote its Frenet tangent, principal normal and binormal, with $B=T\times N$. The unit axial vector $(X_s-vX_p)/H$ is perpendicular to both $T$ and $N$ and hence equals $\varepsilon B$ for a sign constant on each connected positive-curvature region. Conversely set $h=\varepsilon H$ and require
$$
 X_s=vX_p+hB,\qquad T=X_p,\qquad T_p=cN,\quad N_p=-cT+\omega B,\quad B_p=-\omega N .
$$
Write $D_s=\partial_s-v\partial_p$. Since $v$ is independent of $p$, this commutes with $\partial_p$. The required second transport of the frame is
$$
 D_sT=-h\omega N+h_p B,\quad D_sN=h\omega T+q B,\quad
 D_sB=-h_pT-qN,\qquad q=(h_{pp}-h\omega^2)/c .
$$
Commuting $T_p$ and $B_p$ with this system gives exactly
$$
 c_s=v c_p-h\omega_p-2h_p\omega,\qquad
 \omega_s=v\omega_p+\partial_p[(h_{pp}-h\omega^2)/c]+h_p c . \tag{1}
$$
The middle frame equation follows either by preserving cross products or by commuting $N_p$. The right sides of (1) use only first derivatives of $c,\omega$; $h$ and its first three $p$-derivatives are prescribed analytic functions.

Take any analytic regular closed curve of period $2\pi R$, unit speed and positive curvature. Its actual initial Frenet frame, positive curvature and signed torsion are periodic. Apply the first-order Cauchy–Kowalevski theorem to (1) on a lifted circle. Uniqueness patches overlapping angle charts, and compactness gives a positive common interval of $s$. Periodicity is preserved by uniqueness. For each fixed $p$, advance the three frame vectors with the displayed $\partial_s$ equations, expressing $v\partial_p$ by their known Frenet right sides. This is a linear skew-frame ODE, so the frame stays orthonormal and oriented. Its angular Frenet residuals solve the corresponding homogeneous linear system by the zero-curvature identities just verified. They vanish initially, hence throughout the interval. Now integrate $X_s=vT+hB$ from the actual initial position. It is periodic in $p$ and its angular derivative equals $T$, because $\partial_p(vT+hB)=T_s$ with matching initial values. Thus the resulting $X$ has exactly $g_{pp}=1,\ g_{sp}=v,\ g_{ss}=H^2+v^2$, and all its spatial derivatives are derivatives of the same position. This argument applies on any larger interval on which a positive-curvature regular solution of (1) and its frame persist. On a flat segment $H=1,v=0$ it contains the [rectifying-strip construction](R940B-rectifying-an-actual-spatial-latitude-on-the-original-tube.md).

## A nonplanar periodic seed and both normal balls

Use the unit-speed closed curves of the [finite two-rotation construction](R938-closed-nonplanar-transverse-curves-with-exact-material-speed-and-two-finite-rotation-fields.md). Use just the first rotating axis, set its angle to a sufficiently small nonzero constant $\beta$, and scale the circle to radius $R$. The first harmonic in the rotating-axis parameter has the exact circular period primitive; the full curve has analytic angular data. At $\beta=0$ it is the planar circle. For small nonzero $\beta$ the second vertical harmonic and the independent first planar harmonics yield nonplanarity by that construction. Curvature stays positive by uniform $C^2$ continuity. The analytic Cauchy proof permits $\beta$ as a passive analytic parameter near zero, so the complete annuli vary analytically on a common narrower strip.

To check the curvature margin at its central circle use the orthonormal material frame $E=(X_s-vX_p)/H,\ T=X_p$. Choose the sign so $E=B$ and $E\times T=N$. Then $\mathrm{II}(T,T)=c$ and $\mathrm{II}(E,T)=-\omega$. On replacing $p$ by $p+\int v\,ds$ the metric becomes an orthogonal chart with unit transverse coefficient; its Gaussian curvature is $K=-H_{pp}/H$. The standard Gauss equation therefore gives $\mathrm{II}(E,E)=(K+\omega^2)/c$. For the circular seed the principal curvatures are $1/R$ and $k\sin(p/R)/(1+Rk\sin(p/R))$. Both have magnitudes strictly below $1/.094$ since $R>.094$ and $.212-R>.094$. There is a uniform positive curvature margin by compactness, continuing over some common small strip and small $\beta$.

For nearby labels, a finite family of smooth coordinate charts and Taylor's formula bound the two ordered ball ratios by $.094\max|\mathrm{II}|+o(1)<1$, uniformly as their separation tends to zero. These charts extend across both strip ends before taking the compact subannulus. For separated angular labels, on the original central circle both absolute normal-chord ratios are identically $.094/R<1$. On a fixed compact set of separated angles they stay below one on a sufficiently thin strip and for sufficiently small $\beta$ by continuity, with a positive distance between those images. Local immersion with a uniform coordinate neighborhood and this separation prove embeddedness as well. These estimates concern point-normal comparisons on the annulus, including the two signs. Boundary conormals enter the nearest-point theory of an annulus viewed as a free surface with boundary and have not been assigned a global reach bound here.

Equation (1) is a local analytic existence result, including for the nonzero angular dependence of $H$ on the full helical plateau. Continuation through all material knots, the two physical caps, different-time amplitude and rolling balls between distant strips are additional requirements on the complete sphere. In a finite Cartesian world the new vector residual $(X_s-vX_p)/H-\varepsilon (X_p\times X_{pp})/|X_p\times X_{pp}|$ can be evaluated at its actual regular chart labels; its full derivative uses only the two Cartesian jets, even when no Cauchy theorem is invoked.

## If all transverse circles stay planar

There is additional rigidity in the planar, everywhere positive-curvature class on a whole open cylindrical interval with $k(s)>0$. If *every* transverse curve is planar there, its torsion is identically zero on the open annulus and both equations (1) apply with $\omega_s=0$. They force $c=1/R$ at every angle and radius, and the resulting annulus is congruent to the original circular helical tube. An isolated planar latitude alone does not give the same conclusion in the smooth category.

Indeed the second equation reads $(H_{pp}/c)_p+H_p c=0$. Here $R^2H_{pp}=-(H-1)$, so on either open half-circle
$$
 (H-1)c_p=H_p c(1-R^2c^2).
$$
Write $z=c^{-2}-R^2$. Differentiation shows that $(H-1)^2 z$ is constant on that half-circle. At either endpoint $H=1$, and positive curvature there makes $z$ finite. The constant consequently vanishes and $c=1/R$ on the complete circle. The Frenet frame and position at one latitude are now those of a radius-$R$ circle with a specified material point and tangent. The linear transport equations above determine that frame and position at all other radii up to a single initial rigid placement, including the possible choice of spatial reflection accounting for the fixed sign. For analytic positive-curvature data even one circular latitude suffices for uniqueness on its connected analytic continuation, since $c=1/R,\omega=0$ solves (1). A noncircular planar initial latitude instead acquires nonzero torsion at first radial order somewhere, exactly through $(H_{pp}/c)_p+H_p c$.

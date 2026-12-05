# A Cartesian Poisson problem on the whole reference annulus controls the physical position of every near-isometric filling

**Proved.** Take the flat parameter cylinder $D=(0,T)\times(\mathbb R/2\pi\mathbb Z)$, with $t$ increasing from the first registered spatial rim to the second. Let $g=P(t)^2(dt^2+du^2)$ with $0<P\le P_{\max}$. Suppose a $C^2$ immersion $X$ on the closed annulus induces $I$ with $(1-\epsilon)g\le I\le(1+\epsilon)g$, $0\le\epsilon<1$. Write $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. There is a vector field $Y$ with precisely the two prescribed position traces and
$$
 \Delta_0Y=\sqrt{\det I}\,\Delta_I X,\qquad
 \|Y-X\|_\infty\ \le\
 \sqrt{1+\epsilon}(k-1)P_{\max}
 \frac{2T+2\pi}{\pi}\left(\frac1{\sqrt\pi}+\frac{e^{-1}}{1-e^{-3}}\right).
\tag{1}
$$
When the two actual principal curvatures have absolute value at most $B$, the source of this flat Poisson equation satisfies the pointwise bound $|\Delta_0Y|\le 2B(1+\epsilon)P(t)^2$. Both assertions concern the whole actual Cartesian position and the original registered angular period.

## The correction in the given material coordinates

Take $DX$ to have three rows and two columns. The positive matrix $A_I=\sqrt{\det I}\,I^{-1}$ has determinant one and spectrum in $[1/k,k]$. The vector field $Z=Y-X$ is the unique zero-Dirichlet weak solution
$$
 \Delta_0 Z=\operatorname{div}\big[DX(A_I-\mathrm{Id})\big].
\tag{2}
$$
Thus $Y$ has the source in (1), in distributions. Each column of the $3$-by-$2$ right-hand flux has Euclidean norm bounded by $\sqrt{1+\epsilon}(k-1)P_{\max}$. The mean-curvature-vector identity gives $|\Delta_I X|=|\kappa_1+\kappa_2|$, and $\sqrt{\det I}\le(1+\epsilon)P^2$. These identities also apply if the two principal curvatures are defined with the opposite sign.

Oddly reflect $Z$ across both radial ends to a torus of periods $2T$ and $2\pi$. Reflect the first flux column evenly and the second oddly, so that (2) holds weakly and the reflected $Z$ has zero mean. This follows directly by testing the Dirichlet equation against the odd part of a periodic test function. It imposes no boundary condition on the first flux column. The heat representation of the inverse Laplacian bounds the contribution of each column by its $L^\infty$ norm times $\int_0^\infty\|p_{\ell,s}'\|_1\,ds$, where $p_{\ell,s}$ is the one-dimensional periodic heat kernel of that column's period $\ell$. The other factor has integral one. Periodizing the real heat kernel gives the short-time bound $1/\sqrt{\pi s}$. Its Fourier series gives the second bound
$$
 \|p_{\ell,s}'\|_1\le \frac{4\pi}{\ell}
 \sum_{m\ge1}m\exp\!\left[-\left(\frac{2\pi m}{\ell}\right)^2s\right].
$$
Integrating the first estimate up to $(\ell/2\pi)^2$ and the second afterward gives
$$
 \int_0^\infty\|p_{\ell,s}'\|_1ds
 \le \frac{\ell}{\pi}\left(\frac1{\sqrt\pi}+\sum_{m\ge1}\frac{e^{-m^2}}m\right)
 \le \frac{\ell}{\pi}\left(\frac1{\sqrt\pi}+\frac{e^{-1}}{1-e^{-3}}\right).
$$
The last inequality uses $m^2\ge 1+3(m-1)$. Summing the two periods proves (1). For bounded measurable flux, smooth periodic approximations yield the same estimate by weak convergence and uniqueness of the zero-mean solution.

## A position envelope from the two actual spatial rims

Let $H$ be the componentwise flat harmonic extension of the registered XYZ boundary data. Let $b$ solve $-b''=P^2$ with $b(0)=b(T)=0$. At every material point,
$$
 |X(t,u)-H(t,u)|\le 2B(1+\epsilon)b(t)+\text{the right-hand side of (1)}.
\tag{3}
$$
Indeed for every constant unit vector $v$, $2B(1+\epsilon)b\pm v\cdot(Y-H)$ are superharmonic with zero boundary values. The maximum principle and the supremum over $v$ give (3). The curvature budget here is only a necessary source bound. A vector Poisson source bounded by it can point in an arbitrary direction, whereas for an immersion the mean curvature vector is normal to its tangent plane.

## Physical directions on the two complete registered layouts

In any increasing source radius $q$ with $g=\lambda^2dq^2+P^2du^2$, set $A_g=\operatorname{diag}(P/\lambda,\lambda/P)$. The actual correction uses the weak equations
$$
 \int D Z\,A_g\,D\eta=\int DX(A_I-A_g)D\eta
$$
componentwise. Each integral uses the material coordinate measure $dq\,du$. For a fixed physical sampling grid $(x,\theta)$ this inserts the full determinant $\partial(q,u)/\partial(x,\theta)$. The finite implementation projects onto a smooth clamped radial spline times angular Fourier modes and the actual hard-collar cutoff. It stores both layouts' separate load and energy reads, the combined stiffness and load, and nine independent physical corrections whose unit sum equals the Galerkin displacement. Every trial consequently has one spatial six-jet and is re-evaluated for the complete metric, actual curvature and ordered contacts. Equation (1) applies to the full Dirichlet correction. The computed finite basis gives a direction for the physical search and does not provide its own uniform Galerkin error bound. [Cartesian Poisson field used in the polar annulus](../scripts/r939_correct_the_actual_cartesian_conductivity_residual_by_a_smooth_poisson_field_on_both_registered_material_layouts.py)

## A correction that detects local area as well as conductivity

One can instead prescribe $\Delta_0 Y_g=P^2\Pi_{2B}(\Delta_I X)$ with the same registered boundary values. Here $\Pi_{2B}$ denotes Euclidean projection onto the closed three-dimensional ball of radius $2B$. For an admissible surface $|\Delta_I X|\le2B$ and $|\sqrt{\det I}/P^2-1|\le\epsilon$. Consequently $|\Delta_0(Y_g-Y)|\le2B\epsilon P^2$ and
$$
 |Y_g-X|\le 2B\epsilon b(t)+\text{the right-hand side of (1)}.
$$
This estimate uses the same one-dimensional barrier as (3). On a trial surface, $\Pi_{2B}$ is a pointwise projection of a single mean curvature vector. Large opposite principal curvatures can cancel in that vector, so the two individual principal curvatures still enter the physical acceptance test.

For an arbitrary radial coordinate, the extra Galerkin load in (2) is
$$
 \int \eta\big(\sqrt{\det I}\,\Delta_I X-\lambda P\,\Pi_{2B}(\Delta_I X)\big)\,dq\,du.
$$
The sign follows by integration by parts in the new Poisson equation. The actual mean curvature vector is $N(I^{11}N\cdot X_{qq}+2I^{12}N\cdot X_{qu}+I^{22}N\cdot X_{uu})$ and is unchanged if $N$ is reversed. This extra load can act even where $I=cg$ makes both conductivities identical. The spatial kernel reuses the same three Galerkin stiffness matrices and splits this second correction into nine further Cartesian frequency bands. The first nine alone apply the conductivity correction, and the sum of all eighteen applies the computed correction toward $Y_g$. Both physical contributions and their sum are evaluated in the original material coordinates.

## A full metric test from tangential acceleration and one real scalar

In the actual target conformal coordinates, put $V=X_t-iX_u$, using the complex **bilinear** extension of the Euclidean dot product. Define $F=V\cdot V$, $D=V\cdot\Delta_0 X$, and $E=|X_t|^2+|X_u|^2$. The equality on the two prescribed rims includes the two tangent vectors, so that $F=0$ at the two ends whenever the reference is attained on both hard collars. Then
$$
 \partial_{\bar z}F=D,\qquad
 \Delta_0F=2(\partial_t-i\partial_u)D,\qquad
 \|F\|_\infty\le 2C_T\|D\|_\infty,
 \quad C_T=\frac{2T+2\pi}{\pi}\left(\frac1{\sqrt\pi}+\frac{e^{-1}}{1-e^{-3}}\right).
\tag{4}
$$
Indeed $\partial_{\bar z}=(\partial_t+i\partial_u)/2$ and $\partial_{\bar z}V=\Delta_0X/2$. Apply the same Dirichlet heat estimate used in (1) to the complex flux columns $2D,-2iD$. Multiplication by $i$ is an orthogonal map on the two real components. A measured boundary error $\sup_{\partial D}|F|\le d$ adds only $d$ to the right side of the last inequality in (4), by subtracting the harmonic extension of the two boundary traces.

The relative metric eigenvalues are exactly $(E\pm |F|)/(2P^2)$. In particular
$$
 \|I-g\|_{g,\infty}
 \le \left\|\frac{E}{2P^2}-1\right\|_\infty+
       \frac{d+2C_T\|D\|_\infty}{2(\inf P)^2}.
\tag{5}
$$
Thus two second-order tangential equations $X_t\cdot\Delta_0 X=X_u\cdot\Delta_0X=0$ together with the pointwise scalar $E=2P^2$ suffice for exact isometry on the whole registered annulus. The equations also apply at a minimal or planar point. If the area is measured instead, write $J=|X_t\times X_u|$; the identity $E^2=4J^2+|F|^2$ recovers the same eigenvalues from $J$ and $F$. For a family with a single assigned $P,T$ the same bounds apply uniformly in the family parameter. On hard collars one can check $d$ independently. To use (5) as a precision certificate on a numerical world one must bound the supremum on each continuous cell.

A source diagnostic for the scalar equation uses the real Euclidean coordinate $|X|^2/2$. For any chosen vector field $H$, including a prescribed bounded mean-curvature-vector source, its difference from $X\cdot(\Delta_0X-P^2H)$ is
$$
 \Delta_0(|X|^2/2)-P^2(2+X\cdot H)-X\cdot(\Delta_0X-P^2H)=E-2P^2.
$$
All expressions on the physical side use derivatives only through order two. In the original material coordinate $q$, write $a=P/\lambda$. The true columns are $X_t=aX_q$ and $\Delta_0 X=a^2X_{qq}+a a_q X_q+X_{uu}$. The test therefore uses the already restored two material jets without constructing new intrinsic coordinates or a new metric.

# A finite turning-angle waist for a thick closed sphere, with a pole available for rigid marking

**Status: proved geometric carrier and a conditional marking theorem; no exact whole-sphere isometric circle has yet been constructed.**

The reference below is one explicit physical sphere with a noncircular analytic waist, a true negative ring, reach at least $.34$, diameter less than $3$, and four equatorial labels with half-chord difference greater than $.93$. The waist has 22 nonconstant cosine coefficients. Its normalized turning-mass data at the waist are exact finite series. This gives an initial geometry for a whole-sphere shape search. Its original noncircular parallel ring itself obstructs an exact waist circle action. A later shape must solve the full intrinsic equations while retaining the physical margins. A rotational polar disk suffices for the final mark whenever that action has been obtained, so the waist construction needs no constant-curvature arc.

## A positive trigonometric design with rational data

Let $m=12$, $r_0=9/25$, $\ell=(1-r_0)\pi/2=8\pi/25$, and let $v_j=(m-|j|)_+$ for $j\in\mathbb Z$. Set
$$
 a_k=\sum_{j\in\mathbb Z}v_jv_{k-j},\qquad
 a_0=m(2m^2+1)/3=1156,\qquad
 J(x)=\frac{|\sum_{j=0}^{m-1}e^{ijx}|^4}{a_0}
     =1+2\sum_{k=1}^{22}\frac{a_k}{a_0}\cos(kx).
$$
The coefficients follow by squaring the modulus twice; all $a_k\ge0$. The mean of $J$ is one and $0\le J\le m^4/a_0$. In outward normal angle $\theta$ prescribe
$$
 \rho(\theta)=r_0+(1-r_0)J(2\theta-\pi),\qquad
 h(\theta)=1+2(1-r_0)\sum_{k=1}^{22}
        \frac{(-1)^k a_k}{a_0(1-4k^2)}\cos(2k\theta).                 \tag{1}
$$
Then $h+h''=\rho$, $r_0\le \rho\le r_0+(1-r_0)12^4/1156<12$ and $\langle\rho\rangle=1$. If $n=(\cos\theta,\sin\theta)$ and $t=n'$, the closed planar curve $\gamma=h n+h't$ has derivative $\gamma'=\rho t$. The support in direction $n(\theta_0)$ attains its unique maximum at $\theta_0$, by the sign of the derivative $\rho(\theta)\sin(\theta_0-\theta)$. Thus $\gamma$ is strictly convex, regular, embedded, centered and has both axis mirrors. Its perimeter is $2\pi$. Its physical curvature satisfies $1/12<\kappa\le25/9$. True arclength from the right tip is
$$
 u(\theta)=\theta+(1-r_0)\sum_{k=1}^{22}
          \frac{(-1)^k a_k}{k a_0}\sin(2k\theta).                    \tag{2}
$$
In particular all four axis labels have $u=j\pi/2$. In the [regularized turning mass fields](R938-two-regularized-mass-fields-for-the-whole-registered-waist-and-their-strong-residual.md), the waist coordinate $x=\int_0^u\kappa\,du$ is precisely $\theta$. Its released initial values are $C(x)=1/\kappa=\rho(x),Y=0,J_{\rm mass}=\langle C\rangle=1$; the material Jacobian is $u_x=\rho$. These identities concern the initial data. Products in a subsequent evolution need not have finite spectral support.

The planar body $K$ lies in the disk of radius $r_0+\ell$. Indeed $h$ is the positive unit-mass angular average of the stadium supports $r_0+\ell|\cos(\theta-\phi)|$ against $J(2\phi)\,d\phi/(2\pi)$. For example, the Fourier coefficient of $|\cos\theta|$ at $\cos(2k\theta)$ is $4(-1)^{k+1}/[\pi(4k^2-1)]$ for $k\ge1$, and its mean is $2/\pi$, giving exactly (1) after convolution. The averaged support is bounded above by $r_0+\ell$ in all directions.

Let $A=h(0), B=h(\pi/2)$. The four endpoint positions are $(\pm A,0),(0,\pm B)$ because $h'=0$ on the axes. The odd $k$ contributions to $A-B$ are all positive:
$$
 A-B=4(1-r_0)\sum_{\substack{1\le k\le22\\ k\ \mathrm{odd}}}
               \frac{a_k}{a_0(4k^2-1)}
 \ \ge\ \frac{64}{25\cdot1156}
       \left(\frac{1144}{3}+\frac{1060}{35}+\frac{916}{99}\right)
 =\frac{93332480}{100138500}>\frac{93}{100}.                         \tag{3}
$$
Here $a_1=1144,a_3=1060,a_5=916$ follow from the finite integer sums. Under the true quarter-phase, the pair $(A,0),(-A,0)$ reaches $(0,B),(0,-B)$. The difference of their two chord lengths is $2(A-B)$, giving a material displacement at least $A-B$ after every element of $O(3)$ and every translation. The [three-mirror normalized conformal rotation](three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md) sends these same four marks in this order even before the conformal factor is invariant.

## The complete physical reference and a different round-pole option

Use the [near-stadium closed-surface construction](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md) with precisely the new $K$ from (1). The cylindrical waist half-height is $.01$. Both rings have height $.24$ and outward offset $b(z)=.0025\sin^4(\pi z/.24)$ in their local height, with vanishing two-jet at both ends. There is a genuinely negative open set wherever $b''>0$. Put $R=.34,\ t_0=.02$, so $P=K\ominus RB_2$ has support $h-R$, curvature radius $\rho-R\ge .02$ and contains zero as an interior point. For the latter, the positive stadium average is at least $r_0$, giving $h-R\ge.02$. Gauss parameterization shows $P+RB_2=K$.

For a particular smooth core choose $\delta=10^{-4}$, $\eta(x)=e^{-1/x}$ on $x>0$ and zero elsewhere, $S(x)=\eta(x)/(\eta(x)+\eta(1-x))$, and
$$
 f(t)=\int_0^t S(a/\delta)\,da,\qquad
 \mathcal P=\{(x,v): f(p_P(x))+f(|v|/t_0)\le f(1)\}.
$$
Here $p_P$ is the planar gauge. The step is smooth nondecreasing, with $S(x)+S(1-x)=1$, so $f(t)=t-\delta/2$ for $t\ge\delta$, strictly increasing for positive $t$, and flat at zero. The core is smooth and convex as in the reference proof. Its upper half outer parallel by $R B_3$ sits above the upper ring with equator at physical height $.25$; reflect the upper assembly about height zero. If $q=h n+h't-Rn$ is the real boundary point of $P$, a generator of this cap uses $C=(a q,t_0\beta)$ with $a,\beta\ge0$, $f(a)+f(\beta)=f(1)$ and
$$
 N=\operatorname{unit}\left(\frac{f'(a)n}{q\cdot n},\,\frac{f'(\beta)}{t_0}\right).
$$
Its physical point is $C+RN+.25e_z$. The horizontal formula uses the actual gauge gradient $n/(q\cdot n)$, valid for $a>0$ with the product extending at $a=0$. Reflections give the other half without any material-angle registration on the cap.

For $|d|<.34$ every $d$-parallel of the core cap is the upper half-core parallel of offset $.34+d$. They are strictly nested and stay in the upper cap slab up to its equator. On the rings the parallel heights $z-db'/\sqrt{1+b'^2}$ increase strictly because $|b''|<1.72$; at fixed height the parallel support increases with $d$ at rate $\sqrt{1+b'^2}$. The plain waist cylinder has the same strict nesting. Seams agree in spatial two-jets, signed parallels meet only at the matched feet, the reflected slabs do not overlap, and all nearest points within the tube are uniquely determined by their signed normals. This imports the entire two-sided tube proof with the same $R$ because the new $\rho\ge.36$. The largest horizontal norm is at most $r_0+\ell+.0025$ and maximum absolute height is $.01+.24+.02+.34=.61$. Hence
$$
 D\le2\sqrt{(r_0+.32\pi+.0025)^2+.61^2}
 <2\sqrt{(.36+.32\cdot22/7+.0025)^2+.61^2}<3 .
$$
The normalized geometry therefore has real slack. Even a subsequent support deformation meeting the [whole-surface tube conditions](whole-horizontal-support-shapes-with-a-convex-reach-constraint-and-their-true-spherical-area.md) with $r=.32$ and upper support increase at most $.05$ at the same pole heights has $D<3.10$, $r>.1D$ and (3) greater than $.3D$, if it keeps the waist. The displayed closed reference itself has the same parallel-ring obstruction as its predecessor. Any positive $b$ combined with the nonconstant $\kappa$ precludes a waist-preserving intrinsic circle on that unchanged ring. This first physical reference measures a whole-sphere residual and supplies a feasible geometry; no exact motion is inferred from it.

The stated flat-gauge pole and a physically rotational polar disk are distinct choices. For a rotational pole, use the smooth convex maximum variant in the same [whole-surface proof](whole-horizontal-support-shapes-with-a-convex-reach-constraint-and-their-true-spherical-area.md). Replace $f(p_P(x))$ locally near zero by an isotropic positive quadratic plus a small constant $a_0$, keeping it exactly unchanged near $\partial P$, and adjust the vertical scale to $t_0/(1-a_0)$. The maximum preserves convexity; the upper core near its pole is a paraboloid of revolution. Its outer parallel has a true rotational neighborhood and the open equatorial cylinder, maximum heights, projected rim, global tube and diameter bound persist. No computation on one of these two different physical caps is a measurement on the other.

## Why a rigidly marked polar patch suffices

Suppose a subsequent smooth three-mirror shape with the true four waist positions has attained the exact normalized isometric circle and has a physically rotational open disk about its fixed north pole $P$. Take a smaller intrinsic ball about $P$ whose closure lies in a smooth normal coordinate neighborhood in that disk. The intrinsic phase $\Phi_s$ preserves the ball. Its derivative at $P$ is an oriented tangent-plane rotation. There is a unique ambient rotation $A_s$ about the spatial polar axis with this derivative. The entire ball lies in the chosen rotary disk; taking the ball smaller if necessary, the local physical ambient rotation is an isometry on its full orbit. A geodesic issued from $P$ is mapped by both isometries to the geodesic issued from the same rotated initial tangent. Uniqueness in this smooth polar disk gives $X\circ\Phi_s=A_sX$ on the whole smaller ball simultaneously for all $s$. The argument requires only smoothness there. For a globally $C^2$ metric realization with a smooth polar patch, the exact isometry has a derivative there by the [low-regularity phase theorem](the-three-mirror-waist-criterion-and-strong-phase-continuity-for-a-C2-embedding.md).

For an explicit endpoint test, use four affinely independent centers in one smaller nonplanar polar patch, disjoint from the true waist. The true parallel of the paraboloid supplies a nonplanar patch. Impose four individually identifiable arbitrarily small $C^2$ marks, with a collar for each, transported rigidly by $A_s$. Distinct intrinsic or extrinsic markings should not be conflated: here four *extrinsically* detectable centers suffice. For smooth backgrounds distinct Hölder thresholds of the second derivative distinguish them; for merely $C^2$ backgrounds use the uniform-modulus construction in the [transported marks proof](five-transported-marks-on-two-screws-separate-moving-registered-images.md). The center positions can be left fixed at their unperturbed graph points. The four transported centers force any ambient endpoint congruence, in the full group $O(3)\ltimes\mathbb R^3$, to agree with $A_s$ on four affinely independent points and hence everywhere. The fixed first form on the new family follows by replacing a fixed material disk in the original map and its rigidly carried image on each phase, as in the [one transported disk argument](one-transported-material-disk-suffices-to-turn-macroscopic-isometric-motion-into-shape-change.md). Choose the support sufficiently near the north pole and sufficiently small that all changes and rigidly carried changes stay in a strict upper open half-space. All equatorial witnesses and their two phase values remain unchanged.

With phase normalized to period $2\pi$, the derivative representation of the effective isometric circle at its fixed pole has weight $+1$ or $-1$. A group element acting trivially on the polar tangent is identity on the small normal disk and hence on the connected Riemannian surface by uniqueness of isometries from an open set. For the normalized Möbius circle, this also follows directly by differentiating $\zeta\mapsto e^{is}\zeta$ in the polar chart. A continuous injective circle character has degree $\pm1$. Therefore $A_{\pi/2}$ is a true spatial quarter rotation about the vertical axis. The equatorial intersection of each marked image remains exactly the same oval $K$'s boundary, since all replacements stay above it. Its two axial widths differ by (3), so $A_{\pi/2}$ cannot send the initial marked surface to its marked endpoint. The attained optimal unmarked Hausdorff distance is positive. Rigid transportation gives a common metric on each replacement and its matching collar for all phases, the four true waist positions retain (3), and uniform $C^2$ stability retains the strict geometry margins. This conditional promotion uses a genuine circular polar open disk and the exact intrinsic action on the whole shape. The original flat-gauge cap alone supplies neither hypothesis.

## Related prior constructions

The neighboring [rational curvature-power cores](../../visible-flex-larger-amplitude/results/R2-rational-curvature-power-cores.md) already prescribe $\rho=r+(1-r)\sin^{2n}\theta/\langle\sin^{2n}\rangle$ and derive their supports, physical axes and exact turning-mass data. A positive finite curvature-radius series is an established idea. The [neighboring torus estimate](../../visible-flex-larger-amplitude/results/R1285-a-closed-inner-loop-thickness-obstruction-and-a-revised-thick-torus-with-four-controlled-material-marks.md) uses a nonnegative Jackson kernel as an integration estimate. Here the 22 coefficients specify the physical waist itself and couple to both closed gauge caps, a strict two-sided tube and a potential polar marking. Those other constructions do not supply the present closed carrier or its whole intrinsic density.
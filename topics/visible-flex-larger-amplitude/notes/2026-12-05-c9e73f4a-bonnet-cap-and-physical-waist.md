# A strong exact polar cap with a regular Cauchy circle and the material reflection equation

**Proved local construction.** A fixed-metric rotational disk has quarter-slide material displacement greater than $0.54$, a complete embedded normal product through radius $0.4$, and strictly positive normal curvature on its entire terminal material circle. It admits an exact attached collar whose curvature passes from positive to negative. The material bound would suffice on a closed continuation of full diameter at most $2.70$. The construction below includes the actual nonlinear equations for testing such a continuation. The current numerical candidates fail the physical closure and width tests.

## Disk with no unresolved pole or angular world period

In a unit disk write $z=R e^{iu}$, $y=\log R$, $r=R e^{h(R)}$, $g=r^2(dy^2+du^2)$, $k=(\log r)_y$. Let $a,b,c$ be the three coefficients of the second form in its oriented orthonormal meridian/parallel frame. The equations are
$
 ac-b^2=-k_y/r^2,\qquad b_y=a_u-2kb,\qquad c_y=b_u+k(a-c).
$
With $H=(a+c)/2$ and $U=r^2((a-c)/2+ib)$, Codazzi becomes $(\partial_y-i\partial_u)U=r^2(H_y+iH_u)$. Set a constant $\epsilon>0$ and choose
$
 U={1\over\epsilon}\left({\epsilon\bar z^2\over1-\epsilon\bar z^2}
                -{\epsilon^2 R^4\over1-\epsilon^2 R^4}\right),
 \qquad A={|U|\over r^2}={e^{-2h}\over1-\epsilon^2R^4}.
$
The first summand is killed by the displayed differential operator and the second is its real angular circle center. Thus Gauss and both Codazzi identities hold exactly on solving, with $x=R^2$,
$
 4(x h_x)_x={e^{-2h}\over(1-\epsilon^2 x^2)^2}-e^{2h}H^2,\qquad
 H_x={-2\epsilon e^{-2h}\over(1-\epsilon^2 x^2)^2},\quad
 h(0)=0,\quad H(0)=1+10\epsilon .
$
The pole is a regular Volterra initial point: write $(x h_x)_x=f$ as $h_x=\int_0^1 f(tx)\,dt$. Integrating both first-order right sides gives an analytic contraction on a sufficiently small complex disk, uniformly near $\epsilon=0$. Ordinary ODE stability continues it over a fixed small enlargement of $0\le R\le1$, since at $\epsilon=0$ one has $h=0,H=1$. The Cartesian traceless coefficient $e^{2iu}U/r^2$ equals $e^{-2h}[(1-\epsilon\bar z^2)^{-1}-\epsilon z^2/(1-\epsilon^2 R^4)]$, so regularity at the pole is real, not just boundedness in the polar frame. The fundamental theorem of surfaces on this simply connected disk yields its physical immersion up to an initial frame, with the true $2\pi$ world period and continuous dependence in every fixed $C^m$ norm.

In the limit the Cartesian shape operator is $\operatorname{diag}(2,0)$ for the Euclidean disk, realized by
$
 X(x_1,x_2)=(\sin(2x_1)/2,\ x_2,\ (1-\cos(2x_1))/2).
$
A quarter rotation interchanges antipodal pairs of lengths $\sin 2$ and $2$. Under every ambient Euclidean registration the material displacement is at least $1-\sin(2)/2>0.545$; continuity gives $>0.54$ on the actual cap for all sufficiently small fixed positive $\epsilon$. The full normal product of this cylinder on the enlarged disk for $|v|\le0.4$ is an injective immersion since its cylindrical radius stays positive and the total angular range is less than $2\pi$. Compact $C^1$ openness of embeddings of the product gives the claimed tube on the perturbed disk.

Linearizing the scalar system gives $T=\partial_\epsilon(H-A)|_0=12J_0(2R)-2$: indeed $T''+T'/R+4T=-8$ with $T(0)=10$. The Bessel power series gives $J_0(2)>0.22$ by alternation, and $J_1(2R)>0$ for $0<R\le1$ by pairing terms. Thus $T>0$ uniformly and $c\ge H-A>0$ for the entire disk. In particular even the grazing points of the limiting cylinder have positive terminal $c$ for the chosen nonzero input. Bonnet surfaces with rotationally invariant metric and radial mean curvature are classical. See A. Bobenko and U. Eitner, *Painlevé Equations in the Differential Geometry of Surfaces* (2000). The assertions here concern the explicit finite physical cap, its estimates and its exact exterior initial data.

## A whole annular continuation and the remaining boundary equation

At the cut, fix $r,k,b_0(u),c_0(u),K_0$ from the disk. Use physical conformal coordinate $y=d\tau$ outward from the cut. Prescribe $K(\tau)=K_0(1-2\tau)$, $0\le\tau\le1$, and solve
$
 r_\tau=dkr,\quad k_\tau=-dr^2K,\quad
 b_\tau=d(\partial_u a-2kb),\quad c_\tau=d(b_u+k(a-c)),\quad
 a=(K+b^2)/c.
$
For sufficiently small fixed $d>0$ this has a genuine full periodic analytic solution to $\tau=1$ with $c>0$. In an angular complex strip the initial $c_0$ is bounded away from zero. On a ball preserving that bound the right sides before multiplication by $d$ are bounded and Lipschitz from strip $s$ to narrower strip $s'$ with loss $C/(s-s')$, uniformly in real $\tau$, by Cauchy's derivative estimate. The analytic Banach-scale Cauchy theorem therefore gives lifespan proportional to $1/d$ in $\tau$ and $O(d)$ changes of the evolved fields on a smaller strip over $[0,1]$. This argument uses bounded $K(\tau)$ and no bound on its physical $y$-derivative. The initial metric and tensor match continuously at the cut, so their compatible developments yield one $C^2$ immersion across the whole circle. The right derivative of actual $(a+c)/2$ differs from the radial-mean cap's old derivative by $(K_y^{\rm new}-K_y^{\rm old})/(2c_0(u))$. The change is angularly nonconstant since $c_0$ varies. Thus the continuation genuinely leaves the radial-mean class. A polynomial $K$ chosen to pass through a negative interval and finish at zero also permits a true flat annular continuation by the same system. These ends need not be planar.

At any continuing parallel the target $k=0,\ b(u)=0$ forces $ (e_y)_u=k e_u+rbN=0$ and $X_u=re_u\perp e_y$. The whole spatial rim therefore lies in one plane with common meridional direction normal to it. Reflection across that plane gives a closed $C^2$ immersion: mixed derivatives match because $X_{yu}=r(k e_u+rbN)=0$ there; the $uu$ and $yy$ derivatives lie in the plane by the same Gauss–Weingarten equations at $k=b=0$. Metric reflection is $C^2$, and the common $q$ period was paid at the genuine pole. Embedding of the two halves, full diameter, full tube and image noncongruence still require the realized closed object. Neither the exact cap nor this conditional reflection gives the missing boundary values.

## Practical whole-shoulder test

The supplied JavaScript independently integrates the world frame along each material meridian on the entire disk and shoulder. Its exploratory cap has $(C,H(0),\epsilon)=(1,.775,-.5)$, with the preceding Hopf numerator multiplied by $C$ and the three regular equations adjusted accordingly. These are different fixed parameters from the small-parameter existence proof. Its numerical marked chord gap is $0.539508669$, and its sampled maximum principal curvature is $3.37866403$. On each radial station the algebraic solve enforces the entire grid Gauss equation, both midpoint Codazzi evolution equations, both metric evolution equations, and the physical reflection target. Dense angle/radial reconstruction and independent three-dimensional RK4 frame development give the full Gram and actual mirror errors. The $7$ intervals by $4$ quadrant intervals design fits its collocation equations below $3\times10^{-10}$, while the independent world angular Gram error is about $5.48$, the terminal plane error is $0.839$ and the reflected sampled diameter is $4.15$. The constrained $10$-by-$4$ design lowers sampled node curvature below $3.65$, but its developed angular Gram error is $1.424$, terminal plane error $0.904$, and sampled diameter $4.04$. Neither is an embedded closed solution, and the small algebraic residual does not transfer to physical closure.


## Applying the R1243 mirrored cardinal witness to this closed geometry

R1243 already proves the following Procrustes estimate in the paragraph on a mirrored second copy. At one fixed polar radius, use its eight cardinal marks $(\pm X,0,\pm A)$ and $(0,\pm Y,\pm B)$, with equator coordinates centered at the origin. Here $A=z_*-Z_x$ and $B=z_*-Z_y$. The quarter slide sends $x_+\to y_+\to x_-\to y_-\to x_+$ in each hemisphere while keeping the hemisphere sign fixed. With equal weights the lists are centered and the three singular values of their cross covariance are $XY/2,XY/2,|AB|$. Thus on the full orthogonal group the squared error averaged on the eight points is at least $(X-Y)^2+(|A|-|B|)^2$. In particular the maximum registration error obeys the same square-root lower bound. For $A,B>0$ it is $\sqrt{(X-Y)^2+(Z_x-Z_y)^2}$, independent of the equator height. For the exploratory $(1,.775,-.5)$ input at a designated plane $z_*=1.08$ the four parameters are $(.468093000145,1.007601670026,.393788881311,1.108635106070)$ and the lower bound is $.895586249297$. A designated plane alone does not prove an actual reflection weld.

The Cartesian design forces the true cut jets and the actual reflecting plane for every iterate. In each component use quartic clamped radial B-splines and the physical angular reflection parity. The first three radial control functions give the polar cap's true position, meridional velocity and meridional acceleration; their angular dependence is retained without Fourier truncation. At the final plane the last two Cartesian horizontal controls agree. The final vertical control is one constant $z_*$ and the third-last vertical control equals three times the second-last minus $2z_*$. Thus the horizontal first and vertical second meridian derivatives vanish identically at the equator. Reflection gives a genuine $C^2$ whole map. The physical area, immersion, injectivity and metric symmetry still require separate testing.

For the $(.705,.97,-.3)$ terminal continuation, local Python exploratory output (NumPy 2.3.5, SciPy 1.17.0) gives $X=.5515427743143$, $Y=.9446447401084$, $A=.5638945739509$, $B=1.0532557626207$, and $\delta_8=.6276970037267$. The reflected sampled diameter is 2.911583645, native normalized spectral Gram .2073536, area-clock Gram .5454034, actual sampled principal curvature 4.7162232 and ordered normal-radius/diameter upper bound .074689. The ordered-pair test uses 18,306 actual world points. The finite thickness violation already rules out this candidate. At the cap itself the Hamiltonian $h(s)=\int_0^s r(v)\,dv$ generates the exact angular clock (up to orientation) with common period $2\pi$ on each regular orbit. The physical area clock on the shoulder preserves the eight cardinal material marks by the four symmetries, but its measured Gram error here is worse. This design changes its radial metric during optimization. The separate fixed-metric refinement, full-reach lower bound and a genuine unmarked image-changing mechanism remain open.

## Reproduction and publication identity

Astra-larger-c9e73f4a-20261205, 2026-12-05 (Asia/Taipei). The complete equations and run parameters are in `computations/c9e73f4a_constructive_bonnet.js`, `computations/c9e73f4a_constructive_world.py`, `computations/c9e73f4a_constructive_audit.py` and `.github/workflows/c9e73f4a-bonnet-waist.yml`. The exact source Git blobs are respectively `05d24a2b19065ace9283ca0cb151040fd3e8dfcc`, `8b7c2067543cb438376798859905c12f0070d745`, and `01527bd088381386dedd9fe5edba9f86d2717607`. The first formal workflow repeats the local exploratory designs on public Actions, records every actual intermediate state and uploads them as an artifact. The current local outcomes above are not formal-run outcomes. Source, parameters and hashes remain in Git; the reproducible output arrays do not.

## Public Actions return, read in full on 2026-12-05

Commit d8d93bd38fd330e62773d9d94419ec2ac6b7653a, run47424872407/job145362628390 completed successfully as a computation. Artifact15888494148 ZIP16695B SHA256 b2662f4d9ae9d68faa703171b308c122de0d1eb14bd24716349cdf175c132309 was downloaded and read. This is a failed geometric candidate, not a completed solution.

The actual continuation used C=0,.06,.14,.24,.36,.48,.60,.705, H0=.97, epsilon=-.3, L=.83, budget1.42, curvature3.45, six spans, five harmonics, 24x19 solve stations and 70 evaluations per stage. Independent audit used49x33 stations. At C=.705 the final state1972B SHA is f502ff655cce0ba5b07147891707b52e55fbda41c5ea2818c531b2c002cdbffe; audit1062B SHA is 3c80d644c96f63df13246c6993ed5fe499faec2d52c0b05110e4d7e8997f2390.

The full reflected body has sampled diameter2.9115836449905856, native Gram .20735358573759977, area-clock Gram .5454034430308421 and sampled curvature4.716223185025559. Among18306 actual surface points the ordered-normal radius upper witness is .21746221627121137, ratio .07468863779522794. The eight-mark quantity is .6276970037267396 and its ratio to sampled diameter is .2155861140402749; this ratio is not a proved material/whole-diameter lower bound. The numerical plane location is1.1912626897124627, minimum chart Jacobian .438011446 and sampled wrong-halfspace0.

Earlier complete C=.48/.60 states had native Gram .1129737876/.15607532 and ordered-normal ratio upper .09103851/.08599075; their genuine witness quantities .43243547/.53731265 were also too small for20% at their sampled diameters. Neither restricting attention to the last waist nor changing the clock removes the full shoulder errors. All sources, parameters and actual states remain reproducible from the fixed run. The next construction enforces physical meridian unit speed before fitting the remaining complete metric; the cap and mirror two-jet equations proved above remain useful without implying that the shoulder equations have been solved.

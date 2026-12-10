# Whole-cap finite clocks on a concrete zero-curvature waist

## Nonlinear physical development

Run [48552175427](https://github.com/Rogerhu12/math-research-public/actions/runs/48552175427) uses the complete [scalar and Cartesian solver](../scripts/r1593/whole_clock.py), Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. Run once with each original environment value SCIENCE_INPUT=terminal and SCIENCE_INPUT=shorter. Their terminal phase is respectively 1 or .8 on the physical clock in [R1593](../results/R1593-prescribed-moving-ovals-on-a-closed-zero-curvature-waist-sphere.md). The physical profile is $d(y)=y/2+(e y^2+f y^3)(1-y)^2$. Both first-stage designs reach the same upper bounds $(e,f)=(1.17,.45)$ to floating-point accuracy. The actual finest geometry retains the exact first-stage binary controls for each word. The rational surface used for the separate directed estimates is stated explicitly in the proof. It is not a numerical zero.

The solver specializes [R1400](../results/R1400-threefold-whole-sphere-codazzi-kernels-and-physical-tail-bound.md). At each nonzero even frequency $k=2m$ write the real $H$ coefficient as $(1-t^2)^m A_k(t^2)$. With $u=-1+(1+t)x$ set
$$
 N_k^+(t)=2e^{-2d(t^2)}(1-t)^{m-1}(1+t)^m
  \int_0^1 x^k e^{2d(u^2)}(k+p(u))A_k(u^2)\,dx,\quad N_k^-(t)=N_k^+(-t).
$$
The cosine parallel coefficient is $(N_k^++N_k^-)/2$ and the sine mixed coefficient is $(N_k^--N_k^+)/2$. This follows directly by integrating $(r^2[(\ell-n)/2+im]_k)' + k r^2[(\ell-n)/2+im]_k=r^2(H'_k-kH_k)$ from the appropriate pole. For the mean the program uses $n_0=-2 e^{-2d(t^2)}(1+t)^{-1}\int_0^1 e^{2d(u^2)}p(u)H_0(u)\,dx$ with $u=t+(1-t)x$. The zero mean moment holds by reflection. These formulas impose the complete linear Codazzi equation in the continuum representation. Their finite quadratures were independently increased. At each frequency two independent linear rows prescribe $n$ and $H$ at the waist. Remaining coefficients in the numerical nullspace control the finite nonlinear Gauss condition.

Each shape path is cubic in physical phase in these free mean-curvature coefficients and is attached to the exact axis shape operator at zero. The actual, positive $\kappa_a$ is prescribed continuously, including the $a^3$ sixth harmonic. The first stage used six Chebyshev rows, frequencies through 6, nineteen interior latitude points, 24 angles and 36-point whole-pole quadrature. The second kept the physical controls fixed and used eight rows, frequencies through 8, 27 interior latitude points, 36 angles and 52-point quadrature. Both used six positive training clocks. Independent tests used 17 times including zero, twice the spatial resolutions plus one, the exact waist and pole, and 96-point whole-pole quadrature. The distinct ordinary equations for the two angular sectors and both polar charts are all retained. A fixed finite angular degree cannot itself deliver a nonrotational exact sphere by [R1238](../results/R1238-a-nonaxisymmetric-static-isometric-sphere-with-rotational-metric-needs-infinitely-many-angular-frequencies-in-its-second-fundamental-form.md).

The source independently integrates the actual position and orthonormal frame from the specified planar unit-speed waist along 300 positive meridian steps for each of 112 angular labels. It checks the positions and frame at zero, half the tested stroke and terminal time. The polar spread measures distance from the mean developed exit. Near the pole the relative azimuthal error of a failed one-sided development can be large. The numerical development is a diagnostic. The waist-preserving two-chart construction in R1593 is a different physical output with a controlled error only under its stated hypothesis.

| End phase | Fine independent maximum $|\det S-K|$ | Fine maximum shape norm | End waist difference | End polar spread | End one-sided relative transverse Gram error |
|---|---:|---:|---:|---:|---:|
| 1 | .72354 | 2.39224 | .67538552 | .27572 | 2380.33 |
| .8 | .54371 | 1.86147 | .52768067 | .21566 | 1331.86 |

Both originals finished. Neither obtains the scalar tolerance. The axial calibration at zero has a one-sided numerical pole spread below $.0000043$ at this development resolution. Rounded numbers in the table do not certify the direction of a continuous extremum. The original noncommitted codazzi.json output digests, indexed by input, are

| Input | SHA-256 |
|---|---|
| terminal | 43c8769ae01b4ef1383790a108d3875681422b07b12ea38a4e21045ad4cfc5d5 |
| shorter | c79e16c5b817b26ff07ad40014eb5b380ba451bf194e22bfe383bbc045212126 |


## Directed physical dimensions and the three strong clocks

The [directed verifier](../scripts/r1593/hard_ovals.py) uses Python 3.12 and python-flint 0.8.0; it takes no arguments. Besides the complete rational meridian, its three separate $(C,b,M)$ inputs are $(23/10,1/100,48)$, $(7/3,1/100,64)$ and $(47/20,1/50,64)$. The initial native invocation [48558024582](https://github.com/Rogerhu12/math-research-public/actions/runs/48558024582) reached the arclength step after its polynomial enclosure but used the constant accessor on the conversion function. The [complete corrected invocation](https://github.com/Rogerhu12/math-research-public/actions/runs/48558399832) uses the Arb type's constant accessor and the unchanged original enclosing inputs. Replacing its two calls to `Z.pi()` by `I.pi()` recovers the complete first source. The resulting hard.json SHA-256 is 412d283ed06f544a2576f45612c4f0919f4973a29dbd75eece9d1d96b5ef54fe. The directed inequalities and all three hard ratios are in R1593. These three stronger clocks have no claimed global nonlinear solution.

## Matched short physical meridians

The independent [shooting and whole-cap source](../scripts/r1593/short_meridians.py) constructs a nonflat negative-curvature shoulder after the zero-curvature waist, followed by positive rolling curvature and a genuine open round polar piece. The real meridian variables are arclength $s$, tangent inclination $\phi$, radius $r$, height $z$, and two components $(R,M)$ of a linear shape perturbation. With $n=\cos\phi/r$ and meridian curvature $\ell$ they satisfy
$$
 (r_s,z_s,\phi_s)=(\sin\phi,\cos\phi,-\ell),\quad
 R_s=[jM+\sin\phi(1-\ell/n)R]/r,\qquad M_s=j\ell R/\cos\phi .
$$
This follows by linearizing Gauss and both Codazzi equations at the actual rotational shape on the given $g$, taking $R=r^2\delta n$, $M=r^2\delta m$. On the final open round patch $\ell=n$, the sole regular pole line is $M+R=0$. The shooting condition is therefore evaluated at a real positive radius. A numerical small value does not certify an exact root.

Run [48558022913](https://github.com/Rogerhu12/math-research-public/actions/runs/48558022913) completed both sets of 15 original windows with meridian curvature .85, 1.25, 1.65, 2.05 or 2.45 and terminal turn starting at 1.13, 1.26 or 1.36 radians. The positive rolling curvatures were 2.8 and 3.25 respectively. Each width scan used 13 starting lengths and a bracketed solve. All 15 windows in each group gave a match in the stated numerical tolerance. The first invocation then stopped at the callable derivative interface for the nonlinear latitude operator, before any nonlinear fit completed. The original log preserves each selected physical input and the count, but no individual numerical rows for the 14 unselected windows of either family.

The [continuation source](../scripts/r1593/short_continuation.py) uses exactly the two selected lengths .3087011467004917 and .32483060238511374, curvature 2.45, turn 1.36 radians, transition width .105. The prior 30 searches were not run again. The selected soft and firm initial sampled curvature-diameter products are 7.66215 and 8.83470, and half lengths are 2.01373 and 1.98281. At these numerical roots the complete fixed reference and sixth-harmonic clock were tested at eight positive fitting times and nineteen independent audit times. Both stages used a cubic time law, increasing from 7 radial/3 angular rows to 9 radial/5 angular rows. The independent spatial tests used 100-point pole integrals and both poles, and actual world checks used 640 meridian steps and 128 angles. With the full original budgets exhausted, the finest independent Gauss errors were 2.31021 and 2.56586 and the shape norms exceeded 6.15 and 6.17, respectively. Neither physical candidate meets the required whole metric or moving curvature target. The initial rotational calibration is separate.

The [two completed nonlinear outputs](https://github.com/Rogerhu12/math-research-public/actions/runs/48558411141) have matched.json SHA-256 values d25249e1a0db13eda48188725edfbfb9d8a71ee19a99ac00ec4a5827555d672a (soft) and ba3ca8cadeca8fccd39a5063eb133d0006b434b4b7b481c3b4830b668bd17ecf (firm). Both short scripts import the co-located whole_clock.py under the module name mirror: copy or symlink whole_clock.py to mirror.py in the working directory, set SCIENCE_INPUT to soft or firm, and run the appropriate script. The original shooting program's method spelling is retained to reproduce its reported stop; the continuation uses the required derivative interface.

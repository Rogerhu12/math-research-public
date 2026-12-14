# A third angular mode and a small flat inner marker

This is an input search, with an elementary local scaling calculation. It is not a large exact bending or a completed flat-end graft. The pure third-mode run is pinned to [source](https://github.com/Rogerhu12/math-research-public/blob/7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json).

## Which small-port restriction applies

The [inward flat-end construction R1235](../../visible-flex-larger-amplitude/results/R1235-an-inward-flat-end-on-the-oscillator-cap-gives-a-genuine-shape-change-for-one-closed-rotational-weld.md) already gives the exact marked-flat-disk mechanism. That argument is not reproved here. A tiny *inner marker disk* on a large active exterior is different from confining an entire moving patch inside a tiny fixed *outer mouth*. The latter displacement estimates do not bound the former disk's radius from below by reach. The existing thick radial completion already permits an inner flat radius .04 with reach .29. A separate handle restriction in R657 assumes the particular return handle of R655 and does not apply to a flat marker alone.

The actual issue is the cost of the complete transition, the nonlinear boundary return and the global fixed-metric solve.

## Local scaling and its limitation

On a fixed annulus $r_a\le s\le r_b$, write a height contribution as $\phi(s,\theta)$. For an integer $j\ge2$ put
$$
                 h_\eta(r,\theta)=\eta^j\phi(r/\eta,\theta).
$$
In Cartesian coordinates on the scaled annulus,
$$
 \|D^q h_\eta\|_\infty=\eta^{j-q}\|D^q\phi\|_\infty,\qquad q=0,1,2.
$$
This is the ordinary chain rule, including the angular factors because Cartesian differentiation is performed after a full planar dilation. Thus a **fixed finite** second-derivative cost of a normalized third mode is multiplied by $\eta$, whereas a second mode has no such gain. This statement neither bounds the donor's constant nor proves its nonlinear matching to a prescribed exterior.

For a smooth graph at an umbilic pole invariant under a rotation through $2\pi/3$, the quadratic Taylor part is radial and no first or second angular mode occurs. If its induced rotational metric has positive pole curvature $\kappa^2$ and the pole orientation is fixed, the quadratic part is $\kappa r^2/2$. Subtracting the rotational realization with the same pole metric removes this quadratic part. The first allowed nonradial Taylor term is
$$
             r^3(a\cos3\theta+b\sin3\theta).
$$
On a smooth small branch for which a phase $\pi/3$ exchanges its signs, any axis-mean coefficient is even in the amplitude. Its first possible change after the matched quadratic term is quartic in radius. These are Taylor and symmetry statements for the stated smooth local graph; they do not assert that an arbitrary $C^2$ immersion has this expansion. In particular one must still control the entire nonlinear mean field, rather than only its third harmonic.

A useful donor must have bounded reference curvature as well as a controlled bending field. The slope and the bending height have different scalings. The old enormous normalized mode constants are not silently discarded. No value of $\eta$, global graft or machine-representable completion has yet been certified.

## Regular pure third mode on a different closed reference

Use meridian arclength $t$, radius derivative $r_t=\cos\alpha$, and downward height derivative $z_t=-\sin\alpha$. For angular order $j$ the regular linear mode satisfies
$$
 u_t=\sin\alpha\, f,\qquad
 f_t=(j^2-1)\frac{\alpha_tu}{r\sin^2\alpha},\qquad
 w=\frac{rf+(j^2-1)u\cot\alpha}{j^2}.
$$
At the pole,
$$
 u\sim\frac{j\kappa}{j+1}t^{j+1},\quad f\sim jt^{j-1},\quad w\sim t^j .
$$
The source integrates regularized variables and shoots $u(\pi/2)=0$. Its exact linear second-form entries are
$$
 A=(j^2-1)\frac{u}{r^2\sin\alpha},\quad
 M=\frac{j^2-1}{j}\frac{u\cot\alpha-rf}{r^2},\quad
 N=-\frac{\alpha_t}{\sin\alpha/r}A .
$$
Their leading size is $j(j-1)t^{j-2}$ with signs $+,-,-$. Hence the regular third-mode polar coefficient is $6\,\text{cut}$ multiplying $\rho$, rather than the second mode's nonzero constant. The pole is isotropic. With pole mean correction $\mu$, its metric compatibility is
$$
                  2h_2/\text{cut}^2=2\kappa\mu+\mu^2 ;
$$
the squared third-mode coefficient is not subtracted from the constant pole equation.

The new meridian is an explicitly supplied nine-term trigonometric profile. A floating search selected it by its regular third-mode return and full linear curvature diagnostic, and the native run recomputes the shooting root at tighter ODE tolerance. Its approximate reference diameter is 2.078 and maximum reference principal curvature is 2.985. The linear amplitude suggested by the antipodal material test is approximately .281, but its formal linear focal ratio is about 1.453. Thus the linear trial does not satisfy the required thickness; the nonlinear calculation must actually improve it. The established single-mode affine obstruction is not being evaded by calling this trial a solution.

## The different waist reflection and a valid material diagnostic

For $j$ set
$$
 S_j=
 \begin{pmatrix}
 \cos(\pi/j)&\sin(\pi/j)&0\\
 \sin(\pi/j)&-\cos(\pi/j)&0\\
 0&0&-1
 \end{pmatrix}.
$$
The lower half is obtained from the upper half by $S_j$ and the material reflection $\theta\mapsto\pi/j-\theta$. The radial parities of harmonic number $n$ are exactly those in the previous construction, while the physical angular frequency is now $jn$. The same explicit waist Hermite projection uses this $S_j$ on all position and derivative jets.

When $j$ is odd, the cyclic symmetry and meridian reflection imply that the lower point at $\theta+\pi$ is the negative of the upper point at $\theta$. Indeed $(\pi/j-\pi)$ is an integer multiple of $2\pi/j$, and composing the two planar reflections gives the remaining half turn. Therefore the opposite material pair has chord length $2|F_{\rm upper}(t,\theta)|$. Comparing phases $0$ and $\pi/j$ gives the exact rigid-registration lower test
$$
 \delta_{\rm mat}\ \ge\
 \left||F_{\rm upper}(t,\pi/j)|-|F_{\rm upper}(t,0)|\right|.
$$
The new recovery code evaluates this test, instead of applying the old four-axis formula to a third-mode input. It still computes actual metric and principal curvature from integrated positions, including the waist correction.

A phase translation alone leaves the whole static image unchanged. No positive unmarked displacement is asserted for these computed spheres. The missing steps are a sufficiently large actual static input, its controlled flat-end replacement or direct construction with that end, and the all-time global geometry and fixed-input precision tests.

## Scope of the existing flat-grip theorem

The [twofold near-umbilic flat-grip construction](../../visible-flex-larger-amplitude/results/R1390-a-twofold-near-umbilic-polar-disk-with-a-genuine-flat-grip.md) has now been checked against the proposed local insertion. It proves actual local disks with a redesigned inner rotational metric and convergence of the outer Cauchy response, including its derivative on a boundary-input neighborhood. Its last section still requires a **genuine bounded right inverse for the full closed shoulder-and-cap return** before the small outer mismatch can be removed. It does not keep arbitrary prescribed outer two-jets exactly unchanged.

That theorem uses the even, pi-periodic Fourier class and a sufficiently small pole-anisotropy neighborhood. The present pure angular-three symmetry is a different class. The elementary r-cubed scaling established above neither extends its inverse theorem to that class nor supplies a full closed return. Even where a fourfold or twofold local theorem applies, small normalized insertion data alone do not pay the global matching equations. If the positive-curvature metric on the removed polar patch were required to stay unchanged, Gauss would itself prohibit replacing it by a flat patch; the contemplated design explicitly permits changing the inner static metric before it is frozen.

Accordingly the current numerical third-mode sphere is only an input search. A successful large static result would still need an applicable flat-end construction and a verified closed return, in addition to the already recorded actual-metric, tube and marked-chord tests. The existing marker-to-image-change argument is not repeated here.

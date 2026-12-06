# A complete positive outlet extends to a registered developable annulus

Use the outer d025-c040 disk in [the seven sign-changing disks](R940-seven-radial-metric-disks-with-angular-mean-curvature-cross-from-negative-to-positive-curvature-and-two-scaled-cuts-have-complete-normal-strips.md). Arclength and curvature below refer to the unscaled disk; the stationary-lid placement uses \(\lambda=2.5198036025709607\). There is an exact piecewise smooth \(C^2\) continuation on a single rotational metric across a prescribed positive-to-zero Gauss-curvature transition of width \(10^{-11}\), followed by an entire developable annulus of radial arclength **one**. The developed material labels are single-valued and regular on this annulus. Its maximum absolute principal curvature is below \(2.22\). The disk with the first .001 of total new radial width is embedded, has all ordered upper normal-ball comparisons through physical radius \(1.001\), and retains the diameter and clearance budgets of the hard components in the current placement. The long annulus is an immersion. The numerical full-width developments exceed the present hard-component diameter and clearance screens in the stationary-lid placement.

## Changing the actual radial metric

Use \(b=1.25,\ x=s-b,\ \delta=10^{-11}\). On \(0\le x\le\delta\) take
\[
 K(x)=K_b(1-x/\delta)^2(1+2x/\delta),\qquad P''=-KP
\]
with the actual old values of \(P,P'\) at \(b\). At the new right edge continue with \(P''=0\). In the old orthonormal polar frame write the shape matrix as \(\bigl(\begin{smallmatrix}n&m\\m&k\end{smallmatrix}\bigr)\). Solve
\[
 n=(K+m^2)/k,\qquad
 m_s=(2m\,m_u/k-(K+m^2)k_u/k^2-2P'm)/P,\quad
 k_s=(m_u+P'(n-k))/P.                                      \tag{1}
\]
The boundary values are \(m_b=c\sin2u,\ k_b=a+b_1\cos2u\), with \(a=Cw,\ b_1=c/w\). The following closed ranges follow from the actual directed outer radial block:
\[
\begin{split}
 &1.45099<P<1.45163,\quad 1.36108<P'<1.36112,\\
 &.81633<c<.81643,\quad .58120<a<.58149,\quad .56154<b_1<.56189,\\
 &0<K_b<.05,\qquad k_b>.017 .
\end{split}
\]
Here and in (1) \(b_1\) is the angular cosine coefficient, not the material radius \(b\).

For clarity a specific existence radius suffices. In the periodic Wiener norm \(\|f\|_\sigma=\sum_j|\hat f_j|e^{\sigma |j|}\) write \(D_\sigma f=\sum_j |j\hat f_j| e^{\sigma|j|}\). Begin at \(\sigma_0=.004\) and put \(W=(m-m_b,k-k_b)\), with the sum norm. On \(\|W\|_\sigma\le .001,\ \sigma\le .004\), the strict scalar bound \(a-1.009 b_1>.01\) gives \(\|1/k_b\|_\sigma<100\) by a Neumann series. A second such series gives \(\|1/k\|_\sigma<112\). Thus
\[
 \|m\|_\sigma<.83,\quad \|k\|_\sigma<1.16,\quad
 \|n\|_\sigma<83,\quad \|2m/k\|_\sigma<187,\quad
 \|(K+m^2)/k^2\|_\sigma<9300 .
\]
The scalar radial ODE and these initial ranges give \(P>1.44,\ |P'|<1.38\) on the prescribed transition. Using \(D_\sigma m_b<1.66,\ D_\sigma k_b<1.14\) in (1) gives
\[
 \|\partial_s W\|_\sigma\le 20000+10000(D_\sigma W_1+D_\sigma W_2).
\]
Apply this inequality first to the Fourier-Galerkin equations, projecting their entire right sides after taking products and divisions. Projection has norm at most one. For \(\sigma(s)=.004-10000x\) its derivative cancels the last term in the upper derivative of the weighted norm. Consequently \(\|W\|_{\sigma(s)}\le20000x\le2\,10^{-7}\), a strict bootstrap. All finite approximations exist to the attained time. On any smaller positive strip, termwise derivative estimates, uniform time equicontinuity and a diagonal subsequence give a solution of (1) with the original data. The passage through \(1/k\) is uniform by the strict bound above. In particular on the real circle
\[
 |m-m_b|,\ |k-k_b|\le2\,10^{-7},\qquad
 |m_u-m_b'|,\ |k_u-k_b'|<2\,10^{-5};
\]
the last inequality uses \(\sup j e^{-\sigma j}\le1/(e\sigma)\) and \(\sigma>.0039\).

For fixed \(0\le K\le K_b\), the frozen matrix with entries \(n=(K+m_b^2)/k_b,\ m_b,k_b\) is positive semidefinite and bounded above by the original positive outlet matrix. Replacing \(m_b,k_b\) by \(m,k\) changes its operator norm by less than .0006, by the displayed estimates and \(k,k_b>.017\). The true absolute curvature is below \(2.417\) throughout the transition. The original \(P,P',K,m,k,n\) match at \(x=0\), so (1) and the torsion-free moving frame give a genuine \(C^2\) extension. The seam at \(K=0\) likewise matches all six position derivatives. Periodicity of the material solution, zero curvature of the Gauss–Codazzi frame connection and the already developed incoming circle preserve its full Euclidean period. In particular integration of the connection produces actual single-valued positions, not just pointwise second forms.

## Exact physical and material development

At \(x=\delta\) freeze \(P,p=P'\) and denote the physical circle and its orthonormal material radial and azimuthal vectors by \(\gamma,E,T\). Define \(\beta=m/k,\ A=p(1+\beta^2)-\beta'\). The actual developed surface and the developing map of its flat material cone are
\[
 F=\gamma(u)+l(E(u)-\beta(u)T(u)),\qquad
 y=(r_0+l)e_{pu}-l\beta(u)e_{pu}^{\perp},\qquad r_0=P/p.
\]
Here \(e_\theta=(\cos\theta,\sin\theta)\) and the cone identifies angles differing by \(2\pi p\). The initial normal is constant along each generator. Indeed \(E_u=pT+PmN,\ T_u=-pE+PkN\), with \(m=\beta k\). In the two original tangent frames the radial and angular derivative columns of both displayed maps agree. Their determinant is \(P+lA\). For a fixed new material radius \(r=r_0+z\), \(l\ge0\) is uniquely determined by \(r^2=(r_0+l)^2+l^2\beta^2\), and \(l\le z\). The material angle is \(u-p^{-1}\arctan(l\beta/(r_0+l))\). Since the radial derivative at fixed \(u\) is positive and the determinant is positive as proved below, this map of a fixed circle has positive derivative. Its lift changes by \(2\pi\) in one circuit, so it is a diffeomorphism. All material dependences and derivatives are taken in this same registration.

For the incoming trigonometric data set \(v=\cos2u\). The numerator \(k_b^2(A_b+.09)\) is
\[
 (p+.09)(a+b_1v)^2+p c^2(1-v^2)-2c(av+b_1).
\]
Its quadratic coefficient is negative and its two endpoint values exceed .0280 and .0321, respectively. Also \(2.05k_b-k_b^2-m_b^2\) has positive quadratic coefficient and minimum over the entire real line greater than .00950. The directed source checks these inequalities on the entire radial input interval. In \(k^2(A+.1)=(p+.1)k^2+p m^2-m_u k+m k_u\), the just-proved \(C^1\) perturbation and \(|p-p(b)|<10^{-10}\) cost less than .001 in the numerator. The perturbation in \(2.05k-k^2-m^2\) also costs less than .001. Thus on the actual outgoing circle
\[
 A>-.1,\qquad k(1+\beta^2)<2.05,\qquad |\beta|<5.6 .
\]
The last estimate uses \(\max|m_b/k_b|=c/\sqrt{a^2-b_1^2}<5.5\) and \(k>.017\). For \(0\le z\le1\), \(P+lA>P-.1>1.35\). Comparing \(N_u=-Pk(\beta E+T)\) with the physical derivative columns gives the single nonzero principal curvature
\[
 \kappa(z,u)=\frac{Pk(1+\beta^2)}{P+lA}
 \ <2.05\frac{1.45}{1.45-.1}<2.21<2.22 .
\]
The radial metric here is exactly \(dz^2+(P+pz)^2d\phi^2\), with the material angle \(\phi\) just registered. Conjugated phase rotations therefore preserve the very same metric of the disk, the transition and the flat cone together. Reaching a stationary plane would require a new interface; merely prolonging these nonplanar generators keeps their normal image.

## A quantitative thick portion in the stationary-lid placement

Take the prescribed transition and enough of the following flat cone to make **total** added radial arclength \(\eta=.001\). Everywhere in the enlarged disk \(|S|<2.417\) and \(P'>0\). Each new point is within surface distance \(\eta\) of the old rim point at its own material angle. For material plane separations up to 1.403 the chord in \(P(\cos\phi,\sin\phi)\) gives intrinsic length at most \(1.403(1.001)\). The same radial-confinement and sine-kernel proof as on the old disk works at ordinary radius \(\rho=.3993\), since \(1.403(1.001)<(\pi+2\arccos(2.417\rho))/2.417\). Otherwise radial clipping to the old disk costs less than \(2(1.38)\eta\) in material-plane distance, leaving more than 1.4. Its old spatial chord exceeds .949, so the new chord exceeds .947. This proves embedding, the entire ordinary normal strip, and the all-phase short-chord comparison as in the preceding disk result.

For opposite centers take \(t=.399\). A first contact with at least one interior foot, using the preceding first-contact lemma at ordinary radius .3993, requires a chord at least \(4\sqrt2(.3993)/3>.75292\). After radial clipping it still exceeds .750. The old center distance at \(t=.399\) is then greater than .8594; the total movement is at most \(2(1+2.417t)\eta<.00394\). Concavity of the squared excess covers all smaller radii. Two boundary feet separated by at least .25 in the new material angle clip to the corresponding old rim at exactly the same angles, so their center distance is at least \(.80494-.00394>.798\).

For the remaining boundary angles, the material rotation from the generator foot satisfies \(|p(\phi-u)|\le .001(5.6)/(P/p)<.00531\). The new shape is obtained from the incoming rank-one shape by this angular conjugation and the scalar factor \(P/(P+lA)<1.00008\). The conjugation costs at most \(2(2.05)(.00531)<.022\) per entry. Including the change across the thin transition costs less than .023 in either entry compared with \(m_b,k_b\) at the foot. The incoming ratio \(.399|m_b|/(1-.399k_b)<.445\), and \(1-.399 k_b>.543\). Thus the angle of either signed boundary tangent from the local azimuthal tangent is below .45 radians (use the ratio \(1.00008(.445D+.399\, .023)/(D-.010)\) with \(D=1-.399k_b\)). The new azimuthal tangent changes direction at rate at most \(\sqrt{1.37^2+(1.46\cdot1.169)^2}<2.21\), using \(k_{\rm new}<1.169\). All triangular-integral tangent products for angle separation up to .25 are strictly positive, since \(2(.45)+.25(2.21)<\pi/2\). This finishes all opposite-center comparisons. The corresponding physical radius is \(\lambda(.399)>1.001\).

In the actual reflected physical placement a unit signed center moves at most \((\lambda+2.417)\eta\) on a newly added material segment. Thus the previous complete lower-lid comparison \(>.0119044\) leaves \(>.00696\) for all six orders on the full enlarged upper component. Enlarging its compulsory hard-ball hull increases the previous diameter \(<9.975922\) by less than \(2(\lambda+2.417)\eta\), giving **diameter below 9.986**. The original marked intercomponent witnesses remain on the surface. These bounds concern the indicated two hard components and the attached upper continuation. The global closed bridge, its metric and its qualifying material paths remain to be supplied.

## Actual finite-width fields

The [transport and ruled-development kernel](../scripts/r940_run_the_complete_positive_exit_to_a_flat_cone_and_develop_its_entire_ruled_annulus_in_the_original_material_labels.py) uses the original physical disk and radial uncertainties, solves (1) with \(\delta=.0005,.003,.012,.03\), and inverts each entire material circle by a bracketed scalar solve. For each width it saves the complete position, frame, second form and six spatial derivatives at 17 transition stations and 11 flat-cone radii with 768 azimuths. The smaller independent grids have 192 and 384 azimuths. Run 47658790516, job 146111295659, source 58f69f752dade7bb7090cb5645f38ea845262427, artifact 15990833991, SHA-256 c682b4264c8f2ffda1c77173c6d3cc64bbe6be3580d7dd0268d2ecda297afb22. A previous unconstrained Newton inversion failed the material-registration residual; its directed entrance constants were valid, and its outlying fields were discarded.

| transition width | minimum outlet \(P+lA\) at \(z=1\) | maximum outlet \(|\kappa|\) | 384-to-768 position difference across 11 radii |
|---:|---:|---:|---:|
| .0005 | 1.38485 | 1.19875 | \(1.21\,10^{-8}\) |
| .003 | 1.38800 | 1.19901 | \(2.49\,10^{-8}\) |
| .012 | 1.39933 | 1.19999 | \(3.66\,10^{-8}\) |
| .03 | 1.42096 | 1.20282 | \(7.62\,10^{-6}\) |

The .03 width shows materially worse resolution. At the largest outlet radius the all-phase lid clearance screen is around \(-2.03\) and the hard diameter enclosure rises to about 14. These screens prevent using this entire continuation in the old stationary-lid certificate. No full closed metric or far-pair certificate at radial width one follows from the local curvature and material registration.

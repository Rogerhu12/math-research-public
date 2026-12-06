# R470. A fourfold directional curvature chart on a whole overhanging positive polar disk

Let $g=dr^2+a(r)^2d\theta^2$, $0\le r\le R$, be a smooth rotational metric with a regular pole, $K=-a''/a>0$ on the closed disk, and $a'(R)>-1$. The coordinate $r$ points outward from the pole. In the radial and angular orthonormal frame let the positive second-form entries be $A,B,C$, and set
$$
 h=(A+C)/2,\qquad w=(A-C)/2-iB,\qquad
 \widehat w=e^{4i\theta}w,\qquad
 \widehat C=h-\Re\widehat w,\quad \widehat B=-\Im\widehat w .           \tag{1}
$$
For every smooth even $\pi/2$-periodic function $f$ with mean and $\cos(4\theta)$ coefficient zero, there is exactly one smooth positive $D_4$-symmetric Codazzi tensor on the disk with determinant $K$ and
$$
 \Pi_{\ge8}\widehat C(R,\cdot)=f .                                  \tag{2}
$$
The projection is in the Fourier basis $\cos(4j\theta)$. This supplies a regular whole-disk isometric immersion carrying the actual prescribed projected trace. The complete mixed row $\widehat B$, the mean of $\widehat C$, and its fourth cosine coefficient are outputs. The new point relative to [R371](R371-global-full-curvature-charts-on-positive-rotational-disks.md), Part II, is a globally solvable chart on the fourfold symmetry space, including $-1<a'(R)<0$. Its prescribed trace is invariant under a material quarter-turn of the physical tensor because the extra rotation of the polar frame is $2\theta$. The once-rotated chart in R371 preserves the half-turn space.

## Uniqueness and the linear inverse

Use the regular conformal coordinate $z$ of R371 and its global complex traceless coefficient $q$, with $w=e^{2i\theta}e^{-2\omega}q$ at the circular rim. Fourfold symmetry gives $q(iz)=-q(z)$ and the reflection gives conjugation symmetry. The projection in (1) has angular multiplier $e^{6i\theta}$ in the regular coordinate. For two solutions its difference is
$$
 \delta\widehat C=\Re\!\left[ Ue^{6i\theta}e^{-2\omega}\delta q\right],
 \qquad U=\frac{\overline{\widehat w_1}+\overline{\widehat w_2}}{h_1+h_2}-1 .
 \tag{3}
$$
For a tangent vector at a solution the coefficient is $U=\overline{\widehat w}/h-1$. Both lie in the open left half-plane because $K>0$. Both interior differences satisfy the same real Beltrami inequality as in R371, with leading ellipticity constant below one for each fixed pair or base solution.

The boundary sign argument of R371 applies with winding six. In detail, for a nonzero difference its similarity factor and an orientation-preserving circle reparametrization express the boundary trace as a positive weight times $\Re[e^{6i\beta}L(e^{i\beta})H(e^{i\beta})]$. Here $H$ is holomorphic, continuous to the circle and nonzero as a function, and $L$ is holomorphic and nonvanishing. Indeed after the similarity and Stoilow factorizations in R371 the remaining boundary multiplier has winding six by (3). Removing $e^{6i\beta}$ gives a periodic Hölder argument. Its harmonic-conjugate correction is precisely the nonvanishing factor $L$. The real part has all Fourier modes of order $<6$ zero. It is not identically zero since the holomorphic function has a zero at the origin. It has at least twelve alternating sign intervals: with at most ten sign changes a signed product of at most ten factors $\sin((\beta-\beta_j)/2)$, an even number of factors, is a trigonometric polynomial of degree at most five making the product with the real part nonnegative and positive on some interval. A constant works with no changes. The resulting nonzero integral contradicts orthogonality. The positive weight and the circle homeomorphism preserve alternation. A constant plus a fourth cosine has at most eight sign changes. Thus (2) is injective and the corresponding linearized kernel vanishes.

Use the interior and boundary Hölder spaces and the elliptic homotopy of R371. The unprojected real line condition is pointwise complementing by the same left-half-plane inequality; removing two output coefficients is finite rank. A parametrix on the full spaces can be symmetry-averaged since the boundary row (1), the bulk, and the homotopy intertwine the fourfold group. At the $\bar\partial$ endpoint take a symmetric particular solution for the bulk, then write the remaining projected real datum as a series in $\cos(4j\theta)$, $j\ge2$. Its holomorphic completion $G$ starts with $z^8$ and has real coefficients in the symmetric coordinate. Dividing by $z^6$ gives a holomorphic correction starting with $z^2$ with exponents $2\bmod 4$, precisely the required transformation law. The constant boundary scale and the sign are invertible. There is no holomorphic kernel. Consequently the projected operator has index zero throughout the homotopy and is invertible at every solution. Since $a'$ decreases from $1$ to a value greater than $-1$, the convex rotational reference with height derivative $\sqrt{1-a'^2}$ is regular. Its rim $\widehat C_{\rm ref}=h_0-X_0\cos(4\theta)$, $X_0=(A_0-C_0)/2$, has zero projection. The implicit function theorem gives openness along the path $\lambda f$ from the reference.

## Finite estimates and closure of the path

Along this path write the directional trace minus the reference as $\lambda f+\ell_0+\ell_4\cos(4\theta)$. On $0\le\theta\le\pi/4$ even periodicity gives
$$
 |f'(\theta)|\le\|f''\|_\infty\min(\theta,\pi/4-\theta),\qquad
 \sin(4\theta)\ge(8/\pi)\min(\theta,\pi/4-\theta).
$$
If $|\ell_4|>(\pi/32)\|f''\|_\infty$, the difference is strictly monotone on each of the eight reflected sectors and cannot alternate twelve times. A strict one-sign difference is also impossible. Hence
$$
 |\ell_4|\le(\pi/32)\|f''\|_\infty,\qquad
 |\ell_0|\le \|f\|_\infty+|\ell_4| .                                \tag{4}
$$
All derivatives of the entire directional boundary row of any fixed order are accordingly bounded on this path.

For the a priori curvature bound put $H=A+C$, and let $H_*$ be its maximum on one disk. If attained in the interior the Simons estimate of R371 gives $H_*^2\le\sup(4K-\Delta K/K)$. Suppose instead that it is attained at a boundary point. The directional maximum identity of R371 for arbitrary smooth rotation $\gamma(\theta)$, evaluated at $\gamma=2\theta$, reads
$$
 C H_r=K_r-\frac{a'(R)+2}{a(R)}(H_*^2-4K)
 -\frac{(\widehat A-\widehat C)\widehat B_\theta+
              2\widehat B\widehat C_\theta}{a(R)} .                  \tag{5}
$$
Here $\widehat A=h+\Re\widehat w$. The physical unrotated $C$ on the left is positive and $H_r\ge0$. This identity follows by differentiating Gauss and Codazzi at $H_\theta=0$ and inserting
$\Im(\overline w w_\theta)=\Im(\overline{\widehat w}\widehat w_\theta)-4|w|^2$.
The effective coefficient $(a'(R)+2)/a(R)$ is strictly positive.

Write $L_j$ for the bounds on $\|\partial_\theta^j\widehat C\|_\infty$ from (4), $j=1,2$. On the rim $E=\widehat C(H_*-\widehat C)-K\ge\widehat B^2$, with equality at the maximizing point, and $\|E''\|_\infty\le H_*L_2+2L_1^2$. The inequality $|E'|^2\le2\|E''\|_\infty E$ and differentiation at contact bound $|\widehat B_\theta|\le\sqrt{H_*L_2/2+L_1^2}$. At zero shear take second derivatives of $E-\widehat B^2$ at its zero minimum. Since $|\widehat A-\widehat C|,2|\widehat B|\le H_*$, (5) gives
$$
 \frac{a'(R)+2}{a(R)}(H_*^2-4K)
 \le (K_r)_++\frac{H_*}{a(R)}
            \left(\sqrt{H_*L_2/2+L_1^2}+L_1\right) .                \tag{6}
$$
The right side grows strictly subquadratically, so $H_*$ is bounded in terms of the fixed metric and datum along the complete homotopy. The least eigenvalue is at least $\min K/H_*$. These two bounds give uniform ellipticity.

For compactness, the exact target change on a collar is $(X,Y)\mapsto(X-\sqrt{K+X^2+Y^2},Y)$ after the smooth rotation by $4\theta$ of the traceless coefficient. Its Jacobian determinant $1-X/\sqrt{K+X^2+Y^2}$ is bounded away from zero on the compact tensor range. The complete real boundary datum with its derivative bounds from (4) can be extended through this collar, exactly as in R371. Reflection there gives the uniform $W^{1,p}$ and Hölder control for $p>2$ near two; in the pole chart one uses the unrotated $q$. The resulting Hölder coefficients and complementing real boundary condition give $C^{1,\nu}$ estimates and differentiated higher-order estimates on each fixed smooth metric, as in the last two paragraphs of R371 Part II. The change of angle from $\theta$ to $2\theta$ in that argument has bounded smooth derivatives on the collar and changes none of its ellipticity hypotheses. The compactness limit has the positive eigenvalue margin and realizes the limiting datum. This closes the homotopy through $\lambda=1$. Gauss and Codazzi on a regular simply connected metric disk yield the asserted isometric immersion.

## Applying the chart to the positive portion of a return

Consider a true lower collar cut at a strictly positive-$K$ circle with $w_L>0$ and $0<u_L<1$, using conformal time increasing toward the desired upper pole. A whole positive upper metric with those exact intrinsic jets can be specified without a terminal length equation. Use the decreasing variable $u$ and choose $k(u)>0$ on $-1<u\le u_L$. Near $u_L$ copy the smooth actual lower positive germ (the inverse is legitimate since $u_\tau=-k<0$). Near the upper pole copy the regular radial germ from [R466](R466-quantitative-full-angular-curvature-data-on-a-regular-positive-polar-disk.md), with any smooth strictly positive interpolation in between. Then
$$
 \frac{d\log w}{du}=-\frac{u}{k(u)},\qquad w(u_L)=w_L .
$$
The upper polar scale is determined by this integration. The meridian distance is the integral of $w|du|/k$ and is finite near the pole by the regular germ. The outward material slope at the lower opening of this upper disk is $-u_L>-1$. Therefore this entire chosen metric satisfies the theorem, including the circle at which $u=0$.

Use the inward shape entries $(S,P,Q)=w\,\mathrm{II}$ at the lower circle. In outward upper-cap coordinates the mixed entry is $-P/w_L$ when the angular labels agree and the ambient orientation is chosen to retain the positive second form. Thus the scaled physical direction in (2) is
$$
 D=\frac{S+Q}{2}-\frac{S-Q}{2}\cos(4\theta)+P\sin(4\theta),\qquad
 S=(P^2+k)/Q .
$$
For any actual smooth positive donor use $f=\Pi_{\ge8}(D/w_L)$. The projected equality now holds on a true entire upper immersion. At this one port it remains to match $\widehat B$ as a whole function and the two deleted coefficients of $\widehat C$. Equality of those outputs fixes $\widehat A$ by Gauss and $\widehat C>0$, hence the full shape, after which the angular frame and position match up to one rigid motion as in [R462](R462-the-positive-central-band-between-two-independent-polar-caps.md). The theorem gives a priori bounded shape, whose bound depends on the data. Numerical reach, embeddedness of the whole developed surface, and the target displacement must still be certified for a matched object. A negative-$K$ lower circle with an instantaneous change of $k$ is only trial data until a genuine smooth transition to positive curvature is established.

## A genuine common positive opening with the long gripped lower disk

The transition of [R468](R468-the-gripped-shoulder-excludes-every-matched-positive-polar-cap-from-its-witness-ball.md) gives an actual instance of the previous construction. Fix the gripped lower disk near the limiting [R464 shoulder](R464-a-longer-gripped-negative-shoulder-with-oblique-displacement-above-03434.md), then take the terminal transition to the positive value $k_L=.025$. R468 proves analyticity of the fixed incoming angular traces and existence of the radially smooth short connection with an angular strip estimate uniform in the time derivatives of $k$. Its complete exit traces converge in a smaller strip to the incoming traces. Thus the true positive cut, its frame, its period and its directional function are all defined before choosing the upper metric.

The transition can keep the maximum absolute principal curvature on the entire lower disk below $4.88$. At the limiting negative end $k_-=-[y/(1+x^2)]^2$ in R464 notation. At its stated $T$, $x_0=\sqrt{5/12}>.6454$, $y_0=119/600$, $.990<\cos T<.991$ and $\sin T>.140$ by the alternating Taylor bounds. Therefore $x(T)>.6454\cdot.990+(119/600)\cdot.140$ and $y(T)<(119/600)\cdot.991-.6454\cdot.140$, yielding $|k_-|<.0056$. This strict bound persists in the fixed sufficiently close gripped disk. At fixed $Q,P,w$ only the radial shape entry varies during the switch. Its maximum physical change is less than
$$
 \frac{.025+.0056}{.179\cdot1.879}<.092 .
$$
Indeed $Q>.179$ and $w>1.879$ at this true end, and the physical operator norm changes by at most the absolute change of that diagonal entry. The original lower shape bound is $4.78$. Choose a smooth transition between the continued old germ and the constant $.025$ using a cutoff between zero and one. The variation of the old germ and of $Q,P,w$ is arbitrarily small for a sufficiently thin layer, leaving $4.78+.092<4.88$ strictly. The embedded lower disk retains its flat grip, and R468 proves exterior witness distance $>.343$ on it.

Choose any smooth positive upper metric as in the preceding section, copying the genuine now-positive lower germ. Apply (2) to its actual physical $D/w_L$. This gives **two genuine regular disks with identical metric germs and the entire projected directional curvature matched** on one actual strictly positive circle. Their angular frames and positions have not yet been identified there. The outstanding curvature outputs are the whole $\widehat B$ and the two low $\widehat C$ coefficients. If all three agree, R468 gives distance $>.346$ from the same witness to the whole upper disk and $>.343$ on the complete joined image. This construction supplies the two realizations and the exact single projected row prior to attempting the remaining matching. The pointwise $4.88$ bound just proved is for the lower realization.

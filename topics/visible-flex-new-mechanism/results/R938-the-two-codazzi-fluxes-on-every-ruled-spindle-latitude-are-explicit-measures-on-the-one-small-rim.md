# The two Codazzi fluxes of the widened spindle are explicit measures on its small receiving rim

**Exact result for the true ruled part.** On the widened nonrotational spindle, every angular moment of the terminal conormal-curvature data can be evaluated on the small circle at the start of the rulings. This needs the two shape entries on that circle and one marked change of angle. Neither derivatives of the inverse azimuth nor derivatives of the small-rim shape occur. In particular the formulas account for the whole angular phase in the two end terms of the [weak Codazzi criterion](R938-the-convex-hull-of-the-gauss-and-curvature-conditions-decides-relaxed-codazzi-feasibility-between-the-two-spindle-rims.md).

Let the small rim have circumferential coefficient $P_0$ and material angle $\alpha$. Use outward arclength, from the polar core toward the wider ring, with unit radial tangent $T_0$, unit angular tangent $e_0$, outward normal $N$, and positive $dN$ convention. Write $\ell_0=\langle dN(e_0),e_0\rangle>0$, $m_0=\langle dN(e_0),T_0\rangle$, $\beta=m_0/\ell_0$. At the end of the short true taper the derivative of the circumference coefficient is $v_0>0$. On the flat conical region this derivative stays constant. At any wider circumferential coefficient $P$ put $a=P_0/P$ and set
$$
 b=\frac{1-a^2}{a+\sqrt{1+\beta^2(1-a^2)}},\qquad
 \gamma=\arctan\frac{-\beta b}{a+b},\qquad
 u(\alpha)=\alpha+\gamma/v_0 .
$$
Here $b$ is the ruling distance divided by the developed radius $P/v_0$. The true nonfocal and degree-one properties on every such circle through $P=.75$ were proved for [this spindle and its taper](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md).

Let $T,e$ be the corresponding outward radial and angular tangents on the wider circle and $\ell,m$ the outward $dN$ shape entries there. Then
$$
 \begin{aligned}
 P\ell\,du&=P_0\sqrt{\ell_0^2+(1-a^2)m_0^2}\,d\alpha,\\
 P^2 m\,du&=P_0^2m_0\,d\alpha. \tag{1}
 \end{aligned}
$$
These are equalities of signed measures at the corresponding labels, including their common change of variable. They are independent of rigid registration in space provided the marked coordinate and the same normal convention are used.

In fact the straight generators have direction $T_0-\beta e_0$, and $N$ is constant along each generator. The orthonormal frame at its intersection with the wider circle rotates in the same tangent plane by the developed polar angle:
$$
 e=\cos\gamma\, e_0-\sin\gamma\,T_0,\qquad
 T=\cos\gamma\,T_0+\sin\gamma\,e_0,\qquad
 N_\alpha=P_0(m_0 T_0+\ell_0 e_0).
$$
The polar coordinates of the developed endpoint give $\cos\gamma=a+b$, $\sin\gamma=-\beta b$. In particular $\beta\cos\gamma+\sin\gamma=a\beta$ and $\cos\gamma-\beta\sin\gamma=a+(1+\beta^2)b=\sqrt{1+\beta^2(1-a^2)}$. Pairing $N_\alpha$ with $e,T$, using $u_\alpha>0$, proves (1). At the small rim $a=1$, $b=0$, so all quantities reduce to their original traces.

For the bridge, the increasing meridian points **toward** the pole, reversing $T$ in (1). The second fundamental form $N\cdot d^2X$ has the opposite sign to $dN$. With the original increasing angular label, these two signs give the following boundary fluxes for every integer $k$:
$$
 \begin{aligned}
 \widehat Z_k(P)&=-P_0\left\langle \sqrt{\ell_0^2+(1-a^2)m_0^2}
                  \exp[-ik u(\alpha)]\right\rangle_{\alpha},\\
 \widehat V_k(P)&=P_0^2\left\langle m_0\exp[-ik u(\alpha)]\right\rangle_{\alpha}.
 \tag{2}
 \end{aligned}
$$
The angular means use $d\alpha/(2\pi)$. At $k=0$ the mixed flux is constant with radius. The mean latitude flux obeys
$$
 \frac{d(-\widehat Z_0)}{dP}=
 \left(\frac{P_0}{P}\right)^3
 \left\langle \frac{m_0^2}{\sqrt{\ell_0^2+(1-a^2)m_0^2}}\right\rangle_{\alpha}.
$$
It increases strictly whenever the true small rim carries nonzero shear on an open arc. The original spindle has $\beta\ne0$ in the interior of its first quadrant, and the rigorous taper error there is smaller than the shear at $\alpha=\pi/4$. Thus the basic bound from the rim's Gauss-image length can be sharpened at each actual receiving radius. In the registered two-mirror family the odd frequencies vanish. For even $k$ the first line of (2) is real and the second is purely imaginary.

For the source with $h=.94$, $S=.35$, $a_b=.6$, the original small-rim formulas use $y=\sin^2\alpha$, $v_b=.8$, $d^2=1-a_b^2 y$, $b_0^2=1-h^2a_b^2 y$. Its angular entry is
$$
 \ell_{\rm disk}=
 \frac{b_0}{Shd}\frac{v_b^2 y}{d^2}
 +\frac{hd}{S b_0}\frac{1-y}{d^2}.
$$
The shear follows from
$$
 \frac{m_{\rm disk}}{\ell_{\rm disk}}=
 -\frac{(1-h^2)v_b\sin\alpha\cos\alpha}
 {h^2(1-a_b^2y)^2+v_b^2(1-h^2)y}.
$$
The [published $2^{-38}$ transition estimates](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md) give $|\ell_0-\ell_{\rm disk}|<.00005$ and $|m_0-m_{\rm disk}|<.00002$. They give an interval method for (2) by enclosing $u(\alpha)$ along with the two densities, using the same angle throughout each cell. A broader analytic constraint for the zero mode follows from the positive-core pinching estimate and the small-rim Gauss-image length. This calculation concerns the whole exact right donor; it places no restrictions on how the free bridge is parametrized away from its hard ends.

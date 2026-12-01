# Rotational and non-axisymmetric Cauchy data on a fitted curved waist wall

Let the frozen material metric on one curved wall be $ds^2+f(s)^2du^2$, with $s$ its true meridian arclength and $2\pi$ the true angular period. If $v$ is the chart parameter, $ds=\sqrt{E}\,dv$ and $f=\sqrt G$. The following identities apply to each separately fitted wall.

## Rotational data

For $X=(f\cos u,f\sin u,z)$, the metric equations give $z_s^2=W=1-f_s^2$. On an interval with $W>0$, either fixed sign gives an exact local meridian by integrating $z_s$. Its two principal curvatures have absolute values $\sqrt W/f$ and $|K|f/\sqrt W$, with $K=-f_{ss}/f$. In particular, the curvature ceiling also restricts small positive values of $W$ on elliptic parts. Differentiation gives $W_v=K G_v$. An interval computation of $W$ can therefore intersect a direct enclosure with its midpoint value plus the directed range of $K G_v$ times the signed displacement from the midpoint. A certified negative $W$ at even one positive-curvature point excludes a rotational immersion covering that same entire elliptic part. This test does not exclude non-axisymmetric realizations.

## Non-axisymmetric Cauchy data

At a prescribed latitude $s_0$, let $T(u)$ be a smooth periodic curve of unit sphere tangents with zero angular mean and constant speed $|T_u|=k>|f_s(s_0)|$. Put $A=T_u/k$, $B=T\times A$, $a=f_s(s_0)/k$, and choose one sign for $b=\pm\sqrt{1-a^2}$. Define
$$
\gamma_u=f(s_0)T,\qquad e=-a A+b B,\qquad n=e\times T=a B+b A .
$$
The zero mean closes the physical space curve. Its two Cauchy tangent vectors $e$ and $fT$ give precisely the meridian, mixed and latitude entries of the fixed metric. Since $T_u\cdot e=-f_s$, the prescribed radial derivative of $f$ agrees as well. In the orthonormal material frame the latitude curvature is $c=T_u\cdot n/f=kb/f$, everywhere of the chosen strict sign. The torsion coefficient is $m=e_u\cdot n/f$. The scalar Gauss equation fixes the meridian curvature at the circle as $(K+m^2)/c$. Thus the Gauss–Codazzi system can start without dividing by a vanishing latitude curvature at any material angle.

One explicit input is
$$
 T(\xi)=\bigl(-\sin\xi\cos(\alpha\sin k_0\xi),\ \cos\xi\cos(\alpha\sin k_0\xi),\ \sin(\alpha\sin k_0\xi)\bigr)
$$
with integer $k_0\ge2$, reparameterized by its own spherical arclength to period $2\pi$. The horizontal mean is zero by rotation through $2\pi/k_0$. Reflection in $\xi$ cancels the vertical mean with the arclength weight. At $\alpha=0$ the resulting space circle is round. Choosing nonzero $\alpha$ changes the actual boundary shape, not the frozen material metric.

The position producer `3f95_strong_waist_rich_curved_nonaxis_cauchy.py` samples the initial ring, propagates the mixed and latitude second forms and the full three-dimensional moving frame, then saves the actual Fourier/Hermite Cartesian position. An independent grid differentiates this saved position and compares all three first-form entries to the original fitted target. The source accepts a radial starting latitude, a signed orientation on each curved sheet and several distinct end latitudes. Interval conclusions for one reference are never transferred to a different reconstructed reference. A finite numerical shot remains a bounded band until its own interval verification and complete closure have been obtained.

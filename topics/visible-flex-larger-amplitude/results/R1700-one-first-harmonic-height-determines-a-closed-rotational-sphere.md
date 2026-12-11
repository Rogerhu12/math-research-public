# R1700. One first-harmonic height determines the entire embedded rotational sphere

Let $F$ be a spatial $C^2$ embedding of a closed two-pole sphere with intrinsic metric
$$
             ds^2+r(s)^2du^2,\qquad |p|<1,\quad p=r_s
$$
on the regular meridian, $r>0$ of class $C^2$ there, and $u$ of period $2\pi$. Suppose just **one** height $f=F\cdot h$ in a fixed unit direction satisfies
$$
                  f=a(s)+b(s)\cos u+c(s)\sin u .                      \tag{1}
$$
Then the entire registered embedding is a surface of revolution with the material angular action induced by ambient rotations. The axis need not coincide with $h$. No such embedding on a torus with this strict derivative bound and one height (1) is possible, even allowing a fixed shift on closing the meridian. There is no assumption that $r_{ss}$ is nonzero at a turning radius.

In particular on a sphere with $|p|<1$ in the interior and $\sup(p^2+r r_{ss})<4$, just **one finite angular height** forces rotation by [R1676](R1676-single-circle-rigidity-from-finite-angular-height.md). For a real analytic immersion satisfying the polar hypotheses of [R1698](R1698-angular-rational-functions-on-a-closed-rotational-metric-cannot-carry-a-moving-complex-pole.md) and also embedded, one angular rational height suffices under the same bounds. In the torus case $|p|<1$ and $\max(p^2+r r_{ss})\le3$ exclude every finite angular height by [R1687](R1687-a-real-periodic-equation-for-mixed-travelling-modes-on-rotational-tori.md). These implications put no angular cutoff on either of the two transverse coordinates.

Use the frame $E=F_s,\ T=F_u/r,\ N=E\times T$, its second form entries $l,m,n$ and the three projections
$$
                      e=E\cdot h,\qquad t=T\cdot h,\qquad w=N\cdot h .
$$
The divergence theorem gives $\int w\,dA=0$ on the closed surface. At an extremum of height the absolute value of $w$ is one. Thus $w$ takes both signs on the regular part.

For example the original reference sphere in [R1678](R1678-a-thick-high-mode-sphere-and-a-macroscopic-four-frequency-motion.md) satisfies both strict bounds, as checked in its final section. On its exact **rotational** metric an embedding breaking the circle action requires infinite angular spectrum in every spatial direction. A finite spectral approximation of increasing order could still converge to such an embedding. The finite-amplitude movie in R1678 has a different first form from the rotational reference and this comparison does not identify the two.

## A circle with both signs

First suppose some latitude contains both signs of $w$. Then a whole open band has this property. [Sister R150](../../visible-flex-exact-nearby/results/R150-alternative-transverse-first-harmonic-rotational-collars.md) gives a true rotational band. Recall the argument. Since $w^2=1-e^2-t^2$ has degree at most two, the two required zeros must both be double in $w^2$. Factoring on the circle shows $w$ itself has degree one, because $w$ is $C^1$ at each simple zero of its signed square root. The three entries of the covariant Hessian of $f$ are of degree at most one and vanish at both zeros, so each is a constant multiple of $w$ on the circle. Thus the second form is rotation invariant. Integration of the frame equations realizes the shifts as a single circle action by rigid motions, with single winding because of embedding.

On this band $B=b-i c$ is a fixed nonzero complex multiple of $r$. In fact $h$ cannot be axial because otherwise $w$ is constant on each parallel. The angular offset of the spatial circles is fixed by $F_s\perp F_u$. With prime denoting $d/dx$ for $dx=ds/r$, the top harmonic integral of R1676, following the [complex integral in the R150 supplement](../../visible-flex-exact-nearby/results/R150-supplement-highest-harmonic-first-integral-and-turning-circle-seed.md), is
$$
                         [r^2(B'-pB)^2:B'^2-B^2].
$$
On a component of $B\ne0$ the pair cannot vanish simultaneously since $|p|<1$. Its projective value is constant and is zero on the band. Hence $B/r$ is the same constant on the whole component. No interior endpoint is possible, so this holds on the whole regular meridian, lifting a torus to its cover when necessary.

The first-order frequency of the height equation now gives
$$
          -(1-p^2)a_{ss}-p r_{ss} a_s=0,\qquad
                 a_s=d\sqrt{1-p^2}
$$
with a single constant $d$. This follows by polarizing $\det_g\nabla^2 f+K|\nabla f|^2=K$ between the radial term and $r e^{iu}$. Since the band is already a physical surface of revolution, its continuation with that same axis and signed axial speed $\pm\sqrt{1-p^2}$ has exactly this height everywhere.

To check that no other horizontal development is possible, let $w_*$ denote the vertical normal component of this continued model, with the frames matched on the open band. We have $w^2=w_*^2$ from the height gradient. On each parallel $w_*$ is an affine first harmonic with nonzero oscillatory amplitude $|B|\sqrt{1-p^2}/r$. If it has two simple zeros the $C^1$ condition fixes the relative sign through both. If it has a double zero its complement on the circle is connected, as it is when there is no zero. Thus $w=\pm w_*$ with one sign on each parallel. This sign is locally constant in $s$ by evaluation at an angle with $w_*\ne0$. The full Hessian identity therefore gives the same second form as the model off the zeros, and everywhere by continuity. Matching the frame on the open band proves global agreement.

## A whole parallel of vertical tangent planes

Otherwise no circle has both signs. The continuous mean of $w$ takes both signs, and its zero set consists precisely of parallels with $w\equiv0$. Choose such a parallel $s_0$ accumulated by parallels with $w$ nonzero somewhere. This allows an entire intervening interval on which $w$ vanishes.

There $e^2+t^2=1$ and
$$
                      e_u=p t,\qquad t_u=-p e .
$$
These follow by projecting the frame equations since $w=0$. Periodicity of this unit pair and $|p|<1$ force $p=0$. Then $t$ is constant with zero mean, so $t=0$ and $E=\sigma h$ for one sign $\sigma$. The parallel is a simple closed planar curve of speed $r_0=r(s_0)$. It remains to prove that it is a circle. Angular constancy of its normal curvature $n_0$ has not been assumed.

Choose $s_i\to s_0$ on one side and numbers $\tau_i>0$ such that
$$
           \|w(s_i,\cdot)\|_\infty=\tau_i
            =\max_{s\ \text{between}\ s_0,\ s_i}\|w(s,\cdot)\|_\infty .
$$
Such points exist by taking maxima on shrinking intervals. Since $t_s=mw$, at $s_i$ one has $\|t\|_\infty\le C|s_i-s_0|\tau_i=o(\tau_i)$. Thus $t_u=o(\tau_i)$ uniformly by (1). Also $e-\sigma=O(\tau_i^2)$ by the unit frame identity. From
$$
                      r n w=t_u+p e
$$
we have $p(s_i)=O(\tau_i)$. Along a subsequence let $p(s_i)/\tau_i\to d_0$. At the same time
$$
   w^2/\tau_i^2 =
    -2\sigma(e-\sigma)/\tau_i^2
      -(e-\sigma)^2/\tau_i^2-t^2/\tau_i^2
           \longrightarrow L(u)
$$
uniformly after subselection, because only the first term survives and it belongs to a bounded set of the three-dimensional space in (1). The limit is a nonnegative affine first harmonic of supremum one. Squaring the frame equation gives
$$
                        r_0^2 n_0(u)^2 L(u)=d_0^2 .                    \tag{2}
$$
If $d_0=0$, continuity and density of $\{L>0\}$ force $n_0=0$ identically, impossible for a closed planar curve at $p=0$. Thus $L$ is positive and $n_0$ is nonzero with one sign. This limit argument places no condition on the relative vanishing rates of $p,w$ and uses no third spatial derivative.

## Planar closure fixes the circle

The signed planar curvature is $n_0$ up to an overall sign since $T_u=r_0 n_0 N$ and $E=\sigma h$. Orient the curve positively. Its tangent angle $\theta$ is strictly increasing and changes by $2\pi$ by the total turning theorem for simple regular plane curves. If $L$ were nonconstant, (2) would give a radius of curvature $R(\theta)=1/|n_0|$ with exactly one maximum and one minimum, strictly monotone between them. This function is $C^1$ by (2) and the regular change of angle. Closure gives $\int R(\theta)e^{i\theta}\,d\theta=0$, hence $\int R' e^{i\theta}\,d\theta=0$ as well. But an affine linear function of $(\cos\theta,\sin\theta)$ vanishing at the two extremal angles has opposite strict signs on the intervening arcs. Choose its sign to agree with $R'$. Its integral against $R'$ is strictly positive, contradicting the two first moments and $\int R'=0$.

Consequently $n_0$ is constant. The parallel is a circle of radius $r_0$ covered once with its arclength angle. Together with $E=\sigma h$ this is a full circular first jet relative to $h$. The stationary-radius propagation in R1676 now forces the entire immersion to be the registered surface of revolution.

In both cases the sphere conclusion extends to the two pole images by continuity. On the lifted torus the axial derivative of the model has constant strict sign since $|p|<1$, so no return with any angular shift can close. The condition on $p$ is used both to propagate the projective integral and to analyze a whole circle with $w=0$. A planar start with $|p|=1$ at a regular latitude requires a separate argument.

# R1688. A support-plane argument and a sharp height bound on a closed torus at spatial C²

## Result and scope

Use a rotational metric $ds^2+r(s)^2du^2$, with $u$ of period $2\pi$, $r>0$ periodic and $C^2$, and allow a constant angular shift in the meridian identification. Write $p=r_s$. Suppose a full meridian has just two open intervals $A,B$, separated by two points, as follows.

* On $A$, $p$ decreases from $1$ to $-1$ with $p_s<0$.
* On $B$, $p$ increases from $-1$ to $1$ with $p_s>0$.

Let $q=\sqrt{1-p^2}$ and $H_I=\int_I q\,ds$. No order of vanishing is imposed at the two transition circles. In particular no nonzero curvature derivative is required.

**Theorem.** Every spatial $C^2$ isometric embedding of this torus satisfies
$$
                              H_A\le H_B .                              \tag{1}
$$
The full positive region $A$ and its two boundary circles are a surface of revolution with the given material angle. If $H_A=H_B$, the angular shift in the identification must vanish modulo $2\pi$, and every such embedding on the whole torus is the same up to a single ambient isometry, with material positions fixed. There is a nonnegative integral defect on $B$ controlled by $H_B-H_A$.

In particular the metric of a torus of revolution with a $C^2$ simple closed convex meridian of everywhere positive curvature in the open radial half-plane admits no exact motion of the requested kind, even at spatial $C^2$. Indeed the two intervals are the outside and inside arcs between horizontal tangent points, and both heights are the vertical separation of those points. The assertion still applies if the curvature vanishes at the horizontal tangent points alone. There is no reach or Fourier assumption. The conclusion on a registration remains valid if a fixed metric of a proposed motion is recognized in these coordinates by one fixed material change of variables.

The smooth, clean sign-change case has a classical rigidity and height-matching theory. See [Han and Lin, On the isometric embedding of torus in R³, Theorems 1.2 and 2.3](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2008/0015/0002/MAA-2008-0015-0002-a006.pdf) for the Nirenberg theorem and its application, and the [earlier comparison for a circular tube](../../visible-flex-new-mechanism/results/R938-a-nontight-torus-with-asymmetric-closed-fibers-has-a-whole-thick-motion-and-a-material-and-hausdorff-gap.md). The proof below uses the mixed curvature integral on the positive side and an elementary inequality for the whole physical map on the negative side. It does not continue a hyperbolic initial-value problem past a degenerate rim or assume the target acquires extra derivatives. The inner estimate itself will use only two averaged inequalities, even for nonisometric maps. Total positive curvature $4\pi$ alone does not give rigidity of general metrics, as illustrated by [Ghomi, Qiu, Raffaelli and Zhang](https://arxiv.org/abs/2611.17269). The result also differs from [R1687](R1687-a-real-periodic-equation-for-mixed-travelling-modes-on-rotational-tori.md), whose spectral test does not require two strict sign intervals.

## Every positive point is supported

Orient the embedding $F$ by the exterior unit normal $N$ of its bounded solid. Let $h=-N\cdot\nabla^2 F$ denote the second form with positive sign on a round sphere. For $K=-p_s/r$, the total integral of $K$ on $A$ is exactly $4\pi$. The intrinsic formula also holds at this regularity by the weak Gauss equation with continuous second form.

Almost every direction is a regular value of $N$ by the equal-dimensional $C^1$ Sard theorem. In each such direction a farthest supporting plane touches the surface at an outward normal of that direction. The height maximum has nonsingular Hessian there, so the point is in $A$. If any point of $A$ failed to maximize height in its own outward normal, this failure would persist on a small open neighborhood, whose normal image contains an open set since $K>0$. Every regular direction there would have at least two preimages in $A$. This contradicts the area formula and the integral $4\pi$. Thus every point of $A$ is supported, and the same holds on its closure by continuity. In particular $h$ is positive definite on $A$. For any origin in the interior of the convex hull the support function $\rho=(F-O)\cdot N$ has a fixed positive lower bound there.

## The seam has zero angular normal curvature

At either boundary circle let $T$ be its unit tangent. We claim
$$
                             h(T,\cdot)=0 .                            \tag{2}
$$
Suppose $h(T,T)>0$ at some point. Take the tangent support plane as the horizontal plane, the origin at the point, the positive vertical pointing outward and the $x$ direction along $T$. The surface is the graph of a $C^2$ function $z=f(x,y)\le0$ with zero first jet and $f_{xx}<0$ nearby. Write the seam as $y=\psi(x)$, $\psi'(0)=0$, taking $y> \psi(x)$ on the negative side. By the implicit function theorem $f_x=0$ on a $C^1$ graph $x=X(y)$, $X(0)=0$. For all sufficiently small $y>0$ this graph is strictly on the negative side since $\psi(X(y))=o(y)$. Consequently
$$
    g(y)=f(X(y),y),\qquad g'=f_y,\qquad
    g''=f_{yy}-f_{xy}^2/f_{xx}=\det(D^2 f)/f_{xx}>0 .
$$
This contradicts $g\le0$ and $g(0)=g'(0)=0$. Semidefiniteness by continuity from $A$ proves (2). This argument uses strict sign on the interior without dividing by $K$ at the seam.

## All angular translations of the positive part are ambient rotations

On $A$ fix any angular shift and denote the shifted form by $\widehat h$. The metric, area measure and $K$ are unchanged. The intrinsic cofactor $C=(\operatorname{tr}\widehat h)g^{-1}-\widehat h^{\sharp\sharp}$ is divergence free in distributions by contracted Codazzi. These weak identities follow by commuting frame derivatives, or by local smooth approximation of the immersion in $C^2$, since the induced metrics converge in $C^1$ and the second forms uniformly. At each seam $C$ vanishes on the conormal by (2).

For $w=|F-O|^2/2$ one has $\nabla^2w=g-\rho h$. Integrating against $C$ gives
$$
        \int_A \operatorname{tr}\widehat h\,dA
               =\int_A \rho\,(C:h)\,dA.                               \tag{3}
$$
To justify the boundary passage, use a cutoff vanishing within distance $\epsilon$ of the rims, equal to one outside distance $2\epsilon$, with derivative bounded by a fixed multiple of $1/\epsilon$. Only $C(ds,\cdot)$ occurs against this derivative and tends uniformly to zero. Compactly supported $C^1$ vector tests are allowed by approximation. The same formula with $h$ itself gives $\int_A \operatorname{tr} h\,dA=\int_A 2\rho K\,dA$.

The two trace integrals are equal by translation. Pointwise $C:h\ge2K$, with equality only if $h=\widehat h$. In fact the positive eigenvalues of $\widehat h^{-1}h$ have product one, and $C:h$ equals $K$ times their sum. The strict lower bound on $\rho$ gives equality everywhere. This applies to every shift.

On the connected region $A$ the full first and second forms now agree with those of each shifted parametrization. Align a single frame and a point. Integrating the continuous frame equations along paths gives a unique proper ambient isometry for each shift. The isometries form a continuous circle action. They fix a point by averaging one orbit, and their rotational part has one axis, since a nontrivial connected abelian subgroup of $SO(3)$ consists of rotations around a common axis. A nontrivial kernel is impossible by injectivity. Thus after choosing the axis and angular origin the angular parameter runs at unit speed. Orthogonality $F_s\cdot F_u=0$ makes the angular offset constant. The radius is $r$ and the axial speed is $q>0$ in absolute value on the interior of $A$, so the reference height change is precisely $H_A$. The boundary traces follow by continuity. In particular the two circular centers lie on the same axis.

## The entire complementary annulus

Orient the unit axial vector $e$ from the starting center of $B=[0,S]$ to its ending center. These centers have separation $H_A$. Angular brackets below mean normalized angular average. Use the real Hilbert space of vector-valued functions on the angular circle with squared norm $\langle |V|^2\rangle$. Let $\Pi$ be orthogonal projection onto order one, including both sines and cosines in all three coordinates. Set
$$
                 a(s)=\|\Pi F(s,\cdot)\|,\qquad
                 Z(s)=\langle e\cdot F(s,\cdot)\rangle .
$$
The endpoint traces give $a(0)=r(0),a(S)=r(S)$ even with different angular phases, and $Z(S)-Z(0)=H_A$. The following argument works for **any** $C^1$ annulus with these endpoint norms and with
$$
               \langle|F_s|^2\rangle\le1,\qquad
               \langle|F_u|^2\rangle\le r^2 .
$$
In this generality replace $H_A$ throughout by its actual mean height difference. We have $a\le r$ by the derivative norm of the first harmonic. Moreover $a$ is Lipschitz and
$$
              a_s^2+Z_s^2\le\|\Pi F_s\|^2+Z_s^2\le1                 \tag{4}
$$
almost everywhere by orthogonality.

Clip $p$ to $[-1+\delta,1-\delta]$, writing $p_\delta$ for the result, $q_\delta=\sqrt{1-p_\delta^2}$ and $w_\delta=p_\delta/q_\delta$. Then $w_\delta$ is nondecreasing. Integration by parts gives the exact identity
$$
\begin{split}
 \int_B \frac{1-p_\delta p}{q_\delta}\,ds-H_A
  &=
     \int_B\frac{1-p_\delta a_s-q_\delta Z_s}{q_\delta}\,ds
        +\int_B (w_\delta)_s(r-a)\,ds .                              \tag{5}
\end{split}
$$
Both integrands on the right are nonnegative. The integrand on the left is bounded by $q_\delta\le1$ and tends to $q$ in the interior. Fatou's lemma gives
$$
 H_B-H_A\ \ge\
        \int_B\frac{1-p a_s-q Z_s}{q}\,ds+
        \int_B\frac{p_s}{q^3}(r-a)\,ds \ \ge\ 0 .                     \tag{6}
$$
The first numerator dominates $((a_s-p)^2+(Z_s-q)^2)/2$ by (4). The weights can blow up arbitrarily rapidly at either end. The clipping proof avoids any assumed decay rate of $r-a$ there.

If equality holds then $a=r$ throughout and $Z_s=q$ almost everywhere. Formula (4) is saturated. Since $a=r>0$, equality for the derivative of the norm gives $\Pi F_s=(p/r)\Pi F$. Orthogonality forces $F_s=\Pi F_s+q e$, with $e$ regarded as a constant angular vector. These formulas extend by continuity. Thus
$$
                 F(s,u)=c_0+e\int_0^s q(\sigma)\,d\sigma+r(s)V(u),
$$
where $V$ is the first harmonic of the initial ring divided by its radius and $c_0$ is its center. That ring fixes the entire angular registration. No residual twist can be introduced on returning to the other end of $A$. This proves the theorem.

## Consequences for a common metric

The proof of equality on $B$ also works if $p_s\ge0$ on $B$ and $|p|<1$ on its interior, provided the initial and terminal ring data have already been obtained. Indeed $a_s=p$ follows from the first term of (6), and one endpoint fixes the integration constant. The weaker two averaged tests do not impose pointwise shear. No unexamined higher angular component can supply the missing displacement in the equality case.

If $H_B>H_A$, the inequality alone does not settle existence. If approximate first forms are used, the support step for the outer part cannot be justified by a pointwise metric-error estimate alone. In particular (1) by itself is not a quantitative exclusion of all nearby metrics. The height bound instead identifies which of the two sides must be changed to seek genuine flexibility without the strict sign-change assumptions of smooth rigidity theory.

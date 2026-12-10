# A separating spatial asymptotic seam with a nonzero resonant coefficient

**R638.** Apply [the variable-torsion criterion](R637-variable-torsion-and-one-stationary-side.md) with any fixed integer $m\ge2$. A positive variable torsion is allowed in the construction below. The curve is the graph of a single-valued smooth function on a planar Jordan curve. Both the normal of the surface ribbon and its transverse tangent give the zero Seifert framing. The true signed curvature changes sign. At a specified inflection the scalar needed in the variable-torsion resonance test is strictly negative. The fixed side of the local isometric bending can consequently be closed off by a fixed smooth disk. This is a one-boundary result for the moving patch.

## A plane curve with the three required positive moments

Orient the plane conventionally and write $J(x,y)=(-y,x)$. Take
$$
 p(t)=(3+\sin t)(\cos(3\cos t),\ \sin(3\cos t)),\qquad 0\le t\le2\pi.
$$
Its polar radius recovers $\sin t$, and the single-valued argument in $[-3,3]\subset(-\pi,\pi)$ recovers $\cos t$. The velocity never vanishes. This is a smooth simple closed curve. With $s=\sin t$,
$$
 \det(p,p')=-3(3+s)^2s,\qquad
 \det(p',p'')=-3D(s),\quad D(s)=3+3s+s^3(9(3+s)^2-2).
$$
Here $D(-1)<0<D(0)$, and $D'(s)=3+s^2[9(3+s)(9+5s)-6]>0$ on $[-1,0]$. Let $s_0$ be that unique root and choose $t_0$ with $\sin t_0=s_0,\cos t_0>0$. This is a simple signed curvature zero.

Define $V(t)=(p'_x,p'_y,\det(p,p'))$. The origin belongs to the *interior* of the convex hull of its values. To prove this, suppose a nonzero linear functional $a\cdot p'+c\det(p,p')$ were everywhere nonnegative. Its integral and the negative signed area $\int\det(p,p')=-18\pi$ force $c\le0$. If $c=0$, the nonnegative function has integral zero, so that the Jordan curve would lie on a line. If $c<0$, there would exist $C\in\mathbb R^2$ with $\det(p-C,p')\le0$ everywhere. The admissible set of centers $C$ is closed convex and invariant under reflection about the $x$-axis, since reflection of the curve reverses the curve orientation. There would therefore be an admissible $C=(X,0)$. At $\sin t=-1$, $p=(2,0),p'=(0,6)$, forcing $X\ge2$. At $\sin t=-1/2,\cos t=\sqrt3/2$, $\det(p,p')>0$ and $p_y'<0$. Indeed $p_y'=(\sqrt3/2)\sin(3\sqrt3/2)+(15/4)\cos(3\sqrt3/2)<\sqrt3/2-15/8<0$. This contradicts $\det(p-C,p')=\det(p,p')-X p_y'\le0$.

There are finitely many values $V(t_i)$, all outside a neighborhood of $t_0$, with zero in the interior of their convex hull. For example, separate each unit linear functional strictly by a value of $V$, move any sample equal to $t_0$ a short distance while preserving strictness, and take a finite subcover of the unit sphere. Replace each sample by $\int\psi_i V$ for a sufficiently narrow nonnegative smooth unit-mass bump $\psi_i$ about $t_i$. Their positive cone remains all of $\mathbb R^3$. Choose a positive smooth $\lambda_*$ on the circle that equals $1+(t-t_0)^2$ near $t_0$. Write $-\int\lambda_*V$ as a nonnegative linear combination of the bump moments. Adding that combination of bumps gives a single fixed $\lambda>0$ for which
$$
 \int\lambda p'=0,\qquad \int\lambda\det(p,p')=0,\qquad
 \lambda(t_0)=1,\quad\lambda'(t_0)=0,\quad\lambda''(t_0)=2 .
$$

## An exact nonplanar graph, its true torsion, and the inflection test

Put $w(t_0)=0,\ w'=\lambda Jp'$. Choose a scalar $h(t_0)=0,\ h'=w\cdot p'$. Both primitives are periodic. For the second, integration by parts gives $\int h'=-\int w'\cdot p=\int\lambda\det(p,p')=0$. Let $\Gamma=(p,h)$, $T=\Gamma'/|\Gamma'|$,
$B=(-w,1)/\sqrt{1+|w|^2}$, and $N=B\times T$. The support plane with this normal contains $\Gamma'$ and $\Gamma''$, since $w'\cdot p'=0$. A direct cross product gives the stronger identity
$$
 B\times B'=\frac{\lambda}{1+|w|^2}\Gamma',\qquad
 B_\ell=-\tau N,\quad \tau=\frac{\lambda}{1+|w|^2}>0
$$
with $\ell$ physical arclength. In particular $T_\ell=kN$, $N_\ell=-kT+\tau B$. At all regular points $h''=w\cdot p''$, hence
$\Gamma'\times\Gamma''=\det(p',p'')(-w,1)$. The signed $k$ has the same simple zero and sign change as $\det(p',p'')$. These formulas hold smoothly through the inflection.

Write $q=(\log\tau)_\ell$. At $t_0$, $w=0,\lambda'=0,\ |\Gamma'|=|p'|$. Therefore $q=0$ and
$$
 q_\ell=\frac{\lambda''}{\lambda |p'|^2}-2\lambda^2,\qquad
 -\frac{\tau^2}{2}-\frac{q_\ell}{4}+\frac{q^2}{8}
       =-\frac{\lambda''}{4\lambda |p'|^2}
       =-\frac1{2|p'(t_0)|^2}<0 .
$$
Multiplying the whole $\lambda$ by any fixed $\epsilon>0$ keeps the three zero moments, keeps the strict last value exactly, and scales $w,h$ by $\epsilon$. Thus one may take a spatial seam arbitrarily close in every fixed $C^k$ norm to this plane curve while retaining a positive true torsion and the same nondegeneracy test. For each fixed $\epsilon$, the two signs of $k/\tau$ also allow $\int kH/\tau\,d\ell=0$ with smooth $H>0$. The separate variable-torsion resonance proof supplies the other moment involving $H$.

## Actual disk attachment and its scope

Since $B_z>0$, the ribbon framing $N=B\times T$ makes an acute angle with the blackboard normal $e_z\times T$. The plane projection is embedded, so its blackboard push-off has linking number zero. The knot itself is an unknot by vertical interpolation to $p$; this is an isotopy throughout, since the projection stays injective.

Every sufficiently small reference collar with the displayed seam frame is a smooth graph over a plane annular neighborhood of $p$. This follows because the vertical component of its normal is positive on the seam, the lifted seam is one-to-one over a Jordan curve, and compactness gives a common width. The new one-sided resonant construction can be used on either side of this collar. If its stationary side is the inside, extend that fixed graph smoothly by multiplying its height by a cutoff in a slightly smaller inner collar and taking zero farther inside. The resulting closed-off side is an embedded disk and agrees with every member on an open collar. In fact the entire small family still projects injectively on the collar, by compactness, transversality and the common embedded projection of the seam. The projections of the interiors of the two half-collars lie on opposite sides of the plane Jordan curve, so the filled disk cannot meet the moving part. In the stationary-inside choice the common disk can have diameter arbitrarily close to the full diameter: projection onto the seam along the coordinate lines moves any point of the remaining thin band by at most its intrinsic width. If the stationary side is the outside, the analogous exterior graph can instead form part of a fixed enclosing cap with the interior left for the moving domain. Thus there is an actual separable stationary attachment for this spatial seam. A compatible filling of the moving side, its quantitative displacement, and the complete reach bound still require proof.

The three-dimensional graph construction and the inflection scalar here are given by integrals and finite positive linear algebra. The polar form of $p$ is motivated by Kovaleva's asymptotic-curve example as discussed by Ghomi and Raffaelli, [*Topology of closed asymptotic curves on negatively curved surfaces*](https://ghomi.math.gatech.edu/Papers/asymptotic.pdf), 2025, Example 4.1. The present height is constructed independently and only the elementary formulas above are used.

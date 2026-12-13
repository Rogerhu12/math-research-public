# The second and fourth harmonics needed for a large displacement on a planar waist

**Proved.** Let a centrally symmetric convex planar waist have length $2\pi$ and strictly positive curvature, with radius of curvature $W(\eta)$ at outward normal angle $\eta$. Suppose it is on a closed embedded surface of diameter $D$ and reach at least $r=D/10$, and the waist is a geodesic. Suppose two radial distances from the center differ by at least $3r$. This last condition is the one needed to obtain the movement in the question from the change of length of an opposed waist chord, as in the [registration bound](R940-the-whole-shift-amplitude-between-two-diameters-on-each-material-parallel.md).

Choose a direction $\gamma$ of *minimum* radial distance. For $j=2,4$ put
$$
           C_j=\frac2\pi\int_0^\pi W(\eta)\cos(j(\eta-\gamma))\,d\eta.
$$
Then
$$
          C_2\ge\frac8{8+\pi}>.718,\qquad
          C_4\ge\frac{4(4-16/(3\sqrt3))}{8+\pi}>.3305.
$$
In the case of two perpendicular symmetry axes, if the marked distances on those axes differ by at least $3r$, choose $\gamma$ along the shorter one. The bounds then improve to
$$
                          C_2>.894,\qquad C_4>.418.
$$
These last two conclusions are valid even if that axis does not minimize the radial distance among all directions.

For example, in the [fixed-input shooting calculation](../notes/R940-matching-the-positive-ramp-and-the-pole-as-one-boundary-problem-at-the-fifteen-percent-waist.md), $W$ is expanded from the *long* axis. The coefficients in that convention would need to pass below $-.894$ and above $.418$ respectively. They are currently $-.66275$ and approximately $-.049803$. An enlargement by those same marks therefore requires a change of sign and an increase exceeding $.4678$ in the fourth harmonic, independently of the meridian profile. This gives a constraint for choosing new inputs. It does not cap the motion witnessed on other parallels or by other kinds of alignment tests.

## From radial distances to moments

The curvature of the geodesic is bounded by $1/r$, so $v=W-r\ge0$. This follows directly by putting tangent balls on the two sides at each point at radii approaching $r$ and comparing second derivatives along the geodesic. The function $W$ has period $\pi$. Use the positive measure $d\nu=v(\eta)\,d\eta/2$ on one period of normal angles. Its mass is
$$
                  \mu=\pi(1-r)/2.
$$
The support value $h(\alpha)$ relative to the center satisfies
$$
              h(\alpha)=r+\int |\sin(\eta-\alpha)|\,d\nu .
$$
Indeed the projections onto the chosen axis change monotonically from $h$ to $-h$ as the outward normal turns through a half circle beginning in direction $\alpha$. The derivative is $-W\sin(\eta-\alpha)$ on this half circle.

The maximum and minimum of the support values equal the maximum and minimum radial distances. They are the radii of the smallest containing and largest contained disks centered at the symmetry center. At a point of minimum radius the outward normal is radial. For two symmetry axes each corresponding support value equals the radial distance on that axis by reflection and strict convexity.

Let $r+x,r+y$ be the respective long and short support values, using the extrema in the general case or the marked axes in the orthogonal case. Thus $x-y\ge3r$ and $y=\int|\sin(\eta-\gamma)|\,d\nu$. By the diameter and the moment formula,
$$
               x\le4r,\qquad x\le\mu,\qquad y\le\min(r,\mu-3r).
$$
Write $S=|\sin(\eta-\gamma)|$ and $C=|\cos(\eta-\gamma)|$. Then
$$
         1-\cos(2(\eta-\gamma))=2S^2\le 2S,\qquad
         1-\cos(4(\eta-\gamma))=8S^2 C^2\le\frac{16}{3\sqrt3}S .
$$
For the corresponding constant $k$ we have $\pi C_j/4\ge\mu-k\min(r,\mu-3r)$. This last expression decreases up to $r=\pi/(8+\pi)$ and increases thereafter. At that point $\mu=4r$, proving the general bounds.

## Two orthogonal directions

Now $x=\int C\,d\nu$. The following pointwise inequalities exploit both moments at once.
$$
\begin{aligned}
 1000(1-2S^2)&\ge447+553 C-1509 S,\\
 1000(1-8S^2 C^2)&\ge209+791 C-2835 S .
\end{aligned}
$$
For $S>0$ put $z=S/(1+C)$, so $0<z\le1$. For the first inequality divide the difference by $S$ and multiply by $1+z^2$. The result is
$$
                P_2(z)=(1509+553z)(1+z^2)-4000z .
$$
At $.795$ its value exceeds $.22$ and its derivative has absolute value less than one. On $[0,1]$ its second derivative is at least $3018$. The quadratic lower estimate is strictly positive.

For the second inequality divide the difference by $S$ and multiply by $(1+z^2)^3$. This gives
$$
          P_4(z)=(2835+791z)(1+z^2)^3-16000z(1-z^2)^2 .
$$
For completeness, on writing $w=z-61/200$ the constant coefficient exceeds $2.7$, the linear coefficient has absolute value less than $4$, and the quadratic coefficient exceeds $41248$. The absolute values for degrees three through seven are bounded by $33921,7535,6894,4524,791$, respectively, by expansion. Thus $|w|\le .7$ gives $P_4(z)\ge2.7-4|w|+10000w^2>0$. At $S=0$ both original inequalities hold with equality.

On integrating, the two lower bounds for $1000\pi C_j/4$ are
$$
 \begin{aligned}
     447\mu+553x-1509y&\ge447\mu+703r>447\pi/2,\\
     209\mu+791x-2835y&\ge209\mu+329r>209\pi/2 .
 \end{aligned}
$$
Here we used $x\ge3r+y$, $y\le r$ and $r>0$. This proves the claimed orthogonal estimates.

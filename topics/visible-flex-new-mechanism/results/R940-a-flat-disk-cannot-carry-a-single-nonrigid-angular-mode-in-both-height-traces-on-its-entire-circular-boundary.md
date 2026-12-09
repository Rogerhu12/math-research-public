# A flat disk cannot carry a single nonrigid angular mode in both height traces on its entire circular boundary

Let $F$ be a $C^2$ isometric immersion of a Euclidean disk $D_R$ into three-space. For a fixed unit vector $e$, put $w=e\cdot F$. In the disk's actual Cartesian material coordinates the Levi-Civita symbols vanish, so $D^2w=(e\cdot N)\mathrm{II}$ and $\det D^2w=0$ by Gauss. The same conclusion applies to any $C^2$ scalar function satisfying that determinant equation. The area formula for the $C^1$ map $\nabla w$ gives $|\nabla w(D_R)|=0$. Its boundary loop has winding number zero about every point outside this compact image. The loop also has vanishing algebraic area, by Stokes or smooth approximation in $C^2$. For a $C^2$ function given up to the disk boundary, one may first take interior circles, mollify there, and then pass to the outer circle. These statements allow self-overlap and a freely bending outer ring.

Subtract an affine function. Suppose both height traces on the outer circle contain only the same angular frequency $n\ge2$. The two phases are independent. Write
$$
w=Ae^{in\theta}+\overline A e^{-in\theta},\qquad
w_\rho=Be^{in\theta}+\overline B e^{-in\theta}
$$
at radius $R$. Then $A=B=0$. Indeed the complex gradient trace is
$$
v=e^{i\theta}(w_\rho+i w_\theta/R)=c_+e^{i(n+1)\theta}+c_-e^{i(1-n)\theta},
\qquad c_+=B-nA/R,\quad c_-=\overline B+n\overline A/R .
$$
When $|c_+|\ne|c_-|$ the larger coefficient gives the winding about zero by a straight homotopy. This winding is $n+1$ or $1-n$ and persists throughout an open disk about zero disjoint from the boundary loop. By degree this disk lies in the gradient image, a contradiction. For equal coefficient magnitudes the algebraic area is $\pi[(n+1)|c_+|^2+(1-n)|c_-|^2]=2\pi|c_+|^2$. Its vanishing forces both coefficients zero and hence $A=B=0$. Tilting or translating an affine plane amounts to adding back one affine function.

## Consequence for a frozen rotating reference

Use the [certified rotating reference](R940-the-frozen-elliptic-target-has-one-exact-thick-closed-revolution-sphere-and-a-separate-nonround-physical-realization-problem.md) with meridian coordinate $l$ increasing from the cylindrical rim toward the flat disk. Write $F_0=C(l)e_\rho+Y(l)e_y$, $p=C'$, $t=Y'>0$ up to the first flat polar latitude, and $p^2+t^2=1$. Consider a family of exact isometric immersions of this *same material metric*, differentiable at zero in $C^2$. Suppose, after subtracting a single ambient infinitesimal rigid motion, its full rim position and meridian Cauchy data have only one angular mode $n\ge2$. This hypothesis is on both physical data along the entire waist. In particular the rim stays in its plane for the usual circle-to-ellipse first variation, with its cylinder direction fixed.

On the whole nonflat reference annulus write one of the two real Fourier components of the variation as
$$
V=-nU(l)\cos(n\theta)e_\rho+U(l)\sin(n\theta)e_\theta+Z(l)\cos(n\theta)e_y .
$$
The other component has sine and cosine exchanged, equivalently the same formula after an angular translation. The first coefficient follows from $\delta G_{\theta\theta}=0$. The two remaining strain equations give
$$
CU'+(n^2-1)pU=ntZ,\qquad t Z'=npU'.
$$
On $t>0$ the first-order system is regular and separates by Fourier modes, including across any sign changes of $K$. Thus zero initial data in any other nonrigid mode stay zero. The angular mean obeys an axial translation and an axial rotation, which are rigid. A rigid equatorial tilt or translation is included in the initial normalization.

Inside the flat disk, the first variation of the horizontal position is an infinitesimal Euclidean rigid motion, by the flat Killing equation. The vertical variation $w=\partial_a(e_y\cdot F_a)|_{a=0}$ has $\det D^2 w=0$ on this *whole disk*. Indeed the exact height of each $F_a$ has that equation, the reference height is constant, and dividing the Hessian by $a$ and taking its uniform limit preserves the determinant equation. The two traces of $w$ at the flat frontier lie in the same two-dimensional angular frequency, with the harmless choice of sign between $l$ and the planar radius. Hence the disk result forces $Z=Z'=0$ there, and the tangential flat Killing equation gives $U=0$ there.

At the nonflat side of this frontier the frozen reference obeys $p=-1+qh^4$ with $q>0$, where $h$ is the remaining meridian distance up to a fixed positive scale. Consequently $t\asymp h^2$ and $K=O(h^3)$. Put $W=U'/t$. The preceding first-order equations imply
$$
W'=(n^2-1)K U/t^3,\qquad W=Z'/(np).
$$
Thus $W\to0$ at the flat frontier. On a one-sided interval of length $h$, $|U|\le c h^3\sup|W|$ by integrating $U'=tW$. At each intermediate distance $v$ the same bound holds with $v^3$, and $|K|/t^3=O(v^{-3})$. Integrating the equation for $W$ therefore gives $\sup|W|\le c' h\sup|W|$. For sufficiently small $h$, $W=U=Z=0$ on an open interval, then on the full annulus by ordinary uniqueness. This contradicts a nonzero waist mode.

This excludes a differentiable one-mode departure of an exact frozen-metric family from the rotating reference, even when the entire flat disk is free in space. It leaves the finite-amplitude nonround boundary-value problem open. General nonplanar developable disks can have many interacting angular modes. The actual 131-step nonround input and its higher-frequency physical continuation are separate from this infinitesimal branch. No quantitative near-isometry lower bound follows here.

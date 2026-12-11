# R1750. A single fourth transverse jet excludes the finite heading corrections of a moving dihedral waist

Consider the actual fixed metric of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md). Use its original $x,q$, its numbers $B,L,e,p_0$ and $h=e^{-2B f}$. Write
$$
              c=3e/2,\quad S=\sin 2q,\quad C=\cos 2q,\quad U=1+c^2 S^2 .
$$
For any one putative realization assume the waist is in the horizontal plane with upward transverse conormal, with
$$
       F_x(0,q)=L e_3.
$$
Assume smooth one-sided jets to the orders used below, for example $C^5$. Let $p$ be the longitude correction of the horizontal projection of $F_q$, i.e. its argument is $q+\pi/2+p(x,q)$.

There is **no** such realization if the longitude satisfies
$$
        p(x,q)=\arctan(c h(x) w(q)) + R(x,q)
$$
with either of the following nontrivial amplitudes:
$$
       w=\lambda\sin 2q,\quad 0<|\lambda|<1,\qquad\text{or}\qquad
       w=\lambda\cos 2q,\quad 0<|\lambda|\le 1 ,
$$
provided just $R(0,\cdot)$ and $\partial_x^4 R(0,\cdot)$ are periodic entire functions of complex $q$. All other functions, including the vertical tangent and center motion, can be free. In particular any trigonometric polynomials at these two orders qualify regardless of how the coefficients depend on time. This tests a **single** intermediate stage without restrictions at any other stage or at the poles.

The claim includes every genuine intermediate positive axial amplitude of the [R1613 finite heading family](../notes/2026-12-10-r1613-moving-four-physical-waist-chords.md) when the above waist conditions hold, regardless of its free angular modes or fitted marks. It does not include the cases $\lambda=\pm1$ in the sine family. There the two exact endpoints already exist. It also does not exclude general analytic data extending only to a narrow strip in angular coordinates.

## The forced fourth-order equation

Let $T=F_q(0,q)/\sqrt U$ and $N$ its planar positive quarter-turn. Write $k=1+p_q(0,q)$, so $T'=kN$ with the prime denoting angular differentiation. The real analytic $k$ has mean one, thus is nonzero on a dense open set. The reference has
$$
       F_{xx}(0,q)=F_{xxx}(0,q)=0,\quad
       F_{xxxx}(0,q)=3B p_0(e_r-3e(\cos^3q,-\sin^3q,0)).
$$
Indeed $r=1+Bp_0x^4/8+O(x^6)$, $a=rh=1-3Bp_0x^4/8+O(x^6)$ and the perturbing height vanishes to order seven. These formulas here refer to the **reference**.

In the other realization $F_{xx}$ has zero tangential part at zero by the shared connection. Its normal component is zero by the Gauss equation because $K=0$, $F_{xq}=0$ and the angular normal curvature is nonzero on the dense set. This gives $F_{xx}=0$ throughout the waist. Differentiating Gauss once uses $K_x=0$ by R1600. The lower terms vanish since the pure transverse and mixed entries are zero, and the derivative of the normal in the transverse direction is zero. This gives zero normal component of $F_{xxx}$. Its tangential components vanish by twice differentiating the $xx,xq$ Gram entries and using $F_{xxq}=0$. Thus both zero jets are forced.

Write $F_{xxxx}=A T+D N$ on the waist. The vertical component vanishes by the third derivative of the longitudinal Gram entry. The mixed entry differentiated three times now gives the same $A$ as in the reference, since $F_{xxxq}=0$. The angular tangent of the reference is $e_\theta-c S e_r$, so
$$
                   A=\frac{6B p_0 c^2 S C}{\sqrt U}.
$$
Let $M(q)=\partial_x^4\sqrt{g_{qq}}(0,q)$, a fixed real analytic function which is a trigonometric polynomial divided by $\sqrt U$, by the reference jets. Differentiate the transverse fourth jet in $q$. Its components are the fourth changes of speed and direction of the angular tangent because the lower positive transverse derivatives of that tangent vanish. This gives
$$
     D=\frac{A'-M}{k},\qquad
     \sqrt U\,\partial_x^4p(0,q)=D'+k A.                               \tag{1}
$$
The formula holds on the open set $k\ne0$. It uses no continuation of the unknown surface to complex coordinates.

## Moving the singularity away from that of the prescribed metric

The assumed heading gives
$$
 k=1+\frac{c w'}{1+c^2 w^2}+R_q(0,q),\qquad
 \partial_x^4 p(0,q)=\frac{-12B p_0 c w}{1+c^2 w^2}+\partial_x^4 R(0,q)
$$
because $h^{(4)}(0)=-12Bp_0$ and the three lower positive derivatives vanish. Continue the two explicit sides of (1) to a simple zero of $1+c^2 w^2$. Such complex zeros exist and $w,w'$ are nonzero there. In the sine case $U=1-1/\lambda^2\ne0$, and in the cosine case $U=1+c^2+1/\lambda^2>0$ there. Continue along a path avoiding the isolated singularities and zeros of $k$, using a single branch of the square root near the endpoint. Thus $k$ has a simple pole but $D'$ is regular. Division by $k$ and passage to the endpoint in (1) require
$$
             -2 w/w'=c^2 S C/U .                                      \tag{2}
$$
In the sine case this says $-S/C=c^2 SC/U$, implying $1+c^2=0$. In the cosine case it says $C/S=c^2 S C/U$, implying $1=0$. Neither is possible.

In particular a heading of the form
$$
   \arctan\{ch(\cos\phi\,\sin2q-\sigma\sin\phi\,\cos2q)\}+R
$$
with $0<|\sigma|\le1$ cannot pass $\phi=\pi/2$ in that correction class. At $\sigma=0$ one can test any strictly intermediate nonzero cosine. The obstruction distinguishes finite separated corrections from an unrestricted exact angular reconstruction. It is silent on whether a sequence of growing angular orders can converge under the whole geometric conditions.

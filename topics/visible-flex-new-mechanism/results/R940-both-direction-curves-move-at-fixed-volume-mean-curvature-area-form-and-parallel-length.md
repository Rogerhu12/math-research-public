# Changing both angular profiles gives a common area form and every parallel length on a thick closed torus

**Proved.** There is a different smooth motion with one closed material torus and
$$
 D_0<2.583,\qquad \inf\operatorname{reach}\ge .2584,\qquad
       \delta_{\rm mat}>.79,\qquad \delta_{\rm E}>0
$$
with both displacements at the final time. Throughout the motion the following are fixed:

* the actual area form at **every** material point,
* the first fundamental form on an entire plane-metric annulus, $.996\le r\le1$,
* the angular length element on every material parallel, also outside the annulus,
* the enclosed volume and total mean curvature.

The remaining error is an explicit shear. It is large for this physical choice. The motion starts at a curved cone band and varies the physical direction curve as well as its angular phase. The band by itself still forces the prescribed material amplitude after **any** exact isometric replacement of the return within the same diameter and reach bounds.

## A genuine shape parameter at fixed length and fixed total geodesic curvature

Use the frame $G,T,N$ of the [flat-annulus construction](./R940-a-flat-annulus-on-a-smooth-thick-torus-forces-the-material-gap-even-after-changing-the-return.md). Here the reference step has $\kappa=a$ for $P-l$ and $-b$ for $l$ on each reflected quadrant, $P=\pi/2$. At the reference point
$$
         b=B=\sqrt{1/.27^2-1},\qquad a=1/B,\qquad l=.27P .
$$
Keep fixed both $T(0)\cdot T(P)=0$ and
$$
                        K_*=(P-l)a-l b .
$$
For the step model, writing $A=\sqrt{1+a^2}$, $S=\sqrt{1+b^2}$ and $L=P-l$, the first left side is
$$
 H=\cos(LA)\cos(lS) - (1-ab)\frac{\sin(LA)\sin(lS)}{AS}.
$$
At the reference point $H_a=b\sin(LA)/(AS)$ and $H_l=-S\cos(LA)$. Hence the determinant for $(a,l)$ is
$$
 -(a+b)b\sin(LA)/(AS)+L S\cos(LA)<-1.6 .
$$
For example $1.190<LA<1.192$, $\sin(LA)>.927$, $\cos(LA)<.373$. The inequality also follows directly by the alternating series for sine and cosine. Smooth the moving step by convolution with one fixed even kernel of sufficiently small support as in the flat-annulus construction. The integral $K_*$ is unchanged at given parameters by symmetry of the kernel. The first equation is a smooth small perturbation including derivatives in $(a,l,b)$. For the dependence on $l$, the transfer matrix is a product of two constant arcs and the translated transition of fixed width, whose transfer is independent of the join location. Thus the implicit function theorem gives an actual smooth arc of solutions with $b$ increasing on $[B,B+\eta]$ for some $\eta>0$. Equivalently the transition transfer uses an interval of fixed scaled length with the smoothing width multiplying its matrix, so the theorem can be applied at width zero.

Choose the width and $\eta$ sufficiently small for all the strict bounds below. Use $b=B+t\eta$, $0\le t\le1$. Keep the reflected orienting convention $G(0)=(0,m,c)$, $G(P)=(x,0,z)$. Uniformly
$$
 .2699<m<.2701,\quad .962<c<.964,\qquad
     .9942<x<.9945,\quad .106<z<.107,\qquad -3.567<\kappa<.29 .
$$
Indeed the reference step has $m=.27$, $c=\sqrt{1-m^2}$ and $(x,z)=(\sin W,\cos W)$ where $W=L/c+\arcsin(.27)$, by the two arcs. These intervals follow for instance with $1.46430<W<1.46431$. Reflection gives a smooth closed direction curve of length $2\pi$ with total signed geodesic curvature $4K_*$ exactly.

## The entire return

In the $(r,y)$ plane take a smooth convex body $K$ within
$$
        .995\le r\le1.0001,\qquad .2585\le y\le.2586
$$
with bottom edge containing $[.996,1]\times\{.2585\}$. In the previous defining equation for the body take the central radial coordinate $.998$, half-length $.002$, horizontal cutoff scale $.00008$, vertical center $.25855$ and scale $.00005$. Write $R=.2585$ and use the parallel profile $\mathcal C=\partial(K+\overline B_R)$, parametrized by arclength $w$. The physical image is swept by $rG+yN$ over $\mathcal C$. As before use $c_0+w_0$ in place of $(r,y)$ for $c_0\in K$, $|w_0|\le R+.2584=.5169$ in checking the normal map. We have
$$
 \begin{split}
 .995+.2585\cdot3.567-.5169\sqrt{1+3.567^2}&>.002,\\
 .995-.2586\cdot.29-.5169\sqrt{1+.29^2}&>.37 .
 \end{split}
$$
This keeps $r-y\kappa$ strictly positive throughout the extended set. The angular uniqueness proof for the flat annulus applies without change in substance: the reference step at $B$ has all within-quadrant tangent products nonnegative, strictly positive near the diagonal. Its transverse endpoint tests and the strict integral inequality (2) there persist uniformly under this perturbation, on the present compact extended range. Thus normal segments of lengths below $.2584$ form an injective map. All surfaces are embedded and have the asserted reach. The initial radius about the origin is at most
$$
                 \sqrt{1.0001^2+.2586^2}+.2585<1.2915 .
$$

The images are distinguished strictly. Use the principal curvatures of the **outward** unit normal differential. The profile curvature is nonnegative. For profile normal $n=(n_r,n_y)$ at the point $(r,y)=c_0+R n$ the other curvature is
$$
                \frac{n_r-\kappa n_y}{r-\kappa y}.
$$
For fixed $\kappa$ its minimum over the profile is
$$
       -1/(d_\kappa-R),\qquad
       d_\kappa=\min_{(u,v)\in K}\frac{u-\kappa v}{\sqrt{1+\kappa^2}}.
$$
Indeed the most negative numerator and the least center projection occur simultaneously at support in direction $(-1,\kappa)$. Each linear projection in this minimum is strictly decreasing as a function of $-\kappa$ above $.3$, since the derivative has the sign of $v-(-\kappa)u$. On $-.3\le\kappa\le.29$ all the projections exceed $.87$. At $\kappa=-b$ they are below $.53$. Thus the smallest signed principal curvature of the surface occurs at $\kappa=-b$ and strictly decreases with $b$. The constant part of the smoothed profile still attains this value of $\kappa$. Congruence, even allowing reflection, preserves the minimum. The infimum of the rigid Hausdorff distances is attained since rotations and reflections are compact and translations in any bounded-distance search are bounded. This proves strict image separation.

## Material coordinates, the common quantities and the exact shear

Denote the two angular variables by $s$ at time zero and $\sigma$ at time $t$. With signed curvature function $\kappa_t$ put
$$
 A_t(z,w)=\int_0^z (r-y\kappa_t(h))\,dh,\qquad C(w)=2\pi r-4K_* y .
$$
Use real lifts and set
$$
               A_t(\sigma,w)=A_0(s,w)+t C(w)/4.                   \tag{1}
$$
Strict monotonicity and the common period increment give a smooth circle diffeomorphism depending smoothly on $w,t$. On $y=0$ we have $\sigma=s+tP$. Each of the four quadrant integrals is $C(w)/4$, so at $t=1$ the four axes advance exactly one quadrant at every $w$.

The maps are $F_t=r(w)G_t(\sigma)+y(w)N_t(\sigma)$. Write $\lambda_0=r-y\kappa_0(s)$. The metric is
$$
 dw^2+\big(\lambda_0\,ds+U\,dw\big)^2,\qquad
 U=\partial_w A_0(s,w)+t C'(w)/4-\partial_w A_t(\sigma,w) ,          \tag{2}
$$
with partials at fixed argument. Hence the area form is $\lambda_0\,ds\,dw$ and each parallel has its original length element. In the flat band $U=0$. The enclosed volume is
$$
                \int_{K+\overline B_R}(2\pi r-4K_* y)\,dr\,dy .
$$
The full solid profile lies in the same angular uniqueness region and the displayed integrand is the integrated volume Jacobian. Total mean curvature is also fixed: twice its integral in the stated normal convention is the integral in $w$ of
$$
  k_{\mathcal C}(w) C(w) + 2\pi n_r(w)-4K_* n_y(w)
$$
by the principal curvature formulas. These are simultaneous equalities on this one motion.

The shear in (2) remains a physical design problem. For instance at rightmost support, orient $w$ so $r'=0,\ y'=1$. Take $s=0,t=1/2$, write $\bar k=K_*/P$. For the reference step $-.76<\bar k<-.75$, $.28<a<.281$ and
$$
 \sigma=\frac\pi4\frac{r-\bar k y}{r-a y}<1.01<L,\qquad
                 U=a\sigma-\frac\pi4\bar k>.84 .
$$
Here $1.2585\le r\le1.2586$ and $.2585\le y\le.2586$. Strict separation from the join allows the same $U>.84$ after the small perturbations. The upper relative eigenvalue against the initial metric is $1+(U^2+|U|\sqrt{4+U^2})/2$. Correcting only the determinant does not suffice.

## Displacement and survival under a new closure

For the profile normal $(.6,-.8)$ we have $r\ge1.1551$ and $0\le y\le .0518$ by comparison with $(1,R)$ in $K$. Take the two opposite marks on this parallel at $s=P,3P$. The initial half chord is $r x_0+y z_0$ and the terminal one is $r m_1+y c_1$, by (1). Their difference exceeds
$$
                    1.1551\cdot .7241-.0518\cdot .858>.79 .
$$

Even if this outer part is replaced, the common flat band itself forces the displacement for an exact isometric continuation with the same geometric bounds. Continue the two outgoing unit radial geodesics at $r=1$ from the same angular labels to length $.6\rho$, $\rho=.2584$. Existence suffices, as in the flat-annulus test. The tangent on each image turns by at most $\ell/\rho$ up to length $\ell$ by reach. Initially project the two velocities on their respective outward horizontal half-chord directions. Each component is at least $x_0\cos(\ell/\rho)-z_0\sin(\ell/\rho)$. At the terminal time the chord need not stay in the original direction; the following norm bound uses no such assumption.

At length $\ell$, use the first velocity and the negative of the second. Each has moved by angle at most $\ell/\rho$ from its own start. The angular separation of their starts is $2\arccos m_1$. By the triangle inequality their separation remains at least $2\arccos m_1-2\ell/\rho>0$. Therefore the norm of their average is at most
$$
                m_1\cos(\ell/\rho)+c_1\sin(\ell/\rho).
$$
Integrating this upper bound on half-chord speed and the initial lower bound on projected speed shows that the change in half chord exceeds
$$
 .7241(1+\rho\sin .6)-1.071\,\rho(1-\cos .6)>.781>.3\cdot2.583 .
$$
This argument survives arbitrary relabeling outside the annulus that respects the stated exact continuation. It makes the material test independent of the particular large shear on the return. The unmarked test for a replacement would still need its own proof.

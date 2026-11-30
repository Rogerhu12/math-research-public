# R1112. An exact full-spatial turn budget separates intrinsic reserve from the two curvature costs on a closed Fermi band

The nonseparable term in a Fermi metric can increase the necessary integrated curvature budget for a positive-curvature return. It is not a free deformation parameter. There are two different nonnegative deductions: the actual angular distribution of the normal curvature, and the actual mixed second form. Keeping both gives an equality, rather than only the Cauchy–Schwarz inequality used for a separable return. In a real spherical Bishop moulding the first deduction consumes the entire additional intrinsic term, although that term is strictly positive whenever the reference spherical curvature is nonconstant. This identifies what a changed input and an actual spatial solution must pay.

Everything below concerns a whole marked angular circle and an actual immersion on the entire stated radial interval. Angular sections of a competing immersion may be genuinely spatial. There is no assumption that their planes, centers, or normal directions are fixed. The result does not provide an isometry through a whole cap or a quantitative obstruction for a merely \(10^{-6}\)-close metric.

## 1. The complete equations and the exact identity

Let \(s\) have fixed period \(L\), and let a prescribed smooth metric be
\[
 g=du^2+H(s,u)^2\,ds^2,\qquad H>0.
\]
Let \(F\) be a \(C^2\) isometric immersion of this metric. Write
\[
 T=H^{-1}F_s,\qquad U=F_u,\qquad N=T\times U,
\]
and denote its three orthonormal second-form entries by
\[
 a=\mathrm{II}(T,T),\quad b=\mathrm{II}(T,U),\quad c=\mathrm{II}(U,U).
\]
Changing \(N\) reverses all three simultaneously. Work on a radial interval on which a single choice has \(a,c>0\), and suppose the actual prescribed metric satisfies
\[
 p=-H_u>0,\qquad q=-H_{uu}>0.                                      \tag{1}
\]
In particular \(K=q/H>0\). The Gauss and Codazzi equations, in these exact material coordinates, are
\[
 ac-b^2=\frac qH,\qquad
 (Ha)_u=b_s+H_uc,\qquad
 (H^2b)_u=Hc_s.                                                     \tag{2}
\]
For example the second identity is the coefficient of the angular normal curvature in the compatibility of the two frame derivatives; it includes the mixed derivative \(b_s\). That term cannot be discarded pointwise. Periodicity, rather than an assumption \(b=0\), removes its integral.

Define the following functions of the actual radial depth:
\[
 \begin{split}
 w(s,u)&=H(s,u)a(s,u),&
 A(u)&=\int_0^L w\,ds,\\
 B(u)&=\int_0^L p\,ds,&
 J(u)&=\int_0^L\sqrt{pq}\,ds,\\
 D(u)&=B(u)B'(u)-J(u)^2,&
 V(u)&=A(u)\int_0^L\frac{pq}{w}\,ds-J(u)^2,\\
 M(u)&=A(u)\int_0^L\frac{p\,b^2}{a}\,ds .
 \end{split}                                                       \tag{3}
\]
Here \(B'=\int q\). The quantities \(D,V,M\) are nonnegative, and
\[
 \boxed{\quad
 \frac{d}{du}\bigl(A^2+B^2\bigr)=2D-2V-2M.
 \quad}                                                            \tag{4}
\]
This is an equality for the given full spatial field. Consequently, for any two depths \(u_0<u_1\) in the interval,
\[
 A(u_1)^2+B(u_1)^2
 = A(u_0)^2+B(u_0)^2
   +2\int_{u_0}^{u_1}D\,du
   -2\int_{u_0}^{u_1}V\,du
   -2\int_{u_0}^{u_1}M\,du.                                         \tag{5}
\]

To prove it, integrate the second equation in (2) over the actual period and use the first:
\[
 A'=-\int pc\,ds
    =-\int\frac{pq}{Ha}\,ds-\int\frac{pb^2}{a}\,ds
    =-\int\frac{pq}{w}\,ds-\int\frac{pb^2}{a}\,ds .
\]
Multiplication by \(2A\), followed by adding \(2BB'\), gives (4). Cauchy–Schwarz applied to \(\sqrt p,\sqrt q\) gives \(D\ge0\), and applied to \(\sqrt w,\sqrt{pq/w}\) gives \(V\ge0\). The sign of \(M\) follows directly from (1) and \(a>0\).

These inequalities have exact double-integral expressions:
\[
 D=\frac12\int_0^L\!\!\int_0^L
       \bigl(\sqrt{p(s)q(t)}-\sqrt{p(t)q(s)}\bigr)^2\,ds\,dt,          \tag{6}
\]
\[
 V=\frac12\int_0^L\!\!\int_0^L
 \left(
  \sqrt{\frac{w(s)p(t)q(t)}{w(t)}}-
  \sqrt{\frac{w(t)p(s)q(s)}{w(s)}}
 \right)^2\,ds\,dt.                                                 \tag{7}
\]
Thus \(D=0\) precisely when \(q/p\) is constant around the circle. Also \(V=0\) precisely when \(w\) is a positive scalar multiple of \(\sqrt{pq}\) around that circle. Finally \(M=0\) precisely when \(b=0\) there. The strict positivity hypotheses eliminate exceptional zero sets in these statements.

One may drop \(V,M\) to obtain a necessary upper budget,
\[
 A(u_1)^2+B(u_1)^2
 \le A(u_0)^2+B(u_0)^2+2\int_{u_0}^{u_1}D\,du,                       \tag{8}
\]
but the right side cannot be interpreted as available amplitude without estimating the two deductions for the same physical solution. In particular a choice of \(H\) alone determines \(D\) and \(B\), but it does not determine \(V\) or \(M\).

No differentiability in the deformation parameter was used. A strongly \(C^2\)-continuous family can be considered one time at a time, with one common smooth \(g\). At \(C^2\) spatial regularity, (2) is valid distributionally; \(a,b,c\) are continuous. The periodic integral of \(b_s\) is zero in distributions, and \(\int H_uc\,ds\) is continuous. Hence \(A\) is \(C^1\), and the displayed one-dimensional identities hold classically. If a boundary has \(p=0\), \(q=0\), or a vanishing normal curvature, apply the result on compact strictly positive subintervals and pass to a limit only when the actual terms have finite limits. The proof does not divide by a vanishing curvature at a change of type.

## 2. The separable return and the limit of its obstruction

For the separable metric
\[
 H(s,u)=1-h(u)\kappa_0(s),
\]
on a branch with \(h',h'',\kappa_0>0\), one has
\[
 p=h'\kappa_0,\qquad q=h''\kappa_0,\qquad
 D=0.
\]
If \(\int\kappa_0\,ds=2\pi\), then \(B=2\pi h'\), so (4) becomes
\[
 (A^2+(2\pi h')^2)'=-2V-2M\le0.                                    \tag{9}
\]
This recovers the complete-circle curvature budget behind R1114. Equality forces both the proportional angular distribution in (7) and the actual mixed second form to vanish. It is stronger than a restriction to planar angular circles, because (2) was the full spatial system.

The application of (9) still needs the true incoming \(A\), the actual interval and curvature signs, and the marked boundary conditions. In particular it is not legitimate to carry the Euclidean value \(A=2\pi\) unchanged into a spherical directrix with different geodesic curvature. Nor does \(D=0\) alone imply that every geometry with that metric is rigid. The terminal saturation and the prescribed physical rim in R1114 are additional data.

## 3. A real spherical Bishop input

Let \(\Gamma(s)\) be a smooth simple closed curve on a sphere of radius \(R\) centered at \(O\), parametrized by its true arclength. Write
\[
 e_1=(\Gamma-O)/R,\qquad T=\Gamma_s,
\]
and choose its tangent conormal \(e_2\) so that
\[
 e_{1,s}=T/R,\qquad e_{2,s}=\kappa(s)T,\qquad
 T_s=-e_1/R-\kappa(s)e_2.                                           \tag{10}
\]
The sign is chosen so that a convex spherical oval has \(\kappa>0\).
For \(\sigma\in\{+1,-1\}\), take a genuine unit-speed plane profile
\[
 X'=\cos\theta,\qquad h'=\sin\theta
\]
and form the actual spatial annulus
\[
 F_0(s,u)=\Gamma(s)+\sigma X(u)e_1(s)-h(u)e_2(s).                     \tag{11}
\]
Direct differentiation gives its entire metric, with no neglected mixed term:
\[
 (F_0)_s=H T,\qquad
 (F_0)_u=\sigma\cos\theta\,e_1-\sin\theta\,e_2,\qquad
 H=1+\frac{\sigma X}{R}-h\kappa(s).                                 \tag{12}
\]
Thus \(g_{uu}=1,\ g_{su}=0,\ g_{ss}=H^2\). The metric is frozen by this real initial embedding.

For this metric
\[
 p=\kappa\sin\theta-\frac{\sigma\cos\theta}{R},\qquad
 q=\theta'\left(\kappa\cos\theta+\frac{\sigma\sin\theta}{R}\right).     \tag{13}
\]
Use only intervals on which these are positive. The coefficients of \(1,\kappa\) in \(p,q\) have determinant
\[
 -\frac{\sigma\theta'}{R}.
\]
Rationalizing (6) therefore yields, on each such circle,
\[
 D\ \ge\
 \frac{L^2\operatorname{Var}_{ds/L}(\kappa)\,\theta'^2}
      {4R^2p_{\max}q_{\max}}.                                       \tag{14}
\]
Indeed the numerator before division in (6) is
\((\theta'/R)^2(\kappa(s)-\kappa(t))^2\), and its squared denominator is at most \(4p_{\max}q_{\max}\); also
\(\int\!\int(\kappa(s)-\kappa(t))^2=2L^2\operatorname{Var}(\kappa)\).
This proves strict positivity for a nonconstant spherical curvature and a genuine turn.

The same actual reference (11) shows why the term is not free. With the normal chosen to make the two principal curvatures positive on a positive turn, its full second form is
\[
 b_0=0,\qquad c_0=\theta',\qquad
 H a_0=\kappa\cos\theta+\frac{\sigma\sin\theta}{R}.                   \tag{15}
\]
Put \(G=\int\kappa\,ds\) and \(C=L/R\). Its two integrated quantities are exactly
\[
 A_0=G\cos\theta+\sigma C\sin\theta,\qquad
 B=G\sin\theta-\sigma C\cos\theta.
\]
Consequently
\[
 A_0^2+B^2=G^2+C^2,\qquad M_0=0,\qquad V_0=D.                       \tag{16}
\]
The entire additional intrinsic term is already consumed by the actual angular normal-curvature distribution of the reference. To use it for a different physical return requires a genuine change of that distribution while satisfying the full remaining equations and the closed spatial period. Merely displaying (14) supplies no such change.

## 4. A fixed numerical, embedded example with a strictly positive term

Here is one actual input for which (14) has a concrete uniform lower bound. It is independent of a small-parameter limit. In fixed length units take \(R=2\), and use the gnomonic ellipse
\[
 v(\phi)=(2,\tfrac32\cos\phi,\sin\phi),\qquad
 \Gamma(\phi)=\frac{2v(\phi)}{|v(\phi)|},\qquad 0\le\phi<2\pi .
\]
Use its true arclength \(s\), not \(\phi\), in (10)–(16). Define
\[
 Q^2=5+\tfrac54\cos^2\phi,\qquad
 W^2=\tfrac{45}{4}-5\cos^2\phi.
\]
Then
\[
 \frac{ds}{d\phi}=\frac{2W}{Q^2},\qquad
 \kappa(\phi)=\frac32\left(\frac{Q^2}{W^2}\right)^{3/2},\qquad
 \frac45\le\frac{ds}{d\phi}\le\frac{3\sqrt5}{5},\qquad
 \frac49\le\kappa\le\frac32.                                        \tag{17}
\]
For the curvature formula, \(\det(v,v',v'')=3\) and
\(|v\times v'|^2=W^2\); inserting these into the signed spherical curvature of \(2v/|v|\) gives (17). The bounds follow by monotonicity in \(\cos^2\phi\), so no sampling enclosure is involved.

On the set \(\cos^2\phi\ge3/4\), whose \(\phi\)-measure is \(2\pi/3\), the curvature is greater than \(1\). On the set \(\cos^2\phi\le1/4\), with the same measure, it is less than \(3/5\). Each set has \(s\)-measure at least \(8\pi/15\). In particular
\[
 L^2\operatorname{Var}_{ds/L}(\kappa)
  =\frac12\int\!\int(\kappa(s)-\kappa(t))^2\,ds\,dt
  \ \ge\ \frac{256\pi^2}{5625}.                                     \tag{18}
\]
The two cross rectangles in the double integral supply this bound.

Set \(\sigma=+1\), choose the entire interval \(0\le u\le1/20\), and fix
\[
 \theta(u)=\frac{\pi}{3}+u,\qquad
 X(u)=\sin(\tfrac\pi3+u)-\sin(\tfrac\pi3),\qquad
 h(u)=\cos(\tfrac\pi3)-\cos(\tfrac\pi3+u).
\]
These are the exact functions in the real surface (11). Throughout this interval,
\[
 H\ge 1-\frac32u\ge\frac{37}{40},\quad
 p\ge \frac{2\sqrt3}{9}-\frac14>0,\quad q>0,\quad
 p_{\max}\le\frac32,\quad q_{\max}\le\frac54.
\]
For the lower bound on \(p\), its \(u\)-derivative is \(q>0\); its minimum at the first circle is obtained by \(\kappa=4/9\). For the upper bounds use \(\sin\theta\le1\) and \(0<\cos\theta\le1/2\). Thus (14) and (18) give the uniform positive bounds
\[
 D(u)\ge\frac{128\pi^2}{84375},\qquad
 2\int_0^{1/20}D(u)\,du\ge\frac{64\pi^2}{421875}.                    \tag{19}
\]

This is an embedded annulus, not just a positive formal metric. To check it, write its points relative to \(O=0\) as
\((2+X)e_1-h e_2\). Their world radius is
\[
 r(u)=\sqrt{(2+X)^2+h^2},
\]
with strictly positive derivative, so different radial circles lie on different spheres. On each sphere the angular curve is the spherical inward parallel of \(\Gamma\) at angle
\(\beta=\arctan(h/(2+X))<1/40\). Along the parallel its angular derivative has positive factor
\(\cos\beta-2\kappa\sin\beta>0\), and its signed spherical curvature has the positive numerator
\(\kappa\cos\beta+\tfrac12\sin\beta\). It remains in the \(x>0\) hemisphere: the original first component of \(e_1\) is at least \(4/5\), and the displacement angle is less than \(1/40\). Under gnomonic projection the sign of spherical geodesic curvature is the sign of planar curvature. The parallel curves are regular throughout this homotopy, so their turning number remains the initial value one. A regular closed planar curve of strictly positive curvature and turning number one is a strictly convex simple oval: its tangent angle runs once increasingly through \(2\pi\), and its supporting tangent in every direction touches only once. Hence each spherical parallel is simple. The separate world radii, together with \(H>0\), prove the asserted embedding of the full closed-period band.

In this example (19) is still completely consumed by \(V_0\) in (16). Neither the numerical strictness nor the embedding converts it into a flex. Its purpose is to exhibit and measure the terms on one fixed real input, and to rule out the mistaken interpretation of a positive \(D\) as unspent reserve.

## 5. The incoming spherical rim and the actual closure constraints

At a conical mouth, \(\theta=0\), the prescribed initial spherical metric has \(H=1\), \(H_u=\sigma/R\). A different spherical directrix of the same radius and the same true length has the same conical first form there. Its actual incoming normal-curvature integral, with the compatible normal sign, is
\[
 A_{\mathrm{in}}=\int\kappa_t\,ds=G_t,\qquad
 B_{\mathrm{in}}=-\sigma L/R.                                       \tag{20}
\]
The positive-turn identity need not apply at that mouth because \(p\) can have the wrong sign; it applies after entering a genuine interval satisfying (1). Nevertheless (20) fixes the incoming physical data for any intervening exact continuation. It must not be replaced by the Euclidean value \(2\pi\).

For a convex spherical directrix enclosing the consistently oriented region of area \(\Omega_t\), Gauss–Bonnet gives
\[
 G_t=2\pi-\Omega_t/R^2.
\]
For the round \(R=2\) circle of spatial radius \(1\), its true length is \(2\pi\) and \(G_0=\pi\sqrt3\). Thus a same-length spherical oval with a smaller enclosed spherical area brings a different actual \(A_{\mathrm{in}}\), even though its conical metric is unchanged. This is a possible physical source of an incoming budget. Its amount must be computed on that oval; it is not supplied by a change of target metric during refinement.

Finally neither (5) nor the scalar integral \(A\) contains the entire marked spatial return. The full circle frame and position have to solve
\[
 \begin{array}{lll}
 T_s=pU+wN,&U_s=-pT+HbN,&N_s=-wT-HbU,\\
 T_u=bN,&U_u=cN,&N_u=-bT-cU,\qquad F_s=HT,\quad F_u=U .
 \end{array}                                                       \tag{21}
\]
Along each \(s\)-circle the resulting \(SO(3)\) monodromy must be the identity, and the translation must satisfy \(\int_0^L HT\,ds=0\), with the same marked initial frame and position as the neighboring material region. These conditions also have to be compatible with the true end-circle two-jets and any fixed open grip. Choosing \(w\propto\sqrt{pq}\) to minimize \(V\) generally changes this matrix and vector return and cannot be done independently of \(b,c\).

R1114 deals with the old saturated separable input. Equations (4)–(21) supply the accounting needed for the genuinely changed spherical input being constructed in R1116. They give no replacement for its complete two-cap boundary problem, no control of all-time global reach for a new closed sphere, and no all-refinement \(10^{-6}\) Gram certificate. Those conditions remain the task.

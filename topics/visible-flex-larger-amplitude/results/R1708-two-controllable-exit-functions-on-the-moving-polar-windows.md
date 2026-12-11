# R1708. Moving cylindrical windows transmit a whole phase interval through mixed curvature and back, with two controllable exit functions

Consider an actual circular bend of positive curvature $\kappa$ in the flat part of a moving disk. Cut a straight segment in its *developed material plane* obliquely across the bend. The screw angle and slide of the outgoing cylinder can both be controlled by one common, spatially varying metric. The result below applies in particular to three cuts on the macroscopic disk specified at the end.

The local moving strip is of Bour type, as in [the earlier helical construction](R795-helical-Bour-meridians-and-two-complete-tangent-developable-caps.md). The new assertions concern its **two physical exit functions on a continuum of phases**. At one fixed smooth profile, variation of the common metric has dense differential in the product smooth topology. Arbitrarily many independent continuous linear observations of the two functions, including any finite list of value and jet conditions at distinct phases, can be prescribed simultaneously in a neighborhood of their actual values. There is also a strict coupled differential inequality. In particular the same freedom does not give unrestricted changes of the whole pair of functions.

## An actual passage, including its outgoing frame

Let $s$ be outward distance from the cut in the development, $u$ unit length along it. Freeze any compact interval $I\subset(0,1)$ with interior and use $h\in I$ as phase parameter. Write $a=(1-h^2)^{1/2}$. In ambient cylindrical coordinates (radius, angle, axial coordinate) around the actual incoming axis the incoming patch is, after choosing origins,
$$
        \big(1/\kappa,\ \kappa(hs-au),\ as+hu\big).
$$
The axis and the pose may vary with phase. Keep an interval near $s=0$ and attach a true strip of length $L>0$. Choose one smooth positive $r(s)$ equal to $1$ outside $(0,L)$ with all jets matched, close enough to one in $C^1$ that the following two square roots are positive on $[0,L]\times I$:
$$
    \rho={\sqrt{r^2-h^2}\over\kappa a},\qquad
    V=\sqrt{1-h^2/r^2-r_s^2/(\kappa^2 a^2)},\qquad
    W={\kappa a h\over r^2-h^2} V .
$$
Use the full Cartesian surface in cylindrical notation
$$
     \left(\rho(s),\ -\kappa a u+\int_0^s W\,ds,\ 
                                hu+\int_0^s V\,ds\right).              \tag{1}
$$
The angular speed and axial speed give $G=(\kappa a)^2\rho^2+h^2=r^2$ and $F=-\kappa a\rho^2W+hV=0$. Also
$$
     E=\rho_s^2+\rho^2 W^2+V^2
       ={r^2\over r^2-h^2}\left({r_s^2\over\kappa^2 a^2}+V^2\right)=1 .
$$
Thus one common full metric $ds^2+r^2du^2$ holds identically. For nonconstant $r$ its curvature $-r_{ss}/r$ takes both signs. The true incoming jets match to every order. Beyond $L$ the entire cylinder with its frame has undergone the screw with axial and lifted angular shifts
$$
        Z(h)=\int_0^L(V-a)\,ds,\qquad
        C(h)=\int_0^L(W-\kappa h)\,ds .                              \tag{2}
$$
These are relative to continuation of the incoming flat metric by the original cylinder. In particular they specify the outgoing registration, even if only a small part of each cylinder is used.

For every sufficiently small positive parameter $\epsilon$ take the *one* profile
$$
 r(s)=1+\epsilon\,\eta(s)e^{-1/s}\quad(0<s<L),
$$
where $\eta$ is smooth, equals one on $(0,L/3)$, and vanishes on $[2L/3,L)$. Use real smooth variations supported compactly in $(0,L/3)$. The linear map $\delta r\mapsto(\delta Z,\delta C)$ has **dense range in $C^\infty(I)^2$**, with all derivatives measured up to and including both ends. Neither a separate choice of metric at each phase nor a change of the incoming cylinder is allowed.

## Why a single smooth profile supplies two sets of data

Let $A,B$ be continuous linear functionals on $C^\infty(I)$ annihilating that paired range. Define
$$
 {\cal L}(R,z)=A[V(R,z,\cdot)]+B[W(R,z,\cdot)],
 \qquad R=r,\quad z=r_s^2,
$$
putting the independent arguments $R,z$ into the displayed formulas. This is analytic in a neighborhood of $(1,0)$. Indeed the arguments of all radicals and denominators stay away from zero uniformly on the compact phase interval, and each functional is bounded by a finite derivative norm. Integration by parts against unrestricted compactly supported variations gives
$$
 {\cal L}_R-2z{\cal L}_{Rz}
      -(2{\cal L}_z+4z{\cal L}_{zz})r_{ss}=0.                         \tag{3}
$$
On the initial part of this particular profile put $y=R-1>0$, $b=\log(y/\epsilon)$. Then
$$
         z=y^2 b^4,\qquad r_{ss}=y(b^4+2b^3).
$$
Expand (3) in $y$ with $b$ formally independent. Every coefficient is a polynomial in $b$. All these polynomials vanish. Indeed if the first nonzero coefficient has index $j$, divide by $y^j$ and let $y\downarrow0$ with $b=\log(y/\epsilon)$. The tail tends to zero whereas a nonzero polynomial in $b$ cannot. For the tail estimate, Taylor expand the analytic functions to total degree $j$ in $(y,z)$. Since $z=O(y)$, the analytic remainder is $O(y^{j+1})$ before division, and the finitely many additional terms of higher $y$ degree times powers of $\log(y/\epsilon)$ are harmless.

Taking the constant term and the $b^3$ term now yields identically
$$
          {\cal L}_R(R,0)=0,\qquad {\cal L}_z(R,0)=0                  \tag{4}
$$
near $R=1$. The cubic coefficient is $-4y{\cal L}_z(1+y,0)$. This separation uses the flat smooth onset of the actual metric.

At $z=0$ we have $W=-\kappa a V_h$. Hence the first equation of (4) says that
$$
      D[f]=A[f]-B[\kappa a f_h]
$$
annihilates $V_R(R,0,h)=h^2 R^{-3}(1-h^2/R^2)^{-1/2}$. Continue this identity along real $R\ge1$ and expand at $R^{-2}=0$ after removing the scalar $R^{-3}$. It follows that $D$ kills $h^2$ times every polynomial in $h^2$. These are dense in $C^\infty(I)$ since $h^2$ is positive and a smooth coordinate on $I$. For each finite derivative norm, approximate the highest derivative of the transformed quotient by polynomials and integrate, matching all initial derivatives. Thus $A[f]=B[\kappa a f_h]$ for all smooth $f$.

At general $z$ the exact identity
$$
   W+\kappa a V_h=
       -{h z\over\kappa a^3 V}
                 \left(1+{a^2\over R^2-h^2}\right)                   \tag{5}
$$
follows by differentiation. The second equation of (4) therefore says $B$ annihilates, with $x=h^2,\ q=R^{-2}$,
$$
 {h\over\kappa a^3}
  \left((1-xq)^{-1/2}+(1-x)q(1-xq)^{-3/2}\right).
$$
Again continue to $q=0$. After removing the nonzero smooth weight, the coefficients in parentheses are $1$ and
$$
        { {2j\choose j}\over4^j}
        \big((1-2j)x^j+2j x^{j-1}\big),\qquad j\ge1 .
$$
These span every polynomial in $x$. The same density gives $B=0$, then $A=0$. Separation of locally convex spaces proves the asserted density.

In particular take any $n$ independent continuous linear observations on the pair of functions. Their composite differential onto $\mathbb R^n$ is surjective. Select $n$ smooth compactly supported profile variations whose columns form a basis. Varying their actual coefficients and applying the finite-dimensional inverse function theorem gives **exact** local prescription of those observations. All phases still use one and the same metric for each chosen design. The supports avoid the beginning, the recovered cylinder, and both seams. Smooth changes of phase with nonvanishing derivative merely change the coordinates on the response space.

## Restrictions on the same finite motions

Despite linear density, every nonconstant profile with the physical positive roots above satisfies
$$
             C+\kappa a Z_h<0\quad\text{on }I,
$$
by (5), including cancellation of the reference terms. Moreover $Z/a$ is strictly concave in $x=1/a^2$. In fact
$$
   V/a=\sqrt{1+(1-r^{-2})(x-1)-(r_s^2/\kappa^2)x^2}
$$
is concave and strictly so on each nonempty open part where $r_s\ne0$. Integration proves the claim. Thus even zero **axial** shift relative to the flat strip at three distinct phases is impossible. This obstruction persists for arbitrary finite stacks returning to the same cylinder in the same direction, since the shifts add. The strict inequality and strict concavity are consistent with local solvability of finite observations, which gives no uniform radius as the observation list grows.

## Three actual changes of sign on the large moving disk

Apply the construction separately on the three arms of [R1709](R1709-three-moving-arms-of-a-polar-disk-with-a-common-metric-and-a-full-signed-tube.md), which use the [polar cone windows](R1707-a-nonrotational-polar-disk-entering-a-full-cone-with-independently-bendable-windows.md). Retain its entire time interval $0\le t\le .94$. In each arm use the straight segment
$$
      (1+v)\cos(pu_0-.5)=1.78\cos(.5),\qquad |u_0|<.004 ,
$$
with $u_0$ measured from its central material ray. The developed angle of that ray changes by $pt$ and $p$ is fixed just below one. The cut lies in the constant bend of curvature $\kappa=3.45$ throughout the motion. In the local bending and ruling coordinates its positive unit tangent is $(-\sin(.5+pt),\cos(.5+pt))$. The outward direction is $(\cos(.5+pt),\sin(.5+pt))$. Therefore the parameter of (1) is precisely $h=\cos(.5+pt)$, bounded strictly between zero and one with derivative separated from zero. Here the $u$ of (1) is true length on the cut.

First continue each cut a little way as the unmodified cylinder. Use a smooth nonnegative outward boundary graph equal to $2L$ on a smaller central segment and zero off a compact subsegment of the cut. Take $L$ sufficiently small. The graph simply restricts the new domain within the continued coordinate patch and no side identification is made. This gives room on each central interval for the **whole** new strip and a positive-width returned cylinder. There is no artificial transverse cutoff of a metric in the middle of a strip.

Here are details of the margins in this extension. For the original compact disk the initial diameter is below $2.75$, the terminal diameter exceeds $3.07$, its full Euclidean material witness exceeds $.645$ and the signed normal product is embedded through $.285$. On the smaller product $|d|\le .281$ the normal maps are local diffeomorphisms, including in the continued patches, since the smaller radius has strict focal margin. The unmodified extension retains injectivity on that product for all sufficiently small $L$. Otherwise limit a colliding pair along $L\downarrow0$ and a subsequence of times. Both arguments must tend to the same point and signed distance of the original product by compactness and injectivity. Near a cut use its common open cylindrical extension, where one coordinate neighborhood has uniform local injectivity by continuity of the derivative and strict nonsingularity. Elsewhere the original disk already has this property. This contradicts collision. Make $L$ small enough also to keep the initial diameter below $2.77$.

Now fix $L$ and take the three nonconstant profiles above with sufficiently small **positive** amplitudes. Formula (1) converges in spatial $C^2$, uniformly in phase, to the unmodified extension as these amplitudes decrease to zero. The signed maps thus converge in spatial $C^1$. The same compactness and local inverse argument keeps the product through $.28$ embedded, and the initial diameter stays below $2.78$. The unchanged original labels keep their material witness and the terminal diameter lower bound. The diameter difference alone gives a quotient Hausdorff gap above $.145$. All of these strict bounds remain valid for the sufficiently small finite-observation corrections, which can be chosen independently at the three arms. The metric on the old disk is untouched.

The result is a compact disk with three mixed-curvature continuations and known complete returned frames. Its signed normal product concerns ordinary normals to the sheet. The lateral edges still need a common-metric closing surface, with the diameter and two-sided tube verified for the entire closed object.

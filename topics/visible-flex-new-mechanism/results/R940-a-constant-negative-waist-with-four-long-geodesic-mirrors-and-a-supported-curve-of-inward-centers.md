# A constant negative waist with four long geodesic mirrors and a supported curve of inward centers

**Proved by construction with error bounds.** There is a doubly mirrored waist with intrinsic coordinates $|l|\le L=.332$, $u$ of period $4\mathcal L$, and metric
$$
 dl^2+\cosh^2(dl)\,du^2,\qquad d=.93,\qquad 1.5764<\mathcal L<1.5765 .
$$
On its plane central geodesic the two mirror half-chords differ by more than $.8833$. The full band has $\|S\|<3.38$ for $S=dN$. Put $r=.292$, $Y=X-rN$ and $P=\operatorname{diag}(1,1,.015)$. Throughout the band,
$$
 |Y|+r<1.453,\qquad Y\cdot PN>.20.
$$
At the upper boundary every $N$ strictly supports the entire curve of $Y$ at its own point. Although $N_z$ is **negative**, the normal azimuth travels once strictly increasingly, and one can go on to a positive-curvature collar with the same support property. The lower boundary has the reflected statement. The construction allows analytic approximation and small genuine changes of the central curve on the **same** metric.

The point of the negative band is to give the short mirror a large outward acceleration. On reaching the upper boundary its normal has tilted downward by more than $1.10$ radians. The long mirror has turned less than $.09$. This gives room for a cap with equal meridian lengths while retaining rolling centers at the scale required for the original two half-chords.

## A closed initial geodesic

Write $Q=2.6$, $c=1.296$, $w=.11$ and $S_0(v)=10v^3-15v^4+6v^5$, extended by $0,1$ at either end. Use the solution
$$
 f_*''=d^2\sin f_*,\qquad f_*(0)=.546,\quad f_*'(0)=0 .
$$
On $0\le x\le Q$ take
$$
 f=f_*+(b-f_*)S_0((x-c)/w+1/2),\qquad
 \theta(x)=\int_0^x d\sin(f/2)\,dx,\qquad \theta(Q)=\pi/2 .
$$
The last equation determines $b$ in $(2.591160,2.591165)$ by strict monotonicity and the endpoint test below. Reflect $f$ evenly at both ends. Define the plane curve by
$$
 \Gamma_x=\cos(f/2)(\cos\theta,\sin\theta,0),\qquad
 \Gamma(0)=(0,-b_y,0),\qquad \Gamma(Q)=(b_x,0,0).
$$
The positive $b_x,b_y$ are the two integrals of these components. The mirrors give an embedded, strictly convex oval after $4Q$. Its arclength parameter $u$ starts at zero with quarter length $\mathcal L=\int_0^Q \cos(f/2)\,dx$. Its curvature is $d\tan(f/2)$. We have
$$
 1.37907<b_x<1.37912,\qquad .49566<b_y<.49571 .
$$

## Exact equations on the entire quarter

Use
$$
 \alpha_{yy}=\alpha_{xx}-d^2\sin\alpha,\qquad
 \alpha(x,0)=f(x),\qquad \alpha_y(x,0)=0 .
$$
Set $a=\alpha/2$. The two first and second form data in these coordinates are the metric $\cos^2 a\,dx^2+\sin^2 a\,dy^2$ and the shape operator $\operatorname{diag}(d\tan a,-d\cot a)$ in the positive unit directions $T,V$. Indeed the connection of $T$ in direction $V$ has components $a_y,a_x$ in the coordinate derivatives. Substitution gives Codazzi, with Gauss precisely the displayed equation. The bounds below give $0<\alpha<\pi$. The sine equation has a unique $C^2$ solution by successive substitution in the wave integral equation on short intervals and continuation since sine and its derivatives are bounded. The same argument for difference quotients propagates the Lipschitz second derivatives. Integrate the flat Euclidean frame equations from $(X,T,V,N)=(\Gamma,\Gamma_u,e_3,T\times V)$ on $y=0$. These data satisfy the tangential equations there. Uniqueness propagates closure and the reflections, including the reflection in $y=0$.

For explicit computations use $\eta_y=a_x,\ \eta(x,0)=0$ and
$$
 T=\cos\eta\,U+\sin\eta\,V_0,\qquad V=-\sin\eta\,U+\cos\eta\,V_0.
$$
Then, with $g=d\cos a$,
$$
 U_y=-g\sin\eta\,N,\qquad (V_0)_y=g\cos\eta\,N,\qquad
 N_y=-g V,\qquad X_y=\sin a\,V .
$$
Use also the intrinsic solution of $\nabla^2(W/d)=dW\,g_{\rm met}$ with $W=0$, $\nabla(W/d)=V$ on the central curve. This linear first-order system for value and gradient is compatible by constant curvature $-d^2$ and the data on the geodesic. In the frame $U,V_0$ the gradient components $A,B$ solve
$$
 (W,A,B)_y=d\sin a\,(-A\sin\eta+B\cos\eta,-W\sin\eta,W\cos\eta),\qquad
 (W,A,B)_0=(0,0,1).
$$
Thus $A^2+B^2=1+W^2$. Put $W=\sinh(dl)$ and $(\sin\psi,\cos\psi)=(A,B)/\sqrt{1+W^2}$. Then
$$
 E=\cos\psi\, U-\sin\psi\,V_0,\qquad D=\nabla l=\sin\psi\,U+\cos\psi\,V_0 .
$$
The verification gives $-A\sin\eta+B\cos\eta>.85$ and $W>\sinh(dL)$ on the last row, the former bound holding everywhere. Consequently every level up to $L$ is a graph over $x$. The flow of $D$ transports $u$ from the waist to every level. Its speed is one and the Hessian identity gives $\nabla_E D=d\tanh(dl)E$. This proves the asserted Fermi metric and makes the coordinate mirror lines geodesics.

Write $\nu=\eta+\psi$, $p=d\tan a$, $q=d\cot a$. In the frame $E,D$ the angular and mixed entries of $S$ are
$$
 k=p\cos^2\nu-q\sin^2\nu,\qquad m=(p+q)\cos\nu\sin\nu .
$$
Along $l=L$ with increasing arclength $s$ we have
$$
 N_s=kE+mD,\qquad Y_s=(1-rk)E-rmD .
$$

## Verification of the wave integral

Run [the verifier](../scripts/r940_verify_the_negative_waist_and_its_supporting_center_curve.js) with Node and no arguments. The numerical run here was in V8, $M=8192$, $h=Q/M$, $J=\lfloor1.27/h\rfloor=4001$. The following details specify the enclosures. In particular the trigonometric calls in the calculation are Taylor polynomials.

The initial fourth-order Taylor steps for $f_*,f_*'$ have size $H=h/4$. Up to $x=1.352$ one has $|f_*'|\le1.17$, $|f_*''|\le.865$, and the derivatives through order six are below $100$ by differentiation. At larger $x$ the analytic input $f_*$ cancels. Accumulating the Taylor remainder $100H^5/120$ per step with amplification at most $e^{1.352}$ gives error below $10^{-9}$ including rounding. On the blend use $|b-f_*|\le2.046$, and derivative bounds $1.875,5.78,60$ for the unscaled step. Thus the first three derivatives of $f$ are bounded by $37,1050,96000$ with the last bound understood almost everywhere. For a trial $b$ near the root all the initial integrands for $\theta,\Gamma,\mathcal L$ have third derivatives bounded by $200000$ by differentiation. Simpson integration on two fine steps is exact through degree two, so Taylor comparison about the midpoint gives error at most $Q(200000)H^3/3$ globally. For the intermediate rotation angle use the integral of the same three-node quadratic over the first half, adding less than $10^{-10}$ per intermediate angle. At the code's central $b$ shifted by $\pm 2\cdot10^{-6}$ the two computed turns are $<1.57079601$ and $>1.57079664$, respectively. The total integration and rounding errors are less than $1.2\cdot10^{-7}$. This brackets the exact $b$ and gives initial errors below $.0000022$ for $f$, $.000004$ for $\theta$ and $.000015$ in Euclidean norm for $\Gamma$, including centering. The computed central values are $2.5911627080,1.3790922134,.4956812379,1.5764402143$ for $b,b_x,b_y,\mathcal L$.

On $0\le y\le T_*=1.27$, use the two half-cones
$$
 I_\pm(x,y)=\int_0^y\int_0^{y-z}\sin\alpha(x\pm v,z)\,dv\,dz,\qquad
 a\pm\eta=f(x\pm y)/2-(d^2/2)I_\pm .
$$
The sum is the wave integral formula. The difference follows by integrating $a_x$ in $y$. The two characteristic derivatives of $\alpha$ are bounded by $37+d^2T_*<39$, so $|\alpha_x|+|\alpha_y|\le39$. Differentiating along $x$ gives second derivative bounds $1050+d^2 T_*39+d^2<1110$ using the equation for the $yy$ derivative. Once more gives $96000+d^2T_*(1110+39^2)+39d^2<100000$. In particular all second and third derivatives of $\sin\alpha$ are bounded by $2700$ and $310000$.

For clarity, each half-cone is tiled by mesh squares and half-squares along its sloping edge. Use the integrals of the bilinear interpolants of the corrected nodal values
$$
 B=S-\big(\Delta_x^2 S+\Delta_{y,-}^2 S\big)/12,\qquad S=\sin\alpha ,
$$
where the differences are undivided, centered in space and backward in time. Omit the corrections in row zero and the time correction in row one. In units $h^2/24$ the two half-square weights are $(5,3,3,1)$ and $(1,3,3,5)$ from the corner nearest the cone base and central line to its diagonally opposite corner. At the current apex omit the single triangle reaching the new row. The code adds it back as soon as the new row is computed. Specifically the difference between two successive full half-cones at a fixed $x$ is a diagonal row of half-squares from the old hypotenuse to the new one, plus the new apex triangle. The diagonal row without this triangle is obtained from the adjacent previous diagonal row plus its previous apex triangle and the complementary triangle over the current $x$. This gives the recursions for the two directions including reflection at $0,Q$.

On a full square off the first two rows the mean error with exact nodal data is at most $310000 h^3$. Indeed the one-dimensional trapezoid excess in the mean is $h^2/12$ times a positive average of the second derivative, by integrating twice. Apply this first in one direction and then the other. Each correcting second difference divided by $h^2$ is also an average of that derivative, with distances to the comparison points at most $4h$ in the sum norm. The two corrections therefore cost at most $(8/12)310000 h^3$. On the first two strips and the triangles use $2700h^2$, by the linear interpolation bound in each direction and the size of the corrections. Their combined area per half-cone is at most $3T_*h$.

Let $E_j$ bound twice the maximum error in either $a\pm\eta$ on row $j$. It also bounds the error in $\alpha$. A majorant is
$$
 E_j=b_0+1.5d^2h^2\sum_{i<j}(j-i+1)E_i,\qquad
 b_0=.0000022+10^{-8}+d^2\left(\tfrac12 T_*^2\,310000h^3+
 3T_*h\,2700h^2+\tfrac12 h^2\right).
$$
The last term pays for the omitted triangle. The absolute coefficient sum for the nodal correction is at most $1.5$. The mass of row $i$ in an uncorrected half-cone is at most $(j-i+1)h^2$, by bounding the width on its two adjacent strips and integrating the temporal hat. The earlier rows of the correction are bounded by the same nondecreasing majorant. This scalar recursion gives $E_J<.000022$. Hence $|\delta a|+|\delta\eta|<.000011$ at each node.

## Frames, covering between nodes and the support test

For each $x$ use the exact constant-angle evolution on a time step with $a,\eta$ equal to their endpoint means. The Euclidean frame undergoes a rotation and $(W,A,B)$ a hyperbolic rotation. For $X$ the code truncates the integrated cosine and sine factors at quadratic and linear order in the step angle, giving less than $h^4$ extra local error.

Here are bounds in Euclidean operator norm. Each homogeneous generator $G$ has norm at most $d$ and first and second derivatives bounded by $20,1000$. Indeed $|a_y|+|\eta_y|\le 19.5$ and $|a_{yy}|+|\eta_{yy}|\le570$, by the characteristic and second derivative estimates. Each angular change of the generator costs at most $d$ times the sum of the two angle changes. Freezing at the true middle angles costs at most $(1000/24+11)h^3 e^{dh}$ locally. In the integral comparing the two propagators, the centered linear term integrates to zero against constant factors. Replacing the two surrounding factors by identities for that term costs at most $20dh^3e^{dh}/4$ by the integral bound for each factor minus identity. The remaining term uses the second derivative. Replacing middle angles by means of endpoint angles adds at most $(570/8)h^3 e^{dh}$, before the nodal errors. Thus $130h^3$ suffices after factoring out $e^{dh}$, or directly for the orthogonal frame. The same estimate applies to the integrated displacement with exact starting frame. In detail, write its integrand in that frame as $R(s)F(s)$ for $0\le s\le h$, with $R'=RG$ and $F=\sin a(0,-\sin\eta,\cos\eta)^T$ where $\sin a$ is a scalar factor. The vector $F$ satisfies the same derivative bounds. Integration of its change uses the middle cancellation and $\|R(s)-I\|\le ds$. The difference in rotations inside the integral costs at most $h\,\int_0^h20|s-h/2|\,ds$ for freezing at the middle. The endpoint-mean change costs at most $(1+dh)570h^3/8$. These terms and the extra $h^4$ fit the same allowance.

At the nodes the frame error is below $.00005$, that of $(W,A,B)$ below $.00012$, and position error below $.00012$. Indeed for the frame add the initial error to $T_*(130h^2+.000011)$, for the hyperbolic evolution multiply this last expression by $e^{dT_*}$, and for position add the initial position error and the integral of the frame error. Each bound allows at least $10^{-8}$ for rounding.

For numerical details the arithmetic is binary64, with nearest rounding and square roots. The sine and cosine polynomials have degrees 25 and 26 on $[-3.2,3.2]$, the hyperbolic sine degree 15 on $[-.31,.31]$. Alternating remainders, or the positive geometric tail for hyperbolic sine, and the absolute sums bounded by $e^{3.2}$ give errors below $3\cdot10^{-13}$ allowing 50 roundings of relative size $2^{-53}$ on each term. The step angles have magnitude below $.0003$, where the errors for odd functions are below $10^{-16}$ and that for cosine below $3\cdot10^{-16}$. The initial Taylor updates have rounding below $4\cdot10^{-15}$ per component per step up to $x=1.352$, since the function evaluations in the increments are multiplied by $H$. Accumulation over the initial integrals uses fewer than $17000$ additions per component of total absolute mass below $3$. For the cone sums at exact computed nodal sines the corrections and triangle weights have bounded absolute sum, at most $18$ per triangle in code units. Each diagonal accumulation and then the outer accumulation uses fewer than $4J+20$ roundings along a term, on absolute weighted mass below $4$ in the angle formula. The sine evaluation errors contribute at most $3\cdot10^{-13}$ times this mass. This fits the $10^{-8}$ wave allowance. In the frame and position updates only step-angle trigonometric values enter unscaled. All errors from the other trigonometric calls are multiplied by at most $2h$ in the update coefficients. Direct addition and multiplication in the displayed rotations cost less than $10^{-13}$ per step in norm including these evaluations, using frame norm $\le1.01$, intrinsic vector norm $\le3.4$ and position norm $\le4$. These bounds follow also by induction from the error estimates. The final interval operations expand each endpoint by $10^{-10}$, with the initial angle and vector radii below rounded up.

The nodal output has
$$
 .54599<\alpha_{\rm num}<2.59117,\quad
 (-A\sin\eta+B\cos\eta)_{\rm num}>.89241,\qquad W_{\rm num}(x,Jh)>.32453 .
$$
The mesh includes the initial data for these bounds, with the last one only on the last row. Nearest-node changes in $\alpha$ are bounded by $39h/2$, so $.539<\alpha<2.599$ and $\|S\|<3.38$. Physical paths to nearest nodes have length at most $h/2$ by the diagonal metric along the straight parameter segment. Thus $|\delta W|\le d\cosh(dT_*)h/2$ from spacing alone. For the projected gradient component use $\|\nabla^2(W/d)\|\le d\sinh(dT_*)$, connection angle variation at most $19.5 h/2$ and gradient length $\le\cosh(dT_*)$. This proves the asserted positivity and level coverage. At $l=L$ the spacing error for $W$ is bounded more tightly by $d\cosh(d(L+h/2))h/2$, giving a total below $.00032$. The code retains all $24970$ nodes within $.00032$ of the target $\sinh(dL)$.

For the radius and weighted support test the code checks every positive row node with $W_{\rm num}<\sinh(dL)+.001$. It gives
$$
 (|Y|+r)_{\rm num}<1.45165,\qquad (Y\cdot PN)_{\rm num}>.20368 .
$$
These tests cover the entire band, using row one also within $h/2$ of row zero. Here the spacing length is at most $h$ and $N_x,N_y$ are orthogonal of length at most $d$ in the auxiliary coordinates, so the normal spacing change is at most $d h\sqrt{5}/2$. The errors in $Y$ and $N$ are then below $.0006$ and $.0004$. This proves the claimed bounds.

For the retained nodes the spacing change in $N$ is at most $dh/\sqrt2$. The $E,D$ frames have spatial derivative bounded by $3.38+d$, and the error in $\psi$ from the intrinsic vector at a node is below $.00013$. The variation in $\nu$ between node and level is bounded by $19.5h/2+dh/2$ by subtracting the two connection angles. The interval test uses radii $.0064,.0038,.0017,.00028,.00048$ for $\alpha$, each of $\sin\nu,\cos\nu$, each component of $E,D$, each component of $N$ and each component of $Y$ respectively. These cover all the preceding errors. Substitution yields
$$
 \begin{gathered}
 -.894<N_z<-.088,\quad kD_z-mE_z>.114,\quad k>.255,\quad
 k-r(k^2+m^2)>.096,\\
 |Y_x|<1.1034,\quad |Y_y|<.5302,\quad .3567<Y_z<.5301,
 \qquad Y_z+.604|Y_x|<1.0246,\\
 N\cdot(Y-(0,a_0,1.024))>.303\qquad (|a_0|\le.53).
 \end{gathered}
$$
Here subscripts on spatial points in inequalities denote components, as distinguished from coordinate derivatives. To see the quadrant signs, the code gives $N_x>-.001$, $N_y<.001$ on this quarter. Since horizontal normal length is above $.44$ and azimuth derivative is $(kD_z-mE_z)/(1-N_z^2)>0$, the mirror endpoint angles force a single increasing quarter turn. Therefore $N_x>0,N_y<0$ inside. For $Y_x,Y_y$ the code checks $(Y_s)_x>.046$ on the first half in $x$, $(Y_s)_y>.046$ on the second half and $Y_x>.046$, $-Y_y>.046$ on the complementary halves respectively. The mirror endpoints again give the signs and the reflected component bounds.

It remains to check $N(s)\cdot(Y(s)-Y(t))>0$ for all distinct points. By the quadrant signs, reflecting a second point to the first point's quadrant can only increase its scalar product with $N(s)$. If the reflected points coincide and the original points differ, the increase is strict. For two points in one quarter the code covers all unordered index pairs of nearest mesh columns by recursive bisection. On 951 blocks the two directed comparisons are strictly positive by direct intervals. On 753 blocks it bounds
$$
 N_s(\sigma)\cdot Y_s(\tau)>0
$$
for all $\sigma,\tau$ between either possible pair of endpoints, including the intervening columns. It uses the enclosing interval or at most 32 subintervals tested against each other. The identity $N\cdot Y_s=0$ and integration over the triangle between the endpoints give both strict comparisons. This also covers the continuous diagonal limit where the integrand is $k-r(k^2+m^2)$.

## Analytic latitude data and passage to positive curvature

All estimates needed for this continuation have strict margins. Approximate the positive plane curvature $\kappa(u)=d\tan(f(x(u))/2)$ in $C^2$ by even trigonometric polynomials of period $2\mathcal L$ preserving its mean $\bar\kappa=\pi/(2\mathcal L)$. For instance use Fejér means. A small interpolation toward $\bar\kappa$ retains positivity, the turn, the two mirrors, and the same arclength period. Each such curve supplies analytic initial $f$ by $dx/du=\sqrt{1+(\kappa/d)^2}$, $f=2\arctan(\kappa/d)$, allowing a slightly different $Q$. The preceding real solution depends continuously on this input up to order two by the integral equations on finite strips, using periodic extension in $x$. Strict support persists as well. Near the diagonal use the uniform positivity of $N_s\cdot Y_s$ and continuity in two variables, away from it compactness.

The new solutions are analytic near the rim. One justification uses the characteristic integral equation, continued to complex $x$ in a narrow strip for real $y$. The initial data there differ uniformly little from their values on the real line. Short-step contraction and continuation over the finite real interval keep the complex solution bounded, since sine has bounded derivative on a fixed neighborhood of the real solution. Differentiation on a narrower strip gives analytic spatial data for both $\alpha,\alpha_y$ at any real slice. The integral equation on a small complex time disk now contracts on a strip shortened by $|\Delta y|$, using the straight paths in the wave formula. This proves joint analyticity. The linear frame equations and the regular change to $l,u$ preserve it.

From $l=L$ change $K$ from $-d^2$ to $.001$ by a smooth monotone step flat at its ends of arbitrarily short positive length. Follow it by a short open interval of constant $.001$, and extend $J=\cosh(dl)$ by $J''=-KJ$. At fixed $u$ integrate the two Codazzi equations
$$
 k_l=m_u/J+(J'/J)(n-k),\qquad m_l=n_u/J-2(J'/J)m,\qquad
 n=(K+m^2)/k .
$$
For completeness the local existence length in analytic angular norms can be taken independent of derivatives of this step. Take the sum of absolute Fourier coefficients with weight $\exp(\rho|\xi|)$ at angular frequency $\xi$. In a small ball about the initial analytic pair at positive strip width $\rho_0$, $1/k$ has bounded norm by the geometric series around the initial inverse. Project the equations for the increment to finitely many frequencies. The norm of the right side is at most $C(1+\|\partial_u\mathrm{increment}\|_\rho)$ by the product rule, using initially a little extra strip and bounds on $K,J,J^{-1},J'$. Take $\rho=\rho_0-2Cl$. Here $l$ in this width formula is distance from the start. The derivative term is absorbed by the weight derivative, giving a common short interval inside the ball. Compactness on smaller strips and convergence of products give existence. The same difference estimate on a narrower strip, where the other solution's angular derivative is bounded, gives uniqueness and continuous dependence. This argument also applies to the analytic changes above in a fixed sufficiently small parameter interval. The compatible frame develops from the actual rim, preserving periodicity and the two mirrors.

Keeping $k,m$ fixed for a moment, the shape matrices in this step increase in quadratic form order. At $K=0$ the upper eigenvalue is $k+m^2/k$, below $1/r$ by more than $.096/(3.38r)$. Increasing $K$ to $.001$ adds at most $.001/.255$ to that eigenvalue. The lower eigenvalue starts above $-3.38$. Thus the short transition and the new band have $\|S\|<1/r$ with room, since $k,m$ change arbitrarily little. The support estimates on a new central ring inside the positive band persist. The center surface $Y$ has positive shape $S(I-rS)^{-1}$ there. On a thin **closed** subband all the centers are strictly supported at their own normals. Locally this follows from strict positive curvature, and off a neighborhood of the diagonal from strict support of the central ring. This is the boundary input for filling a physical disk by convex support.

The common metric has been proved on this whole extended waist. The support statement by itself places no common metric on a filling disk.

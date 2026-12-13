# A sixth-order change of signed waist amplitude on one thick smooth closed sphere

**Proved.** There is a smooth rotational reference sphere of diameter less than $3.661$ and reach greater than $.39$ with a smooth real-amplitude isometric jet through degree six, preserving all three coordinate mirrors. The equatorial geodesic is in a negative-curvature band. Moving toward either pole one sees positive, negative, then positive curvature. The actual polynomial embeddings for sufficiently small $|e|$ retain these strict diameter and reach bounds, and with the **fixed** metric of the reference they satisfy
$$
     X(e)^*g_{\rm Eucl}=g+O(e^7),\qquad
     W(e,\eta)=1+e\cos(2\eta)+C e^2\cos(4\eta)+O(e^3),\qquad 1.003<C<1.007 .
$$
Here $W$ is the waist speed in outward normal angle. Thus the signed amplitude can change through zero at fixed principal directions and fixed metric through this order. Between amplitudes $-e$ and $e$ the change of a marked half-chord on the first axis is $2|e|/3+O(|e|^3)$ in absolute value. The nonround term arises in the material embedding itself. A polynomial jet does not establish convergence of a finite-amplitude solution under refinement.

The construction extends the [fourth-order fixed-metric jet](R940-changing-the-real-waist-amplitude-on-a-fixed-thick-sphere-through-fourth-order.md) by simultaneously canceling the cubic and quintic compatibility equations. We also give a polynomial rule for the entire pole at arbitrary finite order.

## Equations in physical coordinates

Write $x$ for the coordinate with $dz/dx=f^{-2}$ in the reference, $1/f$ its radius, $p=f_x$, $f_{xx}=Bf$, $f(0)=1$, $p(0)=0$ at the waist. In this paper all $B,p,q$ in differential equations are **physical**, meaning that if the dilation parameter is $b$ then they already include its factors $b^2,b,b$ respectively. Put $g_0=1+p^2$. Use the [normal derivative variables](R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md)
$$
 n=\frac{f}{\sqrt{g_0}}(1+g_0u),\quad m=f^2 v,\qquad
 k=\frac{B f^4/g_0^2+m^2}{n}.
$$
Here $n$ is the angular rate and $k$ the meridian rate. The equations for three mirrors are
$$
    H=\frac{B u^2+v^2}{1+g_0 u},\qquad
    u_x=v_\theta-fp H,\qquad v_x=-B u_\theta+g_0 H_\theta .                \tag{1}
$$
The series $u,v$ start at degree one in $e$, with even cosine and sine frequencies respectively. In degree $d$ use modes $2j$ with $|j|\le d$, $j\equiv d\bmod2$. Define the real numbers or radial functions
$$
 U_{dj}=\widehat u^{(d)}_{2j},\quad V_{dj}=i\widehat v^{(d)}_{2j},\quad
 H_{dj}=\widehat H^{(d)}_{2j}
$$
in the ordinary exponential Fourier convention. Thus $U,H$ are symmetric in $j$ and $V$ antisymmetric. The cosine or sine coefficient at $j>0$ is twice the corresponding entry. At each order one has
$$
 \begin{aligned}
 H_{dj}&=\sum_{\ell=1}^{d-1}\sum_i
      (B U_{\ell i}U_{d-\ell,j-i}-V_{\ell i}V_{d-\ell,j-i}
                             -g_0 U_{\ell i}H_{d-\ell,j-i}),\\
 U'_{dj}&=2j V_{dj}+A_{dj},\qquad V'_{dj}=2j B U_{dj}+E_{dj},\\
 A_{dj}&=-fpH_{dj},\qquad E_{dj}=-2j g_0 H_{dj}.
 \end{aligned}                                                            \tag{2}
$$
Primes here denote $x$ derivatives. The frequency support follows by induction, using no unforced homogeneous modes. At the waist take $V_{dj}(0)=0$ and $U_{11}(0)=-1/2$. Whenever $j=1,d>1$ set $U_{d1}(0)=0$, fixing the amplitude parameter.

## At any finite order the regular pole uses only polynomials

Suppose $B=q^2$ on the end $x\ge x_d$ with $q>0$. Use $y=\exp(-q(x-x_d))$ and $f=\alpha/y+\beta y$ with $\alpha>0$. At every finite order the regular solution selected below has $U_{dj},V_{dj},H_{dj}$ polynomial in $y^2$ with no logarithms. The first two have degree at most $2d-1$ and the last at most $2d-2$.

Here is the cancellation at the potentially resonant powers. Use the notation of the [polar equations](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md)
$$
 Q=(u+i v/q)/y^2,\quad D=y^2g_0,\quad \gamma=q f p y^2,\quad
 T=\frac{|Q|^2}{1+D\operatorname{Re}Q},\qquad H=q^2 y^4 T .
$$
In particular $D,\gamma$ are polynomials in $y^2$ with $D(0)=\gamma(0)$. Set
$$
                           P=Q-DT/2 .
$$
Then the exact identity
$$
                         T=|P|^2-D^2 T^2/4                                 \tag{3}
$$
lets us use only earlier orders to find each coefficient of $T$. Use ordinary angular frequencies $j=2,4,\ldots$ for the next calculation, with hats denoting exponential coefficients. Inductively
$$
 P_{-j}=O(y^{j-2}),\qquad P_j=O(y^{j+2}),\qquad P_0=O(y^2),\qquad
                         \widehat T_{\pm j}=O(y^j).                          \tag{4}
$$
Indeed in degree one only the homogeneous negative-frequency terms of $Q$ occur. Assuming the $P$ estimates through the previous degree, a product contributing to frequency $j$ or $-j$ of $|P|^2$ has the asserted order. For two unequal negative frequencies whose difference is $j$, the smaller absolute frequency is at least two, so even the loss of four powers in the two factors is allowed. A negative frequency paired with the mean gains two powers from the mean. Opposite signs give the two compensating shifts in the exponents. The other term of (3) uses the triangle inequality on the frequencies. Consequently $T$ has the asserted order.

The radial equations are
$$
 \begin{aligned}
 y Q_{-j}'&=(j-2)Q_{-j}+(\gamma-j D)\widehat T_j,\\
 y Q_j'&=-(j+2)Q_j+(\gamma+j D)\widehat T_j,\qquad
 y Q_0'=-2Q_0+\gamma\widehat T_0 ,
 \end{aligned}
$$
with $y$ derivatives. The forcing of $Q_{-j}$ starts at $y^j$, so the power $y^{j-2}$ is free without resonance in the source. Discard the singular homogeneous powers for $Q_j,Q_0$. The coefficient of $y^j$ in $Q_j$ is $D(0)/2$ times the same coefficient in $\widehat T_j$, and the constant term of $Q_0$ is $D(0)\widehat T_0(0)/2$. This proves (4) at the new order and proves polynomiality. The upper degree bounds follow from (2). Products forming $H_{dj}$ have degree at most $2d-2$ since $g_0$ adds at most one power of $y^2$, the sources $A,E$ add at most one, and the free terms have degree at most $d$.

For smoothness at the pole, return to the orthonormal frame pointing toward the pole and along the circles. The trace $k+n$ has only smooth polar modes, since the linear term is $f(g_0-q^2 f^2)u/\sqrt{g_0}$ with constant $g_0-q^2 f^2$ and the nonlinear term $f^3\sqrt{g_0} H$ is a smooth function of $y^2$ times $T$. For the traceless part one must multiply $k-n-2im$ by $\exp(2i\theta)$ to unwind the frame. Before multiplication its nonreference part is
$$
 -\frac{fy^2}{2\sqrt{g_0}}
 \left[(\sqrt{g_0}+qf)^2 P+(\sqrt{g_0}-qf)^2\overline P\right]
                  +\frac12 f\sqrt{g_0} y^4(q^2 f^2-g_0)T .
$$
The three multipliers are respectively $O(1),O(y^4),O(y^2)$ and smooth in $y^2$. With (4) every resulting frequency $j$ has a factor $y^{|j|}$ times a smooth function of $y^2$. This proves smoothness at each finite order, including for the exact free second mode at the pole.

## Matching rule and the two rows

In (2) use $j\ge0$ again, so the actual frequency is $l=2j$. Write $[i]$ for the coefficient of $y^{2i}$. On the end the particular solution of (2) uses
$$
    [i](V+qU)=-\frac{[i](E+qA)}{q(2i+l)},\qquad
    [i](V-qU)=\frac{[i](qA-E)}{q(2i-l)},\qquad i\ge1 .                     \tag{5}
$$
At $i=j>0$ set the second expression to zero for the particular solution. Equation (4) makes its numerator zero there. At $j=0$ both variables are fixed by regularity, with $V=0$.

For each positive $j$ first propagate the lower-order sources from the waist with zero initial $U,V$ at the current order, except for the degree-one normalization. At $x_d$ subtract the particular pole value of $V+qU$ from the result and call the difference $\Delta_{dj}$. The term omitted at $i=j$ in (5) makes no contribution to that difference. A unit homogeneous change of initial $U$ alters it by
$$
 \mathcal D_l=Y'(x_d)/l+qY(x_d),
    \qquad Y''=l^2BY,\quad Y(0)=1,\quad Y'(0)=0 .
$$
Choose the initial change $-\Delta_{dj}/\mathcal D_l$ when $j\ge2$. The remaining pole coefficient is set by matching $U$. At $j=1$ the linear denominator vanishes and one needs $\Delta_{d1}=0$.

For the mean one may use zero initial $U$ directly in this computation. To justify this, at each even order first continue its regular pole value back to the waist. It satisfies the only reflection condition $V(0)=0$ automatically. When the positive modes at that order have matched, the flat connection integrates on the entire sphere, as in the fourth-order jet proof. At the waist the planar curve has curvature $1+u$ in unit speed. Its turning angle over the closed waist is $2\pi$ through this order, since the tangent closes over the truncated series ring and the zeroth-order turn is $2\pi$. Therefore the mean of $u$ at the waist vanishes. Inductively this argument applies through degree four on every profile where the cubic row is canceled. Only degrees through two are needed before canceling that row.

The cubic row scales by the formula of the fourth-order proof. More precisely at fixed unscaled block phases and rates the terminal value $F(x_d)$ of the resonant solution normalized at one is independent of $b$, and
$$
          M(b)=\Delta_{31}(b)=b^3(c_0+c_1 b^2).
$$
Pairing against $F$ as in that proof multiplies the mismatch by $2F(x_d)$, because of the exponential coefficient convention and $F'=-2qF$ at the join. The two constants are therefore determined by $A=M(1)$ and $B_*=8M(1/2)$. With opposite signs a positive root is given by
$$
                         b^2=1-\frac{3A}{4(A-B_*)}.                        \tag{6}
$$
At this value precisely one further row $\Delta_{51}$ is needed through order six, provided $\mathcal D_4,\dots,\mathcal D_{12}$ at the even frequencies are nonzero.

## An interval crossing of the quintic row

For a finite constant block specify the signed square root $a$ of its coefficient and the phase $t$, so its $B$ is $a|a|$ and its length $t/|a|$. Before dilation take
$$
      (-1.5,.215),\qquad (1.85,.63),\qquad (-1,\tau),\qquad
          .8955665818\le\tau\le.8955665820 .
$$
Multiply all three signed rates by $b$, keeping phases fixed. On the last infinite block set $q=-F'/(2F)$ at the terminal join. This enforces the linear resonance. After the choice (6) the [integer interval calculation](../scripts/r940_solve_the_cubic_and_quintic_rows_for_waist_amplitude_without_changing_the_metric.js) gives over the whole displayed $\tau$ interval
$$
 \begin{array}{c|c@{\quad}c|c}
 A &(.01930,.01946)& B_* &(-.06317,-.06289)\\
 b &(.90690,.90816)& q &(1.09070,1.09221)\\
 F(x_d)&(1.23901,1.23902)& C &(1.00335,1.00613)\\
 \mathcal D_4&(-.613,-.612)&\mathcal D_6 &(-9.036,-9.023)\\
 \mathcal D_8&(-192.48,-192.20)&\mathcal D_{10}&(656,658)\\
 \mathcal D_{12}&(2157,2161)&z(\infty)&(1.82722,1.82975)
 \end{array}
$$
Here $C=1-2U_{22}(0)$ by the waist angle change. For the interval over parameters one evaluates the linear profile at $b=1$, then scales $p,q,\mathcal D_l$ by $b$, heights by $1/b$ and $C$ by $b^2$. At the **left** endpoint the rescaled quintic mismatch lies in $(-1.34,-1.30)\cdot10^{-10}$, and at the **right** endpoint it lies in $(1.43,1.48)\cdot10^{-10}$. Thus the intermediate value theorem gives the desired simultaneous zero at the block limit.

### Reproduction and enclosure details

Run the script with Node and no options or dependencies. Integer bounds use units of $10^{-46}$, rounding down and up after multiplication and reciprocal. The three finite phases are divided in $2,4,6$ steps respectively. Each step has its own coordinate $0\le t\le1$ and stores degrees zero through $m-1$ with $m=32$, then an interval for the remaining function after division by $t^m$. Products use ordinary convolution through $m-1$. A remainder is bounded by the sum of the products of coefficient absolute bounds over all index pairs whose sum is at least $m$, including the remainder slots. The same order of truncation suffices for the exact polynomial calculation on the infinite end by the degree bound above.

For the step equations $\dot X=JY+rA,\ \dot Y=KX+rE$ with physical step size $r$, the lower coefficients use termwise integration. Let $P,Q$ bound the formal degree-$m$ terms computed using the degree-$(m-1)$ coefficients, increased by $r/(m+1)$ times the respective source remainder bounds. For the two solution remainder bounds $p_*,q_*$ one has
$$
              p_*\le P+|J|q_*/m,\qquad q_*\le Q+|K|p_*/m .
$$
These inequalities hold for the actual suprema of the divided remainders by integrating from zero. The disk of integration here is just the real unit interval. The script solves the two inequalities using $|JK|<m^2$ with independent absolute upper bounds. An intrinsic degree filter skips $j>N+1-d$ when computing only the target row $(N,1)$. Such a mode cannot reach that row since the remaining orders can lower $j$ by at most $N-d$.

### Geometry and smoothing

The finite block endpoints in order have enclosures
$$
 \begin{array}{c|c|c}
 f&p&z\\ \hline
 (.97697,.97698)&(-.29064,-.29022)&(.16030,.16053)\\
 (1.06102,1.06103)&(.75258,.75363)&(.54645,.54722)\\
 (1.31096,1.31097)&(-.28106,-.28067)&(1.16437,1.16599).
 \end{array}
$$
The profile is positive. The first block decreases from one. The second has minimum $\sqrt{f^2-p^2/B}>.96$ and the third has maximum $\sqrt{f^2-p^2/B}<1.348$, using the respective block constants. On each negative block positivity also follows from positive endpoints and phase below $\pi$. On the final positive block the minimum is greater than $1.28$ by the same formula.

Write $n=f/\sqrt{1+p^2}$ in the reference. Its derivative has the sign of $p(1+p^2-Bf^2)$, with the factor in parentheses constant on each block. Thus on the second and final blocks it is largest at the respective minima of $f$, where $p=0$. The second such value of $n$ in the direction toward the pole is less than $1.287$, and the first less than $.963$. On the negative blocks use $n\le f$. Consequently $n<1.35$ and $|B|n^3<2.55$ throughout the blocks, taking either one-sided limit at a jump. For the finite part $f>.96$, $z<1.167$ suffice for the diameter. On the last block the derivative of $1/f^2+z^2$ with respect to height is $2(z-p/f)$, positive since $1+p^2-Bf^2<0$ and $z(\infty)-q>0$. This gives diameter below $3.66$ for the reference. The two-sided normal graphs are embedded and ordered at absolute distances up to $.39$ and slightly more by the monotone offset-height argument of the fourth-order proof.

Finally smooth the three jumps by monotone transitions of a common sufficiently short length in the undilated variable, smooth and constant at their endpoints. Choose the undilated terminal $q$ by the linear resonance and use (6) after smoothing. The transfers and their derivatives in the terminal rate converge uniformly in $\tau$ on the specified interval, by the integral equation for the linear system. The limiting derivative of the terminal resonance in the undilated rate is $F(x_d)>0$. This gives a continuous choice by the implicit function theorem. The same convergence, by the finite recursion (2) and the pole rule (5), holds for all quantities through the quintic row. In particular the two strict endpoint signs persist, even though a very short transition may be required. Apply the intermediate value theorem again to obtain an actual fixed smooth metric with both rows zero. The curvature and diameter estimates persist with the strict slack in the statement, since the transition coefficients lie between the adjacent values. The flat connection argument gives the asserted smooth jet and the openness argument gives the strict reach and embedding conclusions for its polynomial evaluation.

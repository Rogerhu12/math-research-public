# Every prescribed order of real waist amplitude on a short smooth thick sphere

**Proved.** For each prescribed integer $N\ge2$ there is a smooth sphere with a fixed rotational metric $g$ and a smooth three-mirror embedding jet of order $2N$ at its surface of revolution. The waist is a geodesic of length $2\pi$ in a negative band. The polynomial evaluation $X(e)$ has, for all sufficiently small real amplitudes of either sign,
$$
 \begin{gathered}
  X(e)^*g_{\mathrm{Eucl}}=g+O(e^{2N+1}),\qquad
  \operatorname{diam}X(e)<2.75,\qquad \operatorname{reach}X(e)>.28 .
 \end{gathered}
$$
A marked half-chord on a fixed coordinate axis changes by $2|e|/3+O(|e|^3)$ between amplitudes $e$ and $-e$. In addition the $N$ scalar closure equations, including linear resonance, have independent tuning parameters at this profile.

The order is arbitrary. The metric may depend on $N$, and the permitted amplitude can shrink with $N$. The proof gives no convergence statement on a fixed nonzero amplitude interval. In particular it does not attain the required marked displacement or satisfy the fixed-input refinement condition.

The construction uses extra negative layers inside arbitrarily small polar caps. At step $k$ the new layer approaches a resonance at frequency $2k$. The coefficient at that frequency can then change the obstruction to order $2k-1$ in the fundamental. Three points require care. The prior conditions must still be adjustable. The excitation at the new resonance must be nonzero. Finally that excitation must feed back into the fundamental.

## 1. Convention and independent rows

Use equations (1)–(2) and the regular polynomial rule of the [sixth-order construction](R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md). Thus $f''=B f$, $f(0)=1$, $p=f'$, $p(0)=0$, the radius is $1/f$ and the height derivative in $x$ is $1/f^2$. In each profile $B$ is an eventual positive constant $Q^2$ with $Q>0$ and with positive growing coefficient of $f$. Write $G=1+p^2$. The angular entry of the outward normal derivative is $f(1+Gu)/\sqrt G$ and the mixed entry is $f^2v$. The nonlinear equations are
$$
 H=\frac{B u^2+v^2}{1+Gu},\qquad
 u_x=v_\theta-fpH,\qquad v_x=-B u_\theta+G H_\theta .
$$
Write $U_{dj}, V_{dj}, H_{dj}$ for the coefficients of $e^d\exp(2ij\theta)$ in $u,iv,H$. The indices have $|j|\le d$ and $j\equiv d\bmod2$, with $U,H$ symmetric and $V$ antisymmetric. Suppress $d$ when possible. The homogeneous system for index $j>0$ has $U_x=2jV$, $V_x=2j B U$. A resonance means a nonzero solution with $V=0$ at the waist and $V=-QU$ on the constant end.

Fix a cut at the start of a constant end, or another position where the pole-regular fundamental solution has nonzero $U$. In the fundamental prescribe $U_{11}(0)=-1/2$ and $U_{d1}(0)=0$ at all higher odd orders. Match $U$ at the cut. Denote the remaining differences in $V$, waist side minus pole side, by $F_d$ for odd $d$. In every other positive index solve both matches by the free waist and pole coefficients whenever that index is nonresonant. For the mean use the waist value zero on the left and regularity on the right. Continue each side separately if there is an earlier mismatch. Once all previous rows vanish, there is no independent mean condition. Indeed the regular solution from the pole then reaches the waist with all mixed entries zero at the current order upon solving the positive indices. The planar waist has total turning $2\pi$ by periodicity of the frame, coefficient by coefficient. This fixes the mean to zero. The argument also follows from the polar integration and waist reflection in the [fourth-order construction](R940-changing-the-real-waist-amplitude-on-a-fixed-thick-sphere-through-fourth-order.md).

An independent list $F_1,F_3,\ldots,F_{2k-3}$ means its derivative in $k-1$ profile parameters has full rank at a common zero. Changing the cut to another admissible position preserves this assertion. On the earlier zero set the sources for a row agree, and its mismatch paired by determinant with the pole-regular solution is independent of the cut, by the traceless homogeneous system. The scalar multiplier between rows at two cuts is nonzero. This argument successively on the earlier zero sets suffices for derivative rank.

We retain nonresonance of every index $2\le j\le 2N$ at each completed step. In computing through row $F_{2k-1}$ only the entries with $d+j\le2k$ are required for $j\ge0$. Indeed a later factor of degree $a$ can lower the absolute index by at most $a$. The sole entry with $j=k$ that can occur is $(d,j)=(k,k)$. Once its earlier sources are fixed, $F_{2k-1}$ depends affinely on its free coefficient.

## 2. A short initial profile

Use a negative block $B=-b^2$ of length $.4/b$, followed by $B=Q^2$. Linear resonance is $Q=b\tan(.8)$, with nonzero derivative of the matching row in $Q$. The homogeneous denominators at the join for $j\ge2$ are
$$
                -b\sin(.8j)+Q\cos(.8j)\ne0
$$
since $.8(j-1)$ cannot be an integral multiple of $\pi$. The [integer script](../scripts/r940_check_the_two_cubic_signs_for_the_short_sphere_with_arbitrary_finite_jet_order.js) gives $F_3<-6\cdot10^{-6}$ at $b=1.862$ and $F_3>5\cdot10^{-6}$ at $b=1.865$. Run it with Node without dependencies. It uses the same outward disk operations, integral remainder and polar polynomial arithmetic as in the [eighth-order calculation](R940-three-simultaneous-waist-amplitude-equations-and-an-eighth-order-fixed-metric-jet.md), with four equal steps and degree bound 42. By equation (5) of the fourth-order construction the cubic matching condition after linear resonance is a nonvanishing factor times $b^3(A+b^2 Z)$ for constants $A,Z$ independent of $b$. Thus the crossing is simple.

We record the geometry with slack. On $1.862\le b\le1.865$ we have $1.917<Q<1.921$. At the join $f=\cos(.4)$, $p=-b\sin(.4)$, $z=\tan(.4)/b$. The finite arc has $f>.921$ and $z<.228$. On the end $f^2-p^2/Q^2$ is constant between $.704$ and $.707$. Consequently $f>0$ everywhere. For the maximum of $1/f^2+z^2$ on the end let $D_*=1+p^2-Q^2 f^2$, constant below $-1.59$. The derivative with respect to $z$ is $2(z-p/f)$ and the second derivative is $2D_*$. At the join one has $z-p/f<1.017$. Thus the squared norm on the end is at most
$$
                 .921^{-2}+.228^2+1.017^2/1.59 <1.375^2 .
$$
The normal rates are $n=f/\sqrt{1+p^2}$ and $Bn^3$. On the first block their magnitudes are at most $1$ and $1.865^2$. On the end $n$ is largest where $p=0$, so $n<.841$ and $Q^2 n^3<2.20$. All displayed decimal bounds follow for example by the alternating series for sine and cosine through degrees nine and ten with the first omitted term.

For these profiles and the changes below the radius is positive away from the poles and height increases strictly. An absolute rate bound strictly below $1/.28$ yields the needed reach by the ordered parallel surfaces argument. Indeed with tangent $(-\sin\alpha,\cos\alpha)$ in the meridian plane, the outward offset by $l$ has radius $(1+ln)/f$ and height derivative in arclength $(1+l B n^3)\cos\alpha$. At fixed height the radius derivative in $l$ is $1/\cos\alpha>0$. The pole heights move outward with the offset, so the layers are disjoint, including their axes. The bounds have room to increase the allowed offset slightly.

Smooth the join on a sufficiently short interval by a monotone transition. By rescaling the interval to fixed length, its linear and finite jet transfers are smooth functions of the length up to zero. The two independent rows persist by the implicit function theorem. The finitely many nonresonances and strict geometric bounds persist as well. In particular one can keep $1.90<Q<1.94$.

## 3. The additional layer

Assume the earlier rows through $F_{2k-3}$ have been solved independently, where $3\le k\le N$. Start the eventual constant end at $x_0$, and put
$$
     Y=\exp(-2Q(x-x_0)),\qquad f=\alpha Y^{-1/2}+\beta Y^{1/2},\qquad
       \alpha>0 .
$$
Allow the earlier $k-1$ parameters to vary smoothly near their root. At $Y=\epsilon$, with $\epsilon>0$ very small, insert $B=-Q^2$ for optical length $h$ (physical $x$ length $h/Q$), then return to $Q^2$. Later we allow a small smooth perturbation of $B$ with compact support in this new positive end. Use the scaled fields
$$
  \bar f=\sqrt\epsilon f,\quad \bar p=\sqrt\epsilon p,\quad
  \bar G=\epsilon+\bar p^2,\quad
  (\bar U,\bar V)=(U,V)/\epsilon
$$
on the new layer and its end. In the equations for the barred fields $G,fp$ are replaced by $\bar G,\bar f\bar p$. All finite transfers and the regular polynomial rule in these variables have a smooth limit at $\epsilon=0$. In the rule the constant term $1$ in $G$ becomes $\epsilon$, and the leading polar cancellation is unchanged. At the entry the limiting values of $\bar f,\bar p$ are $\alpha,Q\alpha$.

In the limit the growing mode entering the layer has $\bar V=Q\bar U$. Its vector at exit, if $\bar U=1$ at entry, is
$$
              (\cos(2jh)+\sin(2jh),\ Q(\cos(2jh)-\sin(2jh))).
$$
The exit discrepancy $\bar V+Q\bar U$ is $2Q\cos(2jh)$. At
$$
                               h_*=\pi/(4k)
$$
there is a simple crossing for $j=k$ and none for $1\le j<k$. The exit value of $\bar U$ for $j=k$ is one. These facts persist, with a possibly shifted simple crossing, under sufficiently small perturbations of the positive end.

The geometry costs are uniform in $k$. In the limit $\bar p/\bar f$ in the negative layer drops from $Q$ to $Q\tan(\pi/4-h_*)\ge Q/\sqrt3$. On the next positive interval it increases back toward $Q$. Thus the limiting normal rate $n=\bar f/\sqrt{\bar G}$ is at most $\sqrt3/Q$ and the absolute meridian rate at most $3\sqrt3/Q<2.74$. Positivity of $\bar f,\bar p$ and the strict rate margin persist for small perturbations, including on the infinite end by the explicit constant-end solution. The replaced cap has radius $O(\sqrt\epsilon)$ and the change of height there is $O(\epsilon)$, by integrating $dx/f^2$. We may therefore retain the strict diameter and reach estimates, also after smoothing the jumps.

## 4. Separation across the long constant interval

Here are the matching estimates used below. All limits are for a fixed finite order. They hold with the first derivatives in the earlier parameters, the layer angle and any fixed finite set of small perturbation parameters on the new end. Take the original cut for the fundamental at $x_0$.

* The earlier scalar rows converge to the old ones in $C^1$. They can still be solved independently, with parameters converging in $C^1$ to the earlier root as functions of the layer data.
* At entry of the layer the highest indices $j=d<k$ have a limiting local problem. In the coordinates $A=(U-V/Q)/2$, $C=(U+V/Q)/2$ the incoming $\bar A_1$ tends to the old nonzero first-order coefficient at $x_0$. For $2\le j=d<k$ the free forward contribution to $\bar A_j$ tends to zero and its forced part is determined by the earlier local fields. In each case the other datum is selected by regularity beyond the layer.
* At $j=d=k$ prescribe the same $\bar U=b_*$ from both sides at the **exit** of the negative layer. The difference in $\bar V$ there is affine,
$$
                             D b_*+P .                                    \tag{3}
$$
Its coefficients have $C^1$ limits. At the unperturbed crossing the limiting $D$ has a simple zero as in Section 3. In fact at the limit without an end perturbation it is $2Q\cos(2kh)/(\cos(2kh)+\sin(2kh))$. In defining these coefficients all earlier rows have been solved. For arbitrary bounded $b_*$ compute through the final fundamental row using the prescribed two values at the possible jump (3). The selected $(k,k)$ field can be discontinuous at that cut. For subsequent entries use the resulting piecewise sources and require continuity of both components there, integrating separately up to the cut. As elsewhere allow the fundamental and mean mismatches at $x_0$. Its difference at the old cut is
$$
                             J_0+L b_* ,                                  \tag{4}
$$
where $J_0$ converges in $C^1$ to the old $F_{2k-1}$ and $L\to0$ in $C^1$.

We prove the estimates. On the interval $0\le t=-\log Y\le T=-\log\epsilon$ use $a=A/Y$, $c=C/Y$. At index $j>0$ the equations are
$$
                a_t=-(j-1)a+S_a,\qquad c_t=(j+1)c+S_c .                   \tag{5}
$$
The sources are polynomials in earlier scaled coefficients with uniformly bounded smooth coefficients, since $YG$ and $Yfp$ are bounded with their parameter derivatives. For the mean the scaled equation has rate $+1$. Integrate $a$ from the left and $c$ and the mean from the right. The two kernels are bounded by one in these directions. At each fixed order all quantities and parameter derivatives grow at most polynomially in $1+t$ in the interior, with an additional term bounded by a polynomial in $1+T$ times $\exp(-(T-t)/2)$ for data from the right. This follows by induction. Multiplication keeps this type of bound, and convolution with either directed kernel does also, as the backward decay is at least one. For a forward constant kernel a factor $1+t$ is allowed.

To justify the boundary data in this induction, the homogeneous transfer is $a(T)=e^{-(j-1)T}a(0)$, $c(0)=e^{-(j+1)T}c(T)$. For $j<k$ the right condition solves for $c(T)$ in terms of $a(T)$ and polynomially bounded known sources. This is precisely the nonzero discrepancy for incoming growing data in Section 3. The same applies at $j=k$ with prescribed exit $\bar U$, using its nonzero transfer coefficient. The right solution from the pole with prescribed exit $\bar U$ exists by the constant-end rule and small perturbation. At the left, the old waist shooting variable for $j>1$ has nonzero coefficient in $c(0)$ by old nonresonance. Hence the coupled boundary equations are invertible for large $T$, as the coefficient from $c(T)$ back to $c(0)$ tends to zero. At $j=1$ the left solution to the cut is prescribed by the waist gauge and one matches $a(0)+c(0)$ to it. Again the coupled equations are invertible. The mean is obtained directly from the right, keeping its separate waist continuation up to $x_0$. Finite intervals adjacent to either end use ordinary finite transfers. This proves the bounds, also with derivatives by the same equations. For $d+j\le2k$ no other case at index $k$ is needed.

On every fixed part of the old end the data converge with derivatives to the original pole-regular calculation. Indeed the backward tails in (5) are exponentially integrable against the polynomial bounds and the data at $T$ have exponentially small effect at fixed $t$. Induct on the order, using compact-interval convergence of the lower sources and the left boundary equations just described. The limiting bounded-by-polynomials prescription for $c$ and the mean agrees with the old regular solution by the polar polynomial rule and exclusion of the growing homogeneous term. The same reasoning gives convergence of the fundamental rows, including (4) for fixed $b_*$, and hence of the two coefficients there by affinity. The implicit function theorem, or the inverse estimate at the earlier root and $C^1$ convergence, gives the retuning assertion.

For the local highest-index limits there is a stronger bound. In a product at $j=d$ only positive indices equal to their own degree occur. In exponential coefficients the nonlinear source is the corresponding coefficient of
$$
                           \frac{B U^2-V^2}{1+G U},                       \tag{6}
$$
where $U,V$ now denote their positive highest-index series. On the long constant interval $Q^2 U^2-V^2=4Q^2 AC$. Every nonlinear term thus includes a backward component. In the scaled variables the index-one $a$ is constant and $c$ is bounded by a constant times $e^{-(T-t)}$. Inductively the same exponential bound holds for all $c$ and for the sources. For $j>1$ the forward $a$ is bounded by a constant times $e^{-(j-1)t}+e^{-(T-t)}$. In fact the source bound gives a bounded forward integral, the right and left equations above give bounded boundary data, and the backward rates are at least two. At a fixed distance from the right end the resulting fields converge with derivatives by those same integrals, with the $j>1$ free left contribution vanishing.

For precision in the second bullet, use the following integral description. The incoming datum at the new layer for a higher index consists of its **free forward contribution** plus the directed integral of the lower sources. Only the free forward contribution tends to zero. In full, the limiting local problem includes the preceding half-infinite constant interval, in coordinate $t-T\le0$, with $a_1$ prescribed and $a_j$ for $j>1$ given by integration from $-\infty$. The backward components come from the layer. This description follows from the exponential bounds and dominated convergence, recursively at each highest index. In particular the limiting incoming higher data are determined entirely by the already solved lower local fields, and the growing coefficient for the new homogeneous unknown is exactly the one in Section 3.

## 5. Exciting the new harmonic

Work in the limiting local problem. We show that a small perturbation of the new positive end permits $P\ne0$ at the simple zero of $D$. This is a highest-index calculation, using only (6). All data here are in the barred units, with bars suppressed. On this end start a fresh variable $Y=e^{-2Q(x-x_{\rm exit})}$. Thus
$$
             f=a Y^{-1/2}+bY^{1/2},\quad p=Q(aY^{-1/2}-bY^{1/2}),
             \quad G=p^2 .
$$
Both $a,b$ are positive since at the exit $0<p/f<Q$. The regular highest coefficients on the unperturbed end are exactly
$$
                        U_j=C_jY^j,\qquad V_j=-Q U_j .
$$
Indeed the numerator in (6) vanishes and this is the decaying homogeneous branch at each order. We have $C_1\ne0$ since the incoming first-order coefficient is nonzero and the first-order transfer is invertible. Use the prescribed $U_k=0$ at exit for evaluating $P$.

Vary $B$ by a smooth function $\eta$ supported on a compact subinterval of the open end. First compute the change of the regular right boundary map at **fixed** $U_j(1)$. With $W=\delta V+Q\delta U$ one gets
$$
 \begin{aligned}
    W'_j &=2jQ W_j+2j\eta U_j-(2jG+Qfp)\,\delta H_j,\\
    \delta H &=\frac{\eta U^2+2Q U W}{1+G U}.
 \end{aligned}                                                            \tag{7}
$$
The prime is in $x$. The terms varying $G,fp$ multiply a zero source. Beyond the support $W=0$ since $Q$ remains fixed. The derivative is triangular in $j$.

We distinguish the moment functions in (7) using the highest powers of the polynomial variable $Y$. Put $g_2=Q^2 b^2>0$, $d_*=-g_2 C_1$. The coefficient of $W_i$ on the right in row $j>i$ is a polynomial with highest term
$$
                   2Q(2j-1)d_*^{\,j-i}Y^{2(j-i)} .
$$
The coefficient of $\eta$ has highest term
$$
           C_1(2j-1+\mathbf 1_{j=1})d_*^{\,j-1}Y^{2j-1}.
$$
For example the leading coefficients of $G$ and $Qfp$ at exponent one have opposite signs. Taking the largest number of factors $U_1$ in the finite reciprocal expansion gives exactly the displayed powers. There are no negative powers since each factor $G$ in the reciprocal is accompanied by $U$.

To extract $W_k(1)$ use the adjoint with data $a_j(1)=\mathbf 1_{j=k}$. If $M_{li}$ denotes the coefficient of $W_i$ in row $l>i$, then
$$
          Y\partial_Y a_i=i a_i+(2Q)^{-1}\sum_{l>i} M_{li}a_l .
$$
The solution consists of polynomials starting at powers at least $i$ since the inhomogeneous powers are strictly above $i$. The highest terms are
$$
     A_i d_*^{\,k-i}Y^{3k-2i},\quad
     A_k=1,\qquad 3(k-i) A_i=\sum_{l>i}(2l-1)A_l .
$$
All $A_i$ are positive. Thus the $dx$ moment for $W_k(1)$ has degree $3k-1$ with nonzero leading coefficient, up to overall sign
$$
                  C_1 d_*^{k-1}\sum_{i=1}^k(2i-1+\mathbf 1_{i=1})A_i .
$$
The lower moments have smaller degree. The homogeneous right impedance at index $j$ has derivative a nonzero multiple of the moment $Y^{2j}$, directly by varying the linear homogeneous equation in (7) with unit boundary value at that index.

Consequently a real smooth perturbation supported in any fixed interior interval can annihilate all the lower highest-index moments and the impedance moment $Y^{2k}$, while changing $W_k(1)$. Indeed $3k-1>2k$ and distinct polynomial degrees separate the last functional from their span. The vanishing lower moments ensure zero first change of the matched lower solutions on the left of the exit, successively by the nonresonant equations, including the preceding half-infinite interval. Thus this direction changes $P$ while leaving $D$ unchanged to first order. If needed take a small such perturbation and retune $h$ to $D=0$ by its nonzero derivative. This gives $P\ne0$.

We also arrange nonresonance in the remaining indices up to $2N$, other than the intended crossing. At the unperturbed limit each extra zero of $\cos(2jh_*)$ with $j>k$ has nonzero exit $U$, and its impedance variation uses $Y^{2j}$ independently of $Y^{2k}$. Hence on the surface where $D=0$ each of these finitely many zero sets has empty interior locally. More explicitly one may take a separate smooth direction for each of the independent impedance changes and keep their derivative matrix invertible in a small neighborhood. The condition $P\ne0$ is open there once achieved. Take a point avoiding all unintended zeros. At small positive $\epsilon$ the other denominators stay nonzero, since their growing coefficients on the long interval come from nonresonant old waist solutions and their limiting transfers are nonzero.

## 6. The new scalar root

After retuning all earlier rows, let $h$ vary near the simple crossing now obtained. The coefficients in (3)–(4) refer to this family. For small positive $\epsilon$, $D$ still has a simple zero there and $P$ stays away from zero. We claim
$$
                     L\ne0\qquad\text{at }D=0 .                           \tag{8}
$$
At that zero the new homogeneous mode is a true global resonance, normalized by $U=\epsilon$ at the new exit. Apply the [reciprocity identity](R940-reciprocity-at-every-higher-harmonic-of-the-signed-waist-amplitude.md) with this mode and the amplitude fundamental. The mismatch of the pure highest index at the exit is $(0,\epsilon P)$. The return mismatch is $(0,L)$ at the old cut. All needed lower pure equations agree there and the mixed lowest indices $k-1$ down to $2$ have been solved by nonresonance. Writing $U_{11}(x_0)$ for the fundamental coefficient gives the exact relation
$$
                   U_{11}(x_0) L=\frac{3}{4k^2-1}\epsilon^2 P .
$$
Here $U_{11}(x_0)$ is nonzero by the choice of cut and convergence to the old solution. This proves (8).

First suppose the old next row has a nonzero value $J_{\rm old}$. A single scalar equation without a pole is
$$
                              D J_0-LP=0 .                                 \tag{9}
$$
Its left side converges in $C^1$ to the product $D_{\rm lim}J_{\rm old}$. Thus there is a simple root near the crossing for sufficiently small $\epsilon$. By (8) this root cannot have $D=0$. Set $b_*=-P/D$ to solve (3) and (4) simultaneously. The affine formulas are exact finite jet identities, so no bound on this last value of $b_*$ is required. The new row is independent of the earlier ones since along their common zero set its derivative is the derivative of (9) divided by the nonzero $D$.

If the old next row was zero, use one preliminary layer of the same kind. At its crossing the left side in (9) is nonzero by (8). Thus at a point arbitrarily close with $D\ne0$ the earlier rows are still solved independently, all required higher modes are nonresonant, and the next row is nonzero. This is an admissible starting profile for the preceding paragraph. It can be smoothed first as below. No generic nonvanishing assumption on the old next row is necessary.

## 7. Completing the induction

At each completed layer the nonresonance conditions, the derivative ranks and the geometric estimates are strict. Smooth each jump by the short rescaled transitions of Section 2 and retune the solved rows by the implicit function theorem. The very large coefficients possible in (9) only require taking smaller transitions. Moving the fundamental cut out to the new eventual constant end is permitted by Section 1. Keep $1.90<Q<1.94$ and the diameter and reach margins by taking each successive change sufficiently small. The construction takes at most $2(N-2)$ added layers.

This proves independent vanishing through $F_{2N-1}$. At order $2N$ there is no fundamental by parity. Every other positive index needed through this order is nonresonant, and the mean matches as in Section 1. The regular polar rule, reflection and flat frame integration of the sixth-order construction give a smooth global jet. Its waist has normal-angle speed $1+e\cos(2\eta)+O(e^2)$, so the first axial half-chord has derivative $-1/3$ by the planar support equation. Taking the difference between opposite signs gives the stated leading term, and any rigid registration pays at least this half-chord change in absolute value. The fixed-metric estimate follows by polynomial multiplication. The strict bounds on the reference, compactness and $C^2$ openness with the strict reach margin as in the fourth-order proof give the claimed embeddings for sufficiently small amplitudes.

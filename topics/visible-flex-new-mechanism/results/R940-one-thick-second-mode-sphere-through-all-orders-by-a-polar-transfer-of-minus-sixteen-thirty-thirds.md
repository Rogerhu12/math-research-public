# One thick second-mode sphere through all orders by a polar transfer of $-16/33$

**Proved.** There is a single $C^2$ embedded rotation sphere $X_0$ and a three-mirror formal deformation with coefficients in $C^2$,
$$
            X(e)=\sum_{d\ge0} e^d X_d,\qquad
            dX(e)^T dX(e)=g=dX_0^T dX_0 .
$$
Here the amplitude is **real** and the distinguished waist directions are fixed. In outward normal angle its equatorial geodesic has speed
$$
                  W=1+e\cos(2\eta)+C e^2\cos(4\eta)+O(e^3),
                     \qquad C>.73 .
$$
The diameter is below $2.13$ and reach exceeds $.218$. Both poles are flat. Along an actual $C^\infty$ curve into $C^2$ with this series, between $-a$ and $a$ for all sufficiently small $a>0$, one can keep the same strict bounds and obtain
$$
          \delta_{\rm mat}\ge 2a/3-O(a^3),\qquad
          \delta_{\rm E}\ge a/3-o(a)
$$
with metric error against the single $g$ bounded by $O_m(a^m)$ for every $m$. There is no claim of convergence at fixed $a$, an exact motion, or large displacement.

The [third-frequency argument](R940-one-C2-thick-rotation-sphere-with-a-real-third-waist-mode-integrable-to-every-formal-order.md) used strict decay of the scaled fundamental on a long positive end. At frequency two the corresponding exponent is zero. We use an extra pair of changes of the profile before adding each layer. They reduce the coefficient of the incoming polar anisotropy by a factor of $-16/33$ at linear order, including the change of scale of the geometric profile. A sign reversal of the solution is useful here. At each higher order the same diagonal factor occurs, with a correction depending only on earlier coefficients.

## 1. Starting profile and available operations

Use the [positive waist reference](R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md). It gives the strict bounds in the statement, the linear resonance at frequency two with an independent control, no other positive-index resonance, and $C>.73$. We take the terminal constant $B=Q^2$ with $.70<Q<.72$ as available there. The control is a fixed smooth perturbation of $B$ away from the poles. All geometric rates on the compact initial profile are strictly below $1/.218$ in magnitude.

Use the variables of the [arbitrary prescribed finite order argument](R940-every-prescribed-order-of-the-real-waist-amplitude-on-a-smooth-thick-sphere-of-diameter-below-275.md). In particular $p=f_x,\ f_{xx}=B f,\ G=1+p^2$, and the angular and mixed entries of $dN$ are $f(1+Gu)/\sqrt G$ and $f^2 v$. Index $j$ means frequency $2j$. The fundamental waist coefficient is $U_{11}=-1/2$, with higher $U_{d1}=0$ there. We denote the scalar matching rows by $F_d$ as in that argument.

Begin with $F_1$ solved independently. We allow two types of addition far out on the current constant end.

* An addition with all limiting growing-mode transfers nonzero preserves the previously solved rows with their independent controls. This follows by the directed estimates in Section 4 of the finite order argument. The same estimates give $C^1$ convergence of any fixed earlier finite collection of compatible entries on compact parts of the old profile.
* An addition at a target $k\ge2$ uses a layer with $B=-Q^2$ and optical length $h$ near
$$
               h_*=\frac{\pi/4+\arctan\nu}{2k},\qquad \nu=1.01 ,
$$
followed by a positive end with square root $\nu Q$. It solves the next scalar row $F_{2k-1}$ independently while retaining earlier rows. One preliminary addition of the same form may be used if the old next row was already zero.

For the second operation apply Sections 3–7 of the finite order argument with the following details. At entry to the layer the limiting homogeneous growing data are $V=QU$, and the exit discrepancy for unit incoming $U$ is
$$
                 Q\big((1+\nu)\cos(2jh)+(\nu-1)\sin(2jh)\big).
$$
It has a simple zero at $h_*$ for $j=k$ only. Irrationality of $\arctan\nu/\pi$ follows as in the third-frequency proof by twice the cosine of twice the angle. The exit $U$ is nonzero there. The limiting geometric ratio $p/f=Q\tan(\pi/4-h_*)$ at the exit is strictly between zero and $\nu Q$. Therefore the terminal positive square root in the highest-index calculation and its polynomial moment proof can simply be changed from $Q$ to $\nu Q$. The new $\bar p^2$ has a nonzero $Y$ term on that end. The highest moment still has degree $3k-1>2k$. This provides the nonzero excitation by an arbitrarily small compactly supported change of the new positive end. At $k=2$ the same proof applies directly. The list of earlier rows is just $F_1$, there are no intermediate positive indices between $1$ and $k$, and the reciprocity identity holds also at $k=2$.

Use real analytic dependence on the finite transfer parameters and countable avoidance at each operation as established in Section 4 of the third-frequency argument. This keeps all indices $j>1$ nonresonant at the completed finite stages. The control directions, joining functions and compact bumps can each use fixed smooth spatial profiles on fixed rescaled intervals. Smooth each new jump and retune as in those proofs. A preliminary layer can be chosen with its angle as close to $h_*$ as desired, but in a small open interval separated from the limiting zero of its target denominator. Indeed the pole-cleared next equation is nonzero at the actual crossing and analytic in the angle, so cannot vanish on that interval. This keeps the imposed scaled highest coefficient bounded as the insertion moves out on this preliminary step.

The second-order waist coefficient can be retained strictly above $.73$. The one step requiring more than ordinary low-order convergence is the solution at $k=2$. Use $\epsilon$ for the exponential variable at insertion in the finite order argument. In its notation the new row is $J_0+Lb_*$ and the scaled highest row $D b_*+P$. In the actual solving step $J_0$ has a nonzero limit $J_{\rm old}$. Use $D$ as local coordinate. At $D=0$ the identity there gives
$$
         L(0)=\frac{3}{4k^2-1}\frac{\epsilon^2 P(0)}{U_{11}(x_0)} .
$$
The function $P(0)$ has a nonzero limit. The derivative of $D J_0-LP$ tends to $J_{\rm old}$ near its limiting root. Hence its root differs from $D=0$ by a quantity of magnitude comparable to $\epsilon^2$, and $b_*=O(\epsilon^{-2})$. At the old waist the contribution to $U_{22}$ from changing $b_*$ is $O(\epsilon^3 b_*)$. Indeed the homogeneous trial from the waist has nonzero growing component on the old constant end, amplified by $\epsilon^{-2}$ with nonzero limiting transfer into exit $U$, while the imposed exit value is $\epsilon b_*$. For $b_*=0$ the old coefficient is approached by ordinary directed convergence. Thus the full change of $U_{22}$ tends to zero. Since $C=1-2U_{22}(0)$ this proves the assertion by keeping the total changes smaller than the initial slack. After this step all subsequent additions act at higher orders.

## 2. A triangular map of the polar coefficients

We give the local control needed to pass to a fixed surface. Write $Y=\exp(-2Q(x-x_0))$ and $f=\alpha Y^{-1/2}+\beta Y^{1/2}$ on the old constant end, $\alpha>0$. At a finite stage with a compatible jet through degree $d$, define a real polynomial $M(e)$ through that degree with zero constant term by
$$
 \begin{aligned}
       Q^2\alpha^2 u/Y&\ \longrightarrow\
                 \sqrt{1+M^2}-1+M\cos(2\theta),\\
       Q\alpha^2 v/Y&\ \longrightarrow\ -M\sin(2\theta)
                                  \qquad (Y\downarrow0).
 \end{aligned}                                                              \tag{1}
$$
These are coefficientwise limits. They follow from the regular polar rule in the [fourth-order proof](R940-changing-the-real-waist-amplitude-on-a-fixed-thick-sphere-through-fourth-order.md), with $d_0=Q^2\alpha^2$. Thus $M$ is dimensionless. The positive-order fields at the pole are determined by this one scalar series.

Suppose a new profile begins at $Y=\epsilon$. Use coordinate $\xi=Q(x-x_{\rm entry})$ there and write $B=Q^2 b(\xi)$, eventually $b=\mu^2$. In the added region set
$$
 \begin{gathered}
   F=\sqrt\epsilon f/\alpha,\qquad P=\sqrt\epsilon p/(Q\alpha),\\
   U=Q^2\alpha^2 u/\epsilon,\qquad V=Q\alpha^2 v/\epsilon,\qquad
   G_*=\epsilon/(Q^2\alpha^2)+P^2 .
 \end{gathered}
$$
Capital $U,V$ here denote full real angular fields. We have $F_\xi=P$, $P_\xi=bF$ and
$$
 \begin{gathered}
    H_*=\frac{bU^2+V^2}{1+G_*U},\qquad
    U_\xi=V_\theta-FP H_*,\qquad
    V_\xi=-bU_\theta+G_*(H_*)_\theta .
 \end{gathered}                                                             \tag{2}
$$
The limiting initial $F,P$ are both one. The sole dependence on the old scales in (2) disappears in the limit.

For each fixed $d$ assume all the incoming growing transfers for indices $1\le j\le d$ have nonzero discrepancies in the limiting layer. In particular this holds at an operation with target $k>d$. As $\epsilon\downarrow0$, after the old rows are retuned, the polar polynomial of the new end has a limit
$$
     M'_i=\gamma M_i+\mathcal P_i(M_1,\ldots,M_{i-1}),
                         \qquad 1\le i\le d ,                                \tag{3}
$$
where the correction polynomials have zero constant term. Here the subscript is the degree of $e$. The coefficients of this map are continuous in the dimensionless layer data while all these transfers remain nonzero. They are independent of the old profile. In particular for bounded input coefficients, through the specified degree the **actual** normal derivative coefficients in the sufficiently far added region have magnitude at most $C_d/Q$. The same bound holds on a sufficiently far preceding part of the old constant end. The constant may depend on bounds on the input and on a compact set of dimensionless layers with the indicated nonvanishing, but not otherwise on the old scales.

Here is a proof including the neutral exponent. Use $t=-\log Y$ on $[0,T]$, $T=-\log\epsilon$, with fields $Q^2\alpha^2 u/Y,\ Q\alpha^2v/Y$. In these units and on this interval, $Y(1+p^2)/(Q^2\alpha^2)$ and $Yfp/(Q\alpha^2)$ tend to one at the right. The directed rates are $-(j-1)$ and $j+1$ on the two homogeneous signs at index $j>0$, with mean rate $+1$. Compare the solution on this interval with a continuation to the old constant end, chosen regular at infinity with the **same forward data at $t=0$** for each positive index. This comparison solution is obtained successively by the polar rule, since at each degree a free decaying coefficient changes exactly the forward datum at that index. Its data at $t=0$ tend to the old ones by Section 4 of the finite order argument. It is uniformly bounded in $T$ for the fixed old profile and converges near $t=T$ to (1).

The difference through degree $d$ between these two scaled fields has a bound
$$
                        C\,\exp(-(T-t)/2).
$$
For degree one the forward difference is zero and the backward condition at $T$ gives a bounded return, by the nonzero incoming discrepancy. Inductively the difference of sources is bounded by the same exponential times a constant from the lower degrees. Its forward integral has that bound even for the zero forward rate. At $T$ the right condition determines a bounded backward term and mean from bounded lower fields and bounded forward data. The backward integral preserves the bound as its decay rate is at least one. At each degree this argument also proves convergence of the difference in coordinates $t-T\le0$ on compact intervals. The forward integral of the **difference** starts at $-\infty$ in the limit with an integrable exponential majorant. The backward integral starts at zero in these coordinates. Thus the limiting problem uses only the constant incoming field (1), the coefficients equal to one in the preceding region and the layer equations (2). This gives (3) by polynomial dependence at each order, because the highest new input $M_i$ in degree $i$ enters linearly by precisely the first-order equations. The zero input gives zero output.

For the asserted uniform tail bounds, first take a sufficiently long fixed interval in $t-T$ at the right, using the limiting fields. On the earlier part choose that length long enough also to absorb the constant in the exponential difference bound for the fixed old profile, and take $t$ large enough for the comparison solution to be near (1). This gives bounds independent of old scales sufficiently far along the interval. On the new constant end the regular polar rule is continuous in the finite data, also in the limit of (2), with the fields divided by its own exponential variable. In dimensionless units the rates satisfy
$$
       Q n=\frac{F}{\sqrt{G_*}}(1+G_* U),\qquad
       Q m=F^2 V,\qquad
       Q k_{\rm mer}=\frac{b F^4/G_*^2+(Qm)^2}{Q n}.
$$
The reference value of $Q n$ stays bounded away from zero, since in the limiting profiles below $F,P$ stay positive with bounded positive ratio, including at infinity. This proves the uniform bounds. The compact layer families we use consist of fixed jumps or finite joins with bounded coefficients, and their sufficiently short smoothings. Continuity at a zero length follows by rescaling the joining interval in the ODE. The same applies to a vanishing layer length.

## 3. A contracting pair of changes of the end

First, by finitely many far positive jumps $Q\mapsto1.2 Q$, raise the current terminal square root above $250$. Each is nonresonant in the limiting matching problem since the growing input has positive logarithmic derivative and the outgoing regular solution has negative logarithmic derivative. The incoming and outgoing geometric ratios $p/f$ stay between $Q$ and $1.2Q$ in the limit. Thus the absolute rates in the added parts are at most $1.2^2/Q<2.06$ for $Q>.70$. Arbitrarily small changes of the old parameters, compact-region convergence, and the summable choice of cap diameters preserve all initial strict inequalities. Any growth of the first polar coefficient in this finite preparation is permissible. Throughout the rest of the construction we take the high square roots above $240$.

Before every target addition, including a preliminary one, make two nonresonant changes successively, each on the current constant end arbitrarily far beyond the previous change.

1. From high square root $Q$, take $b=-1$ for $\xi$ length
$$
         h=\pi/4-\arctan(1/8)=\arctan(7/9)
$$
and return to positive square root $Q/8$.
2. From the new constant end make a positive jump to square root $Q$ again.

At the first exit $F=\cos h+\sin h$ and $P/F=1/8$ in the limiting layer, so the ensuing geometric profile is purely growing. Throughout the negative part $P/F\ge1/8$, and the same lower bound persists in the second change in high-$Q$ units. The limiting absolute rates in this pair are at most $512/Q$, less than $2.14$. For growing input the discrepancy at index $j$ after the first step is proportional to
$$
               9\cos(2jh)-7\sin(2jh).
$$
A zero would imply $\cos((2j+1)h)=0$, impossible by irrationality of $h/\pi$ (again use twice the cosine of twice the angle). The second step is an ordinary positive jump.

We compute $\gamma$ of (3). For a first-order frequency-two solution let $U$ be its cosine entry and $V$ its sine entry in (2). A constant beginning of unit square root has decaying component $(U-V)/2$. With a normalized jump directly to positive square root $\mu$, its transfer to the new regular $U$ is $2/(1+\mu)$ since $V=-\mu U$ there. The outgoing growing geometric coefficient of $F$ is $(1+1/\mu)/2$. Thus by (1) the anisotropy is multiplied by
$$
                  \mu^2\left(\frac{1+1/\mu}{2}\right)^2
                                  \frac{2}{1+\mu}=\frac{1+\mu}{2} .         \tag{4}
$$
For a negative layer of length $h$ before the jump, write $c=\cos h,\ s=\sin h$. In its coordinates the linear transfer matrix at frequency two is the rotation with first row $(\cos(2h),\sin(2h))$ and second row $(-\sin(2h),\cos(2h))$. The unit regular outgoing value with $V=-\mu U$ requires incoming decaying component
$$
                  ((1+\mu)\cos(2h)+(\mu-1)\sin(2h))/2 .
$$
For the first step $\mu=1/8$, and the outgoing geometric coefficient is $c+s$. Hence the product for the first step and (4) at $\mu=8$ for the second step is
$$
        \gamma_{\rm pair}
       =\frac{(c+s)^2}{64}
            \frac{16}{9\cos(2h)-7\sin(2h)}
            \frac{9}{2}=-\frac{16}{33}.                                     \tag{5}
$$
In particular the second step must use the low square root as its own input scale.

For the following target addition the geometric ratio drops at worst to $Q\tan(\pi/4-h_*)>.40 Q$ before the end with square root $\nu Q$. Its rates cost less than $17/Q$ in the limit, so small changes preserve the same geometric margins. At increasing targets take the added bump on a fixed compact interval in scaled coordinates with magnitude tending to zero, and choose the crossing angles or preliminary angles tending to zero. This is possible by the arbitrarily small moment perturbation and simple-root arguments. For every fixed finite $d$ the limiting transfers required in Section 2 at indices $1,\ldots,d$ then stay away from zero for all sufficiently late targets. They tend to those of the positive jump to $\nu$. The diagonal factor tends to $(1+\nu)/2$ by (4). All the polynomial coefficients in (3) for fixed $d$ are bounded over these changes by the same continuity argument. The higher target may have a very small denominator, but it is absent from orders $d<k$.

## 4. Infinite choice and convergence

Treat one pair plus one target addition as a cycle. A preliminary addition, when needed, uses its own cycle. There is a minor scheduling issue if solving the preceding rows through the nonresonant pair changes whether the next row is already zero. We give the choices explicitly.

For target $k$, first perform the pair. If the next row is nonzero, use the solving layer. Otherwise perform one preliminary layer as in Section 1. The next row is then nonzero. Perform another pair, choosing both additions sufficiently far away and the smoothings sufficiently short that this nonzero value persists. This is possible by convergence of the corresponding finite row at either nonresonant addition. Then perform the solving layer. Thus there are at most two cycles per target. After $m$ cycles the high square root is $\nu^m$ times the prepared high value up to the initial parameter changes. The initial terminal rate can in fact be held fixed by taking the initial control inside a compact interval as above.

At each individual step choose the insertion sufficiently far out, then the smoothing sufficiently small, that through the orders $i<k$ the actual new $M_i$ differ from (3) by at most $2^{-m}$, with $m$ the cycle number. Only the earlier orders are specified, so these are finitely many convergent requirements. For the solving layer the limiting input is the one at its limiting crossing, as the equations for orders $i<k$ do not use the newly solved coefficient. For a preliminary layer one can keep the angles in a compact subinterval away from the limiting target zero while meeting the requirements. Use dimensionless transfer coefficients for the particular angle selected. At every step require the tail bounds in Section 2 with an extra additive slack of one in the high-$Q$ scaled units. The low square root differs by the fixed factor eight. We may enforce the bounds directly relative to the suprema of the limiting scaled fields and the comparison field (1), enlarged by a fixed factor, so no a priori bounds on future inputs are required.

For each fixed $i$, after finitely many stages all three steps in each cycle apply (3) to that order. The product of their diagonal coefficients tends to
$$
                        -\frac{16}{33}\frac{1+\nu}{2} ,
$$
of magnitude less than $.49$. This gives boundedness and convergence to zero of $M_i$ by induction. At $i=1$ there is only the small additive error. If the lower coefficients tend to zero at cycle starts, they do so between the steps too by boundedness of the polynomial coefficients and absence of constant terms. The recursion for degree $i$ at cycle starts is then a scalar contraction with additive error tending to zero. Finitely many steps before this recursion begins may set arbitrarily large but finite starting values. This proves the claimed boundedness, in particular for using the uniform tail bounds.

Use the diagonal $C^2$ passage of Section 5 in the third-frequency argument with the following precise change. On the terminal part replaced at each of these steps the absolute rates and all positive-order normal derivative coefficients through any fixed $d$ are bounded, at sufficiently late steps, by $C_d/Q$ for the high square root $Q$. This follows from (1)–(3) and the bounds just proved, including the fixed ratio eight. Choose the preceding cap start far enough out for these estimates, then the actual insertion farther still. As there, at each step choose the old polar disk of normalized radius below $2^{-m}$, use overlap in arclength coordinates, and impose changes off the disk below $2^{-m}$ through the finite old orders $i<k$. Impose summably small relative reductions of the positive radius and meridian height derivative on those compact sets. The compact changes can be made after all the earlier restrictions by going farther out. Retain a fixed fraction of the initial diameter and rate slack. Each new cap changes the reference height by an amount tending to zero and has radius tending to zero. All finite reference profiles are regular with strictly increasing height and positive radius off the poles.

For completeness the summability used in that passage is $\sum_m 1/Q_m<\infty$ with at most three steps per cycle. For a fixed $d$ the finite formal frame in the normalized polar Cartesian charts obeys a linear first-order system with matrix size bounded by $C_d/Q_m$ on the small disks. Here size means an operator norm. The metric derivatives are controlled by $|R''|\le R(C_d/Q_m)^2$ in arclength for the radius $R$. Integrating from the boundary bounds the frame through degree $d$ by a product of factors $1+C'_d/Q_m$ together with the summable compact errors. The Cartesian second derivatives are then $O_d(1/Q_m)$ on the old and the replaced disk separately. Hence the coefficient maps are Cauchy in $C^2$. The reference poles are flat and regular and the coefficientwise metric identities pass to the limit on the same sphere. The rate margin and monotone height give the asserted reach by the ordered normal layers of the finite order proof. The retained quadratic waist coefficient gives the stated expansion.

## 5. The flat-error curve

Apply the cutoff summation in Section 6 of the third-frequency argument. The resulting curve into $C^2$ has the stated formal series, retains the mirrors and preserves the strict margins for sufficiently small amplitude. The first-order waist support in normal angle is $-\cos(2\eta)/3$ by the planar support equation. Thus an opposite axial pair changes its half-chord by $2a/3+O(a^3)$ in absolute value between opposite amplitudes. For the unmarked estimate compare the reference at zero to the image at $-a$. The infinitesimal rigid registration argument there applies without change. Every ambient rigid field has radial component $b\cos\theta+c\sin\theta$ on the reference waist. It averages to zero at the two axial marks $0,\pi$ while the radial change per unit $a$ there is $1/3$. This proves the Hausdorff estimate. The argument makes no inference from vanishing Taylor coefficients about the actual metric error at fixed nonzero amplitude.

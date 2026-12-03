# A whole-circle estimate of the signed metric error after a physical time-moment correction

Fix the meridian $g=dt^2+p(t)^2du^2$, the registered smoothed wide waist, and one of the returned finite potentials. The initial position and frame are fixed by the genuine arclength parametrization of the waist. On each stored time interval $F(t,u)$ is a polynomial in the normalized time and a trigonometric polynomial in $u$. Both $F$ and $F_t$ agree across the stored endpoints. The material derivative in this note is always at fixed $u$.

Put $v=p'$, and define three physical fields from this one potential by
\[
 Z_t=p^{-2}F_{uu}+(v/p)F_t,\quad Z(0)=0,\qquad
 L=\kappa+Z,\quad m=p^{-2}F_u,\quad n=p^{-1}F_t .
\]
Here $\kappa(u)$ is the true smooth initial waist curvature. The radial frame satisfies $e_t=mN,\ T_t=nN,\ N_t=-me-nT$, with $N=T\times e$, and the physical position is $X=X_0+\int T\,dt$. The two Codazzi equations are exact. Write
\[
 w=(\kappa+Z)p^{-1}F_t-p^{-3}F_u^2+p'',\qquad
 I(t,u)=\int_0^t w,\quad J(t,u)=\int_0^t I .
\]
The construction below gives an upper bound on the operator norm of the relative first fundamental form error of this particular $X$ for every $t,u$ in the inspected annulus. It also applies to a proper prefix of the available annulus.

## A finite comparison preserving the cancellations

Divide time at the original knots, all exact joins of the prescribed meridian, and additional fixed points. In one cell of length $h$ use $x=(t-t_0)/h$. Compute polynomials $A,B,C,D,E$ of degree $d$ for $p^{-2},v/p,p^{-1},p^{-3},p''$ with absolute errors $e_A,\ldots,e_E$ on $0\le x\le1$. At the left endpoint form Taylor coefficients from the stated meridian law. Its velocity $v$ is explicitly given on each analytic piece. The higher time coefficients of $p$ follow by one integration. A second application of the same formal Taylor operations at every possible center in the whole cell, with $p$ there enclosed by $p(t_0)+[0,h\sup v]$, bounds the order $d+1$ coefficient for every center. Taylor’s theorem bounds the remainder on length $h$. Integrate the polynomial for $v$ and add its signed remainder enclosure to obtain the next value interval for $p$. The positive lower endpoint in each cell licenses reciprocal powers. The velocity is nonnegative for the chosen profile. All knot times represented as input doubles are exact dyadic constants.

Let $M\ge1$ and let $K_M$ be the actual Fourier partial sum of the original waist through harmonic $2M$. It is a comparison function. For the two curvature plateaus of height difference $\Delta$, switch location $u_0$ and normalized even mollifier $\eta$ supported on $[-1,1]$, the coefficient of $\cos(2ju)$ has absolute value bounded by
\[
 \frac{2\Delta}{\pi j}|\widehat\eta(2j\epsilon)|.
\]
Indeed the Fourier coefficient of the original step is $2\Delta\sin(2ju_0)/(\pi j)$, and convolution multiplies that coefficient by the indicated transform. Integration by parts $r$ times incurs no boundary terms. Summing by an integral gives
\[
 \|\kappa-K_M\|_\infty\le d_\kappa
 =\frac{2\Delta}{\pi}\min_{r\ge1}
 \frac{\|\eta^{(r)}\|_1}{r(2\epsilon M)^r}.
\]
A finite subset of the positive integers suffices on the right. For $\eta$ proportional to $\exp[-1/(1-z^2)]$ inside its support, each derivative is $\exp(-y)P_r(z,y)$, $y=(1-z^2)^{-1}$, with integral polynomial coefficients. Differentiate using $y'=2zy^2$. On a cell reaching $z=1$ bound each monomial by maximizing $y^k\exp(-y)$ at the nearest allowed value to $k$. On the remaining cells take the smaller of that bound and a direct interval evaluation of the polynomial. The half mass and the partial masses used to evaluate the true $\kappa$ are enclosed by two-point Gauss integration with error at most $h_z^5\sup|\eta_{\rm unnorm}^{(4)}|/4320$ on each angular-density cell. The two half-interval factors cancel in $\|\eta^{(r)}\|_1$. These operations require no approximate Fourier coefficients of $\kappa$.

On each cell keep the signed history of the comparison fields
\[
 \widetilde Z_t=A F_{uu}+B F_t,\quad
 \widetilde w=(K_M+\widetilde Z)CF_t-D F_u^2+E,\quad
 \widetilde I_t=\widetilde w,\quad \widetilde J_t=\widetilde I .
\]
All primitives start at zero at the original waist. Carry their exact comparison values across every internal boundary. If the space degree of $F$ is $K$ and its time degree in this cell is $R$, the space degree of the last three fields is at most $b=\max(2M+K,2K)$, including contributions from earlier cells. Their respective time degrees are at most $2d+2R,2d+2R+1,2d+2R+2$. The incoming values at a new cell are functions only of $u$. In particular one can form all three polynomials before taking absolute values. This retains the small difference between the meridian curvature term and the physical quadratic term.

Here are explicit remainder recursions. Let $U_t,U_u,U_{uu}$ bound the indicated derivatives of $F$ and put $c_0=1/\inf p$ in the cell. The coefficient sum of each differentiated angular polynomial, with interval evaluation in time, supplies the three $U$ bounds. Update
\[
 E_Z\mathrel{+}=h(e_AU_{uu}+e_BU_t),\qquad
 Z_*\mathrel{+}=h[(c_0^2+e_A)U_{uu}+\|B\|_\infty U_t].
\]
Then $|Z-\widetilde Z|\le E_Z$ and $|\widetilde Z|\le Z_*$. The absolute error in $\widetilde w$ is at most
\[
 e_w=U_t[(E_Z+d_\kappa)c_0+(\|\kappa\|_\infty+d_\kappa+Z_*)e_C]
       +e_D U_u^2+e_E .
\]
Integrating this nonnegative majorant across cells gives errors $E_I,E_J$ for the two primitives. For a constant cell bound $a$, the increments are $(ha,h I_{\rm old}+h^2a/2)$ in the two consecutive integrations. Use the full-cell endpoints of the nondecreasing majorants for interior estimates. At a grid node one can evaluate the polynomials using true $\kappa$ in place of $K_M$. This extra nodal discrepancy is bounded by $a_w=d_\kappa(c_0+e_C)U_t$ and its two cumulative integrals. The true-to-comparison discrepancy and the nodal discrepancy are separately accounted for.

## Uniform estimates in each angular interval

At equally spaced time-angle nodes $\xi_i=i\pi/n$ evaluate at $x_i=(1-\cos\xi_i)/2$. A time polynomial of degree $q$ becomes an even trigonometric polynomial of degree $q$. The derivative vanishes at a maximum of its absolute value, including the two endpoints by even reflection. The Bernstein inequality $\|P''\|_\infty\le q^2\|P\|_\infty$ and Taylor’s formula give the time norming factor $[1-q^2\pi^2/(8n^2)]^{-1}$ times its largest nodal absolute value, provided the denominator is positive.

Now sample the closed quadrant at $A+1$ angles separated by $a=\pi/(2A)$. The remaining quadrants are supplied by mirror symmetry or the half turn. The comparison fields $w,I,J$ are even and $\pi$-periodic. Their space second derivatives obey the same Bernstein inequality with degree $b$. Linear interpolation between two adjacent nodes costs at most $b^2a^2\|P\|_\infty/8$. A global comparison norm thus follows by dividing the time-enclosed nodal maximum, plus its nodal discrepancy, by $1-b^2a^2/8$. With this global norm known, each individual angular interval uses its own two endpoint maxima plus the nodal discrepancy and that second derivative interpolation error. Add the true-to-comparison discrepancy at the end. The same interpolation applies to $F_t,F_u$ using the finite degree $K$ and their coefficient-sum global bounds. Integration histories for different angular intervals stay separate. Absolute values of odd fields also repeat across reflected intervals.

## The true position bound

Write $\Delta=X_u-pe$. The skew frame defect has axial vector $a_0(t)=-\int_0^t w N$ and $\Delta_t=a_0\times T$. These identities follow by differentiating the radial frame system in $u$ and using the two Codazzi equations. At the waist both errors vanish by the genuine plane waist frame. Integration by parts, using $N\times T=e$ and $e_t=mN$, gives
\[
 \Delta=-Je+\int_0^t JmN+
                 \int_0^t\biggl(\int_0^s I(r)N_r(r)\,dr\biggr)\times T(s)\,ds .
\]
For a fixed angular interval let $W,S,P$ bound $|w|,|I|,|J|$ in each time cell and $c$ bound $(m^2+n^2)^{1/2}$. Then $|\Delta|$ throughout the cell is bounded by the smallest of the following three quantities, evaluated conservatively through the right end:
\[
 \int_0^t(t-r)W(r)\,dr,\qquad
 \int_0^t S+\int_0^t(t-r)S(r)c(r)\,dr,\qquad
 P+\int_0^t P|m|+\int_0^t(t-r)S(r)c(r)\,dr .
\]
All integrals of the nonnegative cell majorants are exact elementary sums, with interval arithmetic applied outwards. If this minimum divided by $\inf p$ is $d_0$, the two normalized derivative columns of the actual position differ from the isometric frame $(T,e)$ by an operator of norm at most $d_0$. Hence the relative Gram operator error is at most $2d_0+d_0^2$ for every point in the time cell and angular interval. Taking running maxima yields a certificate for every prefix. The computed report retains both the responsible material interval and the rational outward bound.

The first application uses the already archived fine single-shape-moment definition, SHA-256 6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3. Fourier degrees, time Taylor orders, enclosure mesh and precision are numerical proof parameters. They leave this $F$, $p$, the waist and $X$ fixed. The estimates are sufficient and can exceed the actual error. This argument covers the annulus supplied by that definition. Closing a regular polar cap, separating unmarked images and bounding the normal tube of the whole closed surface require additional geometry.

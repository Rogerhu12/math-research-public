# A residual in the closed curvature coordinate bounds the positions and normals of the whole negative shoulder

For the area law and the signed frame in [the full periodic Cauchy development](R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md), put $\xi=y/L\in\mathbb R/\mathbb Z$, $L=\oint Jk\,dx$, $d=\lambda z$, $H=J_z/J$, $B=Hd^2$, and $h=J_\ell/J$. Here $z_\ell=J$, $p=1/k$, $m=q/p$, $n=q^2/p-d^2p$, $r=p+q/d$, and $s=p-q/d$. Write $\langle f\rangle=\int_0^1 f\,d\xi$. In the gauge $E(0)=0$ the two curvature equations become
$$
r_z+(v+c)r_\xi=(s-r)/(2z)+Hs(1+d^2r^2),\qquad
s_z+(v-c)s_\xi=(r-s)/(2z)+Hr(1+d^2s^2),
$$
$$
v_\xi=-B(rs-\langle rs\rangle),\quad v(0)=0,\quad c=d/(JL),\qquad L_z=-BL\langle rs\rangle.
$$
They follow by differentiating $\xi=y/L$, using $y_\ell|_x=q/p+E$ and the two conserved laws of the cited development. Choose the time-dependent additive gauge consistently for both profiles. For reflection-symmetric data the center has $m=0$ and remains at zero. At fixed material $x$ the transport speed of $\xi$ is $w=v+m/(JL)$.

**Error in the whole curvature profile.** Take a periodic $C^1$ trial $(\tilde r,\tilde s,\tilde L)$ with residuals $R_r,R_s,R_L$ in these equations using its own primitive, mean and period. Assume throughout the comparison that all four profiles lie in $[m_0,M]$, with $m_0>0$, and both periods are at least $L_0>0$. Set $e=\|r-\tilde r\|_1+\|s-\tilde s\|_1$, $b=|L-\tilde L|$ and $T=\|\tilde r_\xi\|_1+\|\tilde s_\xi\|_1$. The upper distribution derivatives obey
$$
\begin{aligned}
e' &\le [H(1+4d^2M^2)+2BMT]e+
             dT b/(J L_0^2)+\|R_r\|_1+\|R_s\|_1,\\
b' &\le B\tilde L M e+|R_L|.
\end{aligned}
$$
Indeed $\|v_\xi\|_\infty\le BM^2$, $\|v-\tilde v\|_\infty\le 2BM e$, and $|c-\tilde c|\le d b/(J L_0^2)$. The local Lipschitz bound for the two regular source terms in the sum norm is $H(1+3d^2M^2)$. In the two scalar sign inequalities the exchange contributes $(\operatorname{sgn}\delta r-\operatorname{sgn}\delta s)(\delta s-\delta r)/(2z)\le0$. The period term proportional to $\langle rs\rangle b$ also has favorable sign. Integrate first above $z=\epsilon$, then send $\epsilon$ to zero using the common continuous Cauchy traces. The estimate uses true residual integrals. A difference between two numerical resolutions does not furnish those integrals.

**Transport of the material area weight and frame.** Let $a=x_\xi=Lp/J>0$. Differentiating the identity $x_z+w x_\xi=0$ gives $a_z+(aw)_\xi=0$ and $\int a=P$, the waist period. A time-dependent material lift changes the displayed identity unless its additive reference is matched. Write $U=(T,V,N)$ for the orthonormal frame, with $T$ along increasing $x$. The world equations are
$$
(\partial_z+w\partial_\xi)U=UC/J,\qquad
(\partial_z+w\partial_\xi)X=V/J,\qquad
U_\xi=ULD,\qquad X_\xi=LpT ,
$$
$$
C=\begin{pmatrix}0&0&-m\\0&0&-n\\m&n&0\end{pmatrix},
\qquad
D=\begin{pmatrix}0&hp&-1\\-hp&0&-q\\1&q&0\end{pmatrix}.
$$
Let $b_U=\int a|U-\tilde U|_F$ and $b_X=\int a|X-\tilde X|$. Trials need only have certified norms and residuals in these equations. With $R_{Uz},R_{Xz}$ denoting residuals measured at the trial's own $\tilde w$,
$$
\begin{aligned}
b_U'&\le\int a\,[|\tilde U|_{\rm op}|C-\tilde C|_F/J+
        |w-\tilde w|\,|\tilde U_\xi|_F+|R_{Uz}|_F],\\
b_X'&\le b_U/J+\int a\,[|w-\tilde w|\,|\tilde X_\xi|+|R_{Xz}|].
\end{aligned}
$$
The term $(U-\tilde U)C$ has zero Frobenius inner product with $U-\tilde U$ since $C$ is skew. Conservation of $a$ accounts for the transport integral, including its spatially varying speed. In particular $m=d(r-s)/(r+s)$ and $n=-2d^2rs/(r+s)$. Each partial of $m$ has absolute value at most $d/m_0$ and each partial of $n$ has absolute value at most $2d^2$. These bounds and $L_0$ control $C$ and $m/(JL)$ directly. With $a\le a_{\max}$, the right sides are bounded by $e,b$, the integrals of the residuals and the displayed trial derivative suprema. Those angular frame derivatives involve $p,q$ through $D$ and their own residuals. No pointwise curvature derivative or separately validated anchoring world trajectory is necessary.

At each depth one point of the closed circle has $|U-\tilde U|_F\le b_U/P$. Integrate the angular equation starting there, using again skewness for its homogeneous part. Thus
$$
\|U-\tilde U\|_\infty\le b_U/P+
 \int [|\tilde U|_{\rm op}|LD-\tilde L\tilde D|_F+|R_{U\xi}|_F].
$$
The same argument for $X_\xi$ gives
$$
\|X-\tilde X\|_\infty\le b_X/P+\int[Lp\,|T-\tilde T|+
 |\tilde T|\,|Lp-\tilde L\tilde p|+|R_{X\xi}|].
$$
The two average anchor points may differ. The estimates concern the entire circle at the same normalized curvature coordinate. Where a specified material chart is required, the increasing primitive $x_\xi=Lp/J$ and a common origin give the additional registration bound by integration and division by the positive lower slope.

For unit trial and exact normals, the error in $N\cdot A(X-O-r_0N)$ is at most $\|A\|(\epsilon_X+(\|\tilde X-O\|+2r_0)\epsilon_N)$, where $\epsilon_X,\epsilon_N$ are the last two uniform bounds. The exact principal bounds from the Cauchy theorem can be used with that estimate and the positive flow criterion for the complete closed sphere. The adjoining cap and the waist still require their own coverage. Obtaining a numerical certificate requires enclosing the trial and all residual integrals over the complete space–depth domain.

**Certificate data.** Partition one complete periodic mass circle times the entire depth interval. The inputs are lower and upper profile and period bounds, initial $L^1$ and weighted frame/position errors, enclosed residual integrals in both curvature equations and the period equation, the two depth and two angular residuals for the frame and position, and bounds for the trial's angular total variation and frame derivatives. Periodicity, the world sign, and the origin gauge are part of the data. A positive upper ODE comparison for $(e,b,b_U,b_X)$ gives the full world and normal discrepancies above. Interfaces between trial cells need either continuous traces or explicit jump charges in those integrals.

The normalized-curvature PDE trial, the independently advanced world frame, and a single Hermite position interpolant in the material chart are three different representations. The latter has its own exact derivatives. To transfer an exact-PDE support or focal estimate to that interpolant requires its own verified normal or second-form comparison as applicable. Conversely, a direct interval certificate on the interpolant does not certify the ideal Gauss–Codazzi metric, and a small two-grid discrepancy in material second derivatives is not a PDE residual certificate.


### Relative supremum error for the second form

A bound for the frame in the sup norm leaves the second form open. Put $P=\log r$, $Q=\log s$ and $\Delta=\max(\|P-\tilde P\|_\infty,\|Q-\tilde Q\|_\infty)$ on the unit mass circle. The first source in these variables is $(1/(2z)+H)e^{Q-P}-1/(2z)+Hd^2e^{Q+P}$, and the second interchanges $P,Q$. For two states, the first exponential contributes a positive divided difference times $(Q-\tilde Q)-(P-\tilde P)$. At an active absolute maximum this has favorable sign in the respective sign inequality. The remaining exponential costs at most $2Hd^2M^2\Delta$. Accordingly
$$
 D^+\Delta\le 2Hd^2M^2\Delta+
 (\|v-\tilde v\|_\infty+|c-\tilde c|)
 \max(\|\tilde P_\xi\|_\infty,\|\tilde Q_\xi\|_\infty)
 +\max(\|R_r/\tilde r\|_\infty,\|R_s/\tilde s\|_\infty).
$$
Use the preceding integral comparison for the velocity and period terms. Integration above $\epsilon>0$ followed by the positive continuous initial trace removes the degenerate endpoint. The same maximum argument works in a closed backward domain when its two true speeds and all inflow values have been enclosed.

The factors $e^{\pm\Delta}$ enclose the ratios of the true and trial $k=2/(r+s)$ and of $-n=2d^2rs/(r+s)$ by homogeneity, monotonicity and positivity. At zero the latter quantities both vanish. Since $m/d=\tanh((P-Q)/2)$, $|m-\tilde m|\le d\Delta$. Thus a weak circular arc receives a relative error in its small longitudinal curvature. The trial's logarithmic angular derivatives occur in place of its unweighted curvature-radius derivatives.

For values at the same material point, integrate $x_\xi=Lp/J$ with the same material origin. Control of its inverse, using a positive lower slope, and the trial's angular moduli must be added to the error bounds at the same $\xi$. An angular displacement at most $\eta$ adds at most $\eta\max(\|\tilde P_\xi\|_\infty,\|\tilde Q_\xi\|_\infty)$ to the logarithmic error. In the resulting common $x,z$ chart, the ideal world derivatives are
$$
 X_x=JT,\quad X_z=V/J,\quad X_{xx}=-J J_\ell V+J^2 kN,\quad
 X_{xz}=J_z T+mN,\quad X_{zz}=(nN-J_z V)/J^2 .
$$
With $u=x/R$, each $u$ derivative contributes a factor $R$. These formulas and the frame bounds require no derivative of $k$. A comparison to the true derivatives of a single Hermite position, including all first- and second-derivative terms of any blend, is still necessary for the physical joining region. None of the sup residual integrals has yet been certified numerically for the archived two-grid calculation.

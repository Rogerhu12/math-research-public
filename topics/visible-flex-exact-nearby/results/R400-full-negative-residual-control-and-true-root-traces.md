# R400. Full-frequency a posteriori control of the true negative evolution and its first angular root trace

This result supplies a directly checkable error inequality for the actual negative Gauss--Codazzi system used in R391--R392. It controls the physical mixed row and its first angular derivative at the simple root, and the actual characteristic return. It is an estimate for a continuous approximate solution with a rigorously bounded residual, not an inference from agreement of two grids. The scalar inequalities below have no unbounded adverse coefficient at either degenerate end.

A numerical certificate must still supply the complete initial-function error, continuous residual bounds, and finite supersolutions of these inequalities. No such numerical pass is asserted here.

## 1. The actual system and its two dissipative normalizations

Use a fixed time coordinate $0\le t\le T$, increasing with meridian arclength $s$, and write
$$
 d=s_t\ge0,\qquad c=d/a,\qquad \beta=d\,a_s/a,\qquad
 n=\sqrt{-K}>0\quad(0<t<T),\qquad q=n_t/n .
$$
Here $a>0$ and $K<0$ belong to the same fixed radial metric. In the applications $n$ vanishes linearly in $t$ at the two ends, $d$ also vanishes linearly, and $\beta\ge0$. For the original oscillator one can take $x=x_*\sin^2t$, $T=\pi/2$ and the exact $s_x$ of R392. Compactly supported changes of the negative radial metric keep the endpoint hypotheses.

The physical variables are $u=B/C$ and $v=1/C<0$, in the original material angle $\theta$. Their complete equations are
$$
\begin{split}
 u_t&=c(uu_\theta-n^2vv_\theta)
                  -\beta u(1+u^2-n^2v^2),\\
 v_t&=c(uv_\theta-vu_\theta)
                  +\beta v(1-u^2+n^2v^2).                       \tag{1}
\end{split}
$$
The angle is periodic; all suprema below are over its entire circle. No angular projection is made.

On an initial portion of the interval define
$$
 P=u/n-v,\qquad Q=-u/n-v .
$$
Direct substitution in (1) gives
$$
\begin{split}
 P_t+cnQ P_\theta&=\frac q2(Q-P)+\beta Q(1+n^2P^2),\\
 Q_t-cnP Q_\theta&=\frac q2(P-Q)+\beta P(1+n^2Q^2).              \tag{2}
\end{split}
$$
At the genuine waist $u/n\to0$, so $P(0)=Q(0)=-v(0)$. The matrix of the possibly singular linear term is
$$
 \frac q2\begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
$$
Its logarithmic norm for the maximum norm is $\max\{-q,0\}$, which vanishes near the waist. This statement also follows immediately by evaluating the signed derivative of whichever component has the largest absolute value.

On a final portion use instead
$$
 X=u-nv,\qquad Y=-u-nv .
$$
Their equations are
$$
\begin{split}
 X_t+cY X_\theta&=\frac q2(X+Y)+\beta Y(1+X^2),\\
 Y_t-cX Y_\theta&=\frac q2(X+Y)+\beta X(1+Y^2).                  \tag{3}
\end{split}
$$
The linear matrix is now $q\begin{pmatrix}1&1\\1&1\end{pmatrix}/2$ and its maximum-norm logarithmic norm is $\max\{q,0\}$, zero near the final root. Thus (2) and (3) remove the adverse singularity at opposite ends. They do not require $n$ to have a unique interior maximum.

Choose a fixed switching time $t_s\in(0,T)$. In (2) use
$$
 w=cn,\qquad z=n^2,\qquad \zeta=\max\{-q,0\},
$$
and in (3) use
$$
 w=c,\qquad z=1,\qquad \zeta=\max\{q,0\}.                        \tag{4}
$$
It suffices that these coefficients, including $\zeta$, are integrable on their assigned subintervals. This holds when the chosen coordinates have the stated simple endpoint behavior.

## 2. A closed three-jet majorant

Let $(\bar u,\bar v)$ be a continuous approximation, piecewise $C^1$ in time and at least $C^3$ in angle. Define its actual physical residuals by
$$
\begin{split}
 R_u&=\bar u_t-c(\bar u\bar u_\theta-n^2\bar v\bar v_\theta)
                   +\beta\bar u(1+\bar u^2-n^2\bar v^2),\\
 R_v&=\bar v_t-c(\bar u\bar v_\theta-\bar v\bar u_\theta)
                   -\beta\bar v(1-\bar u^2+n^2\bar v^2).         \tag{5}
\end{split}
$$
In particular these are functions on continuous time-angle cells, not errors only at interpolation nodes. Metric-enclosure error must be included when bounding them.

Apply the same early or late transformation to the approximation. Let $H_j(t)$ be an upper bound for the larger supremum of its two transformed $j$th angular derivatives, for $j=0,1,2,3$. Choose physical residual bounds
$$
 \|\partial_\theta^jR_u\|_\infty\le r_{u,j},\qquad
 \|\partial_\theta^jR_v\|_\infty\le r_{v,j},\qquad 0\le j\le2.
$$
The corresponding pair residual is bounded by
$$
 r_j=
 \begin{cases}
 r_{u,j}/n+r_{v,j},&0<t\le t_s,\\
 r_{u,j}+n r_{v,j},&t_s\le t<T .
 \end{cases}                                                   \tag{6}
$$
The early quotients must be integrable at zero. This is readily checked by enforcing the waist time jets of $\bar u$ and factoring its residual before dividing by $n$.

For nonnegative scalar functions $E_0,E_1,E_2$ put $A_j=H_j+E_j$ for $j\le2$, and define the binomial product of jets in the usual way. The following explicit differential inequalities are sufficient:
$$
\begin{split}
 E_j' \ \ge\ {}&
 \zeta E_j+
 |\beta|\left[
 E_j+3z\!\!\sum_{i+k+\ell=j}
       \frac{j!}{i!k!\ell!}\,E_iA_kA_\ell\right]+r_j\\
 &+w\left[
 \sum_{k=1}^j{j\choose k}A_kE_{j-k+1}
 +\sum_{k=0}^j{j\choose k}E_kH_{j-k+1}
 \right],\qquad j=0,1,2 .                                     \tag{7}
\end{split}
$$
An empty sum is zero. Only $H_0,\ldots,H_3$ and residual derivatives through order two enter. The right sides are polynomials with nonnegative coefficients in the $E_j$, apart from their known time-dependent coefficients. Hence they are suitable for ordinary outward interval integration and a first-exit check.

Initially take $E_j(0)$ at least the full $C^j$ error of the transformed initial pair. If both $\bar u/n$ and $u/n$ tend to zero in $C^2_\theta$, and $v,\bar v$ have their initial limits in that same angular topology, it is enough to enclose $\partial_\theta^j(v(0)-\bar v(0))$. These are limits of the genuine local waist branch, supplied by its regular waist construction or the previously proved waist lift; they are not consequences of (7). Without those limits one must instead supply the full transformed initial-jet error in the first sentence. At the switch transfer
$$
                 E_j(t_s^+)\ge n(t_s)E_j(t_s^-).                 \tag{8}
$$
If an approximation is instead represented with a jump at a time node, add the exact bound for its transformed angular-jet jump to the corresponding $E_j$. No jump is discarded.

Then the larger supremum of the two true transformed errors, differentiated $j$ times in angle, is at most $E_j$ on each subinterval. In particular on the final interval
$$
                    \|\partial_\theta^j(u-\bar u)\|_\infty
                    \le E_j,\qquad 0\le j\le2 .                 \tag{9}
$$

To prove this, subtract the approximate equation from the true equation, using the true characteristic speed to transport the error. After $j$ angular differentiations, the transport commutators in the first component have the form
$$
 -w\sum_{k=1}^j{j\choose k}Q_k\,\delta P_{j-k+1}
 -w\sum_{k=0}^j{j\choose k}\delta Q_k\,\bar P_{j-k+1}
$$
in the early variables; the other row and the late variables have the same absolute bounds. These are exactly the two sums in (7). The difference of the cubic reaction is bounded by three products with one error factor and two factors bounded by $A$, giving its multinomial sum. The linear reaction contributes $|\beta|E_j$.

The singular $q$ matrix is unchanged by angular differentiation and has the logarithmic norms computed above. At a spatial point and signed component attaining the largest absolute error, its contribution is therefore at most $\zeta E_j$. The upper Dini derivative of each full-circle error norm satisfies (7). Positive scalar comparison proves the claim. One can first start at any $\eta>0$ and then let $\eta\downarrow0$; the transformed initial jets have a limit, and all coefficients retained in (7) are integrable. The discarded sign-definite $q$ term causes no loss in this passage. The same argument uses $T-\eta$ at the other end.

For clarity the transport contributions for $j=0,1,2$ are respectively
$$
\begin{split}
 &wE_0H_1,\\
 &w\{E_0H_2+(A_1+H_1)E_1\},\\
 &w\{E_0H_3+(A_2+2H_2)E_1+(2A_1+H_1)E_2\}.
\end{split}
$$
Thus the estimate uses a third derivative of the known approximation, not a third derivative of the unknown error.

## 3. Recovering the unweighted first derivative of v

The late normalization bounds $n(v-\bar v)$, which alone does not control the root value of $v$. Recover it from its unscaled transport equation. This step is essential.

Assume $\beta\ge0$ on the final interval, as for the actual negative metrics in use. Write
$$
 h_j=\|\partial_\theta^j\bar u\|_\infty,\quad
 k_j=\|\partial_\theta^j\bar v\|_\infty,\quad
 U_j=E_j,\quad M_j=h_j+U_j,\quad N_0=k_0+V_0 .
$$
The displayed $h_j,k_j$ may throughout be replaced by rigorous upper enclosures. Nonnegative $V_0,V_1$ with initial values at least $E_0(t_s^-),E_1(t_s^-)$ suffice if
$$
\begin{split}
 V_0'\ge{}&
 \{c h_1+\beta(1+3n^2N_0^2)\}V_0+cN_0U_1\\
 &+\{c k_1+\beta k_0(2h_0+U_0)\}U_0+r_{v,0},                    \tag{10}\\
 V_1'\ge{}&
 \beta(1+3n^2N_0^2)V_1+cN_0U_2+c h_2V_0+c k_2U_0\\
 &+\beta\{(2h_0+U_0)k_1U_0+
            3n^2(2k_0+V_0)k_1V_0\\
 &\hspace{37mm}+2(M_0M_1V_0+k_0M_1U_0+k_0h_0U_1)\}
       +r_{v,1}.                                               \tag{11}
\end{split}
$$
They give
$$
 \|v-\bar v\|_\infty\le V_0,\qquad
 \|v_\theta-\bar v_\theta\|_\infty\le V_1 .                       \tag{12}
$$

Here is the cancellation that prevents an extra unknown derivative. With $D=\partial_t-cu\partial_\theta$, equation (1) gives
$$
 Dv=-cv u_\theta+\beta v(1-u^2+n^2v^2).
$$
Differentiating, the derivative of the transport speed cancels the term $-cv_\theta u_\theta$, leaving the exact equation
$$
 Dv_\theta=-cv u_{\theta\theta}
       +\beta\{(1-u^2+3n^2v^2)v_\theta-2vuu_\theta\}.             \tag{13}
$$
In particular no third derivative of $u$ is needed for (11).

Subtracting the approximate $v$ equation, at the true speed, gives
$$
\begin{split}
 D\delta v={}&-cv\,\delta u_\theta-c\bar u_\theta\delta v
                   +c\delta u\,\bar v_\theta-R_v\\
 &+\beta\{[1-u^2+n^2(v^2+v\bar v+\bar v^2)]\delta v
                     -\bar v(u+\bar u)\delta u\}.
\end{split}
$$
The nonpositive diagonal term $-\beta u^2\delta v$ may be dropped in the signed maximum estimate. This proves (10). Subtract (13) and its approximate version to obtain (11): its three product errors are
$$
 \delta v\,u u_\theta+\bar v\,\delta u\,u_\theta
                         +\bar v\,\bar u\,\delta u_\theta .
$$
The remaining coefficient difference is
$[-(u+\bar u)\delta u+3n^2(v+\bar v)\delta v]\bar v_\theta$.
The changed transport speed contributes $c\delta u\,\bar v_{\theta\theta}$ and the residual is $(R_v)_\theta$. These are precisely the terms listed in (11).

If all the bounds in (7), (10), (11) stay finite with bounded approximate jets, $c,\beta$ are integrable, and $\bar v$ remains separated from zero by more than $V_0$, the estimates reach the actual simple root. On compact strict subintervals the usual smooth solution and characteristic computations apply. For the endpoint, the first angular derivative of the $u$ equation has an integrable bound in terms of the bounded $C^2$ jets of $u$ and $nv$; it contains no $q$ term. Thus $u,u_\theta$ have uniform limits. Along the central $u$ characteristics, (13) has an integrable bound and the characteristic maps converge to $C^1$ diffeomorphisms. This gives a uniform continuous limit of $v_\theta$ in those labels and then in the material angle, and the same holds for $v$. Consequently the root traces of $u,v$ are genuinely $C^1$; (9) for $j=0,1$ and both bounds in (12) remain valid there in the classical sense. The second angular derivative in (9) is only a $W^{2,\infty}$ bound at the root, interpreted almost everywhere by weak-* convergence when the approximate second derivative has its stated limit. Continuity or strong convergence of $u_{\theta\theta}$ at the root is not claimed.

This argument can also prevent finite-time breakdown of a known local waist solution: the bounded first derivatives and $v$ separated from zero allow ordinary continuation at every strictly negative time. It is not necessary to assume a root $C^1$ trace in order to certify one by the estimates.

## 4. Exact error formulas for the whole physical mixed trace

At the root let
$$
 \nu_0=\inf_\theta|\bar v|,\qquad \nu=\nu_0-V_0>0,\qquad
 \bar B=\bar u/\bar v .
$$
With the final values of the scalar bounds,
$$
 \|B-\bar B\|_\infty
 \le \frac{U_0}{\nu}+\frac{h_0V_0}{\nu\nu_0}
 =:\epsilon_B .                                                \tag{14}
$$
Since $B_\theta=u_\theta/v-uv_\theta/v^2$, one has the full-circle bound
$$
\begin{split}
 \|B_\theta-\bar B_\theta\|_\infty\le{}&
 \frac{U_1}{\nu}+\frac{h_1V_0}{\nu\nu_0}
 +\frac{U_0(k_1+V_1)+h_0V_1}{\nu^2}\\
 &+\frac{h_0k_1(2k_0+V_0)V_0}{\nu^2\nu_0^2}
 =:\epsilon_{B,1}.                                             \tag{15}
\end{split}
$$
These follow by subtracting the quotients, not by differentiating a numerical reciprocal without an error bound. Local angular enclosures for $h_j,k_j$ can sharpen (15) on each cell. At a reflection axis $u=\bar u=v_\theta=\bar v_\theta=0$ exactly, so the last two terms vanish and the actual derivative comparison only uses $U_1$ and $V_0$.

For the inward primitive used in R399, $Q'=-a_*^2B$. Therefore
$$
 \|Q'-\bar Q'\|_\infty\le a_*^2\epsilon_B,\qquad
 \|Q''-\bar Q''\|_\infty\le a_*^2\epsilon_{B,1}.                  \tag{16}
$$
In the even, $\pi$-periodic symmetry, every value of either primitive occurs on $[0,\pi/2]$. Subtracting any additive constant,
$$
 |{\rm osc}\,Q-{\rm osc}\,\bar Q|
          \le\frac\pi2 a_*^2\epsilon_B .                         \tag{17}
$$
Indeed the difference of oscillations is at most the oscillation of $Q-\bar Q$, bounded by the interval length times its derivative supremum. Thus a verified run of the above scalar comparison and continuous angular enclosures can place the *entire actual negative trace* in either R399 box, including its asymmetric $-2\le Q''\le1.15$ version. Membership of a finite Fourier polynomial is not substituted for this check.

## 5. True characteristic and symmetric three-orbit verification

The two forward characteristic speeds in material angle are $cnQ,-cnP$ on the first interval and $cY,-cX$ on the second. The exact speeds differ from the approximate speeds by at most $wE_0$; the latter have angular Lipschitz bound $wH_1$. Set
$$
 \Lambda=\int_0^T wH_1\,dt,\qquad
 \Lambda_*=\int_0^T w(H_1+E_1)\,dt,\qquad
 \delta=e^\Lambda\int_0^T wE_0\,dt .                             \tag{18}
$$
Here the early and late functions are joined using (8). Both exact forward flows and exact backward foot maps differ from their approximate counterparts, started with the same endpoint label, by at most $\delta$. This follows by the scalar characteristic Gronwall inequality, forward or backward; the common exponential in (18) bounds both directions.

Let $L_+,L_-$ denote the actual full foot maps with the convention
$F=L_+\circ L_-^{-1}$. They are increasing lifts, and the approximation has corresponding maps $\bar L_\pm,\bar F$. The exact inverse of either foot map has Lipschitz constant at most $e^{\Lambda_*}$, and the approximate maps have Lipschitz constant at most $e^\Lambda$. The inverse feet themselves are the forward flows, whose error with common initial label has already been bounded by $\delta$. Decomposing the two compositions therefore needs only one approximate-map Lipschitz bound and gives
$$
                \|F-\bar F\|_\infty
           \le\delta(1+e^\Lambda).                   \tag{19}
$$
One may replace either exponential by a sharper certified derivative bound. This estimate concerns the actual nonlinear characteristic maps, not a radial reference optical length.

In the actual even, $\pi$-periodic symmetry, choose lifts with
$L_+(0)=-L_-(0)=b_0>0$ and $RFR=F^{-1}$ for $R\theta=-\theta$.
Then $F(-b_0)=b_0$. Put
$$
                        b_1=\pi-F(\pi/2).
$$
Reversibility gives $F(b_1)=\pi/2$. The single scalar equality $b_1=b_0$ implies
$$
 F(b_0)=\pi/2,\quad F(\pi/2)=\pi-b_0,\quad
 F(\pi-b_0)=\pi+b_0, \qquad F^3(\pi/2)=3\pi/2 .                 \tag{20}
$$
Taking $\bar b_0=\bar L_+(0)$, the error of $b_1-b_0$ is bounded by the right side of (19) plus $\delta$, hence by $\delta(2+e^\Lambda)$. This error comparison does not require the approximation to satisfy the reversibility identity exactly. Consequently two rigorously certified opposite signs, along a continuous family of actual negative solutions, imply a true symmetric three-orbit by the intermediate value theorem. Such continuity follows from the same finite majorants applied to metric and data differences, included in the physical residuals, provided the common coordinate and endpoint factors retain the integrability in (6).

This conclusion fixes that finite orbit only. It does not assert $F^3$ is the identity lift on the whole circle, does not identify the positive and negative root tensors, and does not dispose of Airy phase or other seam equations. Those conditions must still be checked in the same actual closed-surface construction.

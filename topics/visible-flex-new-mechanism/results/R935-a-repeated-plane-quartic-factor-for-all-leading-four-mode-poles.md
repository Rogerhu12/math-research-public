# A repeated plane-quartic factor characterizes simultaneous leading-pole cancellation in the balanced four-mode model

Fix a four-kernel center and one simple mixed $3,13$ ray as in the [balanced seventh-work limit](R935-the-four-kernel-quartic-Schur-limit-for-balanced-seventh-work.md). Keep the same real angular phases and physical cofactor convention. This result characterizes the critical curves of a finite-dimensional quartic limiting model by an exact algebraic condition. It gives necessary simultaneous leading-coefficient cancellations for any regular small-detuning all-order construction in this setting. A critical curve of the limiting model alone does not solve the full fixed-metric equation at any nonzero detuning.

## The scaled action and its scope

Let $\mathcal P_4$ be the four-mode quartic in the meridian-work normalization and $P=C\mathcal P_4$, where $C=2\pi\sqrt{\sigma^2-q^2}>0$. The two secondary reduced-Hessian coordinates satisfy $M/\epsilon\to D$, with $D$ real diagonal, nonsingular of signature $(1,1)$; in the primary-normalized secondary basis the diagonal entries are $C(k^2-1)s_0/k^2$ and $-C(l^2-1)(1-s_0)/l^2$. The primary angular ratio is denoted by $x$, with selected base $x_0$. Write $h=\nabla_u P(1,x_0,0)$ for the secondary gradient, and
\[
 S=-D^{-1}h .
\]
Both secondary couplings are nonzero. The fifth-pole balance of the preceding theorem is exactly $h\cdot S=0$, equivalently $S^TDS=0$. In particular $S$ is nonzero. The primary ray has $P=P_x=0$, $P_{xx}\ne0$ at $(1,x_0,0)$.

The scaled physical primary and secondary amplitudes are $\sqrt\epsilon(r,rx,ru)$. The limit of the action divided by $\epsilon^2$ is
\[
 G_0(r,x,u)=\tfrac12 r^2 u^TDu+r^4P(1,x,u).
\]
Here is the precise coefficientwise meaning when comparing this algebraic model with the actual problem. Fix a Taylor order first. Suppose all complementary linear equations needed for that order have uniformly bounded finite-mode inverses or regular bordered projections as the four-mode center is approached. Formal complement elimination then gives a Taylor polynomial in ordinary four-mode amplitudes with quadratic part $\tfrac12 Y^TMY$, quartic part $P_{4,\epsilon}$ and homogeneous parts $P_{2j,\epsilon}$ for $j\ge3$, smooth and bounded through the chosen order. Half-turn symmetry removes odd terms. This is finite recursive substitution in the [rotation action](R935-the-global-Cayley-rotation-action-and-the-eighth-degree-reading-of-seventh-work.md); a complementary field solved to degree $d$ determines stationary action coefficients through $2d+1$. Under the stated scaling the coefficient of $P_{2j,\epsilon}$ is $\epsilon^{j-2}$ after division by $\epsilon^2$. The retained secondary and transverse primary implicit equations have invertible constant blocks $D$ and $P_{xx}$ after the usual radial factors are removed. Their Taylor coefficients are obtained by finite arithmetic and these fixed inverses. Thus at each fixed order the leading pole coefficient equals the corresponding stationary coefficient of $G_0$. If the unscaled radial coefficient multiplies $r^{2j}$, its leading scale is $\epsilon^{2-j}$. No exchange of an infinite sum with a limit is used. A bound for the actual complementary inverses at all orders is not obtained from this calculation. The *quartic model* itself, once constructed, needs no additional spatial solves to test its all-order critical curve.

## Equivalence with a singular branch of a plane quartic

Set $s=r^2$. At $r\ne0$ the secondary and angular stationarity equations are
\[
 Du+sP_u=0,\qquad P_x=0 .
\]
At $s=0$ they select $(x,u)=(x_0,0)$. Their Jacobian in $(u,x)$ is block triangular with diagonal $D,P_{xx}$, so they determine unique analytic $u(s),x(s)$ and $u'(0)=S$. The load equation at a critical point is $u^TDu+4sP=0$. If it holds for positive loads accumulating at zero, analytic uniqueness gives a full local interval on this branch. The action is constant there and has limit zero at the origin. Combining $G_0=0$ with the load equation gives separately
\[
 u^TDu=0,\qquad P=0 .
\]
A real binary form of signature $(1,1)$ has exactly two null lines. The nonzero derivative $S$ selects one, hence $u=tS$, with $t=s+O(s^2)$. Define the real plane quartic
\[
 p(x,t)=P(1,x,tS).
\]
On the critical branch $p=p_x=p_t=0$, since $p_t=P_u\cdot S$ and $Du=-sP_u$ with $u=tS$.

Conversely $p_x(x,t)=0$ has the unique analytic graph $x=x(t)$ through the base by $p_{xx}\ne0$. If $p(x(t),t)=0$ identically, differentiation gives $p_t=0$. The secondary gradient $P_u(1,x(t),tS)$ is perpendicular to $S$. In dimension two its direction is therefore $DS$, and it equals $c(t)DS$ with $c(0)=-1$. Choosing $s=-t/c(t)$ gives $s>0$ for every sufficiently small $t>0$, with $s'(0)=1$. The secondary, angular and radial critical equations now all hold. This constructs the nonconstant local branch of the quartic model and proves necessity and sufficiency of the plane condition.

There are equivalent finite tests:

1. The polynomial $p$ has a repeated real factor through $(x_0,0)$ whose zero curve varies with $t$. Indeed $p$ and $p_x$ vanish on the common analytic graph. The irreducible polynomial component containing it is not independent of $x$, and must divide $p$ with multiplicity at least two in characteristic zero. It can be chosen real: a nonreal factor and its distinct complex conjugate cannot share an entire real analytic graph. Conversely a repeated factor through the base gives the requisite common graph, since $p_{xx}\ne0$ forces its multiplicity to be precisely two locally and its $x$ derivative to be nonzero there. Only linear and quadratic repeated factors are possible for a plane quartic.
2. The coefficients of $p(x(t),t)$ through degree twelve all vanish. If the graph is not a common component, its order of contact with $p=0$ equals the local intersection multiplicity of $p$ and $p_x$ because $p_x=0$ is a smooth graph there. The complex projective Bézout bound is at most $4\cdot3=12$. Any common factors away from the base may first be removed as local units, decreasing the degree bound. A common factor through the base is already the first case. Thus vanishing through degree twelve is sufficient, and necessity follows from the identity. Coefficients can be computed recursively by solving the regular scalar equation $p_x=0$ one degree at a time.
3. In shifted coordinates $z=x-x_0$, write $a=-p_{xt}/p_{xx}$ at the origin. A repeated line has to be $z-at$, and is equivalent to the polynomial identities $p(x_0+at,t)=p_x(x_0+at,t)=0$. If this line condition fails, the only remaining possibility is
\[
 p(x_0+z,t)=c_{20}\,(z-at+Bz^2+C_1zt+D_1t^2)^2,\qquad
 c_{20}=p_{xx}/2\ne0 .
\]
The cubic coefficients of $z^3,z^2t,zt^2$ uniquely determine $B,C_1,D_1$ in succession. All coefficients of the proposed square can then be checked directly. This gives two short independent numerical diagnostics in addition to the contact coefficients; small floating residuals by themselves do not certify polynomial identities.

## The next leading coefficient after the seventh one

Now use the work-normalized quartic $\mathcal P_4$ for the derivative symbols. Let $a=-H_{xS}/H_{xx}$ and $T=S+aV_{13}$. The second derivative of the angular stationary plane value is $\chi=H_{SS}-H_{xS}^2/H_{xx}$. If $\chi=0$, the next leading radial coefficient of the **full scaled model**, including both secondary variables, is
\[
 [r^{10}]G_{0,\mathrm{stat}}=\frac C6\,D^3\mathcal P_4[T,T,T].
\]
To verify that the secondary direction off the null line introduces no additional term at this order, write $u=sS+s^2U+O(s^3)$, $x=x_0+sa+O(s^2)$. Differentiating the two stationary equations gives $DU=-(P_{uu}S+aP_{ux})$. Hence $S^TDU=-C\chi=0$. As $D$ is nonsingular of signature $(1,1)$ and $S$ is null, $U$ is parallel to $S$ and $U^TDU=0$. In the coefficient of $s^3$ in $G_0/s^2=(2s)^{-1}u^TDu+P(1,x,u)$, the unknown third secondary coefficient cancels by $DS+h=0$, and the second angular coefficient cancels by $P_{xx}a+P_{xu}S=0$. The terms involving $U$ sum to $-\tfrac12 U^TDU$, leaving exactly the displayed cubic derivative. Accordingly, on a regular unfolding whose exact fifth- and seventh-zero selection approaches this center, the leading physical ninth work, when its requisite lower jet exists, is $\lim_{\epsilon\to0}\epsilon^3 O_9=(20C/6)D^3\mathcal P_4[T,T,T]$. The factor twenty follows from the ordinary-coefficient action identity for ninth work.

The general finite test above is deliberately phrased as an identity of a critical branch, not as equality of every higher coefficient of the plane-restricted stationary value with that of the unrestricted model when an earlier one is nonzero. The second secondary direction can contribute to the latter coefficients.

## Spatial data required for this test

Take the three first fields $E=V_3+x_0V_{13}$, $K=V_{13}$ and $J=S$ (or $S$ divided by a reported nonzero scalar to improve the range of coefficients). For any combination of these three fields the second strain is quadratic. Its response is determined by the six diagonal and mixed second fields, with the mixed field solving for $B(E,K)$ etc. The complete four-mode quartic restricted to their span is recovered from the cubic projected covector by Euler's identity, $\mathcal P_4(v)=v\cdot\nabla\mathcal P_4(v)/4$. Individual cubic covector coefficients can be compared with derivatives of the reconstructed polynomial to test reciprocity. The mixed $J,J$ source can reach even frequency $29+29+2=60$; this extra channel matters for the full plane polynomial, whereas the earlier Schur Hessian uses at most 44. Uniform validity of its leading-pole interpretation at any higher order still requires the corresponding finite solvability in the original problem.

A repeated-factor identity would close all leading pole coefficients of this limiting model simultaneously. At fixed nonzero detuning there remain subleading coefficients, the nonlinear complementary equations and the actual fixed-metric closing condition. Neither a finite-order stationary jet nor the polynomial identity supplies the required macroscopic embedded motion or its reach and metric verification.

# An explicit compensated characteristic for R908 and its entire radial domain of dependence

This note applies separately to both prescribed disks of R908. Each has the same true Enneper metric in the small control interval used below. The four signed scalar parameters can now range independently over the whole explicit box \( |\epsilon_j|\le 2^{-24}\). No implicit radius of a Banach neighborhood is needed for these inputs.

## 1. A scalar shooting problem with a strictly positive terminal derivative

Write \(w=1/8000,\ y_0=.5315,\ y_1=.5318\). On \([0,1]\) put \(B(t)=[4t(1-t)]^4\), extended by zero elsewhere. For each center \(c\) set \(t_c=(y-c)/w+1/2\). On a single seam take
\[
 X=y+\epsilon H,\qquad
 H=w(t_{y_0}-1/2)B(t_{y_0})+\beta w B(t_{y_1}),\qquad -1\le\beta\le1.
\]
The supports are disjoint in \(I=[.531,.532]\). Both summands are \(C^3\). One has \(|H|\le w,\ |H'|\le16,\ |H''|\le224/w\), since \( |B'|\le16,\ |B''|\le224\); on the odd summand the second derivative in the dimensionless variable has bound \(32+112\). Thus \(|X'-1|<10^{-6},\ |X''|<.107,\ |(X^{-1})''|<.108\). The opposite seams use the same inverse law as R908.

Here \(u=\log(1+X^2+y^2)\) and \(k=2\). With \(A=u_x+P u_y,\ q=X'\), the remaining boundary invariant satisfies \(P'=F=A(Pq-1)\). For a variation at fixed \(y\) let \(\xi=\delta P-AP\,\delta X\). Differentiation cancels all derivatives of the input variation and gives
\[
 \xi'=F_P\xi+K_0\,\delta X,\qquad
 K_0=A^2-u_{xx}-2P u_{xy}-P^2u_{yy}
 ={8(X+Py)^2\over(1+X^2+y^2)^2}-{2(1+P^2)\over 1+X^2+y^2}.
\]
Indeed \(F_{X'}=AP\), and \(K_0=F_X+F_P AP-(AP)'\) along the actual trajectory. Since \(\delta X\) vanishes at the two endpoints, the derivative of the final \(P\) is the integral of \(\delta X\) against \(K_0(t)\exp(\int_t^{.532}F_P)\). This weight is strictly between \(11/10\) and \(6/5\) for every admitted \(\beta\), and for every intermediate amplitude from zero to \(\epsilon\).

Here are rational bounds for this assertion. Set \(p=(P-1)/\epsilon\) and use its continuous variational equation when \(\epsilon=0\). It satisfies \(p'=A(p+H'+\epsilon pH')\). Up to a first \(|p|=.023\), \( |P-1|<10^{-6},\ |A|<1.4\); hence \(|p|\le.001(1.4)(.023+16+.023\cdot16\cdot2^{-24})<.023\). On the resulting full box one has \( .53099<X<.53201,\ .531\le y\le .532,\ .999999<P<1.000001\). Substituting the two endpoints with their correct signs in \(K_0\) gives \(1.12<K_0<1.15\). The formula \(F_P=u_y(Pq-1)+Aq\) gives \(0<F_P<1.4\). The integrating factor is at most \(1/(1-.0014)\). These bounds suffice for the stated weight range.

Let the normalized terminal be \(E=(P(.532)-1)/\epsilon\), extended continuously at zero. Its derivative in \(\beta\) belongs to \((1.1M,1.2M)\) with \(M=w^2\int_0^1 B=w^2(128/315)\). Integrating the terminal derivative along the straight homotopy from zero to the specified displacement proves \(E(-1)<-.5M,\ E(1)>.5M\). The odd bump contributes in absolute value at most \(.5(1.2)M\). The even bump at either endpoint contributes at least \(1.1M\) with its chosen sign. Each amplitude therefore has exactly one compensation \(\beta\in(-1,1)\), varying continuously with the amplitude. At \(\epsilon=0\) the normalized equation selects a unique limiting parameter for the same straight interface. Beyond \(I\) the compensated seam and the two invariants return exactly to the straight diagonal and \((1,1)\).

A directed implementation avoids subtracting two almost equal endpoint values. Put \(U=2(X+y)/(1+X^2+y^2)\), \(z=p-UH\). Then
\[
 z'=Uz+(U^2-U')H+\epsilon\{u_y p(p+H')+UpH'+\epsilon u_y p^2H'\}.
\]
Here \(U'\) is the full derivative along \(X(y)\). At both endpoints \(H=0\). The scalar source encloses this normalized equation on a partition split at every true polynomial junction; \(|z'|<.04\) holds on the entire admitted family by the preceding \(|p|\) bound. Division by the positive sensitivity interval contracts the root enclosure, including when a trial's terminal interval contains zero. Each distinct table, amplitude and trial value has a separate computation key.

## 2. Explicit characteristic estimates on all four sectors

Use the actual R908 label construction. Its uniform \(.967<P,Q<1.033\), \(|f|,|g|<.116\), and positive characteristic Jacobian depend only on the already verified bound on \(|X'-1|\). In an individual sector write \(x_b(y)=-X_{\mathrm{left}}^{-1}(y)\), \(d=x-x_b(y)\), \(P_b=-x_b'\), and \(Q_b=Q(x_b(y),y)\). Along a positive characteristic, \(d'=Q+P_b>1.96\), with zero initial distance at its left origin. Integration of \(d(P-P_b)/dy=f-P_b'\) gives the uniform estimate
\[
 |P-P_b| < .116\, d.
\]
On a negative characteristic \(d'=P_b-P\). Thus a positive distance has logarithmic derivative bounded by .116. The comparison at \(d=0\) uses the actual trace and the estimates at \(d>0\); it requires no division on the interface itself.

For \(y\le .531\) the solution is identically one by rectangular uniqueness, because this entire sector is in the exact Enneper domain and all its boundary controls vanish. For \(.531\le y\le .532\) the entire sector is still in the Enneper domain. There \(g=(u_x-u_yQ)(1-PQ)\). At fixed \(P,Q\), \(|g_x|<.21\) follows from \(\|\nabla^2u\|\le2\) and \(|1-PQ|<.068\). The partial derivatives in the invariants satisfy \(|g_P|<1.68,\ |g_Q|<1.78\) from \(|\nabla u|<1.12\). The left trace obeys \(Q_b'=g(x_b,y,P_b,Q_b)\). Consequently along each negative characteristic the upper derivative of \(W=|Q-Q_b|/d\) is at most \(.21+1.68(.116)+(1.78+.116)W\). A characteristic starts on \(y=.531\) with zero difference, or on the right interface where \(d>1\), \(|Q-1|\le16\,2^{-24}\) and \(|Q_b-1|<.024\,2^{-24}\) by the reciprocal seam relation. The interval length .001 therefore gives \(W<.001\) at its top.

For \(.532\le y\le.83\), the left boundary is straight, \(P_b=Q_b=1,\ d=y+x\), and the right entering value of \(Q\) is 1. The exact source is
\[
 g=(u_x-u_yQ)(1-PQ)+\tfrac12(P+Q)(\log k)_\rho(y+xQ)/\rho .
\]
The first term is bounded by \(1.12\sqrt{1+1.033^2}(1.033\cdot.116\,d+|Q-1|)\). In the second use \(|(\log k)_\rho|<.004,\ \rho\ge .532,\ |y+xQ|\le d+|x||Q-1|\). It follows that \(|g|\le .203\,d+1.63 |Q-1|\). Hence the upper derivative of \(W\) is at most \(.203+1.76W\). Starting at most .001 and integrating for at most .298 gives \(W<.09\). For the right boundary use \(d_R=X_{\mathrm{right}}(y)-x\), interchange \(P,Q\) and reflect \(x\); the invariant/source equations of R903 are exchanged and the same bounds apply since the controls are independently bounded. Thus \(|P-1|\le.09(y-x)\) and \(|Q-1|\le.09(y+x)\) where these estimates are required. In particular \(y+xQ\ge0,\ y-xP\ge0\) on every such sector. The earlier sector portion has \(\rho<.753\) and is inside both true material disks.

This proves independence from auxiliary exterior transport for the explicit four-parameter box. The R908 hard disk and all four common two-jets, immersion, embedding and signed \(.068\) ball estimates hold on each original complete R907 disk and its union with the R901 stationary surface. At the fixed diagonal point \(y=y_0\) the unperturbed seam has zero radial normal curvature and the new value has magnitude
\[
 {2(1+P)|\epsilon|\over(P+1+\epsilon)(1+2y_0^2)^2}>.80|\epsilon|.
\]
Choosing one nonzero amplitude and three zero amplitudes again gives noncongruent unmarked disks by R908 §4. This is a curvature witness on an actual prescribed circle. A quantitative macroscopic change of distance and a completed moving outer annulus still require new results.

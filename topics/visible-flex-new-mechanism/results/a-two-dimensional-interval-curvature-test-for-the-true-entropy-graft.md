# A two-dimensional interval curvature test for every point of the entropic shoulders

Use an actually accepted local-graph and entropy-graft row, its corrected dyadic sites \(c_i,Q_i=q_i^2\), \(\tau>0\), genuine addressed Frenet frame and actual profile \(\chi(u)\). The proposed floating shoulder samples supply optional starting points. All bounds below concern the exact true fields. Write \(K_c\) for a bound on the signed core curvature in absolute value and \(\kappa_0=1/\rho\) for the requested surface curvature cap.

On the open vertical plateau containing all roots use coordinates
\[
 X(q,z)=P(s,u)+zN(s),\quad q=(s,u),\quad
 b(q)=\chi(u)S_\tau(P(s,u)),\quad F(q,z)=S_\tau(X(q,z))-b(q).
\]
The accepted local row supplies an injective nonsingular coordinate domain, a positive lower bound \(F_z\ge m\), an enclosure of \(|S_\tau(P)|\le E\) and a plateau extending beyond both the roots and their starting bracket. In particular \(|z(q)|\le E/m\): \(F(q,0)=(1-\chi)S_\tau(P)\) and \(0\le\chi\le1\). Use this smaller bracket only when the hypotheses just stated hold over it. The shoulder rows to certify are \(u\in[-w,-w_0]\cup[w_0,w]\) through the whole closed \(s\)-period.

## Curvature from first implicit derivatives and two entropy Hessians

At a true root set \(x=X(q,z(q))\), \(g=\nabla S_\tau(x)\), \(J=D_{(q,z)}X\) with physical columns, \(h=J^{-T}(b_s,b_u,0)^T\). Let \(X_i\) denote the coordinate partial at fixed \(z\) for \(i=s,u\). Then
\[
 z_i=\frac{b_i-g\cdot X_i}{g\cdot N},\qquad
 V=\begin{pmatrix}1&0\\0&1\\ z_s&z_u\end{pmatrix},\qquad
 A=JV,\quad I=A^TA,\quad n_0=g-h .
\]
The two columns of \(A\) are the true root tangents. In world coordinates the local zero function is \(G=S_\tau-b\circ X^{-1}\), treating \(b\) as independent of \(z\). Consequently \(\nabla G=n_0\) and \(\nabla G\cdot N=g\cdot N\ge m\). Differentiating \((b\circ X^{-1})\circ X=b\) twice gives the exact matrix identity
\[
  J^TD^2(b\circ X^{-1})J=D^2_{(q,z)}b-h\cdot D^2_{(q,z)}X .
\]
The last contraction is the symmetric \(3\)-by-\(3\) matrix with entries \(h\cdot X_{ij}\). The row and column of \(D^2b\) indexed by \(z\) vanish. It follows that
\[
 {\cal H}=A^TD^2G\,A
 =A^T H_x A-V^T[D^2 b-h\cdot D^2X]V,\qquad H_x=D^2S_\tau(x).
\]
For a local surface parametrization \(Y(q)\) the differentiated identity \(G(Y)=0\) reads \(A^TD^2G A+\nabla G\cdot D^2Y=0\). Thus the second fundamental form for normal \(n_0/|n_0|\) is \(-{\cal H}/|n_0|\). Both of the following \(2\)-by-\(2\) positive-semidefinite inequalities are necessary and sufficient at that point:
\[
            \kappa_0|n_0|\, I+{\cal H}\succeq0,\qquad
            \kappa_0|n_0|\, I-{\cal H}\succeq0 .
\]
These equations avoid \(z_{ss},z_{su},z_{uu}\). The explicit base derivatives use \(B=S_\tau(P)\), \(B_i=\nabla S_\tau(P)\cdot P_i\), \(B_{ij}=P_i^TH_P P_j+\nabla S_\tau(P)\cdot P_{ij}\), \(H_P=D^2S_\tau(P)\), and \(b_{ij}=\chi B_{ij}+\chi_iB_j+\chi_jB_i+\chi_{ij}B\).

The protected central band can be handled without Gibbs data. Its metric is \(\operatorname{diag}(1+u^2,1)\) and its oriented second form has entries \(\kappa\sqrt{1+u^2},-1/\sqrt{1+u^2},0\). Hence the maximal absolute principal curvature on that band is bounded by \((K_c+\sqrt{K_c^2+4})/2\). On the unchanged entropy surface use its *own* accepted whole-reach bound if at least \(\rho\), or prove a separate curvature bound there. Passing the two shoulders alone establishes a global curvature bound only with these remaining pieces covered. The exclusion of distant normal contacts is a separate hypothesis for the whole reach.

## A directed local Gibbs operator with all sites included

Put \(d_i=|c_i|^2/2-Q_i\) and \(y(a)=\sum_i\pi_i(a)c_i\), where \(\pi_i\) is the Gibbs vector from scores \(a\cdot c_i-d_i\) divided by \(\tau\). The dual function at fixed \(x\) is
\[
  D_x(a)=-|a|^2/2+2a\cdot x-|x|^2
           -\tau\log\sum_i\exp((a\cdot c_i-d_i)/\tau).
\]
It has maximum \(S_\tau(x)\) at the unique \(a_*\) with \(a_*+y(a_*)=2x\). This dual follows by minimizing the simplex entropy at fixed \(a\) in the quadratic conjugate for \(|y|^2/2\); substitution of the stationary probabilities gives equality. The Hessian of \(-D_x\) is \(I+\Sigma/\tau\succeq I\), where \(\Sigma=\mathrm{Cov}_\pi(c)\). For any numerical seed interpreted as the exact dyadic \(\hat a\), compute \(r=\hat a+y(\hat a)-2x\) with every site or an enclosed omitted sum. Strong monotonicity and the tangent quadratic for a \(1\)-strongly convex function give
\[
 |a_*-\hat a|\le |r|,\qquad
 D_x(\hat a)\le S_\tau(x)\le D_x(\hat a)+|r|^2/2 .
\]
Both hold simultaneously on a world box \(\mathcal X\) using a supremum of the residual on that box. Enclose \(a_*\) in the resulting ball or intersect several such enclosures. The gradient is \(2(a_*-x)\). The Hessian is \(4(I+\Sigma(a_*)/\tau)^{-1}-2I\).

For Hessian bounds use score *differences* on the current \(a_*\) enclosure. Every probability satisfies \(\pi_i=(\sum_j\exp(((c_j-c_i)\cdot a_*-(d_j-d_i))/\tau))^{-1}\). Interval evaluation, or separately proven tail estimates for these sums, gives \(p_i^-\le\pi_i\le p_i^+\). Keep exact global Gibbs normalization for these bounds. Let \(\mathcal R\) be any retained set and let \(\epsilon\) bound the actual total probability of all other sites, for example by summing their upper bounds and truncating at one. If \(v_{ij}=c_i-c_j\) and \(D_c\ge\max|v_{ij}|\), use
\[
 \begin{aligned}
 \Sigma_-&=\sum_{i<j,\ i,j\in\mathcal R}p_i^-p_j^-v_{ij}v_{ij}^T,\\
 \Sigma_+&=\sum_{i<j,\ i,j\in\mathcal R}p_i^+p_j^+v_{ij}v_{ij}^T
                          +\epsilon D_c^2 I_3 .
 \end{aligned}
\]
Indeed \(\Sigma=\sum_{i<j}\pi_i\pi_jv_{ij}v_{ij}^T\) for the *full normalized* probabilities. If the tail mass is \(e\le\epsilon\), the sum of products over the retained-tail pairs is \(e(1-e)\) and the sum over distinct tail-tail pairs is at most \(e^2/2\). Their combined mass is at most \(e-e^2/2\le\epsilon\). Each dyad is at most \(D_c^2 I_3\) in Loewner order. No conditional renormalization of the head is allowed. Thus
\[
 4(I+\Sigma_+/\tau)^{-1}-2I\preceq D^2S_\tau
                    \preceq4(I+\Sigma_-/\tau)^{-1}-2I.
\]
The global \(-2I\preceq D^2S_\tau\preceq2I\) provides an immediate fallback. Matrix inverses require ordered positive-definite bounds with verified arithmetic. Exact dyadic positive probability bounds and rational sites give rational covariance matrices and allow exact \(3\)-by-\(3\) inverses when desired. If exponent intervals are broad, the exact Gibbs mean condition \(2x-a_*=\sum_i\pi_i c_i\), \(\sum_i\pi_i=1\) and the tail bounds give additional linear constraints on the probabilities. A certified relaxation can narrow the separate bounds without assuming a unique active simplex; unverified LP optima may only propose dual certificates.

## Finite label boxes and closure of a curvature decision

Split at the two cutoff endpoints, their signs, the Hermite joins and quarter folds as needed. Evaluate \(\chi,\chi',\chi''\) with directed polynomial arithmetic. Recover true node boxes for \(\gamma,B,N,T\) from the addressed edge data using \(P_\pm=c_\pm+r n_\pm\) on the ribbon, \(\gamma=(P_++P_-)/2\), \(B=(P_+-P_-)/(2w_{\rm ribbon})\), and \(N\pm w_{\rm ribbon}T=\sqrt{1+w_{\rm ribbon}^2}\,n_\pm\). All given Euclidean node and rounding errors must be included. The stored true root box and its exact cubic Hermite pieces supply signed \(\kappa,\kappa'\) on each folded interval (the sign of \(\kappa'\) reverses on a reversed quarter). The identities \(\gamma'=T,\ T'=\kappa N,\ N'=-\kappa T+B,\ B'=-N\), with the resulting \(N''=-\kappa'T-(1+\kappa^2)N\), give the required \(D X,D^2X\). For instance unit-speed bounds on each frame derivative enlarge a true node enclosure to its parameter box; anchored Taylor bounds using the same local derivative intervals may sharpen this. This step needs neither a new closure solve nor a repeat integration of the Frenet curve. The fixed cloud accuracy can limit the final box resolution.

For each label box \(Q\), start with a certified \(Z\) containing all its roots. At a dyadic \(z_0\in Z\), evaluate \(F(Q,z_0)\) by the value enclosures above. Bound \(F_z=g\cdot N\) on \(Q\times Z\), intersecting with the accepted positive lower bound. The mean value theorem at fixed \(q\) permits the parameter interval-Newton contraction
\[
              Z\gets Z\cap (z_0-F(Q,z_0)/[F_z](Q,Z)).
\]
Repeat only while bounds improve. Evaluate the resulting \(x,P\), dual gradients, Hessian Loewner bounds and all geometric terms on the retained box. If the second Hessian enters with a minus sign, use the opposite endpoint in the Loewner sandwich; \(\chi\ge0\) is known. In particular, for fixed but enclosed tangent matrix \(A\), \(A^TH_-A\preceq A^TH A\preceq A^TH_+A\). Directional bounds must cover the entire interval of \(A\); pointwise midpoint tangents alone are insufficient. One may enclose the entries of each endpoint matrix product by directed interval arithmetic, then bound its least eigenvalue, or construct rational semidefinite majorants of the perturbations.

For example, for any resulting symmetric enclosure choose its rational symmetric midpoint \(M\) and an entrywise absolute radius matrix \(R\). Every represented matrix has eigenvalue at least \(\lambda_{\min}(M)-\max_i\sum_j R_{ij}\), and the \(2\)-by-\(2\) eigenvalue is computed downwards. Equivalently certify the lower PSD endpoint by an exact rational congruence and positive leading minors. A leaf passes only when both signs have valid nonnegative lower bounds over the entire box, including all frame and Gibbs errors. Conversely, an exact single label with a directed negative quadratic form for either sign certifies curvature failure at that label. A negative *lower* bound on an unresolved parameter box does not establish failure. The return for a prospective implementation should distinguish a full covering of passed leaves, a pointwise directed violation and a saved unresolved frontier; the latter can continue without reprocessing the discharged region. Samples, a global Hessian norm of two without evaluating the graft terms, and the pre-graft reach alone do not settle this decision.

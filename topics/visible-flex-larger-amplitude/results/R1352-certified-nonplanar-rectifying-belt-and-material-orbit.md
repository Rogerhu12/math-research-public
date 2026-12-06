# R1352. A certified rectifying belt with a nonplanar material orbit

**Status.** This is an exact embedded open-ended belt and a conditional rigid-motion lower bound for a closed continuation. The polar continuations, their common metric, the whole-body reach and the deliverable movie remain open. The general rectifying-strip construction is the one in R1213.

Put \(H=17/50,\ R=22/25,\ b=11/1000,\ c=-1/2500,\ d=1/1000,\ e=-1/10000\). With \(t\) modulo \(2\pi\), set
\[
 \rho=R(1+b\cos4t+c\cos8t),\qquad
 \gamma(t)=\left(\rho\cos t,\rho\sin t,
 H\,\frac{\sin2t+d\sin6t+e\sin10t}{1-d+e}\right).
\]
Let \(\ell\) be the exact length, \(\mu=\ell/(2\pi)\), and \(u\) arclength modulo \(\ell\). Write \(T,B,\kappa,\tau\) for the oriented Frenet tangent, binormal, curvature and torsion. Set \(h=\tau/\kappa\). For \(|s|\le 7/50\) use the unique \(u\) such that \(q=u+s h(u)\) modulo \(\ell\), and put
\[
 X(s,q)=\gamma(u)+s[B(u)+h(u)T(u)].
\]
Here \(J=1+s h'(u)>0.63697\). The Frenet equations give \(X_q=T,\ X_s=B\). In the material angle \(\theta=q/\mu\) the whole belt therefore has exactly \(ds^2+\mu^2 d\theta^2\). The same \(\mu\) defines both the metric and the labels. The normal \(n=T\times B\) has \(X\cdot n=\gamma\cdot n>0.69995\). The second form in orthonormal coordinates \((q,s)\) is
\[
 -\frac{\kappa}{J}
 \begin{pmatrix}1&-h\\-h&h^2\end{pmatrix}.
\]
Thus both principal curvatures have absolute value below \(3.215125\).

To check embedding, write \(\Phi=\arg(X_x+iX_y)\). The certificate gives \(X_xT_y-X_yT_x>0.67772\) and \(X_xn_x+X_yn_y>0.34075\). For each \(s\), the horizontal angular map is increasing and winds once by homotopy to the polar graph \(\gamma\). At fixed \(\Phi\), height is strictly increasing in \(s\), since \(\det \partial(\Phi,X_z)/\partial(q,s)=(X_xn_x+X_yn_y)/(X_x^2+X_y^2)>0\). These two properties give injectivity including both boundary circles.

**Material displacement.** Let an extension carry the angular movie \(\theta\mapsto\theta+\pi/2\) on this waist and have phase-fixed polar positions \(p_\pm=(0,0,\pm a)\) with \(a>0\). It is enough that their difference vector be \(2a e_z\). The speed of \(\gamma\) has period \(\pi/2\). The four labels \(t_j=\pi/4+j\pi/2\) therefore cycle under this material motion. The horizontal alternating sum vanishes and \(\sum_j(-1)^j\gamma(t_j)/4=H e_z\). The shifted sum is \(-H e_z\). The half-difference of the two poles stays \(a e_z\). Both linear combinations have zero total weight and absolute weights summing to one. If a rigid motion with linear part \(U\in O(3)\) misses all paired material positions by at most \(D_*\), these combinations give
\[
 H |(U+I)e_z|\le D_*,\qquad a |(U-I)e_z|\le D_*.
\]
Their squared unscaled norms sum to four. Consequently the full material rigid-motion quotient is at least \(2Ha/\sqrt{H^2+a^2}\). In particular \(a=1.3\) gives a lower bound above \(0.6578\). The curvature bound on the belt meets \(0.1D\,|\kappa_i|<1\) for \(D<10/3.215125\). These are separate conditional budgets on a future complete body.

**Interval computation.** Run \(\texttt{node computations/199e704e\_rectifying\_waist.cjs}\) from the topic. The fixed integer intervals have denominator \(2^{84}\). Every rational operation rounds both endpoints outwards and each square root uses an integer floor and ceiling. Machin's arctangent formula encloses \(\pi\) by the alternating-series errors. Reduced angles have absolute value below one. Degree 30 cosine and degree 31 sine Taylor polynomials have remainder below one fixed-point unit. The source encloses the whole first octant in 8192 closed intervals. Angular reflection and a quarter rotation combined with vertical reflection give the other seven octants. The scalar lower bounds use absolute values on the signed shear derivative and on the two terms multiplied by \(s\).

For the derivative computation put \(v=\gamma',\,A=\gamma'',\,j=\gamma''',\,d_4=\gamma''''\) in the parameter \(t\), \(P=v\times A,\ V=v\cdot v,\ W=P\cdot P,\ F=P\cdot j\). Then
\[
 \kappa=\frac{\sqrt W}{V^{3/2}},\quad
 h=\frac{F}{W\kappa},\quad
 h'(u)=\frac{V}{W^{3/2}}\left[P\cdot d_4+
 3F\left(\frac{v\cdot A}{V}-
 \frac{P\cdot(v\times j)}{W}\right)\right].
\]
The actual run returned the outward integer lower bounds \(636977079,699955576,677720091,340756483\) for \(J\), signed support and the two cylindrical projection numerators respectively, and the upper bound \(3215124160\) for the nonzero principal curvature magnitude, all divided by \(10^9\). The curvature output evaluates a pointwise angular upper envelope for the whole \(s\)-interval. Its displayed lower endpoint is not a lower bound for the magnitude of the nonzero principal curvature at every \(s\).

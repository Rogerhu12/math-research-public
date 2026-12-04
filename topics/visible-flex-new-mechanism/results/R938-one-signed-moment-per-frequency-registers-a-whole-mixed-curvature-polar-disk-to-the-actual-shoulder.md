# One signed moment per frequency registers a full regular polar disk to a prescribed shoulder

Use \(z=r e^{iu}\), \(0\le r\le1\), \(x=r^2\) and \(g=q(x)^{-2}|dz|^2\) on the entire disk. The circumradius is \(p=r/q\) and meridian arclength increases out from the pole by \(dr/q\). The known shoulder's meridian coordinate \(s\) points **toward** the pole. Write \(P,v,a_2\) for its terminal \(p,p_s,p_{ss}\). A positive \(q\) matches these three metric data exactly when
\[
 q(1)=1/P,\quad q_x(1)=(1+v)q(1)/2,\quad
 q_{xx}(1)=\frac{-a_2/(4P)+q_x(1)^2}{q(1)}-q_x(1).
\]
Indeed \(p_{\rm out}'=1-2xq_x/q\) and \(K=4[q(q_x+xq_{xx})-xq_x^2]\).
An inner interval where \(q=a+bx\), \(a,b>0\), has constant curvature \(4ab\) and a regular pole. A positive continuation of \(q\) between this interval and the prescribed outer two-jet gives one fixed complete disk metric regardless of the change of sign of \(K\). The implemented profiles use the linear part plus three powers of orders 5 to 7 of \((x-x_c)_+\). Their last three coefficients solve the three outer equations. Positivity, intrinsic length and curvature for each proposed profile must be checked before selection.

## A regular polar solution of both Codazzi equations

Choose the normal to continue the inward normal \(N=T_{\rm in}\times e\) of the shoulder. For the signed second form write
\[
 II=q^{-2}H|dz|^2+\operatorname{Re}(\mathcal Q\,dz^2),\qquad
 Q=e^{2iu}\mathcal Q .
\]
The physical traces on the outer circle are
\[
 H=(n+\ell)/2,\qquad Q=P^2((n-\ell)/2+i m_{\rm in}),
\]
since \(T_{\rm out}=-T_{\rm in}\). The Codazzi equation is
\(\mathcal Q_{\bar z}=q^{-2}H_z\); the remaining Gauss equation is the **single real equation**
\[
 E=H^2-q^4|Q|^2-K=0.
\]
The annular mean-curvature and Hopf formulation, and the corresponding closed-sphere formulation, are detailed in [R866](R866-one-real-mean-curvature-field-and-both-marked-Enneper-Hopf-moments.md) and [R940B11](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md).

Assume half-turn symmetry and the two material mirrors. Expand \(H=\sum h_k e^{iku}\) with \(h_m=h_{-m}\) real for nonnegative even \(m\). Both signed Fourier coefficients \(Q_m,Q_{-m}\) are real but are separate boundary data. The coefficient equation is
\[
 Q_k'-(k-2)Q_k/r=q^{-2}(h_k'+kh_k/r).
\]
Take \(h_{\pm m}=q^3 r^m f_m(x)\), with smooth real radial functions \(f_m\). In the following formulas primes on \(f,q\) denote \(x\)-derivatives. For \(m=0,2,\dots\),
\[
 Q_{-m}(r)=r^{m+2}\int_0^1 t^{m+1}(q f_m'+3q'f_m)(xt)\,dt.                  \tag{1}
\]
Indeed \(h_{-m}'-mh_{-m}/r\) cancels at its leading order. The homogeneous negative solution \(r^{-m-2}\) is singular and its coefficient must vanish. For \(m\ge2\) the other solution is
\[
 Q_m(r)=r^{m-2}\!\left[Q_m(1)-\int_x^1
     \big((m q+3yq')f_m+yq f_m'\big)(y)\,dy\right].                       \tag{2}
\]
These follow by multiplying the radial equation by \(r^{2-k}\). There is just (1) for \(m=0\). The Cartesian Hopf coefficient has angular frequency \(k-2\). Thus both formulas have precisely the powers \(r^{|k-2|}\) times functions smooth in \(r^2\); the \(m=2\) positive mode can give a nonzero constant Cartesian Hopf value at the pole. The polar Gauss equation includes that value, even when a seed for the mean curvature starts at \(\sqrt{4ab}\).

The outer \(H\) sets \(f_m(1)=h_m(1)/q(1)^3\). Integration by parts in (1) at \(r=1\) gives the one remaining real moment per frequency, including the mean:
\[
 Q_{-m}(1)-q(1)f_m(1)=\int_0^1 x^m D_m(x)f_m(x)\,dx,\qquad
 D_m=2xq'-(m+1)q.
\]
For any provisional \(f_m\) with the correct outer value, add \(c_m(1-x)D_m\). Its moment coefficient is strictly positive, \(\int_0^1x^m(1-x)D_m^2\,dx>0\), since \(D_m(0)=-(m+1)q(0)\ne0\). This fixes the signed moment without changing the boundary value. Project homogeneous control columns by the same formula. The projections and \(q\) are fixed before any mesh refinement or independent physical evaluation. For a piecewise-polynomial \(q\) and polynomial trial fields this uses polynomial integrations on each true subinterval. In exact arithmetic sufficiently high-order Gauss quadrature is exact. A numerical implementation records the independently recomputed boundary error.

No angular analyticity of the given smooth shoulder is required. Finite angular sums already give regular disk fields. For smooth boundary data and smooth \(q\), the construction also permits full Fourier series: the two signed rim coefficients and the coefficients of the mean decay faster than any power. For large \(m\), positivity of \(q\) gives \(|D_m|\ge cm\) and \(|D_m|\le C m\) on the whole interval. The moment denominator is bounded below uniformly, because \(m^2\int_0^1x^m(1-x)\,dx\to1\). Start, for example, with \(f_m(x)=f_m(1)\) in all nonconstant modes. Each corrected \(f_m\) and each fixed number of its derivatives are bounded by a polynomial in \(m\) times the prescribed rapidly decaying boundary coefficients. Formula (2) has the same property, including its derivatives. In (1) bounded derivatives of the integral follow by differentiating the factors at \(xt\), at cost at most polynomial in \(m\). Multiplication by \(r^{|k-2|}e^{i(k-2)u}\) is a Cartesian monomial times a radial function smooth in \(r^2\). The series of each fixed order of Cartesian derivatives therefore converges uniformly. The finite-regularity piecewise-polynomial case uses only as many derivatives as exist for the chosen \(q\) and trial fields.

## Position and the remaining global tests

If \(E=0\) throughout, the first and second forms give a single immersion on the simply connected disk. Align the position and physical frame at one point of the outer circle. Codazzi and Gauss make the Euclidean frame connection flat, and the angular equations with all three registered traces align the entire rim. The common metric and second forms then match all physical second derivatives. Embedding and the normal tube of the two reflected disks and retained shoulder remain separate conditions. The marked noncircular waist is preserved when the original shoulder is retained as a whole. Its strict diameter and reach conditions are those of the [complete negative shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md).

With finite \(E\) the auxiliary form does not in general equal the second form of the developed positions. In the numerical test take \((e,T_{\rm out},N)\) as a positively oriented frame, start all rays at the same regular Cartesian pole, and use body angular velocity \((n,m_{\rm in},0)\) along outward arclength. Take one axial translation for both resolutions. Preserve the original upper shoulder through its exact finite two-jet by a quintic end correction made to the one vector position. Differentiate that same corrected position radially and angularly before interpreting any physical metric or curvature. The uncorrected seam, the regular Cartesian pole, and all differences from the auxiliary tensor have independent readings. Finite corrections give no equality for the unknown exact disk. 

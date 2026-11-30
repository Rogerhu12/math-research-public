# R1030. Closed spherical transport and uniform Cartesian coefficients for both finite cap disks

For the short-gap four-lens caps in the final Run126 input, the transported tangent, the transverse director, and the full directrix have an evaluation independent of an ODE solver. On each true clock piece the directrix admits a polynomial integrand of degree at most 504 with an explicit uniform remainder. This gives a phase-zero anchored family of finite cardinal caps whose decoded Cartesian coefficients satisfy R1027's perturbation allowance at every grid index and every real phase. It also gives a way to audit a separately generated coefficient table. The published DOP853-based source and its original scientific budget stand independently.

## The two ordinary differential equations in one scalar coordinate

Write \(A=5/4,\ \epsilon=2^{-16},\ \tan\delta=1/5,\ 0\le\tau\le1\). The two branches of the spherical trace have
\[
 x=r/A,\quad f(r)=x^3(1-x)^3,\quad
 \beta_\uparrow=\delta-\epsilon f,\quad \beta_\downarrow=\delta+\epsilon f,\quad a=\tau r .
\]
Put
\[
 V=(\cos\beta,0,-\sin\beta),\quad W=V_\beta,\quad
 U=\cos a\,V-\sin a\,e_y,\quad n=-\sin a\,V-\cos a\,e_y .
\]
Here \(n\times U=-W\) and \(n\times W=U\). Thus
\[
 T=\cos\chi\,U+\sin\chi\,W,\qquad D=n\times T=\sin\chi\,U-\cos\chi\,W .
\]
At the rising origin \(\chi=-\delta\) and \(T=e_x\). Since \(U_r\cdot W=\cos a\,\beta'\), the tangential part of \(T_r\) vanishes exactly if \(\chi'=-\cos a\,\beta'\). Differentiation of \(T\cdot n=0\) then gives \(T_r=-(T\cdot n_r)n\), precisely the physical equation in the original source. Define
\[
 H(r)=\int_0^r \cos(\tau u)f'(u)\,du .
\]
On the rising branch \(\chi=-\delta+\epsilon H(r)\). On the return branch \(\chi=-\delta+\epsilon[2H(A)-H(r)]\). At \(r=A\) the bases and angles agree. Integrating with the source's positive return variable \(q=A-r\) reverses both derivatives. Its result is the same return angle, including the endpoint holonomy. The short late rising interval and the earlier flat segment are both evaluated at their actual \(r\) in the rising formula.

Write \(b=r\,{\rm sinc}(\tau r)\beta'\) with \({\rm sinc}(0)=1\). The source's continuous \(n_{r,0}=n_r/\tau\) is \(-U-bW\). Its director quotient is
\[
 \eta=\frac{b\cos\chi-\sin\chi}{\cos\chi+b\sin\chi},\qquad E=D+\eta T .
\]
The formulas hold at \(\tau=0\), where \(H=f,\ \chi=-\beta,\ T=e_x,\ D=e_z\). The ruling parameter \(\eta\) can still vary there. Since \(\|f'\|_\infty\le3/(16A)=.15\) and \({\rm TV}_{[0,A]} f=1/32\), we have
\[
 |\beta-\delta|\le\epsilon/64,\quad |\chi+\delta|\le 2\epsilon/32<10^{-6},
 \quad |b|\le A\epsilon(.15)<3\,10^{-6}.
\]
The bound on \(\chi\) follows by adding the variation along the two actual path segments, with a subinterval of the second segment on a partial return. The cosine addition formula with \(\cos\delta=5/\sqrt{26}\) gives \(\cos\chi+b\sin\chi>.9805\). In particular the denominator stays uniformly positive through the two poles and throughout the return. This also identifies the true frame in the two inserted straight bridges and in the four reflected pieces.

## Explicit polynomials and uniform arithmetic-free truncation bounds

Let \(C_{20}\) and \(S_{21}\) be the even and odd Taylor polynomials of cosine and sine about 0 through the indicated degrees. For \(0\le u\le A\), alternating remainders give
\[
 |\cos u-C_{20}(u)|\le A^{22}/22!<1.22\,10^{-19},\quad
 |\sin u-S_{21}(u)|\le A^{23}/23!<7\,10^{-21}.
\]
The same truncated even polynomial for \({\rm sinc}\), namely \(S_{21}(u)/u\) continued at zero, has error at most \(A^{22}/23!<5.4\,10^{-21}\). For \(c_3,c_4,c_5,c_6=1,-3,3,-1\), the approximation to the scalar holonomy is
\[
 H_{20}(r)=\sum_{k=0}^{10}\frac{(-1)^k(\tau A)^{2k}}{(2k)!}
             \sum_{j=3}^6\frac{j c_j x^{j+2k}}{j+2k}.
\]
Indeed its derivative is \(C_{20}(\tau r)f'(r)\). Consequently \(|H-H_{20}|<(1.22\,10^{-19})/32<4\,10^{-21}\) over the entire interval, including the endpoint. Each return angle incurs less than \(3\epsilon(4\,10^{-21})<2\,10^{-25}\) in absolute error when formed this way.

For \(\sin,\cos\) of \(\beta\) and \(\chi\), use exact addition about \(\delta\) and \(-\delta\), respectively, with \(\sin w\) replaced by \(w\) and \(\cos w\) by \(1-w^2/2\). The perturbations obey \(|w|<10^{-6}\), also after replacing \(H\) by \(H_{20}\). The addition error in either sine or cosine is at most \(10^{-18}/6+10^{-24}/24+2\,10^{-25}<2\,10^{-19}\). All constant sines and cosines at the two centers use \(1/\sqrt{26},5/\sqrt{26}\) with their actual signs. Use these polynomials for the two bases, \(T,D\), and the displayed quotient for \(\eta\) with the sinc polynomial for \(b\).

For clarity about the cost of products, all exact trigonometric factors have absolute value at most one and all approximate ones are bounded by \(1+2\,10^{-19}\). A monomial with three such factors has absolute error below \(6.1\,10^{-19}\). Each Cartesian coordinate of \(T\) and \(D\) has at most two monomials with at most three factors. Their vector errors are each below \(3\,10^{-18}\), and in particular below \(10^{-16}\). The error in \(b\) is below \(2\,10^{-26}\). Each numerator and denominator in \(\eta\) changes by less than \(2.1\,10^{-19}\). The denominator is greater than .9804 after perturbation and the exact numerator is smaller than .21. Division gives \(|\widetilde\eta-\eta|<10^{-18}\). For all remaining estimates it is enough to keep the looser bounds
\[
 \|\widetilde T-T\|,\ \|\widetilde D-D\|<10^{-16},\qquad
 |\widetilde\eta-\eta|<10^{-15},\qquad
 \|\widetilde E-E\|<2\,10^{-15}.
\]
The last follows by the product rule for differences and \(|\eta|<.215\). These estimates are uniform in \(r,\tau\), with the same constants on the rising and returning traces. No estimates on the derivative of a numerical solution enter them.

## The entire directrix on the actual clock pieces

In \(x=r/A\), the holonomy polynomial has degree at most 26, the two small-angle factors for \(\chi\) degree at most 52, and the two factors for \(\beta\) degree at most 12. Each Cartesian coordinate of \(\widetilde T\) and \(\widetilde D\) has degree at most \(52+21+12=85\). The sharper bound 84 follows directly from the Cartesian products. Factors using \(V_\beta\) have no \(a\) factor. The only term containing \(\sin a\) points along \(e_y\) and has no \(\beta\) factor. Terms with all three factors involve \(\cos a\), of degree at most 20. Thus \(\deg\widetilde T\le84\), and likewise for \(\widetilde D\).

In the rising turn the original physical clock multiplies the angle by \(1-\nu/A,\ \nu=2^{-18}\). Its two end ramps have the polynomial \(I(v)=(5/2)v^4-3v^5+v^6\) and its interior ramp is affine. The first .12 length of the plateau has \(r=A-\nu\); the rest has \(r=A-\nu+\nu S_5(v)\), \(S_5(v)=10v^3-15v^4+6v^5\). The return uses its own unscaled turn evaluated in \(m-s\). These physical pieces have phase-independent breakpoints. They contain no clipping of an integrated nonpolynomial tangent. Each component of the composite \(\widetilde T(r(s))\) is polynomial of degree at most \(84\cdot6=504\). For example the degree-six Bernstein coefficients of \(I\) are \((0,0,0,0,1/6,1/3,1/2)\), and those of the degree-five \(S_5\) are \((0,0,0,1,1,1)\).

On a piece of physical length \(d\) with scalar Bernstein coefficients \(B_0,\ldots,B_n\) for a tangent component, take degree-\(n+1\) primitive coefficients \(Q_0=0,\ Q_{j+1}=Q_j+dB_j/(n+1)\). The derivative of this polynomial in physical arclength has coefficients exactly \(B_j\). Accumulate the preceding piece endpoints, then evaluate the resulting primitive at the real material abscissa. All three directions use this rule. Its mathematical error to the true \(\gamma(s)=\int_0^s T(r(v))\,dv\) is below \(m\,10^{-16}\), where \(m=2[(5/4)(1.04)/\cos\delta+.001]+1.90<4.56\). In the original offset implementation the longitudinal integrand is \(-|T-e_x|^2/2\) and the other components are those of \(T-e_x\). For the exact unit \(T\) this is exactly \(\gamma-s e_x\). For the alternative polynomial representation we integrate \(\widetilde T\) itself. No exact unit constraint on the surrogate tangent is needed.

Let \(R={\rm diag}(-1,1,-1),\ J={\rm diag}(1,1,-1),\ \ell=1.9\). The inserted bridge has fixed length \(\ell\) and tangent \(T_m\). The physical pair endpoint is
\[
 d_p=(I-R)\gamma(m)+\ell T_m,
 \qquad \sigma=\big[-4(\gamma_x(m)-m)+2\ell(1-T_{m,x})\big]e_x .
\]
The reflected second lobe uses \((I-R)\gamma(m)+R\gamma(q)\), plus the bridge offset. The other pair starts after \(d_p\) and the central flat strip and is reflected by \(J\). End wings translate by \(\sigma\) or zero. If \(e=m10^{-16}\), \(v=10^{-16}\), errors are bounded by \(4e+2\ell v\) in \(\sigma\), by \(2e+\ell v\) in \(d_p\), and by \(3e+\ell v\) in every point on either local pair. The global true sample \(p\) therefore changes by at most \(9e+4\ell v<5\,10^{-15}\). In the numerical source a bridge takes the actual transported endpoint director values, and the central flattened core uses its true turn changing \(\eta\) from \(+.20\) to \(-.20\) with .001 overhead. Use those endpoint/ramp values on the corresponding segments. The two sign conjugacies preserve Euclidean vector error, including the simultaneous director and slope sign reversal in the \(J\) piece. The derivation covers the two far wings, both bridges, the narrowed central strip, the rising and returning subarcs, their reflections, and both material disks.

## A finite all-phase representation with exact initial plane

Use the very same \(s_j=j/1536\), \(-30720\le j\le30720\), the constant exterior extensions, and the same centered cubic cardinal basis of R1027. Tildes denote the global formula above, with constant wings and central slope defined on their own original pieces. At the fixed nodes, define the three stored columns of data by
\[
 A_j(\tau)=\widetilde p_j(\tau)-\widetilde p_j(0),\quad
 H_j(\tau)=[\widetilde E_j(\tau)-\widetilde\eta_j(\tau)e_x]
            -[\widetilde E_j(0)-\widetilde\eta_j(0)e_x],\quad
 q_j(\tau)=\widetilde\eta_j(\tau).
\]
Here \(A,H\) are vectors. The decoded columns are \(p^a_j=s_je_x+A_j,\ E^a_j=e_z+q_je_x+H_j,\ \eta^a_j=q_j\). Since the true initial data are \(p_j(0)=s_je_x,\ E_j(0)=e_z+\eta_j(0)e_x\), the exact real-arithmetic decoded errors obey
\[
 \max_j\|p^a_j-p_j\|<10^{-14},\quad
 \max_j\|E^a_j-E_j\|<5\,10^{-15},\quad
 \max_j|\eta^a_j-\eta_j|<10^{-15}.
\]
For the middle bound, expand \(E^a-E=(\widetilde E-E)_\tau-(\widetilde E-E)_0+(\widetilde\eta-\eta)_0e_x\). All are well within R1027's \(3\,10^{-12}\) allowance. Phase zero has exactly \(A=H=0\), so the implicit material root \(X=s+Z\,Cq(s)\) yields exactly the planar disk with the original metric, irrespective of spatial variation in \(q(0)\). The same equations interpolate the actual position at every phase, with first and second derivatives of that one cardinal field and its inverse. All node values are smooth functions of \(\tau\) with the positive denominator above. The material pieces are fixed before evaluating their nodes. The original clipped quintic phase profile is \(C^2\), so these coefficients also give a jointly \(C^2\) material/phase map on each disk with the monotone foot guaranteed by the established perturbation bounds.

R1027 now applies to this explicitly specified finite family at every real phase. It yields the cap Gram error \(<8\,10^{-7}\), Hessian bound \(<.978\) on the material extensions used there, and all ordered radius-.997 pairs proved there, including opposite caps and cap against the specified fixed middle. The threshold uses the same R1019 initial complete comparison geometry, for which \(.03D_0<.996\). The free shoulders and their contacts still need their own estimates in a completed field. This construction is an alternative mathematically specified coefficient family; the Run126 implemented integrator, source identities and full computation remain those actually registered.

## Comparing a numerical file with the exact theorem

There are 61,441 seven-entry rows per material lens table at each phase. For an actual table read its stored binary components as exact dyadic rationals and decode \(p^s_j=s_je_x+A^s_j,\ E^s_j=e_z+\eta^s_j e_x+H^s_j,\ \eta^s_j\). This comparison includes the rounding of the floating abscissas actually used in generating the table: the comparison target has the exact rational \(j/1536\). A correct enclosure can evaluate the polynomial formulas with outward rational/ball arithmetic at that exact abscissa, enclose every occurrence of \(\sqrt{26}\), and add the stated analytic remainders. Coefficients, arithmetic and branch choices can be checked by de Casteljau evaluation; if an enclosure touches an analytic endpoint, evaluate each applicable branch and take the interval hull. Keep a material index, branch, physical phase, complete-table identity, worst upper bound for each of the three decoded errors, and the number of checked rows. Phase constants must likewise use the exact prescribed phase, or separately bound the effect of the difference between it and the stored floating phase. These operations determine a directly verifiable sufficient condition on the actual data. They do not follow from a requested ODE tolerance.

The three uniform estimates above hold for the specified real-polynomial construction on the whole phase interval. Applying a comparison to an actual returned IEEE table certifies only that particular table after outward error accounting. To extend an actual implementation to all phases requires uniform enclosure in the phase as well as all spatial nodes. A numerical implicit root and its reported derivatives have their own evaluation and residual errors. No row comparison, perturbed-run experiment, or assertion of an actual measured error accompanies this analytic result.

Original source identities. R945 transported lens and directrix be885eabfb9f59b4323ceb9096c488c2d0c4d630; R931 turn and primitive 25ed68efeaa0d725bbef0e45160688c928912303; short-gap placement bc4ec991227f48d38cf79dd2325cb8b447f17b3c; actual cardinal data representation 62133c010deee39f66e16c8f1ac42b8c19e188f9. Finite physical estimates are R1024 be9d85922d77ebb4e940aa55bbe3e31a8902c323 and R1027 ce18010fe5d96d7283d8984820af521dd1027e33. Original Run126 complete request 8ff9ab4a9658d37612e81452463ac502a2517a20 and delivery bb6f7734e4d4d516c44e649a587bc78ab60a827a.

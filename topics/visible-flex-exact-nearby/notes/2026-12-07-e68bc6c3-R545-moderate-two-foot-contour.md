# A common deformed contour for the two different feet on the moderate media

On either R540 doubly locked medium, use its true R545 labels \(\Lambda_\pm=3(x\mp s)\). For positive angular orders \(m,n\) consider the plane-wave interaction
\[
 K_{mn}=\int_0^S\left\langle U(s,x)e^{i(m\Lambda_++n\Lambda_-)}\right\rangle_x ds.
\]
The whole compression to \(m,n\ge J\) has norm below \(.007829\) for \(J=131072\), \(1.730\,10^{-16}\) for \(J=196608\), and \(4.013\,10^{-30}\) for \(J=262144\). The bounds hold on unweighted \(\ell^2\) and both homogeneous angular half-order spaces. Interchanging legs or reversing both signs gives the same bounds. The temporal frequency here is \(3(n-m)\); the temporal sum with spatial difference, the reference-wave corrections, and the repeated interactions remain separate parts of the physical return.

[New single-leg finite part and physical germs](2026-12-07-e68bc6c3-R545-moderate-single-leg-primitive.md) · [Physical formula for the two-foot matrix](2026-12-07-e68bc6c3-amplitude-distinct-foot-reflected-phase.md) · [Numerical inequalities](2026-12-07-e68bc6c3-R545-moderate-two-foot-contour.mjs) · [Receipt](2026-12-07-e68bc6c3-R545-moderate-two-foot-contour-receipt.json)

## A contour that uses both available terminal strips

At any real material time put \(p=3\theta\), and let \(y\) be its Möbius angle. For either foot let \(Y_0\) be the finite northern Eulerian clock from R545. The exact northern terminal material coordinate is \(G(Y_0)\), where \(G\) is real on the real axis and \(\|G-\mathrm{Id}\|<.00002303\) on width \(.00310\). Thus \(|G'-1|<.00981\) on width \(.00075\). The full label is \(A(H_0(G(Y_0)))\) up to a real translation. The R545 simultaneous correction has \(|A'-1|<.278\) on width \(.0006031934\); the explicit polynomial \(H_0\) has \(|H_0'-1|<.141\) on the terminal arguments used here. Write \(E_\pm=H_0(G(Y_{0,\pm}))\).

Take \(h=.000595\). For each real \(y_0\), increase \(v\) from zero in \(y=y_0+iv\) until the first of \(\Im E_+,\Im E_-\) equals \(h\). Both functions increase strictly until that time. Indeed \(\Re Y_{0,y}>.39464\), \(|Y_{0,y}|<2.531\); hence
\[
 \Re E_y\ge .39464-2.531[.141+1.141(.00981)]>.0094 .
\]
The vertical imaginary parts of the successive real analytic maps may also be estimated one at a time. As long as \(|\Im Y_0|\le .00075\),
\[
 .859(1-.00981)(.39464)v\le \Im E_\pm
 \le 1.141(1+.00981)(2.531)v.
\]
If either finite terminal argument first hit \(.00075\), its corresponding \(\Im E\) would already exceed \(h\). The first crossing therefore exists before that happens. The periodic contour is the graph of the minimum of two implicitly defined Lipschitz heights. Its angular measure in physical \(p\), relative to the unit real angular measure, is below 795 by the implicit derivative bound and \(|dp/dy|<2.55\). It stays in \(|\Im p|<.00453\).

On this graph put \(b_0=.722[.859(1-e)(.39464)h]/[1.141(1+e)(2.531)]\) and \(b_1=.722h\), using \(e=.00002303/(.00310-.00075)\). Both true phases have imaginary part at least \(b_0>.0000494490\). At least one has imaginary part at least \(b_1=.000429590\). Thus their total exponential damping is at least
\[
 E_{mn}=b_0(m+n)+(b_1-b_0)\min(m,n).
\]
The contour may be chosen independently at each real time. All physical integrations by parts are first identities of the integrals on the real angular circle. Each resulting angular integral is then deformed by holomorphy and periodicity; no derivative of a time-dependent contour occurs.

## End subtraction and the uniform envelope

Use the physical density \(B=J\mathscr V\) from the cited two-foot formula. The reference potential has zero integral in \(x\) at every fixed optical time because \(m+n>0\). On the middle region, at inward distance at least \(10^{-6}\) from both physical roots, the R545 inequalities for \(d,Q,\partial_\theta\log W,D_0P\) apply on the entire graph. The two integrated divergences in \(B\) supply the bulk terms \(rD_0P D_0T-r^{-1}P_\theta T_\theta\) and the two boundary terms \(rD_0P T\), where \(T=\exp i(m\Lambda_++n\Lambda_-)\), \(P=\frac12\log(z/(wW))\), \(r=Q/z\). Each of \(|rD_0 T|,|T_\theta|\) is at most \(30(m+n)\exp(-E_{mn})\). The material flux \(rD_0P\) is continuous across every quintic node since the scalar is \(C^2\).

At either true root, with \(t\) the inward material distance, set \(A_0=(2/3)\sqrt{\mu_e}H'_e/Q_e\), \(\mu=-k/t\). The root labels coincide up to the two real translations. The coefficient of \(t^{-1}\) in \(BT\) is proportional to \((n-m)H'_e\exp(i(m+n)H_e)\), whose complete angular integral vanishes. Conversion from the optical cutoff to the material finite part adds the term with \((2/3)\log A_0\) paired with this coefficient. On the graph \(|\log A_0|<25\): the derivative \(H'_e\) has modulus between .09 and 10 by the four clock derivative factors, \(Q_e\) has modulus between .475 and 2.51, and \(\mu_e\) lies between 2.09 and 21.1. The logarithms of the northern correction, the finite northern polynomial, \(G'\), \(Y'_0\) and the Möbius derivative are the branches continuous from the real circle. The first four factors have positive real part; the Möbius logarithm has imaginary part of magnitude less than \(\pi\). The right-half-plane bounds for \(-C,W\) give \(|\arg Q|<3\pi/4\). These bounds also cover the southern root expressed using either true foot.

For the inner pieces use the same exact identity for \(t^{5/2}B\) as in the cited two-foot calculation. The new \(W,Q,\mu,w,w^2V_f,c_0\) bounds are those of the R545 single-leg note. Reserve the nested angular strips \(.008,.006,.005\) in \(p\) and time radii \(.0004,.0001,10^{-6}\). Direct Cauchy bounds in that identity give \(|t^{5/2}B|<100\) on the innermost domain; the calculator gives a bound below .975. Inward time is allowed on a complex disk in this estimate, using the true root germ determined by the adjacent element.

Write \(l=m+n\), \(\delta=1/(500l)\). For \(\delta\le t\le10^{-6}\) use \(100t^{-5/2}\) on the corresponding real-time angular graph. For \(0\le t\le\delta\) keep the root graph and continue in \(|\sqrt t|\le2\sqrt\delta\). In this disk the normalized material foot displacement is at most \(7|t|\). The finite terminal clock at the root changes by at most \(8(7)|t|\) on that displacement and hence remains strictly inside the strip of the \(A\) correction: \(h+224/(500l)<.00060319\) when \(l\ge200000\). The true root label changes by at most \(10(7)|t|\). It follows that \(|T|\le3e^{-E_{mn}}\) on the disk. The angular mean of \(t^{5/2}BT\) has zero linear and cubic coefficients in \(\sqrt t\); the cubic is the derivative integral displayed above. The finite part of the mean is therefore at most its disk supremum times \(\delta^{-3/2}(2/3+1/2+1/4)\). These formulas prove
\[
 |K_{mn}|\le (4\,10^{20}+2\,10^{11}l+3\,10^{10}l^{3/2})e^{-E_{mn}},\qquad l\ge 200000 .
\]
The polynomial accounts for both root graphs, both cutoff conversions and the complete middle integral.

If \(m,n\ge J\), then \(E_{mn}\ge (b_0+b_1)J+b_0(l-2J)\). Both conjugated half-order entries cost at most \(\sqrt{l/J}\) in addition. Above \(L=2J\) the logarithmic derivative of the total polynomial factor is at most \(5/(2L)\). Summing each row or column by a geometric series proves the stated operator bounds; the calculation uses \(1/(1-e^{-d})\le1+1/d\). This evaluation retains the other foot even in the worst angular ratio, because its frequency is at least \(J\).
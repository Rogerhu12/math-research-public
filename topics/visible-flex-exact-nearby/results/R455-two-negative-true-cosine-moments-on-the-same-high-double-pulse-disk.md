# R455. Two strictly negative true moment defects on the same high double-pulse disk

Use the R422 metric at \((t,s)=(1,0)\), the exact frozen R407 primitive \(Q_*\), and the normalized material-angle mean of R412. For \(j=1,2\), put \(d_j=\langle(C_g[Q_*]-C_*)\cos(2j\theta)\rangle\). The same actual positive disk satisfies
\[
 d_1<-0.00000557,\qquad d_2<-0.00000790609.
\]
R447 supplies the second inequality. For the first, its original root-pressure half-width alone cost more than the signal. The estimate below tests the nonlinear equation against an interior band and uses the genuine potential between the R447 barriers. The pole, length, shape and common two-jet bounds are those of R422. This gives a strict two-component sign at one high endpoint. The two-moment common zero and complete function match remain open.

## Exact weak formula

Write \(v=a_y\), \(b=v/a\), \(W=v^2+a^2K\), \(a_0=a(0)\), and let \(q\) be the true solution. Use \(l=.08,\ u=.5,\ L=.42,\ \phi=\cos2\theta\). On \([l,u]\) set \(\eta=\sin(\pi(y-l)/L)\), \(h=2\eta^2/L\), and extend both by zero. Let \(H(y)=\int_y^u h\), so \(H=1\) below \(l\). The R412 transport law \((aC)_y=q_{\theta\theta}/a^2+bq_y\) gives
\[
 a_0\langle C_g(0)\phi\rangle
 = b_0\langle q(0)\phi\rangle
 +\int_l^u h\langle(a C_g-bq)\phi\rangle\,dy
 +\int_0^u H(4-W)\langle q\phi\rangle/a^2\,dy. \tag{1}
\]
All references to \(q\) permit an additive radial-independent constant.

On \([y_1,u]\), \(y_1=.04000786875623167\), use the true metric with the R447 interior trial \(\bar q=\int a m\,dy+a^2U+k\). Here \(U\) is the actual angular Hermite polynomial and \(m\) the radial cubic. Set \(\bar A=\bar q_y/a=m+2vU+aU_y,\ \bar B=\bar q_\theta/a^2=U_\theta,\ \bar C=(K+\bar B^2)/\bar A\). Define \(w=q-\bar q,\ Y=w_y,\ T=w_\theta/a\). For the arithmetic mean \(S_m\) of the two shape matrices let \(d=C_m/A_m, e=B_m/A_m\). Both endpoint determinants equal \(K\); polarization gives
\[
 a(C_g-\bar C)=-dY+2eT,\qquad
 P=dY^2-2eYT+T^2=-a^2\det(S_g-\bar S)\ge0 .
\]
In fact \(\det S_m\ge K\) by the two-dimensional positive matrix determinant inequality (diagonalize \(\bar S^{-1/2}S_g\bar S^{-1/2}\), whose eigenvalues multiply to one). Expanding the determinant instead at the trial endpoint gives the exact second identity
\[
 a(C_g-\bar C)=-\bar dY+2\bar eT+\frac{P}{a\bar A},
 \qquad \bar d=\bar C/\bar A,\quad\bar e=\bar B/\bar A . \tag{2}
\]
After integration by parts in the band the linear defect in (1), restricted to \(y\ge y_1\), is \(\int\langle Gw\rangle\) with
\[
 G=\{h'\bar d+h(\bar d_y-b-2\bar e_\theta/a)+H(4-W)/a^2\}\phi
       -2h\bar e\phi_\theta/a.
\]
This integration has no radial trace term because \(h(l)=h(u)=0\).

Let \(E=(a\bar C)_y-\bar q_{\theta\theta}/a^2-b\bar q_y\), and \(I=\int_l^u\langle\eta^2P\rangle\). Subtract the two transport equations and integrate against \(\eta^2w\). This gives \(I=\int\langle2\eta\eta'wa(C_g-\bar C)+b\eta^2wY-\eta^2wE\rangle\). The dual norms of the linear functionals \(a(C_g-\bar C)\) and \(Y\) with respect to \(P\) are \(C_m/\sqrt{\det S_m}\) and \(A_m/\sqrt{\det S_m}\), respectively. R422 bounds both true principal curvatures by 7.27. Thus if \(|w|\le\epsilon(y)\),
\[
 \begin{split}
 I&\le \sqrt{I T_0}+V_0,\\
 T_0&=\int_l^u\frac{\epsilon^2}{K}
 \left(2|\eta'|\frac{7.27+\max_\theta\bar C}{2}
 +|b|\eta\frac{7.27+\max_\theta\bar A}{2}\right)^2\,dy,\\
 V_0&=\int_l^u\eta^2\epsilon\max_\theta|E|\,dy.
 \end{split} \tag{3}
\]
The nonlinear moment error in (1) is at most \(2I\sup 1/(a\bar A)/L\).

## True potential enclosures, including the actual input

R447 compares the actual \(Q_{192}\) disk between smooth signed-root Hamilton–Jacobi fields \(H_-\) (above) and \(H_+\) (below) with radial additions of magnitude \(R(y)=\int_0^y a\rho p_r\), where \(\rho=aK/(1-v^2)^{3/2}\). A constant is fixed identically at the rim for both. Before \(y_1\), the R447 normalized addition vanishes up to \(y>.005044\) and \(p_r<.00003\). The delayed pulse vanishes, the first pulse is at most \(2y\), and the floor is at most \(.025\cdot10((.040008-.005)/.395)^3\). Hence \(K<.081\); using \(a<1.18,\ |v|<.568\) gives \(R(y)<.22\,10^{-6}\). These geometric inequalities also follow from the root quadrature below.

At the first R447 crossing, the upper scalar offset is at most \(0.309490\,10^{-6}\) and the lower at least \(-0.309485\,10^{-6}\) before the addition. The corresponding angular extrema are less than \(0.048325\,10^{-6}\) above and greater than \(-0.048319\,10^{-6}\) below. These are the signed \(dh,dl\) of row 396 and the two first-crossing entries in the paid R447 join. Consequently \(\sup(H_--H_+)(y_1)<.716\,10^{-6}\). The radial corrections add at most \(2R(y_1)\) to the width. Choose the two annular comparison constants arbitrarily close to the corresponding first-crossing bounds, on the strict side. The R447 paid overlap surpluses at the second crossing exceed \(1.67\,10^{-7}\), so the constants can be chosen this close for both signs. Center their midpoint by \(k\). R427 bounds the oscillation of the two rim primitives by \(\Delta=.10920409\,10^{-6}\). Centering their difference and applying the comparison principle costs at most \(\Delta/2\) in potential. The half-width at \(y_1\) is therefore below \(.65\,10^{-6}\). On each R447 inner weight leaf with endpoints \(w_j,w_{j+1}\) this proves
\[
 |q-\bar q|\le\epsilon(y)=.65\,10^{-6}+
 \int_{y_1}^y a\{\max(w_j,w_{j+1})+\rho\,(2.75903\,10^{-7})\}\,dy. \tag{4}
\]

For \(y<y_1\) the weak reference is the first cosine of the R447 cubic interpolation of the lower signed trial. Its difference from the exact lower Hamilton–Jacobi field in the projected moment is bounded by \(.763\,10^{-6}/\pi\) through the validated angular derivative, integrating by parts against \(\cos2\theta\). To bound the root gap at every earlier radius, subtract the two exact Hamilton–Jacobi equations. For equal slope \(p\), the right side \((a^2K+p^2/a^2)/(\mathcal P-\sigma)\) exceeds its analogue with \(\mathcal P+\sigma\) because both denominators are positive and \(\sigma=.000066-.0006y>0\). Linearizing the slope dependence and following the smooth periodic transport characteristics shows \(H_--H_+\) is nonnegative and nondecreasing on each such characteristic. Every characteristic reaches \(y_1\). Thus the same \(.716\,10^{-6}\) bound holds throughout the root interval. A scalar function lying between two constants distance \(D\) apart has first-cosine moment at most \(D/\pi\) in absolute value. With the radial additions and the actual primitive transfer this gives, throughout \([0,y_1]\),
\[
 \big|\langle q\phi\rangle-\tfrac12 q_{+,1}^{\rm trial}\big|
 <(.716+.44+.763+.109205)10^{-6}/\pi<1.5\,10^{-6}.
\]
At \(y=0\) the selected trial coefficient agrees with the \(Q_{192}\) coefficient to \(10^{-12}\). The true-rim transfer costs at most \(\Delta/\pi\) there.

## Continuous quadratures and budgets

The matching-weak-first checker uses the selected R447 root, inner trial, and certified geometry table. Its normalized material angular grid has 1024 points in \(x=2\theta\). For each of 1832 physical leaves it uses the R403 fixed-point Hermite and geometry models. It checks adjacent interval endpoints, the cut at \(l=.08\), and both endpoints of the union. On the 659 band leaves, the angular interval fields use the radial coefficient tail and an angular derivative bound times \(\pi/1024\) in \(x\); both even and odd fields are included. This bounds every angular cell, including the extrema. For the signed reference integral the checker uses 24 midpoint panels per leaf. On a panel of width \(h_r\) its normalized mean error is at most \(\sup |f''/2|h_r^2/12\). The checker differentiates the physical trial, metric, quotient, and weight through order two. In the periodic angular mean it bounds Cartesian Fourier derivatives through four for \(\bar C\cos x\), using positive \(\min\bar A\) in the quotient recurrence. Four integrations by parts bound the trapezoidal error by \(\pi^4\sup|(\bar C\cos x)^{(4)}|/(45\cdot1024^4)\). R403 integer Laurent coefficients have scaling \(2^{82}\); the 10-stage radix-two transform uses its rational enclosure trigonometric table. Each butterfly has root-of-unity and arithmetic error below \(2\,10^{-15}\) times the sum of its input radii in absolute amplitude. Across ten stages, coefficient \(l^1\) error below \(10^{-12}(1+\|p\|_1)\) suffices; the checker uses \(2\,10^{-11}(1+\|p\|_1)\) or more. Scalar interval operations in the angular enclosure pad each operation by \(4\,10^{-14}(1+\max|\mathrm{endpoint}|)\). Root quadrature uses 16 subintervals in each of 396 cells with R395 integer interval Horner evaluation.

The integrated linear error after division by \(a_0>1.14981193481480\) is less than \(3.788509\,10^{-6}\). In (3), \(T_0<1.696881\,10^{-8}\), \(V_0<5.129684\,10^{-8}\), and \(\sup1/(a\bar A)<1.001266\). The nonlinear error after division by \(a_0\) is less than \(.375196\,10^{-6}\). The full normalized interior error is below \(4.164\,10^{-6}\).

The signed annular reference (the last two terms of (1) restricted to \(y\ge y_1\)) is \(-.022347531629684014\) with error \(<.000000069073\). The root volume reference is in \([-.005729129147820,-.005729054732219]\), and the boundary term is in \([-.026282450601673,-.026282450601672]\). The upper bound for their normalized sum, including the quadrature errors, is \(-.0472763990740\). The root enclosure \(0<W<1,\ a>1.14\) bounds the normalized root volume error by \(.040008\,(4/1.14^2)\,1.5\,10^{-6}/a_0<.161\,10^{-6}\); the true-rim error is below \(.015\,10^{-6}\). Combining these with the R407 donor lower endpoint \(-.04726647973123653\) proves the strict first-moment claim.

The read-only [Actions run 47583359374](https://github.com/Rogerhu12/math-research-public/actions/runs/47583359374) completed at commit `1e46725cf857bc279755fc625c10b2bad7bf8436`. Its initial Node 18.20.8 candidate yielded a different annular digest. The job selected Node 24.22.3, which passed the R447 root and inner byte checks and executed the observer. Its geometry byte check also passed. The job 145872657273 produced the recorded SHA-256 `ef96552df5426b7adf1d8aaa515581f1266b7f0b5419804e7b27c2215c978a9f` and the sharper outward value \(d_1<-0.00000558008398\).

[Executable checker](../notes/2026-12-06-e68bc6c3-matching-weak-first/check.mjs) · [receipt](../notes/2026-12-06-e68bc6c3-matching-weak-first/receipt.json).

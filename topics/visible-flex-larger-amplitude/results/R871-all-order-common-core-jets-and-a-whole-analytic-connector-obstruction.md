# R871. All-order tangency and a whole-connector analytic obstruction at a moving asymptotic label

For the actual two rims in R866 there is a nonempty open interval of material angle on which a common isometry forces every finite-order geometric departure from the ruled core to vanish, whenever the indicated one-sided spatial jets exist. A phase-independent change of material coordinates removes the remaining tangential jets. At the final phase the relevant ruled core is an explicit constant-latitude screw surface. On a longitudinally analytic connector its local defining equation then continues along the **entire** real material path and contradicts the required displaced terminal rim. This conclusion applies to three-dimensional angularly and temporally varying fields under the stated regularity, without assuming a fixed tangent trace or a time derivative. It does not exclude a \(C^2\) continuation or a positive-tolerance candidate.

## 1. Where the curvature actually crosses zero

Write \(a=r_*\in[.990499,2.009501]\), \(\eta=\psi+\xi_*\) for either complete central rim in R866, and \(s\) for inward physical arclength. Use \(A_\alpha(\psi)=P_\alpha(\eta)+a u_\alpha(\eta)+b e_z\), \(U_\alpha=e u_\alpha(\eta)\) and the orthonormal \(E_\alpha,B_\alpha\) of R861. The quantities \(h,d,\lambda,a,S^2=(a\lambda)^2+d^2\) are phase independent. Direct physical differentiation gives
\[
 A_\psi=h u+S E,\quad
 A_{\psi\psi}\cdot u=-a\lambda^2,\quad
 A_{\psi\psi}\cdot E=a h\lambda^2/S,\quad
 A_{\psi\psi}\cdot B=Q_\alpha(\psi)
       =\lambda(S^2\kappa_\alpha-dh)/S.                              \tag{1}
\]
Take the actual labels in a small open interval \(I\) around \(\psi_0(1.10)-\xi_*\). The R861 calculations put the initial spherical curvature below \(-3\) and the terminal \(\kappa=\tan(.10)>.10\) at the central label, with the latter on a full constant-latitude terminal neighborhood. The sign change persists on \(I\).

The needed zero occurs on a smooth analytic branch of the donor, even though the complete donor has some finite-order branch joins. At fixed material label the relative longitude in the broad packet decreases continuously as the center \(c=1.10+1.20\alpha\) increases. In that part of the donor the fixed-label equation has the form \(\cos(.10)\tau+I_b(\tau-c)=\mathrm{constant}\), with \(\cos(.10)+I_b'=\sqrt{\cos^2\beta+\beta_\tau^2}>0\). Thus \(d(\tau-c)/dc=-\cos(.10)/\sqrt{\cos^2\beta+\beta_\tau^2}<0\). The label moves from the crest neighborhood to the background left of the packet. At relative longitude \(-.65\) the cosine-convolution formula is still on its single analytic central branch, the second derivative of the latitude is positive, and the latitude is positive. More quantitatively \(\cos(\pi(.65)/.78)=\cos(5\pi/6)<-.86\) gives \(\beta_{\tau\tau}>3\). The signed numerator of \(\kappa\) is \(p\beta_{\tau\tau}+p^2 z+2z\beta_\tau^2\), \(p=\cos\beta>.825,\ z=\sin\beta>0\); its denominator is \((p^2+\beta_\tau^2)^{3/2}<1.43^3\). Hence \(Q_\alpha>0\) there while it is negative near the original crest. After shrinking \(I\), each of its labels therefore has a phase at which \(Q_\alpha=0\) in the smooth branch between the crest neighborhood and \(-.65\). The threshold \(|dh/S^2|<2\,10^{-13}\) is included here.

At every fixed phase the zero set of \(Q_\alpha\) contains no open subinterval in \(I\). Indeed the constant background has \(Q_\alpha\ne0\), and the donor's actual packet interior has no locally constant spherical curvature, including on its separate smooth end-wing branches (R834 §4). Only finite branch endpoints need to be omitted when taking high derivatives at that phase. The terminal-phase surface and its screw extension are analytic on the whole chosen rim interval.

## 2. A common material jet at every finite order

Suppose a family of continuations has the same actual metric at all phases and joins the above core with its indicated first two jets. Assume the continuation is one-sided \(C^\infty\) near the rim on each smooth donor portion used above; a finite-order version only requires the derivatives used in that finite induction, including one angular derivative of its Taylor coefficients. No regularity in phase beyond existence of the family is needed for this coefficient comparison. There are smooth formal material coefficients on \(I\)
\[
 r(s,\psi)=a+es+\sum_{k\ge2}r_k(\psi)s^k,\qquad
 \eta(s,\psi)=\psi+\xi_*+\sum_{k\ge2}v_k(\psi)s^k                 \tag{2}
\]
such that, to every finite order, each smooth-phase germ has the same Cartesian \(s\)-jet as
\[
 P_\alpha(\eta(s,\psi))+r(s,\psi) u_\alpha(\eta(s,\psi))+b e_z .
 \tag{3}
\]
The coefficients in (2) are common to the phases. This is a formal assertion; no convergence of the coordinate series has been assumed.

To prove it, truncate the common map at order \(k-1\), starting with the agreed true first jet. Its induced metric is exactly common to all phases, even off the rim, since the core metric is \(dr^2+2h\,dr\,d\eta+(h^2+S(r)^2)d\eta^2\). Denote the Cartesian difference between the candidate and this map by \(s^k Z_\alpha(\psi)+O(s^{k+1})\), \(k\ge2\). The \(s^{k-1}\) coefficients of the two metric differences in \(g_{ss}\) and \(g_{s\psi}\) are \(2k\,Z_\alpha\cdot U_\alpha\) and \(k\,Z_\alpha\cdot A_{\alpha,\psi}\). Their common values fix \(Z_\alpha\cdot u_\alpha\) and \(Z_\alpha\cdot E_\alpha\) independently of phase. The \(s^k\) coefficient of the angular metric difference is \(2 A_{\alpha,\psi}\cdot(Z_\alpha)_\psi\). Differentiating the already common \(Z_\alpha\cdot A_{\alpha,\psi}\) therefore shows \(Z_\alpha\cdot A_{\alpha,\psi\psi}\) is common as well. Formula (1) implies
\[
 Q_\alpha(\psi)(Z_\alpha\cdot B_\alpha)=I_k(\psi)                 \tag{4}
\]
with the same right side. These common functions can be taken from the terminal phase, smooth on all of \(I\).

For each fixed label use its smooth crossing phase from Section 1 in (4). This gives \(I_k(\psi)=0\) throughout \(I\). At any other phase, the nonzero points of \(Q_\alpha\) are dense on its open smooth portion, hence \(Z_\alpha\cdot B_\alpha=0\) also at its zeros there by **spatial** continuity. This reasoning does not require the candidate's higher jets to depend continuously on time at a crossing.

It remains to fit a tangential displacement. Adding \(v_k=(Z_\alpha\cdot E_\alpha)/S\) and \(r_k=Z_\alpha\cdot u_\alpha-hv_k\) to (2) changes the order-\(k\) Cartesian coefficient by \(r_k u_\alpha+v_k A_{\alpha,\psi}=Z_\alpha\). This closes the induction. The lower true rim obeys the same calculation with its inward coordinate and a common vertical translation. In particular a finite nonzero normal cubic or quartic image marker at a label of \(I\) cannot constitute an exact isometric departure from the appropriate commonly reparametrized core continuation under these hypotheses.

## 3. The terminal background has a real screw graph

Choose a label in \(I\) and the terminal phase \(\alpha=1\). Write \(p=\cos(.10)\), \(z=\sin(.10)\) in this section. In this background \(u=p e_r+z e_z,\ N=-z e_r+p e_z\), and \(d\psi=(p/\lambda)d\tau\). Integrating the **true skew** primitive gives the analytic extension
\[
 X(r,\tau)=C+r p e_r(\tau)-k_r e_\phi(\tau)
              +(rz+k_z\tau)e_z,\quad
 k_r={p\over\lambda}(hp-dz),\quad k_z={p\over\lambda}(hz+dp).       \tag{5}
\]
The vector \(C\) includes the actual integration constant and upper height of this neighborhood. Formula (5) is an analytic screw extension of this background piece; it need not equal the real packet continuation at longitudes in a different donor piece.

Relative to \(C\), let \(R\) be horizontal radius, \(\omega\) a continuous lift of the world horizontal angle, and \(Z\) the vertical coordinate. On the positive-radius branch \(\varrho=\sqrt{R^2-k_r^2}=rp\) and \(\tau=\omega+\arctan(k_r/\varrho)\), after fixing the lift at the initial point. Hence a genuine local defining equation for (5) is
\[
 G=Z-{z\over p}\varrho
       -k_z\left[\omega+\arctan(k_r/\varrho)\right]=0 .           \tag{6}
\]
By (2)–(3) the value of (6) on the true terminal-phase candidate has **all** longitudinal Taylor coefficients zero at the upper central rim. This uses only finite jets of the common coordinate map at each order, since (6) vanishes on every finite-order reparametrization of the analytic surface (5).

## 4. A whole actual connector cannot be analytic in longitudinal arclength

Assume in addition that this terminal-phase Cartesian curve at the chosen label is real analytic in physical \(s\) at its upper endpoint and throughout the connected open interval \(0<s<.881\), with continuous lower endpoint. The analytic-at-the-endpoint assumption means it agrees with its Taylor germ on a right neighborhood; flat functions on a punctured open interval are not included in this assumption.

At both real endpoints the horizontal position is the same, with radius \(R_0=\sqrt{(ap)^2+k_r^2}>.985\). The curve has unit physical speed and total length .881. At every point its horizontal distance from that common endpoint projection is at most \(\min(s,.881-s)\le.4405\). Hence the whole path remains in a horizontal disk avoiding the axis, \(R>.544\), and one analytic branch of the world argument is defined on this disk. In particular there is zero winding and the square root in (6) stays real, with \(|k_r|<2\,10^{-6}\). All terms of (6) composed with the actual curve are analytic throughout the longitudinal interval and at its initial end. Their zero Taylor series and the real identity theorem imply (6) vanishes up to the lower endpoint. Yet \(R,\omega\) there have exactly their initial values and \(Z\) is lower by the actual \(H=.47\). The left side equals \(-.47\), a contradiction.

This excludes exact closure in the indicated analytic class for the specific macroscopic moving core, irrespective of the interior codimension-one height-chart choices. A single interface of genuine nonanalyticity can prevent the global identity argument. A merely strong-\(C^2\) time path, finite positive strain, a flat infinite-order onset, a changed core with no curvature crossing, or a continuation with insufficient higher spatial regularity falls outside the corresponding step. No bound at \(10^{-6}\) for the general admissible fields follows from this theorem.

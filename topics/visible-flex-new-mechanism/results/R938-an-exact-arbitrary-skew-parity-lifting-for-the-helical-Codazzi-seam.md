# An exact parity correction for the second fundamental form of a skew helical torus

The direct Gauss–Codazzi development for the recovered constant-torsion orbit in job [143443088582](https://github.com/Rogerhu12/math-research-public/actions/runs/46876253732/job/143443088582) produced three final twist fractions between −0.00035 and 0.00127. The original finite potential has an exact restriction which explains why increasing its optimization accuracy cannot give an arbitrarily prescribed small skew. A smooth angular lifting removes this restriction for every skew and preserves both linear Codazzi equations. It leaves a scalar Gauss equation and a Euclidean closing condition to solve.

## Coordinates and seam

Write \(u\in[0,V]\), \(s\in\mathbb R/L\mathbb Z\), \(g=du^2+a(u)^2ds^2\), and let \(a>0\) be smooth. Use the even smooth reflection of \(a\) at \(V\), so in particular \(a'(V)=0\). The physical collar of half-width \(w=.015\) has \(a=\sqrt{1+u^2}\), \(0\le u\le w\). The source curve has unit speed, unit signed torsion, and smooth even signed curvature \(\kappa(s)\), with an open interval of constant curvature. Its true open ribbon is \(F(s,u)=\gamma(s)+uB(s)\). Choose the unit surface normal agreeing with the Frenet normal at the core and use
\[
 l=II_{ss}/a,\qquad m=aII_{su},\qquad n=II_{uu}.
\]
The collar has \(l=\kappa(s),m=-1,n=0\). In geodesic coordinates the equations are
\[
 m_u=a n_s,\qquad l_u=m_s/a^2+a'n,\qquad
 a''-m^2/a^3+ln=0 .
\]
Fix \(m=-1+\psi_s,\ n=\bar n(u)+\psi_u/a\) and integrate the second displayed Codazzi equation from \(l(s,0)=\kappa(s)\). The flux remains \(-L\). For skew \(h\) (arclength units), the remote identification with the reflected second half pairs \(s\) with \(R_h(s)=-s-h\). Its differential reverses both tangent axes; all three entries of \(II\) must be even there. Assume the uncorrected \(m,n\) already have that parity at \(V\). This holds for the sine/cosine remote boundary conditions in the original calculation.

## Why a finite potential locks the skew

If \(\psi(\cdot,u)\) has uniformly bounded angular Fourier degree and \(\bar n\) is independent of \(s\), the integrated \(l(s,V)\) equals \(\kappa(s)\) plus a finite trigonometric polynomial. Hence remote parity requires \(\kappa(s)-\kappa(-s-h)=\kappa(s)-\kappa(s+h)\) to be such a polynomial. When \(|h|\) is less than the length of an open constant-curvature interval, the interval overlaps its \(h\)-translate. The polynomial vanishes on an open subinterval, and thus vanishes identically. Every such realizable skew is already a period of the original \(\kappa\). This applies at every fixed finite angular degree even when the number of radial modes is unrestricted. It is a restriction on the parameterization.

## Lifting every odd seam value

Put \(\sigma=s+h/2\), so reflection sends \(\sigma\) to \(-\sigma\). Write the odd part of \(l(s,V)\) as \(\sum_{j\ge1} o_j\sin(k_j\sigma)\), with \(k_j=2\pi j/L\). Choose a smooth \(\chi(u)>0\) on \((w,V)\) which vanishes identically on the collar and is flat at \(w,V\). A correction \(\delta\psi=f(u)\sin(k\sigma)\) supported in this sense changes the sine coefficient of \(l(\cdot,V)\) by
\[
 \Lambda_k f=\int_w^V \left(-k^2 f/a^2 + (a'/a) f'\right)\,du
             =\int_w^V H_k f\,du,\qquad
 H_k=-k^2/a^2-(\log a)'' .
\]
The boundary term vanishes at both ends. Define
\[
 f_k={\chi H_k\over\int_w^V\chi H_k^2\,du},\qquad
 \delta\psi=-\sum_{j\ge1}o_j f_{k_j}(u)\sin(k_j\sigma).
\]
The denominator is positive. Smooth matching to the prescribed collar gives \((\log a)''(w)=(1-w^2)/(1+w^2)^2>0\); thus \(H_k<0\) on a right neighborhood of \(w\) with \(\chi>0\). For large \(k\), division by \(k^2\) in \(H_k\) gives uniform convergence to \(-a^{-2}\) with all \(u\)-derivatives, and the denominator divided by \(k^4\) tends to \(\int_w^V\chi a^{-4}>0\). Consequently \(\|\partial_u^d f_k\|_\infty=O_d(k^{-2})\). Smooth periodic \(l(\cdot,V)\) has rapidly decreasing \(o_j\). The series converges with every mixed derivative, is flat at the two ends, and gives \(\Lambda_k f_k=1\) mode by mode. It cancels precisely the full odd part of \(l(s,V)\). Its resulting \(m,n\) and all their jets retain their old values at the collar edge and the remote seam. Its resulting \(l\) retains the true collar, changes only its required odd value at the remote seam, and continues to satisfy the two Codazzi equations. The resulting \(l\) correction is constant through its endpoint jet in \(u\) since the integrand is flat. This argument works for every prescribed \(h\), independently of whether the scalar Gauss equation is satisfied. The corrected \(l\) is recomputed from the potential; Gauss need not survive the correction and must be imposed on the corrected fields.

## A Euclidean anchor for a flat connection

Fix the ambient half-turn \(Q_0\) of the physical core that exchanges the two transverse halves. Choose \(s_*=-h/2\bmod L\). At \(V\) write \(E=(e_1,e_2,\nu)\) for the orthonormal frame and \(D=\operatorname{diag}(-1,-1,1)\). The anchor equations are
\[
 F(s_*,V)=Q_0F(s_*,V),\qquad E(s_*,V)=Q_0 E(s_*,V)D .
\]
Equivalently, the point lies on the fixed axis of the half-turn and the normal is parallel to that axis. If \(Q_0\) includes translation, its action on points is affine and the equation for \(E\) uses its linear part. Here the archived coordinates place the axis through the origin. Suppose the corrected smooth fundamental forms solve Gauss as well as Codazzi. Parallel development from the true longitudinal core then yields \(F_s=ae_1\). The initial longitudinal holonomy is identity by the archived closed space curve; flatness propagates it across the cylinder. At the remote seam the two reflected developments and their frames solve the same longitudinal Gauss–Weingarten ODE: \(a'(V)=0\), and \(l,m,n\) have the required parity. Their values at \(s_*\) agree by the anchor equations, so uniqueness gives agreement all around the seam. In particular this produces a regular \(C^2\) glued immersion, since the metric first jet and both reflected second forms match. Additional regularity across the seam can require higher matching jets. During an approximate solve the connection need not be flat: a small anchor error alone says nothing about errors away from the anchor. The computations therefore measure the entire Euclidean seam, frame, transported longitudinal derivative and actual developed Gram matrix on independently refined grids. Two unclosed developments do not define a reach value for a closed surface.

The lifting itself is an exact simplification of one torus boundary equation. A closed embedded solution with the requested thickness and material displacement remains open.
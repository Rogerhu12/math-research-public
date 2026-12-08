# Global material coordinates through both edges of the polar transition

The origin of the material polar disk is regular Cartesian. Write \(n=(\cos\beta,\sin\beta)\), \(D=\operatorname{diag}(1,-1)\), \(q=\rho n\), \(A=.12\), \(C=A^2/3\), \(R=.94\), \(k=.0875\). On \(.0951\le\rho\le.58\) the inner projection is
\[
 U(\rho n)=\rho n+g(\rho)\rho Dn+C\rho^3(-\cos3\beta,\sin3\beta),\qquad
 g(\rho)=2RA/(1+A^2\rho^2).
\]
Put \(\Delta=U(\rho n)-U(kn)\) and \(t=2AkDn/(1-A^2k^2)\). The unclipped height is \(b=b_0(\beta)+t\cdot\Delta+.16|\Delta|^2\), where \(b_0=-.003+Ak^2\cos2\beta+2RA^2k^2/(1+A^2k^2)\). For every \(\beta\) and every \(|v|\le.00060\) there is exactly one solution \(\rho_v(\beta)\) of \(b(\rho,\beta)=v\) in this interval.

Indeed \(|g'|\le2A^2(2RA)(.58)\), \(|g''|\le 2A^2(2RA)+8A^4(2RA)(.58)^2\). Taking radial derivatives on a fixed ray gives \(|U_\rho|>.7673\), \(|U_{\rho\rho}|<.0281\), and \(|\Delta|<.608\). Consequently
\[
 b_{\rho\rho}=.32|U_\rho|^2+(t+.32\Delta)\cdot U_{\rho\rho}>.182.
\]
At the lower endpoint \(|\Delta|<.00937\), giving \(b<-.00166\). At the upper endpoint \(|\Delta|>.34097\) gives \(b>.00772\) by the increasing quadratic lower bound on that range. Strict convexity proves uniqueness. At a root, \(b_\rho\ge (v-b(.0951,\beta))/(\rho_v-.0951)>.0021\), uniformly. The implicit roots and their angular derivatives are therefore smooth and periodic, with \((\rho_v)_\beta=-b_\beta/b_\rho\) and \((\rho_v)_v=1/b_\rho\). The bounds are ordinary bounds on the defining real formulas; the material coordinate is independent of a direction chosen by mesh interpolation.

The roots are in the true polar material disk. For \(|U|\ge.351\), the preceding lower bound gives \(b>.0006758\). Also \(U\cdot U_\rho/\rho>1-.228-.233-.228(.233)>0\) on the part of the ray up to \(.58\); use \(|U/\rho-n|<.228\) and \(|U_\rho-n|<.233\). The same elementary bounds extend the radial monotonicity to zero, since this horizontal map has the same analytic definition there. Thus the path from zero to either root stays inside the disk of radius .351 in inner projected coordinates. At the actual \(L>2.10\) its limiting support is larger than \(.339[.530(.04^2/7+.04(L-.04)/2+(L-.04)^2/2)+(L-.04)^4/50]>.50\), by the original convex support proof.

Let \(e\in[.00012,.00060]\). Starting at the true exterior rim \((R_0(x),\phi(x))\), one curvilinear band moves at fixed physical material angle \(\phi(x)\) to \(\rho_{+e}\). A second band follows \(\rho_{e(1-2u)}(\phi(x))\), a third moves at the same angle from \(\rho_{-e}\) to .0951, and a fourth moves from .0951 to .07 while turning the angle from \(\phi(x)\) to \(x\) by the monotone quintic interpolation already used on the original central disk. In the last band the radius depends only on \(u\), and its angular derivative is \((1-\chi)\phi'(x)+\chi>0\) whenever the registered rim has positive winding derivative. In the other three bands the physical angular coordinate is fixed on every radial line and the radial derivative is strictly negative. The interfaces have matching material points. The chart is piecewise smooth with strictly positive area in each open cell; adjacent normal chart derivatives need not coincide for a conforming \(H^1\) test space. Exact surface jets continue to come from the original analytic Cartesian polar formula on both sides.

This coordinate choice represents both rapid changes \(b=-e,+e\) by entire finite-element boundaries. It changes neither the underlying physical shape nor its mathematical Green function. Testing the whole weak objective, its complementary flux and the effect of the true width on a fixed shape still requires separately bounded integration and elliptic approximation errors.

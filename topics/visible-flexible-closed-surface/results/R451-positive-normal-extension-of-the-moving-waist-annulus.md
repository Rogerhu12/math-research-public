# R451. A nondevelopable moving extension on the fixed marked waist metric

For the complete fixed metric b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db, take the upper or lower annulus of R449, with the full parameter interval \(1/10\le f\le1/5\). Extend its physical position to \(1\le r\le1.053\). There are two explicit families on this same material annulus. The second has complete relative Gram norm at most \(9.08\,10^{-7}\), strictly below a true point of the first, \(9.17279952260\,10^{-7}\). Every added point \(1.02<r\le1.053\) of the second has both curvature eigenvalues strictly positive with respect to the continuation of the R449 normal, for every phase. World reflections transport that choice of normal. The original four marked disks keep their exact metric, their R449 phase dependence, and the marked pair whose endpoint chord decreases by more than \(5.17709\,10^{-6}\). Each individual extended bounded annulus has reach at least .74. The closure of the rest of the waist and repeated fixed-problem refinement to machine precision remain open.

## The two actual positions

Write \(R=1.02,t=(r-R)/.1\). On the added annulus the prescribed metric is \(E\,dr^2+G\,du^2\), with \(E=1+C_r^2/320000,\ G=r^2+9C^2/320000\). The quintic \(C\) is the original R395 flat-shoulder Hermite polynomial. Its incoming two-jet vanishes. Its normalized outgoing data are \(r_1^5/3,\ 3r_1^4/10,\ (96/5)r_1^3/100\) at \(r_1=1.12\). Put \(q=E-1\). For \(Y(s,u)\) the exact R449 developable position at planar radius \(s\), first take \(Y(\rho_0,u)\) with \(\rho_0=r+\frac12\int_R^r q\). For the second field take
\[
  X=Y(\rho,u)+H n(\rho,u),\quad H=.13(r-R)^3,\qquad
  \rho=r+\tfrac12\int_R^r(q-H_r^2).
\]
Here \(n\) is the continuous material normal before the world reflection or translation. On \(r\le R\) both positions are the exact original R449 position including each of its marked bumps. At \(R\) both radial maps have jet \((R,1,0)\) and the complete two-jet of \(H\) vanishes. These formulas define a single \(C^2\) position. On the compact new strip \(\rho'\ge1\), \(\rho'\le1.000066\), \(|\rho''|<.00450\), and \(\rho<1.054\).

## Directed Gram comparison

Use the Euclidean planar frame in the ruling domain and write \(S\) for the physical shape operator of \(Y\). With ruling foot angle \(\alpha\), parameter \(s\) along \(e-\beta T\), and \(J=R+s(1+\beta^2-\beta')\), it is positive rank one, \(S=(\lambda/J)ww^\top\), \(w=\beta e_r(\alpha)+e_\theta(\alpha)\). In the polar frame of the actual planar point, \(w_\rho=\beta R/\rho\) and \(w_\theta=[R+s(1+\beta^2)]/\rho\). The exact whitened error is
\[
 \operatorname{diag}(e,g)-(2H-H^2\kappa)M,\quad
 e=(q-H_r^2)^2/(4E),\quad g=(\rho^2-G)/G,\quad
 M=D_0 S D_0,\quad D_0=\operatorname{diag}(\rho'/\sqrt E,\rho/\sqrt G).
\]
This includes the mixed first form. Propagation over the original 512 angular cells and 128 parameter blocks gives \(\kappa<.080595,\ J>.6475754,\ M_{\theta\theta}>.0020346,\ \|\nabla S\|<15.34960\); the last derivative is taken in the flat planar coordinates. The polynomial bounds give \(\|M\|<.0807\). The lower spectral constraint at \(U=9.08\,10^{-7}\) uses \(\min(0,g)-(2H-H^2\kappa)\|M\|>-U\). For the upper constraint the rank-one determinant gives the sufficient inequality
\[
 g-U < A M_{\theta\theta}(U-e)/(U-e+A M_{\rho\rho}),\qquad A=2H-H^2\kappa,\quad U>e.
\]
The exact rational Bernstein rows on 128 radial cells leave positive slacks greater than \(1.5396\,10^{-7}\) and \(1.5212\,10^{-9}\), respectively. For the first family evaluate \(\rho_0(1.053)^2/G(1.053)-1\) exactly. The earlier interval upper for its whole relative Gram is \(9.20884053\,10^{-7}\). R449 pays the marked interior identically on both fields.

## Both principal curvatures throughout the new strip

Let primes in this paragraph denote planar-radius derivatives, set \(L=I-HS\), \(p=\nabla H\), and use the unnormalized normal \(n-Y_*L^{-1}p\). Direct differentiation in planar Cartesian coordinates gives the second form
\[
 S L+\nabla^2H+2\operatorname{sym}(p\otimes SL^{-1}p)
       +H\langle L^{-1}p,\nabla S\rangle .
\]
The derivative bound follows from \(w=\beta e_r+e_\theta\), \(|\nabla\alpha|=\sqrt{1+\beta^2}/J\), \(ds=e_r(\alpha)\cdot dx-s\beta\,d\alpha\), and \(dJ=(1+\beta^2-\beta')ds+s(2\beta\beta'-\beta'')\,d\alpha\). The certificate differentiates the original gate/table twice, including the true arclength parameter conversion. The correction to \(SL+\nabla^2H\), divided by \(H'>0\), has operator norm at most \((2H'\kappa+H\|\nabla S\|)/(1-H\kappa)<.000144\). The radial and angular Hessian eigenvalues are \(H''\) and \(H'/\rho\); \(H''/H'=2/[(r-R)\rho']-\rho''_{\rm material}/(\rho')^2>2\), where the derivatives of \(\rho\) in this displayed quotient are with respect to \(r\). Both exceed \(.94H'\). Thus the second form is positive definite, up to the exterior boundary. At the original seam the incoming rank-one form has its original zero eigenvalue.

## Reach with both boundary circles

In planar coordinates, \(\|D(Hn)\|\le H'+H\kappa<.000426\); for the extended bare frame the original R449 integrated horizontal derivative bound is below .00191. The marked part keeps its own original estimate. Hence on the whole horizontal projection one may use \(\epsilon=.00236\). On straight planar path segments in the addition, \(\|D^2(Hn)\|\le\|\nabla^2H\|+2H'\kappa+H(\|\nabla S\|+\kappa^2)<.0261\) by the formulas above and \(\rho'\ge1\). There the whole acceleration is below .107. Straight segments through a marked disk retain the R449 bound \(.118+.136\). Circular pieces of shortest planar detours follow the unchanged inner radius \(1\), with acceleration at most \(\sqrt{1+.118^2}\). For a possible pair of nearest points in a tube of radius .74, the planar chord is below \(d_0=1.48/(1-\pi\epsilon/2)<1.486\). The planar detour length is at most 1.14 times its chord, as in R449 since \(1.14-1.14^3(d_0/2)^2/6>1\). Integrating acceleration along that detour gives the same boundary normal-cone uniqueness criterion with value at most \(.74\sqrt{1+.118^2}[1.14/(1-1.14\epsilon)]^2<.974\). Global horizontal injectivity also follows by the full annular detour bound \(\pi/2\). This argument includes boundary-interior and boundary-boundary pairs.

Reproduce using Node on scripts/3f95_strong_waist_positive_arclength_extension.cjs at b47812f08efe2803f5e163f11c2bb670e352e84f and scripts/3f95_strong_waist_positive_normal_extension.cjs at 554d1d8f66ee93bf7031c199cb7651c3fa34c9fa, with the R449 sources at 11531061fef75d96de6d8e26e9da579ab908d907. The numerical whole-waist Cauchy return in run 46591201988, job 142449183157, uses a different incoming shoulder. Its final f2a74124 field had independently observed Gram .01284654 and curvature 2.83043; it supplies no closed extension of the result above.

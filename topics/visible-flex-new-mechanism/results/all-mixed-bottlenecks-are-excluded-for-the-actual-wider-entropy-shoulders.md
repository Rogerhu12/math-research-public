# All mixed bottlenecks are excluded for the actual wider entropy shoulders

Let \(\Sigma\subset\mathbb R^3\) be a compact connected embedded oriented \(C^2\) surface of reach at least \(R>0\). Let \(M\) be another such surface which agrees with \(\Sigma\), including tangent planes, on a closed unchanged part. Suppose the nearest point projection \(\pi_\Sigma:M\to\Sigma\) is a homeomorphism. Write \(\delta=\sup_{x\in M}\operatorname{dist}(x,\Sigma)\). If
\[
 0<\rho<R,\qquad \delta<R,\qquad \delta<2(R-\rho),
\]
a chord of length less than \(2\rho\) that is perpendicular at both of its distinct endpoints in \(M\) has both endpoints in the changed part.

Indeed start at an unchanged endpoint \(y\). For such a chord one would have \(x=y+d n\) for one of the two unit normals of \(\Sigma\) there, \(0<d<2\rho\). When \(d<R\), the normal tube theorem gives \(\pi_\Sigma(x)=y\). Since \(\pi_\Sigma(y)=y\), uniqueness on \(M\) gives \(x=y\). If \(d\ge R\), the open ball \(B(y+Rn,R)\) is disjoint from \(\Sigma\), by the reach bound or a limit of the strict-radius tangent balls. Hence \(\operatorname{dist}(x,\Sigma)\ge R-|d-R|=2R-d>2(R-\rho)\), again impossible. In fact normality at the unchanged endpoint alone suffices for this exclusion. A general Federer quotient for an arbitrary secant uses only one normal component and need not itself be the length of a doubly normal chord divided by two.

For clarity, if all absolute principal curvatures of \(M\) are at most \(1/\rho\), absence of the remaining doubly normal chords of length less than \(2\rho\) gives \(\operatorname{reach}(M)\ge\rho\). Here is the passage to doubly normal chords. Federer's reach formula minimizes
\[
 \Psi(x,y)=\frac{|y-x|^2}{2|\langle y-x,n_x\rangle|},\qquad x\ne y,
\]
with zero denominator contributing infinity. The uniform tangent-plane graph expansion of a compact \(C^2\) surface gives \(|\langle y-x,n_x\rangle|\le(1/\rho+o(1))|y-x|^2/2\) as \(y\to x\). Thus any infimum \(r<\rho\) is attained off the diagonal. Choose the sign of \(n_x\) so that \(c=x+r n_x\) is equidistant from \(x,y\). Near the pair that sign is fixed and \(\Psi\) is differentiable. Differentiating \(|y-c|^2=r^2\) at the minimum with respect to \(y\) shows \(y-c\) is perpendicular to \(T_y M\). Variation of \(x\) gives \((y-c)\cdot(v+rD_v n_x)=0\) for every \(v\in T_xM\), since the derivatives of \(r=\Psi\) vanish at the minimum. The tangent operator \(I+rDn_x\) is invertible as \(r/\rho<1\). Therefore \(y-c\) is normal to \(T_xM\) as well. Its length is \(r\), so the two distinct endpoints on that normal line are opposite about \(c\). This gives the required doubly normal chord of length \(2r\). Conversely such a chord of length \(d<2\rho\) gives a Federer quotient equal to \(d/2\). Only the necessary changed-region pair and curvature tests remain. [Federer, *Curvature measures*, Theorem 4.18](https://www.ams.org/journals/tran/1959-093-03/S0002-9947-1959-0110078-1/)

## Certifying the global projection

Here \(\Sigma=\{V=0\}\) is the actual analytic entropy torus, with \(V=S_\tau\), \(\operatorname{Lip}(\nabla V)\le2\), \(R=492373503017/2199023255552>0.223905\), and \(\rho=(9651569049619/4398046511104)/10<0.219452\). Its gradient points outward. Write \(Y_0\) for its single graph in the genuine Frenet tube. Suppose a replacement \(Y\) agrees off that tube, its displacement from \(Y_0\) there is at most \(d_*<R\), and \(\nabla V(Y)\cdot\nu_M>2d_*\) on the changed part with the consistent orientation. Then \(\nabla V(\pi_\Sigma Y)\cdot\nu_M>0\). In the open reach tube the projection differential is the tangent projection followed by an invertible parallel-surface tangent operator. The positive normal dot product makes its restriction to \(M\) a local diffeomorphism. The map \(\pi_\Sigma Y\) is homotopic to the identity via the pointwise straight interpolation from \(Y_0\) to \(Y\), which stays at distance at most \(d_*<R\) from \(\Sigma\). Hence this local diffeomorphism from a compact connected oriented surface is a degree-one covering and is globally one-to-one. Here \(d_*\) bounds both the actual nearest distance and the distance along that homotopy.

## Application to the new width \(0.11\) smooth near-minimum-acceleration shoulder

Let \(i=0.015,\ w=0.11,\ Z=0.045,\ t=(|u|-i)/(w-i)\) on a shoulder and use \(t=0\) on the protected ribbon. The genuine column is \(X=P(s,u)+zN(s)\). In the accepted interior normal plateau the new root obeys \(V(X)=\chi(t)V(P)\). The analytic old root is \(V(Y_0)=0\). The cutoff is \(\chi=1-(H_0*k_\varepsilon)((1+2\varepsilon)t-\varepsilon)\), with \(\varepsilon=1/50\), \(k_\varepsilon\) nonnegative, of unit mass and supported in \([-\varepsilon,\varepsilon]\). The nondecreasing \(H_0\) equals zero before zero, \(2t^2\) on the first half, \(1-2(1-t)^2\) on the second half, and one after one. Therefore
\[
 \chi(t)\le1-H_0(1.04t-0.04),\qquad
 |\partial_u\chi|\le\frac{1.04}{0.095}
       \min\{2,\ 4\max(0,1.04t),\ 4\max(0,1.04(1-t))\}
\]
for \(0\le t\le1\). For the derivative use \(0\le H_0'(v)\le2\), \(H_0'(v)\le4\max(0,v)\) and \(H_0'(v)\le4\max(0,1-v)\) on the whole real line. All statements concern the exact smooth convolution and hold for any kernel with the indicated support and mass.

The two previously returned certificates give the following convenient rational upper and lower functions, uniform in \(s\) and all \(|z|\le Z\):
\[
 E(t)=0.000164+0.002945t+0.009025t^2,\quad
 m(t)=0.437-0.19t,\quad e(t)=0.032+0.244t.
\]
They bound \(|V(P)|<E(t)\), \(\nabla V(X)\cdot N>m(t)\), and \(|\nabla V(P)-2r n(s,u)|<e(t)\), respectively. The [wider-tube proof](a-continuum-of-wider-closed-tori-with-the-exact-ribbon-and-full-diameter-control.md) gives the first two, using \(\sqrt{(0.095t)^2+0.025^2}\le0.095t+0.025\). For the third move the protected label by at most \(0.095t\), use the 2-Lipschitz gradient and \(|\partial_u n|\le1,\ r<0.28\), and include the entropy gradient error. On the protected ribbon use \(t=0\) with \(\chi=1,\ \partial_u\chi=0\).

By integrating the positive vertical derivative between the two actual column roots,
\[
 |X-Y_0|\le\chi E(t)/m(t).
\]
On the consecutive subintervals with endpoints \(0,0.375,0.5,0.5625,0.625,0.75,0.875,1\), upper bounds are respectively \(0.00695,0.00862,0.00766,0.00724,0.00773,0.00486,0.00168\). Each uses \(1-H_0(1.04t_{\rm left}-0.04)\) and the values of \(E,m\) at the right endpoint. Thus \(d_*=0.00862<2(R-\rho)\).

To check projection transversality, extend \(b(s,u)=\chi V(P)\) constantly along the \(z\)-lines and let \(h\) be its Euclidean gradient in the coordinate tube. Its components in the orthonormal true frame satisfy \(h_N=0,\ h_B=b_u,\ h_T=(b_s-zb_u)/(1-\kappa z)\). Hence with \(c_0=\sup\chi,\ c_1=\sup|\partial_u\chi|\) on a subinterval,
\[
 |h_B|\le c_0 e+c_1 E,\quad |b_s|\le1.007c_0e,\quad
 |h_T|\le (1.007c_0 e+0.045|h_B|)/0.82 .
\]
Here \(P_s=T-uN,\ P_u=B\) are perpendicular to \(n(s,u)\), and \(1-|\kappa|Z\ge0.82\). Use the right-endpoint values for \(e,E\). On the intervals \([0,.25],[.25,.5],[.5,.625],[.625,.75],[.75,1]\) one may use \(c_0\le(1,.904,.540,.305,.136)\), \(c_1\le(22,22,22,18,12)\). This gives \(|h|<(.180,.293,.262,.222,.194)\), while \(m>(.389,.341,.318,.294,.246)\), respectively. The oriented sheet normal is \(\nu_M=(a-h)/|a-h|\), \(a=\nabla V(X)\), as both \(h_N=0\) and \(a_N>0\). When \(|a|\ge m>|h|\), the tangent-cone bound \(a\cdot(a-h)/|a-h|\ge\sqrt{m^2-|h|^2}\) follows by resolving \(a\) along the ray through \(a-h\). The displayed rows give \(a\cdot\nu_M>0.14>2d_*\) everywhere. The global nearest projection and the exclusion of every mixed short doubly normal chord now hold for this specific true wider profile. No sampled curvature value was needed for this part.

## The two returned width \(0.06\) profiles and future free changes

For \(w=0.06,\ Z=0.02\), the sharper returned inner data give \(E<0.00351,\ m>0.397\) after the transverse transfer. Since \(0\le\chi\le1\), the two graphs in [run 46996961065](https://github.com/Rogerhu12/math-research-public/actions/runs/46996961065) have displacement from \(Y_0\) less than \(0.00351/0.397<0.00885<2(R-\rho)\). The quintic report already gives a directed lower bound \(131976170035/549755813888>0.24\) for \(a\cdot\nu_M\). For the other cutoff \(c(t)=[1+\exp(1/(1-t)-1/t)]^{-1}\), put \(p=t(1-t)\). Its absolute derivative equals \((1-2p)/(4p^2\cosh^2((2t-1)/(2p)))\). Using \(\cosh^2(x)\ge1+x^2\) gives \(|c'|\le1/(1-2p)\le2\), including endpoint limits. Now \(e<0.148,\ |P_s|<1.002\), \(|b_u|<0.148+2(0.00351)/0.045<0.305\) and \(|h_T|<(1.002(0.148)+0.02(0.305))/0.92<0.169\). Thus \(|h|<0.350\), and \(a\cdot\nu_M>\sqrt{0.397^2-0.350^2}>2(0.00885)\). Both original \(0.06\) profiles have no mixed short doubly normal chord. Their large sampled principal curvatures remain a separate issue.

For a new free deformation \(Y_{v,\psi}=Y+vN+\psi B\), the original displacement and alignment cannot simply be reused. At the same old label a valid displacement upper is \(\sqrt{(\chi E/m+|v|)^2+\psi^2}\) using \(B\perp N\). One must independently recompute the oriented new normal, or bound its angle with the old one, including every first derivative of \(v,\psi\), before invoking the projection argument. This criterion controls short doubly normal chords with an unchanged endpoint. A replacement whose remaining curvature or adjusted-to-adjusted chord test fails does not acquire the requested thickness from the mixed argument.

# Signed opposite characteristic blocks in the physical weak form

At the [R596 matched field](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md), let \(g_\pm(\tau,X)=3\theta_{N,\pm}\) be the two bare physical characteristic lifts, \(X=3\theta\), of period \(2\pi\). Integrals below use \(dX/(2\pi)\). For the complex trial/test pair \(e^{ijg_+}/(3j),e^{ikg_-}/(3k)\), the complete central variational entry has the following certified complex centers. A disk of radius .00042125 includes every displayed entry. The sign of the index is included in the height normalization.

| \(j,k\) | real center | imaginary center |
|---|---:|---:|
| 47,47 | .0005571887 | .0001580693 |
| 47,48 | .0007103286 | .0004232948 |
| 139,139 | .0000852573 | .0002689196 |
| 355,355 | .0000403088 | .0000397576 |
| 355,354 | .0000020898 | −.0000201611 |
| 3359,3359 | .0000006365 | .0000018545 |
| 47,−47 | 0 | 0 |
| 355,−355 | .0000000004 | 0 |

In particular the first two absolute values exceed .0001579 and .0004056. The potential includes the complete unprojected Gauss residual. The two true polar operators, radial functions outside these trials and the \( \eta,\kappa,\xi\) rows still enter the full matching system.

## An operator on the entire angular space

Write \(z=\sqrt{-k_{\rm metric}}, H=z/(wW), A=-C/W^{3/2}, B=M/W^{3/2}\). The two material speeds in the stored chart order are \(c_\pm=(B\mp H)/A\); \(g_{\pm,\tau}=-3c_\pm g_{\pm,X}\). The tensor of the intrinsic linearization on the negative band is
\[
 \begin{pmatrix}A&B\\B&(B^2-H^2)/A\end{pmatrix}.
\]
Its contact with both characteristic gradients gives \(-18H^2g_{+,X}g_{-,X}/A\). Their material Jacobian is \(\mathcal J=6H g_{+,X}g_{-,X}/A\). The exact opposite characteristic form on arbitrary periodic profiles \(u(g_+)/3,v(g_-)/3\) therefore equals
\[
 -\frac13\int H\,d(u\circ g_+)\wedge d(\bar v\circ g_-)/(2\pi)
 -\frac19\int V (u\circ g_+)(\bar v\circ g_-)\,d\tau\,dX/(2\pi),
 \qquad V=(2k_{\rm metric}+3w^2F/W)/W^{3/2}.
\]
The sign uses the \(d\tau\wedge dX\) orientation. The two parts and the cap graphs act on different data; no end value of an interior Green kernel enters this formula.

Partition the stored [degree-256 chart](2026-12-08-e68bc6c3-R596-two-physical-characteristic-charts.md) into 8767 time slabs and 1024 angle intervals. On each rectangle use the diagonal from lower left to upper right. Interpolate the four corner values of each lift affinely on the triangles, and do so for the two signed material coefficient centers \(H_h,V_h\) given in the code. The formula with these coefficients and affine lifts defines a single explicit bilinear form on **all** angular functions. Its errors on arbitrary trial/test angles satisfy
\[
\begin{split}
 |\Delta a_{\rm pr}(u,v)|&<.005507\,\|u'\|_2\|v'\|_2,\\
 |\Delta a_{\rm pot}(u,v)|&< .0000311\|u\|_2\|v\|_2\\
 &\quad +.0000596(\|u'\|_2\|v\|_2+\|u\|_2\|v'\|_2).
\end{split}
\]
These are dimension-independent prices before floating evaluation of a chosen matrix. They apply to every pair of angular subspaces. The full wave correction outside the two characteristic profiles is an additional operator.

Here are the error estimates. A triangle's interpolation error for any smooth field \(f\) is at most
\[
 (h^2\|f_{\tau\tau}\|+\delta^2\|f_{XX}\|)/8+h\delta\|f_{\tau X}\|/4
\]
by first using the bilinear interpolant and then its mixed corner difference. For either trial lift add its certified full physical value error. For \(H\) add the complete time, Fourier, metric, actual scalar and transform errors. The exact flux transport identity gives \(g_{\sigma,X}=Q_\tau e^{I_\sigma}/Q_N\), where \(Q_\tau\) here denotes the value of the density at the initial latitude. Hence
\[
 (H/A)\sqrt{g_{+,X}g_{-,X}}\le z\,(1.0062)/.739814705 .
\]
Changing variables separately in the two factors and applying Cauchy–Schwarz controls the complete error for \(H-H_h\) with this same per-latitude coefficient. This first contribution to the normalized form costs .000057429383.

To replace the lifts, integrate the difference of two exterior products by parts on each triangle. Its interior terms contain either \((u(g)-u(g_h))\,dH_h\wedge d(\bar v(g))\) or the transposed difference with \(g_h\). On common edges retain the jumps of \(H_h\); angular and diagonal internal traces agree. At the first and last clock of each verification span charge even the full one-sided coefficient. This includes both physical ends. For a single normalized character \(e^{ijg}/j\) its value change is bounded by the angle change. Each true or affine angular lift has total variation \(2\pi\) at any fixed clock. For the real speed use
\[
 |g_\tau|\le 3(1.0062)(1.726\cdot1.142/\sqrt{.627}+z)/.739814705 .
\]
The resulting Stokes error, including all jumps, costs .000363244488 per entry. The potential coefficient and lift costs are at most .000003355414 and .000006430189 before applying \(1/|jk|\) and \((|j|+|k|)/|jk|\), respectively.

For the general operator all true and triangle angular derivatives lie in \([m,M]=[.108,23]\). Indeed \(e^I\in(e^{-.256},1.0062)\), \(w\in(1/1.112,1.726), -C\in(.385,7.526), W\in(.627,4.426)\), \(Q_N\in(.739814705,1.117978)\). At adjacent stored vertices their secant differs from the true secant by less than \(2(1.97\,10^{-6})/\delta\) plus transform roundoff. An affine horizontal derivative is one of those secants. By interpolation between two monotone lifts,
\[
 \|u\circ g-u\circ g_h\|_2\le \|g-g_h\|_\infty\,m^{-1/2}\|u'\|_2.
\]
The second Stokes factor costs \(\sqrt M\|v'\|_2\) with \(g_X\), or \(m^{-1/2}\|g_\tau\|_\infty\|v'\|_2\) with \(g_\tau\). Thus multiplying the characteristic Stokes price by at most \(15>\max\{\sqrt{M/m},1/m\}\) proves the principal operator estimate. For the potential multiply the two respective entry coefficients by \(1/m\). Density extends the estimates from smooth profiles to \(H^1\).

## Signed numerical centers

On the reference triangle the average of \(e^{i(a+us+vt)}\) is
\[
 e^{ia}\,2\{e^{iv}f(u-v)-f(u)\}/(iv),\qquad
 f(x)=\int_0^1 e^{ixt}\,dt .
\]
The \(s,t\) moments follow by differentiation; integrate all three barycentric weights. The formula uses the larger increment in the denominator. For \(\max(|u|,|v|)<.25\) the implementation uses the degree-12 simplex Taylor series; the absolute tail is below \(e^{.25}(.25)^{13}/13!\). The two unit-interval moments at arguments smaller than .0625 use ten Taylor powers. Elsewhere their divisors exceed .0625, and the triangle divisor exceeds .25. All input angles are checked below \(2\,10^5\) and increments below 512. Trigonometric evaluation uses explicit quadrant reduction, degree 20/21 polynomials on \([-.786,.786]\), and the verified simplex identity. Reduction error on the constant angle is below \(8\,10^{-11}\); on the unit-integral arguments it is below \(5\,10^{-13}\). With the two lower divisors, binary64 arithmetic and the true phase input error these cost less than \(2\,10^{-7}\) times the largest vertex weight per triangle. The checker sums this bound against absolute areas. Total directed roundoff for these entries is below .000000288987 for the principal part and .000000175204/\(|jk|\) for the potential. The underlying field and lift vertex transforms are independently compared with the bounded radix-two evaluations with Q160 twiddles. The complete clock gaps at the physical ends are below \(4\,10^{-12}\) each and are covered by the additive per-span allowances.

[Signed triangle construction](r508_physical_material_integral/matched_opposite_principal.py) · [bounded exponential moments](r508_physical_material_integral/matched_opposite_triangle.py) · [complete signed geometric and coefficient error](r508_physical_material_integral/matched_opposite_enclosure.py) · [all eight successful spans and short ledgers, run 48028007965](https://github.com/Rogerhu12/math-research-public/actions/runs/48028007965).

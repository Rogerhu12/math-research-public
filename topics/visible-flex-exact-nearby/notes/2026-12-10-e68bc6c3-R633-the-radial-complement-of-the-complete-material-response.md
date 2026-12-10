# The actual radial complement of the complete material response

Use the prescribed R607 lock, the original R628 right-hand side, both closed material fields, both physical parameters, both constraint rows and the original phase equation. The new observations are on the seven physical elements \(0,141,1216,3035,3080,3159,4118\). The test on element 2032 is published separately. The source on these seven elements is the same one. Its high part \(H=y_F H_F^\#+y_R H_R^\#\), low part \(L=L_{628}+\Delta L\), and the two calibrated physical coordinate changes have the original signs. Each normal ray is priced in its own weight, followed by the triangle inequality in the common space of observations.

**What the new measurements determine.** Run 48470479357, pair 148894308417, artifact 16365418586 has all twelve real signed material faces and their seven pairs. Its ZIP SHA256 is 367893a2e213c13af52e1563247250f752f951bc44dc496cb138e5f18f079ae5. Each pair includes the seven original polynomial height observations and six new moments of the real derivative on the same element. The first moment is the difference of the two actual endpoint heights. The other five are the integrated Legendre bubble coefficients, with their original factors of two. Both fitted supplements vanish at the ends and have derivatives orthogonal to every polynomial of degree at most five. Their true heights at interior points use the separately measured radial derivative, angular derivative and value energies of the same two fitted trials. Their six moments vanish identically. The two unnormalized ray columns are \((33/64,1)\) and \((1,-5/8)\). The change of coordinates uses their actual determinant \(-677/512\). The two-end supplements on those columns use scales \((1,1)\), \((1,3/4)\) from the five-border reduction. Every other displayed element has zero fitted supplement.

With the full-source bound from the shared element applied to these thirteen measurements, the three Hessian slots on element 3080 are below .000665539, .000040565 and .000275969, respectively. All its other slots are below .000000555. On 3035 and 1216 only the \(ss\) slot of this calculation misses .001. The calculation on 3159 gives \(ss<.011106\). The original positive-end material coefficient ranges and the global derivative-complement estimate give substantially larger upper bounds on 0, 141 and 4118. The values refer to separate complete material responses summed in the physical field. They impose no lower bound on the true Hessians.

## Radial projection before taking a supremum

Write \(t=(\tau-a)/h\) on a physical element of width \(h\). Let \(P_5\) be orthogonal projection in \(L^2[0,1]\) onto radial polynomials of degree at most five. For the full physical angular polynomial \(u(t)\) define \(R_6u(0)=u(0)\) and \((R_6u)'=P_5u'\). Thus \(R_6u(1)=u(1)\). With \(P_j\) the Legendre polynomials and \(I_j(t)=\int_0^tP_j(2v-1)\,dv\) set
\[
 m(t,s)=\min(t,s)-\sum_{j=0}^{5}(2j+1)I_j(t)I_j(s).
\]
Integrating the derivative remainder first in \(t\) and then by parts in \(s\) gives
\[
 u(t)-R_6u(t)=-h^2\int_0^1 m(t,s)\,\partial_\tau^2u(a+hs)\,ds .
\]
The boundary term vanishes at both ends since \(m(t,0)=m(t,1)=0\). This formula applies to the solution of the actual projected differential equation with its bounded source. It claims no second derivative trace for an arbitrary energy-space test. The kernel is the Gram kernel of the two indicators after removing their degree-five projections. Hence \(|m(t,s)|\le\sqrt{m(t,t)m(s,s)}\).

The checker writes \(K(t,s)=\sum(2j+1)I_j(t)I_j(s)\). The polynomial \(f(t)=\int_0^1m(t,s)^2ds\) equals
\[
 t^2-\tfrac23t^3-2\!\left(\int_0^t sK(t,s)\,ds
          +t\int_t^1K(t,s)\,ds\right)+\int_0^1K(t,s)^2\,ds .
\]
On all 256 equal rational intervals the exact Bernstein upper coefficients of \(f\) are below .000058580333. Those of \(m(t,t)\) are below .027992699. Cauchy gives \(\int|m(t,s)|ds<.00766\) and the Gram inequality gives \(|m(t,s)|<.028\) everywhere.

Let \(X\) be a valid \(L^2_\theta\) ceiling for the regular part of the coordinate second derivative, after separating the direct original Gauss density. Use the same positive material matrix \(PAP\) and the same regular-part convention as on element 2032. If \(c_f\) bounds the projected radial acceleration per unit of \(|F_A|\), the preceding formula gives
\[
 \|D_\theta^d(u-R_6u)\|_2
 \le 1062^d\left(.00766 h^2 X+
 c_f\min(.00766 h^2\sup |F_A|,\ .028 h\int\sup_\theta |F_A|\,d\tau)\right).
\]
For a uniform angular norm the factor \(1062^d\) can be replaced by
\(C_d=(\sum_{0\le j\le354}(3j)^{2d}/m_j)^{1/2}\), \(m_0=1,m_j=1/2\) for \(j>0\). The zero-order power at \(j=0\) is one. The retained polynomial on each of its seven rows also has an independent physical uniform estimate. On the actual complex line of width \(b\) its angular \(L^2\) observation converts by \((\sum 1/(m_j\cosh(6jb)))^{1/2}\), by Cauchy and the cosine or sine norm on that line. Take the smallest of the four individually valid bounds before summing the absolute interpolation weights. The angular profile of a known P6 normal trial is evaluated from its actual cosine coefficients. For the original comparison \(a\) with only its \(H^1\) price available, add both its true point observation and \(\sqrt{.028h}\|\partial_\tau a\|_2\) to bound its retained polynomial. The true supplemental heights give a conservative extra price even when only their retained part is being bounded.

## Coefficients, both source identities, and the iteration

Enclose every time power and both angular signs of every native reference cubic intersecting the element. For the positive radial coefficient take the negative literal constant mean, subtract all other powers of the mean, both complete nonzero tails and the original first header and geometry errors. For each of the three upper bands sum the absolute mean, time remainder and all angular coefficients and add its own original error. Take the sharper valid bounds between this calculation and the physical R607 table. The third band here is the raw material coefficient before its separate compact \(\chi J F_A/C\) correction. The latter still acts with its full finite angular derivative. The complete \(2KJ\) and \(3JF_A/W\) terms, estimated angular spill of the original 709 coefficients, both active parameters and the fitted physical Cauchy data stay in the equations.

On each of the 64 time subintervals one may measure the three derivative orders of \(L_\tau\) with any of the 33 positive degree-five kernels of the published radial observation. Compare their true six-moment prices and the local integral of \(|s-t|\partial_\tau^2 L\); take the minimum for each physical slot. The new double-integral formula bounds the three angular orders of \(L\) itself. Insert these actual height and slope estimates into the same positive radial inversion and take the minimum with the previous valid upper bound for \(X\). The first bound comes from the previously measured complete eight-slot low profile using \(|L_{\tau\tau}|\le w^2|H_{ss}|+|u|w|L_\tau/w|\); removing the direct Gauss term there costs its full peak. Each subsequent bound is valid by induction. No convergence assertion or division by a presumed positive contraction gap enters the iteration.

There are two independent complete prices. In the direct price the original forcing includes \(w^2J F_A\) throughout. In the second price subtract the actual R628 low solution at the identical lock. The additive original Gauss force cancels. Every occurrence of \(F_A\) in the common linearized operator, its typed angular term and the true metric columns remains. The normal sources, difference of pulse coordinates, two physical controls and gauges of the low change are bounded by the same directional sum already established for the complete source. This follows by deleting the original positive summands in that triangle and using the bound on the pulse change. Add the original eight actual R628 observations element by element to this second price. Both prices add the literal closed high fields in the physical frame. A componentwise minimum is then a bound on one and the same response, including the original low solution, the two high directions and all the physical coordinate corrections. The seven elements used here are all outside the seventeen-element metric shell.

## Evaluation on the seven frozen cells

The two projected primitives applied to the eleven verified input archives give the following real physical upper bounds. They include the original response, the low correction and the literal high fields. The columns follow the physical frame and use the smaller of the two complete prices in the preceding section, separately for each slot.

| Cell | \( H_{ss} \) | \( H_{s\theta} \) | \( H_{\theta\theta} \) | All eight below .001 |
| --- | ---: | ---: | ---: | :---: |
| 0 | .004313605 | .003064777 | .003130436 | |
| 141 | .001285333 | .001548881 | .000630131 | |
| 1216 | .001300222 | .000219934 | .000278554 | |
| 3035 | .000188169 | .000040413 | .000281980 | yes |
| 3080 | .000148876 | .000038910 | .000275078 | yes |
| 3159 | .000436703 | .000193147 | .000215736 | yes |
| 4118 | .011816602 | .009718522 | .008850332 | |

The six ordinary derivative moments and seven retained heights therefore suffice for the original negative-body elements 3035 and 3080 and for element 3159 containing the northern turning point. On those three cells the maximum of the other five slots is below .000000533. The independent shared-node certificate on 2032 and the two regular disks retain their prior bounds. The full 4119-element real estimate and the original frequency matching still require further work.

The native output `primitive-recovery-on-seven-complete-source-elements.json` has SHA256 `6c0c48a2d1ae87feef578b4a25840e31e4369e540eec40c912b566f0105e1674`. It reads the two original face families and seven mean observations from run 48470479357 together with the ten original source archives. The proof, moment-data reader, primitive consumer and rational checker use the byte identities published alongside the workflow.


# Temporal reflection of the regular Jost wave on the actual R607 material slices

The true high-order evolution compressed throughout to \(|j|\ge80000\), in Wronskian-normalized Jost coefficients, has regular transfer norm at most \(\exp(.022044019)\). At 170000 the exponent is below .009167281. The comparison evolution keeps the complete same-temporal-sign Hamiltonian exactly. These estimates apply at the R607 lock with its R609 labels.

## Temporal and spatial signs

Use the [material-slice flux isomorphism and the true root charts](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md). On \(s=f(\tau,x)\), write \(\ell=\partial_\tau f|_x\), \(u_\sigma=x+3\sigma f\), \(.754<u_\sigma'<1.246\) and \(\Omega=\pi/S\in(4.57,4.59)\). The two Jost temporal signs \(\rho\) have opposite symplectic signs. The foot sign \(\sigma=\rho\,\mathrm{sgn}(j)\) depends also on the angular order. Compress to both angular signs and both temporal signs in \(|j|\ge L>0\). The regular generator is \(\mathfrak J E^*M_{\ell U_{\rm reg}}E\). In each temporal block \(\mathfrak J\) is a scalar of modulus one with zero real part, and the potential form is self-adjoint. Write \(D\) for the two diagonal generators and \(O\) for their off-diagonal coupling. The propagator of \(D\) is unitary even for time-dependent real \(U_{\rm reg}\). This argument retains arbitrary transitions of angular sign inside either temporal block.

The Euler weight for order \(j\) is \(\mathrm{Beta}(\kappa+\nu,1-\nu)\), \(\nu=1/6,\ \kappa=3|j|/\Omega\). Put \(w=e^{-2i\Omega f}\), \(k=\inf_x\sin(\Omega f)\) and \(F(v)=((1-w)/(1-vw))^\nu\), with the conjugate choice on the other branch. We have \(F(1)=1,\ F_s(1)=0,\ |1-vw|\ge k,\ |F|\le2^\nu\). For the last inequality use \(|1-w|\le2|1-vw|\). The beta cumulative distribution \(B_\kappa(v)\) decreases with \(\kappa\) by the monotone density ratio; \(\int_0^1 B_\kappa=(1-\nu)/(1+\kappa)\). Integration by parts gives \(a_j-1=-\int B_\kappa F_v\,dv\). At each \(v\) the diagonal multiplier \(B_\kappa(v)\) on the input Fourier coefficients has norm at most \(B_{3L/\Omega}(v)\). Thus this is an operator estimate on an angular group even when \(f\) varies along the slice. From \(|F_v|\le\nu2^\nu/k\) and the [turning-core formula for \(F_s=cF\)](2026-12-09-e68bc6c3-R617-the-turning-cores-and-the-two-state-wave-primitive.md), we have \(|(F_s)_v|\le\nu(2+\nu)2^\nu\Omega/k^2\). Multiplication and the change \(x\mapsto u_\sigma\) therefore bound the height evaluation and its amplitude-only \(s\)-derivative by
\[
 L_0=\min\{3.025,1.153(1+.157/[(1+3L/\Omega)k])\},\qquad
 L_1=\frac{\Omega}{k}\min\{1.86,1.153(.339)/[(1+3L/\Omega)k]\}.
\]
The factor \(1.153>1/\sqrt{.754}\) enters each operator once. The two angular groups in one temporal sign cost \(\sqrt2\). The actual Wronskians satisfy \(W_j\ge w_L=6L\). Put \(c=2L_0^2/w_L\). The true \(D\) and \(O\) each have norm bounded by \(c\,\|\ell U_{\rm reg}\|_\infty\).

## Integration in material time

Let \(p(\tau,y)\) be real, piecewise constant on material time cells, continuous piecewise affine in the original Möbius angle \(y\), and zero near both roots. All twelve comparison fields in the receipt have these properties. The off-temporal matrix element with incoming \(n\) and test \(m\) has carrier \(\exp(i(n-m)x\ \pm i3(|n|+|m|)f)\). Form \(S\) from the two true height evaluations with the real multiplier \(p\), by dividing each matrix element by its signed \(i3(|n|+|m|)\). Retain both Wronskians and \(\mathfrak J\). The positive matrix of reciprocal sums is a Schur multiplier of norm at most \(1/w_L\): integrate the two diagonal contractions \(e^{-3|j|t}\) on \(0<t<\infty\). At fixed \(x\), differentiating the carrier gives exactly the off-temporal insertion for \(\ell p\). The other differentiated terms include both amplitude derivatives, the material-angle drift in \(p\), and all jumps in \(p\). In particular, if \(A=\|\ell U_{\rm reg}\|_\infty,\ E=\|\ell(U_{\rm reg}-p)\|_\infty,\ V=\|p\|_\infty,\ H=\|\ell p\|_\infty\), then
\[
 \|S\|\le cV/w_L,\qquad
 \int\|O-S'\|\le\int cE+
 w_L^{-1}\int c\|\dot p\|_\infty+
 4w_L^{-2}\int L_0L_1 H .
\]
In the variation term the coordinate velocity bound is \(3|d|\,|dy/dX|\); adjoining rows contribute the supremum of their actual jump, including at both ends. A convex time mollification of the comparison on the interior, followed by a limit, proves the same bound with atoms and the larger adjacent value of \(c\). Equivalently use the exact jumps of \(I+S\). The original coefficient \(U_{\rm reg}\) is never differentiated.

Where \(h=\sup cV/w_L<1\), conjugate by \(I+S\). The error added to \(D\) is \((I+S)^{-1}([D,S]+OS+O-S')\). The norm of the two products is bounded by \(3c^2AV/w_L\). A uniform exponent is consequently the smaller of \(\int cA\) and
\[
 \frac{\displaystyle\int\|O-S'\|+3w_L^{-1}\int c^2AV}{1-h}.
\]
The comparison has identity values at both endpoints. In the unitary interaction coordinates the distance of the regular transfer from the reference is at most the exponential of this exponent minus one. The separately bounded pure shear adds its generator cost, multiplied by at most \((1+h)/(1-h)\) when using the normal form. Conservative direct and normal-form prices including this charge are saved for each band and each candidate in the receipt.

## Measured intervals

The input has all 18545 closed physical cells and 256 angular sectors per cell. Signed densities are intersected with the correlated material bounds wherever original closed rows cover a whole new row. A signed quotient uses the positive upper and lower lapse; the residual is priced both before and after the division. The global mass alternative uses \(\int A<2761.377+49.906141+.000012005\) by the [true real mass](2026-12-08-e68bc6c3-R617-real-potential-mass.md). A local multiplier \(c\) is bounded by a constant times this mass plus the directly integrated nonnegative excess. The material action, independently of the foot slab bounds, supplies a lower bound on \(k\) at both endpoints of every interior cell.

| First retained absolute order | Regular exponent | First retained absolute order | Regular exponent |
|---:|---:|---:|---:|
| 355 | 44.800660 | 16384 | .214001459 |
| 1024 | 15.316370 | 32768 | .072065859 |
| 4096 | 3.383250 | 65536 | .028248950 |
| 8192 | .768245265 | 80000 | .022044019 |
| | | 170000 | .009167281 |

The worst recorded interval-width contribution, 757.858 before frequency pricing, is on \([6.230162498232926,6.23017]\), angular sector 118, where the independent signed-density enclosure is approximately \([-1.21\,10^8,8.20\,10^7]\). The first accounting covers this short cell also by the analytic north .0008 core. This explains part of the large interval width. It is a measurement of the enclosure and does not bound the actual potential from below.

For changing an entire same-foot first insertion to plane amplitudes, the absolute pre-endpoint fee \(\int\sup|\ell U_{\rm reg}/u'|(2\delta+\delta^2)\) uses \(\delta=\min(1.487,.157/[(1+3L/\Omega)k])\). At 80000 its full bound is 1239.371, with 23.826 on the south core and 75.771 on the north core; at 170000 it is 601.986 with core charges 16.605 and 59.401. These are upper bounds on a different operation from retaining the actual same-temporal unitary. The stated absolute estimate does not certify a global plane replacement within the available terminal allowance.

The exponents concern the evolution with a generator compressed at each material time. In a full shooting problem the cross terms with \(|j|<L\) enter as historical source and feedback. The two slow/fast conversions cost at most \(3^{1/4}\) each. The external matching weights, original polar rows, both low material traces, phase and gauges still belong to their respective terminal blocks. No global matching gap follows from the compressed estimate.

[Directed source](r508_physical_material_integral/r617_material_temporal_normal_form.py) · [Run 48217812539, job 148010049969](https://github.com/Rogerhu12/math-research-public/actions/runs/48217812539/job/148010049969). Artifact 16242968746, ZIP SHA-256 6f844d459758d55b8e2dffd1489394de5f97cdb8ce78fc71f652db343f8b3688, report SHA-256 f6139a6d59ce533d948e5f432c8dac3986ca5ad656e5ce29c6be6f889ca09fc3.

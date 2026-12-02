# Exact straight-port transfer and a physical first/cubic correction at the returned boundary candidate

Use the [three conical ports](R938-polynomial-first-and-cubic-traces-on-canonical-conical-lengths.md) on the actual long-cone reference. The independent [first calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156358/job/143760223979) retained one candidate in the near neighborhood of the original ports. Its increments were \((0,3.9628350712\,10^{-9},-4.0817458788\,10^{-6})\). The initial third *absolute* length was \(0.17010817116932023\), so the candidate's three lengths were admissible. In the subsequent unconstrained correction the exact-value callback reported a negative physical port. The archived degree-ten tensor's fixed-discretization holdout for \(N_3\) was \(1.72\,10^{-12}\), while testing a finer discretization of the same material gave \(5.92\,10^{-5}\) in the stated scaled norm. At zero increments the independent core and disk cubic terms were approximately \(+59172.679086\) and \(-59172.678609\). These observations motivate recalibrating one physical branch; none gives a directed error bound on the traces.

## Two physical coordinates on the first-mode zero set

Take the actual lengths \((x,y,z)\), all nonnegative. For a uniform mode \(k\) use the canonical pair \(\alpha'=k\beta,\ \beta'=kq\alpha\). On a straight port \(q=0\) its exact matrix is
\[
 T_k(L)=I+kL e_1e_2^T .
\]
Each curved interval has a fundamental matrix independent of all port lengths. Multiply those fixed true matrices and the first two port shears up to the entrance of port 3 to get \(v(x,y)\) from the actual waist column \(e_1\). Let \(M_+\) be the fixed product after port 3. For \(k=2\) set
\[
 A=2(1,1)M_+v,\qquad B=4(1,1)M_+e_1\,e_2^Tv .
\]
The physical first trace is \(A+Bz\). Wherever \(B\ne0\), its exact zero is \(z=-A/B\); its derivative is \(z_j=-(A_j+B_jz)/B\). The functions \(A,B\) are multi-affine in the actual lengths \(x,y\). This uses genuine fixed-curve transfer and one affine solve, including at \(x=0\) or \(y=0\). Physical evaluation requires \(x,y,z\ge0\) and the original admissible upper limits. The formula at \(B=0\) determines a different local chart or a degeneracy, not an empty physical locus.

## Exact transfer of the entire cleared cubic state on a straight port

Use the cleared variables and the same normalization as the [original physical source](../scripts/r938_algebraic_canonical_cones_on_an_actual_cubic_material.py). The two physical first columns are \((Y,V),(a,b)\), the homogeneous fourth harmonic is \((h,g)\), its denominator-cleared particular is \((P,G)\), and the two Wronskian integrals are \(i_p,i_h\). Freeze \(d=Y_e^2-V_e^2>0\) for a given whole material. The final passive coordinate satisfies \(Z'=Y^{-2}\). At local distance \(t\) in a straight interval \(S=d+V^2\) is constant. The exact solution has
\[
 \begin{split}
 V&=V_0,\ b=b_0,\ g=g_0,\qquad
 Y=Y_0+Vt,\quad a=a_0+2bt,\quad h=h_0+4gt,\\
 G&=G_0+2S b^2t,\\
 P&=P_0+(4G_0+Y_0Vb^2/2)t+(4S+V^2/4)b^2t^2 .
 \end{split}
\]
Put \(W=4Sa-2bYV,\ E=bG-Sab^2/4\). Both are affine, with coefficients \((W_0,W_1),(E_0,E_1)\). The remaining increments at length \(L\) are
\[
 \Delta i_p=W_0E_0L+(W_0E_1+W_1E_0)L^2/2+W_1E_1L^3/3,\quad
 \Delta i_h=bg(W_0L+W_1L^2/2),\quad
 \Delta Z=L/[Y_0(Y_0+VL)].
\]
These follow by substituting \(q=0\) into the cleared differential rows. In particular the cleared second forcing in \(P'\) has sign \(+YVb^2/2\), and \(E'=3Sb^3/2\). The formulas include \(L=0\) and use no division by a port length. The last identity assumes the positive physical meridian radius throughout the interval.

The identically same cubic elimination uses \(H_4=4(h_e+g_e), F_4=4(P_e+G_e), c_{24}=-F_4/(dH_4)\). Put \(N_3=i_pH_4-F_4i_h+I_{\mathrm{disk,cleared}}\) with the original regular disk polynomial. Then \(I_3=N_3/(d^2H_4)\). A correction can propagate this physical numerator and its two material derivatives at the first-mode-eliminated \(z(x,y)\). All cone intervals use the exact formulas above. Curved intervals retain their original physical angle and canonical speed; tightening their integration measures the error which the old interpolation holdout could not detect.

## One constrained correction

At the corner \(x=y=0\) suppose \(z(0,0)\) lies strictly between its physical bounds. Use the cleared scalar \(F=N_3\) throughout the correction. For \(F(0,0)\ne0\), the derivative of \(|F|\) in a feasible direction \(u\ge0\) is \(\operatorname{sign}(F)\nabla F\cdot u\). A strictly negative component gives a feasible descent axis. If both components are nonnegative, no first-order feasible descent exists at that point. Only if both components stay strictly on the same side in a whole neighborhood with a nonzero residual can monotonicity exclude a zero there. First-order data alone do not suffice for that exclusion.

A single-axis correction can follow the better of the two feasible local derivatives, check its scalar signs inside a small physical interval and use a bracketed solve. On either chosen axis \(A,B\) are affine in its parameter. After eliminating \(z\), each of \(B H_4\) and \(B(Y_e\pm V_e)\) has degree at most two, since each homogeneous transfer entry before elimination is affine in both active port lengths separately. A common nonzero sign of each polynomial’s Bernstein coefficients, with the signs of \(Y_e\pm V_e\) positive on entry, is sufficient to preserve the pole and fourth-mode chart throughout the bracket. The first denominator has to keep its own sign. The quotient \(z=-A/B\) is monotone or constant on this interval, so its two endpoint bounds suffice. These tests performed in floating point are diagnostics. The independent re-evaluation must retain the same waist elimination, the physical sphere and the first trace. Every endpoint rejected by the geometric chart is distinguished from a missing sign crossing. Saving the original tensor and reading its root proposal avoids a new tensor grid or slice search. Recovery of a root within the original near-corner neighborhood is a test of the physical correction. It yields no new fifth-order result. The previously measured zero-port fifth value was \(1.7894497696154697\,10^{11}\).

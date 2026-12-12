# R2489. Branchwise material gates remove transverse phase-shift leakage at a physical wave interface

Let $u_i$ and $w_i$, $i=1,2$, be the labels of two fitted saddle charts on an overlap after pairing their two characteristic families. A scalar reparametrization of either $w_i$ may already have been performed on a common transverse curve. For each family select a smooth gate $\chi_i=\chi_i(u_i)$, $0\le\chi_i\le1$, and use a single pair of physical fast labels
$$
 L_i=(1-\chi_i)u_i+\chi_i w_i,\qquad
 dL_i=k_i\,du_i+\chi_i(dw_i-du_i),\qquad
 k_i=1+\chi_i'(w_i-u_i).
$$
The value mismatch times the gate derivative lies completely in the original covector line. In particular if $w_i=f_i(u_i)$ exactly, then $L_i$ has the same characteristic kernel, provided its scalar derivative does not vanish. The two gates can differ. The four regions in which each of the two families uses one chart or the other still share a single smooth pair $L_1,L_2$. This applies where the selected label domains contain the two transition strips.

There is a quantitative version in any material metric. Use orthonormal frames for this estimate. Write $J_0$ for the matrix with rows $du_i$, $s=\sigma_{\min}(J_0)>0$, and assume $0<k_*\le k_i\le k^*$. Let $\varepsilon=\|\operatorname{row}_i[\chi_i(dw_i-du_i)]\|_{\rm op}<k_*s$. If $J$ has rows $dL_i$, the inverse coordinate tangents $T_i$ are the columns of $J^{-1}$. For $T_i^0$ the columns of $J_0^{-1}$,
$$
 \|T_i-T_i^0/k_i\|\le\frac{\varepsilon}{(k_*s)(k_*s-\varepsilon)}.
$$
This follows by applying the matrix inverse identity to $J=\operatorname{diag}(k_i)J_0+E$. If $\|II\|\le\kappa$ and the original coordinate tangents are asymptotic, the residual diagonal entries satisfy
$$
 |II(T_i,T_i)|\le
 \frac{\kappa\,\varepsilon(2k_*s-\varepsilon)}
 {(k_*s)^2(k_*s-\varepsilon)^2}.
$$
For approximate original tangents, add $|II(T_i^0,T_i^0)|/k_i^2$ to the right. Bounds on $w_i-u_i$ enter the positive coordinate scale $k_i$, while the transverse defect depends on the covector mismatch. With a gate depending on an unrelated spatial coordinate, $(w_i-u_i)d\chi_i$ can also enter the transverse defect.

The leading finite-wave penalty can be evaluated directly on the current physical surface. For the R2238 fast normal profile $W$, off-diagonal $b=II(T_1,T_2)$, and actual $B_{ii}=II(T_i,T_i)$, subtracting the asymptotic-cell leading formula adds precisely
$$
 -2h^2 W\,[B_{11}\,dL_1^2+B_{22}\,dL_2^2].
$$
Indeed the fresh normal/tangential Gram coefficient is $d_yW\otimes d_yW+2\operatorname{sym}d_yZ-2WII$. The physical-cell identity uses only the matrix with mixed entry $b$. The remaining diagonal gives the display after pullback. For complex amplitudes $A,B$ of R2481 one can use
$$
 |W|\le\sqrt2(|A|+|B|)
 +[2(|A|+|B|)^2+|A|^2+|B|^2]/(4|b|).
$$
Slow derivatives and the higher finite-$h$ terms continue to enter the actual first and second jets. The same labels can be used to recompute all amplitudes, normals and dual tangents before evaluating the physical overlap.

# R2622. The complete linear residual on 129 shared initial directions at all thirteen higher positions

**Full spatial residual.** For the 13 higher-grid B positions of R2530, compute the complete linear cost of each position on the same 129 physical initial directions. At $t=.972$ the square root of the cost decreases from .857074 at zero to .302570 with the numerical penalized minimizer chosen for this clock alone. At $t=1$ the corresponding values are .678948 and .314863. Here one unit is $10^{-11}$ and the cost includes the R2590 penalty on the moving displacement. The independent minimizers give different initial spheres. Only a single common vector across the clock rows can lead to a new fixed input.

**Matrices.** Use R2602 length .025 and the 104 whitened rows from the thirteen higher clocks together with the first whitened row from each of the other 25 clocks. The combined basis has dimension 129. Let $F$ map its coordinates to the initial position coefficients (transpose of the stored array). At each clock let $B=J_0 F$, $A=[r,-B]$. Compute the constrained negative inverse response $Y$ to every column of $A$ using the same normal factor with $\Lambda$ as in R2590, subtracting the multiple of the response to the waist row. Store
$$
 C=(A+JY)^T(A+JY)/n,\qquad H=C+Y^T\Lambda Y/n.
$$
These products use the explicit full residual and retain the components that the eight tests in R2602 miss. For $v=(1,x)$ the quadratic $v^THv$ is the minimized full linear objective for fixed $x$ in exact arithmetic. The restricted optimizer for the following table minimizes $v^THv+10^{-10}|x|^2$. Columns are time, square root of $H_{00}$, square roots of $v^THv$ and $v^TCv$, and initial coordinate norm. These are numerical values. In particular the fourth column uses the $H$ optimizer.

```text
0.015225383132953851 0.26876728723033244 0.036170488115437514 0.034639801424989146 768.6530637502565
0.31640625 0.23118405680361662 0.16395950010844176 0.16371824789318776 89.28606613685231
0.51953125 0.23107282788705089 0.20422276675219628 0.20415969263180977 81.99740447644007
0.622 0.33609525360826925 0.2855039972802574 0.285411009205504 88.37062844847136
0.972 0.8570735314506543 0.30256964646995127 0.3024561115106609 79.89023289443372
0.697 0.37819868469206247 0.32508033766858757 0.3249528316981336 82.40735610891545
0.703125 0.41252190539222666 0.3264311874464463 0.32631425901035144 85.29122493836094
0.776 0.3769425141743212 0.2761409615671872 0.2760311743473055 100.53041293096157
0.856 0.3088006989292064 0.2790110161064206 0.27889831201071563 89.28726463410186
0.735 0.33824985170701694 0.2855809531835705 0.28544102675838684 83.28119671309466
0.916 0.47979803306729574 0.2884995657141568 0.28842746375573036 76.19102798610346
0.951 0.3142717209019013 0.2951926567874289 0.2950981743856488 75.86546973897866
1.0 0.6789470273441469 0.3148627113128477 0.3147645788989277 85.49275993740928
```

The relative discrepancy between two band solve implementations on the first right-hand side was below $8\cdot10^{-9}$. In exact arithmetic $H$ dominates the eight-test matrix and the constant and linear terms agree. Their observed constant-term differences reach about $7\cdot10^{-6}$ here. Thus differences at this scale should not be interpreted as strict lower certificates.

**An independent residual test for a common solution.** For $\mu>0$ consider
$$
 U=\inf_{x,y_i}\left\{\mu\|x\|^2+
 \max_i\frac{\|r_i-B_i x+J_i y_i\|^2+y_i^T\Lambda_i y_i}{n_i}\right\},
 \qquad b_i^Ty_i=0 .
$$
For any simplex weights $\pi_i$, tensors $p_i$ and scalars $s_i$ define $g=\sum_i\pi_i B_i^Tp_i/n_i$ and $a_i=J_i^Tp_i-b_i s_i$. Then
$$
 U\ge L=\sum_i\frac{\pi_i}{n_i}
 (2p_i^Tr_i-\|p_i\|^2-a_i^T\Lambda_i^{-1}a_i)
 -\mu^{-1}\|g\|^2.
$$
For any feasible trial the exact difference of its objective from $L$ equals the excess of its largest moving cost over the $\pi$ average, plus
$$
 \mu\|x-\mu^{-1}g\|^2+\sum_i\frac{\pi_i}{n_i}
 \left(\|r_i-B_ix+J_i y_i-p_i\|^2+
 \|\Lambda_i^{1/2}y_i+\Lambda_i^{-1/2}a_i\|^2\right).
$$
Expand both squares and use the waist constraints. In particular arbitrary approximate solves can be assessed without treating any numerical inverse or projected pressure as exact. The strongest choice of $s_i$ for given $p_i$ is $b_i^T\Lambda_i^{-1}J_i^Tp_i/(b_i^T\Lambda_i^{-1}b_i)$. If the initial displacement is allowed in a larger basis with positive penalty $\mu M$, use its actual $B_i$ and replace the last dual norm by $g^TM^{-1}g$. A single homogeneous waist constraint on the initial space is handled by the same projection as for $a_i$. Thus the missing initial directions can be priced without constructing all their moving inverse responses. The inequalities apply to a finite penalized linearization only.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/94d1dba9662bcf0020c24508bcc747a07172c2cd/.github/workflows/larger-6b811939-shared-material-representers-for-the-actual-clockwise-gram-equations.yml) · [Public run 48958454426](https://github.com/Rogerhu12/math-research-public/actions/runs/48958454426) for the common coordinates and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/ea6162ac2c8cb1923a287fd6223e878f0a4317b0/.github/workflows/larger-6b811939-all-unprojected-physical-prices-on-the-common-representers.yml) · [Public run 48959962530](https://github.com/Rogerhu12/math-research-public/actions/runs/48959962530) parts 0 to 2 for the physical forms. Lines give part, NPZ SHA256, artifact ID and ZIP SHA256, first for the basis and then for the three products.

```text
0 b37d63aa6b9dc9c21693cf8d2927da9211c0e951764eb5183eef6832ac55e5db 16610880094 21b7e876d90b99451773c3936a66c642ed6e79a6dc4fa232e49ec0e11e1f3844
0 4cf214f23eb2be374b17bab94b28e7185254fda16875e2e3c63d08cc4dcceefc 16611174304 c128f3c2796f588dff971d6e8ce4e4b35c860579f3bb6499e51eb923f6509ea7
1 de0fcb45fb954e058fef1e224ef9802f47336b8cb36a029f2d72e308bc3aa839 16611388997 455fead21cb3b2fa8e0489f5363cadb2c996c6eb01136ce377126fd7594d5781
2 63c670a7e2cc30d7e8717a58785c5b9bd20b8394b165b8aecd73615f3b1982c4 16611746698 93af4c3791835302f5a0f277468a72a02f8ae17d05f4362741e0104099619402
```

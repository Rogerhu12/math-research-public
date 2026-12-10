# Two true meridian trace cells and the physical amplitude and phase rows

At the R607 point fix the original type-fixed equation, continuous radial functions with 355 physical cosine modes, the complete Dirichlet extensions on both polar disks, the scaled metric and auxiliary parameters, and both gauges. Write $B_4$ for this bordered operator. In the five-border operator $B_5$ the added column, row and scalar are the original $g,\ell,d$. Use $T_S$ to read the southern turning height and the three parameters. The transpose of the northern read injects the northern turning-height covector and the three original constraint rows. Denote $C=T_SB_5^{-1}T_N^*$. The two root heights are measured in $e_0=1,\ e_j=\sqrt 2\cos(3j\theta)$. The real physical meridian includes the angular mean.

The compression of $C$ to outputs $16\eta,\xi$ and inputs unit amplitude $G_2$, unit phase is invertible. In their original units its determinant is below $-35.0564$, the Euclidean norm of its inverse is below $29.52187$, and its scaled metric response to unit phase belongs to $(.00047211,.00238819)$. We also give the costs of eliminating the continuous radial complement on both actual turning cells in the full 355-dimensional height loads. These calculations apply to the physical turn maps before either optical Schur recovery.

## The two actual columns

Let $Z$ be the two true parameter observations on the two unit-gauge inputs of $B_4^{-1}$, $p=B_4^{-1}g,\ q=\ell B_4^{-1}$, and $s=d-\ell B_4^{-1}g$. The signed bounds from R618 and R633 give $-.009818896<s<-.00547921447066$. In particular the sign of each expression below is fixed by the original physical phase convention. The previously measured four-observation matrix gives $z=Z_{12}\in(.3442154174030,.5385010)$, $|Z_{22}|<.001297349$. With both true polar maps, both gauge rows and the complete radial complement still in this $B_4^{-1}$, the indicated two-square block and its inverse are exactly
$$
 C_*=\begin{pmatrix}z+p_\eta q_2/s&-p_\eta/s\\-q_2/s&1/s\end{pmatrix},\qquad
 C_*^{-1}=\begin{pmatrix}1/z&p_\eta/z\\q_2/z&s+p_\eta q_2/z\end{pmatrix}.
 \tag{1}
$$
Thus the rank-one phase term cancels in the determinant except for the factor $1/s$.

For the original calibrated trials use $p_{\rm cal}=p_0+c_Sp_S+c_Np_N,\ q_{\rm cal}=q_0+\lambda q_\eta$. The same reference eight-column array contains the two signed $16\eta$ coordinates $-11.367162482353143,64.28202582983815$ of $p_S,p_N$, and the $G_2$ coordinate $+.4265249891776515$ of the transpose $q_\eta$. Its first two columns are normal and its third transposed. The two-sided reference gives $(p_0)_\eta=8.860492687696134\,10^{-6}$ and $(q_0)_2=-.014669611352384874$. Bounds for the calibration coefficients are $3.358096\,10^{-11},1.002192\,10^{-11},.029194208$. The reference numbers are dyadic trial coordinates. Their remaining true errors are charged next.

Use the single physical negative-ray weight of R628, direction 9 and $\mu=4.79154174\,10^{-10}$. The calibrated scalar residual prices are $\sigma_g<2.983159\,10^{-6}$ and $\sigma_\ell<146.999206$. The $16\eta$ output on scalar data has gain $2.002378/\sqrt2$, and the gauge remainder of the normal trial is below $3.074358\,10^{-18}$ with gain .538602. On the unit-amplitude input, the pure adjoint scalar residue has gain $\sqrt{2\max_\epsilon U_{\epsilon,77}}$, by the two-face comparison with both original witness endpoints. At each corner $U_{77}<.002353580751$ in the original zero-based ten-coordinate form. The remaining auxiliary-coordinate deficit is bounded by $1.012397\,10^{-7}|Z_{22}|$. The scaled metric deficit was removed by the same calibration. This gives
$$
 4.63562\,10^{-6}<p_\eta<1.308536\,10^{-5},
 \qquad |q_2|<10.112555 .
$$
Applying the Frobenius upper bound to (1) gives the stated inverse norm. The remainders have different orientations and the actual $s$ appears in the lower right of the inverse. All other 356 rows and columns of the full turn port remain coupled to these two through the ordinary Schur formula. [Original phase and calibration](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md) · [Four signed observations](2026-12-09-e68bc6c3-R623-joint-skew-and-phase-trials-on-the-original-material-reactions.md) · [Common physical weight](2026-12-09-e68bc6c3-R628-physical-constraint-covariance-and-controlled-source.md).

## The two cells carrying all 710 field loads

Separate the original scalar meridian into continuous $P_6$ fields and the radial complement $Z$. Every $z\in Z$ vanishes at all material nodes, and on each element $z'$ is orthogonal to polynomials through degree five. The two scalar parameters and two constraint variables are in the finite part. Let $E=B_{ZZ}$, with its scalar sign made positive. The cells of $E$ are independent. At each polar cut every $z$ has zero trace, including its mean, so the original undivided polar maps belong to the retained form. The constraints at the cuts and at node 2032 also annihilate $Z$.

Write $P$ here for the full retained radial/active part and set $M=B_{PP}-B_{PZ}B_{ZZ}^{-1}B_{ZP}$, using the original signed blocks in this identity. For both turns together the exact four-border response is
$$
 C_4=(T_{S,P}-T_{S,Z} B_{ZZ}^{-1}B_{ZP})\,M^{-1}
    (T_{N,P}^*-B_{PZ}B_{ZZ}^{-1}T_{N,Z}^*).
 \tag{2}
$$
The direct term $T_{S,Z}B_{ZZ}^{-1}T_{N,Z}^*$ vanishes because its two supports are the disjoint elements 1216 and 3159. Parameter covectors in the first correction in (2) are retained; the transpose of a northern gauge output on $Z$ is zero. The original pulse and phase enter **after** (2) through the exact rank-one update. In particular the phase covector is allowed to act on $Z$.

For the trace at $t$ in a cell $[l,r]$ of length $h$, define $\phi'=(I-\Pi_5)1_{[l,t]}$ and $\phi(l)=0$. Then $z(t)=\int\phi'z'$ and $\|\phi'\|_2^2=\phi(t)=K$. In the variable $u=(t-l)/h,\ x=2u-1$, let $c_0=u,\ c_k=(P_{k+1}(x)-P_{k-1}(x))/2$ in terms of Legendre polynomials. Thus $K=h(u-\sum_{k=0}^5c_k^2/(2k+1))$. On the original outward R611 turn brackets this gives
$$
 9.0805582319\,10^{-6}<K_S<9.08055899\,10^{-6},\qquad
 2.4474012661\,10^{-5}<K_N<2.44740243\,10^{-5}.
$$
In the derivative norm the *joint* trace Gram is exactly $K I_{355}$. In particular it includes the physical mean. No factor counting the 355 load directions enters the following estimates.

The body on one cell is written with coefficients $A,S,D,V$ of the two-gradient quadratic form and its value term, using the positive radial orientation. Set $z_0=h/11,\ z_m=1062z_0$, so that $\|z\|\le z_0\|z'\|,\ \|\partial_\theta z\|\le z_m\|z'\|$. Lower and upper bounds for $E$ on the derivative space follow by subtracting from $A_{\min}$, or adding to $A_{\max}$, the number $2\|S\|z_m+\|D\|z_m^2+\|V\|z_0^2$. This uses the actual complete type correction and true value $w^2J(2K+3F/W)$. For cross terms freeze the reference $A_b,S_b,D_b$ at the time midpoint, still as full angular functions. If $v\in P_6$, its highest Legendre shell norm is at most $h\|v'\|/(2\sqrt{11\cdot13})$, and its top two shells together have norm at most $h\|v'\|/(2\sqrt{9\cdot11})$. For the latter, the antiderivative formula couples the two shells to distinct degree-four and degree-five coefficients of $v'$. Write $m_6,m_5$ for these two factors multiplied by 1062. Orthogonality gives zero for the frozen $A_b$ coupling to $z'$, and removes shells through degree five for $z'$ and through degree four for $z$. The three coefficients of the remaining cross bound, in the norms of $v',v_\theta,v$, are at most
$$
 A_{\rm osc}+\|S\|z_m+\|S_b\|m_6+\|D_b\|z_m m_5,\quad
 S_{\rm osc}+D_{\rm osc}z_m,\quad \|V\|z_0 .
$$
Here oscillation includes the actual/reference coefficient discrepancy plus $h/2$ times the reference derivative along the physical material coordinate. Every original reference seam inside the two cells is included. The Euclidean norm of these three prices is denoted $b$.

| Quantity | South 1216 | North 3159 |
|---|---:|---:|
| Lower bound $c$ on $E$ | .56016261 | .24030868 |
| Upper bound $C$ on $E$ | 1.90901206 | .58243851 |
| Joint scalar-field cross bound $b$ | .02936879 | .01547538 |
| Trace correction from the plain $P_6$ read $\sqrt K\,b/c$ | .000157990 | .000318585 |
| True correction error about the R497 local-complement model | $9.3920\,10^{-7}$ | $1.29410\,10^{-6}$ |
| Derivative-space error after terms 0 to 32 of the local inverse | $1.163\,10^{-11}$ | $5.472\,10^{-15}$ |

For the last row expand $E^{-1}$ about $(C+c)I/2$. Its contraction ratios are below .546276 and .415839, and the omitted tail on the joint unit trace datum is bounded by $\sqrt K\,[(C-c)/(C+c)]^{33}/c$. For the preceding row compare $B_{PZ}E^{-1}$ to $B^b_{PZ}E_b^{-1}$ by their resolvent identity, using $b$ for the actual cross norm. The error is bounded by $\sqrt K(\delta_{\rm cross}+b\delta_E/c)/c_b$. Throughout both complete cells $\chi=1$, so $D$ allows the measured determinant-expression bound of the full physical rate formula. The reader uses the pointwise $F$ upper bound because $z$ is an arbitrary continuous-complement trial. The two tabulated joint cross estimates apply to the scalar-field rows of (2). The metric and frozen-parameter rows in $B_{ZP}$ still require their own local source prices. [Actual coefficient changes](r508_physical_material_integral/r633_new_meridian_native_actions.py).

## A single signed terminal criterion

In the original comparison the physical quadratic form on independent southern data $a$ and northern data $b$ is $a^T C_4 b$. It is the compressed inverse of the self-adjoint dilation of $2B_4$, giving off-diagonal blocks $C_4/2$ and $C_4^*/2$. The two ordered scalar faces receive half-sums and half-differences, while the undivided active parameter/gauge slots use the original convention. Let $U_\epsilon$ be the resulting two rigorous quadratic upper forms on both 357-dimensional ports, with the two endpoints of the common signed witness error. A sufficient finite test for $\|C_4-C_4^0\|<\eta$ is
$$
 \frac12\big(\eta I+\operatorname{OffDiag}(C_4^0)\big)-U_\epsilon\succ0
\quad\hbox{at each endpoint}.
$$
The matrix in this test has order 714. The upper comparison holds on every input, and the largest eigenvalue of the difference of the two off-diagonal dilations is exactly the operator norm of $C_4-C_4^0$. A second sufficient route for quantitative invertibility uses fewer independent passive probes. Fix nonsingular real left and right changes $L,R$. With block column $V=\binom{-L^T}{R}$, if
$$
 -V^T U_\epsilon V \succeq m I,\qquad m>0 ,
$$
then $\operatorname{sym}(LC_4R)\succeq mI$ and $\|C_4^{-1}\|\le\|R\|\|L\|/m$. One can use the balanced singular vectors of the full reference $C_4^0$. This second test uses 357 common amplitudes with both genuine scalar faces and both separate root traces.

For either terminal criterion the original exterior panels can be condensed to the boundaries of the two exceptional cells before appending the extra loads. The four archived panel splits are the upper south [1196,1281), upper north [3082,3168), lower south [1211,1298) and lower north [3094,3179). Each contains separately the one-cell fragment at its true root. Keep the common four physical and two witness variables on the entire chain, and retain both complete polar reactions when condensing the three stretches outside the exceptional cells. On the two cells themselves the nodal/bubble test receives all seven true shape values; its continuous correction is (2). Tests in the two exterior scalar systems with the retired passive sources set to zero amount to restrictions of their original valid forms. They have to be combined with the two new exposed cell loads and their own interval/polar/witness costs. This criterion has not yet been tested on the complete pair of new terminal forms.

The existing unrestricted cap-incidence fields give a separate check on the first physical entries of the boundary action. In the convention $\omega(N,S)=p_Ny_S-y_Np_S$ the measured crossing has the opposite sign to the northern residual $p_S+\Lambda_Ny_S$. Solve the **entire** 357-square R611 reference center on the first five unit columns, verify the dyadic residual and then read the first five physical rows. All 25 entries agree with minus the signed P7 crossing centers to $9.241\,10^{-10}$; applying the published complete two-ended error intervals in the same signs bounds all 25 true/reference entry discrepancies by 4.512400. The largest verified radius in the reference inverse read is $5.380\,10^{-13}$. This is the physical body–cap action with both full waves, prior to composing with the two reconstruction arms of the optical exterior. The two port changes and all unmeasured blocks of the remaining finite equation still enter its inverse problem.

## Reproduction

Use the three readers in [the material source directory](r508_physical_material_integral/), denoted by S below. Set D to a working directory. The inputs are the following original Actions artifacts. Run with binary64 NumPy and one BLAS thread. The short positive norm sums and powers in the local reader allow $10^{-11}$ relative error and $10^{-100}$ absolute on each outward scalar pass; scalar seam enclosures use the underlying ball operations. The projection interval uses rational arithmetic.

* Save artifact 16274223312 as D/core-archive.r607.zip. Its embedded 16202371315.zip has SHA-256 9204297035022fa2034f8eec1ecfe1e096fe673d930fa06c4b13c27894d4134b (meta.json ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b, jets.bin 55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5). Extract full-material-coefficient-budgets.json.gz from 16225684784 into D/signed-material-potential/. Run `python S/r634_two_root_complement.py D S`.
* Run `python S/r634_phase_amplitude_submatrix.py 16187221540.zip 16281650406.zip two-sided.json`. The two signed dyadics from run 48071506968 are the entire numerical content required of the last input; it suffices to write `{"directPhysicalCoordinates":[8.860492687696134e-6],"gaugeAdjoint":[0,-.014669611352384874]}`.
* Extract center.npy from artifact 16180405714 to D/center.npy. Run `python S/r634_five_low_port_actions.py D 16346161275.zip`. The readers check the member digests of the numerical arrays, ordered corners, coefficient envelope and crossing data.

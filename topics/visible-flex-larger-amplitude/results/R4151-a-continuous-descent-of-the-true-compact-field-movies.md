# R4151. A continuous descending direction between the two compact-field movies

On the R3979 and R4123 comparison choose the finite realizations as below before fixing the sequence. There is a path of true movies $F_s$, $0\le s\le1$, on this same reference, preserving all the geometric and endpoint conclusions, with actual whole-motion prices in ppb satisfying
$$
 P_s<P_0-.00099s\quad (0<s\le1),
 \qquad P_v<P_u-.00015(v-u)\quad (0\le u<v\le.0009).
$$
The endpoints are the R3979 and R4123 movies. This concerns the actual maps, with no repeated choice of the initial metric or of a transverse approximation as $s$ decreases.

Interpolate their ambient heights $H_s$ and material velocities $V_s$ linearly. The common carrier $Y$ is R3719 on 36. Use the same zero collars near its ends. By R3518 applied as in R3979 choose the smoothed ambient fields with $|H_s|<4.01$, $|DH_s|<110$ within $4.01\epsilon$ of the carrier and global Hessian bound $92000$, where $\epsilon=10^{-9}$. Indeed both heights have intrinsic gradient below 100 before halving, so R3518 gives the rescaled gradient below 103 on the surface. Smoothing, finite time selection and the tube increment $92000(4.01\epsilon)$ fit the stated slack. Use both witness requirements. The reach argument depends only on the common bounds and therefore holds for the entire interpolation.

### Parameter derivatives at fixed labels

First use the normal labels $X_s=Y+p_sN$, $p_s=\epsilon H_s(X_s)$. For a fixed $g_B$-unit direction $w$, write $d$ for label differentiation in $w$, dot for $s$-differentiation. Then
$$
 |dY|<1.000001,\quad |dN|<3.1,\quad |dp_s|<111\epsilon,\quad
 |\dot p_s|<8.1\epsilon,\quad |d\dot p_s|<223\epsilon.
$$
The first two follow from R3719. The denominator of the implicit derivatives is at least $1-110\epsilon$. For the last bound use $|dX_s|<1.000002$ and
$$
 (1-110\epsilon)|d\dot p_s|
 \le \epsilon \big(220 |dX_s|+(92000|dX_s|+110|dN|)|\dot p_s|\big).
$$
Also, for $\Delta H=H_1-H_0$,
$$
 |\dot p_s-\epsilon\Delta H(Y)|
 \le(220\cdot4.01+8.1\cdot110)\epsilon^2,
 \qquad |p_i-\epsilon H_i(Y)|\le110\cdot4.01\epsilon^2 .
$$
Write $L_s=|dX_s|^2$. Its constant term is $|dY|^2$, its linear term is $2p_s\langle dY,dN\rangle$, and its other terms are $p_s^2|dN|^2+(dp_s)^2$. Hence
$$
 |\dot L_s-(L_1-L_0)|<81000\epsilon^2
$$
by charging
$$
 6.21(220\cdot4.01+8.1\cdot110+220\cdot4.01)
 +3.1^2(2\cdot4.01\cdot8.1+4.01^2)+2\cdot111\cdot223+111^2.
$$

Use the **same** R3087 centered distance difference step on the whole compact family for spatially $C^2$ parametrizations of the implicit levels. Its convergence of $L_s$ also holds for $\dot L_s$: differentiate the implicit equation
$\rho(Y+zN_\delta)=\epsilon H_s(Y+zN_\delta)$
once in $s$ and once in labels. The mixed derivative uses only second derivatives of signed distance and height, the first derivative of $N_\delta$ and powers of the nonvanishing implicit denominator. All converge uniformly by R3087 and the finite smooth ambient choice. Thus the constant 81000 may be enlarged to 82000 for the true transverse labels while retaining the previous endpoint charges.

### Division and maximization

Let $T_s=I+\epsilon V_s$ and $D_s=(T_s^*g_B)[w,w]$. R3494 gives coordinate bounds $6.25,30,6000$ for $g_B,Dg_B,\operatorname{Lip} Dg_B$. By R4123 we have $|V_s|\le .0066,\ |DV_s|\le .26$. Differentiating at fixed labels, $|\dot D_s|<200\epsilon$ and $\operatorname{Lip}_s\dot D_s<200\epsilon^2$. Indeed with $l=.0132,j=.52,d_*=1+.26\epsilon$ the multipliers after removing $\epsilon,\epsilon^2$ are at most
$$
 (30ld_*^2+12.5jd_*)/.22^2,\qquad
 (6000l^2d_*^2+120ljd_*+12.5j^2)/.22^2 .
$$
The first estimate also applies on the segment from zero velocity, so $D_s>.9999998$. The disk has $D_s=1$.

For either sign set $f_s=\pm(L_s-D_s)/(\epsilon D_s)$, using the true transverse labels. After composing by $T_s^{-1}$ the supremum over these directions, labels and clocks, including unchanged pieces, is exactly $P_s$. For $A_s=f_sD_s$ the preceding estimates give $|\dot A_s-(A_1-A_0)|<.0000822$. Thus $|A_s|<.417$, $|\dot A_s|<.834$, and division gives
$$
 |\dot f_s-(f_1-f_0)|<.000084 .
$$
Consequently $P_s\le(1-s)P_0+sP_1+.000084s$. The R3979 and R4123 bounds prove the first assertion. For the second, take any maximizer at $v$. Since $|\dot f|<.835$, $f_v=P_v>.41411-.835v$. Also
$$
 (1-v)(f_1-f_0)\le P_1-f_v+.000084v.
$$
With $P_1<.413025$ and $v\le.0009$ this gives $\dot f_s<-.00015$ throughout. Integrating from $u$ to $v$ proves the second assertion.


### A strictly descending segment with a fixed price drop

Let $v_*$ be the first parameter at which $P_{v_*}=.413125$. Continuity on the compact parameter interval and the endpoint bounds give $0<v_*<1$. For $0<v\le v_*$ choose a signed material function with $f_v=P_v$. The preceding derivative comparison gives
$$
 \dot f_s<
 \frac{P_1-P_v+.000084}{1-v}
 \le\frac{.413025-.413125+.000084}{1-v}
 \le-.000016
$$
for every $0\le s\le1$. Therefore, for $0\le u<v\le v_*$,
$$
 P_v=f_v<f_u-.000016(v-u)\le P_u-.000016(v-u).
$$
This is a strict monotone segment of actual movies whose price falls by more than $.000985$ ppb. Subdividing its parameter is not counted as additional mesh refinement.

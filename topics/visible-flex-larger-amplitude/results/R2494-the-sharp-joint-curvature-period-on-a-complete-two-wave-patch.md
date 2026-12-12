# R2494. The sharp joint curvature period on a complete two-wave patch

**Sharp common period for both branches on a whole compact patch.** Work in one regular asymptotic chart as in R2238, with orientation chosen so $b>0$. Write $g$ for the carrier metric, $B$ for its second form with entries $B_{12}=B_{21}=b,\ B_{ii}=0$, and prescribe smooth nonnegative physical RMS slopes $r_i$. Put
$$
 D=\operatorname{diag}(\sqrt{r_1},\sqrt{r_2}),\quad e=(1,1)^T,\quad
 C_\pm=D\big[(kg\pm B)^{-1}\mp ee^T/(2b)\big]D .
$$
Assume $kg\pm B>0$. We impose the leading curvature bound $-kg\le M=B+D^2_{\rm fast}W\le kg$ on the **entire** two-torus and the positive Jacobian condition.

Take one pair of mean-zero $2\pi$-periodic unit RMS slope profiles $P_i$ for the patch. Allow prescribed slow shears $I_i$ in the inverse angles
$$
 \xi_i=s_i+(I_i/h) P_i(s_i),\qquad
 p_i(\xi_i)=(r_i/h)P_i(s_i)
$$
with positive derivatives of both changes of variable everywhere. The second change, from $(\xi_1,\xi_2)$ to the fast angles $(U,V)$, is exactly R2238. Set
$$
 A_\pm=C_\pm\mp\operatorname{diag}(I),\qquad
 A_\pm^0=\mp\operatorname{diag}(I).
$$
For each sign include both matrices at every slow label. Include the zero matrix also, with the convention that $P_i$ is an initial profile with both extrema of its derivative finite. With $X$ diagonal, solve
$$
 H_*=\min\{H:X\succeq A_+,A_+^0,0,\qquad HI_2-X\succeq A_-,A_-^0,0\ \text{everywhere}\}.
$$
Then the infimum of the physical period parameter $h$ is $\sqrt3 H_*/\pi$. Every strictly larger scale works for smooth profiles, even with odd slope symmetry about $\pi/2$. This includes zero shear. With $\partial_v I_1=c_1 r_1/(2b)$ and its exchanged equation, it permits exactly the R2374 removal of the second cubic term. It still requires single-valued data and admissible winding on a closed patch. The feasibility test can also include several times in one compact family.

### Only the simultaneous extreme pairs matter

Write $z=(p'_1,p'_2)^T$ for the two inverse-angle derivatives. R2238 and R2374 give
$$
 M=B-\operatorname{diag}z+zz^T/(2b+e^Tz).
$$
The partial with respect to $z_i$ equals $-v_i v_i^T$ with $v_i=e_i-z/(2b+e^Tz)$. Thus it suffices to impose the upper bound at both minima, the lower at both maxima. They occur since the inverse angles are independent. At positive extrema $d_i$ the subtraction from $B$ is
$$
 \big[\operatorname{diag}(1/d_i)+ee^T/(2b)\big]^{-1}.
$$
At negative extrema $-f_i$ the addition to $B$ is
$$
 \big[\operatorname{diag}(1/f_i)-ee^T/(2b)\big]^{-1}.
$$
For the latter, positivity inside the inverse is equivalent to $f_1+f_2<2b$. In either formula restrict to active coordinates when an amplitude is zero. For a matrix supported on these coordinates, comparison with a positive matrix $G$ uses the corresponding principal block of $G^{-1}$ on inverting, by the Schur complement.

Let $m_i=\max P_i'$, $n_i=-\min P_i'$, $x_i=h/m_i$, $y_i=h/n_i$. The shear preserves the two moments by periodicity and its derivative action is increasing. Hence
$$
 d_i=r_i/(x_i+I_i),\qquad f_i=r_i/(y_i-I_i).
$$
Inverting the two curvature conditions gives precisely $\operatorname{diag}x\succeq A_+$ and $\operatorname{diag}y\succeq A_-$. The latter already forces strict positive Jacobian on the active coordinates. The two strict scalar denominator tests are positivity of $\operatorname{diag}x-A_+^0,\operatorname{diag}y-A_-^0$. All comparisons survive dropping a zero branch.

By R2425, $x_i+y_i\le \pi h/\sqrt3$. Increasing $y_i$ preserves all tests, proving necessity. Conversely at $H=\pi h/\sqrt3>H_*$ split the surplus equally between the two diagonal matrices at an optimizer. An optimizer exists by the zero constraints, closedness and feasibility at sufficiently large $H$. Use the R2398 triangular slopes with extrema $\pm\sqrt3$ and rates $h/x_i,-h/y_i$, shifting the origin to $\pi/2$. Smooth by even convolution and restore RMS one. All strict margins persist and the cell equations still hold. This proves sufficiency.

### A witness uses at most three slow labels

At fixed $H$, every matrix inequality gives a closed convex set in the plane of the two diagonal entries of $X$. The two zero constraints confine the intersection to a compact square. Infeasibility therefore occurs already for a finite subfamily and, by planar Helly, for at most three matrices. Taking $H$ up to $H_*$, pass to converging subsequences of the three labels and types. Retain the zero constraints as well. These labels have exactly the same optimal value. Indeed, a smaller value would give strict slack at an intermediate value by splitting the surplus, contradicting infeasibility close by. The case $H_*=0$ is immediate. Thus an exhaustive upper bound needs inequalities everywhere, but a lower bound needs at most three observations. This also allows incompatible extrema at separated labels.

For the sine slopes alone there is no optimization of $X$. The exact leading threshold is $\sqrt2$ times the largest eigenvalue over the displayed matrices including zero, since $x_i=y_i=h/\sqrt2$. In both tests the physical numerators and metric errors of R2417 still need their own estimates. The threshold optimizes the leading curvature and folding constraints only. It does not optimize the residual transverse transport price.

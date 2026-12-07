# Pure northern log-metric remainder of the phase-constrained step

Use the R516 actual scalar, R517 frozen auxiliary profile, and R528 smooth width $1/256$ control $d$. The other components of the Newton step are held at the current base point in this estimate. On the shell the cutoff is one. Write $B=\left(\begin{smallmatrix}X&M\\M&C\end{smallmatrix}\right)$ for the unit-frame tensor, $W=2v-T$, $T=(p^2+a^2)/w^2$, $p=v_\tau,a=v_\theta$, $\gamma=\xi d$, and $s=e^{-2\gamma}$. A prime denotes a meridional derivative. In the changed metric
$$
 B_\xi=s\left(B+I+\frac{\gamma'}{w^2}
 \begin{pmatrix}-p&-a\\-a&p\end{pmatrix}\right)-I,\quad
 W_\xi=W+(1-s)T,\quad k_\xi=k-\gamma'' .
$$
Set $Y=w_\xi^2F_\xi$, $Y_0=w^2F$,
$D_1=w^2(F+X+C+1)+2kv$ and $D_2=p(X-C)+2aM$. Expanding the determinant gives the exact finite identity
$$
 Y=Y_0+(s-1)D_1+(s^{-1}-1)w^2+s\gamma'D_2
     -sT(\gamma')^2+\gamma''[W+(1-s)T] .
$$
At zero scalar increment the R501 angular flow is the identity and its scalar multiplier is one. Up to the fixed overall sign, the R517 row is $(C/C_\xi)W_\xi^{-3/2}Y$, and the frozen KW profile is unchanged. Thus its nonlinear remainder after subtracting the actual value and metric derivative is exactly a pointwise algebraic expression even for the smooth shape with very steep higher derivatives.

On the support the R528 checks give $w>1.59065983$ and R496 supplies the full real-type constants. In particular $W>.6315$, $-C>.3882$, $w^2<2.966$ and $|v|<2.212121$. Hence $T\le 2v<4.425$, $|p|,|a|<3.63$, $|p|/w^2<1.33$. The R522 complete strip bounds on $(Cf,-Mf,(X-F/C)f)$, $f=W^{-3/2}$, are $(40,8,48)$. On the real shell $W^{3/2}<9.32$, $|F|<2.34\,10^{-9}$ and $|k|<9.55$; these imply $|D_1|<2500$ and $|D_2|<3600$.

For the two particular $|\xi|$ values in the receipt set $g=|\xi|h^2\ell^2$, $p_d=|\xi|h\ell$ and $u_d=|\xi|$, which enclose the absolute size of $\gamma,\gamma',\gamma''$. Put $x=(W_\xi-W)/W$, $y=(C_\xi-C)/C$. The linear terms are $x_1=2\gamma T/W$, $y_1=-2\gamma(C+1)/C+\gamma'p/(w^2 C)$. Use $|s-1|\le 2.000001 g$ and $|s-1+2\gamma|,|s^{-1}-1-2\gamma|\le 2.000001g^2$; both follow from the exponential series. The small box $|x|<10^{-9}, |y|<10^{-7}$ gives for $L=(1+y)^{-1}(1+x)^{-3/2}$
$$
 |L-1|\le1.000001|y|+1.500001|x|,\qquad
 |L-1+y+1.5x|\le1.00001 y^2+1.50001|xy|+1.876x^2 .
$$
The rational checker applies these bounds including the deviations $x-x_1,y-y_1$. In the determinant identity the pure finite remainder costs at most
$$
 (2500+2.966)(2.000001)g^2+3600(2.000001)gp_d+
 4.425(1+2.000001g)p_d^2+4.425(2.000001)gu_d .
$$
The product remainder also includes $(L-1)$ times the linear $Y$ term and the full quadratic prefactor times $Y_0$. Finally use $f<2$. The support length is $h(4\ell+\epsilon)$ and the normalized material $H^1$ test satisfies
$\sup_\tau\|\varphi(\tau,\cdot)\|_{L^2_\theta}<1.000000001\|\varphi\|_{H^1}$. Thus the full top-row weak errors are below $8.580\,10^{-15}$ for the $m=3$ step and $1.142\,10^{-14}$ for the $m=7$ step. Their pointwise normalized errors are below $2.508\,10^{-12}$ and $3.335\,10^{-12}$. The cap and gauge increments for this pure metric operation vanish. Scalar, old metric, and angular-flow cross terms enter separately for a joint step.

[Actual common shell and linear steps](../results/R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md) · [Rational checker](2026-12-07-e68bc6c3-R487-broad-phase-gauss-remainder.py)

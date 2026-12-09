# Interior gain of every positive control between the fixed polar ramps

Fix the original rising and falling ramps and the actual 512-layer filter attached to the cut $c=.985$. Let $l=.02+.995/2.4+.001+.00001$, $u=.998-.995/2.4-.001-.00001$. On the whole active interval $[l,u]$ allow any positive normal component $\nu<1$ with endpoint values $.995$, $|\nu'|\leq2.488$, and total cap height at most $2.588$. An optional pointwise lower bound is imposed in two rows below. No coefficient count enters the argument.

## A norm estimate allowing all controls

Write $w=\nu/\sqrt{1-\nu^2}$, $m=j^2$, $\Lambda=m(m-1)$, and let $f$ denote the vertical component, normalized by $f(c)=1$. Its signed radial horizontal component is $A=-w(rf'-mf)/(m-1)$. The tangential amplitude is $A/j$ up to sign. The bending equation $(wf')'=mw'f/r$ gives $A'=wf'$. Before $l$ the regular solution has $f$ and $A$ of the same sign and nondecreasing absolute values. Indeed $f\sim r^j$ on the regular core and the rising ramp has $w'\geq0$. The tiny pole cutoff changes $\nu'$ by less than $.001$ on the transition where the unperturbed derivative is $2.4$. Thus the maximum there is attained at $l$.

On the platform choose $t(r)=t_u(r/u)^p$, $p=0$ for $j=2$ and $p=1$ for $j=3$. For $v=(f,t A)$ the forward equation $r v'=M v$ has matrix
$$M=\begin{pmatrix}m&-(m-1)/(tw)\\mtw&p-m+1\end{pmatrix}.$$
Let $P=\left(\begin{smallmatrix}1&-e\\-e&1\end{smallmatrix}\right)$, $0<e<1$. In the $P$ norm the maximal backward logarithmic growth per $-d\log r$ is
$$\tfrac12[-(1+p)+\sqrt{(1+p)^2-4mp+Y^2}],\qquad
Y=\frac{mtw+(m-1)/(tw)-(2m-1-p)e}{\sqrt{1-e^2}}.$$
This follows by taking the trace and the discriminant of the symmetric part of $-P^{1/2}MP^{-1/2}$. The antisymmetric entry difference of the conjugated matrix is $Y$ up to sign. For $p=0$ subtract the positive constant $1-1/(Y_0+\sqrt{1+Y_0^2})$ from $Y$ in the upper estimate for $2\mu$, where $Y_0=(2\sqrt{\Lambda}-(2m-1)e)/\sqrt{1-e^2}>1$. For $p=1$, the discriminant before $Y^2$ is $4-4m<0$ and $2\mu\leq Y-2$. Here $Y_0>2$ with the corresponding $2m-2$ coefficient. Both upper integrands are everywhere positive. Integrating over the entire platform therefore bounds growth to every interior radius as well.

The full height budget gives $h=2.588-[1+\sqrt{1-.03^2}-2\sqrt{1-.995^2}]/2.4$ as an upper bound for $\int_l^u w\,dr$. Each unchanged ramp traverses its stated $\nu$ range with variable monotone slope at most $2.4$, or has additional nonnegative height from the tiny polar addition. Let $b(r)=\max(\nu_{\min},.995-2.488\min(r-l,u-r))$ and $W=b/\sqrt{1-b^2}$. Then
$$\int_l^u\frac{w}{r}\,dr\leq\frac{h}{l}-\int_l^u(1/l-1/r)W\,dr,\quad
\int_l^u\frac{dr}{rw}\leq\int_l^u\frac{dr}{rW}.$$
For $p=1$ the high-slope integral is exactly bounded by $t_u h/u$, and the inverse-slope integral by $u\int_l^u dr/(r^2 W)/t_u$. The scalar lower weights are enclosed on 4096 actual radial cells. Conversion to the world norm uses the smallest eigenvalue of $\mathrm{diag}(1,t)P\,\mathrm{diag}(1,t)$, minimized at $t=t(l)$. Transfer starts with the actual sign of $A_u$ in $f_u^2-2et_u f_uA_u+t_u^2A_u^2$.

The same estimate gives a quantitative check on nonlinear remainders. In a frozen outer pose write a displacement as $q_2Y_2+q_3Y_3+E$. If the cutoff remainder has supremum $d_c$ and the whole remainder has supremum $d_w$, Parseval on the cutoff gives $|q|_2\leq\sqrt2(B+d_c)$ using the actual two-frame cutoff budget $B$. The whole displacement difference under a phase sweep is at most $2\sqrt2 G(B+d_c)+2d_w$ when $G^2=M_2^2+M_3^2$. Consequently a family whose registered material motion attains $.3D_0$ must have $2d_w+2\sqrt2Gd_c\geq .3D_0-2\sqrt2GB$. These constants apply to a displacement decomposition on these actual two modes under the hypotheses of the cutoff result. A general large nonlinear solution may have such a remainder.

## Physical ramp and cut data

The two incoming physical lines are the rigorous intervals at commit 22891c299e2e1565ec44c6e9dd9132ac5e007675. On the affine falling ramp $\nu'= -k=-2.4$ the equation is $r\nu(1-\nu^2)f''-krf'+mkf=0$. The interval code uses its polynomial recursion through degree 34. On each step $h_0$ it bounds the complex first-order system for $(f,h_0f')$ on the radius-$8h_0$ disk and sums the remaining geometric Taylor tail, with its differentiated tail for $f'$. On the short smooth germ it instead uses monotone enclosures for its step primitive. For constant midslope the transfer of $(f,g)$, $g=w(f'-mf/r)$, is explicit because $f''=0$. The entrywise Duhamel error integrates the two off-diagonal changes against the bounds $e\left(\begin{smallmatrix}1&U\\V&1\end{smallmatrix}\right)$ for both fundamental matrices, with $e=((1-d_0)^2-UV)^{-1},d_0=m\Delta r/r_0,U=\Delta r/w_{\min},V=\Lambda\Delta r\,w_{\max}/r_0^2$. The bound follows by integrating the absolute values and taking the inverse of $I-\left(\begin{smallmatrix}d_0&U\\V&d_0\end{smallmatrix}\right)$. On the physical finite filter the saved bounds $|f|<1.243,1.697$ and $|f_r|<19.219,41.245$ give full world norms below $1.293$ and $1.724$ respectively, since $0<w<.031$, $r<1.52$, and $|A|\leq w(r|f_r|+m|f|)/(m-1)$. The genuine infinite suffix has the previously enclosed smaller bound from the complete $C^2$ attenuation. These two whole-field suffix bounds are below every active-platform result. The original reporting script used the two cutoff height bounds in its final maximum; replacing those entries by the valid whole-field bounds leaves all displayed conclusions unchanged.

## Directed whole-field results

The true input state at $u$ has $f\in(-.05073618,-.05073603)$, $A\in(-.58498752,-.58498610)$ for $j=2$ and $f\in(-.14504695,-.14504688)$, $A\in(.10334229,.10335146)$ for $j=3$. The directed bounds below cover every radius. The third row uses only the two fixed endpoint values and the curvature cap for a physical lower bound on $\nu$.

| Extra floor for $\nu$ | $M_2$ | $M_3$ | $\sqrt{M_2^2+M_3^2}$ |
|---|---:|---:|---:|
| $.95$ | 3.207802 | 63.543634 | 63.624550 |
| $.85$ | 5.276215 | 159.593176 | 159.680369 |
| none | 5.442137 | 169.260052 | 169.347519 |

The weakest previous [two-frame tangent-chord estimate](R940-the-actual-512-layer-collar-forces-a-sub-two-thousandth-cut-displacement-and-a-large-interior-amplification.md) gives $B<.002233589$ and requires a combined gain above $180.4499$ for a displacement supported on these two modes. For example the $.85$ class requires $2d_w+451.645d_c>.13121$ of the remainder in the decomposition above. Enlarging the coefficient space between the same endpoints preserves these uniform bounds. A substantially nonlinear displacement or a genuinely different plateau may escape them.

[Directed estimator](../scripts/r940_bound_the_interior_gain_of_every_positive_platform_between_the_actual_polar_ramps.py) and [parameter values](../computations/20261209-all-positive-platform-controls-between-the-actual-regular-rising-and-falling-ramps.json). Run 48376261095, job 148561690341, source commit 5c1862bb850440c6390e6a653389645f1c6ac5a0, artifact 16322775529, 2468 bytes, SHA-256 3f4c30f134098edaf051b18ce4a93c42f779708ace4e36f77a5b19103b8bc9f6. Its separate eight-pair enclosures also verify the [two new reference height classes](R940-the-installation-circle-imposes-a-height-ceiling-and-a-compact-positive-filter-can-use-a-closed-reference-of-height-two-point-nine-five.md).

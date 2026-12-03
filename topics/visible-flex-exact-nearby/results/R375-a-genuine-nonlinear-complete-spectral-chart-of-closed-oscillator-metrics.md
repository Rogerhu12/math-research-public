# R375. A genuine nonlinear complete spectral chart of closed oscillator metrics

**All spectral rows of the true linearized embedding operator are controlled, with fully nonlinear dependence on the radial metric.** On the actual closed reference of [R374](R374-a-closed-physical-oscillator-reference-and-its-complete-resonant-jets.md), compact real radial controls supply a bounded right inverse for every resonant shooting row, including every finite low row, the high-frequency leading mean, and the exact pole slope constraint. The corresponding entire nonlinear spectral map is analytic on a fixed small Hilbert ball and has a local analytic right inverse. Every zero-slope output gives an actual closed C² metric.

This is a theorem about the complete infinitesimal embedding operator on each new physical metric. A finite nonaxisymmetric immersion has additional nonlinear equations; they have not been identified with these scalar shooting rows. The local metric chart neither supplies that immersion nor a finite displacement radius.

## I. The complete true radial moment inverse

Use $q_0=1/2-t^2$, the positive resonant indices $N=\{8j+2:j\ge0\}$, and the even waist-normalized oscillator states $W_n$ of the closed physical reference. There is a bounded linear radial-control map giving independently a prescribed slope constraint, a prescribed leading high-frequency mean and any prescribed $\ell^2(N)$ sequence of centered moments. The control is real, even, $L^2$, compactly supported in one strict negative-curvature waist window and one strict positive-curvature window away from the poles. The moments here are of the actual full pole-to-pole Jacobi fields.

These controls can be realized infinitesimally by radial metrics with *no* multiplying $n^2$ in their additive potential. Given a small real even $V$ with the specified compact supports solve
$$
 h''+Vh=0,\quad w''+(q_0+V)w=0,\qquad h(0)=w(0)=1,\quad h'(0)=w'(0)=0,
 \qquad r=h/w,\quad y'=w^{-2}.
$$
In the actual radial operator of frequency $n$, $V_n=W/w$ gives exactly
$$
 W''+(n^2 q_0+V)W=0.
$$
Indeed $r_{yy}/r=w^4(h''/h-w''/w)=w^4 q_0$, and $-w''/w=q_0+V$. If $h'(\infty)=0$ then $h$ is a positive constant on its pole tails for all small $V$ subject to this scalar equality. Also $w$ remains positive, with its original growing asymptotic type by continuous ODE dependence through the support and continuous nonzero coefficient of the growing positive tail. The two poles are again closed $C^2$ poles of the same type. $V\in L^2$ gives $h,w\in H^2_{\mathrm{loc}}$ and $w\in C^1$; cancellation of $V$ in $r_{yy}/r$ then yields a $C^3$ physical meridian in the interior, sufficient for the physical metric to be $C^2$. The derivative of the slope condition $-h'(\infty)$ at zero is $\int_0^\infty V$. To stay on the exact slope level one can fix it locally by its scalar implicit function theorem. The variation of the even-to-decaying Wronskian, up to the fixed nonzero orientation normalization, is $\int_0^\infty V W_n^2$ at $V=0$. This follows by differentiating the scalar equation and integrating the Wronskian over the support. We give the inverse below on the positive half in $t$ and reflect it evenly.

On the allowed waist zone $q_0>0$ put $x(t)=\int_0^t\sqrt{q_0}$, so $x(1/\sqrt2)=\pi/8$. Choose a fixed $\pi/16<T<\pi/8$, $t_1$ with $x(t_1)=T$, and use the window $I=[0,t_1]$. Put $J=(4,5)$ for the independent positive-curvature window. Set
$$
 b_0(t)=\frac{\sqrt{q_0(0)}}{2\sqrt{q_0(t)}}\quad(t\in I),\qquad b_0=0\quad(t\in J).
$$
The precise linear surjection from $L^2(I\cup J)$ onto $\mathbb R^2\oplus\ell^2(N)$ is
$$
 V\longmapsto\left(\int V,\ \int b_0V,\
       \{\int (W_n^2-b_0)V\}_{n\in N}\right).
$$
All integrals use $dt$ on the positive half-line. The same holds after removing finitely many indices, or treating them as separate real output components.

### Closed range, then the entire finite border

On $I$ the Liouville change to $x$ and multiplication by $q_0^{1/4}$ turn the equation for $W_n$ into a free frequency-$n$ oscillator plus a fixed bounded smooth potential. Since $q_0'(0)=0$ and the original waist derivative is zero, Duhamel's formula with kernel $\sin(n(x-z))/n$ gives uniformly
$$
 W_n^2=b_0(t)[1+\cos(2nx)]+O_I(1/n).
$$
For clarity the normalized leading amplitude of $W_n$ is $(q_0(0)/q_0(t))^{1/4}$. The bounds on the transformed eigenfunction follow directly by Gronwall with the bounded potential, before using the $1/n$ correction. On $J$ the exact Hermite polynomial estimate gives $|W_n|\le C e^{-cn}$ uniformly, also for the finitely many low indices after changing $C$. Hence the difference of the last-row analysis map and the weighted cosine analysis on $I$ is Hilbert–Schmidt, because the squared kernel norms are summable. The cosine analysis itself is bounded: the frequencies $2n$ are integers and a function on the fixed finite $x$ interval can be extended by zero and reflected evenly to a circle.

To see that the range is closed with finite codimension, construct a test synthesis map on $I$. On $(-T,T)$ take an even nonnegative $C^\infty_c$ function $\chi$ obtained by convolving the indicator of $[-\pi/16,\pi/16]$ with a small even compactly supported smooth kernel of nonzero integral. Its cosine Fourier transform at $16j$ vanishes for all nonzero integers $j$, and its zero-frequency value is positive. For $a\in\ell^2(N)$ put
$$
 V_a(t)=\chi(x)\sqrt{q_0(t)}\,b_0(t)^{-1}\sum_{m\in N}a_m\cos(2mx),\qquad 0\le t\le t_1 .
$$
This is a bounded real synthesis into $L^2(I)$, extended by zero elsewhere. In the composition with cosine analysis the product-to-sum difference frequencies $2(n-m)$ are multiples of 16. They give a fixed positive diagonal. The sum frequencies $2(n+m)=16(j+k)+8$ give a rapidly decaying Hankel matrix, hence a compact remainder. Combining with the Hilbert–Schmidt correction above, the last-row composition is a nonzero multiple of the identity plus a compact operator. Adjoining the first two scalar output components leaves the full composition (from $\ell^2$ to $\mathbb R^2\oplus\ell^2$) Fredholm. The full analysis map therefore contains a closed finite-codimensional range; its own range is closed and finite-codimensional.

It remains to establish that this range has no annihilator, including every low row. If $(\sigma,\beta,(a_n))$ annihilates all controls on the positive window, then
$$
 \sigma+\sum_{n\in N}a_n W_n(t)^2=0\quad (4<t<5)
$$
almost everywhere. The left side is real analytic for every $t>4$, including for $a\in\ell^2$. On small complex disks about such a $t$, the explicit polynomial bound gives $|W_n(z)|\le \exp(-n\Re(z^2)/2+n|z|/\sqrt2)$, which is exponentially summable there. Thus the displayed equality continues to $(4,\infty)$. Letting $t\to\infty$ first gives $\sigma=0$. If there is a first $n_0$ with $a_{n_0}\ne0$, the nonzero Hermite polynomial in $W_{n_0}^2$ multiplies $e^{-n_0 t^2}$. The entire remaining tail is $o(e^{-n_0t^2})$: use the preceding bound for real $t$ with $t$ sufficiently large depending on $n_0$, so $n(t^2-\sqrt2t)\ge(n_0+1)t^2$ for every $n\ge n_0+8$, with additionally geometric large-$n$ summability. This contradicts the equality divided by its first Gaussian times its leading polynomial. Hence all $a_n=0$. The remaining scalar $\beta$ vanishes by testing the nonzero $b_0$ on $I$. A closed range in the entire Hilbert target with zero orthogonal complement is the full target. Restrict the input to the orthogonal complement of its kernel for a bounded linear right inverse. In particular the restriction to the tangent space of actual closed-pole metrics ($\int V=0$) still gives all high and low spectral moments and their leading mean.

This is the true differential of radial shooting rows at the actual oscillator surface, up to their specified normalization. It does not alone invert a nonlinear Gauss–Codazzi residual, and does not estimate a finite displacement. The needed nonlinear error bounds depend on which nonlinear residual and which input/output function spaces are used.


## II. The actual nonlinear spectral map

Use $q_0=1/2-t^2$, the compact allowed window $I=[0,b]$, $b<1/\sqrt 2$ of optical length greater than $\pi/16$, and the disjoint window $J=(4,5)$. Let real $V\in L^2(I\cup J)$ be small, extended evenly and by zero. Use the physical construction $h''+Vh=0$, $w''+(q_0+V)w=0$, $r=h/w$, $y'=w^{-2}$. The reconstructed closed metric has the specified $C^2$ regularity when $h'(\infty)=0$.

For every $n=8j+2$ the *actual* even-to-decaying equation is $U''+(n^2 q_0+V)U=0$. Its unperturbed real state with $U(0)=1$ is $W_n$. Fix its even solution $L_n$ by $L_n(0)=1,L_n'(0)=0$. Fix a right-tail decaying solution $R_n$ by $R_n(1)=W_n(1)$; $t=1$ is in the forbidden zone and this value is nonzero. Write
$$
 F_n(V)=[L_nR_n'-L_n'R_n]_{t=b},\qquad A(V)=\int_I b_0 V,\qquad b_0=\sqrt{q_0(0)}/(2\sqrt{q_0(t)}).
$$
The map
$$
 V\longmapsto\bigl(-h'(\infty), A(V),\{F_n(V)-A(V)\}_{n=8j+2}\bigr)
$$
is real analytic to $\mathbb R^2\oplus\ell^2$ near zero, and has an analytic local right inverse on a neighborhood of zero there. Thus all small prescribed shooting rows of the form one common constant plus an $\ell^2$ sequence occur on true closed rotational metrics when the slope output is set to zero. In particular one can move only the lowest resonance away from zero by an arbitrarily small prescribed nonzero Wronskian and keep every $n=10,18,26,\ldots$ genuinely resonant. One may instead keep the $n=2$ row exactly while adjusting others. The statement is about the exact first-variation operator on each new *physical* metric, with fully nonlinear dependence on the metric control.

### Bounds for the genuine fundamental solutions

On $I$, optical Liouville normalization $x=\int_0^t\sqrt{q_0}$ converts the equation into $U_{xx}+n^2 U$ equal to multiplication by a smooth reference coefficient plus an $L^1$ potential bounded by $C\|V\|_2$. The initial angle derivative vanishes since $q_0'(0)=0$. The Volterra kernel $\sin(n(x-z))/n$ gives, uniformly on $I$ for a fixed small complex $L^2$ ball,
$$
 |L_n|+|L'_n|/n\le C,\qquad |L_n-W_n|+|L_n'-W_n'|/n\le C\|V_I\|_2/n .
$$
Each solution depends holomorphically on the control, by Volterra iteration. Factors from the fixed smooth coordinate change preserve these estimates.

On $t\ge1$ the unperturbed decaying solution has constant sign. Its equation there is $W_n''=n^2(t^2-1/2)W_n$. A nonzero decaying solution of this positive equation cannot have any zero there (integrate from such a zero to infinity). The scalar comparison principle against the constant positive potential at the left endpoint yields
$$
 |W_n(s)/W_n(t)|\le \exp[-n(s-t)/\sqrt2],\qquad s\ge t\ge1 .
$$
One can prove this by comparing to $|W_n(t)|e^{-n(s-t)/\sqrt2}$ on the half-line; both tend to zero at infinity. Put $r_n=W_n'/W_n$. The deviation $B=R_n'/R_n-r_n$ is defined by its Volterra Riccati equation
$$
 B(t)=\int_t^\infty [W_n(s)/W_n(t)]^2[V_J(s)+B(s)^2]\,ds .
$$
On a small complex $L^2$ ball this is a uniform contraction in bounded functions with $\|B\|_\infty\le C\|V_J\|_2/\sqrt n$: use Cauchy–Schwarz for $V_J$ and the $L^1$ exponential kernel for the square. It gives $B=0$ past five and depends holomorphically on the control. On $[1,4]$ it obeys $B'=(-2r_n-B)B$, so $|B(1)|\le |B(4)|\exp[-3(\sqrt2 n-\|B\|_\infty)]$ since $r_n\le-n/\sqrt2$. Recover $R_n=W_n\exp(\int_1^t B)$ on $[1,\infty)$; this is indeed the nonzero decaying solution with the chosen orientation and normalization.

On $[b,1]$ there is no added potential. The normalized phase vector $(U,U'/n)$ propagates backwards with matrix norm at most $n$ because $|q_0|\le1$. At $1$ the difference in this vector is $(0,W_n(1)B(1)/n)$ with $|W_n(1)|$ at most a fixed polynomial in $n$ by the explicit Hermite bound on compact intervals. Therefore
$$
 |R_n(b)-W_n(b)|+|R_n'(b)-W_n'(b)|/n
 \le C(1+n)^k e^{-3n}\|V_J\|_2
$$
for some fixed $k$. This suppression uses the positive-side window far from the turning circle only for the spectral argument; the metric and all displacement equations are the actual ones.

The Wronskian with the unperturbed right state gives the identity
$$
 [L_n W_n'-L_n'W_n]_{b}=\int_I V L_n W_n.
$$
The difference between this row and $F_n$ is bounded by $C(1+n)^{k+1}e^{-3n}\|V_J\|_2$. Thus the nonlinear left error after subtracting $\int_I V W_n^2$ has absolute value at most $C\|V_I\|_2^2/n$. The right error is exponentially summable. Together with the centered linear-moment bound this proves that the displayed map has values in $\ell^2$, locally bounded also on complex balls. Each coordinate is holomorphic there. The local bounds and testing against finite sequences, followed by density and the Cauchy formula on complex lines, give holomorphy into $\ell^2$ itself. The slope row is analytic by its elementary ODE and $-h'(\infty)=\int Vh$.

At zero, the derivative of $F_n$ is exactly $\int_{I\cup J} V W_n^2$. The left contribution follows from the first Wronskian identity. For the right contribution use $[W_nR_n'-W_n'R_n]_b=\int_J V W_n R_n$; the sign follows by integrating the derivative $-VW_nR_n$ to infinity. Thus the derivative of the full chart is the onto Hilbert map with bounded right inverse in the radial moment theorem. Restricted to the orthogonal complement of its kernel it is an isomorphism. The ordinary Banach-space inverse function theorem on that complement proves the local right inverse and the claimed exact choices. At $F_n=0$ the even left and decaying right solutions are proportional and the full meridian mode exists; at $F_n\ne0$ it does not.

The chart treats the genuine shooting equations for the linearized infinitesimal embedding operator about an *arbitrarily varied rotational metric*. It does not assert that the nonlinear embedding equations reduce to these scalar spectral rows, or that detached polar and waist pieces have matched their full Cauchy data at a finite nonaxisymmetric amplitude.


## Exact physical scope

The construction uses the physical identities $r=h/w$, $y'=w^{-2}$ and $r_{yy}/r=q_0w^4$. The compact $L^2$ potential cancels from the last coefficient, which supplies the claimed interior metric regularity. On the exact slope level, the positive constant tails of $h$ preserve the two flat $C^2$ poles. The positive-side Riccati estimate treats the full actual decay solution and its normalization; it is not a numerical truncation at a finite mode or a freely chosen polar boundary condition.

The finite-codimensional part of the moment map is eliminated by analytic independence on the second, positive-curvature window. This proves existence of a bounded inverse but does not supply a useful numerical bound on it. A completed nonlinear stationary immersion, its constant-curvature grip arcs, and its own finite geometric margins remain to be constructed.

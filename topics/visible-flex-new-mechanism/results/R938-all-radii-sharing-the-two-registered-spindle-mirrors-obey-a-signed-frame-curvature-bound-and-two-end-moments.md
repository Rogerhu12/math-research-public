# A signed bound on positive curvature and two endpoint moments for every radius sharing the two spindle mirrors

**分类**　已证必要条件，并严格排除一个整段的正曲率。对象为 #47234428119 的两条固定空间镜线（`new-mirrors-on-the-same-rational-radius.npz`，SHA-256 `24607d2200f6386c25d674f78b8e094855a61c868b891e9fee205f6d5a3eb45c`），其有号物理弧长、原端架与极点高度保持不动。中间允许任意正的 $C^2$ 共同半径函数 $p(s)$。原备案半径已由[联合端架的有向计算](R938-the-joint-normal-and-tangent-frame-of-the-paid-spindle-mirrors-excludes-the-first-closed-radius.md)排除。下面的首段结论覆盖所有这样的半径。末端双矩给额外的全区间判据；当前没有以该判据宣布其余所有半径均被排除。

Write $p_0,v_0,p_1,v_1$ for the two fixed endpoint radii and derivatives in $g=ds^2+p(s)^2du^2$, $0\leq s\leq L$. Work in a positive spherical quadrant of the physical layout. The two mirror positions are $Q_0=(r_0,0,z_0)$ and $Q_1=(0,r_1,z_1)$. With the common outward orientation the normals are $N_0=(\cos\theta_0,0,-\sin\theta_0)$ and $N_1=(0,\cos\theta_1,-\sin\theta_1)$. These signs are fixed by the incoming two frames. The signed mirror turn is $f_i=\theta_i'$ and equals $\mathrm{II}(X_s,X_s)$ with this convention. Across either ambient reflection the transverse direction reverses, hence the mixed shape coefficient is zero on both mirrors. For a hard curvature budget $\max|\kappa_i|\leq B$, every candidate radius therefore satisfies
$$
 |p''|\leq p\, h(s),\qquad h(s)=\min\{B^2,B|f_0(s)|,B|f_1(s)|\}.
$$
On $K=-p''/p>0$ the entire connected latitude has a definite second form of constant sign. In particular $f_0 f_1>0$ and its sign is $\sigma=\operatorname{sgn} f_0=\operatorname{sgn} f_1$.

## A bound that uses both normals and the true spatial chord

Put $D=Q_1-Q_0$, $\Delta N=N_1-N_0$, and $l=\pi p/2$. Along the entire arc parametrize by its true arclength $y$ and use $e=X_u/p$, $T=X_s$, $N=e\times T$. Then $\int e\,dy=D$, and $N_y=-\ell e-mT$. The shape disk for $K>0$ gives $(\ell-\sigma(B+K/B)/2)^2+m^2\leq (B-K/B)^2/4$. Integrating the corresponding vector of length at most $(B-K/B)/2$ gives, for every spatial unit vector $a$,
$$
 K(l+\sigma a\cdot D)\ \leq\ B^2(l-\sigma a\cdot D)-2B\,a\cdot\Delta N. \tag{1}
$$
It is valid without dividing by a small denominator. When $l>|D|$ division is legitimate for every $a$. Increasing $l$ by any nonnegative amount preserves the inequality since $K\leq B^2$. Thus a certified *upper* bound on $p$ can be used on the right of the original ball inequality, or in both occurrences of $l$ in (1). For each certified direction use the positive part of the resulting upper bound on $K$ to obtain a restriction on $\max(K,0)$ even at points where the curvature sign was unknown. Intersect with $h(s)$. Taking $a=-e_x$ and $\sigma=+1$ gives the particularly simple necessary inequality
$$
 (B-K/B)l \ \geq\ 2\cos\theta_0+(B+K/B)r_0 .\tag{2}
$$

For this input $H>1.206$, so a closed sphere meeting the requested reach-to-diameter ratio has $B\leq 10/(2H)<4.146$. It suffices to test $B=4.146$. The left frames and the exact stored generator give $p_0<.820$, $|v_0|<.039$, $r_0(0)>1.1106$, and $|\theta_0(0)|<.014$. These loose inequalities use the recorded finite, registered mirror curves. Their definitions fix their initial point and angle as exact binary inputs. With $L=.885$ (the recorded binary64 value differs from this decimal by less than $10^{-15}$), the first common positive turn chamber ends at $s=.008L<.0071$. For $s$ in that chamber $r_0(s)>1.1106-.0071$, and $|\theta_0(s)|<.014+4.146\cdot.0071<.044$. The differential inequality $p''\leq B^2p$ gives
$$
 p(s)\leq p_0\cosh(Bs)+(v_0/B)\sinh(Bs)<.821 .
$$
Indeed the difference from the homogeneous solution is the integral of $(p''-B^2p)\sinh(B(s-t))/B$ with nonnegative kernel. For $K>0$, (2) would now require $\pi(.821)/2>1.1106-.0071+2(1-.044^2/2)/4.146$. The left side is below $1.291$, the right side above $1.584$. This contradiction excludes positive $K$ anywhere in the entire first chamber, for **every** admissible $p$. The long turn is then negative while the short turn remains positive until $.31L$, so $p''\geq0$ throughout $[0,.31L]$ by continuity. The later mixed-sign chamber is handled in the same way. In particular on the first interval every proposed radius must have $v(s)\geq v_0$ and $p(s)\geq p_0+s v_0$.

## Two endpoint moments, without a choice of radial basis

Suppose a partition has provided outward bounds $0<p(s)\leq U(s)$ and $\underline a(s)\leq p''(s)\leq\overline a(s)$. One initial upper envelope is the lesser of the homogeneous comparison above and the same formula propagated from the right with initial pair $(p_1,-v_1)$. Tighter envelopes can be obtained by applying the same comparison cell by cell with the cell upper bound on $h(s)$ and nonnegative forward fundamental matrix; derivative upper bounds propagate as well. On a mixed-sign or excluded-positive-K cell take $\underline a=0$. Where positive $K$ is possible use (1) and the shape bound to take
$$
 \underline a=-U\max(0,K_{\mathrm{upper}}),\qquad \overline a=U h_{\mathrm{upper}} .
$$
A further safe tightening uses both boundary conditions. Forward integration of $\overline a$ and backward integration of $\overline a$ give two upper bounds on $p(s)$; the backward formula is $p_1-(L-s)v_1+\int_s^L(t-s)\overline a(t)\,dt$. Repeated tightening with a finite number of passes preserves inclusion.

Set $m_0=v_1-v_0$ and $m_1=p_1-p_0-Lv_0$. For every pair of real numbers $(c_0,c_1)$ let $w(t)=c_0+c_1(L-t)$, $w_+=\max(w,0)$, $w_-=\min(w,0)$. Integrating $p''$ once and twice yields
$$
 \int_0^L (w_+\underline a+w_-\overline a)\,dt
 \ \leq\ c_0m_0+c_1m_1\
 \leq\ \int_0^L (w_+\overline a+w_-\underline a)\,dt .\tag{3}
$$
For piecewise constant bounds these endpoints need only integrals of affine functions split at one possible zero. For bounded measurable box constraints (3) in every direction is also sufficient for the two *linear moments*: the range of $a\mapsto(\int a,\int (L-t)a)$ on the order interval is a compact convex set in two dimensions by weak-star compactness, and the displayed bounds are its support functions. This latter assertion concerns only the order interval and the two moments. Satisfying it leaves the pointwise nonlinear frame tests, the actual continuous profile, and the whole immersion to be solved.

A single certified violation of (3), with cell bounds valid for all radii, excludes the two specified physical mirrors for every possible radial spline or smooth radius. A failed finite working linear program on fixed nodes provides no such conclusion. The criterion uses geometric endpoint data and physical turn functions for these two curves; it requires neither a new reconstruction of the shoulder and caps nor a two-dimensional position fit.

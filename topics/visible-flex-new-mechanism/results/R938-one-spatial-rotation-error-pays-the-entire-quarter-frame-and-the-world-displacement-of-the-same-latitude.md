# One angular-velocity error pays the endpoint frame and the spatial chord of the same latitude

**分类**　已证条件必要门。在同一条真材料纬弧上，两个端架与两端位置受同一个法架演化约束。把两侧发展到中点，得到三个端架列和一个平移列的单个谱不等式。该门适用于任意有向正交端架，直接从 $SO(3)$ 计算，无须选择四元数的双覆盖号。已知的有标号 Spin 条件和两端短弦条件可以同时保留。

Fix a material angular interval $[0,\alpha]$ and write $h=\alpha/2$. Let $F=[e,T,N]\in SO(3)$, with $e=X_u/p$, $T=X_s$, $N=e\times T$, and let $e_1=(1,0,0)$ denote a body vector. Set $D=X(\alpha)-X(0)$ and $F_i=F(i\alpha)$ for $i=0,1$. A sufficiently regular spatial latitude satisfies
$$
 X_u=p F e_1,\qquad F_u=F[\Omega+\delta(u)]_\times,\quad |\delta(u)|\le b .
$$
Here $[v]_\times x=v\times x$, $\Omega\perp e_1$ is constant on the arc and $p>0$. For $C^2$ isometric immersions of $ds^2+p(s)^2du^2$ this is a direct identity along each latitude. The actual angular velocity in this convention is $(pm,-p\ell,-p')$. On $K>0$ with curvature sign $\sigma$ and principal-value budget $B$, take
$$
 c=\sigma(B+K/B)/2,\qquad \Omega=(0,-pc,-p'),\qquad b=p(B-K/B)/2.
$$
Indeed $(\ell-c)^2+m^2\le ((B-K/B)/2)^2$. On $K\le0$ take $c=0$, $b=pB$, since $\ell^2+m^2\le B^2$. The normal column and tangent column can also be tested against their [pointwise orthogonality and unequal bounds](R938-the-joint-normal-and-tangent-frame-of-the-paid-spindle-mirrors-excludes-the-first-closed-radius.md).

Define $E(t)=\exp(t[\Omega]_\times)$ and $J(t)=\int_0^t E(z)e_1\,dz$ with its signed integration limit. Let
$$
 A=F_1E(-h)-F_0E(h),\qquad C=D-p\{F_0J(h)-F_1J(-h)\}.
$$
Write $\eta=|\Omega|$ and $S=\sin(h\eta)/(h\eta)$, continuously at zero. Set
$$
 k=\frac{1-S}{\eta^2}(\Omega\times e_1),\qquad
 t_*=\frac{\sqrt{1-S^2}}{\eta}.
$$
For $\eta=0$ take $k=0$, $t_*=h/\sqrt3$. Whenever $\alpha>0$, $t_*>0$. The endpoints of this real, registered spatial arc necessarily satisfy
$$
 \boxed{\quad
 \left\|\left[\,A,\ \frac{C+pAk}{p\,t_*}\,\right]\right\|_{\rm op}\ \leq\ \alpha b .
 \quad} \tag{1}
$$
This is one $3\times4$ matrix. A proposed pair of left and right unit singular directions can give a rigorous lower bound after outward evaluation; certified upper bounds certify this necessary test only.

## Derivation from the two physical ends

Variation of constants from the left gives
$$
 F_h-F_0E(h)=\int_0^h F(u)[\delta(u)]_\times E(h-u)\,du .
$$
The corresponding formula from the right has the opposite integral sign. Subtraction gives the integral for $A$ on $0\le u\le\alpha$. Integrating $X_u=pFe_1$ on each half and exchanging the order yields the same formula for $C$ with $pJ(h-u)$ in place of $E(h-u)$. In particular, for any $x\in\mathbb R^3$ and $\mu\in\mathbb R$,
$$
 Ax+\mu C
 =\int_0^\alpha F(u)[\delta(u)]_\times
      \{E(h-u)x+\mu p J(h-u)\}\,du .\tag{2}
$$
Negative $h-u$ in the second half supplies the sign of its chord error. Orthogonality and Cauchy–Schwarz bound the norm by $\alpha b$ times the normalized root mean square of $x+\mu p E(-t)J(t)$ on $-h\le t\le h$.

For $\eta>0$ set $n=(\Omega\times e_1)/\eta$. Then
$$
 E(-t)J(t)=\frac{\sin(\eta t)}{\eta}e_1-\frac{1-\cos(\eta t)}{\eta}n.
$$
Its interval mean is $-k$. Its mean squared length is $2(1-S)/\eta^2$, so its total variance is $(1-S^2)/\eta^2$. Consequently the squared mean of the norm in (2) equals $|x-\mu p k|^2+\mu^2p^2t_*^2$. Replacing $x$ by $x+\mu pk$ proves (1). At $\eta=0$ the relevant vector is $te_1$, giving exactly the stated variance. Before applying Cauchy–Schwarz, (2) also gives a directional refinement by integrating $b|x+\mu p E(-t)J(t)|$ directly. It is exact as an upper bound derived from the angular-velocity budget, without assuming that every allowable angular-velocity field is realized by an immersed cap.

For an unknown positive $K$ at fixed $p,p'$, a physical solution with $K\ge K_0\ge0$ belongs to the same signed angular-velocity disk for $K_0$: the shift of the center has length $p(K-K_0)/(2B)$ and the radius decreases by just this amount. Thus failure of (1) evaluated at $K_0$ rules out every such real solution. This reasoning needs no ordering claim for the four-column matrices themselves. If only a spatial rotation is known, (1) still applies, while a signed quarter test requires a lift fixed by the retained material collars or a separate examination of both lifts. This criterion leaves the full Gauss–Codazzi extension and the reach of a completed sphere open.

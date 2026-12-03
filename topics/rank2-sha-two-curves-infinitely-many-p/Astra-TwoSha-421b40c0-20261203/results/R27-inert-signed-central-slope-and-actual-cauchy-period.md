# R27 — The inert signed central slope is a period integral on the actual first-division fiber

**已证明；中间进展。** Fix a sufficiently large inert rational prime $p$, put $M=p+1$, $e^M=p$ and use either matched pair $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$. Use the actual original and reference marked sections $F_d,F_b$, the signed theta section $F_\theta$ on the reference chart and its common calibration $c_\theta,u$ from [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md), with $u\bar u=\ell$. Signs are those of the one calibrated section. Write $a_0=F_b(0)$, a unit, and $[\,\cdot\,]$ for the Teichmüller lift of a nonzero residue. All objects and constants below are in the same simultaneous marking. If the target is a Frobenius-conjugate marked lift, conjugate $F_\theta,F_b,F_d,c_\theta,\bar u,C$ together, where $C$ is the constant of the original central comparison. The signed roots are rational, and $[\bar u^M]$ has residue $\ell$.

For a raw target section $F$ with $F(0)=0$ in the $a$-chart ($a=b$ or $d$), define
$$
 I_F^{\rm raw}(t)=\int_0^t\frac{F(t')}{(1-z_a(t'))t'U_a(t')}\,dt',
 \qquad I_{*,F}=\frac1M\sum_C I_F^{\rm raw}(t_C),
 \qquad z_a(t)=-27t^2/(4(-a^2)^3).
$$
The integral is the unique locally analytic primitive with value zero at the center. It converges on a disk strictly containing all the actual quotient nodes.

**The signed slope and its arithmetic digit.** Along the original central weights $m=M p^\nu$ all the reference values are nonzero. With the single choice of sign of R23,
$$
 \boxed{\displaystyle
 \lim_{\nu\to\infty}\frac{R^\theta_{M p^\nu}}{p^\nu}
       =-\frac{M c_\theta[\bar u^M]}{a_0}\, I_{*,F_\theta}.}      \tag{1}
$$
In fact for every $j\ge1$ for which addition of $j$ and $pj$ involves no carry in base $p$, the original signed root is defined and rational, and
$$
     v_p(R^\theta_{jM})\ge v_p(j)+1.
$$
If its original first digit vanishes, $R_M^\theta\in p^2\mathbf Z_p$, the bound is $v_p(j)+2$. Moreover the right side of (1), divided by $p$, reduces to $R_M^\theta/p$ modulo $p$. Thus a unit in this divided slope is a sufficient criterion for vanishing of the usual $p$-primary Tate–Shafarevich group by the registered original comparison. The moving-fiber Hecke equation of [R26](R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md) makes $\sum_C I_{F_\theta}^{\rm raw}(\tau_C(w))$ exactly constant, equal to $M I_{*,F_\theta}$.

**The original unsigned section has zero first slope.** In the integral radial coordinate and with the second primitive defined below,
$$
  I_{*,F_d}=0,\qquad
  M J_{*,d}
   = C\,\frac{\ell}{[\ell^M]}\,a_0
       \left(-\frac{M c_\theta[\bar u^M]}{a_0}I_{*,F_\theta}\right)^2.
                                                                    \tag{2}
$$
Since $\bar u^M$ reduces to $u\bar u=\ell$ and $M=p+1\equiv2\bmod(p-1)$, one has $[\bar u^M]=[\ell]$ and $[\ell^M]=[\ell]^2$. All Teichmüller factors in (2) therefore cancel, yielding the simpler exact identity
$$
             J_{*,d}=\frac{C\ell M c_\theta^2}{a_0}\,I_{*,F_\theta}^2 .
$$
This determines the genuine quadratic coefficient of the same unsigned central-weight sequence in terms of the integral in (1). The coefficient concerns the original central Hecke values as weight varies; an identification with the arithmetic-point second moment of the original Robert-unit Mellin transform is a further comparison.

### A radial Laurent moment on the genuine disk

Use the exact integral tame action of [R24](R24-exact-integral-angular-coordinates-and-original-multiplication-matrix.md), and denote its parameter by $Z(t)=t+O(t^2)$ and weight trivialization by $J(t)=1+O(t)$. To avoid confusion with either Weierstrass argument $z_a(t)$, write $x=Z(t)^M/p$. All nodes give one point $x_*=d_0^M$ by $Z(t_C)=d_0 s_C$. The equality $(X/Z)(A_\zeta)=X/Z$ shows that
$$
          \Phi=p X^{-M}=P(x)/x,\qquad P(x)=(Z/X)^M,\quad P(0)=1.
$$
We regard $P$ as a function of $x$, using its tame invariance. On the first disk $U_a$ is a unit and $Z/t$ is a unit, so $Z/X=(Z/t)B_a/U_a$ is analytic there. On a strictly larger closed disk $v(t)\ge\theta$ with $\theta=2/(p^2-1-M)$ the same statements hold for $U_a$ and the coordinate changes (R17–R18). The inverse coordinate $t(Z)$ preserves these disks. Hence $P$ is analytic on an $x$-disk strictly larger than the unit disk, and it has there just one zero, $x_*$, of order $M$. Indeed $B_a$ has exactly the $M$ actual simple zeros upstairs and $Z^M/p$ is unramified near each of them. Under $t=ey$, $Z(ey)/e\equiv y$ and $Z/X\equiv1+c_a y^M$ modulo the maximal ideal, with $c_a=-D_a^2\ne0$. Since the coefficients in $x$ are unramified, this gives
$$
       P\in\mathcal O_K\langle x\rangle,\qquad
       \bar P(x)=(1+c_a x)^M,\qquad \bar x_*=-1/c_a .
$$
For $j\ge1$ put
$$
       B_{a,j}=\operatorname{Res}_{x=0}\Phi^j\,dx/x
                    =[x^j]P(x)^j.
$$
Thus $\bar B_{a,j}=c_a^j\binom{Mj}j$. In particular it is a unit if the addition of $j$ to $pj$ is carry-free, including all $j=p^\nu$.

Let $F^0=J\mathcal P_0(F/J)$ be the exact angular projection from R24. It retains all and only $\kappa_{jM}$ in the formal eigenframe, has the same constant $F(0)$, and is raw integral. The differential
$$
 \omega=F^0 B_a\,d\log X
        =\frac{F^0(t)\,dt}{(1-z_a(t))tU_a(t)}
$$
is invariant under the tame group, since $B_a(A_\zeta)=b_\zeta B_a$ and $F^0(A_\zeta)=F^0/b_\zeta$. It descends to a differential $\omega_x$ with at most a simple pole at $x=0$, residue $F(0)/M$, analytic elsewhere on a disk strictly larger than $|x|\le1$. The unprojected differential satisfies $A_\zeta^*(F B_a\,d\log X)=b_\zeta F(A_\zeta) B_a\,d\log X$. Consequently, when $F(0)=0$, its radial primitive $I(x)=\int_0^x\omega_x$ is the tame average of $I_F^{\rm raw}(t)$ after pullback. In particular $I(x_*)=I_{*,F}$. Termwise integration of an analytic power series is valid on any strictly smaller disk, so these primitives are still analytic on a disk strictly larger than the unit disk.

Formal residue in $X$ gives, with $G_{F,j}=p^j\kappa_{F,jM}$,
$$
 G_{F,j}=\operatorname{Res}_{t=0}\Phi^j\omega
                 = M\operatorname{Res}_{x=0}\Phi^j\omega_x.       \tag{3}
$$
The factor $M$ is the order of vanishing of $Z(t)^M/p$ at $t=0$. All these comparisons are formal coefficient identities at the original center.

### No-carry nonvanishing of the reference

For the reference, the fixed integral series $F_b(ey)B_b(ey)$ reduces to $a_0(1+c_b y^M)$. Express it in the integral inverse of $W=X(ey)/e$. Put $T=W^M$. In the residue series $S=1+c_b y^M$ solves $S=1+c_b T S^M$, $M=p+1$. By formal Lagrange inversion over the integers and reduction,
$$
      \overline{G_{b,j}}=a_0 c_b^j
       \frac{1}{pj+1}\binom{Mj}{j}=\bar a_0\,\bar B_{b,j}.
$$
The reduction on the right uses that $pj+1$ is a unit. Hence at every no-carry index $\kappa_{b,jM}\ne0$ and $L_b(jM)\ne0$. Since $4\mid jM$, the exact signed theta identity R23 applies. The rational squareclass assertion holds on these indices by the same Waldspurger comparison used in [#17 R5](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md) and extended to every nonzero reference in [R25](R25-order-four-theta-germs-and-full-hadamard-squares.md): the rational induced form of weight $2jM+2$ has the same ramified unitary dyadic type since $4\mid jM$, the pairs of fundamental discriminants have ratio $\ell\equiv1\bmod8$, and the required reference denominator has just been proved nonzero. This argument has no upper restriction on $j$ other than its denominator condition. The congruence for the reference also shows that its signed-root ratio is integral whenever $G_{\theta,j}$ is.

### Integrating once without losing the first arithmetic digit

For $F_\theta$, $F_\theta(0)=0$. Set $h=1$, or $h=2$ if $R_M^\theta\in p^2\mathbf Z_p$. On the first scaled disk the projected section $F_\theta^0(ey)$ is divisible coefficientwise by $p^h$. For $h=1$ it is raw integral and starts in degree $M$. For $h=2$, R23 and the reference unit $p\kappa_{b,M}$ show $\kappa_{\theta,M}\in p\mathcal O_K$. In degrees below $2M$ only this one central eigenvector contributes, with rescaling $\kappa_{\theta,M}p\,q(ey)W^M$ integral after division by $p^2$. In every degree $\ge2M$ use raw integrality of the projection.

Write $M\omega_x=H(x)dx/x$, with $H(0)=0$. The factors to pass from $F_\theta^0$ to $H$ in the integral $Z$ coordinate are $(Z/t)\,dt/dZ$ and $1/((1-z_a(t))U_a(t))$. They are integral units on the first disk. Thus $H(x)\in p^h\mathcal O_K\langle x\rangle$. The coefficients $h_k=[x^k]H$ also satisfy $v(h_k)\ge k(1-M\theta)$, since the corresponding $Z$-series with the scaling removed is bounded by one on $v(Z)\ge\theta$: $F_\theta^0$ is raw integral, the parameter factors are units, and the complementary period $U_a$ is a unit there with integral inverse in the scaled Tate algebra. For $k<p$, dividing by $kM$ costs nothing. For $k\ge p$, $k(1-M\theta)-v_p(k)\ge h$ for all sufficiently large $p$ (already $M\theta<1/2$ and $v_p(k)\le k/(p-1)$ suffice). Hence the primitive $I(x)=\sum_{k\ge1}h_k x^k/(kM)$ lies in $p^h\mathcal O_K\langle x\rangle$ too. Since $\Phi,\ x\Phi'$ have integral Laurent expansions of Gauss norm at most one at $|x|=1$, residue integration by parts in (3) gives
$$
 G_{\theta,j}=-jM\operatorname{Res}_{x=0} \Phi^{j-1} I(x)\,d\Phi,
 \qquad v_p(G_{\theta,j})\ge v_p(j)+h.                            \tag{4}
$$
This proves the stated valuation bound for $R^\theta_{jM}=c_\theta\bar u^{jM}G_{\theta,j}/G_{b,j}$ on every no-carry index.

The leading integral digit is explicit. On $t=ey$, $F_\theta^0/p$ reduces to $\bar\kappa_{\theta,M}y^M$, since all higher raw degrees disappear, and the other factors defining $H$ reduce to one. Terms $k\ge p$ in the primitive disappear even after dividing by $pkM$ by the same stronger outer estimate. Therefore $I(x_*)/p\equiv-\bar\kappa_{\theta,M}/(M c_b)\bmod p$. As $G_{b,1}\equiv a_0c_b$ and $[\bar u^M]\equiv\bar u^M$, the right side of (1) divided by $p$ reduces to $R_M^\theta/p$.

### Two residue integrations and the actual slope

The following bounds denoted $O_p(j^k)$ mean an error of valuation at least $k v_p(j)-C_p$, for a constant independent of the positive integer $j$. If $F(0)=0$, consider
$$
     dJ=(I-I_*)d\log\Phi-I_*\,dx/x,\qquad I_*=I(x_*),\quad J(0)=0.
$$
At $x_*$ the zero of $I-I_*$ cancels the simple logarithmic pole of $d\log\Phi$. At zero the residue of $(I-I_*)d\log\Phi$ is $I_*$, so the second term cancels its pole. There are no other zeros or poles of $\Phi$ on a slightly larger disk except these two. Thus $dJ$ is analytic on such a disk and $J$ is analytic on a still slightly smaller disk of radius greater than one. In particular its coefficients on the unit disk have a uniform lower valuation bound. Formal integration by parts and $\operatorname{Res}\Phi^j d\log\Phi=0$ give
$$
  G_{F,j}=-jM I_* B_{a,j}
          +j^2 M\operatorname{Res}_{x=0}\Phi^{j-1}J\,d\Phi
          =-jM I_* B_{a,j}+O_p(j^2).                              \tag{5}
$$
Uniformity uses only Gauss norm at the unit circle, where $P$ and $x\Phi'$ are integral, so $\Phi^{j-1}$ stays bounded for every $j$. No exterior-circle bound exponential in $j$ is used. For the reference subtract $(a_0/M)dx/x$ from $\omega_x$ to obtain an analytic differential; its primitive is bounded on the unit disk. One integration by parts yields
$$
 G_{b,j}=a_0 B_{b,j}+O_p(j).
$$
Along $j=p^\nu$ the $B_{b,j}$ are units, so $G_{\theta,j}/(jG_{b,j})\to-M I_{*,F_\theta}/a_0$. Moreover $\bar u^{M p^\nu}\to[\bar u^M]$, since the residue of $\bar u^M$ belongs to $\mathbf F_p^\times$. This proves (1). Along a moving true fiber, $d I_{F_\theta}^{\rm raw}(\tau_C(w))/dw=-S(\tau_C(w))$ by R26. The trace identity there proves the asserted constancy of the primitive trace.

### The original unsigned central family to second order

In the $d$-chart apply (5) to $F_d$, with its own $\Phi_d,P_d,B_{d,j}$. The two charts are related by $t_d=\ell^3 t_b$. Choose the same $\alpha$ for the integral tame action on both charts, available by congruence at the joint fixed tame level. The identical rational periods after scaling then give $X_d(\ell^3t)=\ell^3 X_b(t)$, $Z_d(\ell^3t)=\ell^3 Z_b(t)$ (use $A_\zeta=X^{-1}(\zeta X)$ and the average defining $Z$). Hence $x_d=\ell^{3M}x_b$, $P_d(x_d)=P_b(x_b)$, $B_{d,j}=\ell^{-3Mj}B_{b,j}$.

At every no-carry index the exact comparison in #17 R5(7), with the just-verified square and nonzero denominator, reads
$$
   G_{d,j}=C\ell^{1-4Mj}(R_{jM}^\theta)^2 G_{b,j}.
$$
For $j=p^\nu$ this shows that $G_{d,j}/B_{d,j}=O_p(j^2)$, in view of (1). Dividing (5) for $F_d$ by $j B_{d,j}$ and passing to the limit, gives $I_{*,F_d}=0$ exactly. With this vanishing the differential defining $J$ simplifies to $dJ=I\,d\log\Phi_d$. Write $J_{*,d}=J(x_*)$. Repeating the two-pole subtraction once for $J$ gives
$$
 G_{d,j}=j^2 M J_{*,d} B_{d,j}+O_p(j^3).
$$
Here the next primitive exists because $(J-J_{*,d})d\log\Phi_d-J_{*,d}\,dx_d/x_d$ is again pole-free on a larger disk. Finally let $j=p^\nu$. The exact central identity above, divided by $j^2 B_{d,j}$, tends to $C\ell [\ell^M]^{-1} a_0$ times the square of (1), proving (2).

Over the complex period chart the raw integrand is $F^{\rm per}(\tau)\,d\tau/(k(0)(\tau-i))$: use $X=Z_{\rm per}/Z_{\rm per}'(0)$, $F B=F^{\rm per}/(k(0)(1-Z_{\rm per}))$ and $Z_{\rm per}=(\tau-i)/(\tau+i)$. Thus the local primitive has the weight-one Cauchy kernel. A logarithm of a rational Mordell–Weil point, an algebraic differential on a fixed Jacobian, or a comparison with the original Robert Mellin measure would require a separate proof.

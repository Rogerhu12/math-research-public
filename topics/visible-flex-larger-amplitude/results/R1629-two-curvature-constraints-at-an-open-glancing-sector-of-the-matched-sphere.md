# R1629. Two curvature constraints at an open glancing sector of the matched sphere

Fix the actual R1594 sphere, its first slope drop, and the broad flat sectors of the R1624 cone in its final support shape. This includes the whole outer folding interval, since those folds do not touch the inner circle. On any one of those open sectors, a one-sided $C^{3,\alpha}$ inner realization, $\alpha>1/2$, having the full outer $C^2$ jet follows a specific sector of a surface of revolution on a smaller lens. Before its material radius reaches $1.241$, its absolute principal curvature exceeds $1.3$. Hence this regularity class cannot complete the prescribed registration with reach $D_0/10$. The question allows strong spatial $C^2$. The argument here uses strictly stronger one-sided regularity at the planar seam. The complete circular flat-disk obstruction at spatial $C^2$ is [R1222](R1222-a-flat-round-cuff-on-a-C2-surface-cannot-be-followed-immediately-by-a-complete-collar-of-strictly-negative-Gaussian-curvature.md). Here only an open arc with its material Cauchy data is planar. At the inward edge the conclusion comes from quantitative uniqueness inside that arc.

Set $a=1.25$, $p_0=(1+(.6/2.0134)^2)^{-1/2}$ and $\nu_0=(.6/2.0134)p_0$. Use inward proper time $t=s(a)-s$ and the original angle $q$. A subscript $t$ means inward differentiation. In the original outward orthonormal frame write $(l,m,n)=(II_{ss},II_{sq}/r,II_{qq}/r^2)$, $p=dr/ds$. Then
$$
 n_t=-(m_q+p(l-n))/r,\qquad m_t=-(l_q-2pm)/r,\qquad ln-m^2=K .
$$
On every closed angular subinterval of the open planar sector the entire second form at $t=0$ vanishes. In the one-sided last part of the real slope drop the functions are smooth and $K=-t^3 k(t)$ with $k(0)>0$. This follows directly from the positive fourth-degree onset in the explicit word below. A reversal of the continuous material normal reverses $l,m,n$ together.

**The boundary trace.** One-sided $C^{3,\alpha}$ gives $C^{1,\alpha}$ second form. The Codazzi equations and the planar jet give $m_t=n_t=0$ at the rim. Write $U=m/t^{3/2}$, $V=n/t^2$ and $L=l/t$. Uniformly on compact subarcs $U\to0$, $L\to l_t(0,q)$, and $LV=U^2-k$. Thus $V$ has fixed sign and $|V|\ge c>0$ on every connected smaller collar. Orient so that $V>0$. Integrating the first Codazzi equation against any compactly supported smooth test function in $q$ gives, in distributions,
$$
 V(t,\cdot)\longrightarrow -\frac{p_0}{2a}l_t(0,\cdot).
$$
Indeed the angular derivative moves onto the test, and $m,n=O(t^{1+\alpha})$ contribute $O(t^\alpha)$ after integration in time and division by $t^2$. Positivity and the uniform lower bound force the continuous $l_t(0,q)$ to be strictly negative and bounded away from zero on smaller subarcs. The Gauss equation now gives uniform convergence $V\to-k(0)/l_t(0,q)$. Comparing the two limits gives $l_t(0,q)=-\sqrt{2ak(0)/p_0}$, constant throughout this sector.

**The reference.** In the actual plane of the rim sector, with center at its developed apex, choose orthonormal axes $e_1,e_2$ and perpendicular $e_3$. On the negative drop take
$$
 X=(r/p_0)\{\cos(p_0q)e_1+\sin(p_0q)e_2\}+Z(s)e_3,\qquad
 Z_s=\pm\sqrt{1-p^2/p_0^2}.
$$
Choose the angular origin and translation at the rim. This has the correct metric, value and full second jet there. Its reference curvatures with the normal chosen for $n_*>0$ are
$$
 n_*=\sqrt{\nu^2-\nu_0^2}/r,\quad m_*=0,\quad l_*=\nu\nu_r/\sqrt{\nu^2-\nu_0^2},\qquad \nu=\sqrt{1-p^2}.
$$
The two signs of $Z_s$ are the two possible physical folds. Put $V_*=n_*/t^2$. It is smooth, positive up to the rim, and has precisely the preceding limit. Pick the physical sign corresponding to the given data.

**Uniqueness at this characteristic edge.** Define $W=(V,U)$ and $F(W)=(U,(U^2-k)/V)$. The equations above imply
$$
 W_t+\frac{1}{r\sqrt t}F(W)_q=
 \left(-\frac{2V+(p/r)(U^2-k)/V}{t}+\frac{pV}{r},
 -\frac{3U}{2t}+\frac{2pU}{r}\right).
$$
For fixed $t$ the entropy $(U^2+k)/(2V)$ has flux $U(U^2-k)/(2V^2)$. Subtract its affine tangent at $(V_*,0)$. The resulting relative entropy and flux are
$$
 E=\frac{U^2+k(1-V/V_*)^2}{2V},\quad
 Q=U\left(\frac{U^2-k}{2V^2}+\frac{k}{2V_*^2}\right).
$$
On a small collar $E$ is comparable with $|V-V_*|^2+U^2$ and $|Q|\le M E$. At fixed $(V-V_*,U)$, explicit $t$ derivatives of $E$ are $O(E)$ since $k,V_*$ are positive smooth. The difference of the two right sides has leading matrix, in these difference coordinates,
$$
 \frac1t\operatorname{diag}\bigl(-2-(p/r)k/V_*^2,-3/2\bigr).
$$
The rest has size $(O(1)+o(1)/t)|(V-V_*,U)|$, uniformly on smaller strips, by the established uniform trace. The Hessian of $E$ at equality is positive diagonal. Multiplying the difference equation by its entropy gradient consequently gives $E_t+Q_q/(r\sqrt t)\le0$ for sufficiently small positive $t$. This uses the exact differential identity for $Q$ and requires no uniform angular bounds for derivatives of the scaled $U,V$. Integrate over an interval whose two ends move inward faster than $M/(r\sqrt t)$. Its energy cannot increase. Sending the initial time to zero gives zero energy, with a loss of angular width only $O(\sqrt t)$. This proves actual equality to the reference on every smaller initial subarc for sufficiently small time.

For $t>0$ the reference has $n_*>0$ and strictly negative $K$. The original two first-order equations in $(n,m)$ are a smooth strictly hyperbolic system there, with speeds $(m\pm\sqrt{-K})/(rn)$ up to an overall orientation sign. Local uniqueness continues equality inside the reference domain of dependence. For an explicit continuation argument choose both lateral boundaries slightly faster inward than the reference characteristic speeds. Along the matched region they are strictly outflow for the difference energy. Local uniqueness and continuity then continue equality to the next short interval. On any compact positive-time reference interval both speeds and the positive symmetrizer are bounded. Only the portion of the reference lens staying inside the known sector is used. Equality of $I,II$ with the same material position and frame then gives equality of the actual immersion there, up to the already selected normal sign.

**The actual material radius and the price.** On $1.241\le r\le a$, set $z=(a-r)/.045$,
$$
 \nu=\nu_0+z^4 B(z),\quad
 B(z)=\frac{.09}{.91}(2.5-3z+z^2)
       \left[\frac{.6r}{\sqrt{1+(.6r)^2}}-\nu_0\right].
$$
Here $0\le z\le .2$. Both factors in $B$ are positive and decreasing. The angular loss of one reference characteristic is
$$
 \int_{1.241}^a \frac1p\sqrt{\frac{-\nu\nu_r}{r(\nu^2-\nu_0^2)}}\,dr
 \le \frac{4\sqrt{.009}}{.95\sqrt{1.241}}<.36 .
$$
The numerator derivative of $\nu-\nu_0$ is bounded in absolute value by $4z^3 B/.045$, and $\nu/(2\nu_0+z^4B)<1$. The true R1624 inner half-window is $\sigma/p_0$ where $\tan\sigma=\tan(.94)/\sqrt{1+A^2}$ and $A<.595$. It exceeds $.65$. The arbitrarily small initial loss in the entropy step and the small strict continuation margins fit inside this actual half-window. Thus the central material generator at $r=1.241$ belongs to the reference lens.

At that point the finite formula gives
$$
 |l_*|=\frac{\nu}{.045}\frac{z(4B+zB')}{\sqrt{B(2\nu_0+z^4B)}}.
$$
Direct squaring gives $.28<\nu_0<.29$ and $.59<.6r/\sqrt{1+(.6r)^2}<.61$ throughout this short interval. At $z=.2$, $.057<B<.064$, since $2.5-3z+z^2=1.94$. On this interval $|B'|<.105$ from $\nu_{\rm par}'(r)\le.6$. Therefore the displayed quantity exceeds $.28\cdot.2(.228-.021)/(.045\sqrt{.064(.58+.2^4\cdot.064)})>1.3$. Any closed $C^2$ embedded completion with reach $\ge D_0/10$ must have absolute curvature at most $10/D_0<10/11.386<.879$. This obstruction only uses one inner planar sector. A different placement of its ruling boundaries can shrink the true inner angular window while retaining a larger outer fold.

**The opposite port.** The same R1624 preparation also visits its unbent broad plane at the outer $r=b=2.9561$. For $t=s-s(b)>0$ the actual second slope drop has $K=-k(t)t^3$ with $k(0)>0$. The sign in the first Codazzi equation is now positive. From any open planar arc at that port, the same $C^{3,\alpha}$ trace gives $U\to0$, $LV=U^2-k$, and (after a continuous normal choice) $V\ge c>0$, $L<0$ on smaller positive-time strips. But integrating Codazzi now gives $V\rightharpoonup+p\,l_t(0,q)/(2b)\le0$, contradictory. No curvature threshold is used on this outward port. The obstruction applies at the unbent preparation state. An outgoing angular interval with nonzero second form, or an isolated characteristic direction, has different Cauchy data.

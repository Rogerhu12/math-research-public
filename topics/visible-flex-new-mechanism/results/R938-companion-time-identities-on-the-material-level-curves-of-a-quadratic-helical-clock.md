# Companion-time identities on the material level curves of a quadratic helical clock

Let $M$ be a compact connected surface with positive material metric $g$. On one time edge consider the actual class
$$
 Z(t,p)=\frac{P(s(t,p),p)}{(1+s(t,p)^2)^2}+A(t,p),\qquad
 s(t,p)=t+t(1-t)a(p).
$$
Here $P$ and $A$ are Cartesian polynomials of finite degree in their displayed time variables, with $C^2$ material coefficients; $a$ is $C^2$. In particular $A$ can contain the translation-frame correction $t(1-t)aV$ and independent Cartesian time modes. On $0\le t\le1$ one may take $\sup |a|<1$ to keep the physical clock increasing along every material trajectory. The following statements assume exact equality of the first fundamental form with $g$ on a nonempty open time interval. They give no $10^{-6}$ lower bound for an approximate motion.

## One time-independent material immersion at infinity

Divide $P$ in $s$ by $(1+s^2)^2$ and write $P/(1+s^2)^2=L(s,p)+R(s,p)/(1+s^2)^2$ with $\deg_s R\le3$. After substitution, $L(s(t,p),p)+A(t,p)$ is a polynomial in the common real variable $t$. The spatial Gram identity extends to every real $t$ by clearing denominators, since $1+s(t,p)^2$ has no real zeros. Thus for all material labels $p,q$ and real $t$ the physical chord $|Z(t,p)-Z(t,q)|$ is bounded by the intrinsic distance $d_g(p,q)$. At each fixed label $s(t,p)$ tends to infinity in absolute value as $t\to+\infty$, including at a zero of $a$ where $s=t$. The proper remainder tends to zero there. Hence the difference of the two polynomial parts at any $p,q$ stays bounded at infinity. Every positive-power coefficient of that polynomial part is a spatial constant. Subtract one common polynomial translation $C(t)$ and obtain
$$
 Z(t,p)-C(t)=W(s(t,p),p),\qquad
 W(s,p)=X_\infty(p)+\frac{R(s,p)}{(1+s^2)^2}.
$$
All its material coefficients are $C^2$. At any $p$ with $a(p)\ne0$, $W_s=O(|s|^{-2})$ as $|s|\to\infty$ and $d_p s(t,p)=O(t^2)$. Since $|s(t,p)|$ grows quadratically there, $W_s\,d_p s$ tends to zero. The remaining material derivative tends to $dX_\infty$. On the interior of $\{a=0\}$, $d_p s=0$ and the same limit holds. The union of these open sets is dense, so continuity gives $dX_\infty^\top dX_\infty=g$ everywhere. This gives an actual reference immersion of the same metric at infinity. The argument gives no injectivity or reach assertion for that immersion.

## Both inverse times give the same raw transverse geometry

Fix a material point with $a\ne0$ and $da\ne0$. Write $T=d_p W(s,p)$ at fixed $s$ and $b=W_s(s,p)$; $T^\top b$ denotes the one-form $v\mapsto\langle Tv,b\rangle$. For every $s$ on the open side of the quadratic extremum there are two distinct real roots $t_1,t_2$ with this value of $s$. They can lie outside the physical interval; the preceding real rational identity supplies the required equations there. Let $c_i=t_i(1-t_i)=(s-t_i)/a$. The roots have sum $(1+a)/a$ and product $s/a$. In particular
$$
 c_1+c_2=\frac{2s}{a}-\frac{1+a}{a^2},\qquad
 c_1c_2=\frac{s(s-1)}{a^2}.
$$
At each root the tangent map is $T+c_i b\otimes da$. Equality of its two Gram matrices yields
$$
 (T^\top b)\otimes da+da\otimes(T^\top b)
 +(c_1+c_2)|b|^2\,da\otimes da=0 .
$$
Since $da\ne0$, evaluation on a vector annihilated by $da$ and one not annihilated by it, followed by evaluation on that second vector twice, determines $T^\top b$ completely. Substitution in either Gram gives
$$
 T^\top b=|b|^2\left(\frac{1+a}{2a}-s\right)d\log |a|,\qquad
 T^\top T=g+s(s-1)|b|^2\,d\log |a|\otimes d\log |a|.
$$
These identities are rational in $s$ with no real poles. They hold for all real $s$. In particular the two raw end maps at $s=0,1$ have the target metric at this point. At $0<s<1$, the raw relative metric may lose length solely in the covector direction $da$ with the displayed forced coefficient. These identities pertain to $W$ after the common polynomial translation is removed; its raw speed need not equal the speed of the received uncorrected numerator.

Along every regular level curve of $a$ at a nonzero level, the raw trajectory preserves each marked curve's speed and its time velocity is perpendicular to its tangent. In a local level coordinate $v$, differentiating $|W_v|^2=g_{vv}$ in $s$ gives $W_{vs}\cdot W_v=0$. Differentiating $W_s\cdot W_v=0$ in $v$ now gives $W_s\cdot W_{vv}=0$. Thus where the space curve has nonzero curvature its only allowed instantaneous raw motion is in its binormal direction. A compact connected component of a regular level on a closed surface is a closed curve, so the restriction applies along its entire length.

## Regular zero levels have stationary material labels

Multiply the second identity by $a^2$. At a zero $p$ with $da(p)\ne0$, approach through the adjacent nonzero regular levels in a local submersion chart. The spatial derivatives and $W_s$ at fixed $s$ are continuous, hence
$$
 0=s(s-1)|W_s(s,p)|^2\,da(p)\otimes da(p).
$$
This forces $W_s(s,p)=0$ for all $s\ne0,1$ and by continuity also at $0,1$. Every label on this regular zero level is stationary for the translated path. At an open constant-clock patch the time parameter is common, and the additional two-root argument requiring $da\ne0$ makes no claim there. The preceding conditions are directly applicable to actual varying-clock constructions; neither a material clock nor a fitted pointwise tangent frame supplies a full isometric surface by itself.

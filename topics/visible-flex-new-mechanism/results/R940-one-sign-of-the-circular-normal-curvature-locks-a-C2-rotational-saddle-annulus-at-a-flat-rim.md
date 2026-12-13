# One sign of the circular normal curvature locks a C² rotational saddle annulus at a flat rim

**Proved.** Suppose an actual $C^2$ immersion has metric
$$
      du^2+j(u)^2 dx^2,\qquad x\in\mathbb R/(2\pi\mathbb Z),
      \qquad 0\le u<L ,
$$
where $j>0$, $j'(0)=-1$, $j''(0)=0$, $j''>0$ and $|j'|<1$ on $0<u<L$. Take $j$ of class $C^2$ up to zero and $C^3$ in the interior. The lip at zero is a plane circle of radius $j(0)$ with tangent plane that of the circle. One may instead take **any finite sector** $x_1\le x\le x_2$ of this metric with the corresponding circular arc as lip and with $m=h_{ux}=0$ along both lateral edges. This includes two plane mirror edges. Use covariant second form entries $a=h_{uu},m=h_{ux},p=h_{xx}$. Assume only the following additional conditions on a neighborhood of the lip:

* $p$ has one weak sign, with zeros allowed.
* The positive function
$$
       \frac{B}{j},\qquad B=\frac{\sqrt{1-j'^2}}{\sqrt{jj''}}             \tag{1}
$$
is nondecreasing as $u$ increases from the lip.

Then the **entire** annulus or sector is the usual rotational immersion with this metric, up to a single rigid motion and choice of side. In particular if another flat circular rim closes the far end, the two axes coincide. An exact noncoaxial construction using such an annulus must change the sign of $p$ arbitrarily close to its entering rim. If the metric condition holds at both rims, this is necessary at both.

Condition (1) holds for every finite order $j''=u^k f(u)$ with $k>0$, $f$ positive and $C^1$ up to the lip. Indeed $(\log(B/j))'=1/(2u)+O(1)$ by integrating $(1-j'^2)'=-2j'j''$. It holds also for increasing log-concave $j''$ near zero, including $\exp(-1/u^\gamma)$ with $\gamma>0$. In this case $g=-2j'j''$ is log-concave on a sufficiently short interval since $-j'$ is positive concave there. Write
$$
      B^2/j^2=\frac{-2j'}{j^3}\int_0^u \frac{g(u-v)}{g(u)}\,dv .
$$
The prefactor increases near zero, and the integrand at each fixed $v$ is nondecreasing by log-concavity.

There is no spatial frequency restriction or higher jet assumption on the immersion. For a complete annulus with two flat mouths, see also the [normal area rearrangement theorem](R940-two-round-flat-tangent-mouths-force-a-saddle-annulus-to-be-coaxial-by-rearranging-its-normal-area.md), which covers in particular the usual monotone curvature case there without imposing the sign of $p$. The argument here uses only one lip and extends to an open sector of arbitrary angle. We use a pair of signed linear combinations of the second form, preserving estimates even where $p=0$. For comparison, a moving sign in the normal curvature can occur on an open saddle collar, as in the [inward moving radial sectors](R940-an-inward-saddle-annulus-can-change-image-under-a-fixed-flat-circular-rim-by-moving-straight-radial-lines.md).

## 1. A continuous transport inequality

We recall a low regularity detail needed for $C^2$ surfaces. Suppose $Z,v,f$ are continuous on an open time-space rectangle, and
$$
                Z_t+(vZ)_x=f
$$
in distributions. Write $K(Z,f)=\operatorname{sign}(Z) f$ if $Z\ne0$, and $K(0,f)=|f|$. Then in distributions
$$
                |Z|_t+(v|Z|)_x\le K(Z,f).                             \tag{2}
$$
Here is a one-dimensional proof. Given a smooth compactly supported nonnegative test $\phi$, set $I(t)=\int |Z|\phi\,dx$. Between two characteristics $\xi_i'(\tau)=v(\tau,\xi_i(\tau))$ the change of the mass of $Z\phi$ is the integral between them of
$$
                    H=f\phi+Z(\phi_t+v\phi_x).
$$
This follows by smoothing the continuous density, flux and source of the balance law together on a compact subrectangle and passing to the limit in the moving-interval formula. The endpoint terms cancel by the characteristic equations. Only existence of the continuous-speed characteristics is needed.

For small $h>0$, partition an interval containing the spatial support with a fixed margin at $t+h$, and follow all endpoints backwards to $t$, in order. They can be made to coincide after meeting in the backward direction by continuing together. For finitely many endpoints one may also sort a family of backward solutions pointwise since derivatives agree at contacts. Choose the final mesh arbitrarily fine, tending to zero with $h$, so that the sum of absolute terminal masses differs from $I(t+h)$ by $o(h)$. Multiply each balance by the sign of its terminal mass. The initial contribution is at most $I(t)$. The remaining terms are integrals of $H$ times these signs over a partition at each intermediate time.

Each point in an intermediate interval is within the mesh plus $O(h)$ of every point of its terminal interval. Hence where $\phi(t,x)>0$ and $Z(t,x)\ne0$, the signs converge to $\operatorname{sign}Z(t,x)$. At zeros of $Z$ the bound is $|f|\phi$, and where $\phi=0$ its first derivatives vanish as well. By bounded convergence in its upper-limit form, after scaling the time interval to length one,
$$
 \limsup_{h\downarrow0}\frac{I(t+h)-I(t)}h
      \le \int \big[K(Z,f)\phi+|Z|(\phi_t+v\phi_x)\big]\,dx .
$$
The quotients on the left have a common upper bound on the compact time range by the same mass estimate. Integrate in $t$, using the upper-limit form of Fatou's inequality again, to get (2). This avoids differentiating the speed, and applies also with exchanged or reversed coordinate directions.

## 2. Two regular fluxes

Choose the normal so that $p\ge0$ near the lip. Put
$$
 \begin{gathered}
 D=jj'',\qquad p_0=j\sqrt{1-j'^2},\qquad A=\sqrt D/p_0,\qquad
 \alpha=j'/j,\qquad \beta=jj',\qquad b=-\beta A^2,\\
 X_\pm=p_0-p\pm m/A,\qquad F_\pm=m\mp(a/A+\sqrt D).
 \end{gathered}
$$
In the interior all these functions are continuous, and $b>0$ close to the lip. The equations
$$
 ap=m^2-D,\qquad p_u=m_x+\alpha p+\beta a,\qquad m_u=a_x-\alpha m
$$
hold with the differential equations in distributions. For $C^2$ immersions this follows, for example, by smoothing the immersion locally in two derivatives and passing to the limit in Codazzi with the resulting converging connections. Direct substitution, using $p_0'/p_0=\alpha+b$, gives
$$
 \begin{aligned}
 (X_\pm)_u+(F_\pm)_x
    &= f_\pm=\alpha X_\pm + b(p_0+a/A^2)
                         \mp(A'/A+2\alpha)m/A,\\
 p F_\pm&=\pm(\sqrt D\mp m)X_\pm .                                    \tag{3}
 \end{aligned}
$$

The signed absolute-value fluxes $\mathcal F_\pm$ are $\operatorname{sign}(X_\pm) F_\pm$ off the zeros. We claim that they have continuous extensions with
$$
              \partial_u |X_\pm|+\partial_x\mathcal F_\pm
                       \le K(X_\pm,f_\pm).                            \tag{4}
$$
At $p>0$ use (2) with speeds $\pm(\sqrt D\mp m)/p$. Where $X_\pm\ne0$ simply multiply the equation by the locally constant sign. It remains to handle $p=0=X_\pm$. There $m=\mp\sqrt D$, so $\sqrt D\mp m>0$ locally. Use the time direction $\pm x$ and put $Z=\pm F_\pm$ there. By (3),
$$
 X_\pm= v Z,\qquad v=p/(\sqrt D\mp m)\ge0,\qquad
 \partial_{\pm x} Z+\partial_u(v Z)=f_\pm .
$$
Use (2) with these coordinates. Thus the local flux is $\mathcal F_\pm=\pm|F_\pm|$, and the right side can be enlarged to $K(X_\pm,f_\pm)$ since $v\ge0$. These choices agree on overlaps: at $p>0$ a zero of $X_\pm$ gives $F_\pm=0$, and the displayed formula determines the extension at the remaining zeros. This proves the claim locally and hence globally in the open collar.

## 3. The two rates

Write $e=|X_+|+|X_-|$, $E(u)=\int_0^{2\pi} e\,dx$. For a sector integrate over its finite interval instead. At $p>0$ choose signs $\sigma_\pm=\pm1$ giving $K(X_\pm,f_\pm)=\sigma_\pm f_\pm$ and $\sigma_\pm X_\pm=|X_\pm|$. At zeros with $p=0$ use the sharper sign specified below. If the signs are equal to $\sigma$, then
$$
        \sigma(p_0-p)\ge |m|/A,\qquad
        \sigma(p_0+a/A^2)\le0.                                       \tag{5}
$$
For the second inequality at $p>0$ multiply by $p$ and use
$$
 p(p_0+a/A^2)=p_0(p-p_0)+m^2/A^2 .
$$
If $\sigma=+1$, use $m^2/A^2\le(p_0-p)^2$ and $0<p\le p_0$. If $\sigma=-1$, use $p\ge p_0$.

There is a qualification at $p=0$ in applying (5). One of the $X_\pm$ is then zero and its sign must be taken from the actual flux equation in the exchanged direction. For example at $m=\sqrt D$ one has $X_+=2p_0$, $X_-=0$, $F_-=A(p_0+a/A^2)+\sqrt D$. The sign furnished for the minus equation in the exchanged direction, whenever $F_-\ne0$, is $\operatorname{sign}(-F_-)$. For $m=-\sqrt D$ the sign for the zero component is likewise the sign of $-(2p_0+a/A^2)$. If it is positive, or if the exchanged flux is zero, then $p_0+a/A^2<0$. Otherwise the two signs are opposite. Thus at $p=0$ one uses the **sharper right side** $K(\pm F_\pm,f_\pm)$ for the zero component in the exchanged chart of Section 2, and (5) still holds when the selected signs coincide. This sharper choice is consistent with all the open nonzero and positive-$p$ charts, so the local inequalities combine with these right sides.

For equal signs the sum of the two sources after multiplication is at most $\alpha e$ by (5). For opposite signs, $e=2|m|/A$ and the source sum is exactly
$$
              (-\alpha-A'/A)e=(B'/B)e.                               \tag{6}
$$
In particular with $B'/B\ge\alpha$ the integrated inequalities over the circle are
$$
 \begin{aligned}
  E' &\le (B'/B)E,\\
  E' &\le \alpha E+2(B'/B-\alpha)j B\int_0^{2\pi}|m|\,dx .
 \end{aligned}                                                       \tag{7}
$$
These same inequalities hold on the sector because the sum of the two absolute-value fluxes is zero along either lateral edge. Indeed $m=0$ forces $p\ne0$ there by Gauss, the two $X_\pm$ are equal and the two $F_\pm$ are opposite. At a zero of $X_\pm$ both fluxes vanish. Integration of (4) up to an edge follows by compact interior cutoffs and continuity of the fluxes. All angular integrals in (7) and below then use the sector interval.

The first inequality alone does not determine the limiting normalized error at the lip. The second uses the fact that the potentially larger rate acts only on the mixed component.

The lip has $p=m=0$ and $B/j$ is bounded toward it by monotonicity. Thus $E\to0$ by continuity of the second form, $p_0\to0$ and $1/A=j B$. Integrating the second inequality in (7) from the lip gives
$$
 \frac{E(u)}{j(u)}
 \le 2\sup_{0<s<u}\int |m(s,x)|\,dx\,
           \int_0^u j(s)(B/j)'(s)\,ds=o(B(u)/j(u)).
$$
The first inequality then shows that $E/B$ is nonincreasing from zero. The distributional inequalities suffice since $E$ is continuous and the integrating factors are smooth enough on compact interior intervals. This proves $m=0,\ p=p_0$, hence $a=-D/p_0$ throughout the collar.

The calculation also gives a boundary estimate for sectors without the condition $m=0$ on the edges. On any initial collar with $p\ge0$, (1) nondecreasing and $j'<0$, write $\mathcal F=\mathcal F_++\mathcal F_-$ and $G(u)=(\mathcal F(u,x_1)-\mathcal F(u,x_2))_+$. If $G/B$ is integrable at zero, then
$
                      E(u)\le B(u)\int_0^u G(s)/B(s)\,ds .
$
Indeed add $G$ to both right sides in (7). The extra term in the estimate on $E/j$ is $\int_0^u G/j\le (B/j)(u)\int_0^u G/B$ by monotonicity. Thus $E/B$ still tends to zero, and integrating the first inequality gives the bound. In particular zero incoming absolute-value flux suffices for the collar.

Return now to the closed circle or the two specified lateral edges. At any interior endpoint of this agreement $p_0>0$. In a small continuation neighborhood $p$ stays positive and $a=(m^2-D)/p$. Equations (3)–(4) give $E'\le C E$ there by the local Lipschitz bound of the sources in $p,m$ about the reference values. No sign of $b$ or monotonicity of (1) is required there. Thus agreement continues through $0<u<L$. The two forms are exactly those of the rotational immersion of radius $j$ with height derivative of magnitude $\sqrt{1-j'^2}$. The moving frame equations identify the immersion by one rigid motion on the connected domain, proving the assertion.

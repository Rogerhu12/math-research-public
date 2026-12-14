# An integrated mirror height test before solving the positive cap

**Proved.** There is a test involving only the waist-to-shoulder data and the diameter budget. It applies even when negative curvature has grown rapidly and the long mirror alone has enough inclination to return. It uses a Codazzi integral for the *whole angle range*, in addition to the ordinary position and angle conditions on the two mirrors.

Use a smooth metric $dy^2+P(y)^2d\theta^2$ on the sphere, with the three reflections realized by an embedded $C^2$ sphere. The planar waist is $y=0$, the upper pole $y=b$. The spatial axes at $\theta=0,\pi/2$ are called short and long. We use $a,m,n$ for the normal differential in the unit parallel and north frames, in this order. In the two upper mirror half planes let $x_i,z_i$ be radius and height measured from the waist center, $i=s,l$, and take
$$
 (x_i',z_i')=(\sin\alpha_i,\cos\alpha_i),\quad \alpha_i'=-n_i,\qquad
 \alpha_i(0)=0,\quad\alpha_i(b)=-\pi/2.
$$
These are the usual lifted turns with the sign reversed from the [minimum turning angle test](R940-a-minimum-turning-angle-gap-for-a-large-displacement-on-the-planar-waist.md). In particular the full lift at the pole follows from simplicity and the two reflections of the closed plane meridian.

Choose a cut $c$ in a positive collar where $a>0$, $m\ge0$ throughout the first quadrant and $m$ is not identically zero there. Require $K=-P''/P>0$ from the cut to and including the pole. The same test works by limits at the beginning of such a collar when the signs hold on cuts tending to the beginning. Let
$$
 X_i=x_i(c),\quad Z_i=z_i(c),\quad P_c=P(c),\quad p=P'(c),\quad
 \epsilon_i=\alpha_i(c),\quad d=\arcsin p-\epsilon_l.
$$
Assume $0\le p<1$, $0\le\epsilon_l<\pi/2$, and $\epsilon_s+\arcsin p\le\pi$. Let $H_*$ bound the pole height from above, for instance half the diameter. Define
$$
 B=Z_l-Z_s-\int_0^c P'(\alpha_s-\alpha_l)\,dy,\qquad
 W=X_l+\frac{1+\sin\epsilon_l}{\cos\epsilon_l}(H_*-Z_l).
$$
Then $d>0$, $X_s\le P_c<X_l$ and
$$
 \boxed{\displaystyle
 B+\frac{(P_c-X_s)^2}{2W}\ \le\
 \frac{\sin d-d\cos d}{1-\cos d}(X_l-P_c)
 \ \le\ \frac{2d}{3}(X_l-P_c).}                                      \tag{1}
$$
No bound on $K'$ or on the acceleration at the waist is needed.

## 1. A common integral from the two angle directions

The Codazzi identity $(P^2m)_y=P n_\theta$ and the zero mixed term at the waist give
$$
                  \int_0^b P n(\theta,y)\,dy=\text{constant in }\theta .
$$
The upper boundary term vanishes because $m$ stays bounded at the pole. For $C^2$ immersions Codazzi holds distributionally by commuting the frame derivatives, or by local smooth approximation, with convergence of the frame and its first derivatives. Testing against a smooth function of $\theta$ gives the integration formula with continuous endpoint terms, first on a subinterval and then by passage to the ends. The integral is continuous in $\theta$. Subtraction on the two mirrors and integration by parts imply
$$
 \int_0^b P'(\alpha_s-\alpha_l)\,dy=0.
$$
Their pole heights agree. Thus
$$
 B=\int_c^b\left[\cos\alpha_s-\cos\alpha_l+P'(\alpha_s-\alpha_l)\right]dy.       \tag{2}
$$

## 2. Comparison with the radial metric on the whole cap

By the [one-sign theorem](R940-a-one-sign-mixed-curvature-forces-the-mirror-order-on-the-entire-positive-cap.md), the cap is smooth off the cut, with $m>0$ in the open quadrant. Its scalar elliptic equation for $P^2m$ and the boundary point lemma give $m_\theta>0$ at the short mirror, $m_\theta<0$ at the long one, at every interior latitude. Put $E_i=(Pa_i)^2+P'^2$. On either mirror
$$
 E_i'=2P a_i m_\theta(\theta_i,y)
$$
by $(Pa)_y=m_\theta+P'n$, $a_i n_i=K$. Both $E_i$ tend to $1$ at the pole, so $E_l>1>E_s$. Since $P'$ strictly decreases to $-1$, the reference angle $A=\arcsin P'$ satisfies
$$
             n_l < -A'=\frac{-P''}{\sqrt{1-P'^2}} < n_s.
$$
Integration to the pole gives $\alpha_l<A<\alpha_s$, with $0<A-\alpha_l\le d$ throughout the open cap. In particular $-\pi/2\le\alpha_l\le\epsilon_l$. The assumption at the short mirror ensures $\alpha_s\le\pi-A$ and therefore
$$
             \sin\alpha_l\le\sin A\le\sin\alpha_s .
$$
Integrating yields the radius comparisons. For the length, $1+\sin u\le \frac{1+\sin\epsilon_l}{\cos\epsilon_l}\cos u$ when $-\pi/2\le u\le\epsilon_l$. Integrate on the long mirror to obtain $b-c\le W$.

## 3. Two sharp pointwise costs

For each latitude use $f(u)=\cos A-\cos u+(A-u)\sin A$. Then (2) is the integral of $f(\alpha_l)-f(\alpha_s)$. On $[A,\alpha_s]$ the function $\sin u-\sin A$ is nonnegative and has Lipschitz constant at most one. Its integral is at least half the square of its final value, by the triangle under its graph at the right endpoint. Thus
$$
 \int_c^b f(\alpha_s)\,dy\ \ge\ \frac12\int_c^b(\sin\alpha_s-\sin A)^2\,dy
                      \ \ge\ \frac{(P_c-X_s)^2}{2W}.
$$
Put $h=A-\alpha_l$. The other pointwise ratio is
$$
 \frac{f(\alpha_l)}{\sin A-\sin\alpha_l}
 =\frac{\int_0^h t\cos(\alpha_l+t)\,dt}{\int_0^h\cos(\alpha_l+t)\,dt}.
$$
The mean here is at most the mean with weight $\sin t$, since the ratio $\cos(\alpha_l+t)/\sin t$ is nonincreasing. This comparison follows by expanding the double integral of the product of the two opposite-signed differences, of $t$ and of the ratio. The mean with weight $\sin t$ increases with the upper limit $h$, and is at most $2h/3$ by the same comparison with weight $t$. Evaluating at $h=d$ and integrating proves (1).

## 4. A range of high-inclination inputs that still fail

For example, let $H_*=5$. No cap as above exists for any cut data in the following box:
$$
 \begin{gathered}
 3.30\le P_c\le3.35,\quad .46\le p\le.49,\quad
 4.30\le X_l\le4.34,\quad X_s\le2.25,\\
 1.57\le Z_l\le1.60,\quad .15\le\epsilon_l\le.17,\quad
 1.40\le\epsilon_s\le1.60,\quad B\ge.24 .
 \end{gathered}
$$
Indeed $\arcsin(.49)<.513$, $W<8.46$, so the first expression in (1) exceeds $.305$, while the last is at most $2(.363)(1.04)/3<.252$. The elementary long-mirror return inequality $X_l\cos d-(5-Z_l)\sin d\le P_c$ is satisfied throughout the box. In fact $d>.307$ and the left side is less than $3.12$. That earlier inequality follows by integrating $\sin A\le\sin(\alpha_l+d)$.

The [whole-belt computation](../notes/R940-increasing-negative-curvature-across-a-whole-waist-before-the-cap-test.md) motivates this box. Membership of an exact development in this box is not asserted. Formula (1) and the exclusion for every exact input in the box are independent of the computation. Changes of shear sign, additional negative regions and other amplitude witnesses remain open.

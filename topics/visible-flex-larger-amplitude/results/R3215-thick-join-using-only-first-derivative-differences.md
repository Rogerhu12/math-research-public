# R3215. Join thick positions using only the size and first derivative of the change

Let $A,B$ be $C^2$ embeddings of the same marked sphere. Both images have reach at least $R=1/3.0238$. Suppose the following bounds hold for a single material metric, all material points and all its unit vectors $v$.
$$
 |B-A|\le35\cdot10^{-6},\qquad |d(B-A)v|\le .0005,
 \qquad .99999<|dA v|,|dB v|<1.00001 .
$$
Then there is a path $P_s$ from $A$ to $B$, continuous in spatial $C^2$, whose reach exceeds $1/3.023801$ throughout. For the straight material chord $C_s=(1-s)A+sB$ and $w=s(1-s)$,
$$
 |P_s-C_s|< 1.95\cdot10^{-8}w,\qquad
 10^9\big||dP_sv|^2-|dC_sv|^2\big|<132w
$$
for $0<s<1$. At the two ends both differences vanish. In particular the extra price is below $33$ ppb and its entire dependence on $s$ is available when centering the variance. This transfer requires no bound on the second derivative of the **difference**.

**Signed distance level.** Choose compatible normal orientations from the material parameterization, and let $\rho_A,\rho_B$ be the corresponding signed distances. The endpoint normals at the same material point differ by less than $.000501$. Indeed along the straight chord the singular value in the material metric stays above $.99949$, so differentiation of the two normal equations bounds the normal speed by $.0005/.99949$. Form
$$
 H=(1-s)\rho_A+s\rho_B.
$$
The signed distances are $C^2$ on their open $R$-tubes and their gradients have derivative norm below $3.025$ at distance below $.00004$, by R3030. Throughout the ball of radius $6\cdot10^{-9}$ at $C=C_s(p)$ the two gradients differ by less than $.000608$, using the two straight segments to $A(p)$ and $B(p)$. Consequently $|\nabla H|>.99999995$.

For a smooth ray field take $N$ to be $\nabla H$ convolved in space with a nonnegative smooth unit-mass kernel supported on a ball of radius $10^{-10}$. Locally $|N|\le1$, $\|DN\|<3.025$ and $|N-\nabla H|<4\cdot10^{-10}$. Taylor expansion from the two endpoints gives
$$
 |H(C)|\le w\left(|n_A-n_B|\,|B-A|+\tfrac{3.025}{2}|B-A|^2\right)
 <1.94\cdot10^{-8}w .
$$
Define $P=C+hN(C)$ by $H(P)=0$. Along this ray for $|h|<6\cdot10^{-9}$ the scalar derivative exceeds $.9999998$, giving a unique small $h$ and the stated position bound. This is a $C^2$ construction in space, with both spatial derivatives continuous as $s$ varies by implicit differentiation.

**Price.** Put $c=dC v$, $b=c+hDN(C)c$ and $\nu=\nabla H(P)$. The weighted cancellation of the endpoint normal equations gives
$$
 |\nabla H(C)\cdot c|
 \le w\left(.000501\cdot .0005+2(3.025)(35\cdot10^{-6})1.00001\right).
$$
Thus $|b-c|<5.91\cdot10^{-8}w$, $|\nu\cdot b|<.000213w$, and $|N(C)-\nu|<1.6\cdot10^{-8}$. Differentiating $H(P)=0$ gives
$$
 dP v=b-N(C)\frac{\nu\cdot b}{\nu\cdot N(C)}.
$$
Its difference from the orthogonal projection of $b$ to $\nu^\perp$ has norm below $1.7\cdot10^{-8}(.000213)w$, by projecting $N(C)$ onto this plane. The orthogonal projection loses at most $(.000214w)^2$ in squared length. Combining with $|b-c|$ and $w\le1/4$ proves the price and immersion.

**Injectivity and global reach.** The nearest projection of $P$ to the $A$ image has normal there within $.001$ of the direction $\nu/|\nu|$, by the gradient estimates. Hence this projection composed with $P$ is a local diffeomorphism to the sphere. It is a covering by compactness, and is one-to-one since the target is simply connected. Thus $P$ is embedded.

For two image points $x,y$ put $z=y-x$. For either signed distance $f$ and $\epsilon=\pm1$ one has
$$
 \epsilon \big(\nabla f(x)\cdot z-f(y)+f(x)\big)
 \le \frac{|z|^2}{2(R-\epsilon f(x))}.
$$
Indeed the center $x+(\epsilon R-f(x))\nabla f(x)$ has signed distance $\epsilon R$ by the reach bound, taking the limit from smaller radii. Apply the unit Lipschitz bound there and square, discarding the nonpositive term $-(f(y)-f(x))^2$ in the numerator. Average over $A,B$ with weights $1-s,s$. Both $H(x)$ and $H(y)$ vanish. Since $|f(x)|<36\cdot10^{-6}$, the weighted inverse denominators without the factor 2 average to at most
$$
 \frac1R\left(1+\frac{(36\cdot10^{-6}/R)^2}{1-36\cdot10^{-6}/R}\right)
$$
by cancellation of the linear term. Division by $|\nabla H(x)|$ therefore gives
$$
 \left|\frac{\nabla H(x)}{|\nabla H(x)|}\cdot z\right|
 \le\frac{3.0238003}{2}|z|^2 .
$$
The normal two-point criterion for reach now proves the assertion.

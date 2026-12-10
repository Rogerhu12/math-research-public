# How much turning must take place at the same depth on both physical mirrors?

**Proved necessary test.** In the [forced mirror setting](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md), work on a single physical positive cap. Denote common arclength from pole by $s\in[0,L]$, and denote the common angular radius for angle of period $2\pi$ by $J(s)$. Set
$$
 J(0)=0,\quad J'(0)=1,\quad J(L)=J_b,\quad J'(L)=-q,\quad
 M=1+q,\quad F=J_b+qL .
$$
Here $q\ge0$ is the inward radius derivative at the true rim. On axis $i=x,y$ write the tangent from pole to rim as $(\cos\theta_i,-\sin\theta_i)$ in horizontal and upward coordinates; $\theta_i$ increases from zero to $\Theta_i<\pi$. Put $\kappa_i=\theta_i'$. If all principal curvatures are bounded by $1/r$, the **common** turning obeys
$$
 \boxed{\displaystyle
 \int_0^L\min(\kappa_x,\kappa_y)\,ds
 \ \ge\ \frac{r M^2}{F-r^2 M^4/(6F)}.}
 \tag{1}
$$
A nonpositive denominator precludes the cap. This tests actual alignment of curvature, not just the two total turns and equal lengths. The same lower bound holds for the minimum over any family of meridional **normal** curvatures since the determinant bound below is pointwise in every direction. For a scale example, $J_b\le1.013$, $.104\le q\le.106$, $r\ge.29$ and $L\le1.72$ force more than .300 radians of shared turn (use $F\le1.19532$). These are conditional ranges, not an assertion that every completion has this length.

## A self-interaction correction to the first moment

Use $p=KJ=-J''$. Integrating twice gives $\int p=M,\ \int sp=F$, and
$$
 J(s)=s-\int_0^s(s-u)p(u)\,du
 \ \le\ \min(s,J_b+q(L-s))\ \le F/M.
$$
The normal curvature in any direction is at least $rK$. Also $0\le p\le J/r^2\le A:=F/(Mr^2)$. Hence
$$
 \int Jp=F-\int_{u<s}(s-u)p(s)p(u)\,ds\,du
      \le F-\frac{M^3}{6A}.
$$
Indeed the inverse cumulative depth $s(v)$ at mass $v\in(0,M)$ satisfies $s(v)-s(w)\ge(v-w)/A$ for $v>w$. Integrate on the mass triangle. Finally Cauchy–Schwarz gives $\int p/J\ge M^2/\int Jp$, proving (1). There is no division by a zero polar value in the integral: $p/J=K$ in the interior.

## An upper bound using only the rim jets, pole height and length

Here is a finite scalar test for the other side. It applies to each actual cap individually; do not impose an averaged curvature equation on the [average of two supports](R940-two-complete-meridian-lengths-are-linear-in-the-physical-support-of-a-positive-cap-on-the-true-transverse-beta-rim.md). Denote the inward offset endpoints at radius $r$ by $(0,Z)$ at the pole and $(a_i,z_i)$ at the rim. The offset curve has velocity $(1-r\kappa_i)(\cos\theta_i,-\sin\theta_i)$. Thus its nonnegative length element is $du_i=(1-r\kappa_i)ds$ and total length $E_i=L-r\Theta_i$. With downward second coordinate its end displacement is $(a_i,Z-z_i)$.

Take any $0<A_0<B_0<L$. On the long axis put $\omega=\arg(a_x+i(Z-z_x))\in[0,\Theta_x]$ (for a nonzero displacement) and
$$
 \delta_x=E_x-\sqrt{a_x^2+(Z-z_x)^2}=\int(1-\cos(\theta_x-\omega))\,du_x .
$$
Then $\kappa_x$ integrates over $[A_0,B_0]$ to at most $\alpha+\beta$, for
$$
 \alpha=(\omega-\theta_x(A_0))_+,\qquad \beta=(\theta_x(B_0)-\omega)_+ .
$$
If $A_0\ge r\omega$ and $L-B_0\ge r(\Theta_x-\omega)$, their joint cost satisfies
$$
 (A_0-r\omega+r\alpha)(1-\cos\alpha)
 +(L-B_0-r(\Theta_x-\omega)+r\beta)(1-\cos\beta)
 \le\delta_x. \tag{2}
$$
Indeed use just the first and last intervals of $du_x$, whose lengths are $A_0-r\theta_x(A_0)$ and $L-B_0-r(\Theta_x-\theta_x(B_0))$. If either deviation vanishes its cost is zero.

On the short axis write $\Theta=\Theta_y$ and decompose the net offset displacement in the two extreme directions:
$$
 d=(Z-z_y)/\sin\Theta,\qquad c=a_y-d\cos\Theta,\qquad
 \delta_y=c+d-E_y .
$$
At each angle $\theta$ the two coefficients of the unit tangent are $w_0=\sin(\Theta-\theta)/\sin\Theta,\ w_1=\sin\theta/\sin\Theta$. They integrate against $du_y$ to $c,d$. The defect $f=w_0+w_1-1$ is nonnegative with integral $\delta_y$.

The ratio
$$
 g(\theta)=f/w_0=\frac{2\sin(\Theta/2)\sin(\theta/2)}{\cos((\Theta-\theta)/2)}
$$
is increasing (use the continuous endpoint value), and $f/w_1=g(\Theta-\theta)$. The two outer turns $v=\theta_y(A_0)$ and $w=\Theta-\theta_y(B_0)$ satisfy
$$
 \begin{split}
 g(v)\,[c-A_0+rv-\delta_y]_+ &\le\delta_y,\\
 g(w)\,[d-L+B_0+rw-\delta_y]_+ &\le\delta_y .
 \end{split}\tag{3}
$$
For the first inequality the initial interval absorbs at most $A_0-rv+\delta_y$ of $c$, since $w_0\le 1+f$. Beyond it, $f\ge g(v)w_0$. Reverse the argument for the other end. These are separate upper bounds using the same total defect; they are not added as costs.

In particular $\delta_x,\delta_y$ must both be nonnegative. They obey the exact budget
$$
 \delta_x+\delta_y =
 r(\Theta_y-\Theta_x)+a_y+(Z-z_y)\tan(\Theta_y/2)
      -\sqrt{a_x^2+(Z-z_x)^2}.
$$
The common turn on the middle interval is bounded by the long-axis turn there, and on the outer intervals by the short-axis turns there. It follows that
$$
 \frac{r M^2}{F-r^2 M^4/(6F)}
 \le \alpha+\beta+v+w .\tag{4}
$$
All four unknowns range over compact intervals (respectively $[0,\omega]$, $[0,\Theta_x-\omega]$ and twice $[0,\Theta_y]$), and all scalar costs in (2)–(3) are increasing in their own nonnegative variable under the stated cut conditions. Thus (4) can be tested by enclosing one long-axis variable, inverting the other three costs monotonically and using any common cuts, without choosing a curvature profile.

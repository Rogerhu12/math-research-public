# R1623. A spectral balance at a round pole and a required travel length for the strong short waist

**Proved.** Consider the short $c=3.60,\ L=.02$ alternative of [R1383](R1383-a-finite-rotational-sector-reduces-a-macroscopic-movie-to-one-static-closure.md), including its actual cutoff oval. It has the proved macroscopic chord, a thick embedded belt and the rotating sector that would permit a genuine change in the closed image. A radial receiver cannot complete it with tenth-diameter reach if, going from this waist to even **one** regular pole,

* $a=r'^2+Kr^2$ is nondecreasing from the waist to the pole, and
* $a=1$ from $s=b\le .023$ onward.

Here $s$ is arclength, $K$ is intrinsic Gauss curvature and $r$ the circumference divided by $2\pi$. The assertion permits an arbitrary non-axisymmetric isometric embedding of the entire receiving disk, with no half-turn or reflection imposed on it. A constant positive curvature cap in the **metric** need not be an umbilic cap in space. This prohibits a rapid sign transition with a round intrinsic cap; it does not prohibit longer transitions or a meridian with further changes of curvature direction.

The angular mean test in R1379 and the characteristic obstruction in R1380 concern other meridians. Here we use the quadratic Gauss equation together with **all** of the nonzero Codazzi modes; prescribing finitely many linear moments as in R1408 does not give the balance below.

The radial hypotheses are nonempty. In the prescribed belt $r=r_0+(1-\cos(cs))/(2c)$ and $a'=r'r''-rr'''>0$ off the waist. Starting after $.02$, smoothly stop this small positive derivative and add a nonnegative smooth bump of the remaining integral to reach 1 by $.023$. Integrate $r''=(r'^2-a)/r$. During this additional $.003$ one has $r>.85, |r'|<.05$ by the first-exit test with $|r''|<1.83$. The resulting positive radius joins a regular round meridian since $K=(1-r'^2)/r^2$ is then positive and constant. This constructs intrinsic targets, not the desired embedding.

## Exact balance

Use the metric $ds^2+r^2dq^2$, $p=r'$, $K=-r''/r$, and suppose $a=p^2-rr''$ is $C^1$, nondecreasing from $-A<0$ to 1. We assume a regular pole, and that $a$ is identically 1 near it. Use the entries $\ell,m,n$ of the actual second form in the ordered unit frame $\partial_s,r^{-1}\partial_q$. The embedding need only be $C^2$. For a $2\pi$-periodic function let brackets denote normalized integral and hats the complex Fourier coefficients (we write subscripts for the latter). The equations are
$$
 (rn)_s=m_q+p\ell,\qquad (r^2m)_s=r\ell_q,\qquad
 \ell n-m^2=K.
$$
The first two hold distributionally, for instance by smooth local approximation of the immersion in $C^2$ and the divergence form of Codazzi. The pole implies $\langle m\rangle=0$. With $\partial_q^{-1}$ the mean-zero primitive, put
$$
 W=\partial_q^{-1}m,\qquad
 P=r(n-\langle n\rangle)-rp W,\qquad
 V=r^2\langle n^2\rangle+p^2-1 .
$$
Then
$$
 P_k'=(a-k^2)W_k\quad(k\ne0),\qquad
 V'=2\langle P W_{qq}\rangle .
$$
The latter is shorthand for the truncated identity with vanishing integrated error. Indeed take symmetric Fourier sums through index $N$ on any compact interior interval. For $V_N$ formed with $n^{(N)}$, differentiation gives
$$
 V_N'=2\langle P^{(N)} W^{(N)}_{qq}\rangle+
 2rp(\langle n^{(N)}\ell^{(N)}-(m^{(N)})^2\rangle-K).
$$
The second term tends uniformly to zero by compactness in angular $L^2$. No product of a distribution with a merely continuous coefficient is used.

Consequently
$$
 \left(\sum_{0<|k|\le N}\frac{k^2}{k^2-a}|P_k|^2-V_N\right)'
 =
 \sum_{0<|k|\le N}\frac{k^2 a'}{(k^2-a)^2}|P_k|^2+o_N(1).
$$
The error is the negative of the second term above. At $|k|=1$ the quotient is set to zero wherever $a=1$. Indeed $P_{\pm1}$ is constant there, hence zero by the pole. Before the first such point $b_*$,
$|P_{\pm1}(s)|\le (b_*-s)(1-a(s))\sup|W_{\pm1}|$,
so the quotient tends to zero and the derivative contribution is integrable. The truncated error is uniformly bounded up to the pole by a constant times $r|p|$; $P_k\to0$ and $V_N\to0$ there. Integrate first for fixed $N$, then pass to the limit. Monotone convergence applies to the nonnegative sum.

Suppose the waist at $s=0$ is a simple planar geodesic with $p(0)=0$. Then $r_0\langle n\rangle=\pm1$ there by total signed turning (the surface normal in the plane follows the plane normal of the curve with fixed sign). Hence $V(0)=\sum_{k\ne0}|P_k(0)|^2$. The resulting balance is
$$
 \boxed{\displaystyle
 \int_0^b \sum_{k\ne0} \frac{k^2 |P_k(s)|^2}{(k^2-a(s))^2}\,da(s)
   = \sum_{k\ne0}\frac{A}{k^2+A}|P_k(0)|^2 .} \tag{1}
$$
This test uses the actual angular distribution, including all nonconstant frequencies, rather than just the change of the mean angular curvature.

## Length versus the noncircular part of the waist

Suppose only the **initial waist curvature** has period $\pi$. Write
$$
 \beta^2=\sum_{k\ne0}\frac{|P_k(0)|^2}{k^2},\qquad
 \beta_2^2=\sum_{|k|=2}\frac{|P_k(0)|^2}{4}.
$$
Let $B$ be the square root of the right side of (1). On the left restrict to nonzero even $k$ and replace $P_k(s)$ by $P_k(0)$; call the square root of this new expression $F$. Direct integration gives
$$
 F^2=\sum_{k\ne0}\frac{k^2(1+A)}{(k^2-1)(k^2+A)}|P_k(0)|^2,\qquad
 F^2-B^2=\sum_{k\ne0}\frac{|P_k(0)|^2}{k^2-1}
          \ge\beta^2+\beta_2^2/3 ,
$$
where the sums in this display are on nonzero even indices. A necessary condition is
$$
 F-B\le \int_0^b
 \sqrt{\frac{(1-a(s))(4-a(s))}{3}}\,\|m(s,\cdot)\|_{L^2_{\rm av}}\,ds. \tag{2}
$$
Indeed (1) bounds the actual norm on these indices by $B$. Insert $P_k(v)-P_k(0)=\int_0^v(a(s)-k^2)m_k(s)/(ik)\,ds$ and take the integral triangle inequality in the Hilbert norm over $(k,v)$ with measure $da(v)$. For fixed $s$ each multiplier squared integrates from $a(s)$ to 1 to give
$$
 (k^2-a(s))^2\int_{a(s)}^1\frac{dt}{(k^2-t)^2}
     =\frac{(1-a(s))(k^2-a(s))}{k^2-1}.
$$
This is largest at $|k|=2$ on the retained indices. The other modes of the receiving surface can only consume more of the left budget in (1).

## Application to the physical short belt

Here $A=1.8r_0\in(1.546,1.55)$, since $.859<r_0<.8591$. Up to overall sign $P(0)=\phi'-1$ in the notation of R1383. Its frequency-two complex coefficient has magnitude at least $4/9$. In fact the mean of $\cos 2q$ against the normalized weight $w\cos^{16}q$ on a quadrant is at least that against $\cos^{16}q$, since both $w$ and $\cos 2q$ are decreasing. The latter mean is $8/9$ by the power integral recursion, and the weight term in $\phi'$ has mean $1/2$. Thus $\beta\ge\beta_2\ge 4/(9\sqrt2)>.314$.

We have $B\le\sqrt A\,\beta$ and $F\le\sqrt{1+A}\,\beta$ by $(k^2-1)(k^2+A)\ge k^4$ for even $|k|\ge2$. In particular
$$
 F-B\ge \frac{\beta+\beta_2^2/(3\beta)}{\sqrt{1+A}+\sqrt A}
       \ge \frac{4\beta_2}{3(\sqrt{2.55}+\sqrt{1.55})}>.147 .
$$
For half-axis lengths $y\ge z$ we have $y-z>.53295$ by R1383 and $y+z\ge\pi r_0/2$ since both coordinates are monotone along a quadrant. Hence the whole diameter is at least $2y>1.882$; tenth reach implies principal curvatures bounded by $C=5.32$. On the proposed interval $[0,.023]$ the first-exit bounds $r>.857, |p|<.06$ follow from $p'=(p^2-a)/r$, using $|p'|<1.82$ while in this range. Consequently $K=(a-p^2)/r^2>-2.2$.

The mixed entry is bounded by half the principal curvature spread, at most $(C-K/C)/2<2.87$ (maximize the spread at fixed product $K$). Thus the right side of (2) is bounded by
$$
 .023\,(2.87)\sqrt{2.55\cdot5.55/3}<.144 .
$$
This contradicts the strict lower bound. The contradiction is already on a single receiving side. The comparison uses the diameter of the static receiver itself, not an assigned reference radius or a postulated diameter of an appended cap.

For separate full-surface fits with arbitrary smooth polar harmonics, see the [physical computation](../notes/2026-12-10-r1623-global-polar-position-fields.md). Those meshes do not enter (1) or (2).

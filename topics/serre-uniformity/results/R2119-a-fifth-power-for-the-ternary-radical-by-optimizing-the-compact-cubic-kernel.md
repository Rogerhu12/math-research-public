# A fifth power for the ternary radical by optimizing the compact cubic kernel

Use $P,V,T,H=10+VT$ as in [the eighth-power theorem](R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md). The same noncube hypothesis and arbitrary denominators are understood.

**Theorem (proved).** For absolute $\epsilon>0$ and all sufficiently large $P$,
$$
                 VT\le P^{2+\epsilon}\quad\Longrightarrow\quad
                                 T\ge P^{1/5+\epsilon}.
$$
We prove a sharp extremal bound for an intermediate integral with just the local logarithmic mass and density constraints. The other new ingredient is to charge only the overshoot of its primitive when differencing the convolution.

## 1. The upper bound attained by moving one unit of mass to the right

If the theorem fails we have a sequence with $H=P^{2+o(1)}$ and $0<b=\lim\log_H(T)/2\le1/20$ by the same reduction as in the eighth-power theorem. Use the notation of its §§1–3. In particular
$$
  F=\exp_*(\lambda/3),\quad f=\mathbf1*\exp_*(-\lambda),\quad
  P_0(t)=\int_0^t f,\quad B=P_0(b),\quad \beta=B/b,\qquad
  S=F*P_0 .
$$
Here $\mathbf1$ is the constant function one on the half-line, $\lambda$ is nonnegative, locally finite including zero, has density at most $3/(2u)$ without atoms, and $\lambda([0,b])\ge1$. The function $f$ vanishes beyond $b$ and $P_0(t)>0$ at all positive arguments. On $(1,\infty)$ the measure $F$ has density between zero and one.

We claim
$$
                  \beta\le \tfrac32(1-e^{-2/3})<0.73 .              \tag{1}
$$
Take any submeasure $\mu\le\lambda$ of mass one on $[0,b]$. Write $f_\mu,P_\mu$ for the corresponding functions.
By the convolution identity $P_\mu=P_0*\exp_*(\lambda-\mu)$ we have $B\le P_\mu(b)$. For every nonnegative measure $\nu$ of mass one on that interval we have $f_\nu\ge0$ by the alternating series bound: the masses on $[0,t]$ of its successive convolution powers do not increase. Hence $P_\nu$ is nondecreasing.

Let $\mu_*$ have density $3/(2u)$ on $[be^{-2/3},b]$ and zero elsewhere. It has mass one and every right-hand interval ending at $b$ has at least as much mass for $\mu_*$ as for $\mu$. For $\nu=(1-z)\mu+z\mu_*$, $0\le z\le1$, differentiate the absolutely convergent convolution series:
$$
       \frac{d}{dz}P_\nu(b)
          =\int_0^b P_\nu(b-u)\,(d\mu-d\mu_*)(u)\ge0 .
$$
The sign follows from the monotonicity just proved, by integration by parts. Since $2e^{-2/3}>1$, convolution powers of order at least two of $\mu_*$ have no mass on $[0,b]$. Therefore
$$
           B\le P_{\mu_*}(b)
                = b-\int (b-u)\,d\mu_*(u)=\tfrac32 b(1-e^{-2/3}).
$$
This proves (1), with the decimal comparison following from $e^{-2/3}>0.51333$ by the alternating expansion. Sharpness here concerns the comparison on $[0,b]$ alone.

## 2. Overshoot and the differential identity

In fact
$$
                   -1/2\le f\le1,\qquad
               \int_0^b f_-(u)\,du\le (1-\beta)b/3 ,              \tag{2}
$$
where $f_-=\max(0,-f)$.
Indeed $|f|\le1$ and $tf=f*(1-l)$ with $0\le l\le3/2$ by (3) of the eighth-power theorem. A minimum below $-1/2$ on a compact initial interval is impossible. At a point attaining it, every integrand in that average is at least the minimum and those with $f$ near $f(0)=1$ are strictly greater. The integral bound follows from $3f_-\le1-f$.

Since $P_0(u)\le\min(u,B+(b-u)/2)$ on $[0,b]$, integration of the upper triangle above $B$ gives
$$
                   \int_0^b(P_0(u)-B)_+\,du\le (b-B)^2/6 .
$$
Set $t_1=1+b$ and $t_2=1+2b$. The kernel $P_0(t_2-v)-P_0(t_1-v)$, with zero extension, is supported on $[1,t_2]$ and has integral $bB$. Its only negative part is the overshoot on the earlier interval, since $P_0=B$ beyond $b$. Using $0\le F\le1$ as densities in this interval, including that $F$ has no atom at one, we obtain
$$
              \frac{S(t_2)-S(t_1)}{bB}\le 1+\frac{(1-\beta)^2}{6\beta}.
                                                                         \tag{3}
$$
Use (5) and the limit in §3 of the eighth-power theorem:
$$
       3t S'=S+2J_1,\qquad J_1=F*(u f(u)),\qquad
       \lim_{t\to\infty}t^{-1/3}S(t)=B^{2/3}/\Gamma(4/3).
$$
For $t>t_1$, (2) gives
$$
                -b^2(1-\beta)/3\le J_1(t)\le b^2/2.
$$
Integrate $(t^{-1/3}S)'=(2/3)t^{-4/3}J_1$ to infinity using the upper bound, to deduce
$$
            S(t)\ge t^{1/3}B^{2/3}/\Gamma(4/3)-b^2 .
$$
Inserting this into $3t S'$ and using the lower bound on $J_1$ gives, after averaging over $[t_1,t_2]$ and applying (3),
$$
 \frac{1}{3\Gamma(4/3)b^{1/3}(1+3b/2)^{2/3}}
   \le \beta^{1/3}
        +\frac{(1-\beta)^2}{6\beta^{2/3}}
        +\frac{(5-2\beta)b}{9\beta^{2/3}} .                         \tag{4}
$$
Here we used convexity to bound the mean of $t^{-2/3}$ from below by its midpoint value and used $1/t\le1$ on the error.

## 3. Uniform numerical separation

For $1/4\le\beta\le0.73$, (4) is impossible. The left side exceeds $0.95$ using $\Gamma(4/3)<0.9$ as proved in §4 of the eighth-power theorem, $b^{1/3}<0.369$ and $(1+3b/2)^{2/3}\le1.05$. The right side is at most
$$
               \frac{35+118\beta+30\beta^2}{180\beta^{2/3}} .
$$
Its maximum on this interval is at an endpoint since the derivative has sign $-70+118\beta+120\beta^2$. At each endpoint the expression is below $0.945$ by cubing.

For $0<\beta<1/4$ take $t_2=t_1+0.6$ instead. Use (6) of the eighth-power theorem and its bound $A_0\le 2bB$ on the terminal integral. As in (7) there we obtain
$$
 \frac{t_2^{1/3}-t_1^{1/3}}{\Gamma(4/3)(\beta b)^{1/3}}
       \le 0.6+2b+\frac{2b}{3}\log(t_2/t_1)+\frac{40b^2}3 .
$$
The left side exceeds $0.78$ by the midpoint bound $0.2/(1.35)^{2/3}>0.163$ on the numerator and $(\beta b)^{1/3}<0.2321$. The right side is below $0.75$ by $\log(1.6)<0.48$. This final contradiction proves the theorem.

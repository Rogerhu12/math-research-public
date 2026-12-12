# An explicit eighth power for the ternary radical at the quadratic transition

Let $E/\mathbf Q$ be non-CM with $J=j(E)$ a noncube and use $P,V,T,H=10+VT$ of [the four-cycle jump theorem](R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure.md). Thus all selected attained levels and all denominators are allowed.

**Theorem (proved).** There exists an absolute $\epsilon>0$ such that for all sufficiently large $P$
$$
                  VT\le P^{2+\epsilon}
                     \quad\Longrightarrow\quad T\ge P^{1/8+\epsilon}. \tag{1}
$$
Only the exponent $1/8$ is explicit. The argument compares the density bound on one side of the octahedral series with a convolution cube root coming from the cubic partition character. In particular the proof below makes no positivity assumption on the limiting coefficients of a cubic Hecke character.

## 1. The two limiting inputs

It suffices by the unconditional octahedral lower bound to exclude a sequence with
$$
           H=P^{2+o(1)},\qquad b=\lim\frac{\log T}{2\log H}\le1/32.
$$
Use the positive limits of the four-cycle jump theorem and pass to a subsequence for the measure $\lambda$ of [the three-cycle product theorem](R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md). Write
$$
             \lambda(du)=l(u)\,du/u,\qquad 0\le l\le3/2 .
$$
Then $\omega_+\ge u\lambda/3$, since every split prime with nontrivial cubic character has octahedral coefficient one, and deleting the polynomial support makes no difference in the limit. The first equation (2) of the jump theorem and $m=\mu_+(\{0\})\ge1/2$ imply $\mu_+\ge m\lambda/3$ off zero. Thus $\lambda$ is finite even down to zero on bounded intervals. Moreover
$$
             F=\exp_*(\lambda/3)=
               \sum_{j\ge0}\frac{\lambda^{*j}}{3^j j!}
                       \ \le\ \mu_+/m .                             \tag{2}
$$

Indeed iterate the positive inequality $u\mu_+\ge\mu_+*(u\lambda/3)$ off zero, retaining the atom. The factor $1/j!$ follows by symmetry among the $j$ summands of the coordinate $u$. In particular $F$ has density between zero and one on $(1,\infty)$, since $\mu_+=du/2$ there.

Write $\mathbf1$ for the constant function one on the nonnegative half-line and put
$$
      f=\mathbf1*\exp_*(-\lambda),\qquad
      P_0(t)=\int_0^t f(s)\,ds .
$$
The signed function $f$ is continuous from the right at zero with $f(0)=1$, and continuous for $t>0$. It vanishes for $t>b$. This is precisely the density formula in §1 of the three-cycle product theorem after removing the nonzero exponential factor. Its proof by the Fourier transform only needs finiteness of $e^{-u}\lambda(du)$, which we have here. The convolution series converge absolutely on compacts by local finiteness. Thus $b>0$.

## 2. Estimates for the compact kernel

Using the coordinate multiplication rule on convolutions, or differentiating their Laplace transforms, we have
$$
              t f=f*(1-l),\qquad t P_0=P_0*(2-l).                 \tag{3}
$$
In particular $|f|\le1$: the first equation bounds $|f(t)|$ by the mean of $|f|$ on $[0,t]$, so the mean is nonincreasing. The second equation gives $P_0(t)>0$ for $t>0$, since $2-l\ge1/2$ and a first zero after the initial positive interval is impossible. Write
$$
          B=\int_0^b f(s)\,ds,\qquad \beta=B/b,\qquad
          A_0=\int_0^b P_0(s)\,ds .
$$
Then $P_0=B$ for $t\ge b$ and
$$
            0<B\le b,\qquad 0<A_0\le\min(b^2/2,2bB).             \tag{4}
$$

Indeed $P_0(s)\le s$, and we can apply (3) at $b$.

We need the slight improvement $\beta<0.86$. First $\lambda((0,b])\ge1$ by $f(b)=0$ and the alternating series estimate in §1 of the three-cycle product theorem. Since $P_0*\exp_*(\lambda)=t$ and $P_0(b-u)\ge(B-u)_+$ on $[0,b]$, we obtain
$$
       1-\beta\ge\int_0^b(\beta-u/b)_+\,d\lambda(u)
                  \ge \frac32\int_{\exp(-2/3)}^1(\beta-s)_+\frac{ds}s .
$$
The last bound fills the largest possible $s$ first under the density cap, with total mass one. At $\beta=0.86$ its right side exceeds $0.14$. For instance use $\exp(-2/3)<0.514$ and $\log(0.86/0.514)>0.514$, both immediate by the exponential series. Monotonicity proves the improvement.

## 3. A differential comparison for the convolution root

Put $S=F*P_0$, so $S'=F*f$. All Laplace transforms below exist for positive argument since $\lambda$ grows at most logarithmically at infinity. With hats denoting these transforms,
$$
             \widehat F(s)^3\widehat f(s)=1/s,\qquad
             \widehat S(s)=s^{-4/3}\widehat f(s)^{2/3}.
$$
In particular
$$
          3t S'(t)=S(t)+2J_1(t),\qquad J_1=F*(u f(u)).             \tag{5}
$$
Indeed $3\widehat{S'}{}'(s)=-\widehat S(s)+2\widehat F(s)\widehat f'(s)$, using $S(0)=0$.

Set $q_0=bB-A_0$ and let $R_0$ be supported on $[0,b]$ with
$$
                 R_0(u)=uP_0(u)+\int_u^b P_0(v)\,dv-bB .
$$

In distributions with zero extension on the left, $R_0'=u f(u)-q_0\delta_0$. We have $|q_0|\le bB$ and
$$
   \|R_0\|_1\le C b^2B,\quad
       C=5\ \text{if }\beta<1/2,\qquad C=1\ \text{if }\beta\ge1/2.
$$
Indeed the triangle inequality gives $2b A_0+b^2B$ in general. In the second case the sum of the two positive terms is at most $(u^2+b^2)/2\le b^2\le2bB$, proving the sharper bound.

For $t>1+b$ we therefore have $J_1=q_0 F+(R_0*F)'$ with $F$ now read as its density on $(1,\infty)$ and $|R_0*F|\le C b^2 B$. Equation (5) gives
$$
       (t^{-1/3}S)'=\tfrac23 t^{-4/3}J_1 .
$$
It follows by integration by parts that $t^{-1/3}S(t)$ has a finite limit at infinity. That limit must be $B^{2/3}/\Gamma(4/3)$, by taking $s\downarrow0$ in $s^{4/3}\widehat S(s)$ and using dominated convergence after the change of variable $v=st$. Consequently
$$
 \begin{aligned}
       S(t)/B &=\frac{t^{1/3}}{\Gamma(4/3)B^{1/3}}
               -\frac{2q_0}{3B}D(t)+E(t),\\
       D(t)&=t^{1/3}\int_t^\infty u^{-4/3} F(u)\,du,\qquad
                |E(t)|\le\frac{4Cb^2}{3t}.                          \tag{6}
 \end{aligned}
$$
The error bound uses both the endpoint and the integral of the differentiated weight. Since $0\le F\le1$ here, $0\le D\le3$ and $|D'|=|D/3-F|/t\le1/t$ almost everywhere.

## 4. Contradiction on a fixed interval

Take $t_1=1+b$, $t_2=t_1+0.3$, with endpoint estimates by continuity. Since
$$
             S(t)=B F([0,t-b])+\int_0^b P_0(u)F(t-u)\,du
$$
in this range, the density bound in (2) gives $(S(t_2)-S(t_1))/B\le0.3+A_0/B$. Comparison with (6) yields
$$
    \frac{t_2^{1/3}-t_1^{1/3}}{\Gamma(4/3)(\beta b)^{1/3}}
      \le 0.3+\min(2b,b/(2\beta))
               +\frac{2b}{3}\log(t_2/t_1)+\frac{8Cb^2}{3}.         \tag{7}
$$
Here $b\le1/32$ gives $t_2^{1/3}-t_1^{1/3}>0.0894$ by the midpoint lower bound for the integral of the convex derivative, namely $0.1/(1+1/32+0.15)^{2/3}$. Also $\log(t_2/t_1)\le\log(1.3)<0.263$ and $\Gamma(4/3)<0.9$. For the latter use log convexity
$\Gamma(19/3)^3\le\Gamma(6)\Gamma(13/2)^2$,
the recurrence and $\pi<22/7$.

For $\beta<1/2$ the left side of (7) exceeds $0.397$ and the right side is below $0.382$. For $1/2\le\beta<0.7$ use $(\beta b)^{1/3}<0.28$ and $C=1$, giving a left side above $0.354$ and a right side below $0.340$. Finally for $0.7\le\beta<0.86$ we have $(\beta b)^{1/3}<0.3$, giving a left side above $0.331$ and a right side below $0.3305$. These contradictions prove (1).

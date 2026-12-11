# A uniform height for the oriented trace and the actual regulator at integral points

**Theorem (proved).** For sufficiently large $p\equiv3\bmod4$ and an actual non-CM nonsplit-normalizer point $P$ of invariant $J=A/B^p$, write $H=h(J)$, $k=(p^2-1)/24$ and let $t$ be the rational function of [the oriented conic](R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction.md). Then
$$
                 \boxed{\displaystyle h(t(P))=\frac{k}{p}H+O(p\log p).}   \tag{1}
$$
All constants are absolute. In particular the quotient of this trace height by $pH$ tends uniformly to $1/24$.

For integral $J$, let $-d$ be the discriminant of the actual Cartan field and $R_T$ the regulator of $T=\mathbf Q(\sqrt{pd})$. There is a positive integer $n$ such that
$$
       \boxed{\displaystyle
        nR_T=\frac{p^2-1}{12p}H-\log p+O\big(p e^{-H/p}\big).}             \tag{2}
$$
Here $n$ is odd unless $d=4$, in which case it is even. In particular
$$
        R_T\le (1+o(1))pH/12,\qquad
        h_T\gg_\nu (pd)^{1/2-\nu}/(pH)\qquad(\nu>0),                      \tag{3}
$$
where $h_T$ is the ordinary class number and the latter constant may be ineffective. Thus even the integral signed principality condition leaves a specific class-number and regulator constraint at the same height. The exponent has an additional exact local condition below.

## 1. A bound uniform in the line weights

Take a period $\tau=x+iy$ in the usual fundamental domain, so $y\ge\sqrt3/2$. In the notation of [the oriented product](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md) use $r$ or its inverse to make the exponent on the line $x_{\rm tors}=0$ positive. With
$$
                       F(z)=\prod_{n\ge1}(1-e^{2\pi i n z})
$$
the exact absolute values in the Siegel product give
$$
      \log|r|=\tfrac12\log p-\frac{2\pi k y}{p}+
          \log |F(p\tau)/F(\tau)|
        +\sum_{b\bmod p}\chi(f(b))\log |F((\tau+b)/p)/F(\tau+b)| .        \tag{4}
$$
Here $f$ is the monic irreducible quadratic in §2 of the conic calculation, and $\chi$ the Legendre symbol. To see this, on a line $(1,b)$ the two signs of the vectors supply exactly the positive indices not divisible by $p$ in the product with argument $(\tau+b)/p$. On the exceptional line the nonzero roots of unity at each index supply $(1-e^{2\pi i np\tau})/(1-e^{2\pi i n\tau})$. The exceptional constant has modulus $\sqrt p$ and the total order is $k$ in $e^{2\pi i\tau/p}$. Since $\sum_b\chi(f(b))=-1$, the factors at $\tau+b$ cancel the denominator at $\tau$.

We claim the error after the first two terms of (4) is
$$
                  O(p\log p)\quad\text{always},\qquad
                  O_c(p e^{-2\pi y/p})\quad(y\ge cp,\ c>0).              \tag{5}
$$
The second bound follows by summing the absolutely convergent logarithm series. For the first suppose $y\le p$. Write $z_b=(\tau+b)/p$ and let $Y_b$ be the imaginary part of a fundamental-domain representative of $z_b$. Then
$$
                    \sum_{b\bmod p}Y_b\ll p\log p.                       \tag{6}
$$
Indeed a bottom row $(c,e)$ for reduction, up to common sign, either gives $Y_b=y/p$ when $c=0$, or
$$
                    Y_b=\frac{py}{|c\tau+h|^2},
                   \qquad h=cb+pe,\quad 1\le c\ll\sqrt{p/y}.
$$
In this range $c<p$, and for fixed $c,h$ at most one $b\bmod p$ occurs. For each $c$ the sum over all integers $h$ of $1/|c\tau+h|^2$ is $O(1/(cy))$, by a nearest term and an integral comparison. This proves (6).

For completeness the standard Dedekind eta transformation in absolute value says $(\operatorname{Im}z)^{1/4}|\eta(z)|$ is invariant, with $\eta(z)=e^{\pi iz/12} F(z)$. The logarithm of $|F|$ in the fundamental domain is absolutely bounded by its convergent series. Thus
$$
            \log|F(z_b)|=\frac{\pi}{12}(y/p-Y_b)
                        +\frac14\log(Y_b p/y)+O(1).
$$
Since $\sqrt3/2\le Y_b\ll p$ and $y\ge\sqrt3/2$, (6) proves the first bound.

## 2. Passing to the trace

Write $L=2\pi k y/p$. Formula (4) implies
$$
                       \log^+ |t|= L+O(p\log p).
$$
Indeed $|t|=\sqrt p\,|r+r^{-1}|$ gives the upper bound directly. When $L$ exceeds a sufficiently large absolute multiple of $p\log p$ we have $|r|<1/2$, and the reciprocal term gives the corresponding lower bound. Below that threshold nonnegativity suffices. As $\log^+|j(\tau)|=2\pi y+O(1)$, this proves the infinite-place assertion of (1). The finite height is exactly $k\log B$ by $t(P)=pX/B^k$ and the primitivity in [the norm equation (2)](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md). This proves (1), and the relative asymptotic uses $H\gg p$ by [the actual height bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md).

## 3. The regulator and the exponent

At an integral point $H=\log|J|\gg p$, so $2\pi y=H+O(e^{-H})$ and $y\gg p$. By (5) the small choice of the two conjugate absolute values of $\rho$ has logarithm
$$
                          \log p-\frac{k}{p}H+O(p e^{-H/p}).
$$
The other logarithm is $kH/p+O(p e^{-H/p})$ by the norm. Now $(\rho)=\mathfrak p$, so $\rho^2/p$ is a totally positive unit with conjugates of very different sizes. There is no unit of norm minus one since $p$ ramifies and $p\equiv3\bmod4$. Choose the embedding where $\rho^2/p>1$ and a fundamental unit $\varepsilon_T>1$ there. Writing
$$
                         \rho^2/p=\varepsilon_T^n
$$
gives (2) with $n>0$. It is a square in $T$ exactly when $\sqrt p\in T$, equivalently $d=4$ since $-d$ is a fundamental discriminant. This proves the parity assertion. The class number bound follows from $h_T R_T=\sqrt{pd}\,L(1,\chi_{pd})/2$ by the real quadratic class number formula and Siegel's lower bound.

Finally at the ramified prime, normalized by $v_{\mathfrak p}(p)=2$, the identity $\rho+\rho'=pX$ and $\rho'=-p/\rho$ yield
$$
              \varepsilon_T^n-1=\rho X,\qquad
           \boxed{\quad v_{\mathfrak p}(\varepsilon_T^{m_0}-1)
                              +2v_p(n)=1+2v_p(X),\quad}                 \tag{7}
$$
where $m_0$ is the order of $\varepsilon_T$ in the residue field. In fact $m_0=1$ or $2$ by norm one and trivial residue action, and $m_0\mid n$ by the first identity. Raising a principal unit to a prime-to-$p$ exponent keeps its depth, while taking the $p$-th power increases depth by two by the binomial theorem since $p>3$. This proves (7). In particular the same exponent fixed by the archimedean comparison has its $p$-part fixed by the actual trace.

The regulator bound allows large real class numbers and large exponents. Equation (2) is a constraint on an actual element and does not by itself provide an absolute upper bound for $H$.

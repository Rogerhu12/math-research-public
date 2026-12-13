# R3185 — Independent point evaluations over the bounded parameter field and survival of the central order under arbitrary polynomial combinations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-independent-point-evaluations-over-the-bounded-parameter-field-and-survival-of-the-central-order-under-arbitrary-polynomial-combinations.md)。以下保留全部证明正文。

# Independent point evaluations over the bounded parameter field and survival of the central order under arbitrary polynomial combinations

Use the [moving multiplier and its transported branches](../notes/2026-12-13-the-exact-original-central-order-in-the-pole-and-zero-distances-of-a-moving-multiplier-at-a-fixed-point.md) on $A:y^2=x^3+225$, the fixed $p$, $e=p-1$, $\epsilon$, and $X=x/\epsilon-1$. Write $\mathcal H$ for the $\mathbf C_p$-algebra of all power series in $X$ with bounded coefficients. Let $P$ be any fixed nontorsion rational point, $w=\log_A P$, $u=v(w)\ge1$. Choose any list of distinct positive rational primes $l_i\ne p$. At each $[l_i]P$ take one of the analytic parameter functions of that result (any nilpotent branch, or evaluation on the formal part). Choose any positive depths $h_i$ and any $j_i\ge0$, and denote by $Y_i$ the result of applying $(x\,d/dx)^{j_i}$ to the corresponding depth-$h_i$ function. **One choice of the pair $(h_i,j_i)$ per distinct prime is allowed.** The construction works for depths above four too, since only the leading coefficient of the pole is needed.

These functions of the same multiplier are algebraically independent over $\operatorname{Frac}\mathcal H$. In fact one can recover the original central order $d=\operatorname{ord}_0 C_p$ from the leading polar coefficients of *any* nonconstant polynomial in the $Y_i$ over $\mathcal H$, once the polynomial and its indicated data are given. The statement over $\mathcal H$ allows coefficients with no fixed finite field of definition.

## The precise polar valuation

Write the polynomial as $\sum_I c_I(X)Y^I$, keeping only nonzero coefficients and using a finite list of points. Set
$$
 H=\max_I\sum_i(h_i+j_i)I_i,\qquad
 D=\min_{\sum_i(h_i+j_i)I_i=H}|I|.
$$
Then $H,D>0$. Use $\mathcal I$ for the indices with both equalities. Define the following Laurent series in an auxiliary variable $t$ near zero:
$$
 \begin{split}
 \mathcal A(X,t)
   &=\sum_{I\in\mathcal I} c_I(X)
       \prod_i \big((-1)^{j_i}(h_i)^{\overline{j_i}}\big)^{I_i}
        (et)^{-\sum_i h_i I_i}
           \exp\Big(t\log_p\big(\prod_i l_i^{e I_i}\big)\Big),\\
 s&=\operatorname{ord}_{t=0}\mathcal A,\qquad C(X)=[t^s]\mathcal A,
 \end{split}                                                       \tag{1}
$$
where the bar denotes a rising factorial. The exponents in these exponentials are pairwise distinct as linear functions of $t$. Indeed an integer relation among the logarithms would make a positive rational product of powers of the $l_i$ a root of unity. The series is nonzero, since exponentials of distinct slopes are independent over the polynomial ring in $t$ with coefficients in $\operatorname{Frac}\mathcal H$. To prove this after clearing powers of $t$, apply sufficiently high powers of $d/dt-\lambda$ for every slope except one. This kills the other terms and acts invertibly on the remaining polynomial factor. In particular $s$ is finite and $0\ne C\in\mathcal H$.

Let $\lambda=\epsilon\xi$ vary over $\xi$ of exact order $p^r$. Apart from a proportion tending to zero as $r\to\infty$, the polynomial has a pole of exact order $H$ there and its coefficient $B(\lambda)$ in $(x/\lambda-1)^{-H}$ has
$$
        v(B(\lambda))=D(eu-1)p^r+(Dd+s)r+o(r).                       \tag{2}
$$
More precisely the error divided by $r$ tends to zero in proportion. If the finite list of coefficient series $c_I$ is defined over one finite extension of $\mathbf Q_p$, then at **all** these roots for large $r$ the error is exactly
$$
                    D(1+d+b)+\mu+\frac{k}{\varphi(p^r)},             \tag{3}
$$
with $b=v([X^d]C_p)$ and $\mu$ the least coefficient valuation of $C$, $k$ the first index attaining it. Thus the slope after the explicit leading scale in (2) reads $d$, including for a polynomial using several inverse depths and point multiples.

## The bounded-coefficient estimate

For any nonzero $C\in\mathcal H$,
$$
      v(C(\xi-1))/r\longrightarrow0\quad\text{in proportion}.        \tag{4}
$$
Here a zero has infinite valuation. Write $a=1/\varphi(p^r)$ and take the closed disk $v(X)\ge a$. The minimum $m(a)=\min_n(v(C_n)+an)$ is bounded and tends to $\inf_n v(C_n)$. The largest index $k(a)$ attaining this minimum satisfies
$$
                a k(a)\le m(a)-\inf_n v(C_n)\longrightarrow0.
$$
On this disk the series has $k(a)$ zeros counted with multiplicity by one-variable Weierstrass preparation after scaling the radius to one. The unit factor has constant absolute value. On the boundary the valuation is $m(a)$ plus the sum, over these zeros $z$, of $v(X-z)-a$, away from coincidences. For each $z$ discard one closest sample $\xi_z-1$ among the primitive roots. The total discarded proportion is $o(1)$. Elsewhere $v(\xi-1-z)\le v(\xi-\xi_z)$ by ultrametricity and the closest choice. For fixed $\xi_z$ the sum of these latter valuations over all other $p^r$th roots is $r$, by differentiating the cyclotomic power equation $Y^{p^r}-1$. The total excess over the retained sample is therefore at most $rk(a)=o(r\varphi(p^r))$, proving (4). Over a finite extension discreteness gives a unique minimizing index $k$ for all small positive $a$, hence $v(C(\xi-1))=\mu+ka$ identically.

## Reading the polynomial

With $N=e p^r$ put $Z_r=a_N w^N$, in the original additive expansion of $G$. The fixed point pole theorem gives
$$
                v(Z_r)=(eu-1)p^r+d r+1+d+b.
$$
For each $i$ the order-$h_i+j_i$ leading pole coefficient of $Y_i$ is
$$
        (-1)^{j_i}(h_i)^{\overline{j_i}}N^{-h_i} Z_r l_i^N
                         (1+O_p(p^{-cN}))                           \tag{5}
$$
for some $c>0$, where the error inside the parentheses has valuation at least $cN$. Indeed in the polar sum the terms after the first have precisely such a relative bound by $v(a_n)\ge-n/e$ and $u>1/e$. This works at every fixed depth. Differentiation in the coordinate $y=x/\lambda-1$ acts as $(1+y)d/dy$. All the finite transport terms are analytic and disappear from (5).

Form the top coefficient of the polynomial and divide by $Z_r^D$. Terms of the same polar order and strictly larger ordinary degree have valuation at least $c'N$ for large $r$ after this division, since the coefficients are bounded below in valuation and the explicit powers of $N$ cost only $O(r)$. The result is $\mathcal A(\xi-1,p^r)$ up to an error of valuation at least $c''N$. After dividing further by $p^{rs}$ it is therefore
$$
                         C(\xi-1)+E_r,\qquad v(E_r)\ge r-O(1).
$$
This last bound follows from convergence of the finitely many exponentials of (1) on a fixed disk in $t$ in the bounded series norm. By (4) this proves (2); the discrete version gives (3). In particular no nonzero polynomial relation can hold after clearing bounded-series denominators. The recovered slope in (2) remains to be bounded above by a number strictly less than $4D+s$ for infinitely many primes to apply this as a sufficient criterion.

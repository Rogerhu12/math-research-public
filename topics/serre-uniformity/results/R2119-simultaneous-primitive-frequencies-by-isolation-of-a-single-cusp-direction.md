# Simultaneous primitive frequencies by isolation of a single cusp direction

**Theorem (proved).** Let $p$ be an odd prime, $u\in\mathbf F_p^\times$ a nonsquare, $\tau^2=u$, and $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Choose $m\mid p-1$ and $d\mid p+1$ and set
$$
       g_1=(p-1)/m,\qquad g_2=(p+1)/d,\qquad
                E_0=2g_1g_2\,2^{\omega(m)+\omega(d)} .
$$
Here $\omega$ counts distinct prime divisors. For weights $w_r$ and characters of **exact** orders $m,d$, respectively, write
$$
       S_{\alpha,\kappa}=\sum_{r\in\mathbf F_p}
                         w_r\,\alpha(r^2-u)\kappa([r+\tau]).
$$

1. Over any algebraically closed field of characteristic prime to $md$ (including characteristic zero), if more than $E_0$ weights are nonzero, some $S_{\alpha,\kappa}$ is nonzero.
2. Over $\mathbf C$, for arbitrary $|w_r|=1$,
$$
 \left|\frac{1}{\varphi(m)\varphi(d)}
          \sum_{\operatorname{ord}\alpha=m,\ \operatorname{ord}\kappa=d}
                         |S_{\alpha,\kappa}|^2-p\right|\le E_0 .       \tag{1}
$$

In particular take $w_r=\zeta^r$ at the one physical cusp of [the double Fourier theorem](R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series.md). Even if $g_1g_2\le p^{1-\varepsilon}$ for any fixed $\varepsilon>0$, for all sufficiently large $p$ there is a nonzero entry among these exact orders at every true pole, and an entry of magnitude at least $\sqrt{p/2}$ at infinity. The two entries can differ.

## 1. Fibres of one ratio

Pass to the cyclic quotients $G_1,G_2$ of orders $m,d$ of the two groups. Write $x_r$ for the image of $(r^2-u,[r+\tau])$ in $G_1\times G_2$. For **every** $x$, the number of ordered pairs with $r\ne s$ and $x_s x_r^{-1}=x$ is at most $2g_1g_2$.

Indeed lift the two prescribed ratios to $c\in\mathbf F_p^\times$ and $[a+b\tau]\in T$ in $g_1g_2$ ways. One must have
$$
       s+\tau=\lambda(a+b\tau)(r+\tau),\qquad
       1=\lambda(a+br),\qquad
       c=\frac{a^2-ub^2}{(a+br)^2}.
$$
If $b=0$ the first two equations force $s=r$. Otherwise the last equation gives at most two choices for $r$, and $s$ is determined. This also bounds the off-diagonal pairs for the identity of the quotient.

## 2. A finite difference in each prime direction

On the product group take the function $f(x)=\sum_{r:x_r=x} w_r$. In each factor, for each prime dividing its order, choose one element of that prime order, extended by the identity on the other factor. Denote these elements by $h_i$, counting a common prime once in each factor. Put $R_h f(x)=f(xh)$ and
$$
                     \mathcal D=\prod_i(1-R_{h_i}).
$$
All $2^{\omega(m)+\omega(d)}$ subset products are distinct by projection to prime-primary parts in each factor. The Fourier multiplier vanishes outside characters primitive on both factors, since a character of a cyclic group is faithful exactly when it is nontrivial on each prime-order subgroup.

By §1 at most $E_0$ indices $r$ have some $s\ne r$ for which $x_s/x_r$ is among these subset products. Take any remaining index with $w_r\ne0$. At $x_r$ the identity term has just the single contribution $w_r$, and the other terms are zero. Hence $\mathcal D f\ne0$. Fourier inversion, valid since $md$ is invertible, proves the first assertion. In particular no cancellation of several roots of unity modulo the pole prime needs to be tested.

## 3. The exact-order mean

On a cyclic group of order $n$, let $K_n(x)$ be the mean of $\chi(x)$ for primitive characters. Its value at order $e\mid n$ is $\mu(e)/\varphi(e)$, since unit exponents reduce uniformly modulo $e$. Consequently
$$
                  \sum_x |K_n(x)|=\sum_{e\mid n}|\mu(e)|=2^{\omega(n)} .
$$
Expand the mean in (1). The diagonal gives $p$. Group all other terms by the two ratios and apply §1 followed by the last identity for both factors. This gives (1). Finally $2^{\omega(m)+\omega(d)}=p^{o(1)}$ uniformly by the divisor bound. This proves the claims for physical cusps, where the allowed residue characteristics exceed $p+1$.

For the joint shift proofs one may therefore construct operators **only on the single orbit** of $\alpha$ of order $p-1$ and the primitive rotation angles when $g_2$ is bounded. The [sign construction](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) and the [relative cubic construction](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) both retain every such pair by conjugacy, with a unit binary factor at every true pole. The same complex comparison works with the stronger lower bound just proved. No statement about an individual prescribed angular column is required.

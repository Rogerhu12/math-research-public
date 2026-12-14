# The unique Weber zero of the genuine critical derivative and one connected norm whose first unit digit recovers the original central test

On $E:y^2=x^3+225$ put $u=x^{-3}$. At each sufficiently large ordinary marked prime, the original $\Theta_p=\partial^{p-1}G/(p-1)!$ has exactly one zero on the open Weber disk $|u|_\pi<1$, counted on the quotient by the six units. Its coordinate $s_p$ is algebraic, belongs to $K_\pi$, and satisfies
$$
                       v_\pi(s_p)=v_\pi(L_p),\qquad L_p=\Theta_p(O).
 \tag{1}
$$
For any depth $b\ge2$ take the actual algebraic norm polynomial
$$
 F_b(s)=\prod_{\operatorname{Ann}(T)=(\pi^b)}(1-sx(T)^3),\qquad
                                 d_b=p^{b-1}(p-1).
$$
Then
$$
              v_\pi(F_b(s_p)-1)=b-1+v_\pi(L_p).
 \tag{2}
$$
In particular, at any one depth $b\ge2$ the bound $v_\pi(F_b(s_p)-1)\le b+2$ suffices for finiteness of the usual primary group by the [original four-digit criterion](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). The algebraic argument is one zero of the actual moving derivative. This gives its own marked evaluation within the connected product, independently of the heights of the other zero factors.

There is a single rational power series for the normalized limit. For every $s$ with $v_\pi(s)\ge2$,
$$
 \lim_{b\to\infty}\frac{\log F_b(s)}{d_b}
      =-\sum_{j\ge1}\frac{(-225)^j}{j}
                \frac{(1/3)_j}{(5/6)_j}s^j
      =90s+O(s^2).
 \tag{3}
$$
Here $(a)_j=\prod_{i=0}^{j-1}(a+i)$. The coefficients in this identity are independent of the study prime.

## The original algebraic zero

The coordinate $u=t^6+O(t^{12})$ is an integral parameter for the quotient formal disk, where $t=-x/y$. Both $G$ and $\Theta_p$ are invariant under the six units and have integral expansions there. The [critical Cartier formula](2026-12-14-the-original-moving-critical-derivative-generates-every-connected-weber-ray-layer-integrally-and-its-ratio-with-the-original-source-generates-the-pure-wild-layer.md) gives $\Theta_p\equiv G^p-a_pG\bmod\pi$ as a rational function. Since $G=g u+O(u^2)$ with $g$ a unit and $a_p$ a unit, the reduction of $\Theta_p$ has a simple zero at $u=0$. Its constant coefficient $L_p$ belongs to $\pi^2\mathcal O_{K_\pi}$ by the rank-two bound in the four-digit criterion. Hensel's lemma gives the asserted unique root in the open disk, a unit times $L_p$, which proves (1). Its algebraicity follows from the rational function field $K(E)^{\mu_6}=K(u)$. The valuation identities also hold with the convention $v(0)=+\infty$.

## The constant in the elliptic power sum

Put $d=225$ and define $S_{j,b}=\sum_{\operatorname{Ann}(T)=(\pi^b)}x(T)^{3j}$. The even, six-unit-invariant functions with their only pole at the origin of order at most $6j$ have the basis
$$
                         1,\quad \partial^{6k-2}x,\quad 1\le k\le j.
$$
Indeed their successive pole orders are $0,6,\ldots,6j$, and each is present. Write $c_j$ for the constant coefficient of $x^{3j}$ in this basis. The invariant derivative satisfies
$$
          \partial(yx^{3j-2})=(6j-1)x^{3j}+(6j-4)d\,x^{3j-3}.
$$
Its constant basis coefficient is zero because the odd function $yx^{3j-2}$ expands in $\partial^{6k-3}x$, $1\le k\le j$, by the same pole-order and six-unit character argument. Consequently $c_0=1$ and
$$
                          c_j=(-d)^j(1/3)_j/(5/6)_j .
$$

Write $e_k$ for the constant Laurent coefficient in the flat parameter of $\partial^{6k-2}x$ at $O$, and $a_{jk}$ for the other basis coefficients of $x^{3j}$. The usual distribution of $x$ by an isogeny holds up to a constant, by comparison of poles. At every strictly positive derivative this constant disappears. Removing the zero term in each full kernel by taking its constant Laurent coefficient and then subtracting consecutive kernels gives exactly
$$
 S_{j,b}=d_bc_j+
          \sum_{k=1}^j a_{jk}e_k
                    \bigl(\pi^{6kb}-\pi^{6k(b-1)}\bigr).
 \tag{4}
$$
In particular $S_{j,b}/d_b\to c_j$ for each fixed $j$. At $j=1$ the other coefficient in (4) is fixed rational, so for all sufficiently large $p$ and all $b\ge2$ one has $S_{1,b}/d_b\equiv c_1=-90\bmod\pi$.

## Convergence and the marked quantitative equality

At a primitive connected point, $v_\pi(x(T)^{3j})=-6j/d_b$. Over the completed maximal unramified base the connected extension is the cyclotomic degree-$d_b$ extension, with different valuation $b-1/(p-1)$. The trace bound from [the shell calculation](2026-12-14-every-connected-shell-separately-reads-the-critical-value-and-all-marked-digits-are-already-visible-in-one-fixed-tame-field.md) therefore gives
$$
 v_\pi(S_{j,b}/d_b)\ge
           \left\lfloor1-\frac1{p-1}-\frac{6j}{d_b}\right\rfloor .
 \tag{5}
$$
For $v_\pi(s)\ge2$ the series
$$
                 \frac{\log F_b(s)}{d_b}
                      =-\sum_{j\ge1}(S_{j,b}/d_b)s^j/j
$$
converge uniformly in $b$ in their tails, by (5). Equation (4) then gives (3). For $b\ge2$ the term with $j=1$ has exactly valuation $v_\pi(s)$. Every term with $j\ge2$ has strictly larger valuation for large $p$. For example (5) is greater than $-1/(p-1)-6j/d_b$, and $v_p(j)\le(j-1)/(p-1)$, so the loss is strictly smaller than $(j-1)v_\pi(s)$. The logarithm is isometric on the units involved, since $v_\pi(s x(T)^3)>1/(p-1)$. This proves (2).

For a global division-polynomial expression, normalize $\Psi_{\pi^b}$ to have leading coefficient $\pi^b$ as a polynomial in $x$, with one factor per pair $\{T,-T\}$ in the nonzero kernel. For any $Z$ with $s=x(Z)^{-3}$ and away from its displayed poles, grouping primitive pairs under the other three units yields
$$
          F_b(s)=
          \left(\frac{\Psi_{\pi^b}(Z)}
                       {\pi\,\Psi_{\pi^{b-1}}(Z)\,x(Z)^{d_b/2}}\right)^6 .
$$
Thus (2) is a valuation on a division quotient evaluated at a point above the actual critical zero. It does not require an arbitrary choice of an exterior prime or a derivative of a moving norm at a formal argument.

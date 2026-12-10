# Denominators of all higher cyclic primitives on the ordinary ray

Use the [single-ray normalization](2026-12-10-the-two-local-denominator-ideals-of-the-same-cyclic-primitive-on-one-ordinary-ray.md), taking the coherent generators specified by the opposite-ray transform for frequency $1$. Thus $p=\pi a$, $D=p^{h-1}$, $g=1+p$ and $b_{h,j}$ is the actual sum of the original $C_a$ over the tame part of the class $g^j$. Put $\sigma b(j)=b(j+1)$, and on the mean-zero subspace define
$$
            x^{(r)}_h=(\sigma-1)^{-r} b_h,\qquad r\ge1.
$$
Use the original bounded series at $(\pi)$, $\ell(u)=\log_p(u)/\log_p(g)$ and
$$
  F(X)=\int_{\mathbf Z_p^\times}(1+X)^{-\ell(u)}\,d\nu_\pi(u),\qquad
  t=\operatorname{ord}_{X=0} F,\qquad c_t=[X^t]F.
$$
Here $1\le t<\infty$ by mass zero and the [deep wild nonvanishing](2026-12-10-the-exact-algebraic-rank-of-the-primitive-connected-trace-values-and-the-one-missing-direction.md). In particular $t=1$ is the full usual finiteness criterion. With $v(p)=1$ set $e_\pi(x)=\max(0,-v_\pi(x))$ at the chosen embedding.

**Proved.** At the unramified side $(\pi)$, for every layer and every index,
$$
  e_\pi(x^{(r)}_{h,j})=
    \begin{cases}
       0&r<t,\\
       (h-1-v_\pi(c_t))_+&r=t.
    \end{cases}                                                     \tag{1}
$$

For $r\ge t$ the polynomial
$$
 P_r(J)=-[X^r]\frac{X}{\log(1+X)}(1+X)^{J-1} F(X)                    \tag{2}
$$
has degree $r-t$ and **no root in $\mathbf Z_p$**. At every sufficiently deep layer, uniformly in the index,
$$
   e_\pi(x^{(r)}_{h,j})=h-1-v_\pi(P_r(j)),                           \tag{3}
$$
where any integer lifting $j$ can be used once $h$ is sufficiently large. These valuations of the polynomial are bounded and locally constant on $\mathbf Z_p$. At a different embedding above $(\pi)$ one permutes the indices. On the connected side $(a)$ there is the simultaneous bound
$$
             v_a(x^{(r)}_{h,j})\ \ge\
                      -\left\lceil\frac{(r-t_a)_+}{p-1}\right\rceil, \tag{4}
$$
where $t_a$ denotes the order at the other marking, defined as for $t$. In particular the connected loss is bounded independently of $h$. Thus the first growing denominator detects the exact order and all subsequent fixed primitives have the *same* linear rate. This concerns the same algebraic integers up to denominators as in the first primitive, without passing to their convolution quotient by a reference.

## The exact order threshold

At $(\pi)$ the vector $m_{h,j}=(\eta_C/a)^h b_{h,j}$ consists of the actual cylinder masses. Identify a vector $w$ with $\sum_j w_j Z^{-j}$, $Z^D=1$. Then $\sigma$ acts by $Z$. The vector $m_h$ is $F(Z-1)$, by continuity in the finite group ring over the completed unramified integers. Indeed $Z-1$ is topologically nilpotent and the exponent reduces modulo $D$.

For $1\le r\le t$ specialize $F(X)/X^r$ in this group ring and then subtract the constant vector of its mean. This gives the unique mean-zero inverse. Before subtraction the coefficients are integral, and the subtracted entries are zero if $r<t$, or $c_t/D$ if $r=t$. This proves (1).

## A uniform Laurent coefficient, including the conjugacy obstruction

On vectors of sum zero, $(\sigma-1-X)^{-1}=\sum_{r\ge1}X^{r-1}(\sigma-1)^{-r}$. The finite geometric sum expression for the same resolvent gives
$$
 D(\eta_C/a)^h x^{(r)}_{h,j}
   =-[X^r]\frac{DX}{(1+X)^D-1}
                  \sum_{k=0}^{D-1}(1+X)^{D-1-k}m_{h,j+k}.           \tag{5}
$$
For fixed $r$ the difference of (5) from $P_r(j)$ is in $p^{h-1-O_r(1)}\mathcal O$ uniformly in $j$. Indeed the coefficients through degree $r$ of the inverse factor $((1+X)^D-1)/(DX)$ are the polynomials $\binom{D-1}{n}/(n+1)$ in $D$ for $0\le n\le r$. At $D=0$ these are those of $\log(1+X)/X$, and power series inversion to fixed order preserves the bound since the constant term is one. In the sum, $D-1-k$ is congruent to $j-1-\ell(u)$ modulo $D$ on its cylinder. Binomial polynomials of each fixed degree lose at most the valuation of the factorial, uniformly on $\mathbf Z_p$. The mass measure is integral. This proves the estimate, and in particular realizes (2) on the entire index space as the uniform limit of the left side of (5).

For $r\ge t$ the leading coefficient is $-c_t/(r-t)!$. Take a fixed positive power $\phi$ of arithmetic Frobenius at $(\pi)$ fixing all finite old scalars including $\eta_C$. On the étale $a$-tower it acts by a fixed unit $u_0$ with $\ell(u_0)\ne0$. Indeed the reduction Frobenius is a CM element of norm $p$ on the ordinary curve (up to the corresponding power for $\phi$); no positive power is one, as seen by its complex absolute value. The action on the étale Tate module is the associated embedding into $\mathbf Z_p^\times$, so it is not torsion. Equivalently this is the open Frobenius action in the [deep tame cylinder argument](2026-12-10-every-sufficiently-deep-ordinary-tame-cylinder-of-the-original-section-is-a-unit.md). The algebraic formula for the points and their values therefore sends (5) at $j$ to (5) at $j+\ell(u_0)$, reducing indices in each layer. Passing to the limit gives
$$
                  \phi(P_r(j))=P_r(j+\ell(u_0)).
$$
A single root in $\mathbf Z_p$ would give infinitely many distinct roots, impossible. Compactness proves the valuation assertion and (3).

## All connected layers

Now take the $a$-adic Igusa description as in the connected-side proof for the first primitive. The valuation-$l$ shell with $l<h$ has unit-part measure a unit multiple and a unit dilation of $\nu_a$, by the connected trace identity. Its tame projection in the exponent therefore has a series divisible by $X^{t_a}$: a dilation multiplies the series by $(1+X)^c$ with $c\in\mathbf Z_p$. Reversing the exponent also preserves this order. Its contribution to $b_h$ is accordingly
$$
                  (\sigma-1)^{t_a} U_l(\sigma-1) B_l
$$
for an integral series $U_l$, where $B_l(j)=\sum_\epsilon \xi^{p^l\epsilon g^j}$ as in that proof. All these series converge by the same group ring argument, and the innermost ball contributes zero.

For $l=h-1$ this vector $B_l$ is constant, so the contribution vanishes identically. Otherwise $B_l$ is killed by $\Phi_{p^{h-l-1}}(\sigma)$: the sum along the last group of order $p$ is zero by summing a nontrivial additive character of that group. Hence on that term the operator factors through the cyclotomic integer ring $\mathbf Z_p[Z]/\Phi_{p^{h-l-1}}(Z)$. In this ring $Z-1$ is a uniformizer with ramification index $\varphi(p^{h-l-1})\ge p-1$, by Eisenstein after translation. Consequently multiplication by
$p^{\lceil(r-t_a)_+/(p-1)\rceil}$ clears the inverse power still needed, as an integral polynomial operator on $B_l$. All these terms have mean zero. Summing proves (4).

These estimates do not exclude $t>1$ for all but finitely many split primes. They identify why raising the number of integrations beyond the order cannot multiply the slope of the denominators in the depth variable.

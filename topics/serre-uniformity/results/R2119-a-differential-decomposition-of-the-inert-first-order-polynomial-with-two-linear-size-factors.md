# A differential decomposition of the inert first-order polynomial with two linear-size factors

Let $p=6k-1>3$ be prime. Use $W_p$ of [the inert power test](R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant.md), of degree $m=(p^2-1)/6$. This calculation only uses the fixed $C_1:y^2=x^3+1$ and applies independently of the original point. Write $\partial x=2y,\ \partial y=3x^2$.

Over $\mathbf F_p$ put
$$
  A(S)=\sum_{\nu=0}^{k-1}a_\nu S^\nu,\qquad a_0=1/2,\qquad
      a_{\nu+1}=-\frac{6\nu+5}{6\nu+8}a_\nu
                                    \quad(0\le\nu<k-1),
       \qquad c=-\partial^{p-1}x.
$$
Then $c\in\mathbf F_p^\times$. There is a unique $B(S)\in\mathbf F_p[S]$ of degree $k$ with $B(0)=0$ such that
$$
        W_p(S)= c\, S^{2k}(S+1)^{3k} A(S)^{p+1}+B(S)^p.           \tag{1}
$$
In particular $B$ is obtained by retaining just the coefficients at exponents divisible by $p$ in the difference and dividing those exponents by $p$. Its leading coefficient is $-c a_{k-1}^2$. The large degree of the original test therefore reduces, for evaluation on the prime field, to the following two degree-$O(p)$ expressions. For $\epsilon=\pm1$ and $s\in\mathbf F_p$ with $(\frac{s+1}p)=\epsilon$,
$$
                   W_p(s)=B(s)+\epsilon c\,s^{2k}(s+1)A(s)^2 .    \tag{2}
$$
At $s=-1$ the value is $B(-1)$. With $s=-J/1728$ the sign in (2) is the quadratic character of $(1728-J)/1728$. Each polynomial on the right in (2) has exact degree $4k-1$. In particular no one prescribed test value occurs identically on either polynomial.

## 1. A primitive for the invariant derivation

In the function field $F=\mathbf F_p(C_1)$ put $U=xyA(x^3)$. The identity
$$
               \partial(yx^d)=(2d+3)x^{d+2}+2d x^{d-1}
$$
gives $\partial U=1$ by the recurrence and $6k-1=p$. This function has pole of order $p$ at the identity and is regular elsewhere. The derivation $\partial^p$ is itself a derivation in characteristic $p$ and kills $U$, so vanishes, since the space of derivations over $F$ has rank one. The kernel of $\partial$ is $F^p$, for $[F:F^p]=p$ by the separable coordinate $x$ (compare the two quadratic extensions of $\mathbf F_p(x)$ and $\mathbf F_p(x^p)$). In particular $\partial^{p-1}x$ is a $p$-th power with no possible pole except at zero of order at most $p+1$. Its $p$-th root has at worst a simple pole and must be constant on the genus-one curve. This proves constancy of $c$.

## 2. Keeping one more order before differentiation

In characteristic zero put $f=\Psi_p(x^3)/\Psi_p(0)$ and
$$
                           Z=\frac{\partial f}{p f}.
$$
The functions are integral at the generic point of the good fiber over $p$, using $f\equiv1\bmod p$. By the same divisor and automorphism proof as [the split differential calculation, (5)](R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain.md) with the endomorphism $[p]$ of degree $p^2$,
$$
                      \partial Z=p(x-x\circ[p]).
$$
It follows that $Z\bmod p=\partial W_p(x^3)=H^p$ for some $H\in F$. Since $W_p(x^3)$ has exact pole order $p^2-1$, prime to $p$, its derivative has pole order $p^2$. Thus $H$ is regular away from zero, with exact pole order $p$. In particular $\partial H\ne0$, as otherwise its $p$-th root would have just one simple pole. Also $H$ is odd by inversion on the curve.

Lift $H$ arbitrarily to an integral function at the generic point over $p$, writing $Z=\widetilde H^p+pZ_1$ there. Divide the derivative identity by $p$ and reduce. As $[p]$ reduces to minus the square of Frobenius, this gives
$$
                  H^{p-1}\partial H+\partial\overline Z_1
                                                 =x-x^{p^2}.       \tag{3}
$$
Applying $\partial^{p-1}$ yields $-(\partial H)^p=\partial^{p-1}x$. Here is an elementary justification of the first term. In degrees below $p$ the Taylor operation
$$
                R\longmapsto\sum_{i=0}^{p-1}
                             \frac{\partial^i R}{i!}T^i
$$
is multiplicative modulo $T^p$. The polynomial for $\partial H$ is exactly the derivative of the polynomial $h(T)$ for $H$, since $\partial^p=0$. The coefficient of $T^{p-1}$ in $h^{p-1}h'$ is $h_1^p$ in characteristic $p$: as an integral identity it is the coefficient of $T^p$ in $h^p$, by differentiating the latter first. Multiply by $(p-1)!=-1\bmod p$ to obtain the assertion. The other two derivatives vanish as claimed because $\partial^p=0$ and $\partial(x^{p^2})=0$.

Thus $\partial H=c$ and $c\ne0$. Now $H-cU$ is a $p$-th power of a function having at most a simple pole at zero, hence constant, and is odd. So $H=cU$.

## 3. Recovering the remaining polynomial

As $\partial U=1$,
$$
                    \partial(W_p(x^3)-cU^{p+1})=0 .
$$
The difference is a polynomial in $x^3$, because $p+1=6k$. Its derivative forces all exponents of $S=x^3$ to be divisible by $p$, yielding the unique $B$ in (1). The second term $cU^{p+1}$ has pole order $p(p+1)$, strictly greater than that of $W_p$, so $B$ has degree $(p+1)/6=k$ and the stated leading coefficient. The constant term vanishes. Finally use $3k=(p+1)/2$ and $A(s)^p=A(s)$ to obtain (2). This gives an exact smaller test, without an assertion excluding all simultaneous supersingular solutions.

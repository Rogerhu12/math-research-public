# An explicit antiderivative for the entire inert power test

Let $p=6k-1>3$, and use the notation of [the differential decomposition](R2119-a-differential-decomposition-of-the-inert-first-order-polynomial-with-two-linear-size-factors.md). In particular $U=xyA(x^3)$, $\partial U=1$, and $a=a_{k-1}$ is the leading coefficient of $A$.

**Theorem.** The two undetermined data in that decomposition are
$$
                  c=1/a,\qquad B'(S)=-A(S)/6 .
$$
In particular write $I(S)=\sum_{\nu=0}^{k-1}a_\nu S^{\nu+1}/(\nu+1)$. Then **as polynomials** over the prime field,
$$
          6 W_p(S)=\frac6a S^{2k}(1+S)^{3k} A(S)^{p+1}-I(S)^p .    \tag{1}
$$
Thus the [inert test](R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant.md) at $s=-J/1728\bmod p$ is
$$
           \frac6a\left(\frac{1+s}{p}\right)
                   s^{2k}(1+s)A(s)^2-I(s)+b_{ij}=0 .              \tag{2}
$$
It takes $O(p)$ field operations using the same recurrence for $A$ (the consecutive denominators may also be inverted in a batch). Neither a division polynomial of quadratic degree nor operations in a torsion field are needed to evaluate the condition.

## 1. Two high derivatives

Work first in characteristic $p$. We have $\partial^{p-2}x=-cU$. Indeed these odd functions have the same derivative, and their difference is a $p$-th power with pole order at most $p$ at the origin and no other possible pole, hence constant. In the parameter $t=-x/y$ at zero, $x$ has leading term $t^{-2}$, $y$ has leading term $-t^{-3}$ and $\partial t$ has constant term one. Thus the leading coefficient of $\partial^{p-2}x$ in order $-p$ is $(-1)^{p-2}(p-1)!=1$. The leading coefficient of $-cU$ is $ca$. This proves $ca=1$.

We also have
$$
                           \partial^{p-1} x^{3k}=-x^p .            \tag{3}
$$
In fact this derivative is killed by $\partial$, and the pole order is at most $2p$ since $6k=p+1$. Its $p$-th root is therefore in the span of $1,x$. The constant term in that linear combination vanishes by the automorphism $[\omega]$: the input is invariant, so the derivative transforms by $\omega^{-(p-1)}=\omega^2$, the weight of $x^p$. The leading coefficient is $(p+1)(p+2)\cdots(2p-1)=-1\bmod p$, proving (3).

## 2. A second use of the derivative identity

Here the lift of the primitive matters. In characteristic zero lift $A$ by its identical recurrence over $\mathbf Z_{(p)}$, and lift $U$ by this polynomial. Then **exactly**
$$
               \partial\widetilde U=1+p\widetilde E,\qquad
             \widetilde E=\widetilde a\,x^{3k},
$$
since the last uncanceled derivative coefficient is $6k-1=p$. Let $f=\Psi_p(x^3)/\Psi_p(0)$, $Z=(\partial f)/(pf)$ as in the previous proof, and write $W=W_p(x^3)$, $B=B(x^3)$ during this calculation. Choose any integral lifts of $c,B$. The previous decomposition gives
$$
            \frac{f-1}{p}=\widetilde c\,\widetilde U^{p+1}
                               +\widetilde B^{\,p}+pR
$$
with $R$ integral at the generic point over $p$. Taking a derivative and dividing by $f$ gives, with the parenthesized expression read modulo $p$,
$$
 Z\equiv\widetilde c\,\widetilde U^p+
 p\left(c U^p(1+E)+B^{p-1}\partial B+\partial\bar R-c U^pW\right)
                                                          \pmod{p^2}.
$$
Use $\partial Z/p=x-x\circ[p]$ and reduce. Since $\partial W=c U^p$ this yields
$$
      x-x^{p^2}=c U^{p-1}+c U^p\partial E+
                \partial(B^{p-1}\partial B)+\partial^2\bar R-c^2U^{2p}.
$$
Apply $\partial^{p-2}$. By $\partial U=1$, $\partial^p=0$ and the Taylor identity of §2 of the previous proof, we obtain
$$
             -cU=-cU+cU^p\partial^{p-1}E-(\partial B)^p .
$$
Equation (3) and $ca=1$ give $(\partial B)^p=-(xU)^p$, hence $\partial B=-xU$. Reinstating the polynomial notation gives
$$
                 6yx^2 B'(x^3)=-x^2 y A(x^3).
$$
Since $B$ has degree $k<p$ and zero constant term this specifies it uniquely as $-I/6$. Substitution proves (1) and evaluation on the prime field proves (2).

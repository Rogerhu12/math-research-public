**已证明（中间结论）。**

# R67 supplement. The first divided digit of the secondary period on the original elliptic Miller divisor

Use the notation and sign $dK=V\,d\log\Phi$, $\Phi=pX^{-M}$, of the weight-two secondary comparison for the torsion numerator, where $M=p+1$ and $V=P_MJ_\ell$. The fourth-contact supplement constructs the actual target function $g_p$, having divisor $\sum_{i=1}^{M/4}[P(t_i)]-(M/4)[0]$ with each distinct image included once. For every sufficiently large inert $p$, on the given marked chart,
$$
 \begin{aligned}
 K_{*,\ell}&\equiv
  \sum_C\int_0^{t_C} V(t)\,P^*(d\log g_p)\pmod {p^3W},\\
 \frac{K_{*,\ell}}{p^2}
 &\equiv -x_*\frac{j_{\ell,M}}p
 \equiv x_*^2[Z^{2M}]J_\ell\pmod {pW}.
 \end{aligned}                                                    \tag{1}
$$
Here $C$ ranges over all $M$ outgoing cyclic subgroups, $W$ is a finite unramified integer ring defined below, $Z$ is the integral angular coordinate of tangent one, $x_*=Z(t_C)^M/p\in W^\times$, and $j_{\ell,M}=[X^M]J_\ell$ uses the marked Cayley period coordinate. The sum in (1) is taken before reduction, and no integrality of an individual summand is needed.

**Descent and the angular coordinate.** The center, fine level structure, morphism $P$, and coordinate $t$ are defined over a fixed number field. Work outside its ramified and bad primes, enlarge the local unramified field by $\mathbf Q_{p^2}$, and write $W$ for its integer ring. The inverse Frobenius marking that specifies the source of the CM fiber is a prime-to-$p$ marking on a fixed good Gaussian CM point. Its lifts, if needed, are defined after unramified extension by the unramifiedness of this prime-to-$p$ torsion. The set of all order-$p$ cyclic lines of this source, including the induced level structures on the quotient by the lines, is Galois stable, since every automorphism permutes the lines and commutes with the quotient maps. This descends the *unordered set* of distinct $P(t_C)$, with no assertion that a single $t_C$ is unramified. The line of functions with the prescribed principal divisor on $A_\ell$ has a unique element with leading Laurent coefficient one at its rational origin in the fixed parameter. This gives $g_p$ over ${\rm Frac}(W)$. The rational source function $H=t^{M(M-1)}g_p(P)^M$, the period $\Phi$, and the scalar normalizing their quotient at zero have coefficients over this same local field.

Let $A_\zeta$ be the genuine integral angular action, $X(A_\zeta)=\zeta X$ near zero, of the previous angular construction. Take
$$
   Z(t)=M^{-1}\sum_{\zeta\in\mu_M}\zeta^{-1}A_\zeta(t),
   \qquad x=Z^M/p .
$$
The coordinate $Z$ is integral with integral inverse and satisfies $Z(A_\zeta)=\zeta Z$. Use the marked normalization $X=t+O(t^2)$. Expressing $t$ as a series in $X$ shows that $Z=X+O(X^{M+1})$. The first nodes form one angular orbit, with $v_p(Z(t_C))=1/M$. Thus $x_*$ is independent of $C$, a unit fixed by Galois.

**An averaged estimate for analytic units.** Suppose $U(0)=1$ and both $U,U^{-1}$ are analytic on $v_p(Z)>1/e_2$ with coefficients over ${\rm Frac}(W)$, where $e_2=pM$. For $n\ge0$ the coefficients of both have valuation at least $-\lfloor n/e_2\rfloor$. Indeed neither can have a nonconstant term of norm greater than one on a closed subdisk centered at zero: the Newton polygon would then give an interior zero on a strict subdisk of the open domain. Approach its boundary and use the integer value group of $W$. Consequently $D=ZU'/U$ has the same coefficient bound, by the derivative multiplier $n$ and convolution. Averaging its differential over the actual action gives
$$
 P_M(d\log U)=\sum_{k\ge1}l_kx^k\,dx/x,\qquad
 l_k=\frac{p^k}{M}[Z^{Mk}]D,\qquad v_p(l_k)\ge k-\lfloor k/p\rfloor.       \tag{2}
$$
Writing $V=\sum_{j\ge1}v_j x^j$, one has $v_j=p^j[Z^{Mj}]J_\ell$ and $v_p(v_j)\ge j-v_p(j)$, since $dJ_\ell$ is integral in this smooth coordinate. By the torsion numerator identity $V(x_*)=0$, the unit $x_*$ gives $v_p(v_1)\ge2$. In particular all $v_j$ lie in $p^2W$. For the *mean* of the based primitives one obtains
$$
 \frac1M\sum_C\int_0^{t_C} V\,d\log U
  =\int_0^{x_*} V\,P_M(d\log U)
  =\sum_{j,k\ge1}\frac{v_j l_k x_*^{j+k}}{j+k}\ \in p^3W.              \tag{3}
$$
Equality is by pullback on the entire orbit and invariance of $V$. If $j+k<p$, use $v_j\in p^2W,\ l_k\in pW$. For $j+k\ge p$, use $v_p(j)\le j/p$, $v_p(j+k)\le(j+k)/p$, to bound the valuation below by $(j+k)(1-2/p)\ge p-2$. This also gives convergence for fixed $p$.

Apply (3) to $U=\Phi/(cH)$, an analytic unit on the pre-even domain by the actual divisor computation, and also to $U=t/Z$, an integral analytic unit normalized at zero. The mean of $\int V\,d\log Z$ is $M^{-1}\sum_jv_jx_*^j/j\in p^2W$: the first two indices use $v_j\in p^2W$, and the remaining indices satisfy $j-2v_p(j)\ge2$. As $M-1=p$, the explicit $M(M-1)d\log t$ in $d\log H$ contributes zero modulo $p^3W$. The first equality of (1) follows; $V\,P^*d\log g_p$ is regular even at the first nodes and the center since $V$ vanishes there.

**The normalized digit.** The angular analytic function
$$
                    H_0=Z^{-M}(Z^M-px_*)^M
$$
has the same divisor on the pre-even disk. The quotient of $\Phi$ by a normalized multiple of $H_0$ meets precisely the hypotheses of (3). On the radial quotient $d\log H_0=-dx/x+M\,dx/(x-x_*)$. Therefore $K_{*,\ell}$ modulo $p^3W$ is the integral from zero to $x_*$ of $V$ times this form. Replacing $V$ there by $v_2 x(x-x_*)$ preserves the integral modulo $p^3W$. To check the denominators explicitly, write the difference as a convergent sum
$$
               \sum_{j\ge3}v_j\,(x^j-x_*^{\,j-1}x).
$$
The bracket divided by $x$ or $x-x_*$ is an integral polynomial of degree at most $j-1$; integrating to a unit costs at most $\lfloor\log_p j\rfloor$. Hence each term has valuation at least $j-v_p(j)-\lfloor\log_p j\rfloor\ge3$ for $p\ge7,\ j\ge3$, tending to infinity. Direct integration now gives
$$
       K_{*,\ell}\equiv \tfrac{M+1}{2}\,v_2 x_*^2
                   \equiv- v_1 x_* \pmod {p^3W}.
$$
Use the first-node equality for the last congruence and $(M+1)/2\equiv1\bmod p$. Since $Z=X+O(X^{M+1})$, $v_1=p j_{\ell,M}$; the displayed identities give both remaining expressions in (1). These equalities concern the original divided elliptic digit for each sufficiently large inert prime. They leave open infinitude of primes where either of the two digits or secondary endpoints is nonzero.
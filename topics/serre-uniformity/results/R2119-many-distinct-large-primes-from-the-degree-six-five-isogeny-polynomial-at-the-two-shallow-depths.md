# Many distinct large primes from the degree-six five-isogeny polynomial at the two shallow depths

Suppose $E/\mathbf Q$ is non-CM with integral $J$, actual nonsplit-normalizer prime $p>37$ of rotation field $M=\mathbf Q(\sqrt{-3})$, $p\equiv2\bmod3$, and a rational comparison $E[p]\simeq A_C[p]$ with $A_C:y^2=x^3+C$. Use
$$
                     f_J(t)=(t^2+10t+5)^3-Jt .
$$
We have $3\mid J$ and $5\mid J$. The following implications hold **at every depth**. If $q\ge7$ is a prime congruent to $2$ or $3$ modulo five and $f_J$ has a root modulo $q$, then
$$
      q\ne p,\qquad
      q>p^2/16,\qquad
      q>p^2/4\quad\text{if }q\equiv2\bmod3 .                        \tag{1}
$$

**Theorem.** Suppose $b=v_5J$ is one or two. There exists a residue class $u_0\bmod10$ of even numbers, determined by $b$ and $J/5^b\bmod5$, such that for **every** integer $u\equiv u_0\bmod10$ some prime counted by (1) divides $f_J(5u)$ to odd order. In any interval of $\lfloor p^2/16\rfloor$ consecutive integers $u$, at least
$$
                         \frac16\left\lfloor
                         \frac{\lfloor p^2/16\rfloor}{10}
                         \right\rfloor
$$
distinct such primes occur. Thus the polynomial values in the interval require $\gg p^2$ distinct primes exceeding the quadratic threshold. These primes need not divide $J$. The deep case $v_5J\ge3$ is treated by a different [ordinary class test](R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md).

## 1. The local comparison at a root

The exact comparison of integer traces in §1 of the ordinary class test uses no depth assumption at five. It works for every $q\ne p$ with $4\sqrt q<p$, at any Tate prime other than $q$. In particular, on a common good reduction extension the two special curves have the same trace, and hence are simultaneously ordinary or supersingular. At three and five the equianharmonic curve has supersingular reduction after acquiring good reduction. At three this also follows directly by reducing the invariant zero. In both characteristics the only supersingular invariant is zero. For example, in odd characteristic, after completing the square the Hasse invariant is the coefficient of $x^{q-1}$ in the $(q-1)/2$ power of the monic cubic on the right. At three this is the quadratic coefficient, and at five on a short model it is twice the linear coefficient. Thus $3\mid J$ and $5\mid J$.

Let $q\ge7$ be nonsquare modulo five, and $t$ be a root modulo $q$. It is nonzero. Put
$$
     A=t^2+10t+5,\qquad B=t^2+4t-1,\qquad G=t^2+22t+125 .
$$
We have $J=A^3/t$ in the residue field and $A^3-1728t=B^2G$. The discriminants of $A,B$ are $80,20$, nonsquares by quadratic reciprocity. Hence $J\ne0$ modulo $q$. If $J=1728$ there, the equality $G=0$ gives $q\equiv1\bmod4$ by its discriminant $-16$. Such reduction is ordinary.

When $J$ is different from $0,1728$ modulo $q$, every elliptic curve of this invariant over $\mathbf F_q$ has a rational cyclic five-isogeny. Here are direct details. Take $r$ with $r-1/r=t+11$. The Tate normal model
$$
        y^2+(1-r)xy-r y=x^3-rx^2
$$
has discriminant $r^5(r^2-11r-1)\ne0$, invariant $A^3/t$, and $P=(0,0)$ has order five. In fact $2P=(r,r^2)$ and $3P=(r,0)$. If $r$ is not rational over the residue field, its conjugate is $-1/r$. The substitution
$$
               x=r+r^2 X,\qquad y=r^2+r^3 X+r^3 Y
$$
transforms the equation to the same model with parameter $-1/r$, taking its marked point to $2P$. Thus the marked subgroup is preserved by descent. All isomorphisms to a fixed curve of this invariant differ by sign, so its transferred subgroup is rational over $\mathbf F_q$. Consequently on any such curve the Frobenius discriminant is a square or zero modulo five.

At the coefficient prime $q=p$ the reduction after acquiring good reduction is supersingular, by §3 of the ordinary class test. The $1728$ case above is therefore impossible. In the other case a curve of the given invariant over $\mathbf F_p$ has trace zero and a rational five-isogeny, forcing $-p$ square modulo five, impossible. This proves $q\ne p$.

## 2. Trace separation at all remaining primes

For $q\ne p$ as above the source admits a quadratic twist with good reduction over $\mathbf Q_q$. Indeed geometric inertia acts faithfully on $p$-torsion, and its order divides six by comparison with $A_C$. As $J$ is nonzero modulo $q$, the valuation of the discriminant is divisible by three. On a short model the inertia order is $12/\gcd(12,v_q\Delta)$ by direct scaling, hence it divides two. The same is true of the companion, and a common quadratic twist kills inertia on both because their representations agree and inertia acts by scalars. They now have good reduction, with traces congruent modulo $p$.

If $q\equiv2\bmod3$, the companion trace is zero. The source trace cannot vanish. For invariant $1728$ this follows from ordinarity, and otherwise it follows from the five-isogeny and nonsquareness of $-q$ modulo five. Therefore $p\le2\sqrt q$.

For $q\equiv1\bmod3$, the companion is ordinary with Frobenius in $M$. Its discriminant is $-3y^2$ for some integer $y$. At invariant $1728$ the source is ordinary with Frobenius generating $\mathbf Q(i)$, so the two traces are different. Otherwise the discriminant on the source is square or zero modulo five. Equality of traces would force $5\mid y$ since $-3$ is nonsquare modulo five. Then the common trace squared equals $4q$ modulo five, contradicting the choice of $q$. Thus $p\le4\sqrt q$. Neither threshold can be attained by a prime, proving (1).

## 3. A progression with a forced odd valuation

Write $J=5^b j$ and take $u$ even. Then $f_J(5u)$ is odd and prime to three, the latter since $3\mid J$ and $t^2+10t+5$ has no root modulo three. We have
$$
          f_J(5u)=125(5u^2+10u+1)^3-5^{b+1}ju .
$$
For $b=1$ choose $u\bmod5$ with $-ju$ nonsquare. For $b=2$ choose $u\bmod5$ with $1-ju$ nonsquare. In each case the quotient by $5^{b+1}$ reduces to that nonzero nonsquare, proving also that the polynomial value is nonzero. Since $-1$ is a square modulo five, some prime $q\ge7$ nonsquare modulo five occurs to odd valuation. This proves the progression assertion. In the stated interval a fixed $q$ accounts for at most six integers, since the interval length is smaller than $q$ by (1) and $f_J(5u)$ has degree six modulo $q$. Counting the progression gives the result.

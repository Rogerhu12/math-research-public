# A linear height over conductor gain from binary vanishing alone

Let $(E,p)$ be an actual sufficiently large non-CM exceptional pair, $K$ its Cartan field, $J=j(E)=A/B$ in lowest terms with $B>0$ and $H=h(J)$. Suppose $\lambda,1-\lambda$ are $p$-th powers in $L=\mathbf Q(E[2])$ for an ordered Legendre parameter. No ternary condition is imposed.

**Theorem.** One rational quadratic twist $E_1$ satisfies
$$
 \log N(E_1)+\log N(E_1^K)+\log|D_K|\ll H/p .
$$
For every $m\ge1$, writing $L_m=K(E_1[m],E_1^K[m])$, one has
$$
                \log\operatorname{rd} L_m\ll H/p+\log(2m).
$$
More precisely the following *full depths*, summed over $q\nmid6p$, satisfy
$$
 \sum_{\substack{q\mid A\\3\nmid v_q(A)}}v_q(A)\log q+
 \sum_{\substack{q\mid A-1728B\\2\nmid v_q(A-1728B)}}
                         v_q(A-1728B)\log q\ll H/p.               \tag{1}
$$
Thus the error terms in the radical and low-degree unit-equation bounds of [the conductor theorem](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) and [the unit-equation hierarchy](R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant.md) can use $1/p$ in place of $\eta$ on this branch.

## A root at each elliptic contact

By [the binary zero theorem](R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md) there is a true pole. Every pole has $q\equiv\pm1\bmod p$ and order divisible by $p$ by Tate uniformization and the nonsplit normalizer. Thus $H/p\ge\log(p-1)$, absorbing $1+\log p$.

Work in $F=L(\zeta_3)$ of degree at most twelve. All six anharmonic transforms $x$ of $\lambda$ and their complements have unique $p$-th roots there. The same holds after multiplication by any sixth root of unity. Each resulting root $U$ has
$$
                    h(U)=H/(6p)+O(1/p)
$$
by the degree-six formula for $J$. Each nonzero $U-1$ therefore has height $O(1+H/p)$.

At a place over a prime in the first sum of (1), all ordered parameters are units away from $0,1,\infty$ by the Legendre formula. The reduction of $\lambda$ equals that of one of the two primitive sixth roots $\theta$. The factorization
$$
            J=256(1-\lambda+\lambda^2)^3/
                              (\lambda^2(1-\lambda)^2)
$$
gives $v(\lambda-\theta)=v_q(A)/3$ for $v(q)=1$. Since $\theta$ is unramified at $q$, inertia acts nontrivially on $\lambda$. Its permutation belongs to the order-three stabilizer of the reduced parameter. Choose $\tau$ giving $\tau\lambda=1/(1-\lambda)$. Write
$$
             U^p=\lambda/\theta,\qquad V^p=(1-\lambda)/(1-\theta).
$$
The identities $\theta(1-\theta)=1$ and $\theta^3=-1$ give
$\tau U=V^{-1}$ and $\tau V=U/V$ by uniqueness. Inertia fixes the residue field, so $\bar U=\bar V^{-1}$ and $\bar V^2=\bar U$. Both reductions have order dividing $p$ and hence equal one. As $q\ne p$,
$$
                        v(U-1)=v_q(A)/3.
$$

At a place over the second sum choose $x$ with reduction $-1$. Indeed
$$
 J-1728=64(x+1)^2(x-2)^2(2x-1)^2/(x^2(1-x)^2),
$$
and the three special values are interchanged by the six transforms. Now $v(x+1)=v_q(A-1728B)/2$ is nonintegral, so inertia acts nontrivially and a generator of its image acts by $x\mapsto1/x$, the unique nonidentity stabilizer. For $W^p=-x$ this gives $\tau W=W^{-1}$. Hence $\bar W=1$ since its order also divides $p$, and
$$
                         v(W-1)=v_q(A-1728B)/2.
$$

No root used in either estimate is identically one because $E$ is non-CM. Sum the positive finite valuations over all places of $F$ with weights $[F_v:\mathbf Q_q]/[F:\mathbf Q]$. For each of the boundedly many possible functions this costs at most its height by the product formula. This proves (1), without a discriminant error.

## Twists and division fields

Use the squarefree twist in Section 2 of the conductor theorem. Explicitly at $q\ge5$ of integral reduction outside the two defect sets, the minimal discriminant exponent is divisible by six, and if it is six a uniformizer twist followed by minimalization gives good reduction. At true poles use a uniformizer twist exactly in the potentially multiplicative additive case. The needed parities can be imposed by one rational squarefree integer. The log radical of the poles is at most $H/p$ and the prime $p$ alone costs $O(H/p)$. At primes at least five the conductor exponents are at most two, and at two and three they are absolutely bounded as in that theorem. This proves the estimate for $E_1$.

The projective representation is unchanged. The quadratic field $K$ is unramified outside $pN(E_1)$, so its discriminant satisfies the same logarithmic bound. The twist by $K$ adds bad primes only on this support. Finally the different estimate of Section 3 there bounds the log root discriminant by the log radical of the ramified primes plus $\log [L_m:\mathbf Q]$, and the degree is at most $2m^8$. This proves the assertions for all $m$ simultaneously.

In particular the stable Faltings height divided by $\log N(E_1)$ is $\gg p$ in this branch. This gives no upper bound for $H$ itself.

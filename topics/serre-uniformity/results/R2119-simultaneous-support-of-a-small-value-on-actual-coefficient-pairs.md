# Simultaneous support on actual coefficient pairs at a small normalized value

Take two distinct actual rotation fields $K_1,K_2$, their product sign $\lambda$ and an enlarged selection as in [the determinant threshold theorem](R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold.md). Let $X\to\infty$, and suppose that for fixed $A,\nu>0$
$$
        \operatorname{cond}\lambda\le X^A,\qquad W_\lambda\ge X^\nu .
$$
Let $S_i$ be the set of **all** coefficient primes $37<r\le X^A$ giving field $K_i$, adding their first levels to the selection if necessary. Such enlargement cannot decrease $W_\lambda$. Assume both sets are nonempty. Write
$$
           \delta_r=(\cdot/r),\qquad
           \eta_r=\delta_r\lambda^{(r-1)/2}.
$$

**Theorem (proved).** If any nonprincipal quadratic character $\psi$ of conductor at most $X^A$ satisfies $L(1,\psi)/L(1+1/\log X,\psi)\to0$, then eventually
$$
      1\ne\psi\in\bigcap_{r\in S_1,\ s\in S_2}
                        \langle\eta_r,\eta_s\rangle .               \tag{1}
$$
This requires a singleton set. If just one set is a singleton $\{r\}$ then $\psi=\eta_r$. In particular if both sets have size at least two, all nonprincipal quadratic characters of conductor $\le X^A$ have normalized values bounded below by a positive constant depending only on $A,\nu$, for sufficiently large $X$.

**Proof.** Otherwise choose a violating pair on a subsequence. By [the determinant tests](R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs.md), $\lambda,\eta_r,\eta_s$ are independent. The equations
$$
       \eta_r(g)=\eta_s(g)=1,\quad\lambda(g)=\psi(g)=-1
$$
are consistent. Indeed if $\psi$ belongs to the span of the first three, its $\lambda$-coefficient is one by the violation of (1), and otherwise it is free. The compositum of the four fields has bounded degree and polynomial discriminant in $X$. By [the negative-coset theorem](R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) there is a positive reciprocal mass of such primes in $(X^{\nu/8},X^{\nu/4})$. No poles occur there since $q^2-1$ would be divisible by the whole selected product. Discarding divisors of $6rs\operatorname{cond}\lambda$, the common trace test gives $X^\nu\le W_\lambda\le 2\sqrt q$, impossible.

Finally, the involution $\delta\mapsto\delta\lambda^{\mathbf1_{\delta(-1)=-1}}$ of the entire quadratic character space is linear because $\lambda$ is even. Thus all the $\eta_r$ are simultaneously independent, being the images of the independent prime characters $\delta_r$. In these coordinates (1) permits support only on primes belonging to every pair. This gives exactly the assertions above. Uniformity follows by choosing a counterexample sequence if the lower bound fails.

In particular on the critical sequence one may take $X=B$ and increase $A$ by any fixed amount. If the small character is a product of both displayed auxiliary characters, every other coefficient in either field must escape every fixed power of $B$. If it is a single $\eta_r$, this holds for every other coefficient in the field of $r$. No restriction on the common ramification of the actual fields occurs here.

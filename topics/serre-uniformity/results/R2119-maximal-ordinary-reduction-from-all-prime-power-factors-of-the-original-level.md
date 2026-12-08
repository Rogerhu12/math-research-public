# Maximal ordinary reduction from every prime-power divisor of the original torsion level

**Status and scope.** Proven. The complete 7138-character source facd35fe5b45dc0ce4deec4115daa320b2322cee was independently read by height and kummer after the root proof; both verified the finite multiplication quotient and the same-input modular consumer. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. This supplements the fixed-probe argument in [the original auxiliary two-isogeny theorem](R2119-a-rational-two-isogeny-at-the-original-poles-and-mandatory-residual-conductor-primes.md) by using the complete original torsion level. All probes below are actual rational primes; no assertion about infinitely many prime values of a quadratic polynomial is used.

## 1. A finite-field lemma with the full level

Let $q>3$ be prime, and let $E_0,A_0$ be elliptic curves over $\mathbf F_q$. Suppose $A_0$ is ordinary and its geometric endomorphism ring is the maximal order $\mathcal O_k$ of an imaginary quadratic field. Let $\pi$ be its Frobenius, and put
$$
 \mathbf Z[\pi]=\mathbf Z+v\mathcal O_k,\qquad v\ge1.
$$
Let $M\ge1$ satisfy
$$
 (M,q)=1,\qquad 4\sqrt q<M,\qquad v\mid M,
$$
and suppose the actual finite Galois modules $E_0[M]$ and $A_0[M]$ are isomorphic. Then
$$
                 \operatorname{End}_{\overline{\mathbf F}_q}(E_0)=\mathcal O_k.
                                                               \tag{1}
$$

The trace congruence modulo $M$ and the two Hasse bounds show that the traces are equal as integers. This trace is prime to $q$, so $E_0$ is ordinary. Its rational endomorphism algebra is $k$ and its endomorphism order is $\mathcal O_f=\mathbf Z+f\mathcal O_k$ for some $f\mid v$, because it contains its Frobenius order. Choose a basis $\mathcal O_k=\mathbf Z+\mathbf Z\omega$ and identify the Frobenius of $E_0$ with $\pi$ under one of the two isomorphisms of these quadratic algebras. Write $\pi=c+v\omega$ with $c\in\mathbf Z$; changing the sign of $\omega$ if necessary makes this coefficient the positive conductor $v$.

Fix any $\ell^a\parallel v$. On $A_0[\ell^a]$ the endomorphism $\pi-[c]$ vanishes, because it is $[v]\circ[\omega]$. The actual torsion isomorphism and the fact that $\ell^a\mid M$ give the identical vanishing for the Frobenius of $E_0$. Since $\ell\ne q$, multiplication $[\ell^a]:E_0\to E_0$ is the quotient by the finite étale subgroup $E_0[\ell^a]$. The vanishing therefore factors as an actual geometric endomorphism:
$$
             \pi_{E_0}-[c]=[\ell^a]\circ u_\ell,\qquad
             u_\ell\in\operatorname{End}_{\overline{\mathbf F}_q}(E_0).
$$
Under the chosen quadratic identification this endomorphism is
$$
                         u_\ell=(v/\ell^a)\omega .
$$
Membership in $\mathcal O_f$ forces $f\mid v/\ell^a$. In particular $\ell\nmid f$. Doing this for every prime divisor of $v$, and using $f\mid v$, gives $f=1$. When $v=1$ this is already true from the Frobenius order. This proves (1). The argument also covers $\ell=2$; it uses the actual multiplication quotient and does not require a classification of integral Tate lattices.

## 2. New ordinary probes on the same five-field curve

Return to a five-field record with $d=11,19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, actual non-CM $E/\mathbf Q$, fixed maximal-order CM curve $A=A_d$, and the original simultaneous marking $E[N]\simeq A[N]$, with even $N$. Keep the primitive $I,V=Q^*$ and the auxiliary $B_\xi$ of the cited theorem.

Take any odd positive divisor $v\mid N$ and any odd integer $t$ such that
$$
 q=\frac{t^2+dv^2}{4}>3\ \text{is prime},\qquad
 q\nmid dN,\qquad 4\sqrt q<N.                                  \tag{2}
$$
Then
$$
                              q\mid I V.                      \tag{3}
$$
This permits $v>1$ and replaces the former inequality involving a single original prime by the inequality involving the full original $N$.

The integer $\pi=(t+v\sqrt{-d})/2$ has prime norm $q$, so $q$ splits in $k$ and the Frobenius of $A$ is one of $\pm\pi,\pm\bar\pi$. This follows from the principal prime ideal and the two units of $\mathcal O_k$, since $h(k)=1$. Its Frobenius order has conductor $v$. The curve $E$ has good reduction at this $q$ in the common reconstructed normalization: possible bad primes outside $2,3,d$ are original poles, and a split original pole has $q\ge(N-1)^2$ by the original CM scalar Frobenius bound. This is incompatible with (2). The same bound also shows that the displayed finite list of probes imposes no extra assumption on the denominator of $J$.

Specialization of the actual marking at the good prime $q\nmid N$ yields the finite-field module isomorphism at level $N$. Section 1 therefore gives maximal geometric endomorphism order for $\overline E_q$. Its geometric invariant is $j_d\bmod q$, as the maximal order of this field has class number one. This invariant is different from $0$ and $1728$: otherwise the ordinary endomorphism field would contain respectively $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$, neither of which equals $k$.

For clarity, the factor selection still uses the actual two-torsion marking. Since $t,v,q$ are odd, the characteristic polynomial of $\pi$ modulo two is $x^2+x+1$. Frobenius is a three-cycle on the three nonzero two-torsion points. In the six distinct marked directions over the invariant $j_d$, rational directions correspond to the centralizer of this three-cycle in $S_3$. These are exactly the identity and the two three-cycles. As proved by integral interpolation in §2 of the auxiliary theorem, their original factors are respectively $Z$ and $Q=(AX+BZ)^2+dZ^2$; the transposition factor has no rational direction. Thus $q\mid ZQ$. Every prime dividing $2A$ is inert in these five fields, whereas $q$ is split, so $q\nmid c$ for the actual content $c\mid2A$. As $I=2Z/c$ and $V=Q/c^2$, this proves (3). In particular $B_\xi$ is genuinely multiplicative at every such probe.

## 3. The common residual representation tests all probes

Fix one original exceptional $p>37$, and let $D_p$ be the odd squarefree integer formed from the primes whose valuations in $dI^2V^2$ are not divisible by $p$. Suppose $p\nmid D_p$. For the **same** normalized weight-two eigenform $f$ and coefficient prime $\mathfrak p\mid p$ of the auxiliary theorem, each prime $q$ in (2) with $q\nmid D_p$ satisfies
$$
 a_q(f)\equiv\epsilon_q(q+1)\pmod{\mathfrak p},\qquad
 \epsilon_q\in\{1,-1\}.                                        \tag{4}
$$
All these primes are different from $p$, since they split in $k$ whereas the original $p$ is inert. Thus for every such $q$,
$$
 p\le(q+1+2\sqrt q)^{\max(1,\dim S_2(\Gamma_0(256D_p)))}.         \tag{5}
$$
The proof is exactly the nonzero algebraic-integer norm argument in the auxiliary theorem, now with the maximal-order assertion supplied by the entire original level. It applies even when $q$ is too large for $4\sqrt q<p$.

One may also use all the norms in (4) simultaneously for the one eigenform and the one coefficient prime; the signs are the genuine multiplicative signs of $B_\xi$ at the individual probes. If $p\mid D_p$, retain the separate elementary bound $p\le D_p$ from the same theorem. The residual conductor support can still vary without bound for general original records. These statements do not replace it by a fixed support or assert a bound for every original exceptional prime.

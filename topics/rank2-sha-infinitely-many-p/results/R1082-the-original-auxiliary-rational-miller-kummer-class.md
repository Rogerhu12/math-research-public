# An auxiliary-prime realization of a nonzero rational Kummer class

The full divisors and the rational normalization are those of [the original rational Miller theorem](R1082-the-original-rational-miller-value-of-the-two-cm-packets.md). This result constructs an actual nonzero Kummer class; it does not assert the original projected Selmer comparison.

Let $p$ be any sufficiently large study prime distinct from $2,3,7,137$, and let $K=\mathbf Q(\sqrt{137})$. The preceding Miller calculation at an auxiliary prime $q\equiv67\bmod168$ with $(137/q)=1$ gives a rational number
$$
             A_q=F_{137,q}(\mathcal D_{1,q})\in\mathbf Q^\times
$$
from the entire pair of marked CM divisors of discriminants $-5q$ and $-685q$. Its residue at $q$ is $U^{32}$ or $U^{-32}$, where $U=(49+5\sqrt{137})/(49-5\sqrt{137})$. One can choose infinitely many such $q$ for which $A_q$ represents a nonzero class in $\mathbf Q^\times/\mathbf Q^{\times p}$, detected in the unramified local unit quotient at $q$.

The two primes of $K$ over $2$ are split. The numerator and denominator in $U$ have product $-1024$ and sum $98$. Each is even at either $2$-adic place, and their sum has valuation one. Their valuations are therefore $1$ and $9$ in some order at one place and in the opposite order at the conjugate place. Hence the valuations of $U$ are exactly $8,-8$. Set $L=K(\mu_{168p})$. At either place over $2$, the cyclotomic ramification index divides $4$. In particular $U\notin L^{\times p}$ for odd $p$. Put $M=L(\sqrt[p]{U})$. This is Galois over $\mathbf Q$: under every automorphism of $L$ the element $U$ is sent to itself or to its inverse. Its Galois group over $L$ is the full cyclic group of order $p$.

The field $K$ is disjoint from $\mathbf Q(\mu_{168p})$ as its conductor is $137$. Prescribe in $\mathrm{Gal}(L/\mathbf Q)$ an element $g$ fixing $K$ and $\mu_p$ and acting by the power $67$ on $\mu_{168}$. This element has order $d=6$. Any lift $x$ to $M$ commutes with $\mathrm{Gal}(M/L)$ because it fixes $U$ and $\mu_p$. Thus, with $\tau$ a generator of this latter group,
$$
                       (\tau^a x)^d=\tau^{ad}x^d .
$$
Choose $a$ so the right side is nontrivial. Chebotarev provides infinitely many rational primes $q$ with Frobenius conjugate to $\tau^a x$, away from the finitely many ramified places. Each such $q$ satisfies the congruence and splitting conditions of the Miller formula and $q\equiv1\bmod p$. At a place of $L$ over $q$ the residue degree is $d$; the nontrivial $d$th power is precisely its Frobenius in $M/L$. Consequently $U$ is not a $p$th power in $\mathbf F_{q^d}$, hence is not a $p$th power in the subfield $\mathbf F_q$ where its chosen reduction lies. The choices of places interchange $U$ with $U^{-1}$ and leave the assertion unchanged. Since $32$ is prime to $p$, the actual rational $q$-unit $A_q$ is not a $p$th power modulo $q$. Hensel's lemma identifies the local Kummer class with the nontrivial class of this residue. Thus its global rational Kummer class is nontrivial.

If the study prime also lies on the original ray and one wishes to put the same two quadratic fields into $B_{p,\infty}$, one may impose $(5/p)=1$ on the study primes. Then $(-5q/p)=(-5/p)=-1$ since $q\equiv1\bmod p$ and $p\equiv3\bmod4$. As $(137/p)=1$, both CM fields of the genuine Miller norm are inert at $p$. This optional subray is compatible by the Chinese remainder theorem. The structural ramified lifts in the nonpower computation remain at $q$. The objects at $p$ are then the unramified quadratic CM embeddings there. The rational Kummer class has coefficients $\mu_p$ and no map from it to the required $h_1$ adjoint projection or to the original elliptic Selmer class is asserted.

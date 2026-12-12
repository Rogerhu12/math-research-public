# R2467 — A large-order bound for the two CM Frobenius roots and the local range of the genuine angular rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-large-order-bound-for-the-two-cm-frobenius-roots-and-the-local-range-of-the-genuine-angular-rows.md)。以下保留全部证明正文。

# A large-order bound for the two CM Frobenius roots and the local range of the genuine angular rows

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Fix $0<\beta\le1$. Consider pairs of good split rational primes $q,r$ with $X\le q\le2X$, $r\ge X^\beta$ and $r\mid q-1$. Let $A,B\in\mathbf F_r^\times$ be the eigenvalues of Frobenius at $q$ on the two CM lines of $E[r]$, with either choice of the place above $q$. They satisfy $B=A^{-1}$ and have the same multiplicative order $h(q,r)$. For every $H\ge1$, the number of these pairs with $h(q,r)\le H$ is
$$
                        O_\beta\!\left(H^2(\sqrt X+X^{1-\beta})\right).
                                                                    \tag{1}
$$
This bound also holds for any fixed elliptic curve over $\mathbf Q$ with CM by the Eisenstein integers, allowing its fixed bad-prime exclusions. It is a count of pairs, including possible different large prime factors of a single $q-1$.

Put $\kappa=\min(1/4,\beta/2)$. For any $0<\epsilon<\kappa$, outside $O_\beta(X^{1-2\epsilon})$ pairs the orders exceed $X^{\kappa-\epsilon}$. In particular for the [positive-proportion large-factor conductor family](../notes/2026-12-12-a-logarithmically-sharpened-three-quarter-bound-for-the-entire-auxiliary-primary-on-a-positive-proportion-of-split-conductors.md) with $\beta>2/3$, the lower bound is $X^{1/4-\epsilon}$ after power-saving exceptions. The same conclusion applies on every subset of that family; a positive proportion remains positive after this deletion.

## An elementary count with the CM trace

There are $\pi_q,\bar\pi_q\in\mathcal O_K$ with norm $q$ and sum $a=a_q$. In particular
$$
                      4q=a^2+3b^2,\qquad |a|,|b|\ll\sqrt X
$$
for an integer $b$. Define the monic polynomial with distinct roots
$$
       P_H(T)=\prod_{z}\big(T-z\big),\qquad
       z=\xi+\xi^{-1},\quad \xi\ \text{a root of unity of order at most }H .
$$
Its roots are algebraic integers closed under Galois, so $P_H\in\mathbf Z[T]$. They lie in $[-2,2]$, and the degree is $O(H^2)$. If $h(q,r)\le H$, lift $A$ to a root of unity of the same order at a place above $r$. Reduction of its sum with its inverse gives $a\bmod r$. Therefore $r\mid P_H(a)$.

If $P_H(a)\ne0$, its absolute value is at most $(|a|+2)^{O(H^2)}$. The number of distinct prime divisors at least $X^\beta$ is $O_\beta(H^2)$. For each fixed pair $(a,r)$, the condition $q\equiv1\bmod r$ gives $3b^2\equiv4-a^2\bmod r$, with at most two residue classes for $b$. Finitely small excluded $r$ are absent for large $X$. Hence there are $O(1+\sqrt X/X^\beta)$ choices of $b$, each determining $q$. Summing over $O(\sqrt X)$ traces gives (1). If $P_H(a)=0$, then $a$ is one of the five integers in $[-2,2]$. They yield $O(\sqrt X)$ values of $q$, and each $q-1$ has only $O_\beta(1)$ prime factors at least $X^\beta$. This completes the proof.

## Study-prime digits available at an auxiliary prime

Use the fixed field $F$ with the actual marked CM quotient and the [exact Kummer rows](../notes/2026-12-12-simultaneous-integral-kummer-control-of-the-exact-angular-rows-with-one-digit-separation-from-the-old-points.md). It contains the isomorphism between $E$ and $E_1$. At a place $w$ above $q$ of residue degree $f$ suppose first that the auxiliary is unramified in the fixed old field, as holds outside fixed primes. On the $\alpha$-oriented row of exponent $b$ the residual coefficient character is $\bar\Psi_\alpha\bar\vartheta^{-b}$, and on the opposite row it is $\bar\Psi_\rho\bar\vartheta^{-b}$, with $\vartheta=\Psi_\alpha/\Psi_\rho$. At $w$ the two values are respectively
$$
                                 A^{f(1-2b)},\qquad A^{f(-1-2b)}.     \tag{2}
$$
Indeed the two ordinary characters over $F$ can be computed using $E$ through its fixed isomorphism to $E_1$; the Frobenius at $w$ is the $f$th power of the indicated good split Frobenius. The residual unramified cohomology of a line at $w$ is its quotient by Frobenius minus one. Thus a nonzero unramified Kummer reading requires the corresponding value in (2) to be one. A further unramified finite-place twist whose residual Frobenius value has order dividing $d$ can only relax this necessary condition to
$$
                 h(q,r)\mid f d(1-2b)
                    \quad\text{or}\quad h(q,r)\mid f d(-1-2b)         \tag{3}
$$
on the respective orientation. A residue-degree extension is included by multiplying $f$. Products of finitely many characters use the order of their product at this Frobenius, and finite $r$-power twists reduce to one. The assertion addresses unramified local readings at $q$.

Consequently (1) excludes all such readings simultaneously on the range $fd\,|1\mp 2b|<X^{\kappa-\epsilon}$ at the nonexceptional pairs, with the sign in (3). This covers the actual $b=1$ target on the $\alpha$-line, its mirror, and a growing range of adjacent integral exponents. For the entire set of labels, put $h'=h/\gcd(h,fd)$. If $h'$ is even then neither congruence in (3) has a solution. If $h'$ is odd then at most one residue class of $b\bmod h'$ can contribute in each orientation. These are necessary conditions on the true local coefficient lines, independently of the global division depth of their points.

There is also an exact depth restriction at $q$ splitting completely in $F$. For $q\equiv1\bmod r^a$ write $\tilde A,\tilde B\in\mathbf Z_r^\times$ for the full CM Frobenius roots of $E$, so $\tilde A\tilde B=q$. The original exponent-one integral Kummer line has Frobenius
$$
                          \tilde A\,\omega(A/B)^{-1},
$$
with residual eigenvalue $B$. The length of its unramified local cohomology modulo $r^a$ is precisely
$$
          t=\min\big(a,v_r(\tilde A-1),v_r(\tilde B-1)\big).           \tag{4}
$$
If $B\ne1$ this length and the right side are both zero. Otherwise $A=B=1$, the Teichmüller factor is one, and the product congruence identifies the two truncated valuations. In particular $E[r^t]\subset E(\mathbf F_q)$, so $r^t\le\sqrt q+1$ by Hasse's bound. No finite residue extension can turn an already trivial restriction of the specific global local class into a nontrivial restriction. Formula (4) describes the whole unramified coefficient group at the original auxiliary.

The [effective simultaneous auxiliary](../notes/2026-12-12-one-effective-auxiliary-isolates-the-genuine-unit-angular-row-and-attains-all-original-primary-minima.md) enforces full splitting and produces large auxiliaries where this original row is visible. By (1)–(4), the small large-factor auxiliary sample normally has a different local behavior, even after many low-order twists or small extensions. Its integral quaternionic period can still be nonzero. The count does not imply that the original localization at the study prime has a nonzero first derivative for infinitely many $r$.
# Removing all large torsion slots from the unramified pair column

Use the notation of [the cubic loss theorem](R2119-bounding-the-raw-cubic-radicals-supplied-by-all-original-torsion.md). Let $\xi$ be a nontrivial quadratic character factoring through $F_0$ and let $D$ be a finite-dimensional subspace of $L^\times/L^{\times3}$ on which $G_{\mathbf Q}$ acts by the scalar $\eta\xi$. Suppose its Kummer extensions over $L$ are unramified away from three. Let $b_\xi$ count the actual exceptional primes $\ell>37$ with
$$
 \ell\equiv2\pmod3,\quad \varepsilon_\ell=\xi,\quad
              3\mid\#\bar\rho_{E,2}(I_\ell).
$$

**Theorem (proved).** The kernel of $D\to T^\times/T^{\times3}$ has dimension at most $14+b_\xi$. Moreover
$$
 b_{\varepsilon\delta}=0,\qquad
 b_\varepsilon=0\quad\text{if }p\equiv1\pmod3 .
$$

## 1. Isolating inertia at its own prime

Consider any one of the exceptional primes $\ell>37$ with $\ell\equiv2\bmod3$ and sign $\xi$ for which $3\nmid\#\bar\rho_{E,2}(I_\ell)$. A pro-three Sylow of $I_\ell$ acts trivially on every Tate module away from $\ell$, and maps onto a full three-Sylow of the residual Cartan at $\ell$.

Indeed $E$ is potentially good there. For a minimal short model let $v$ be the minimal discriminant valuation, and $e=12/\gcd(12,v)$. Over the maximal unramified field, adjoining the $e$-th root of $\ell$ suffices for good reduction by scaling by $\ell^{v/12}$, using integrality of $j$. The descent on the good special fiber is faithful of order $e$ by the scaling of the invariant differential. In particular if $3\mid e$ its order-three part acts nontrivially on binary torsion. An automorphism of a short Weierstrass model fixing all three distinct roots individually is at most a sign. Prime-to-$\ell$ torsion specializes equivariantly by good reduction, so $3\nmid e$. This gives the claim away from $\ell$. At $\ell$ use [R294, Theorem 294.1](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). Its exponent
$$
                1-v(\ell^2-1)/12
$$
is prime to three since $3\mid v$. This proves the residual assertion.

## 2. Restriction to the surviving slots

Use the inflation-restriction argument of §2 of the cubic loss theorem for $H=\operatorname{Gal}(T/F_0)$. The kernel under consideration gives invariant cubic characters over $L$ with sign $\xi$. At most one direction fails to lift to $H$, and then the inflation line has the very same sign $\xi=\delta$. All lifted characters in question, including the inflation line when applicable, vanish on all the pro-three inertia groups isolated in §1, because these groups fix $L$ and the characters over $L$ are unramified there. Thus the kernel dimension is bounded by the dimension of the simultaneous annihilator of these inertia groups in the $\xi$-character space of $H$. No rotation loss is needed because the starting action is scalar.

Pass to any finite adelic level supporting a given finite list of such characters. As in §3 there, filter by forgetting one prime-power coordinate at a time. At an isolated coordinate the kernel of forgetting contains the supported inertia image, and the latter surjects onto a full residual three-Sylow. The reduction kernel here is an $\ell$-group, so every allowed character restricts trivially to the forgetting kernel. After forgetting, the same condition still holds on all remaining isolated coordinates. All other contributions are bounded as in that theorem by $14+b_\xi$.

## 3. The two signs

If $\ell\ne p$ is counted by $b_\xi$, binary inertia has order three. By [the simultaneous inertia test in §2](R2119-adjacent-rotation-obstructions-in-two-actual-quadratic-class-groups.md), both $\varepsilon$ and $\delta$ take the value $-1$ on Frobenius at $\ell$, and $3\mid p+1$. But $\varepsilon_\ell$ takes value $-1$ by inertness at its own prime, ruling out $\xi=\varepsilon\delta$. If $\ell=p$ is counted, then $p\equiv2\bmod3$ already. Its binary inertia of order three forces the Frobenius sign $\delta$ to be negative by tame conjugation on this three-cycle, while $\varepsilon_p=\varepsilon$. Thus it cannot be counted for $\varepsilon\delta$ either. This proves both vanishing claims.

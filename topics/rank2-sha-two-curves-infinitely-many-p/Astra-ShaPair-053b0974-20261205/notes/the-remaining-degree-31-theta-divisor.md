# The remaining polynomial in the original 137 theta divisor

This is an exact finite algebra calculation for the original source, used while investigating its geometric relation to the marked Miller value. It gives no nonvanishing over varying study primes.

Let $A_{137}$ be the full polynomial fixed in [R43's polynomial supplement](../results/R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md), canonical blob 196cf1bc50cbaa0bbcdab245e4a3326234b9da39. That text proves
$$
 P_{137}(z)=U(z)^{137}A_{137}(X(z)),\qquad
 A_{137}(X)=16X(X^2-2X+5)B(X).
$$
The polynomial $B\in\mathbf Z[X]$ has degree $31$, constant term $17$, and leading coefficient $-2$.

**Finite conclusion.** The polynomial $B$ is irreducible over $\mathbf Q$.

To prove this, reduce its monic associate $-B/2$ modulo $11$ and $13$. Coefficients in the following lists are in ascending order.

- Modulo $11$ its two monic irreducible factors have coefficient lists
  $[5,9,0,3,4,3,1]$ and
  $[6,4,2,8,7,9,2,1,5,6,2,7,5,10,0,2,0,5,7,6,4,1,4,1,7,1]$.
  Their degrees are $6,25$.
- Modulo $13$ its three monic irreducible factors have coefficient lists
  $[9,5,1]$, $[11,8,1]$, and
  $[3,12,12,11,11,9,3,12,10,9,3,10,4,2,12,2,2,11,2,7,2,6,3,7,4,4,1,1]$.
  Their degrees are $2,2,27$.

The [self-contained certificate](../scripts/theta137-degree31-certificate.mjs) starts with the exact R43 integer polynomial and performs the division by $16X(X^2-2X+5)$. It then checks each product and verifies the factors by the finite-field criterion
$$
 X^{q^n}=X\bmod f,\qquad
 \gcd(f,X^{q^{n/r}}-X)=1\quad\text{for every prime }r\mid n.
$$
For completeness, this criterion implies irreducibility because the first equality makes every irreducible factor of $f$ have degree dividing $n$, without repetitions. A proper divisor of $n$ divides $n/r$ for some prime $r\mid n$, and is excluded by the second equality. The certificate also checks that the displayed factors are pairwise distinct.

By Gauss's lemma a rational factor of $B$ can be taken integral, and its leading coefficient divides $-2$. It therefore retains its degree modulo both $11$ and $13$. Its degree would have to belong to both subset-sum sets
$$
 \{0,6,25,31\}\quad\text{and}\quad\{0,2,4,27,29,31\}.
$$
The intersection is $\{0,31\}$. There is no proper rational factor, as claimed.

The root independently executed the certificate in V8 on 2026-12-06. It prints:

```json
{"exactDegree":31,"checks":[{"p":11,"degrees":[6,25],"allPassed":true},{"p":13,"degrees":[2,2,27],"allPassed":true}],"commonPossibleFactorDegrees":[0,31]}
```

This describes the fixed remaining divisor after the common torsion factors. It does not identify the original angular product with a fixed generalized-Jacobian point; that comparison still requires the actual theta or divisor correspondence, not an assumption that these remaining zeros are individual rational points.

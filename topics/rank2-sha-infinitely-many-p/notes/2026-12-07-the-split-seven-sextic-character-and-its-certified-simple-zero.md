# The reflected sextic character at the split prime 7 has a simple central zero

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(\delta-1)/2$, and choose the factor of $7$ where $\omega=2$. Tildes at this factor lift $\mathbf F_7^\times$ to the corresponding complex sixth roots of unity. For a unit modulo $2$ write $\omega_2(a)\in\mu_3$ for the lift of $a\bmod2$, and let $s_\delta(a)\in\{\pm1\}$ be the lift modulo $\delta$. At $17$ use the fixed identification of $\mu_6$ with its reductions in $\mathbf F_{289}$. All prime ideals below are prime to $2\delta\cdot7\cdot17$.

## The actual character

The original [R290 character](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md) has ideal finite part
$$
 e_0(a)=s_\delta(a)\omega_2(a)^{-1}(a\bmod17)^{-48}.
$$
Add the split angular factor $e_7(a)=\widetilde{\bar a/a}^{-1}$, with the ratio reduced at the chosen factor of $7$. For $m\equiv5\bmod6$ the formula
$$
 \lambda_m((a))=e_0(a)e_7(a)a^{2m+1},\qquad
 \xi_m=\lambda_m\,\mathrm N^{-m}
$$
descends through the six units. Indeed $e_0(u)=u^{-1}$ and $e_7(u)=u^2$. Its character at $m=-1$, conjugated on arguments, is the $(1,0)$ character
$$
 \nu((a))=\xi_{-1}((\bar a))=
 a\,s_\delta(a)\omega_2(a)(a\bmod17)^{48}\widetilde{\bar a/a}.
 \tag{1}
$$
Here $\bar a^{-48}=a^{48}\bmod17$ since the norm has order dividing $16$. The character is primitive of conductor $(2\delta\cdot7\cdot17)$. The four rational primes give nontrivial tame characters at their respective places, including both split factors of $7$. Its theta series has level $3\mathrm N(2\delta\cdot7\cdot17)=714^2$ and trivial nebentype.

In fact (1) is the CM character of the rational curve
$$
 E': y^2=x^3-28\cdot17^5=x^3-39755996.
 \tag{2}
$$
Here is a finite independent check of the identification, including its orientation. The CM character of (2) differs from the character of $y^2=x^3+1$ by the inverse sextic residue symbol of $-28\cdot17^5$, as in Silverman–Stange (proof of Theorem 19). The ratio has conductor dividing $(2\delta\cdot7\cdot17)$: at $7$ and $17$ the extension from a sixth root is tame; at $3$ the twisting parameter is $1\bmod9$, hence a sixth power; at $2$ it is $4$ times a sixth power, since $-7$ and $17$ are squares and cubes in $\mathbf Q_2$. The twist by $4$ factors through adjoining $\sqrt[3]{2}$, which is tame over $K_2$. Away from these primes the twist is unramified. Both $(1,0)$ characters thus differ by a finite ray character of the indicated modulus.

The CRT residue-unit group has cyclic factors of orders $2,3,6,6,288$. The attached [exact certificate](../scripts/certify_sextic_seven_reflected_rank.mjs) enumerates the subgroups obtained by adjoining these residue classes in order.

| Generator | Norm | Generated subgroup size |
|---|---:|---:|
| $1+\omega$ | $1$ | $6$ |
| $4+\omega$ | $13$ | $432$ |
| $4+3\omega$ | $13$ | $864$ |
| $5+2\omega$ | $19$ | $10368$ |
| $6+\omega$ | $31$ | $62208$ |

Since $K$ has class number one, these suffice for the finite-character comparison. The traces of (1) and the elliptic traces from direct point counts at $13,19,31$ are respectively $7,7,-4$. For each of these split prime generators $a$, the traces of the six unit multiples of $a$ are distinct (also directly checked). The two characters, with the same chosen infinity type, therefore agree on each generating ideal. The script separately checks every Dirichlet coefficient through $6000$ by both constructions.

## Certified derivative

Let $f=\theta_\nu$ and $E_1(x)=\int_x^\infty e^{-t}dt/t$. Directed integer intervals give
$$
\begin{array}{c|c}
 f(i/1428)&[-31.02,-31.01]\\
 f(2i/714)&[7.75,7.76]\\
 L'(f,1)&[9.98,12.09].
\end{array}
$$
The first two intervals give root number $-1$ by the Fricke transformation. The third uses the resulting formula $L'(f,1)=2\sum a_n E_1(2\pi n/714)/n$. For the first two sums the tail after $6000$ is bounded by $2\sum_{n>6000} n(9957/10000)^n<1/1000$, using $|a_n|\le2n$. For the derivative the tail after $1000$ is bounded by $4\sum_{n>1000}(9913/10000)^n<1/10$, since $2\pi n/714>1$ there. For all remaining terms the certificate uses a monotone left/right Riemann enclosure of $\int_0^{12} e^{-t}/(x+t)\,dt$ with mesh $1/128$; the omitted integral is at most $e^{-12}/(x+12)$. The script verifies both rational tail majorants.

Consequently (2) has analytic rank one. Bertolini–Darmon–Prasanna, Theorem 2, applies to (1): its infinity type is $(1,0)$, its restriction to rational idèles has the required quadratic central character times the norm, the sign is $-1$, $K$ has odd discriminant and $\delta$ divides the conductor exactly once. Therefore the same-place Katz value $\mathcal L_\mathfrak p(\nu^*)$ is nonzero at every good split study prime $p>7$. Indeed the theorem identifies it, up to a nonzero period and coefficient-field factor, with the square of the logarithm of a nontorsion point on the associated CM elliptic curve. A non-torsion point on an elliptic curve over a finite extension of $\mathbf Q_p$ has nonzero elliptic logarithm. This is a fixed rank-one value attached to the new angular label. The original rank-two curve remains $y^2=x^3+17$.

## The split test and its local normalization

In Yang's split model (Corollary 2.10), $\omega_\xi(t)\phi(x)=\xi(t)|t|^{1/2}\phi(xt)$. The unit character of the first idèle component is $\xi_7(t)=\widetilde t^{-1}$ for the **positive-weight** ideal factor $e_7$. Thus $\phi(x)=\widetilde x\,\mathbf1_{\mathbf Z_7^\times}(x)$ is invariant under this compact twisted action. It is, up to a nonzero scalar, the compact-unit projection of the actual $\mathbf1_{1+7\mathbf Z_7}$ test of Corollaries 2.13 and 2.14. The splitting from the natural to the global physical polarization is Yang's isometry (2.27)–(2.28). The nontrivial unit shell has local period $1$ in measure $\operatorname{vol}(\mathbf Z_7^\times)=1$ after pairing with its inverse. This identifies the local input; the local period does not compare angularly ramified high-level terms with the original arithmetic derivative of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md).

Sources: [Silverman–Stange, sextic CM formula](https://arxiv.org/pdf/0912.1831), [Yang, split polarization and tests](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), [Bertolini–Darmon–Prasanna, Theorem 2](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP2.pdf).

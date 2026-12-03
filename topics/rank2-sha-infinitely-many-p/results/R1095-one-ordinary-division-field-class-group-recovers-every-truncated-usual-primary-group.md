# R1095 — One ordinary division-field class group recovers every truncated usual primary group

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04（Asia/Taipei）。

This supplies an original arithmetic input for the full recovery of [R1088](R1088-a-finite-high-weight-truncation-recovers-the-entire-usual-primary-group.md) and extends the depth-one class-field comparison of [R1093](R1093-the-original-relative-elliptic-unit-index-is-the-exact-relative-class-group-length.md). For the CM restriction and finite local Kummer facts use [Rubin, CM lectures, Lemmas 6.1–6.2, Theorem 6.5 and Lemma 6.6](https://swc-math.github.io/aws/1999/99RubinCM.pdf). The strict condition and the parity recovery are proved explicitly below.

Take the same sufficiently large good inert study prime $p$, $E=E_{137}$, $I=\mathbf Q(i)$, $W=\mathbf Z_{p^2}$, $L=W[1/p]$, $W_j=W/p^j$ and CM character $\psi$ as in R1093. For one fixed $N\ge1$ take the actual field $K_N=I(E[p^N])$ and its abelian group $\Delta_N$. Put $A=(L/W)(\psi)$. Define the finite $W_N$-module
$$
 C_N=\big((\operatorname{Cl}(K_N)\otimes_{\mathbf Z}W_N)
       \otimes_{W_N[\Delta_N],\,\psi_N}W_N\big),\qquad
       \psi_N=\psi\bmod p^N .
$$
Thus the quotient imposes $g c=\psi_N(g)c$ for every $g$; this is the ordinary ideal class group, and the full wild part of $\Delta_N$ is kept. Let $u_j$ count its elementary divisors of length at least $j$, for $1\le j\le N$. If $t_j$ denotes the number of cyclic factors of length at least $j$ of the usual rational $p^N$-Selmer group, then
$$
                         t_j=2\left\lceil u_j/2\right\rceil .               \tag{1}
$$
In particular the complete usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite if and only if some $N$ has $u_N\le2$. At such a depth $t_N=2$ and the whole finite group is recovered. Subtract two from every $t_j$ to get its number of invariant factors of length at least $j$; none has length $N$ or more. Explicitly, at a successful depth the group is $\bigoplus_{j=1}^{N-1}(\mathbf Z/p^j)^{t_j-t_{j+1}}$. Unlike the depth-one case R1093 (10), the criterion permits arbitrary finite nonzero primary groups. It uses no auxiliary ring prime and does not require its choices to persist across depths.

### Strict finite classes in a single unramified class field

Let $S_{\rm us}\subset H^1(I,A)$ have the elliptic usual local conditions and let $S_{\rm str}$ have the zero condition at $p$ and the same conditions elsewhere. Global residual invariants vanish; the same holds at the unique $p$ place by the full tame CM inertia. The standard exact coefficient sequence therefore identifies $S_{\rm str}[p^j]$ with the finite-coefficient strict group on $W_j(\psi_j)$. At good places away from $p$ the finite Kummer condition propagates to unramified classes: the rational finite subgroup is zero, and the connecting classes from the local invariants of $A$ are exactly the unramified classes. Equivalently $\operatorname{Fr}_v-1$ is an isogeny on the unramified $A$ there. At the fixed bad places the local $H^1$ vanishes already at every finite precision, by the nontrivial prime-to-$p$ inertia of the CM character and its Cartier dual and the local Euler characteristic.

For each $j\le N$, restriction to $G_{K_N}$ induces an isomorphism from global $H^1(I,W_j(\psi_j))$ to $\operatorname{Hom}_{\Delta_N}(G_{K_N},W_j(\psi_j))$. Indeed $K_N$ trivializes the coefficient, while $H^1(\Delta_N,W_j(\psi_j))$ and $H^2(\Delta_N,W_j(\psi_j))$ vanish: its central scalar $-1$ acts on the module as $-1$ and acts trivially on group cohomology, with $2$ invertible. This uses no averaging by $|\Delta_N|$.

Every strict class restricts to an everywhere-unramified homomorphism, hence factors through $\operatorname{Cl}(K_N)$ by class field theory. Conversely such an equivariant homomorphism has zero restriction to the local decomposition group at the prime $\mathfrak P\mid p$. This prime is unique by total ramification (full local good inert Lubin–Tate inertia), so its ideal class is $\Delta_N$-fixed. Its value under the equivariant homomorphism is fixed by the scalar $-1$ and hence is zero. It was already unramified locally. Local inflation–restriction and the same central scalar identify its *downstairs* local class with zero. Away from $p$ and the bad places, $K_N/I$ is unramified, so unramifiedness descends by restriction to unchanged inertia groups. This proves, as abstract $W$-modules, for each $j\le N$,
$$
            S_{\rm str}[p^j]\simeq
       \operatorname{Hom}_{\Delta_N}(\operatorname{Cl}(K_N),W_j(\psi_j))
                \simeq\operatorname{Hom}_{W_N}(C_N,W_j).
$$
Consequently $u_j$ is the increase in $W$-length from $S_{\rm str}[p^{j-1}]$ to $S_{\rm str}[p^j]$. This uses one and the same finite ordinary class group at all these precisions.

### The missing local digit

The finite local image of $S_{\rm us}$ at $p$ lies in the elliptic Kummer group $L/W$ of the single local CM line. Write $a_j$ for the $W$-length of the image of $S_{\rm us}[p^j]$ in this line, with $a_0=0$. The kernel is exactly $S_{\rm str}[p^j]$. The images $I_j$ are nested cyclic $W$-modules, and $pI_j\subset I_{j-1}$ since multiplying any global preimage by $p$ takes it to $S_{\rm us}[p^{j-1}]$. Thus $0\le a_j-a_{j-1}\le1$. Equivalently dualize the local map to a fixed vector $v$ in the finitely generated module $X=S_{\rm us}^\vee$. The length $a_j$ is the order exponent of $v\bmod p^j X$. On a Smith summand of length $e$ (allow $e=\infty$) with coordinate valuation $b$, the contribution is $\max(0,\min(e,j)-b)$, taking zero for a zero coordinate. Each such function increases by zero or one; the maximum over summands does likewise.

Restriction from $\mathbf Q$ to $I$ and multiplication by $i$ identify the $W$-length increments for $S_{\rm us}$ with the $\mathbf Z_p$-length increments for the usual rational Selmer group, as in R1087–R1089. Its divisible corank is even by the established $p$-parity theorem and the positive root number of this rank-two curve. Its finite elementary divisors have even multiplicities by the nondegenerate alternating Cassels–Tate pairing on the finite quotient. Here the divisible two-dimensional point Kummer subgroup splits and does not affect that finite quotient. It follows that every usual length increment $t_j$ is even. Since $t_j=u_j+(a_j-a_{j-1})$, the unique even integer in $\{u_j,u_j+1\}$ gives (1). The usual rational group contains the two point directions at every depth. All other divisible directions, and finite factors of length at least $N$, would make $t_N>2$. This proves both assertions about finiteness and full recovery. No frequency estimate for the character coinvariant of these ordinary class groups as the study prime varies is established here.

## The remaining prime-frequency assertion

The exact condition is: for every bound X, there must exist an inert p>X and a finite N such that the named character coinvariant C_N has at most two elementary divisors of full length N. The depth may depend on p. This is a condition on an ordinary ideal class group of the original p-power division field, including its wild Galois action. Finiteness of that ordinary class group by itself does not bound the number of its full-length character factors. No distribution theorem for these factors is asserted here.

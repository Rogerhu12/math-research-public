# Everywhere unramified common division fields and relative class-group quotients

**Theorem (proved).** Take $E,K,n,U$ and the rational twisting pencil of the [common rational division-field theorem](R2119-identical-division-point-fields-over-the-rationals-on-two-different-elliptic-twists.md). Let $S$ be any fixed finite set of rational places. Enlarge it to contain infinity, primes of $2n$ and all bad primes of $E$ and $E^\varepsilon$, where $\varepsilon$ cuts out $K$. Put
$$
          L=K\,\mathbf Q(E[n]),\qquad L_d=L(\sqrt d).
$$
The family may be chosen so that $d$ is a local square at every place in $S$ and the two rational twisted points are locally divisible by $n$ there. In addition to the conclusions of that theorem, the common extension
$$
                   M_d=L_d(R)=L_d(S_d)
$$
obtained from either of the matched $n$-division points $R,S_d$ has the following properties.

* It is everywhere unramified over $L_d$, split at all places over $S$, with Galois group the additive group $E[n]$. It is Galois over $\mathbf Q$.
* Write $\eta_d$ for the character of $\sqrt d$. There is a $\operatorname{Gal}(L_d/\mathbf Q)$-equivariant surjection
$$
         \ker\!\big(\operatorname{Cl}(L_d)\to\operatorname{Cl}(L)\big)
                       \longrightarrow E[n]\otimes\eta_d .          \tag{1}
$$
  It factors through the quotient modulo $n$ of this relative class group. The Artin map on the full class group kills the classes of the primes over $S$. The same map of class groups read through the other division point gives the $\varepsilon$-twisted torsion module via $U$.
* For fixed data one can choose $N\gg_{E,n,S} X^{1/(g+1)}/(\log X)^2$ such squarefree $d_i$ of absolute value at most $X$, independent even over $L$. Over $L_*=\prod_i L_{d_i}$ the joint unramified extension has group
$$
                      \bigoplus_{i=1}^N E[n]\otimes\eta_{d_i}
$$
  with the simultaneous action, and gives the corresponding quotient of $\ker(\operatorname{Cl}(L_*)\to\operatorname{Cl}(L))$. These assertions are for all sufficiently large $X$ with the original data and $S$ fixed.

## 1. Compatible local prescriptions

In the rational pencil let $C\to A$ be the map carrying the rational Weierstrass point to zero. At each $v\in S$, $nA(\mathbf Q_v)$ is an open neighborhood of zero by the local inverse function theorem. Close to that Weierstrass point choose an unbranched local point of $C$ whose image lies in this neighborhood. This is possible by smoothness at the rational point, also over the real numbers. After shrinking the parameter neighborhood, $d=f(t)$ is a nonzero local square and the corresponding rational twisted point on $A^d$ is locally an $n$-multiple. Both choices of the square root work since the involution changes the sign. The same divisibility follows for the two rational points by applying the homomorphism $\phi^d$ of the common-field theorem. The auxiliary split primes used there to force full Kummer translations can all be chosen away from $S$, so these additional local conditions leave (1)–(2) of that theorem intact.

For precision we verify the quantitative count with these extra conditions. The finite parameter neighborhoods can be imposed by a fixed congruence on the homogeneous pair $(A_1,B_1)$ of numerator and denominator, choosing a primitive pair locally at each prime and using a common positive integral modulus. At infinity require its slope in a fixed bounded nonempty interval, by shrinking the real neighborhood. Keep the prime lattices, shortest length cutoff and balanced bases of §4 of the common-field theorem. For a prime $l$ retained there let $b_1,b_2$ be the basis and $T_l=\max\|b_i\|\ll\sqrt{Y\log Y}$. Start with a vector in the required finite congruence class; then add the fixed modulus times a lattice vector. Rounding the two real basis coefficients lets one approach any prescribed real vector within $O_S(T_l)$, with the implied constant also allowed to depend on the other fixed congruences. The final bounded grid changes enforcing exact valuation one at $l$ have the same size bound. Aim at $C_0 T_l$ times a fixed unit vector of slope strictly inside the real interval. A sufficiently large fixed $C_0$ keeps the final slope inside throughout and preserves the same size order. Thus the earlier bound on the squarefree representative, the prime count and the deletion of conflicts all persist. Omit primes ramifying in $L$ at the start. The private odd valuations then remain odd over $L$, giving the claimed independence there.

## 2. Unramifiedness on the correct field

Over $L_d$ all the $n$-torsion and both twisting signs are trivialized. The common-field theorem gives full translation group $E[n]$ there. Indeed the compositum of both full torsion fields contains $K$ and over it the degree is already $n^2$; even if adjoining $\sqrt d$ separately is necessary, this quadratic extension does not lower the odd degree. Over that larger field one sees the original $E[n]$, so it contains $L_d$. The upper bound over $L_d$ is $n^2$.

At places over $S$ the points are locally divisible, and all other division lifts differ by rational torsion over the local field of $L_d$. This gives complete splitting. At a finite place outside $S$, the curve over $L_d$ is isomorphic to the original curve with good reduction and $n$ is a unit. A local rational point extends to a section of the abelian scheme by properness. Its inverse image under $[n]$ is finite étale over the valuation ring. Thus the division extension there is unramified. This includes primes newly ramified in the varying quadratic character. The unramifiedness assertion concerns $M_d/L_d$, with both signs trivialized.

The chosen point over $\mathbf Q$ has its full set of conjugate division points in $M_d$ by translation, and $L_d/\mathbf Q$ is Galois. So $M_d/\mathbf Q$ is Galois and the action on the translation group is the original action on $E[n]$ times $\eta_d$. This is precisely the target of (1). Reading the paired division set via $U$ gives the other description.

## 3. Relative classes and independence

The Artin surjection from the ideal class group is equivariant by functoriality of reciprocity, and kills the indicated split primes. The involution over $L$ acts by negation on the target. For any ideal class $b$, the difference $b-\sigma b$ is in the relative norm kernel and maps to twice the image of $b$. Multiplication by two is invertible on the target, proving (1).

In the simultaneous case $L_*/L_{d_i}$ has power-of-two degree and each extension has odd order. Thus each translation projection is still onto after base change. The joint image is stable under the independent sign changes in $\operatorname{Gal}(L_*/L)$, so subtracting the image under one such change and dividing by two isolates each whole coordinate. This proves the direct sum and simultaneous unramifiedness follows by base change and composition. For the relative norm kernel use, for example, the automorphism negating all square roots simultaneously in the preceding Artin argument.

The construction allows both the initial torsion field and the twisting characters to vary. An upper bound excluding these relative quotients uniformly is still missing.

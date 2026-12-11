# R1905 — The study-prime tower, prescribed full moments and exact ordinary and signed orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-study-prime-tower-prescribed-full-moments-and-exact-ordinary-and-signed-orders.md)。以下保留全部证明正文。

# The study-prime tower, prescribed full moments and exact ordinary and signed orders

Use the primes $q,w$, the common squarefree modulus $n$ and the fixed marking of [the full torsion trace calculation](../notes/2026-12-11-prescribed-full-torsion-traces-at-fixed-artin-origins-in-every-vertical-prefix.md). Fix **any** $p\mid n$ with $p>11$. This time the tower prime is $p$ itself. It always splits in $K=\mathbf Q(\sqrt{-w})$ since $-w\equiv1\bmod p$. The ordinary or supersingular alternative below refers to $E$ at $p$, independently of this splitting.

Identify the rational $p$-projection of $E(\mathbf F_w)[n]$ with $\mathbf F_p$, and write $f$ for the corresponding projection of $[d_w](Y+\pi_w Y)$. Use the nonzero logarithm
$$
             \ell:T=(\mathcal O_K/q)^\times/\mathbf F_q^\times
                                          \longrightarrow\mathbf F_p .
$$
At a CM class $C$ of conductor $p^j$ use the original complete moment
$$
             M_q(C)=\sum_{z\in T}\ell(z) f(y_{C,z U_C})
$$
with any origin $U_C$ on its $q$-lines. It is independent of the origin by the full $q$-sum and $a_q(E)=0$. Let $S_0$ be the sum of these moments at discriminant $-w$. We use the existence of a marked vertex whose $q$-list is nonconstant modulo $p$ from [the simultaneous projection calculation, Section 3](../notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md).

Put
$$
 A_j=\operatorname{Pic}(\mathbf Z+p^j\mathcal O_K),\quad
 A_\infty=\varprojlim A_j,\quad D=(A_\infty)_{\mathrm{tors}},\quad
      \Gamma=A_\infty/D .
$$
Write $\Gamma_j$ for the quotient of $A_j$ by the image of $D$, for $j\ge1$. For $\gamma\in\Gamma_j$ form
$$
         m_j(\gamma)=\sum_{\substack{C\in A_j\\ C\mapsto\gamma}}M_q(C),
              \qquad
         m_j=\sum_{\gamma\in\Gamma_j}m_j(\gamma)[\gamma]
                                           \in\mathbf F_p[\Gamma_j].
$$
In particular no division by the order of a finite group is made. We prove the following.

* Within every fixed prefix in $\Gamma_b$, each value of $\mathbf F_p$ occurs as $m_j(\gamma)$ at a positive proportion of its extensions for all sufficiently large $j$. The lower bound can depend on the primes and prefix.
* Write $N_j=|\Gamma_j|$, and use $X=\gamma_{\rm top}-1$ for a topological generator of $\Gamma$. For ordinary $p$ the orders $\operatorname{ord}_X m_j$ are eventually constant, equal to a finite even integer $\lambda$. For supersingular $p$ the exact orders for all sufficiently large $j$ are
$$
                    \operatorname{ord}_X m_j=B_j+\lambda_{j\bmod2},
              \qquad B_1=B_2=0,\qquad
              B_{j+2}=B_j+N_{j+1}-N_j,                              \tag{1}
$$
where the two $\lambda$'s are finite even integers.
* The ordinary compatible series and both signed compatible series defined below are nonzero modulo $p$. This gives $\mu=0$ for these constructions in the sense of nonzero reduction. In the ordinary case $\lambda=0$ is equivalent to $S_0\ne0$. In the supersingular case **each** of the two conditions $\lambda_i=0$ is equivalent to $S_0\ne0$.

These statements hold also when $p\mid h(-w)$.

## 1. The actual free direction when the class number has a $p$-part

The kernel of $A_\infty\to A_1$ is
$$
             U=(1+p\mathcal O_{K,p})/(1+p\mathbf Z_p)
                                      \simeq\mathbf Z_p .
$$
Indeed the two local unit factors at the split prime are taken modulo the diagonal ones and the global units are just the two signs. In logarithmic coordinates the kernel of $A_\infty\to A_j$ is $p^{j-1}U$ for $j\ge1$. In particular $U$ is torsion-free, so $D$ injects already at level one. The inverse limit is finitely generated as a profinite abelian group with an open $\mathbf Z_p$ subgroup. Its prime-to-$p$ part is finite and its pro-$p$ part is a finitely generated $\mathbf Z_p$-module of rank one. Hence $\Gamma\simeq\mathbf Z_p$.

Write $\bar U$ for the image of $U$ in $\Gamma$. Then
$$
          \Gamma_j=\Gamma/p^{j-1}\bar U,\qquad
          N_j=N_1p^{j-1},\qquad N_1=[\Gamma:\bar U].                \tag{2}
$$
In particular $N_1$ may be a nontrivial power of $p$. We do not identify $D$ with all of $A_1$, or assume that $D$ surjects to $A_0$. The local Teichmüller subgroup of order $p-1$ does lie in $D$. Its unique element of order two is the class $\tau$ of the prime over $w$: the generator $\sqrt{-w}$ of that ideal gives the ratio $-1$ between the two local components. This also follows from the fact that the field of discriminant $-w$ has odd class number and that $\tau$ has order two.

## 2. Independent Frobenius pairs in each prefix

We spell out the input from [Cornut–Vatsal, *CM Points and Quaternion Algebras*, Theorems 2.9 and 3.5](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf). As in Sections 2–3 of the full torsion trace calculation, use the classical modular curve of the old cyclic level and a full basis at $q$. Use reduction place $w$ and varying conductor prime $p$. The split case for the latter prime is permitted in their Section 3.1.6 and the statements following it. Only the following adaptations to the torsion and the prefix are needed.

First, among elements of the abelian Galois group with torsion image in $A_\infty$, the $p$-rational ones have image in $\{1,\tau\}$. Indeed after dividing a representative idele by a global element one can take its $p$ component diagonal rational. If its class has order dividing $m$, a generator of the $m$-th power of the fractional ideal must be diagonal at $p$ because at every finite level it differs there from that rational component raised to the $m$-th power by an order unit. The generators differ only by the two signs. The intersection of the local order units is the diagonal unit group, and a global element diagonal at this split place is rational. Comparing valuations at the split primes proves the assertion since $w$ is the only ramified prime. Conversely the ramified ideal and the identity are $p$-rational. Representatives of the distinct pairs in $D/\langle\tau\rangle$ therefore have pairwise inequivalent lifts in the sense of the cited theorems.

Fix a prefix $\gamma_b\in\Gamma_b$, choose a class in $A_b$ over it, and extend it to deeper levels by descending at $p$, transporting the $q$ basis. These CM points are in one $p$-isogeny class, with conductors going to infinity. Take a compact open Galois subgroup fixing the field of $A_b$ and $\mu_q$. Its translates vary in the prefix. At each depth the product of the chosen translates by representatives of $D/\langle\tau\rangle$ gives exactly one source per pair above a common $\gamma\in\Gamma_j$. This only uses the torsion injection in Section 1. The partner contributes the same moment, since the ramified prime acts by Frobenius at reduction, $f$ uses the positive projection, and the logarithm is unchanged by a translation of the origin in the summed expression. In particular the contribution of the pair is twice the moment of its representative.

With these choices the cited simultaneous reduction result allows the marked supersingular target and the $q$ basis of every representative to be prescribed independently, subject to the given Weil pairing of that basis. The actual supersingular targets and the component condition follow from Corollary 3.13 and Section 3.2.5 there. Each finite allowed tuple has positive proportion in the prefix for all sufficiently deep conductors, by Theorem 2.9 on its indicator as in the full torsion trace calculation. The Galois subgroup has fixed finite index, and taking images of its Haar measure in the finite class groups gives uniform probability on the attained cosets. All relevant pairs and components form a fixed finite list. Using a transported basis to read the torus action is legitimate because the local order and its generator at $q$ are carried along the $p$-isogenies. The moment itself does not require a choice of origin or a character extension on the class group.

## 3. Three values from each pair

For each possible component and each representative, we show that at least three values of its moment are available. This avoids any need to enlarge the Teichmüller part of $D$ beyond its actual size $p-1$.

Take a marked vertex with nonconstant $q$ list. Over $k=\overline{\mathbf F}_p$ put
$$
      L=\{u\in k^{\mathbf P^1(\mathbf F_q)}:\sum u=0\}/k\mathbf1,
                       \qquad G=\mathrm{PSL}_2(\mathbf F_q).
$$
The dot product induces a nondegenerate form on $L$, and $L$ is simple by Section 1 of [the prime-fiber calculation](../notes/2026-12-11-full-difference-rank-on-the-prime-logarithm-fibers-and-the-one-missing-total.md). Let $v\ne0$ be the class of the list at the chosen vertex and let $\lambda_{\rm tor}\ne0$ be the additive logarithm vector in one compatible frame. Both vectors have sum zero before passage to the quotient. Varying the frame at a fixed Weil pairing allows the values
$$
                         \langle v,g\lambda_{\rm tor}\rangle,
                                           \qquad g\in G .           \tag{3}
$$
At least one is nonzero by simplicity. The set of values is stable under negation, since the map on torus coordinates induced by quadratic conjugation is inversion up to a translation. It can be composed with a torus multiplication of the required determinant class to lie in $G$, and translations only add a constant to the logarithm.

Let $T_0$ be the projective torus in $G$ fixing the logarithm modulo constants. More explicitly it is the intersection of the nonsplit torus with $G$, of order $(q+1)/2$. The symmetric form
$$
          (v_1,v_2)\longmapsto
             \sum_{gT_0\in G/T_0}
               \langle v_1,g\lambda_{\rm tor}\rangle
               \langle v_2,g\lambda_{\rm tor}\rangle
$$
is invariant and thus a scalar multiple of the dot product. The corresponding endomorphism has trace
$$
             [G:T_0]\langle\lambda_{\rm tor},\lambda_{\rm tor}\rangle
                 =q(q-1)\frac{q+1}{p}
                               \sum_{i\in\mathbf F_p} i^2=0 .
$$
Here $(q+1)/p$ counts lines and $p>3$. Since $\dim L=q-1$ is a unit, the form is zero. If (3) took just two values they would be $c,-c$ for some $c\ne0$ and the sum of their squares would be $q(q-1)c^2\ne0$. This contradiction gives the asserted three values.

There are at least $(p-1)/2$ independent pairs by Section 1. Multiplication by two preserves the size of each value set. Cauchy–Davenport now gives at least
$$
                         \min(p,1+2(p-1)/2)=p
$$
possible sums. Thus the actual single-coordinate $m_j(\gamma)$ realizes every value in $\mathbf F_p$, with positive proportions in the prefix by Section 2. We have used the complete torsion trace even when $p\mid |D|$.

## 4. Projecting the vertical Hecke relation

Let $a$ denote the reduction of $a_p(E)$ modulo $p$. Use the group ring convention
$$
                  \mathbf F_p[\Gamma_j]=\mathbf F_p[X]/X^{N_j},
$$
with $X$ as in the statement. For $j\ge2$ put $\Delta_j=N_j-N_{j-1}$. The relation at every such $j$ is
$$
            m_{j+1}\equiv a m_j-X^{\Delta_j} m_{j-1}
                                                  \pmod{X^{N_j}}.   \tag{4}
$$
Indeed locally above a positive-conductor class there are $p$ descending $p$-isogenies and one ascending edge. At a fixed $q$-line they give the full $p$-Hecke sum on the marked $q$-quotient by commutation, with the cuspidal constants cleared. This calculation is at the reduction prime $w\ne p$. Taking the positive projection and the $q$-moment commutes with that sum, since the transported logarithms on the $q$-lines differ at most by constants. At $j\ge2$ the ascending contributions to a given $\gamma\in\Gamma_j$ sum to the moment of the full torsion fiber over its image in $\Gamma_{j-1}$ **once**, because $D$ is already injected there. At the descending end one sums over the entire fiber of $\Gamma_{j+1}\to\Gamma_j$. This gives projection on the left and inflation on the right. Inflation of a group ring from level $j-1$ to $j$ multiplies a polynomial representative by
$$
         \sum_{k=0}^{p-1}(1+X)^{kN_{j-1}}=X^{N_j-N_{j-1}}
$$
in characteristic $p$, by (2). This proves (4) for all class numbers.

At the first two depths we need only the complete totals $S_j=m_j(0)$ in the polynomial coordinate, meaning evaluation at $X=0$. The split place has two horizontal isogenies at conductor zero, permuting the original CM classes. At depth one the ascending sum over all classes counts a parent $p-1$ times. Hence
$$
                  S_1=(a-2)S_0,\qquad
                  S_2=a S_1-(p-1)S_0=(a-1)^2S_0                    \tag{5}
$$
in $\mathbf F_p$. This avoids treating the transition to $A_0$ as an injection of the torsion subgroup.

There is also a reflection symmetry as in Section 5 of the prime-fiber calculation. Inertia at $w$ conjugates the ideal classes, with the full Fricke transport restoring the old marking root. The resulting involution has the form $C\mapsto C_* C^{-1}$. The sign on $Y$ is negative, and conjugation reverses the logarithm up to an irrelevant constant, so $M_q(C_*C^{-1})=M_q(C)$. Projecting to $\Gamma_j$ gives the group-ring identity
$$
             m_j(X)=(1+X)^{k_j}m_j\big((1+X)^{-1}-1\big)
                                                  \pmod{X^{N_j}}
$$
for some integer $k_j$. The initial coefficient of every nonzero $m_j$ therefore has even degree, since inversion has first term $-X$ and the displayed unit has constant one.

## 5. Ordinary reduction at the study prime

If $a\ne0$, the polynomials
$$
        \mathcal L_j=a^{-j}\big(m_j-a^{-1}X^{\Delta_j}m_{j-1}\big)
                                     \pmod{X^{N_j}},\qquad j\ge2,
$$
are compatible by (4), because $\Delta_{j+1}\ge N_j$. They define $\mathcal L\in\mathbf F_p[[X]]$. If it vanished, each $m_j$ for $j\ge2$ would be $a^{-1}$ times the inflation of $m_{j-1}$. All its coefficient values in the **group** basis would then be constant over any fixed fiber down to $\Gamma_1$, contradicting Section 3. Thus $\mathcal L\ne0$. For large $j$, the correction at degree $\Delta_j$ does not affect its initial term up to the normalizing scalar. Hence
$$
              \operatorname{ord}_X m_j=\lambda
                              :=\operatorname{ord}_X\mathcal L
$$
eventually, and this order is even.

By (5),
$$
                         \mathcal L(0)=(1-a^{-1})^2 S_0 .
$$
Here $a\ne1$. The Hasse bound for $p>11$ would force $a_p(E)=1$ if $a=1$. For $E:y^2=x^3+225$ the ordinary primes in this range are split in the CM field, so $p\equiv1\bmod3$. The rational point $(0,15)$ has order three by its tangent line, and at good $p>11$ its reduction still has order three. Thus $a_p(E)\equiv p+1\equiv2\bmod3$, excluding $a_p(E)=1$. This proves the claimed equivalence at the constant term.

## 6. Supersingular reduction at the study prime

If $a=0$, use $B_j$ of (1) and put $\epsilon_1=\epsilon_2=1$, $\epsilon_{j+2}=-\epsilon_j$. The recursion (4) becomes
$$
                  m_{j+2}\equiv-X^{\Delta_{j+1}}m_j
                                             \pmod{X^{N_{j+1}}}
                                             \qquad(j\ge1).
$$
By induction $X^{B_j}$ divides $m_j$, with $B_j<N_j$, and
$$
             \mathcal L_j=\epsilon_j X^{-B_j}m_j
                                    \pmod{X^{N_j-B_j}}
$$
is compatible in each parity. Indeed $N_{j+1}-B_{j+2}=N_j-B_j$. The two precisions tend to infinity, since $B_j=N_j/(p+1)+O(N_1)$ by the geometric sum in (1). This yields two power series $\mathcal L_{\rm odd},\mathcal L_{\rm even}\in\mathbf F_p[[X]]$. Each is nonzero by Section 3 at all sufficiently deep levels in that parity. Their finite initial degrees give (1) for large $j$. The degrees are even since $B_j$ is even and the same holds for the initial degrees of the $m_j$. Their constants, read at levels one and two in (5), are respectively $-2S_0$ and $S_0$.

In both cases the nonzero compatible series are constructed directly in the reduced group rings. Equivalently every integral power series lifting one of them has Iwasawa $\mu$-invariant zero. This statement does not require a characteristic-zero interpolation theorem. A vanishing original total would force every applicable $\lambda$ above to be at least two. The proof of $\mu=0$ alone does not exclude that possibility.

# R2204 — Linear-in-the-period visibility bounds from the angular signs and mixed orbit polytopes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-linear-in-the-period-visibility-bounds-from-the-angular-signs-and-mixed-orbit-polytopes.md)。以下保留全部证明正文。

# Linear-in-the-period visibility bounds from the angular signs and mixed orbit polytopes

Let $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$. Take any sufficiently large good $p$, either split or inert, and any closed embedding $E\hookrightarrow A$ over $\mathbf Q$ with $A_{\bar{\mathbf Q}}\sim E^g$. If a class in $H^1(\mathbf Q,E)$ of order $p^m$ vanishes in $H^1(\mathbf Q,A)$ then
$$
             \boxed{\quad g\ge p^{m-e},\qquad
             e=\begin{cases}3 &p\ {\rm split},\\1&p\ {\rm inert}.
                       \end{cases}\quad}                              \tag{1}
$$
The splitting field, lattice, polarization and isogeny type over $\mathbf Q$ are unrestricted within this geometric category. For usual locally trivial classes there is always the upper bound $p^m$ by a degree-$p^m$ closed point. Thus the base-$p$ logarithm of the minimum dimension differs from the full depth by a bounded additive amount, uniformly in both variables. In particular no integrality of the central CM action at $p$ is needed here.

The proof separates a finite action from one angular variable. Unlike an estimate by multiplying two worst-case projector denominators, it counts the number of high-order independent elements that would have to survive in the finite projection quotient. We use the [mixed polytope inequality](../notes/2026-12-12-the-sharp-sum-of-all-elementary-divisor-costs-by-mixed-orbit-polytopes.md) and the [analytic rank theorem for large angular orbits](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md).

## Removing the unused rational-point factors

Use $F=\mathbf Q_p$ at split $p$ and the unramified quadratic extension at inert $p$, $\mathcal O$ its integers, $f=[F:\mathbf Q_p]$. Write $\psi,\psi'$ for the two CM characters of $E$ on $G_K$ in the orientation of the [two-slot comparison](../notes/2026-12-12-orbit-polytopes-and-the-exponential-dimension-cost-of-visibility-in-geometric-powers.md). Set
$$
 \alpha=\psi'/\psi,\quad \tau=\operatorname{Teich}(\alpha\bmod p),\quad
 H=\ker\alpha .
$$
The image of $\alpha$ is the full local norm-one group, of tame order $r=p-\chi_K(p)$ and principal part $\mathbf Z_p$. Its principal characters of finite order $p^j$, $j\ge1$, have conductor $p^{j+1}$ at the study prime. The principal part of $\alpha$ is unramified away from $p$ since old inertia has fixed prime-to-$p$ order. Write $\chi_j$ for any such pure principal character, including $\chi_0=1$. In this notation the only angular constituents to be retained in the normalized first tame slot come from the two families
$$
              \psi\chi_j,\qquad \psi'\tau^{-1}\chi_j.                 \tag{2}
$$
For the other slot interchange the two CM characters and invert $\tau$. We explain which constituents in (2) can be removed from the ambient variety. All the following statements concern whole isogeny factors.

The original sign is $+1$. Twisting by $\chi_j$ introduces no change at old places. At a nonsplit place away from $p$ the twist is unramified and its value on a uniformizer is its own inverse by anticyclotomicity, hence one. At a split place the product of the two local root numbers is the value of one unitary character at $-1$, unchanged. The old-place comparison between $\psi$ and $\psi'\tau^{-1}$ is the same as in the [prime-degree calculation](../notes/2026-12-12-visibility-of-the-original-cm-curve-in-variable-abelian-varieties-and-its-sharp-prime-degree-threshold.md): the finite old inertial ratios are canceled by their exact Teichmüller lifts, and the quotient is anticyclotomic and residually trivial. The archimedean signs agree.

At split $p$ the sign in the first family is $+$ and in the second it is $-$, since the tame generator in the latter is odd and the wild character is trivial at $-1$. At inert $p$, for $j\ge1$ the signs in the two families are respectively $(-1)^{j+1}$ and $-(-1)^{j+1}$. Indeed the original unramified unitary character has value $-1$ at $p$. For a primitive local character $\chi$ of conductor $p^k$ on the quadratic units trivial on rational units the normalized Gauss sum with the trace additive character is $\chi(\sqrt{-3})$ up to inversion, which gives the same sign. To see this for $k\ge2$, sum first over rational unit multiples of each projective line. The additive sum is $\varphi(p^k)$ on the trace-zero line, $-p^{k-1}$ on the other lifts of its reduction modulo $p^{k-1}$, and zero elsewhere. The character sums to zero on that entire fiber by primitivity. Thus division by $p^k$ gives the claimed sign. The value on the trace-zero line is $+1$ for the pure principal character and $-1$ in the presence of the primitive tame factor. At $j=0$ the second family at inert $p$ has sign $+$ by the conductor-one computation in [the small visibility comparison](../notes/2026-12-12-one-explicit-gluing-represents-all-small-geometric-power-visibility.md).

For $j\ge3$ the positive-sign family at every such level has nonzero central value by the large angular orbit theorem, since $k=j+1\ge4$ allows every tame part. For the second family the [bounded-index theorem](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md) applies even for $j=0,1,2$: its local angular character has full tame order and full principal order. The two possible orientations have the same assertions. In particular at inert $p$ we can discard the second family at $j=0,2$. We need no theorem about pure principal twists at $j=1,2$.

Here is the precise removal argument. Over $K$ the geometric homomorphism space $W=\operatorname{Hom}_{\bar{\mathbf Q}}(E,A)\otimes\mathbf Q$ is a $K$-space of dimension $g$ with finite $K$-linear Galois action. Its $H$-fixed subspace is a representation of the cyclic finite image of the angular group. Rational isogeny summands over $K$ for its character orbits over $K$ are obtained by the corresponding idempotents on $W$: the full geometric endomorphism algebra is $\operatorname{End}_K(W)$, and invariant idempotents descend. The two embeddings of $K$ in the coefficient field give conjugate finite characters. In particular a summand touching a character in (2) has its corresponding other-slot character conjugate under the nontrivial automorphism of $K$ on the Galois argument. The anticyclotomic characters invert there. The theta newform induced from a member of (2) has a modular abelian variety whose restriction to $K$ contains this summand up to isogeny. Explicitly, the Tate characters of the restriction of the modular variety include that inducing character and its conjugate. A nonzero map to or from the simple $K$-summand follows by the Tate isogeny theorem, since the constituent in the fixed embedding is common. The summand is simple by irreducibility of the finite character orbit over $K$ and the description of the geometric endomorphisms, taking one copy in case of multiplicity. The modular analytic-rank-zero theorem (for instance Zhang, *Heights of Heegner points on Shimura curves*, Theorem A) gives rank zero. Over $K$ this remains true since the quadratic twist by the character of $K/\mathbf Q$ has the same induced representation, hence is isogenous over $\mathbf Q$. This is exactly the rank-zero use of the modular theorem in the small visibility comparison.

Remove all the indicated rank-zero factors by replacing $A_K$ by the connected kernel of the quotient to their isogeny part, of dimension at most the original $g$ for the remaining variety. The given $E$ lies in this kernel since its own finite character is trivial. The quotient has no $K$-rational $p$-torsion. Indeed in either of its slots over $G_K$ the residual characters on the rational-unit scalar subgroup of the CM image act by the nontrivial residual scalar of $E$, as every finite twist here factors through $\alpha$. More concretely choose a Galois element with the same scalar in both CM entries, not one modulo $p$. It acts by that scalar on the quotient regardless of its integral lattice. Thus the quotient's group of $K$-points is finite of order prime to $p$. The cohomology sequence shows that the restricted class, still of exact order $p^m$ by quadratic transfer, vanishes already in this smaller variety over $K$. In the sequel use $g$ and $W$ for this remaining dimension and representation. The final bound then also holds for the initial variety.

The resulting list of allowed factors has a simple numerical feature in each normalized slot. For $j\ge1$ there are at most two types at level $j$, with at most two duplicated levels ($j=1,2$) at split $p$, at most one ($j=1$) at inert $p$. At $j=0$ the first family is the invariant target. There is at most one additional factor at level zero at split $p$, and none at inert $p$. Thus, after ignoring the invariant target, there are at most $e$ extra types beyond one per **positive** level, with $e$ as in (1). Multiplicities of a single type will play no role.

## The finite projection quotient

Let $T=T_p A\otimes\mathcal O$. On $H$ divide the action by the common scalar $\psi=\psi'$. This gives a finite group action on the lattice $T$, with rational space $W_1\oplus W_2$ from the two embeddings of $W$. Write $D$ for the averaging projector of this finite image and $h=\dim_K W^H$. The projector commutes with the original $G_K$-action by normality. Set
$$
                     L=T\cap D(T\otimes F),\qquad M=DT/L.
$$
This last module is finite over $\mathcal O$. For its elementary exponents $a_i$ over $\mathcal O$ one has
$$
                        \sum_i(p^{a_i}-1)\le 2(g-h).                  \tag{3}
$$
Indeed $M$ injects into first cohomology of the finite image on $T\cap\ker D$ by the cocycle of a lift, as in the mixed orbit proof. This cohomology calculation uses the normalized finite action. The rational model required there is especially simple for the two slots together. For $p$ split, $W_1\oplus W_2$ is the local scalar extension of the underlying rational space of $W$. At inert $p$, forgetting $\mathcal O$-linearity gives two copies of that rational representation after extension to $\mathbf Q_p$. The given stable lattice can be realized as the completion of an integral stable lattice by intersecting with any stable rational integral lattice localized at $p$ in the sense of inverting $p$, as in the orbit proof. The rank of the kernel of $D$ is $2f(g-h)$ over $\mathbf Z_p$. Each factor of exponent $a_i$ contributes $f$ additive factors of that exponent. This proves (3).

Choose $x\in G_K$ with $\alpha(x)=t u$ a topological generator, $t$ of order $r$, $v_p(u-1)=1$. Let $X$ denote the $x$ action divided by $\psi(x)$. It preserves $DT,L$ and $M$. Its prime-to-$p$ part is an integral operator on $T$ and $DT$ obtained by taking powers with exponent tending to zero $p$-adically and one modulo the finite prime-to-$p$ order. This works on the whole representation since the two finite twists have finite exponent. Denote by $M_1,M_2$ the tame subspaces of $M$ for eigenvalues $1,t$ of this operator. They are disjoint direct summands by the integral tame idempotents. Similarly write $V_1,V_2$ for the corresponding subspaces in $D(T\otimes F)$. Thus
$$
          \dim_F V_1+\dim_F V_2\le 2h.
$$
In the study of $M_2,V_2$ use $X_2=X/(tu)$, division by the original second scalar instead, and put $X_1=X$. Each $X_i-1$ acts nilpotently on the corresponding finite $M_i$, since the prime-to-$p$ part there is trivial and any pro-$p$ cyclic action is unipotent modulo $p$.

## Clearing the angular terms without multiplying worst-case denominators

Fix $i=1$ or $2$ and write $X_i=1+Y$. On $V_i$ the eigenvalue $1$ is precisely the original untwisted isotypic space in that slot. The other eigenvalues consist of primitive $p^j$-th roots for positive $j$, and primitive $p^j$-th roots multiplied by $u$ (or $u^{-1}$ for the other slot) for $j\ge0$, as in (2). This uses that the finite constituents of $D(T\otimes F)$ factor through $\alpha$ and $x$ generates its image. A complete set of conjugates over $F$ accompanies every eigenvalue. For every type actually occurring besides the target include once the corresponding factor
$$
                \Phi_{p^j}((1+Y)/v),\qquad v=1,\ u\ \text{or}\ u^{-1}.
$$
Here $v=1$ is used only for $j>0$. Write $Q(Y)$ for the product, $b$ for the number of factors, and $d_\nu=\varphi(p^{j_\nu})$ for the degrees. Each factor has constant of valuation exactly one, and reduces modulo $p$ to $Y^{d_\nu}$. Each selection of $s$ factors therefore satisfies
$$
                    1+\sum_{\nu\ {\rm selected}} d_\nu\ge p^{s-e}.     \tag{4}
$$
Indeed after at most $e$ exceptions their levels are distinct positive integers and $\sum_{j=1}^k\varphi(p^j)=p^k-1$. In particular $\dim_F V_i\ge p^{b-e}$, since the target includes the actual elliptic line.

Let $p^a$ be the exponent of the image $Q(Y)M_i$, allowing $a=0$. Then
$$
                              m\le a+b .                             \tag{5}
$$
To see this, on $T$ apply $D$ and the tame idempotent for $V_i$, then $Q(Y)$ and $p^a$. By definition the resulting image lies in $L$ and is in the untwisted target. Rationally this is the canonical equivariant projection multiplied by $p^a Q(0)$, since the actions on the $H$-invariants factor, after normalization, through the procyclic angular image. A linear left inverse on the primitive elliptic line inside the integral target gives a $G_K$-map from $T$ to the corresponding elliptic slot with composite $p^{a+b}$ times that slot's idempotent after removing a unit. Integral Tate comparison over $K$ gives an element of $\operatorname{Hom}_K(A,E)\otimes\mathcal O$ with this composite. Here one may use the saturation and rational CM argument of the two-slot comparison, now over $K$ and with coefficients extended. The original class over $K$ tensored with $1$ has order $p^m$ in **each** projected slot: complex conjugation permutes the idempotents and fixes the restricted rational class, so their two orders agree and their maximum is $p^m$. Applying the integral map on cohomology proves (5). The argument over $K$ does not require the reduced ambient variety to descend to $\mathbf Q$.

Write $C_i=\sum_j(p^{a_{ij}}-1)$ for the elementary exponents of $M_i$. We prove the separate inequality
$$
                         C_i+\dim_F V_i\ge p^{m-e}.                  \tag{6}
$$
When $m\le b$ it follows from (4). Otherwise $a\ge m-b>0$. Write each of the $b$ factors as $Y^{d_\nu}$ times a unit constant plus $p$ times an integral polynomial. Some term in the product expansion has image of exponent at least $p^a$, since a sum of images of smaller exponent would have smaller exponent. Suppose that term uses $s$ leading terms and $b-s$ multiples of $p$, and write $k$ for the sum of the selected $s$ degrees. Thus
$$
             Y^k M_i\ \text{has exponent at least } p^{a+b-s}
                                             \ge p^{m-s}.
$$
Put $d=m-s>0$. The nilpotent operator $Y$ on $M_i/M_i[p^{d-1}]$ has nonzero $k$-th power, so this quotient has length at least $k+1$ over $\mathcal O$. Indeed its nonzero successive images strictly decrease until zero. In elementary divisors this says
$$
                    \sum_j(a_{ij}-d+1)_+\ge k+1 .
$$
Since $p^n-1\ge(n-d+1)_+(p^d-1)$ for integer $n\ge0$, we obtain
$$
        C_i\ge (k+1)(p^{m-s}-1)
                  \ge p^{m-e}-p^{s-e}.
$$
The last inequality is (4). Adding the dimension bound $\dim_F V_i\ge p^{b-e}\ge p^{s-e}$ proves (6).

Finally $C_1+C_2\le 2(g-h)$ by (3) and the direct sum decomposition. Adding (6) for the two slots gives $2g\ge2p^{m-e}$, proving (1).

More precisely, in (1) one can take for $e$ the number of duplicated positive levels plus the presence of the opposite level zero, maximized over the two slots **after** rank-zero removal. The remaining possible loss at inert primes is just level one, and at split primes it is level zero and the first two positive levels. The argument bounds the dimension required to kill any given class. The general Weil restriction construction still has dimension $p^m$ and hence does not contradict this bound under the hypothesis of positive divisible corank.

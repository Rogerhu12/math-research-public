# R1903 — Prescribed full torsion traces at fixed Artin origins in every vertical prefix

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-prescribed-full-torsion-traces-at-fixed-artin-origins-in-every-vertical-prefix.md)。以下保留全部证明正文。

# Prescribed full torsion traces at fixed Artin origins in every vertical prefix

Use the ordered primes $w,q$ and the rough squarefree modulus $n$ of [the common-modulus calculation](../notes/2026-12-11-the-exact-row-module-for-the-common-squarefree-logarithm-in-both-traversal-directions.md). In particular $K=\mathbf Q(\sqrt{-w})$ has prime fundamental discriminant $-w$, $q$ is inert in $K$, and $q+1=d_q n$, $w+1=d_w n$. Put
$$
     R=\mathbf Z/n,\qquad
     T=(\mathcal O_K/q)^\times/\mathbf F_q^\times,\qquad
                         \ell:T\twoheadrightarrow R .
$$
Use the same fixed marking root at $N=24300$, and write
$$
                  f(y)=[d_w]\big(Y(y)+\pi_wY(y)\big)\in R
$$
using the chosen identification $E(\mathbf F_w)[n]\simeq R$. The only input on these values is that for every $p\mid n$ there is a marked supersingular vertex whose list of $q$-quotient values of $f$ is nonconstant modulo $p$. This follows from [the simultaneous fixed CM list, Section 3](../notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md). We allow the vertex to depend on $p$.

Write $C(m)=\operatorname{Pic}(\mathbf Z+m\mathcal O_K)$, $H=C(1)$, $h=|H|$. Fix a prime $l$ as follows, **after** $w,q,n$ have been chosen:
$$
 \begin{gathered}
      l\nmid 2Nwqn,\qquad l>h,\qquad
      l\ \text{inert in }K,\qquad l\equiv2\bmod3,\qquad
                              l\equiv1\bmod n,\\
               (l+1)/2\ge (n-1)^2\,\omega(n),                       \tag{1}
 \end{gathered}
$$
where $\omega(n)$ counts distinct prime factors. These conditions follow from Dirichlet's theorem by imposing a nonsquare residue modulo $w$. The auxiliary prime $l$ is different from all study primes. In particular $a_l(E)=0$ and $l+1$ is a unit of $R$. No uniformity of the depth threshold in $l,w,q$ will be needed.

## 1. The precise traces and the result

The inverse limit of $C(l^j)$ is $D\times\Gamma$, with $D$ its full finite torsion subgroup and $\Gamma\simeq\mathbf Z_l$. At each $j\ge1$ one has
$$
            C(l^j)=D\times\Gamma_j,\qquad
            \Gamma_j=\Gamma/l^{j-1}\Gamma,\qquad |D|=h(l+1).
$$
Indeed the kernel over $H$ at level $j$ is the group of units of $\mathcal O_K/l^j$ modulo the rational units, of order $(l+1)l^{j-1}$. Its principal-unit part is cyclic of order $l^{j-1}$ by the local logarithm. Since $l>h$, the prime-to-$l$ parts are identified by all transitions, giving the assertion. Put $D_c=\{d\in D:d\mapsto c\in H\}$, so $|D_c|=l+1$.

Once and for all choose **any** lift $A_c\in C(q)$ of each $c\in H$. The class groups satisfy
$$
             C(l^j q)=C(l^j)\times_H C(q),                          \tag{2}
$$
by the local unit sequences and the Chinese remainder theorem, since the global units are just the two signs. In particular $T$ is the kernel of $C(q)\to H$, with the reciprocity convention chosen to agree with the line action. For $d\in D_c,\ \gamma\in\Gamma_j,\ z\in T$, let $y(d,\gamma,A_c z)$ be the marked reduction of the CM quotient in the class $(d\gamma,A_c z)$ of (2). Equivalently these are the $q$-quotients at the conductor-$l^j$ source $d\gamma$, with the origin of their lines determined by the **old** class $A_c$. The description follows from the usual descending kernel bijection at the inert prime $q$. The reduction place over $w$ is fixed throughout.

For $i\in R$ put
$$
     B_{c,j,\gamma}(i)=
       \sum_{d\in D_c}\ \sum_{\substack{z\in T\\ \ell(z)=i}}
                            f\big(y(d,\gamma,A_c z)\big),\qquad
     M_{c,j,\gamma}=\sum_{i\in R} i B_{c,j,\gamma}(i).              \tag{3}
$$
Each $B_{c,j,\gamma}$ belongs to the augmentation module
$$
                    \mathcal B=\{b:R\to R:\ \sum_i b(i)=0\},
$$
by the full $q$-Hecke sum at each source. The moment $M_{c,j,\gamma}$ is independent of the choices $A_c$, by the same zero sum. If the logarithm extends to an additive character on $C(q)$ one may choose the lifts in its kernel, giving exactly that Artin character on the line labels. More generally any such character on $C(l^j q)$ factors through $C(q)$ since the kernel of this projection has order $(l+1)l^{j-1}$ prime to $n$. No extension hypothesis is needed for (3).

**Theorem.** Fix any prefix $\gamma_0\in\Gamma_b$ at a fixed level $b\ge1$. For all sufficiently large $j$, **every** prescribed tuple
$$
                         (b_c)_{c\in H}\in\mathcal B^H
$$
occurs as $(B_{c,j,\gamma})_{c\in H}$ at one $\gamma\in\Gamma_j$ above $\gamma_0$. Each tuple occurs on a proportion bounded below by a positive constant in that prefix as $j$ grows, with the primes and prefix fixed.

In particular the complete moments $(M_{c,j,\gamma})_{c\in H}$ can be prescribed arbitrarily in $R^H$. Taking $b_c=e_1-e_0$ at one old class and zero at the others gives
$$
       \boxed{\qquad
              \sum_{d\in D} M_q(d\gamma)
                =\sum_{c\in H} M_{c,j,\gamma}=1\quad\text{in }R .
              \qquad}                                               \tag{4}
$$
Here $M_q(d\gamma)$ is the original sum over **all** $q$-lines with their logarithms. The only observation left in (4) is the vertical coordinate $\gamma$. In particular (4) has no residual $q$-direction condition, no choice of traversal, and no linear combination of different vertical coordinates. All the old classes and the entire prime-to-$l$ torsion subgroup enter with their actual multiplicities.

## 2. The one rational relation among torsion translates

Use [Cornut and Vatsal, *CM Points and Quaternion Algebras*, Definitions 2.8 and 3.4, Theorems 2.9 and 3.5](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf). In their terminology a Galois element is $l$-rational if it is represented by a finite idele of $K$ whose component at $l$ belongs to $K^\times\mathbf Q_l^\times$. We check which torsion translates can differ by such an element.

Let $\mathfrak w$ be the ramified prime over $w$. Its class $\tau$ in $D$ has order two. Indeed its square is the rational principal ideal $(w)$, and its generator $\sqrt{-w}$ in the maximal order has nonscalar class modulo $l$. It maps to the identity in $H$. Suppose an $l$-rational element has finite order image in the inverse limit of the ring class groups. After changing its idele by a global element, the $l$ component is rational. If the image has order dividing $m$, the $m$-th power of its fractional ideal has a generator $\alpha\in K^\times$ whose $l$ component is rational. To see this, at every level one may take a generator differing from the $m$-th power of the idele by local order units. All these generators differ only by the two global units. Intersecting the local order units at $l$ over all levels gives $\mathbf Z_l^\times$, proving the claim. Thus $\alpha\in K\cap\mathbf Q_l=\mathbf Q$ inside $K_l$. The valuations of the original ideal at each pair of split primes agree, so it is a rational fractional ideal times a power of $\mathfrak w$, the only ramified prime. The local component at $l$ was already rational. The original class is therefore either $1$ or $\tau$. Both possibilities occur.

Choose representatives of all pairs $\{d,\tau d\}$ in $D$. For each representative $d\in D_c$ choose an element $\sigma_d$ of $\mathrm{Gal}(K^{ab}/K)$ mapping simultaneously to $d$ in the inverse limit and to $A_c$ in $C(q)$. Such lifts exist by (2) and compactness. For a fixed $c$ they can be chosen with identical action on $\mu_q$, by first choosing one lift and then multiplying by ideles supported at $l$ in the Teichmüller unit subgroup there. These units realize all of $\ker(D\to H)$ and act trivially on the $q$-th roots of unity and on $C(q)$. The checked rationality criterion gives pairwise inequivalence of all the chosen $\sigma_d$ modulo the $l$-rational subgroup.

The partner $\tau d$ has exactly the same contribution to (3) as $d$. The ideal $\mathfrak w$ is prime to the ring conductors and acts by Frobenius at the fixed reduction place, or its inverse with the opposite reciprocity convention. Its image in $C(q)$ has order dividing two and lies in $T$. It has zero logarithm since $n$ is odd. Its action therefore preserves the full fiber in (3), while $f$ takes equal values at Frobenius conjugates. Here the marked supersingular quotients are defined over $\mathbf F_{w^2}$ and the projection uses the positive sign. This proves the factor two from each pair, a unit in $R$.

## 3. Simultaneous prescriptions at the reduction prime

Use the classical modular curve with the old cyclic marking and **full level $q$ basis**. In the cited theorem the base field is $\mathbf Q$, the original quaternion algebra is split, $P=l$, and the only reduction place is $w$. The hypothesis there allows any nonsplit reduction place, in particular the ramified prime $w$ here. The level is hyperspecial at $w$ and at $l$. At $w$ the supersingular target in that theorem is the actual supersingular set by their Corollary 3.13. The components for the full $q$ level are specified by the Weil pairing of the basis, since the old cyclic marking has full determinant group locally. On a given component we may therefore prescribe any marked supersingular vertex and any basis with the specified pairing. Changing a basis by $\mathrm{SL}_2(\mathbf F_q)$ gives all associated projective determinant-one frames.

To apply the theorem in a prefix, start at the principal maximal-order CM point with an $\mathcal O_K/q$-compatible identification of its $q$-torsion and a basis for the latter. Fix the initial line so its $q$-quotient is the identity class in $C(q)$, using the same basepoint convention throughout. For $j\ge b$ choose a conductor-$l^j$ descendant with class $\gamma_j^0\in\Gamma_j$ lifting $\gamma_0$, and transport the full basis through the descending isogeny. These points lie in one $l$-isogeny class with full level. Indeed a descendant in the kernel over the original class is given by an idele at $l$ and the cyclic descent at $l$, with all other components unchanged. The original $q$-line is transported to a line with the same image in $C(q)$ on extending the conductor-$l^j q$ ideal to conductor $q$. The points leave every finite subset as the conductors grow.

Take the compact open Galois subgroup $G$ fixing the fields of $C(l^b)$ and $C(q)$ and the $q$-th roots of unity. Then $g\in G$ keeps the $C(q)$ image fixed, and its action on the chosen descendant stays in the indicated prefix of $\Gamma_j$. In particular its $D$ component is trivial since $D$ injects already at the first level. At the translates $\sigma_d g$ the class and chosen $q$-line in (2) are therefore $(d\gamma,A_c)$ with the **same** $\gamma$ for every $d$. The orientation of the torus translates of this line is also the transported one, by the CM action and commutativity of the Galois action over $K$. Consequently the entire function in (3) is read from these framed reductions.

By Theorem 3.5 of Cornut–Vatsal and the inequivalence in Section 2, for all sufficiently large $j$ the framed reductions of the $\sigma_d g$ translates can be prescribed independently on their respective components, with $g$ a single element of $G$. The components for representatives over one $c$ agree by our choice on $\mu_q$. There are only finitely many components, so possible variation in the initial pairing with $j$ causes no uniformity problem.

For the positive proportion assertion, use their Theorem 2.9 on the characteristic function of a prescribed tuple at this finite level, with the comparison of their Section 3.2.5. The norm-one orbit on each component has invariant probability of full support by transitivity. The finite-level comparison map is surjective, which suffices since the preimage of a prescribed point is nonempty open there. Thus each allowed finite tuple has positive limiting mass on its component, with a common positive lower bound for the finitely many possible choices, for all sufficiently large $j$. Haar probability on $G$ maps to uniform counting on the attained coset in the prefix. Its index there is bounded independently of $j$, since $G$ has fixed finite index and the full abelian Galois group surjects onto the ring class group. This proves the positive proportion in the full prefix. This argument does not require that the full $q$-basis level be Eichler.

## 4. From independence of reductions to a single total

Fix a component for one old class $c$ and consider the possible $R$-valued vectors in (3) from **one** representative and its Frobenius partner. Call the set of these vectors $\mathcal S\subset\mathcal B$. It is the same set for each of the $(l+1)/2$ representatives over this $c$, and vectors for all those representatives may be chosen independently by Section 3.

The differences of elements of $\mathcal S$ generate $\mathcal B$ over $R$. In fact fix $p\mid n$ and take a marked vertex with nonconstant $q$-list modulo $p$. Its functions on the lines have sum zero. The projective determinant-one translates span the full augmentation space over $\mathbf F_p$ by the additive-character and nonsplitting argument in [the prime-fiber calculation, Section 1](../notes/2026-12-11-full-difference-rank-on-the-prime-logarithm-fibers-and-the-one-missing-total.md). The differences already span this space. Otherwise a nonzero linear functional would be constant on the orbit, thus invariant on its span, whereas that argument excludes invariant functionals. The summation on $\ell$-fibers maps the augmentation space on the lines onto the augmentation space on the $n$ labels, by lifting each coordinate to one line. The Frobenius factor two preserves surjectivity. This holds at every $p\mid n$, so the Chinese remainder theorem proves the generation assertion.

Now choose $b_*\in\mathcal S$. The differences with this fixed base also generate. Select at most $(n-1)\omega(n)$ of them by choosing bases separately after reduction at each prime divisor of $n$. Write these differences as $b_i-b_*$. With $m=(l+1)/2$, write the desired vector as
$$
                  b_c=m b_*+\sum_i a_i(b_i-b_*),
                            \qquad 0\le a_i<n
$$
using integer representatives for coefficients in $R$. Condition (1) gives $\sum_i a_i\le m$. Assign $b_i$ to $a_i$ of the actual pairs and $b_*$ to the remaining pairs. Their sum with multiplicity one per pair is exactly $b_c$. Do this for every $c$ and apply the simultaneous prescription. This proves the theorem including (4).

## 5. What remains when the vertical coordinate is also summed

The full sum over $\gamma\in\Gamma_j$ is given by the Hecke descent of the prime-fiber calculation with $l$ inert in $K$. In even depth it is
$$
        \sum_{\gamma\in\Gamma_j}\sum_{d\in D}M_q(d\gamma)
                  =-(l+1)(-l)^{j/2-1} S_0,
$$
where $S_0$ is the original discriminant-$-w$ total. This multiplier is a unit of $R$. The unrestricted sum is zero in odd depth since there are no horizontal edges at the first step and $a_l(E)=0$. Thus even the unit values in (4) at individual vertical coordinates cannot by themselves imply a nonzero unrestricted total.

# The wild ternary moment on the Hurwitz order with arbitrary small local character at p

**Theorem (proved).** Put $F=\mathbf Q(\sqrt{-3})$ and take a prime $p\equiv2\bmod3$. Let $\theta$ be a finite order ring class character of $F$ of order dividing six, with ring conductor
$$
                2^j3^a p^b C,\qquad j,b\in\{0,1\},\quad
                a\in\{1,2\},\quad (C,6p)=1.
$$
In particular $\theta$ is ramified at three. At $2$ prescribe an unramified twist of Steinberg for $j=0$ (either sign allowed in the count) and the finite cuspidal sign for $j=1$. At $3$ prescribe the order-four cuspidal pair, and at $p$ a regular principal pair $\alpha,\alpha^{-1}$. All forms below have weight two, trivial character and exact level $2^{1+j}9p^2$.

Fix $\delta>0$ and suppose $C\le p^{1-\delta}$. Then

* At most $p^{o(1)}(1+C^2/p)$ principal labels $\alpha$ fail to give a system $g$ with $L(g/F,\theta,1)\ne0$.
* For each $m=p-1,(p-1)/2$ and **each** character $\alpha$ of order $m$, the number of distinct complex systems with this nonvanishing is
$$
                    \gg_{\delta,\epsilon}p^{-\epsilon}(p/C)^{2/3}       \tag{1}
$$
for every $\epsilon>0$ and sufficiently large $p$. These systems are non-CM.

The actual case of interest is $\theta=\eta_J(x\circ N)$ in [the binary sign switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md), where the Cartan field of the original curve can vary. The local $p$-character may be trivial or quadratic. Thus the ordered pole argument of [the wild marked-period theorem](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md), which uses growing angular order, does not give the result. We adapt [R2070 §§7–8](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md) with a fixed orientation at two and a nontrivial unipotent line at three.

## 1. Actual marked periods

Use the Hamilton algebra ramified at two and infinity, its Hurwitz maximal order $\mathcal R$, $H=\mathcal R^\times/\{\pm1\}$ of order twelve, and an embedding of $F$ optimal at two and $p$. At $p$ and three retain the projective markings $G=\mathrm{PGL}_2(\mathbf F_p)$ and $G_3=\mathrm{PGL}_2(\mathbf F_3)$, by taking the inverse images of the scalars at these split-algebra places. At two retain $C_2=\mathbf F_4^\times$ for $j=1$ via residue reduction of units, and put $C_2=1$ for $j=0$ with maximal compact there. Elsewhere take maximal level. Class number one identifies the finite marking set with $H\backslash (C_2\times G_3\times G)$, as in [the dyadic marking theorem](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) and [the wild marked-period theorem](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md).

Set $c=3^{a-1}C$. For $r=1$ or an inert prime $r\nmid 6pC$ use the multiplier lattice of conductor $cr$, fixed at two and $p$. At three take the basis $(1,3^{a-1}\sqrt{-3})$. Its order units act modulo scalars by the lower unipotent group, with kernel the units of ring exponent $a$, by the matrix calculation of [the wild marked-period theorem, §1](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md). Thus the toric sum uses the pullback of $\theta^{-1}$ to ring conductor $2^j3^a p Cr$, even for $b=0$. The sums at $r$ belong to the away Hecke span of the sum at one. Indeed the $r+1$ neighbours are all descending since $r$ is inert, and local units act transitively on them with stabilizer the new order units. The marked order at the start already has no units beyond the signs. The same coset calculation holds for an imprimitive character at the extra marked prime $p$.

Let $\nu$ be the matching residue character at two, $w$ a unit vector on the matching unipotent line in the ternary standard type $\sigma$, and $v_\alpha$ a unit vector on the $\theta_p$-unit line in the finite principal series $\pi_\alpha$. Each line has multiplicity one. At $p$ this follows by simple transitivity of the nonsplit torus on the projective line, valid even for the trivial weight. Use inverse characters consistently if projecting with the opposite translation convention. For $r>1$ there are no extra base units. Summing the marked fibres over $\operatorname{Pic}(\mathcal O_{cr})$ gives the class Fourier image, up to a common nonzero scalar, as a fixed right functional times the vector
$$
      W_r^\alpha=\frac1{\sqrt{12h_{cr}}}\sum_i
                  e_i\,\sigma(g_{i,3})w\otimes\pi_\alpha(g_{i,p})v_\alpha ,
      \quad h_{cr}=\#\operatorname{Pic}(\mathcal O_{cr}).             \tag{2}
$$
The index runs over the base ideal classes and their twelve translates by $H$. The $e_i$ are unit complex numbers, the toric weights and residue factors at two, independent of $\alpha$. This follows by the three independent finite unit sums over $C_2$, the unipotents at three and the torus at $p$, as in [the wild marked-period theorem, §2](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md). Each fibre is a product because the base units are signs. In particular (2) uses the actual local characters, including every possible unit order dividing six at $p$.

By class-module multiplicity one and Jacquet–Langlands, each contributing system has a single line at the three specified weights. The nontrivial ternary cuspidal type excludes reduced-norm characters. Maximal compact at two transfers to Steinberg up to unramified twist, and the nontrivial residue character transfers to the binary sign by [the dyadic marking theorem, §1](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). The other two finite types have conductor exponent two. Hence rank $t$ of the columns (2) forces at least $t$ distinct systems nonzero on the initial period. The period sums are the actual torus integrals up to nonzero volume factors by the computed stabilizers. By J.-L. Waldspurger, [*Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie* (1985)](https://www.numdam.org/item/CM_1985__54_2_173_0/), the corresponding central values are nonzero.

## 2. Why no reverse axis can cancel a diagonal term

Each summand corresponds to the marked optimal embedding with pure axis $X_i$ the image of $cr\sqrt{-3}$ in the Hurwitz order. It has norm $3c^2 r^2$. If axes for $r,s\le R$ become parallel modulo $p$, then
$$
        s X_i\equiv\pm r X_l\bmod p\mathcal R,\qquad
        p^2\mid 6c^2rs\mp\operatorname{Trd}(X_i\overline{X_l}).
$$
Indeed the norm of the difference has a factor $rs$, which is invertible modulo $p$. For $12c^2R^2<p^2$ this forces equality in characteristic zero. All the embeddings in (2) have the **same residue embedding at two**. To see this, the chosen multiplier lattices are unchanged there. The local component of a torus idèle lies in $\mathbf Q_2^\times\mathcal O_{F,2}^\times$ since two is inert. After splitting off this central scalar, the global principal generator used to represent the marked class has dyadic component in $\mathcal R_2^\times$. Its conjugation induces the identity on the residue field $\mathbf F_4$, as does any of the twelve unit translates. Reversal, however, would conjugate the residue embedding by the nontrivial field automorphism (use $\zeta_3$, not merely the trace-zero generator). Thus characteristic-zero reversal is impossible. Equality with orientation gives $r=s$ by optimality, the same base ideal class by comparing the two principal generators in the centralizer $F^\times$, and the same unit translate since $\mathcal O_{cr}^\times=\{\pm1\}$. This also proves that distinct summands give distinct integral axes. The exact diagonal in the Gram matrix of (2) is consequently the identity. No nonquadraticity at $p$ was used.

## 3. Summed Gram estimate

For each $r,s$ remove the identical-axis terms and write the remaining Gram entry as the matrix coefficient at $v_\alpha$ of a common group algebra element, divided by $12\sqrt{h_{cr}h_{cs}}$. Its terms are $[g_{i,p}^{-1}g_{l,p}]$ with coefficients $\bar e_i e_l$ times the ternary inner products of the two unit vectors, or their simultaneous conjugates according to convention. These coefficients are independent of $\alpha$ and bounded by one. Sandwich this element by the orthogonal idempotent $e$ of the prescribed torus character at $p$, unchanged throughout the family. For distinct axes the intersection of a torus with the conjugate has order at most two. Thus, writing $m_D$ for the number of terms in a torus double coset $D$, the squared coefficient norm after projection is $\ll p^{-2}\sum_D m_D^2$.

Here is the count with the extra finite marking. Put $T=c^2rs$. A double coset fixes the residue of $\operatorname{Trd}(X_i\overline{X_l})$ modulo $p$ by invariance of the inner product under the two stabilizers. For integral trace $t$ with $|t|\le6T$, the two axes represent a binary form with coefficients $3c^2r^2,t,3c^2s^2$ by the fixed positive ternary lattice of pure Hurwitz quaternions. It is nondegenerate by §2. The bound of Einsiedler, Lindenstrauss, Michel and Venkatesh, [Proposition 3.4 and Appendix A](https://ems.press/content/serial-article-files/44237?nt=1#page=22), used in R2070 §7, bounds the number by $p^{o(1)}\sum_{u\mid g,\,u^2\mid t}u$, where $g^2$ is the largest square dividing the gcd of the two diagonal coefficients. Each ordered pair is counted at most once by §2. The number of eligible $t$ for a fixed $u$ is $O(1+T/u^2)$ and at most $O(1+T/(pu^2))$ per residue. Cauchy over divisors and $g^2\le3T$ therefore give
$$
               \sum_D m_D^2\le p^{o(1)}(T+T^2/p).
$$
All estimates are for polynomial sizes. Finite group Plancherel costs at most $2|G|/(p+1)$ when summing squared unit matrix coefficients over the regular principal labels, since only inverse labels can repeat a type. As $h_{cr}h_{cs}=T p^{o(1)}$, we obtain
$$
 \sum_\alpha
   |\langle W_r^\alpha,W_s^\alpha\rangle-\mathbf1_{r=s}|^2
               \le p^{o(1)}(1+c^2rs/p).                            \tag{3}
$$

Choose a single inert prime $r\ll\log^2 p$ outside $6pC$ using the prime number theorem in the fixed progression. Every failing label contributes one on this diagonal, proving the first bound. For (1) choose $R=p^{-\gamma}(p/C)^{2/3}$ with $0<\gamma<\min(\delta/3,\epsilon/2)$. Then $12c^2R^2<p^2$ eventually, and there are $k\gg_\delta R/\log p$ available inert primes in $(R/2,R]$. Average (3) over the $\varphi(m)=p^{1-o(1)}$ exact-order labels and sum over all $k^2$ entries. The mean squared Hilbert–Schmidt distance from the identity is
$$
             \le k^2 p^{o(1)}(p^{-1}+c^2 R^2/p^2)=o(k).
$$
Some label has rank at least $k/2$. The same rank holds at every label of this order. In the class Fourier description one can use unnormalized character sums in place of unit vectors. All the fixed character values are in $\mathbf Q(\zeta_6)$ and the principal series and its torus projector can be realized over $\mathbf Q(\zeta_6,\zeta_m)$ by the homogeneous model. The two cyclotomic fields have trivial intersection since $(m,6)\mid2$. Thus all primitive labels are conjugate with the remaining data fixed. Equivalently conjugate the finite module and the period vectors before taking their rank.

The spectral implication of §1 gives (1). A CM form cannot have a Steinberg place. For the binary sign case the argument in [the binary sign switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md) excludes CM using the nonquadratic ratio at $p$, the conductor at two and inertness of $p$ in $F$. This completes the proof.

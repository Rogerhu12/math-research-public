# R3650 — At most one moving cubic color carries a single class pair at any large prime and the unshifted Artin color is always clear

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-at-most-one-moving-cubic-color-carries-a-single-class-pair-at-any-large-prime-and-the-unshifted-artin-color-is-always-clear.md)。以下保留全部证明正文。

# At most one moving cubic color carries a single class pair at any large prime and the unshifted Artin color is always clear

Let $K=\mathbf Q(\sqrt{-3})$, $A_0$ be a fixed finite subgroup of $\mathbf Q_{>0}^{\times}/\mathbf Q^{\times3}$ and
$$
 B=K(\sqrt[3]{a}:a\in A_0),\qquad M=B(\sqrt[3]p),\qquad
 F_{a,p}=\mathbf Q(\sqrt[3]{ap}),\qquad J_{a,p}=K F_{a,p}.
$$
Use fixed positive integral representatives for $a$, and take sufficiently large rational primes $p\equiv2\bmod3$. The $F_{a,p}$ are the real nonnormal cubic subfields specified by the real radicals in this formula. The $J_{a,p}$ run through **all** moving cubic Kummer lines over $K$: raise a representative with $p$-exponent two to its square to normalize the exponent to one. Put $h_{a,p}=h(F_{a,p})$.

* Individually $h_{a,p}=O_{A_0}(p)$, and for every two different $a,b$ one has $h_{a,p}h_{b,p}=o_{A_0}(p^2)$ **as $p$ runs over the entire set**. For the unshifted field $h_{1,p}\le(3/4+o(1))p<p$ at every sufficiently large $p$.
* Consequently the whole ordinary class group $\operatorname{Cl}(M)[p^\infty]$ is either zero or a single two-dimensional standard representation over $\mathbf F_p$ inflated from exactly one of the $S_3$-quotients $\operatorname{Gal}(J_{a,p}/\mathbf Q)$ with $a\ne1$. In the latter case its exponent is exactly $p$. On a subset of relative natural density one the group is zero. All three assertions apply with $A_0=\langle19,37\rangle$ and persist under any fixed congruence restrictions on the study primes of positive density.
* For either fixed Fermat curve $F_q:x^3+y^3=q$, $q=19,37$, its actual cubic torsion quotient over $K$ is $K(\sqrt[3]{p q^{-u}})$, where $u=(p^2-1)/3\bmod3$. When $p\equiv2,5\bmod9$ these are distinct moving lines. For **every** sufficiently large such $p$ at least one of these two fixed curves has trivial entire class $p$-group in its cubic torsion subfield and in **all** its successive cubic-tame, full-wild division layers. Both do on a density-one subset. For $u=0$ both have the unshifted line and both conclusions hold at every sufficiently large such $p$.

The comparisons use an actual upper bound on the absolute class numbers. The [single inert cubic wild tower](../notes/2026-12-13-a-primitive-cubic-twist-point-inside-the-original-division-fields-and-vanishing-of-the-whole-class-group-on-their-native-cubic-wild-tower.md) already obtained cubic class vanishing with an $O_\epsilon(X^\epsilon)$ exceptional set for its inert family and propagated through the wild layers. The [ordinary cubic character comparison](../notes/2026-12-13-all-eight-native-cubic-characters-of-the-ordinary-division-field-and-the-nonatomic-relative-class-number-distribution.md) and its predecessors gave related density-one results for split fields. Here the fixed ratio of **two** moving characters removes the exceptional set for the pair, and the upper bound with its leading constant removes it for the particular unshifted character alone. The identification with the two inert Fermat markings uses the [eight moving Selmer groups](../notes/2026-12-14-eight-cubic-twist-selmer-groups-vanish-at-the-varying-inert-prime-and-the-same-physical-fermat-angle-has-a-unit-constant.md).

## An individual bound with the constant retained

Write $\chi=\kappa_{ap}=(ap/\,\cdot\,)_3$ for the primitive character over $K$ and $d_F=|\operatorname{disc}F_{a,p}|$. The permutation representation of the three roots is $1\oplus\operatorname{Ind}_{K}^{\mathbf Q}\chi$, giving $\zeta_F(s)=\zeta(s)L_K(s,\chi)$. The bounds $p^2\le d_F\ll_{A_0}p^2$ follow from tame total cubic ramification at $p$ and bounded discriminant elsewhere; the latter also follows by using the polynomial $X^3-ap$. For $a=1$ we have $d_F\le27p^2$ directly. If $\varepsilon>1$ is the positive real generator of the free unit group, its other embeddings have absolute value $\varepsilon^{-1/2}$ and it generates this prime-degree field. Consequently
$$
 d_F\le|\operatorname{disc}\mathbf Z[\varepsilon]|
 \le 4\varepsilon^{-1}(\varepsilon+\varepsilon^{-1/2})^4,\qquad
 R_F=\log\varepsilon\ge\tfrac23\log p-O(1).
$$
The discriminant inequality uses all three differences of the conjugates. The real analytic class number formula gives $h_F R_F=(\sqrt{d_F}/(2\pi))L_K(1,\chi)$.

Here we can keep the leading constant in the upper bound for this $L$-value. Let $c=2\pi/\sqrt{d_F}$, $b(n)=[n^{-s}]L_K(s,\chi)$ and $E_1(y)=\int_y^\infty e^{-x}\,dx/x$. The exact formula in [Louboutin, Nagoya Math. J. 138 (1995), section 3, pp. 201–202](https://doi.org/10.1017/S0027763000005249) is
$$
 L_K(1,\chi)=\sum_{n\ge1}\frac{b(n)}n e^{-cn}
                     +c\sum_{n\ge1}b(n)E_1(cn).
$$
The ideal counts $a_K(n)$ bound $|b(n)|$. Their partial sums are $Bt+O(\sqrt t+1)$ with $B=\pi/(3\sqrt3)$: count nonzero lattice points of $\mathbf Z[\omega]$ of norm at most $t$ and divide by six. Partial summation bounds the first sum by $B\log(1/c)+O(1)$. The second in absolute value is $O(1)$, since $\sum_{n\le t}a_K(n)\ll t$ and integrating the defining exponential integral gives $c\int_c^\infty O(x/c)e^{-x}\,dx/x=O(1)$. Thus
$$
 L_K(1,\chi)\le B\log p+O_{A_0}(1).
$$
Combining the bounds gives $h_{a,p}=O_{A_0}(p)$. For $a=1$ the explicit leading constant is $\sqrt{27}\,B/(2\pi\cdot(2/3))=3/4$.

## Two large class numbers are incompatible at the same prime

For a rational prime $s$ split in $K$, away from all conductors, write $z=\chi(\mathfrak s)$ at one of the two primes. The other value is its inverse. If $z\ne1$, the Euler factor of $L_K(s',\chi)$ at $s$ as a function of $X=s^{-s'}$ is
$$
 (1+X+X^2)^{-1}=(1-X)/(1-X^3).
$$
The absolute coefficient series there is $(1+X)/(1-X^3)$, whereas that of $\zeta_K$ is $(1-X)^{-2}$. The quotient at $X=1/s$ equals
$$
 \lambda_s=\frac{(1-1/s)^2(1+1/s)}{1-1/s^3}
                  =1-\frac1s+O(s^{-2})<1.
$$
Thus for any **fixed** finite set $T$ of such split primes at which $z\ne1$,
$$
 L_K(1,\chi)\le B\left(\prod_{s\in T}\lambda_s\right)\log p+O_{T,A_0}(1).
                                                                         \tag{1}
$$
Indeed majorize multiplicatively by $a_K$ outside $T$ and use the actual absolute coefficients at $T$. The resulting Dirichlet series is $\zeta_K$ times the product of the indicated rational local quotients. Its coefficients have partial sums $B(\prod\lambda_s)t+O_T(\sqrt t+1)$ by convolution: the correcting Euler series have absolutely convergent coefficient sum weighted by $n^{-1/2}$. The same two weighted estimates prove (1). This argument does not discard Euler factors from a norm equation or from a value of a different conductor.

For distinct $a,b$, the fixed quotient $\chi_{a,p}/\chi_{b,p}=\kappa_{a/b}$ defines a nontrivial cyclic cubic extension of $K$. Rational primes split in $K$ with nonidentity Frobenius in this extension have positive density by Chebotarev, and their reciprocal sum diverges. Choose a fixed finite set $S$ of them. At each $s\in S$, once $p$ is outside $S$, at least one of the two actual characters has $z\ne1$. Apply (1) with the corresponding subsets separately. The two main factors in the product are bounded by $\prod_{s\in S}\lambda_s$, since each $s$ occurs at least once. The error terms are uniform over the finitely many subsets of $S$. Taking a limsup first as $p\to\infty$ and then exhausting $S$ gives
$$
                       L_K(1,\chi_{a,p})L_K(1,\chi_{b,p})
                                           =o_{A_0}((\log p)^2).
$$
This proves the asserted product bound for the class numbers. It applies to every pair simultaneously because the old group is fixed and finite.

For the density-one assertion, choose instead fixed $s$ completely split in $B$ and prime to all old restrictions. If $p$ is a noncube modulo $s$, then all $\kappa_{ap}$ are nontrivial at $\mathfrak s\mid s$. For any finite collection of these $s$, the indicators $I_s$ of these events are independent with mean $2/3$ in prime density, also after restriction to the original progression. This follows from the Chinese remainder theorem and the prime number theorem for fixed progressions. The mean of $\sum I_s/s$ tends to infinity since the completely split $s$ have positive density, whereas its variance is bounded by $\sum 1/s^2$. Hence outside a subset of upper density tending to zero the product of the corresponding $\lambda_s$ is smaller than any prescribed positive number. Applying (1), first with this finite collection fixed and then letting it grow, shows $\max_a h_{a,p}/p\to0$ in density. In particular no $h_{a,p}$ is divisible by $p$ at relative density one. The displayed product estimate, unlike this last statistical strengthening, has no exceptional primes.

## The integral class group and the unramified deformation at the marked Artin representation

Write $G=\operatorname{Gal}(M/\mathbf Q)=H\rtimes\langle c\rangle$, $H$ elementary abelian of exponent three and $c$ complex conjugation acting by inversion. At $p>3$ this group has order invertible in $\mathbf Z_p$. Besides the trivial and sign representations its irreducibles are the two-dimensional inductions of the pairs $\{\chi,\chi^{-1}\}$ of nontrivial characters of $H$. They have integral standard $S_3$-models, remain absolutely irreducible in characteristic $p$, and each has a one-dimensional $c$-fixed space. For a fixed line with character $\chi$, transfer through $M^{\ker\chi}$ and subsequently through its cubic real subfield identifies the $p$-class multiplicity with the $p$-class group of that real subfield. Explicitly the trivial and sign parts already vanish by transfer from $\mathbf Q,K$, which have class number one. Taking $\ker\chi$-invariants retains only its standard type; then taking $c$-invariants takes one free coordinate of that type. This argument is integral, or can be applied at every successive $p$-power graded piece, because the group orders are units. Old lines have fixed class numbers.

The individual class bound makes each moving multiplicity cyclic of order at most $p$, since $h_{a,p}<p^2$. The product bound leaves at most one nonzero multiplicity; the unshifted one vanishes individually. This proves the full class group assertions. The same assertions hold for ray groups of **arbitrary depth** at any fixed finite set of old residue characteristics, and conductor exponent at most one at all places above $p$. Indeed at old places every possible residue degree is bounded by $[M:\mathbf Q]$ and the principal units are pro-residue-characteristic. For sufficiently large $p$ none of these residue multiplicative groups has $p$-torsion. At $p$ the tame residue multiplicative groups likewise have order prime to $p$.

In particular on the actual unshifted $S_3$ Artin representation $\bar V=\operatorname{Ind}_{K}^{\mathbf Q}\bar\kappa_p$ there is no deformation tangent unramified on $I_{J_{1,p},v}$ at $v\mid p$, with ramification elsewhere confined to fixed old places. This holds for $\operatorname{ad}^0\bar V$ as well as the full endomorphisms. Restriction to $G_{J_{1,p}}$ identifies such a cocycle with an equivariant homomorphism to a trivial finite $p$-group, by inflation–restriction and $p\nmid6$. It must factor through the ray groups just shown to be $p$-free. The result also gives uniqueness of the integral lift with these ramification conditions, up to strict equivalence, over a complete local coefficient ring with finite residue field and the usual congruence filtration: two lifts agreeing modulo its $n$th maximal-ideal power differ in the next graded piece by such a cocycle, provided the lifts have trivial inertia on $I_{J_{1,p},v}$ at $p$. Alternatively their restrictions to $G_{J_{1,p}}$ have pro-$p$ image, and any nontrivial such image would have a nonzero cyclic $p$-quotient allowed by these ray conditions. Once they factor through $S_3$, averaging gives uniqueness. In particular this applies to finite-image lifts tame of order prime to $p$ on inertia above $p$. The positive-weight CM specializations have genuine wild inertia and require their local condition to be accounted for separately.

## Native cubic division fields and all wild depths

Let $D$ be the original conductor-$27$ CM character, and write $\psi_q=D\bar\kappa_q$ for the Hecke character of $F_q$ as in the eight-twist comparison. At a prime ideal with primary generator $\lambda$ away from $3pq$ one has by cubic reciprocity
$$
  (\psi_q\bmod p)^{(p^2-1)/3}(\lambda)
       =\kappa_p((\lambda))\,\bar\kappa_q((\lambda))^{u},
          \qquad u=(p^2-1)/3\bmod3.
$$
The sign in the primary associate of $p$ is a cube. Inertia at $p$ gives the full Cartan $(\mathcal O_K/p)^\times$ by the height-two CM formal group (equivalently the local Lubin–Tate character). Thus the cubic quotient is nontrivial and the kernel gives exactly the stated $J_{q^{-u},p}$. In the two nonzero classes of $u$ the $q=19$ and $q=37$ lines are distinct by their valuations at the old primes. The pure line $K(\sqrt[3]p)$ is also the true residual Artin base for $\theta(D^{2(p+1)/3})$ after the half Tate shift in the eight-twist comparison.

For either fixed curve take at each depth the division subfield retaining the entire wild Cartan and its cubic tame quotient, and quotienting by the rest of the Teichmüller group. Above the tame cubic field the extension is a $p$-extension, unramified outside its unique place over $p$, which is totally ramified throughout. The full local ramification follows from the CM formal group, and the old inertia has order dividing six so contributes no new $p$-inertia. The one-prime class-group lemma from the linked wild-tower comparison now applies. For clarity, at each cyclic step of degree $p$ the ambiguous class number formula has a single ramification factor $p$ canceled by the degree, and the remaining unit norm index occurs in the denominator. Thus a $p$-free base class group gives $p$-free invariants in the upper class group, and a nonzero finite $p$-group under a $p$-group action always has nonzero invariants. Iterate along a cyclic filtration. This proves the simultaneous native assertions at every depth for each clean line. One cannot apply the same single-prime argument directly to the full compositum with all old radicals, where the prime may split into several places.

The original residual elliptic character still has order $p^2-1$ at tame inertia. The class theorem removes specific cubic constituents, and the integral Artin rigidity controls the indicated base theta representation. To bound the original order-two Rubin coefficient one still needs a comparison through the positive-weight local condition and the physical marked period.

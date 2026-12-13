# R3114 — Exact tame local densities for the ramified-prime Selmer components over the entire Hilbert class field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-tame-local-densities-for-the-ramified-prime-selmer-components-over-the-entire-hilbert-class-field.md)。以下保留全部证明正文。

# Exact tame local densities for the ramified-prime Selmer components over the entire Hilbert class field

Keep $A=389{\rm a}1$, $p\equiv7\bmod8$, $K=\mathbf Q(\sqrt{-p})$, $H$ its Hilbert class field, and $C=\operatorname{Gal}(H/K)$, of odd order $h<p$, as in [the ramified-prime Selmer theorem](../notes/2026-12-13-vanishing-of-the-usual-selmer-components-at-the-ramified-discriminant-prime-on-every-descended-pro-p-layer.md). Take a sufficiently large ordinary $p$ with $389$ inert and $a_p(A)\not\equiv1\bmod p$. Write $V=A[p]$. For a finite prime $v\nmid389p$ of $K$ let $g_v$ be its arithmetic Frobenius in $C$ and let $T_v$ be Frobenius on $V$. For a class character $\kappa$ with values in an unramified $p$-adic coefficient ring, call $v$ allowed for $\kappa$ if
$$
                 \bar\kappa(g_v)^{-1}\text{ is not an eigenvalue of }T_v.
                                                                    \tag{1}
$$
The choice of inverse corresponds to projecting to the $\kappa$-eigenspace for the action on cohomology over $H$. The criterion and conclusions are valid separately for the inverse character.

Let $\mathcal S_\kappa$ be the set of all these allowed primes and the prime over $p$. For every finite field $M$ inside the maximal pro-$p$ extension of $K$ unramified outside $\mathcal S_\kappa$, if $Y(\kappa)$ is a unit at the chosen embedding then
$$
      e_\kappa\operatorname{Sel}_{p^\infty}(A/HM)
            =e_\kappa\Sha(A/HM)[p^\infty]=0,                         \tag{2}
$$
where extension of scalars to the unramified character ring is understood. Both the set of allowed ramification primes and the degree of the layer may be unbounded. A finite subextension uses only finitely many of them.

For $n=\operatorname{ord}\kappa$, put $a=\gcd(n,p-1)$ and $b=\gcd(n,p^2-1)$. The exact natural density among primes of $K$ failing (1) is
$$
 \frac{a}{n}\frac{p^2-3}{(p-1)^2(p+1)}
       +\frac{b-a}{n}\frac{2}{p^2-1}.                              \tag{3}
$$
Moreover a **single** allowed ramification set, chosen independently of $\kappa$, simultaneously preserves the unit components for all the characters in [the polynomial lower bound](../notes/2026-12-13-polynomially-many-unramified-unit-branches-on-the-original-389-curve-with-simultaneous-tests-at-split-ideals.md). Its density is at least $1-O((\log p)/\sqrt p)$. On the density-one family in [the full class-field generation theorem](../notes/2026-12-13-the-ramified-prime-unit-characters-generate-the-whole-hilbert-class-field-and-distinguish-every-bounded-family-of-classes.md), these zero components still have character fields generating all of $H$.

## Local descent with arbitrary extra ramification

First take $M/K$ finite Galois, of $p$-power degree with group $P$. Then the group of $HM/K$ is $C\times P$ and $A(HM)[p]=0$, by the large residual image over $H$ and the fixed-vector property for $p$-groups. Inflation-restriction identifies global $H^1(H,V)$ with $H^1(HM,V)^P$. At places over $p$ the ordinary nonanomalous local condition descends as in the linked ramified-prime result. At the good places unramified in $M/K$ the ordinary Kummer condition there is the unramified one and descends because inertia does not change; the same reasoning applies at $389$, which stays unramified with multiplicative discriminant valuation one.

At an extra prime $v$ the local conditions upstairs can be bypassed because the entire singular quotient of local cohomology downstairs at the chosen character is zero. Indeed descent through the unramified prime-to-$p$ extension $H/K$ identifies the $\kappa$ component of the direct sum over places above $v$ with local cohomology of $V\otimes\bar\kappa^{-1}$ over $K_v$. The usual finite local condition is unramified since the curve is good and the twist is unramified. The quotient by it is
$$
             (V(-1)\otimes\bar\kappa^{-1})^{\operatorname{Frob}_v};
$$
this follows from tame inertia and cohomological dimension one for the finite residue field. It vanishes unless $T_v$ has eigenvalue $(Nv)\bar\kappa(g_v)$. Since $\det T_v=Nv\bmod p$, the product of the two eigenvalues converts this condition exactly to failure of (1), even in the repeated-root case. Thus every global invariant residual Selmer class upstairs in the $\kappa$ component descends into the **usual** residual Selmer group at all places of $H$. Conversely restriction preserves the usual local condition. Consequently for any $\kappa$, including the trivial character,
$$
  \big(e_\kappa\operatorname{Sel}_p(A/HM)\big)^P
         \simeq e_\kappa\operatorname{Sel}_p(A/H),                    \tag{4}
$$
provided the extra ramification obeys (1). Coefficient extension to the residual splitting field is understood in (4). A nonzero $\kappa$ component upstairs has nonzero $P$-invariants since $P$ is a $p$-group and commutes with $C$. The established base vanishing for $Y(\kappa)$ a unit now gives (2) at the residual level, and hence at all $p$-power levels because there is no rational $p$-torsion. For nonnormal $M$ one restricts to its finite normal closure inside the same pro-$p$ extension; the restriction map is injective for the same reason.

## Counting the local condition

The fiber-product intersection $H\cap\mathbf Q(A[p])=K$ gives
$$
 \operatorname{Gal}(H\mathbf Q(A[p])/K)
     =C\times G^+,\qquad G^+=\{T\in\operatorname{GL}_2(\mathbf F_p):
                                                \det T\text{ square}\}.
$$
Chebotarev over $K$ thus makes $g_v$ and $T_v$ independently uniform for conjugacy-invariant tests. For a specified eigenvalue $u\in\mathbf F_p^\times$, matrices in $G^+$ with distinct eigenvalues $u,t$ require $t\in u(\mathbf F_p^\times)^2$ and $t\ne u$. There are $(p-3)/2$ choices, each contributing $p(p+1)$ matrices. The repeated eigenvalue contributes the scalar and the nonscalar Jordan class, in all $p^2$ matrices. Division by $|G^+|=p(p-1)^2(p+1)/2$ gives
$$
                      d_1=\frac{p^2-3}{(p-1)^2(p+1)} .
$$
For $u\in\mathbf F_{p^2}^\times\setminus\mathbf F_p^\times$ the trace and determinant are forced to be $u+u^p$ and $u^{p+1}$. The single nonsplit conjugacy class lies in $G^+$ if the determinant is a square. Here $u$ has odd order since $h$ is odd, so it is. Its fraction of $G^+$ is $d_2=2/(p^2-1)$ by the nonsplit Cartan centralizer. An element outside $\mathbf F_{p^2}$ cannot occur. There are exactly $a$ values in the first case and $b-a$ in the second in the cyclic character image of order $n$, proving (3).

For a common allowed set, exclude $v$ whenever an eigenvalue of $T_v$ belongs to the reductions of $\mu_h$. For each $g_v$ the union bound over this fixed set gives excluded proportion at most
$$
       \gcd(h,p-1)d_1+
            \big(\gcd(h,p^2-1)-\gcd(h,p-1)\big)d_2
          \ll h/p\ll(\log p)/\sqrt p .
$$
This common condition even gives (4) at every class character, whether or not its base group vanishes. The densities here are prime-ideal densities in $K$.

## Prescribed split division primes and the difference at inert primes

For each nonidentity $g\in C$ and each $m\ge1$, one may prescribe infinitely many rational primes $l$ which split completely in $\mathbf Q(A[p^m])$ and split in $K$ with Frobenius $g$ at one of the two primes in $H/K$. Indeed the $p$-adic image of the fixed curve is full for sufficiently large $p$, the commutator of $\operatorname{GL}_2(\mathbf Z/p^m)$ contains $\operatorname{SL}_2(\mathbf Z/p^m)$, which is perfect for $p\ge5$, and the same generalized-dihedral abelianization proof gives $H\cap\mathbf Q(A[p^m])=K$. Chebotarev in the fiber product realizes the pair $(g,1)$, with inverse orientation at the conjugate prime of $K$.

At such $l$ the original rational $V$ has both Frobenius eigenvalues one and $l\equiv1\bmod p^m$. The rational residual singular quotient has dimension two. At both primes of $K$ over the same $l$, however, (1) holds for **every** $\kappa$ with $\kappa(g)\ne1$. Arbitrarily many of these rational places can be allowed to ramify at once in (2). On the fixed two-split zero-free families in the full generation theorem, $\gg_{\epsilon}p^{1/1057-\epsilon}$ unit characters detect any given nonidentity $g$, uniformly in $g$. These preserved characters still generate the full dual of $C$, even with **two** nonidentity Frobenius classes $g_1,g_2$ prescribed. To see this, for every $t\ne1$ use the integral group algebra word $(T_{g_1}-1)(T_{g_2}-1)(T_t-1)$. It is nonzero: in the dual group the three kernels of evaluation at $g_1,g_2,t$ each have index at least three, and their union has size strictly less than $h$ since they overlap at the identity. There is therefore a complex character on which every factor is nonzero. The moving finite-support estimate of the linked full-generation theorem supplies $\gg_{\epsilon}p^{1/1057-\epsilon}$ unit characters with all three factors nonzero, on each of its two-split zero-free families. The bounded-column independence alone gives at least one such character on its relative density-one family. The element $t$ being arbitrary, the preserved characters have trivial common kernel. This proof works for up to $r-1$ prescribed nonidentity classes when $r$ is the least prime divisor of $h$ and the list length is bounded independently of $p$. For larger bounded lists the same counting conclusion holds whenever the testing word, including $T_t-1$, is nonzero.

By contrast, a rational prime $l$ inert in $K$ gives the principal prime ideal $(l)$, so $g_{(l)}=1$ for every such $l$. No unramified class character alters the residual singular quotient at this prime. In particular for a level-raising inert prime with one Frobenius eigenvalue $\pm1$ on $V$ over $\mathbf Q$, squaring for the prime of $K$ gives eigenvalue one. Such a place fails (1) for every class character. This explains why the simultaneous tame allowance at split division primes does not itself control the original level-raising condition on the trivial character.

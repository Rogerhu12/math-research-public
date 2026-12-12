# R2337 — An exact index formula on two locally soluble genus-one curves and counting the maximal defects

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-exact-index-formula-on-two-locally-soluble-genus-one-curves-and-counting-the-maximal-defects.md)。以下保留全部证明正文。

# An exact index formula on two locally soluble genus-one curves and counting the maximal defects

Let $E/k$ be an elliptic curve over a number field, with $\operatorname{End}_k E=\mathbf Z$. This holds over $\mathbf Q$ for both the CM and non-CM curves in the problem. Let $T_\xi,T_\eta$ represent **usual** classes $\xi,\eta\in\Sha(E/k)$, and put $F=k(T_\xi)$. All curves counted below carry their specified $E$-torsor structures. Define
$$
       d=\operatorname{ord}\xi,\qquad
       m=\operatorname{ord}(\eta\bmod\langle\xi\rangle),\qquad
       m\eta=a\xi ,
$$
with $a$ determined modulo $d$. Then
$$
 \boxed{\quad
      \operatorname{per}(T_{\eta,F})=m,\qquad
      \operatorname{ind}(T_{\eta,F})
               =m\,\frac{\gcd(m,d)}{\gcd(m,d,a)}.
       \quad}                                                            \tag{1}
$$
The index is the gcd of closed-point degrees over $F$, equivalently the positive generator of the degrees of actual line bundles. In this setting it is also the least degree of a closed point by Riemann–Roch. In particular when $\eta$ has order $p^{2b}$ and $\xi=p^b\eta$, the period is $p^b$ and the index is $p^{2b}$. The fields used here all have transcendence degree one and genus one. The invariant in (1) is the index of a **torsor** over the base function field. For index reduction of a Brauer class see [Krashen and Lieblich](https://arxiv.org/abs/0706.1072), and for the different higher-dimensional field and Brauer period in this problem see the [hyperelliptic pencil](../notes/2026-12-12-a-birational-hyperelliptic-pencil-with-exact-visible-kernel-and-no-index-drop-for-any-higher-root.md).

## Two descent conditions on a product

An $F$-point of the torsor of class $j\eta$ is a $k$-map from $T_\xi$ to that torsor, since a rational map from a smooth curve to a proper curve extends. The linear part over $\bar k$ is multiplication by an integer $u$, by rigidity and the hypothesis on endomorphisms. Such a map exists exactly when $j\eta=u\xi$. This follows by writing the map as multiplication followed by translation and comparing the two translation cocycles. It also includes constant maps. This gives the first formula in (1).

For the second formula take $Y=T_\xi\times_k T_\eta$. The degrees on the generic fiber of actual line bundles on $Y$ give all the required degrees. Indeed a divisor on the smooth generic curve extends by closure to a Weil divisor on the regular surface and hence to a Cartier divisor. Over $\bar k$ use origins and the two principal polarizations to write a divisor class modulo $\operatorname{Pic}^0$ as a symmetric matrix
$$
                             M=\begin{pmatrix}i&u\\u&j\end{pmatrix}.
$$
Here we consider the Galois-invariant classes. To see this description, remove the restrictions to the two factors by tensoring with pullbacks. The remaining normalized line bundle comes from the Poincaré bundle via a homomorphism $E\to E^\vee$. Translation of the chosen origins does not affect this class modulo $\operatorname{Pic}^0$. An invariant cross homomorphism belongs to $\operatorname{End}_k E=\mathbf Z$, even if extra geometric endomorphisms exist. The diagonal entries are the degrees on the two coordinate curves. The sign of the Poincaré generator is chosen to give the indicated off-diagonal entries.

Such a matrix lifts to a Galois-invariant geometric line bundle class exactly when
$$
                    i\xi+u\eta=0,\qquad u\xi+j\eta=0.                     \tag{2}
$$
Indeed on the untwisted square all three generators have rational representatives. Changing origins by the torsor cocycle changes a representative by the translation homomorphism of the line bundle applied to that cocycle. In the principal polarizations this homomorphism is $M$, up to a common sign. Thus the obstruction in $H^1(k,E^2)$ is precisely (2). Any invariant class so obtained is an **actual** line bundle. Its remaining obstruction is in $\operatorname{Br}(k)$, maps to zero over every completion because $Y(k_v)$ is nonempty, and hence vanishes. The assumption of usual local solubility enters here for both factors.

The first condition of (2) permits an integer $i$ exactly for $m\mid u$. The second requires $j=ms$ and $u\equiv-sa\bmod d$. A multiple of $m$ in that residue class exists exactly for $\gcd(m,d)\mid sa$. The least positive $s$ is the quotient in (1). This proves the index formula, including the cases $m=1$ and $d=1$.

## Largest defect and its exact support

Fix any prime $p$, put $A=\Sha(E/k)[p^\infty]$, $A_j=A[p^j]$, $A_0=0$, and define
$$
     H=\sup_{\eta\in A}v_p(\operatorname{ord}\eta)\in
                           \mathbf Z_{\ge0}\cup\{\infty\}.
$$
For $\xi,\eta\in A$ let $D(\xi,\eta)$ denote the $p$-adic valuation of the index divided by the period in (1), that is, the valuation of their ratio. Then
$$
                \sup_{\xi,\eta\in A} D(\xi,\eta)=\lfloor H/2\rfloor        \tag{3}
$$
with the natural convention at infinity.

In fact write $d=p^b$, $m=p^c$ and $s=\min(b,v_p(a))$, allowing $a=0$. If $D>0$, then $s<\min(b,c)$,
$$
             D=\min(b,c)-s,\qquad
             v_p(\operatorname{ord}\eta)=c+b-s\ \ge 2D .
$$
For the reverse inequality choose an element of order $p^{2j}$ for each $2j\le H$ and use its $p^j$ multiple as the base class. Elements of all these orders exist by taking multiples.

More precisely, among base classes of exact order $p^b$ for $b\ge1$, those admitting **some** $\eta\in A$ with $D=b$ are exactly
$$
          \{\xi\in p^b A:\operatorname{ord}\xi=p^b\}.                      \tag{4}
$$
Indeed equality requires $c\ge b$ and $a$ a unit modulo $p$, giving the asserted divisibility. Conversely if $\xi=p^b\eta$, then $\eta$ has order $p^{2b}$ and realizes the maximum already at $m=p^b$. For such a base the number of targets with $m=p^b$ and $D=b$ is exactly $\varphi(p^b)|A_b|$. They are the inverse images of the generators of $\langle\xi\rangle$ under multiplication by $p^b$. Each fiber has $|A_b|$ elements, and the order $p^{2b}$ forces the indicated quotient order.

Consequently the number $N_b$ of distinct base torsor classes in (4) satisfies
$$
                      N_b=\frac{|A_{2b}|-|A_{2b-1}|}{|A_b|}.             \tag{5}
$$
If the usual divisible corank is $r>0$, this becomes
$$
                           N_b=(1-p^{-r})p^{rb}
$$
for all sufficiently large $b$, because the finite quotient cancels. If $r=0$, the numbers are eventually zero. Here we use only finiteness of the finite-level Selmer groups and the structure of a cofinitely generated primary group. In particular
$$
         r=\lim_{b\to\infty}\frac{\log_p(1+N_b)}b .
$$
The vanishing of even one $N_b$ implies finiteness at that prime. At a fixed curve with the even-corank conclusion, it suffices that $N_b<(1-p^{-2})p^{2b}$ at one level, since every nonzero divisible part would already supply that many base classes in (4).

Thus in this approach one can test the ordinary group using only indices of constant genus-one curves over fields of other genus-one curves. It remains to prove an upper bound on the actual number of maximally defective bases for infinitely many distinct $p$. Both curves already have genus one throughout, so bounding their genera gives no restriction on this count.

# A split regular ring prime and two single-prime theta characters for the class-number-one input

**已证明。** 对 $K=\mathbf Q(\sqrt{-7})$ 的完整 $137$ 属源，可以取在 $K$ 中分裂的正则环素 $\ell$。其两个水平邻点都保留。对固定曲线 $E_{137}$ 的无权整点，底层下降迹是 $-2$；在原 $E_1$ 上带 $136$ 标符号的模型里是 $+2$。研究素点在真实 $p^a$ 环类商中作生成元。两个单素射线 theta 字符给出同一个活动反圆角和同一个最大阶参考；在 $\ell$ 处，它们的层级指数均恰为一。本文给出普通首导判据与这些真实字符，不声称首导数非零。

## Prime prescription

Write $r=137$, $\chi=\chi_r$, $I=\mathbf Q(i)$ and $K=\mathbf Q(\sqrt{-7})$. Use the single-maximal-point construction with its actual two $32$ orientations and both ordered horizontal $r$ edges, or its [pointwise integral twist](R1082-the-complete-136-term-genus-sum-is-an-integral-point-on-the-fixed-twist-at-level-32-times-137-squared.md). Take a sufficiently large $p\equiv7\bmod8$ which splits in $K$ and has $\chi(p)=-1$. Let $m=p^a$ for a prescribed $a\ge1$. Factor $(p)=\mathfrak p\bar{\mathfrak p}$ and choose $\mathfrak p=(\beta)$, $\bar{\mathfrak p}=(\bar\beta)$. There exist primes $\ell$ and a choice of prime $\mathfrak l$ over each such $\ell$ such that
$$
 \ell\text{ splits in }K,\qquad
 \ell\text{ is inert in }I,\qquad
 \chi(\ell)=-1,\qquad
 \ell\equiv1+m\bmod pm.
$$
One can simultaneously choose the logarithmic Artin digit $d_{\mathfrak l}$ on the genuine single-prime ray $\mathfrak l$ with
$$
 d_{\mathfrak l}((\beta))=1,\qquad d_{\mathfrak l}((\bar\beta))=0
 \quad\text{in }\mathbf Z/m.
$$
All prime sets here are taken away from $2,7,r,p$.

In detail, over $D=K(I,\sqrt r,\mu_{pm})$ the classes of $\beta,\bar\beta$ freely generate two $\mathbf Z/m$ summands in the Kummer sense: a product with either exponent nonzero modulo $m$ is not an $m$th power. In $K$ this follows by the two distinct valuations at $p$. Inflation–restriction gives the required injection from $K^\times/K^{\times m}$, because $\mathrm{Gal}(D/K)$ is abelian and a central element acts on $\mu_m$ by a scalar different from $1$ modulo $p$; its existence follows from the fixed prime-to-$p$ quadratic fields and $p$ sufficiently large. Thus the deck group on adjoining the two $m$th roots is $(\mathbf Z/m)^2$. The prescribed Frobenius on $D$ fixes $K,\mu_m$, is nontrivial on each of $I,\mathbf Q(\sqrt r)$, and acts as $1+m$ on $\mu_{pm}$. Such an element exists by independence of the fixed quadratic squareclasses and the quadratic subfield of the $p$-cyclotomic field. Correct a lift by the two Kummer coordinates to obtain residue symbols primitive and trivial, respectively, for $\beta,\bar\beta$. The radical extension is normal over $\mathbf Q$ since conjugation interchanges the two generators. Chebotarev and a prime inducing the chosen element give the assertion, with the selected primitive value identified with $1$ and with a consistent arithmetic or inverse Artin convention.

Since $h_K=1$, this digit is explicitly the $p$-quotient of $(\mathcal O_K/\mathfrak l)^\times/\{\pm1\}$. The sign quotient causes no loss for odd $p$. Then
$$
 d=d_{\mathfrak l}-d_{\mathfrak l}^{\,c}
$$
is trivial on prime-to-$\ell$ rational elements and hence descends to the order-$\ell$ ring class group. There its $p$-factor is cyclic of order $m$ since the full split-circle order is $\ell-1$. We have $d(\mathfrak p)=1$. In particular the associated extension $L/K$ is unramified of local degree $m$ at each study place, with opposite generators at the conjugate places. This assertion uses the actual split circle, including the full prime-to-$p$ kernel when forming point traces.

## The horizontal correction and the first usual class

Let $E=E_{137}$. For the unweighted Heegner points of the fixed $E$ morphism at level $32r^2$ the split-prime norm prior to any derivation is
$$
     a_\ell(E)-\mathrm{Fr}_{\mathfrak l}
                   -\mathrm{Fr}_{\bar{\mathfrak l}} .
$$
Indeed the two omitted neighbors preserve the order and belong to these two ideal translates. The other $\ell-1$ neighbors are the full orbit, without any division. Here $a_\ell(E)=0$ since $\ell$ is inert in $I$. At the scalar base the norm is $-2$. In the $136$-term $E_1$ normalization each horizontal class acts on the genus at $r$ by $\chi(\ell)=-1$, giving $+2$ instead. These statements are related by the sign $\epsilon_{f\ell}/\epsilon_f=\chi(\ell)$ in the pointwise integral comparison. At ordinary auxiliary conductor $f$ the two Frobenius translations must be retained until the original auxiliary derivatives have been taken.

Take the conventional inert tester sets $S$ of the single-maximal-point theorem. The ordinary Kolyvagin derivatives commute with both translations, as the ring class factors are abelian. After taking Kummer modulo $m$ on the full conductor-$S$ field, each derived class which descends from $K$ is invariant under those translations. Equivalently one can apply the split norm and then restrict the base class to that field; restriction is injective by the same residual irreducibility and vanishing of invariants as in the original descent. Thus augmentation of the genuine $R=(\mathbf Z/m)[\mathrm{Gal}(L/K)]$ class at $S$ is $-2$ times its ordinary scalar class in the unweighted normalization. This reduction of the two translations is made on the descended class, not on individual points of conductor $S$.

At both places above $\ell$, $E$ has good reduction and Frobenius on $E[p]$ has trace $0$ and determinant $1\bmod p$, hence has no eigenvalue $1$. The dual $E[p]^*(1)$ has the same property; the local Euler characteristic away from $p$ gives $H^1=0$ as well. By the composition series, the same local vanishing holds for $E[m]$ tensored with each subquotient of the group-ring coefficients as used in the divided classes; the local inertia on the new labels is a $p$-group. At $2,r$ the earlier inertia tests are unchanged. At $p$ the unramified normal basis for the completed formal point lattice applies because $d(\mathfrak p)$ is primitive. Away from $2r\ell p$ and the conventional tester primes the unramified condition is preserved. Each conventional tester is inert in $K$, so its $K$-ideal is the principal rational ideal $(t)$ and is trivial in the *ring* factors, even though it need not be trivial in each one-sided ray below. The actual ring source and its finite–singular comparison use the ring factors only.

These are precisely the changed local and norm inputs in the ordinary first-derivative proof for the single-maximal-point source. Namely in the bad case the ordinary scalar classes with $|S|\le2$ vanish by the four positive testers. Their $R$ classes therefore have zero augmentation. Divide by the augmentation ideal on cohomology using global $H^0=0$ and then apply $(\sigma-1)c\mapsto\operatorname{aug}(c)\bmod m$. The usual condition at $p$ follows from the true normal basis, at $\ell$ from the just-proved vanishing, and at the inert testers from their unchanged finite–singular comparison. The two-tester reciprocity proof kills this divided empty class in the bad case, as on the cited inert regular ray. Its restriction is the first Kummer moment of the *complete* $\ell-1$ descending edges times all $136$ genus marks; equivalently it is the same moment of the unweighted fixed twist with the prescribed orientation sign. Thus a nonzero such class implies finiteness of the usual $p$-primary Sha of the original $E/\mathbf Q$. No horizontal neighbor was counted as a member of that moment.

## Exact one-sided character choice

Let $\nu$ be the original quartic ring class character of conductor $r$ with $\nu^2=\chi\circ N_K$ and $\nu^c=\nu^{-1}$. For any $z^m=1$, let $\rho=z^{d_{\mathfrak l}}$ be the single-prime ray character and $\eta=\rho/\rho^c$ the ring character. In the same weight and CM convention as the maximal-order-companion comparison let $\Lambda$ denote its unramified algebraic anticyclotomic character. Use
$$
    \chi_1=\nu\Lambda\rho,\qquad
    \chi_2=\nu(\rho^c)^{-1}.
$$
Then $\chi_1\chi_2=\gamma\Lambda\eta$ is the desired target character and $\chi_1\chi_2^c=\Lambda$ is the fixed reference. Their central characters have the required inverse rational restrictions. At weight one the dual of $\mathrm{AI}_K(\chi_2)$ is $\mathrm{AI}_K(\nu\rho)$ by conjugating the inducing character. For $z\ne1$ exactly one of the two split local characters defining each principal series is ramified, with conductor exponent one, and the other is unramified. The local conductor of each theta input is consequently $\ell$ and not $\ell^2$. At $z=1$ one selects the unramified root belonging to the same branch. In particular $\nu(\mathfrak l)^2=\chi(\ell)=-1$, so its two residual Satake roots $\nu(\mathfrak l),\nu(\bar{\mathfrak l})$ are distinct, and their ratio $-1$ is different from $\ell^{\pm1}\bmod p$. At the study prime, $\nu(\mathfrak p)=\varepsilon$ with $\varepsilon^2=-1$, and the roots for $\mathrm{AI}_K(\nu\rho)$ are $\varepsilon z$ and $\varepsilon^{-1}$. These are distinct modulo the maximal ideal for every $z$.

For the character $\nu^2$ at the two split primes the two factors $1-\nu^2(\mathfrak l)$, $1-\nu^2(\bar{\mathfrak l})$ are both $2$. This elementary fact concerns these tame character values. No $p$-adic interpolation, integral global theta projector, or nonzero original first moment follows just from these two factors.
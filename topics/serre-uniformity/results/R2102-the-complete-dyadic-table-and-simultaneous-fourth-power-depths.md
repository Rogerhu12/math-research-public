# R2102：原曲线的完整二处反向表与全异常深度的四次界

## 结论和原量词

令 \(E/\mathbf Q\) 非CM，\(J=j(E)=m/n\) 既约且 \(n>0\)。对于每个原异常素数 \(p>37\)，使用其实际非裂Cartan商域 \(K_p\)，并令 \(k\) 为同一曲线 \(E[2]\) 的符号域。下文给出 \(b=v_2J\) 的全部必要局部类型；它不假设 \(K_p=k\)、\(p\bmod4\)、整 \(J\) 或分子为立方。特别地，\(b=1,2,5,7,10,11\) 的原曲线没有任何 \(p>37\) 异常素数。

令 \(P=\prod p^{a_p}\) 为同一原曲线任意一组实际达到的非裂正规化子层的积。若 \(k\ne\mathbf Q,\mathbf Q(i)\)，记 \(D=|\operatorname{disc}k|\)。以下每一情形都给出同一个群元素在全部实际 \(K_p\) 上同时为负，因而
\[
                         P^2\ll_\epsilon D^{1/2+\epsilon}.                 \tag{2102.1}
\]

| 原输入 | 全部实际层的适用范围 |
|---|---|
| \(b=8\) | 全部 \(K_p\)，全部原分母 |
| \(b=12\) | 全部 \(K_p\)，全部原分母 |
| \(b=6,\ J=(4u)^3,\ u\equiv1\pmod8\) | 全部 \(K_p\)，全部原分母 |
| \(b=6,\ u\equiv5\pmod8,\ J<1728\) | 全部 \(K_p\)，全部原分母 |
| \(b=6,\ u\equiv5\pmod8,\ n\) 非平方 | 全部 \(K_p\)，含在3的奇次原极点 |
| \(b=6,\ u\equiv5\pmod8,\ J>1728,\ n\) 平方 | 同时取 \(K_{p,2}\) 的类为 \(5\) 或 \(-5[J-1728]_2\) 的所有层；仅局部类 \(-[J-1728]_2\) 未包括 |

这里的常数保留R2090的Siegel无效性。\(D\) 可任大，所以(2102.1)不是绝对异常素数界。退化的二挠符号域沿用R2065的原分支结论，不把它的绝对常数改写成37。表中的局部选择是必要条件，不是存在性声明。

另有一个无需立方分子的完整消费：若 \(c_4\) 为负有理平方，写
\[
                   J=\frac{1728U^2}{U^2+V^2},\qquad (U,V)=1.
\]
当 \(U,V\) 同为奇数时，\(v_2J=5\)，故全部 \(p>37\) 满射。R2101的立方分子条件在这个奇奇子支可以完全去掉；其余负平方子支仍按R2101及后续真实约束处理。

## 审核、来源与去重

冻结源为 [height完整原稿](../notes/2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md)，提交 `0857305f3ed8d39fff3eaa24ce9ff39aa92e4db2`，blob `2f7e12ca9b981431d32fb444e733e02e72d8a244`。root全文逐项核读，kummer独立复核前身的完整局部表；新增非平方分母及局部镜像类的同时符号构造由root另核。Freitas–Kraus原文的精确引用是 Proposition 8 及 Proposition 6 的表，不是 Proposition 7；root直接读 [作者稿](https://arxiv.org/pdf/1607.01218) 第33–34页对应段落。R1940、R2097与R2090的原Frobenius、真实惯性及同一负号组的输入已直接核定。

R20的单位行、R1940的 \(p\equiv1\pmod4\) 限制和R2097的正向二歧表不重复计为新结论。本条的新内容是完整反向分类、良好二次扭的两种迹对所有 \(p\) 的区别，以及所有实际商和最高层同时满足(2102.1)的指定分支。以下保留完整证明，全部字段与量词均属于原曲线。

## 完整证明

### Recovering the original Cartan field at two from the valuation of the rational invariant

Let $E/\mathbf Q$ be non-CM, let $J=j(E)$, and let $p>37$ be an exceptional prime. Write $\varepsilon_p$ for its actual nonsplit-Cartan quotient, $K$ for the corresponding imaginary quadratic field, and $k$ for the sign field of $E[2]$. The local square class of $k$ is $[J-1728]$. Write $b=v_2J$. The denominator theorem gives $b\ge0$. The words split, inert and ramified in the table refer to $2$ in $K$. Write $e$ for the actual order of linear inertia at two on $E[p]$. A quadratic twist can change the scalar part of inertia.

| Original invariant | Necessary dyadic outcome |
|---|---|
| $b=0$ | Split, and $(-7/p)=-1$. |
| $3\nmid b$ | Inert, $p\equiv2\bmod3$, $e=3$ or $6$, and $b=4,8$ or $b\ge13$. |
| $b=3,9$ | Ramified, $e=8$, $p\equiv3\bmod4$. The local field is given by (1) below. |
| $b=6$, $\sqrt[3]J=4u$, $u\equiv1\bmod8$ | Split, $e=4$, $p\equiv3\bmod4$. |
| $b=6$, $u\equiv3,7\bmod8$ | Ramified, $e=8$, $p\equiv3\bmod4$, with the field in (1). |
| $b=6$, $u\equiv5\bmod8$ | $e=4$. At $p\equiv3\bmod8$ it is inert, at $p\equiv5\bmod8$ ramified. At $p\equiv7\bmod8$ it can only be inert or ramified. There is no $p\equiv1\bmod8$ in this row. |
| $b=12$ | Good supersingular quadratic twist, $e=1$ or $2$, trace $\pm2$ on the good twist, split, and $p\equiv3\bmod4$. |
| $b\ge15$, $3\mid b$ | Good supersingular quadratic twist, $e=1$ or $2$, trace zero on the good twist, and unramified. If $(-2/p)=1$, the prime two is inert. |

These are constraints on actual curves. The two alternatives listed at $p\equiv7\bmod8$ in the nonabelian $e=4$ row are not existence claims. In the $e=8$ rows there is exactly one cube root $s=\sqrt[3]J$ in $\mathbf Q_2$ and
$$
             K_2=\mathbf Q_2\big(\sqrt{-3(s^2+12s+144)}\big).       \tag{1}
$$

#### Exhaustion of inertia

The $b=0$ assertion is [R20, §5](R20-exact-quotient-field-and-small-unit-tests.md). For $b>0$, potential good reduction has supersingular special fiber over $\overline{\mathbf F}_2$. Its finite automorphism group acts faithfully on odd Tate modules and on prime-to-two torsion of level $p>37$. Its quotient by the signs is $A_4$. Every subgroup of the original projective dihedral group is cyclic or dihedral, so the full projective $A_4$ cannot occur. Its remaining possible subgroups are $1,C_2,C_3,V_4$. The corresponding linear inertia orders are respectively $1$ or $2$, $4$, $3$ or $6$, and $8$. For the involutions this uses determinant one on inertia: a nonscalar lift of a projective involution in $\mathrm{SL}_2$ squares to $-I$. The lift of $V_4$ is quaternion. In particular its image cannot be contained in a cyclic Cartan, so it ramifies in $K$.

On $E[3]$ the action of projective inertia is the faithful copy of the same geometric subgroup of $A_4$. Indeed the prime-to-two automorphisms modulo signs inject on projective three-torsion: the pro-three congruence kernel in $\mathrm{GL}_2(\mathbf Z_3)$ is torsion-free. Equivalently multiply a scalar lift by its sign first. The action on the three pairings of the four projective three-torsion lines has kernel $V_4$. Its splitting field is $\mathbf Q_2(\zeta_3,\sqrt[3]J)$ by the local resolvent in [R1940, §3](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). Since all dyadic units are cubes and $\mathbf Q_2(\zeta_3)$ is unramified, $3\nmid b$ holds precisely when projective inertia is $C_3$.

In that case the $C_3$ is in the rotation group, implying $3\mid p+1$. Its tame generator is conjugated to its square by residue Frobenius. Thus that Frobenius is outside the Cartan and two is inert. Linear inertia is cyclic; if it has order six, its sign projection extends to the decomposition group and a quadratic twist removes it. To see the extension, use the Frobenius section of the finite-inertia quotient as in R1940 §2 and extend the invariant sign trivially on that section. A model of the twist obtains good reduction over a totally ramified cubic extension, by the same section construction. On its integral Weierstrass model $v_2(a_1)>0$, so $v_2(a_1)=1/3,2/3$ or $v_2(a_1)\ge1$. In the first two cases $a_1^4$ is the unique term of smallest valuation in
$$
c_4=a_1^4+8a_1^2a_2+16a_2^2-24a_1a_3-48a_4 .
$$
In the last case $v_2(c_4)\ge4$. Since the discriminant is a unit, these alternatives give $b=4,8$ or $b\ge12$; the current assumption excludes $12$.

If projective inertia is trivial, the same invariant-sign extension gives a good quadratic twist over $\mathbf Q_2$ itself. Section 2 below shows that it has $b\ge12$. Cyclic order four inertia has $v_2J=6$, $v_2(J-1728)=7$, and gives a nonabelian local $p$-division field exactly when $J/64\equiv5\bmod8$. These facts are recorded in the proof of Freitas–Kraus Proposition 8, with the minimal invariant triples in Proposition 6. [Author paper, pp. 33–34](https://arxiv.org/pdf/1607.01218#page=34). Quaternion inertia ramifies in $K$ and [R2097, §5 and its source note](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) gives (1) and restricts $b$ to $3,6,9$. For $b=6$ it requires $u\equiv3,7\bmod8$. For cyclic order four one instead has $v_2(u^3-27)=1$, so $u\equiv1\bmod4$. This exhausts the choices when $3\mid b$.

#### The two traces of the good twist

Take an integral good supersingular model at two, with $a_1=2A$ and $a_3$ odd. Then
$$
 \frac{c_4}{16}=(A^2+a_2)^2-3(Aa_3+a_4)\equiv a_2+a_4\bmod2 .
$$
At $x=0$ its special-fiber equation has two solutions when $a_6$ is even and none otherwise. At $x=1$ there are two solutions when $1+a_2+a_4+a_6$ is even and none otherwise. Including infinity gives trace $\pm2$ exactly when $a_2+a_4$ is odd, and trace zero otherwise. The former case has $b=12$, the latter $b\ge15$. At trace $\pm2$ the discriminant of Frobenius is $-4$ and its trace is nonzero modulo $p$. Thus it is a nonscalar element of the nonsplit Cartan, which forces $p\equiv3\bmod4$ and splitting in $K$. At trace zero the discriminant is $-8$. When $(-2/p)=1$ the two characteristic roots are distinct rational elements, forcing Frobenius outside the Cartan. Twisting multiplies Frobenius by a scalar sign and preserves the quotient character.

#### The cyclic order-four row

Choose a linear inertia generator $i$ of order four and a degree-one Frobenius lift $F$. If the local linear group is abelian, $F$ centralizes $i$. On the good special fiber over a totally ramified good-reduction extension retaining that $F$, the same is true of the Frobenius endomorphism $\pi$ and the geometric automorphism $i$. Indeed conjugation carries the finite inertia generator to another element of that same geometric inertia, faithfully detected on $E[p]$. The centralizer of $\mathbf Q(i)$ in the supersingular quaternion algebra is $\mathbf Q(i)$; integrality and norm two give $\pi=\pm1\pm i$. Thus $F$ has nonzero trace $\pm2$ and discriminant $-4$. It belongs to the nonsplit Cartan and forces $p\equiv3\bmod4$. Its full linear centralizer is that Cartan, so $i$ belongs there as well; $K$ splits at two. This is the case $u\equiv1\bmod8$.

If the local group is nonabelian, $F i F^{-1}=-i$. Both $F$ and $iF$ therefore have trace zero, determinant two, and square $-2I$. The projective image is Klein four; its three nonidentity classes $i,F,iF$ have respective eigenvalue-discriminant square classes $-1,-2,-2$. Its intersection with the rotation Cartan has order two since a cyclic group cannot contain $V_4$. The outside classes can include nonsplit involutions; a split involution cannot belong to the rotation Cartan. For $p\equiv1\bmod8$ all three are split, which is impossible. For $p\equiv3\bmod8$ only $i$ is nonsplit, so $K$ is inert. For $p\equiv5\bmod8$, $i$ is split, forcing ramification. For $p\equiv7\bmod8$ all are nonsplit; the nontrivial local quotient can be unramified inert or ramified. In the ramified cases R2097 further forces $K_2$ to have square class $-2$ or $-10$. This is the case $u\equiv5\bmod8$.

#### The two-division sign and all simultaneous depths

If $K=k$, two splits in $K$ exactly when $b=0$. For the converse to R20 consider the rows allowing splitting with $b>0$. At $b=6$ the split row has $v_2(J-1728)=7$, so $k$ is ramified. At every $b\ge12$, $(J-1728)/64\equiv5\bmod8$, giving the unramified quadratic local sign field. Thus neither case has $K=k$ split. When $K=k$ splits the entire two-division field splits at two as well. The curve has an ordinary good quadratic twist there. The connected order-two subgroup of the good model singles out a Galois-stable generic two-line; twisting does not change $E[2]$. The local group is even since $k$ splits, and the only even permutation fixing a nonzero two-torsion point is the identity.

There is also a quantitative consequence independent of any given $K$. Let $P$ be the product of arbitrary attained nonsplit-normalizer depths $p^{b_p}$ at distinct exceptional primes of the same $E$, and put $D=|\operatorname{disc}k|$ when $k$ is quadratic. In each of the following three branches, for $k\ne\mathbf Q,\mathbf Q(i)$, all the depths satisfy
$$
                    P^2\ll_\epsilon D^{1/2+\epsilon}.
$$

* If $b=8$ then $k$ splits at two since $(J-1728)/64=4(J/256)-27\equiv1\bmod8$. Every actual Cartan field is inert there. Over $T=k(i)$ the local completion is $\mathbf Q_2(i)$, with residue degree one. Choose its degree-one Frobenius: it fixes $T$ and has negative sign in every Cartan field at once.
* If $b=12$ then $k_2$ has class $5$, and every Cartan field splits. If $b=6$, $u\equiv1\bmod8$, then $k_2$ is ramified with odd valuation of its radicand, distinct from $\mathbf Q_2(i)$, and again every Cartan field splits. In both cases the decomposition group at two maps onto $\operatorname{Gal}(T/\mathbf Q)$, because the two local quadratic classes of $k$ and $\mathbf Q(i)$ are independent. Choose an element there whose restriction to $T$ equals complex conjugation. The product of this element with complex conjugation fixes $T$ and is negative in every Cartan field, since all Cartan fields are imaginary.

Apply [R2090 (2090.2)](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) with this single element. This uses the fourth-power simultaneous bound, without replacing it by the weaker group average for unrelated quotient characters. The constants are ineffective as in R2090. At $b=8$ the degree-one case $k=\mathbf Q$ already has the absolute bound of R2065. At $b=6$ in the indicated row or $b=12$ the local square class itself excludes either degenerate field.

R20 already treats $b=0$. R1940 establishes the $p\equiv1\bmod4$ trace restriction and the local root condition $s\equiv0,20\bmod32$, including its integer applications. R2097 supplies the forward table at ramified two. The reverse classification determines when that ramification is forced, distinguishes the two traces of the good supersingular twist for every $p$, and identifies the simultaneous sign in the three stated branches. Large discriminants in the last inequality remain unrestricted.

#### The nonabelian valuation-six row

Suppose $b=6$, $J=(4u)^3$ in $\mathbf Q_2$ and $u\equiv5\bmod8$. Let $n>0$ denote the reduced denominator of $J$. Then all original depths on this curve satisfy
$$
 P^2\ll_\epsilon D^{1/2+\epsilon}
 \quad\text{if }J<1728\text{ or }n\text{ is not a square}.
$$
For $J>1728$ with $n$ square the same estimate holds for the simultaneous product over all the depths whose Cartan field has local square class $5$ or $-5[J-1728]_2$. Only the local class $-[J-1728]_2$ is omitted from this last product. In particular this qualification distinguishes two ramified local classes even when $p\equiv7\bmod8$.

Here and below products of local square classes describe quadratic characters. Write $i=[-1]$, $h=[5]$, $t=[2]$ at two. They are independent. From $J-1728=64(u^3-27)$ and $(u^3-27)/2\equiv1\bmod4$, the two-division sign class $k_2$ is $t$ or $ht$. Consequently $k$ is quadratic and differs from $\mathbf Q(i)$. The Cartan field at two belongs to $\{h,it,iht\}$, by the preceding table and R2097. Choose a single element $\sigma_2$ of the dyadic decomposition group with character values $(i,h,t)=(-,+,-)$. The local multiquadratic extension gives precisely this simultaneous assignment. Both $i$ and $k$ take value $-$ on this element, and every Cartan field takes value $+$.

Write $c$ for complex conjugation. If $k$ is imaginary, so $J<1728$, then $c\sigma_2$ fixes $T=k(i)$ and is negative in every Cartan field. If $k$ is real and $n$ is not a square, pick a prime $q$ with $v_q(n)$ odd. It is odd since $v_2(J)=6$. At this pole $v_q(J-1728)=-v_q(n)$, so inertia maps onto $\operatorname{Gal}(k/\mathbf Q)$. The field $\mathbf Q(i)$ is unramified there. Every original Cartan sign is also unramified there: on a potentially multiplicative Tate model the scalar quadratic twist disappears projectively, and unipotent inertia has trivial image in the projective nonsplit normalizer (the residual characteristic of the representation does not equal this pole, by R2). This argument includes $q=3$. Choose one $\tau\in I_q$ negative in $k$. Then $c\sigma_2\tau$ fixes $k(i)$ and is negative in every Cartan field. Apply R2090 (2090.2) to the indicated single element in either case.

For the remaining sign assignment, choose $\tau_2$ in the dyadic decomposition group with $i(\tau_2)=k(\tau_2)=+$ and $h(\tau_2)=-$. These values are compatible because $i,h,k_2$ are independent. This element already fixes $T$. Every field with local class $h$ or $ihk_2$ is negative on it; the third class $ik_2$ is positive. R2090 (2090.2) applies to the whole selected product. This argument gives no decision between inert and ramified at a single arbitrary prime $p\equiv7\bmod8$ when all three of these local signs are allowed.


## 应用补充：正三次接触的同一个局部共轭号

原曲线在 \(q\ge5\) 的正三次接触 \(v_qJ>0,\ 3\nmid v_qJ\) 提供同一个几何 \(C_3\)；它在二挠号和每个实际Cartan商中的共轭号完全一致。以下用这一实际等式与原二处、奇极点、三处或复共轭相乘，扩充(2102.1)的一次全负消费者。没有为不同 \(K_p\) 分别选择互不相容的Frobenius，也没有把正接触的素数大小当成新的输入。

冻结源 [height完整增补](../notes/2026-12-07-simultaneous-cartan-signs-at-a-positive-cubic-contact.md)，提交 `50b2cf290adfa71c47fc84d733a3d33125b8bcb1`，blob `54141bbdb0661d210d5bc4219294663c36919764`。root全文核读；kummer独核共同几何 \(C_3\)，并另全文核最后两段三处消费者：每个真Frobenius提升的迹、同一个完全分歧好化截面，以及普通单位 \(J\) 的实际Hensel模型。它们分别保留“仅 \(p\equiv1\pmod3\)”和“全部 \(p>37\)”的不同量词。所有导出界保留 \(k\ne\mathbf Q,\mathbf Q(i)\)、Siegel常数无效及任大 \(D_k\) 的范围，尚无绝对上界。

### Simultaneous Cartan signs at positive cubic contacts

Let $E/\mathbf Q$ be non-CM, $J=j(E)=m/n$ in lowest terms with $n>0$, and $k$ the sign field of its two-torsion. Write $i$ for the character of $\mathbf Q(\sqrt{-1})$ and $\delta$ for the character of $k=\mathbf Q(\sqrt{J-1728})$. For any finite collection of distinct exceptional primes $p>37$ on this curve write $\varepsilon_p$ for its original Cartan character and put $P=\prod_p p^{b_p}$, where each indicated nonsplit-normalizer depth is attained. Suppose $k\ne\mathbf Q,\mathbf Q(i)$ and put $D=|\operatorname{disc}k|$. In each instance below, an element of $G_{k(i)}$ is exhibited on which every indicated $\varepsilon_p$ is negative. Hence the simultaneous bound of [R2090 (2090.2)](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) gives
$$
                     P^2\ll_\epsilon D^{1/2+\epsilon}.                  \tag{1}
$$
The implied constant is ineffective. Every factor of the product belongs to the same curve.

#### One local conjugation action

Call $q\ge5$ a positive cubic contact when $v_qJ>0$ and $3\nmid v_qJ$. For $p\ne q$, the curve has potentially good reduction there and $v_q\Delta=3v_qc_4-v_qJ$ is nonzero modulo three. The discriminant of a good model after extension has valuation zero and scales by a twelfth power. Consequently the inertia image on a prime-to-$q$ Tate module contains a three-subgroup. The good special fiber has $j=0$ and its automorphism group in characteristic $q\ge5$ is cyclic of order six. In particular the subgroup of order three is unique.

On the two-torsion that subgroup acts as a three-cycle. Its action is faithful since the reduction kernel on $T_2$ is pro-two. On $E[p]$ its action is faithful even projectively, since its determinant is one and the order-three geometric automorphism is nonscalar. In the original projective dihedral group its image lies in the rotation group. The action of $D_q$ by conjugation on this single group of order three is read on $E[2]$ as $\delta$ and on $E[p]$ as $\varepsilon_p$. Specialization after good reduction is equivariant for the inertia and Frobenius actions on prime-to-$q$ torsion, so these are equal characters on $D_q$. The local class of $J-1728$ is $[-3]$, as $J-1728$ reduces to $-3\cdot24^2$ and $q\ge5$. Both characters are therefore unramified and take $(-3/q)$ on a degree-one Frobenius.

If the contact is $q=p$, supersingularity at $j=0$ and inertness of the original $p$ in its Cartan field give $p\equiv2\bmod3$ and $\varepsilon_p(\mathrm{Fr}_p)=-1$. The same value for $\delta$ follows from its unit square class at $p$. These are the original residual-prime inputs of R5 and R294. In particular (2) below includes an exceptional residual prime that is itself a contact.

If instead $q=3$ and the actual geometric inertia has a wild subgroup of order three after projection by its scalar signs, that normal $C_3$ furnishes the same equality on all of $D_3$. Indeed the projective good-fiber automorphism group in characteristic three at $j=0$ is $S_3$, with unique $C_3$; the actions on prime-to-three two-torsion and projective $p$-torsion are faithful on this subgroup for the same reasons. Thus $\delta=\varepsilon_p$ on $D_3$ for each original $p$. The character $i$ takes $-1$ on any lift of residue degree one. This works whether or not $k$ ramifies at three.

#### Combining residues on the original curve

In the triple $(i,\delta,\varepsilon)$ the last entry denotes a common value for **all** indicated Cartan fields, including when the fields differ. A positive contact of residue $q\bmod12$ contributes the following row at a degree-one Frobenius.
$$
\begin{array}{c|rrrr}
 q\bmod12&1&5&7&11\\ \hline
 i&+&+&-&-\\
 \delta&+&-&+&-\\
 \varepsilon&+&-&+&-
\end{array}                                                            \tag{2}
$$
The wild three case contributes a row $(-,a,a)$ for $a=\pm1$. Each local element can be chosen in $G_{\mathbf Q}$ using a place of the same algebraic closure. The three types of sign are characters on $G_{\mathbf Q}$, so their values multiply on the product of such elements.

* If $J>1728$, (1) holds in the presence of a contact $q\equiv7\bmod12$, or of two contacts in the classes $5$ and $11$. In either case (2) supplies $(-,+,+)$. Multiplying by complex conjugation $(-,+,-)$ gives $(+,+,-)$.
* If an odd prime $\ell$ has $v_\ell n$ odd, (1) holds in the presence of a contact $q\equiv5\bmod12$, or of two contacts in the classes $7$ and $11$. These supply $(+,-,-)$. At the pole $\ell$, $\delta$ is ramified since $v_\ell(J-1728)=-v_\ell n$. Every $\varepsilon_p$ is unramified: the Tate scalar disappears projectively and the projective nonsplit normalizer has order prime to $p$. A pole at the residual prime is excluded by R2. As $i$ is unramified, we can take an element of $I_\ell$ with values $(+,-,+)$ and multiply. This case allows real or imaginary $k$.
* For the nonabelian dyadic row $J=(4u)^3$ locally at two, $u\equiv5\bmod8$, (1) holds for $J>1728$ and arbitrary denominator whenever there is a contact $q\equiv7,11\bmod12$ or there is wild cubic inertia at three. The [dyadic classification](../notes/2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md) gives a single $\sigma_2$ with values $(-,-,+)$: in the basis $[-1],[5],[2]$ choose $(-,+,-)$, using $\delta_2\in\{[2],[10]\}$ and $\varepsilon_{p,2}\in\{[5],[-2],[-10]\}$. The contact or the degree-one lift at three supplies $(-,a,a)$. Multiply by complex conjugation for $a=+$ and by $\sigma_2$ for $a=-$. This pays the full product, including the local class $-[J-1728]_2$ left out by the dyadic sign alone. The branches $J<1728$ or nonsquare denominator were already obtained in the dyadic note.

A contact $q\equiv7,11\bmod12$, or wild cubic inertia at three, also excludes $\varepsilon_p=i\delta$ as a global identity for every original prime. Indeed at a degree-one lift both characters $\delta,\varepsilon_p$ agree and $i$ is negative. This distinction concerns the global quadratic fields even when their local classes have a prescribed equality at two.

#### At three for primes congruent to one modulo three

Here take the product only over the indicated exceptional $p\equiv1\bmod3$. Suppose first that $v_3J>0$. On the good supersingular special fiber in characteristic three, every degree-one Frobenius lift on the original $p$-torsion has integral trace $a\in\{0,3,-3\}$ and determinant three. For each lift one may take the good reduction over a totally ramified extension with residue field $\mathbf F_3$ by the Frobenius-section argument of R1318, §2. Its supersingular trace is divisible by three, and the Hasse bound gives the three listed values. The two possible discriminants $-12,-3$ are nonzero squares modulo $p\equiv1\bmod3$. Therefore no such lift can be in the original nonsplit Cartan. All lifts take the value $-$, so $\varepsilon_{p,3}$ is unramified and inert.

If $k_3$ is ramified, take $\tau_3$ of inertia of values $(+,-,+)$. In the above dyadic row with $J>1728$, $c\sigma_2\tau_3$ fixes $k(i)$ and is negative in all the indicated fields. If $k_3$ is unramified inert, a residue Frobenius at three has values $(-,-,-)$, so its product with $\sigma_2$ suffices. Thus in this dyadic row with $J>1728$ and $v_3J>0$, (1) holds for all the $1\bmod3$ depths whenever $k_3$ is nonsplit. In particular $v_3J>3$ implies $v_3(J-1728)=3$ and automatically gives ramification in $k$. Under a global identity $\varepsilon_p=i\delta$ the preceding result forces $k_3$ split; the original cube-numerator condition of R15 at $p\equiv1\bmod3$ then forces $v_3J=3$.


For $v_3J=0$ the curve has a good ordinary quadratic twist at three. In fact a Weierstrass model with $a_1=1,\ a_2=a_3=a_4=0$ has $c_4=1$ and $\Delta=-a_6-432a_6^2$; Hensel's lemma supplies $a_6\in\mathbf Z_3^\times$ with $\Delta=1/J$. As $J\notin\{0,1728\}$, the original curve has the same projective torsion representation. The reduction is ordinary since its $j$ is nonzero in characteristic three. Its nonzero trace, bounded by $2\sqrt3$, stays nonzero modulo **every** $p>37$. All original Cartan characters are unramified and split at three. The local sign of $k$ on Frobenius is $(J\bmod3\mid3)$, the quadratic character of the unit $J\bmod3$. Whenever this is $\operatorname{sgn}(J-1728)$, the product of complex conjugation with Frobenius at three has signs $(+,+,-)$, proving (1) for the whole original product with arbitrary dyadic behavior and denominator. This last argument uses the ordinary Frobenius test and the simultaneous-product criterion.

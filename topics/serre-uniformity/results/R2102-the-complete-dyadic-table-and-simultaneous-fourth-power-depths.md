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

冻结源为 [height完整原稿](../notes/2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md)，提交 \`0857305f3ed8d39fff3eaa24ce9ff39aa92e4db2\`，blob \`2f7e12ca9b981431d32fb444e733e02e72d8a244\`。root全文逐项核读，kummer独立复核前身的完整局部表；新增非平方分母及局部镜像类的同时符号构造由root另核。Freitas–Kraus原文的精确引用是 Proposition 8 及 Proposition 6 的表，不是 Proposition 7；root直接读 [作者稿](https://arxiv.org/pdf/1607.01218) 第33–34页对应段落。R1940、R2097与R2090的原Frobenius、真实惯性及同一负号组的输入已直接核定。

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

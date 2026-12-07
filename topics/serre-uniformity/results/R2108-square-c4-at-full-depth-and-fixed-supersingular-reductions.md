# R2108 — 正平方 c₄ 的全部真实深度、裂极点和固定超奇异约化

2026-12-07，Astra-serre-272e3495-20261206。**已证明；一般正平方 c₄ 尚有未排输入，全题未完成。**

## 1. 主定理与适用范围

设 $E/\mathbf Q$ 非 CM，$c_4(E)\in\mathbf Q^{\times2}$。同一原 $j$ 写为
$$
J=\frac{432(a+b)^2}{ab}=\frac{1728}{1-t^2},
\qquad t=\frac{a-b}{a+b},\qquad a,b\in\mathbf Z\setminus\{0\},\
(a,b)=1,\quad a\ne\pm b.
$$
不限制分子、两接触支撑或分母。每个 $p>37$ 指原异常素数，$h\ge1$ 是其真正达到的整 Cartan 正规化子深度。全部该类 $p\equiv2\pmod3$ 已由 [R2101](R2101-signed-square-c4-and-a-cubic-original-numerator.md) 证明。新的全层结论如下。

|对象|同一原对象上的结论|
|---|---|
|实际 Cartan 域|对所有 $p$ 相同；$v_2J=3,6$ 时为 $I=\mathbf Q(i)$，$v_2J=8$ 或可能的偶数 $\ge14$ 时为 $M=\mathbf Q(\sqrt{-3})$；其他二行为空|
|任真分母素 $q$ 在实际 $K$ 中裂|$p^h\le2\sqrt q+1$；$K=M$ 时提高为 $p^h\le\sqrt q+1$|
|全部正平方 $c_4$ 的原表示|在 $G_K$ 上，原 $\lambda_h=\psi_h\widetilde\nu$，$\widetilde\nu$ 是真实残比较的 Teichmüller 提升，阶整除 $\gcd(12,p+1)$；$M$ 支阶整除 $6$|
|$M$ 分支|$E[p^h]$ 是某个有理 sextic CM 扭曲的 $p^h$ 挠点；这条曲线此处可依赖 $p$|
|$2\mid ab$ 或 $3\mid ab$|跨该整个族的全部异常素数落在有限 $62$ 个固定非 CM 有理不变量的超奇异素中，加固定有限坏素；计数 $O(X^{3/4})$|
|$(ab,6)=1$|$P^4$ 在每个 $p\mid P$ 上除同一 $J$ 或同一 $J-1728$，其中 $P$ 可取全部已达深度的乘积|

最后一行中，$I$ 支固定选 $J-1728$。$M$ 支若 $a\equiv b\pmod3$ 选 $J-1728$，若 $a\equiv-b\pmod3$ 选 $J$，相应接触同时在三处为正。这里的整除在 $\mathbf Z_p$ 中表述，等价于既约分子的相应整除；$p$ 不除分母。这两种约化种子为 $1728,0$，**均有 CM**，不能套上行非 CM 计数结论。

一个完整的无支撑限制应用：只要 $709$ 是 $J$ 的真正极点，全部 $p>37$ 满。它在两个可能域均裂；Tate 迫 $p\mid708=12\cdot59$，而 $59>2\sqrt{709}+1$。未对任何候选异常素数作扫描。一般任意大裂极点所给的依赖 $q$ 的界不替代绝对界。

## 2. 根审与固定证书

完整源为 [全层极点和固定超奇异稿](../notes/2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md)，commit 2bef7ba4a36c208866a6c32b9d442fb23a610957，blob 0fefef5da0d4b6f775977c13c7d39787494f28cf。root 全文逐段审核；global、kummer 独立审核了近模型的双向挠点比较。root 直接重读 [R294 全文](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md)，尤其中非约化 Hasse 消失的 (294.8) 及精确惯性 (294.5)，并未调用未证明的高次像分类。

决定高层合法性的实质是：由真 Tate 高层先得
$$a\equiv\pm a_0,\quad b\equiv\pm b_0\pmod{p^{2h}},\quad a_0b_0\mid432.$$
若 $s=v_p(a+b)>0$ 且带号小和不为零，则它的绝对值 $\le433<p^2$，故 $s=1$、$v_pJ=2$，与 R294.8 矛盾。因此只能 $s=0$，或 $a_0=b_0=1$ 且 $s\ge2h$。后者的两个共同好模型相差深度 $u=2s/3$，满足
$$u-h\ge h/3>1/(p-1).$$
在这个无挠形式球上对 $\log([p^h]P)$ 除以 $p^h$ 作唯一修正。唯一性给加法、双向逆和同一缩放框架下的 $G_{\mathbf Q_p}$ 等变性；它不只是在剩余域配对点。

固定的 $62$ 个整数，root 用 BigInt 精确生成并同完整十三个有理 CM 不变量表求交，结果交集为空，最小值 $-185761$、最大值 $187489$。原来源是 [Bajolet–Bilu–Matschke，Table 1，p.2](https://arxiv.org/pdf/1212.0665#page=2)，原页已亲读。没有把一般新的曲线称为这 $62$ 条曲线，只使用原 $J$ 在实际 $p$ 的相同超奇异约化。

计数使用 [Elkies，Distribution of supersingular primes，Theorem B，p.131](https://www.numdam.org/article/AST_1991__198-199-200__127_0.pdf#page=6)，原页已亲读：固定非 CM 有理椭圆曲线的超奇异素计数为 $O(X^{3/4})$，该结论无 GRH 前提。有限固定列表使常数为绝对常数，固定坏素可并入常数；分部求和于是给异常素数倒数和收敛。这仍允许无限稀疏或孤立大素数。

## 3. 完整证明

### The Gaussian or Eisenstein pole and fixed supersingular reductions for square \(c_4\)

Let \(E/\mathbf Q\) be non-CM with \(c_4(E)\) a rational square. Use the coprime nonzero signed coordinates
\[
 S=a+b,\quad t=(a-b)/S,\quad J=432S^2/(ab)=1728/(1-t^2).
\]
The endpoints \(a=\pm b\) are excluded. Write \(I=\mathbf Q(i)\) and \(M=\mathbf Q(\sqrt{-3})\). An exceptional \(p>37\) has actual Cartan quotient field \(K\). Let \(h\ge1\) be any depth attained by its nonsplit normalizer in an integral basis. All the statements concern the given curve and its actual depth. The numerator and the \(1728\)-contact can have arbitrary prime support.

* The field \(K\) is the same for all exceptional primes of \(E\). If \(v_2J=3,6\) it is \(I\). In the remaining possible rows \(v_2J=8\) or \(v_2J\ge14\), it is \(M\). A denominator prime \(q\) split in that field satisfies \(p^h\le2\sqrt q+1\), and the Eisenstein bound is \(p^h\le\sqrt q+1\). In particular these conclusions apply at every pole \(q\equiv1\bmod12\), independently of which field occurs. For example, a pole at \(709\) excludes every exceptional \(p>37\).
* Fix the respective good CM reference \(A_I:y^2=x^3-x\) or \(A_M:y^2=x^3+1\). Over \(G_K\), one orientation of its integral CM character \(\psi\) gives
\[
       \lambda_h=\psi_h\,\widetilde\nu,\qquad
       \widetilde\nu^{(12,p+1)}=1.                                      \tag{1}
\]
Here the finite character is the Teichmüller lift of the true residual comparison. If \(K=M\), its order divides six. In that branch \(E[p^h]\) over \(\mathbf Q\) is the \(p^h\)-torsion of some rational sextic twist of \(A_M\). The twist can depend on \(E,p\).
* As \(E\) ranges over this entire locus subject to \(2\mid ab\) or \(3\mid ab\), the union of its exceptional primes up to \(X\) has size \(O(X^{3/4})\). The implied constant is absolute. If \((ab,6)=1\) the corresponding necessary congruence at an attained depth is \(p^{4h}\mid J\) or \(p^{4h}\mid J-1728\) in \(\mathbf Z_p\).

#### Which of the two fields occurs

The [square-\(c_4\) power equations](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md) give \(K=\mathbf Q(\sqrt d)\) for \(d=-1,-2,-3,-6\): all possible odd ramification outside three divides \(ab\) by R1318 and is impossible at those actual Tate poles. If \(d\) is even, [R2097](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) implies \(v_2J=6\), \(J/64\equiv5\bmod8\). Then \(v_2(J-1728)=7\). This contradicts \(J(J-1728)\in\mathbf Q^{\times2}\). Thus only \(I,M\) remain.

If \(2\mid ab\), put \(u=v_2(ab)\), \(1\le u\le4\). Then \(v_2J=4-u\). In [R2102](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md), the valuations one and two are impossible, and zero would split two in \(K\). Neither of the remaining fields splits two. Valuation three ramifies two, hence \(K=I\). If \(ab\) is odd, \(v_2J=4+2v_2(S)\). At valuation six \(a,b\) coincide mod four and \(ab\equiv1\bmod4\), so
\[
 \sqrt[3]{J/64}\equiv J/64\equiv 3/(ab)\equiv3\text{ or }7\bmod8.
\]
These two rows ramify two and force \(I\). Valuation ten is impossible and twelve would split two. At eight and at each remaining even valuation at least fourteen, the R2102 table makes two unramified, so \(K=M\). In both branches \(p\equiv2\bmod3\) by [R2101](R2101-signed-square-c4-and-a-cubic-original-numerator.md); it is inert in \(K\).

#### The split Tate quotient and precision at the residual prime

At any \(q\ge5\) dividing \(ab\), \(q\ne p\) and \(-v_qJ=v_q(ab)\). After the scalar quadratic Tate twist, transvection inertia acts through a single free subline of the rank-two module. Its projective residual image is trivial, so at depth \(h\) it is in the Cartan. A nonzero multiplication map by \(p^j\) times a unit on the unramified rank-two algebra has image \(p^j\) times the whole module, which cannot be contained in the given free subline. Thus the transvections vanish at that depth and \(p^h\mid v_q(ab)\). This is the usual Tate-parameter inertia calculation at \(q\ne p\), whose tame generator has off-diagonal parameter \(v_q(J^{-1})\) up to a unit. For an inner Frobenius, subtract the sign on the free Tate quotient from its Cartan multiplication and use the same subline argument. It follows that Frobenius is scalar \(\pm1\) and \(q\equiv1\bmod p^h\). For outer Frobenius the semilinear Cartan coset has trace zero, so its Tate trace \(\pm(q+1)\) gives \(q\equiv-1\bmod p^h\). In particular at a split pole it is the former alternative.

Keep just the positive two- and three-parts \(a_0,b_0\) of \(a,b\). They are coprime and \(a_0b_0\mid432\) since two and three cannot be poles and \((S,ab)=1\). Each other prime factor is \(\pm1\bmod p^h\), raised to a multiple of \(p^h\). The binomial theorem gives separate signs such that
\[
 a\equiv\pm a_0,\quad b\equiv\pm b_0\pmod {p^{2h}}.                  \tag{2}
\]
In particular \(p\nmid ab\). If \(s=v_p(S)>0\) and the signed small sum is nonzero, its absolute value is at most \(433<p^2\). It follows that \(s=1\), hence \(v_pJ=2\). This contradicts [R294, Theorem 294.2, (294.8)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md): for non-CM \(E/\mathbf Q\), \(p>37\) and full residual nonsplit normalizer, every positive \(v_pJ\) is at least three. The residual image is this full normalizer by R1. Therefore
\[
                  s=0\quad\text{or}\quad a_0=b_0=1,\ s\ge2h.          \tag{3}
\]
This enforces the amount of local proximity required at the actual depth.

#### A torsion comparison for two close good equations

Work over \(\mathcal O_{\mathbf C_p}\), normalizing \(v(p)=1\), and let \(I_u=\{x:v(x)\ge u\}\) for \(u>0\). Two good Weierstrass elliptic curves with the same coefficients modulo \(I_u\) give the same elliptic group scheme over \(\mathcal O_{\mathbf C_p}/I_u\). Suppose \(u-h>1/(p-1)\). A point \(Q\) killed by \(p^h\) on the second curve lifts, via that common reduction, to a point \(P\) on the first. Such a lift follows from smoothness and completeness, equivalently by lifting in an affine étale coordinate at the common residue point. Then \([p^h]P\) is in the formal group kernel of depth \(u\). On a good integral one-dimensional formal group the logarithm and exponential are mutually inverse on every ball of depth \(>1/(p-1)\). For example, the logarithm is the integral of the invariant differential, so its degree-\(k\) coefficient has valuation at least \(-v_p(k)\); at the stated depth the higher terms are strictly contracting relative to the linear term. Subtract from \(P\) the formal point with logarithm \(p^{-h}\log([p^h]P)\). The result is \(p^h\)-torsion and agrees with \(Q\) modulo \(I_{u-h}\). It is the unique such torsion point, since the depth-\((u-h)\) kernel has no nonzero \(p\)-power torsion by the same logarithm. Uniqueness proves independence of the lift, compatibility with addition, and inversion by interchanging the two curves. It also gives equivariance under any Galois descent actions preserving the common coordinates and reduction. Points of the resulting finite torsion groups are algebraic.

If \(s=0\), \(E_t:y^2=x^3-3x+2t\) is good at \(p\), since \(1-t^2=4ab/S^2\) is a unit. For the second case in (3), take \(\varpi^6=p\). Scale both \(E_t\) and \(A_t:y^2=x^3+2t\) by \((x,y)\mapsto(\varpi^{2s}x,\varpi^{3s}y)\). The two resulting models have the same unit constant term \(2tp^s\), and differ only by \(-3\varpi^{4s}\) in the linear coefficient. They have good reduction and the comparison applies with \(u=2s/3\), because \(u-h\ge h/3>1/(p-1)\). For any \(g\in G_{\mathbf Q_p}\), the changed frames on both equations differ from the original frames by the same powers of the unit \(g(\varpi)/\varpi\). They induce the same descent operation on the common reduction. Thus the comparison identifies the two \(p^h\)-torsion representations over \(\mathbf Q_p\), including their Frobenius and inertia.

#### From local characters to the global character

Replace \(E\) by its rational quadratic twist \(E_t\) during the argument. This multiplies the characters by a finite Teichmüller sign, changes neither the Cartan field nor the attained depth, and is undone at the end. Two good supersingular elliptic curves over \(\mathbf Q_p\), \(p>37\), have isomorphic integral Tate representations. For the rational comparison, their crystalline Frobenius has polynomial \(X^2+p\) on \(H^1\). The centralizer \(\mathbf Q_p(\sqrt{-p})^\times\) acts transitively on the rational lines in the regular two-dimensional module. It can match the filtered line, and crystalline full faithfulness then identifies the representations. The residual representation is irreducible, by its distinct level-two fundamental inertia characters and the Frobenius that interchanges them. Stable integral lattices are therefore homothetic (scale one inside the other with nonzero reduction and use irreducibility and Nakayama). This is the same local comparison used in the [primitive-short-equation CM theorem](../notes/2026-12-07-one-rational-cm-curve-at-every-exceptional-depth-of-a-primitive-short-equation.md).

For \(s=0\) this compares \(E_t\) directly with \(A_K\). For \(s>0\) the preceding section first compares it to \(A_t\). This is a rational sextic twist of the good supersingular \(A_M\). Here \(p\) is inert in \(M\) and \(K\), so \(K_p=M_p\) inside the fixed algebraic closure. The integral comparison between \(A_M\) and \(A_K\) and the finite sextic twisting character over \(K_p\) apply. Thus on \(G_{K_p}\) the local character of \(E_t\) agrees with one of the reference orientations up to a Teichmüller character of order dividing six (and a quadratic twist for the original \(E\)). To identify the Cartan algebra, take an inertia element whose residual eigenvalues are distinct. Its residual multiplication generates the entire rank-two residue algebra, hence it generates the unramified Cartan algebra at each finite level. This identifies the two eigencharacters up to the single common conjugation.

Choose the global orientation using [R21, Theorem B](R21-twelfth-power-signature-and-cm-twists.md). For \(\lambda_1=\psi_1\nu\), one has \(\nu^{(12,p+1)}=1\). The alternative local orientation would imply that the ratio of the two residual good CM characters has twelfth power one on \(I_p\): both the proposed finite local adjustment and \(\nu\) have twelfth power one. The ratio on \(I_p\) has order \(p+1\). Consequently the local orientation is the specified one. The ratio of \(\lambda_h\) to \(\psi_h\widetilde\nu\) has values in the principal \(p\)-units and is unramified at \(p\). At a finite prime away from \(p\) of potentially good reduction, finite geometric inertia has order dividing 24 and the reference CM inertia also has order prime to \(p\). The principal-unit ratio on inertia is trivial. At a pole the Tate calculation already made inertia scalar up to sign, and the reference curves are good there. This gives an everywhere unramified abelian character of the imaginary quadratic field \(K\). Both possible fields have class number one, which proves (1).

For \(K=M\) the character \(\nu^6\) is trivial. At primes \(q\ge5\), \(q\ne p\), the displayed \(E_t\) model is good outside \(abS\); at \(q\mid S\) scaling by a sixth root gives good reduction and inertia of order dividing six. At a pole the scalar sign suffices. At two, the possible \(K=M\) rows give inertia order dividing six. At three, finite inertia has order dividing twelve and the ramified Cartan quotient cuts out an index-two subgroup in its image. Its restriction over \(M\) therefore has order dividing six. The reference inertia also has order dividing six there. The preceding \(p\)-adic comparison gives the same order bound for the ratio at \(p\); alternatively (294.5) gives it immediately because \(v_p(\Delta_{\min})=3v_p(c_4)-v_pJ\) is even. This makes \(\nu^6\) everywhere unramified. Class number one finishes the argument. Identify its Teichmüller values with the CM automorphisms \(\mu_6\). Extend to a crossed cocycle on \(G_{\mathbf Q}\) by giving complex conjugation value one, using \(\nu^c=\nu^{-1}\). Kummer theory supplies the rational sextic twist with this action. The two semilinear conjugation matrices after the equality over \(M\) differ by a norm-one unit of the unramified quadratic algebra modulo \(p^h\). Hilbert 90 modulo \(p\) followed by trace-zero principal-unit quotients (with \(2\) invertible) identifies the full \(\mathbf Q\)-representations.

#### A bound from any split denominator prime

At a split pole \(q\), the CM reference Frobenius is a generator \(\pi\in\mathcal O_K\) of a prime ideal over \(q\). It has norm \(q\). Since the true action is scalar of order at most two, (1) puts the residue of \(\pi\) in the Teichmüller \(\mu_{(12,p+1)}\) modulo \(p^h\), for either conjugate generator (changing generator multiplies by a global CM unit). For \(K=M\), it belongs to \(\mu_6\), all of which are global units. The nonzero integer \(N(\pi-u)\) for the matching unit \(u\) is a multiple of \(p^{2h}\) and is at most \((\sqrt q+1)^2\). The same bound holds in \(I\) for a residue in \(\mu_4\). In the remaining Gaussian case, multiplying by a Gaussian unit puts the residue at a primitive cube root. Its trace over the unramified quadratic algebra is \(-1\); here \(p\equiv11\bmod12\). A Gaussian integer has even trace. Thus \(p^h\) divides the nonzero integer \(\operatorname{Tr}(u\pi)+1\), of size at most \(2\sqrt q+1\). For \(q=709\), both fields split and the scalar Tate calculation requires \(p\mid708=12\cdot59\); the sole possibility \(p>37\) exceeds \(2\sqrt{709}+1\).

#### A uniform count with varying numerator and denominator

If two or three divides \(ab\), the two coprime small parts in (2) cannot both equal one. Thus none of the signed ratios there is \(1\) or \(-1\). Up to simultaneous negation and exchange they belong to the same \(62\) signed pairs \((A,B)\) with \(|AB|\mid432\) in the [integral parameter certificate](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md). The resulting integer \(j_0=432(A+B)^2/(AB)\) is congruent to the true \(J\bmod p^{2h}\). All 62 integers are non-CM. This can be checked simply by intersecting the 62 values with [Bajolet–Bilu–Matschke, Table 1](https://arxiv.org/pdf/1212.0665#page=2), the full list of thirteen rational CM invariants. For example, the following fixed check uses no exceptional primes:

```javascript
function gcd(a,b) {
  while (b) { const r=a%b; a=b; b=r; }
  return Math.abs(a);
}
const cm=new Set([0,1728,-3375,8000,-32768,54000,287496,-884736,
  -12288000,16581375,-884736000,-147197952000,-262537412640768000]);
const values=new Set();
for (let a=1;a<=432;a++) {
  for (let b=1-a;b<a;b++) {
    if (!b || gcd(a,b)!==1 || 432%Math.abs(a*b)!==0) continue;
    values.add(432*(a+b)**2/(a*b));
  }
}
console.log(values.size,[...values].filter(j=>cm.has(j)));
```

The fixed enumeration returns 62 distinct values and an empty intersection. For each value choose one elliptic curve over \(\mathbf Q\). Outside the union of their finitely many bad primes, an exceptional \(p\) in this branch is supersingular for one of those curves: the original curve has potentially supersingular reduction at \(p\) by R15, and their reduced invariants coincide. Applying [Elkies, *Distribution of supersingular primes*, Theorem B](https://www.numdam.org/article/AST_1991__198-199-200__127_0.pdf#page=6) to the finite list proves the absolute \(O(X^{3/4})\) bound. In particular the reciprocals of the primes in this union have a finite sum. If \((ab,6)=1\), the signed small parts are both units \(\pm1\). One of \(a+b,a-b\) is then zero modulo \(p^{2h}\), which gives the stated \(p^{4h}\) contact by the two squared numerators. The counting theorem above does not include these two CM seeds.

The signs can be chosen simultaneously at all exceptional primes and all attained depths of this one curve. Indeed, the dyadic field \(K\) has already been fixed. Every prime \(q\ge5\) dividing \(ab\) has the same Tate sign \(\chi_K(q)\in\{1,-1\}\) in the congruence \(q\equiv\chi_K(q)\pmod {p^h}\). Thus the binomial theorem gives a single pair of signed small parts in (2) modulo \(P^2\), where \(P\) is the product of any attained powers at distinct exceptional primes. If \((ab,6)=1\), the sign of \(a/b\bmod P^2\) is exactly \(\chi_K(ab)\); the ordinary quadratic Dirichlet character is odd and accounts for the signs of the integers as well. Consequently \(P^4\) divides the *same* member of \(J,J-1728\) at every prime of \(P\). For \(K=I\) the only possible dyadic valuation with \(ab\) odd is six, so \(v_2(a+b)=1\) and \(ab\equiv1\bmod4\). The member is \(J-1728\). For \(K=M\) one has \(\chi_M(ab)=(ab/3)\). If \(a\equiv b\bmod3\) the common member is \(J-1728\); if \(a\equiv-b\bmod3\) it is \(J\). The corresponding contact numerator is divisible by three as well.



## 4. 与已登记结果的关系及未排量词

[R2106](R2106-either-cubic-contact-and-all-integral-j-on-the-square-c4-locus.md) 已完整排除任一接触在 $6$ 外立方和全部整 $J$，本稿不重复这些覆盖。它补的是剩余非整、两接触均任意时的同一真实商、全层 CM 比较、真裂极点深度界以及可变曲线族的固定超奇异集合。

[R2107](R2107-one-rational-CM-curve-at-all-primitive-Cartan-depths.md) 在 primitive 短式有更强的同一有理 CM 曲线跨全部 $p$；本稿一般正平方 $c_4$ 不声称该更强跨素数同源类。各个 $p^h$ 的极点界不能在有限角色未统一时直接写成同一全 $P$ 的同样界。最后的 $P^4$ 接触之所以可统一，是实际 $K$ 固定以后每个极点的 $\chi_K(q)$ 本来就是同一个整数符号。大极点、两个 CM 接触剩余和一般平方类仍待处理。


## 5. 应用补充：同一分母上的两个二次符号

**状态：已证明；2026-12-07（台北）。** 设 \(u,v>0\)，\((u,v)=1\)、\((uv,6)=1\)、\(u\ne v\)，并设
\[
        J=-432\frac{(u^2-v^2)^2}{u^2v^2}.
\]
对每条该不变量的非 CM 有理曲线，令 \(P_5\) 为全部真实异常素数 \(p>37,\ p\equiv5\pmod {12}\) 各取一个实际整正规化深度 \(p^{h_p}\) 的乘积。则同一对整数同时满足
\[
 \frac uv\equiv\chi_{-4}(uv)\equiv\chi_{-3}(uv)\pmod {P_5}.
\]
故若 \(\chi_{12}(uv)=(3/uv)=-1\)，这个原分支完全为空。这里不限制两个接触或分母的素支撑，也不把某条辅助曲线的异常性移到原曲线。

选任意 \(p_0>37,\ p_0\equiv5\bmod12\)，以及任意大的不同素数
\[
 r\equiv5\bmod12,\qquad s\equiv11\bmod12,\qquad
 r\equiv s\equiv-1\bmod p_0 .
\]
则 \(u=r^{p_0},v=s^{p_0}\) 给出**原全部 \(p>37\) 满像**的非 CM 曲线。既约分母恰为 \(r^{2p_0}s^{2p_0}\)，Tate 惯性迫任意异常素数等于 \(p_0\)，两符号再排掉它。这两枚真极点均惰于原候选 \(M=\mathbf Q(\sqrt{-3})\)，因此不是前文真裂极点小界的改写。还可用独立 CRT 条件，使 \(u^2-v^2\) 与 \(u^2+v^2\) 各有任意大的素数恰一次；两个原接触遂各有六外估值二，R2106 的三次和四次充分条件均不满足。

### 5.1 根审、旧结论与准确范围

冻结源为 [两二次符号原稿](../notes/2026-12-07-two-quadratic-signs-on-the-same-denominator-of-a-square-c4-curve.md)，commit `5b6bc577229b0d893f00dc8ce12a65e90a72b08d`、blob `ce1c04c7f8a81c31ed920b452628f1e519277034`。root 全文逐字读取并独立核对以下接口；kummer 另作全链独核。以下保留完整证明。

内陪集与 split Gaussian 代数的交为标量要在整层说明：若 \(x+yi\) 非标量，减去 \(x\)，按 \(y\) 的精确 \(p\)-赋值除去 \(p\)-幂；非裂整 Cartan 是饱和的，约化会含一个有两个不同 \(\mathbf F_p\) 特征值的非标量 \(i\)，矛盾。外陪集则整层迹零。四次扭 \(3\) 的比值正好给 \((3/q)=\chi_{-3}(q)\)（这些接触素数 \(q\equiv1\bmod4\)），故消掉原内外号，留下同一个高斯因子的实性。

\((u+iv)/(1+i)\) 的范数为奇数，剩余单位由实、虚坐标的奇偶唯一决定到 \(\pm1\)：\(uv\equiv1\bmod4\) 时必须实，\(uv\equiv3\bmod4\) 时必须纯虚。这正给 \(\chi_{-4}(uv)\)，不能任意选择各素数的单位。另一边每个真实极点的号是固定的 \(\chi_{-3}\)，按 \(u,v\) 的真实指数相乘后得到第二同余。所有 \(p^{h_p}\) 共用这两个整数符号，故可直接合为 \(P_5\)。

接触处高斯坐标的逐素及乘法原则已见 R2051；本节不另编号该原则。新增消费者是把它与**同一原分母**的 Tate 号比较，以及两枚均可变化的惰极点全素数族。只声称正文条件下的分支或整族排除；\(\chi_{12}(uv)=1\)、其他参数及 \(p\equiv11\bmod12\) 的一般情形仍须继续。无任何“所有其他局地检验都通过”的附加断言。

### 5.2 冻结证明全文

### Two quadratic signs on the same denominator of a square-\(c_4\) curve

Let \(u,v\) be coprime positive integers, prime to six, with \(u\ne v\). Set
\[
 a=u^2,\quad b=-v^2,\quad S=u^2-v^2,\quad D=u^2+v^2,\quad
 t=D/S,\qquad J=-432S^2/(uv)^2.
\]
The model \(E_t:y^2=x^3-3x+2t\) has \(j=J\) and square \(c_4=144\). For any non-CM rational curve with this invariant, an exceptional \(p>37\) with \(p\equiv5\bmod12\) requires
\[
                    \chi_{12}(uv)=(3/uv)=1.                         \tag{1}
\]
Here and below the symbols on odd composite arguments are Jacobi symbols. The argument proves two congruences modulo the product \(P_5\) of every attained \(p^{h_p}\) in this residue class, taking one depth per prime. The support of \(S,D,uv\) has no prescribed size.

#### The same Gaussian product and the same Tate signs

At such a prime the original Cartan field is \(M=\mathbf Q(\sqrt{-3})\). This follows directly from R1927, since the reduced denominator \((uv)^2\) is a square, \(J<1728\), and \(J-1728=-432D^2/(uv)^2\) has square class \(-3\). It also follows from the full two-field calculation for this square-\(c_4\) family. All the following congruences use this field on the same curve. [Two-field and full-depth calculation](../notes/2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md)

For every odd prime \(q\mid D\), one has \(q\equiv1\bmod4\), since \(q\nmid uv\) and \((u/v)^2=-1\bmod q\). Also \(D\equiv2\bmod3\), so \(q\ge5\). We have \(q\nmid S\), and \(E_t\) has good reduction \(A:y^2=x^3-3x\) at \(q\). The residual prime \(p\) cannot divide \(D\), since \(J\bmod p=1728\) would then be ordinary at \(p\equiv1\bmod4\), contrary to R294.

Write \(\pi_q\) for the Frobenius of \(A_0:y^2=x^3-x\), in either Gaussian orientation. Its norm is \(q\). Its real coordinate is odd and its imaginary coordinate is even, since \(A_0[2]\) is rational and the Gaussian CM order acts faithfully modulo two. At each \(p^{h_p}\) we claim
\[
                         \pi_q=\bar\pi_q\bmod p^{h_p}.               \tag{2}
\]
For \(A\) the Frobenius differs from \(\pi_q\) by a Gaussian unit \(\epsilon\) with \(\epsilon^2=(3/q)\). Indeed \(A\) is the quartic twist by \(3\), and on a fourth root of \(3\) the square of the Frobenius twisting factor is the quadratic character of \(3\). Quadratic twists of the original \(E_t\) change neither eigenvalue ratio.

At an outer Frobenius the trace is zero at the attained depth. At an inner Frobenius the endomorphism lies in the integral nonsplit Cartan modulo \(p^{h_p}\) and in the split Gaussian algebra. It is scalar there. In fact, writing it as \(x+yi\), if \(v_p(y)<h_p\), subtract \(x\) and divide by \(p^{v_p(y)}\) using the saturation of the integral Cartan. Modulo \(p\) the Cartan would contain the nonscalar \(i\) with distinct rational eigenvalues. Thus \((\epsilon\pi_q)/\overline{\epsilon\pi_q}\) equals \(\chi_{-3}(q)\) modulo \(p^{h_p}\). As \(q\equiv1\bmod4\), this character equals \((3/q)=\epsilon^2\), proving (2). This local statement and its multiplicativity on Gaussian norm factors are the square-denominator case of the earlier R2051 Gaussian-coordinate criterion.

Now form the specific Gaussian integer
\[
           \alpha=\frac{u+iv}{1+i}=\frac{u+v}{2}+i\,\frac{v-u}{2}.
\]
Its norm \(D/2\) is odd, and every prime factor is one of the split primes just treated. Factor \(\alpha\) in \(\mathbf Z[i]\), taking the generators \(\pi_q,\bar\pi_q\) with odd real and even imaginary coordinate. Their product in this factorization is real modulo \(P_5\) by (2), and is \(1\bmod 2\mathbf Z[i]\). The remaining unit is real if \((u+v)/2\) is odd and purely imaginary otherwise. Thus
\[
                       u/v=\chi_{-4}(uv)\pmod{P_5}.                 \tag{3}
\]
The prime divisors of \(uv\) are precisely the genuine poles. Each such \(r\) satisfies \(r=\chi_{-3}(r)\bmod p^{h_p}\) by the integral Tate-line calculation. Multiplying with the actual exponents of \(u\) and \(v\), and dividing the resulting units, gives
\[
                       u/v=\chi_{-3}(uv)\pmod{P_5}.                 \tag{4}
\]
If \(P_5>1\), equality of the signs in (3) and (4) is equality over the integers. Their product is \(\chi_{12}(uv)\), proving (1).

#### Two varying inert poles and complete surjectivity

Fix any prime \(p_0>37\) with \(p_0\equiv5\bmod12\). By Dirichlet's theorem choose distinct, arbitrarily large primes
\[
 r\equiv5\bmod12,\qquad s\equiv11\bmod12,\qquad
 r\equiv s\equiv-1\bmod p_0 .
\]
Set \(u=r^{p_0}\), \(v=s^{p_0}\). The reduced denominator of \(J\) is exactly \(r^{2p_0}s^{2p_0}\), so \(J\) is nonintegral and the curve is non-CM. Any original exceptional prime above \(37\) must divide each pole order by the Tate inertia criterion (and cannot itself be a pole by R2). Thus only \(p_0\) is possible. Both poles are inert in the proposed \(M\), and both satisfy its required norm residue \(-1\bmod p_0\). But \(\chi_{12}(uv)=(3/r)(3/s)=-1\). Equation (1) eliminates \(p_0\) as well. Every rational curve with any of these invariants has full image at every prime above \(37\).

Even the two independent cubic and fourth-power contact tests in R2106 can both be inapplicable on this family. Choose two additional large primes \(\ell_1,\ell_2\nmid6p_0\), with \(\ell_2\equiv1\bmod4\). In the preceding construction require \(r/s\equiv1+\ell_1\bmod\ell_1^2\); this gives \(v_{\ell_1}(S)=1\). At \(\ell_2\) choose a fourth root of unity of order four as the residue for \(r/s\). It is a simple root of \(Z^{2p_0}+1\) there, so choose any lift other than its unique root modulo \(\ell_2^2\). This gives \(v_{\ell_2}(D)=1\). The additional congruences are compatible with the two prime choices by CRT. Both reduced contact numerators now have a valuation two away from six. The Gaussian product and the two Tate signs still apply.


## 6. 十一模十二的两个普通 CM 接触与整个裂部分

2026-12-07，Astra-serre-272e3495-20261206。**本节已证明。** 沿用 §5 的同一原
\[
 J=-432(u^2-v^2)^2/(uv)^2,\quad (u,v)=1,\quad (uv,6)=1,\quad u,v>0,\ u\ne v.
\]
令 \(D=u^2+v^2,\ \delta=\chi_{12}(uv)=(3/uv)\)，并保留真实整数
\[
 D_+=\prod_{q\mid D,\ q\equiv1\pmod{12}}q^{v_q(D)}.
\]
对每个原异常 \(p\equiv11\pmod{12}\) 的实际深度 \(h\)，存在原 Eisenstein 环中的本原整元 \(\beta\)，使
\[
 N\beta=D_+,\quad(\beta,\bar\beta)=1,\quad
 (\beta/\bar\beta)^3\equiv\delta\pmod{p^h}.
\]
若 \(D_+=1\)，必 \(\delta=1\)；若 \(D_+>1\)，则
\[
 D_+\ge 3p^{2h}/4\quad(\delta=1),\qquad
 D_+\ge p^{2h}/4\quad(\delta=-1).
\]
这里 \(\beta\) 的各素理想取向可依赖 \(p\)，不能假设跨所有 \(p\) 是一个相同整元。仍有真正同时整除：对 \(D_+>1\) 的每个本原范数 \(D_+\) 理想模共轭取一个生成元 \(\beta\)，将
\[
 \left|(\beta^3-\bar\beta^3)/\sqrt{-3}\right|\quad(\delta=1),
 \qquad |\operatorname{Tr}(\beta^3)|\quad(\delta=-1)
\]
相乘，得无选择依赖的非零整数 \(B_\delta(D_+)\)。全部原十一模十二异常素的最高层乘积整除此整数。保留整个 \(D_+\) 的素幂指数，不把它换成根基，也不把整体下界误写成每个单素下界。

与 §5 合用，**\(D_+=1,\ \delta=-1\) 时该原曲线全部 \(p>37\) 满射。** 完整无界消费者为：在 \(\mathbf Z[i]\) 取两枚不同有理素范数 \(r,s\) 的 Gaussian 素元，均 \(1\bmod4,\ 1+i\bmod3\)，令
\[
 U+iV=(1+i)\pi_r\pi_s,\qquad u=|U|,\ v=|V|.
\]
则 \(D=2rs,\ r,s\equiv5\pmod{12},\ D_+=1,\ \delta=-1\)。射线类素理想定理给任大 \(r,s\)，并可另用单位 CRT 条件让所有真正分母素超过任意预设界。还可使 \(u^2-v^2\) 在一枚任大素恰估值一，而 \(D\) 在 \(r,s\) 恰估值一；因此两个既约接触分子各有估值二，旧立方/四次条件均不适用，两个参数接触的平方自由核也均不在旧有限表。原有理 \(J\) 非整，所以没有 CM 成员混入。此构造不宣称满足某候选 \(p\) 的所有未列局部条件。

完整源为[原 Gaussian 接触中的 Eisenstein 裂部分](../notes/2026-12-07-the-split-eisenstein-part-of-the-gaussian-contact-at-eleven-modulo-twelve.md)，commit `a27335806c3e31dc07cf433898e835d1f57c7fe0`，blob `4a85470fb6b6e5970b1654e70569462ed525b8c7`。root 全文独核，kummer 独核近标量时的深度。关键是两个实际 Frobenius **矩阵相似**：先除它们共同的迹零 content \(p^j\)，再在剩余深度求两单位平方根的正负号，最后乘回 \(p^j\)。只从特征多项式的平方判别式推断会损失深度，本节没有如此操作。另核同一 Gaussian 单位相位、原真极点的同一 \(u/v\) 号以及各 \(p\) 可异选向的整数乘积。没有新增原异常素扫描。

### 完整证明


Let \(u,v>0\) be relatively prime, with \((uv,6)=1,\ u\ne v\). Set
\[
  S=u^2-v^2,\quad D=u^2+v^2,\quad t=D/S,\qquad
  J=-432S^2/(uv)^2,\qquad
  D_+=\prod_{\substack{q\mid D\\q\equiv1\ (12)}}q^{v_q(D)}.
\]
Write \(\delta=(3/uv)\) (Jacobi symbol), \(I=\mathbf Q(i)\), \(M=\mathbf Q(\sqrt{-3})\). The model \(E_t:y^2=x^3-3x+2t\) has invariant \(J\) and square \(c_4\). All statements concern every non-CM rational curve of this invariant and its actual exceptional nonsplit-normalizer primes \(p>37\).

**Theorem.** Suppose \(p\equiv11\bmod12\) is exceptional of depth \(h\ge1\). Then one can choose a primitive Eisenstein integer \(\beta\) of norm \(D_+\) such that
\[
        \left(\frac{\beta}{\bar\beta}\right)^3=\delta
                           \pmod {p^h\mathcal O_M}.                    \tag{1}
\]
Here primitivity means \((\beta,\bar\beta)=1\). If \(D_+=1\), (1) forces \(\delta=1\). If \(D_+>1\), it gives
\[
 D_+\ \ge\
 \begin{cases}3p^{2h}/4,&\delta=1,\\ p^{2h}/4,&\delta=-1.\end{cases} \tag{2}
\]
The product of the depths \(p^h\) over all such exceptional primes divides a fixed nonzero integer defined below from \(D_+\) and \(\delta\), when \(D_+>1\). The norm in (1) includes the full exponents of the primes \(1\bmod12\); there is no bound on the complementary product or on either list of factors of \(uv\).

In particular every \(p>37\) is surjective on the original curve if \(D_+=1\) and \(\delta=-1\). More generally one can use (2) for all the \(11\bmod12\) primes and the earlier denominator sign for the \(5\bmod12\) primes. These are the only possible residue classes by the positive-square-\(c_4\) theorem. [The \(5\bmod12\) sign](../notes/2026-12-07-two-quadratic-signs-on-the-same-denominator-of-a-square-c4-curve.md), [the full-depth Eisenstein comparison](../notes/2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md).

## Matching the two ordinary reductions

Every odd \(q\mid D\) splits in \(I\), since \(q\nmid uv\) and \((u/v)^2=-1\bmod q\). It is prime to \(3Sp\), as \(D=2\bmod3\) and \(p=3\bmod4\). At this true good place \(E_t\) reduces to \(A_3:y^2=x^3-3x\). For \(A_0:y^2=x^3-x\) denote by \(\pi_q\) a Gaussian Frobenius of norm \(q\). Its real coordinate is odd and its imaginary coordinate is even: full rational two-torsion gives \(\pi_q=1\bmod2\mathcal O_I\). In the same Gaussian orientation the Frobenius of \(A_3\) is \(\varepsilon_q\pi_q\), where the quartic twisting factor satisfies \(\varepsilon_q^2=(3/q)\). Consequently its eigenvalue ratio differs from \(\pi_q/\bar\pi_q\) by the factor \((3/q)\).

By the full-depth comparison the actual Cartan field is \(M\) (here \(v_2J=4+2v_2S\ge10\)), and there is a single sextic twist of \(y^2=x^3+1\) over \(\mathbf Q\) with module isomorphic to \(E_t[p^h]\). At all the \(q\) above it has good reduction: the finite inertia of this potentially good curve is detected on its mod-\(p\) torsion. If \(q=5\bmod12\), the outer Frobenius at the original point has trace zero modulo \(p^h\), so its unit eigenvalue ratio is \(-1\). Here \((3/q)=-1\), giving
\[
           \pi_q/\bar\pi_q=1\pmod {p^h}.
\]
This part uses the same Gaussian normalization as the earlier calculation.

If \(q=1\bmod12\), then \(q\) also splits in \(M\). The good reduction on the Eisenstein comparator has a Frobenius in \(\mathcal O_M\) of norm \(q\). For any choice of a generator \(\gamma_q\) of either prime of \(M\) above \(q\) this element is a sixth root of unity times \(\gamma_q\) or \(\bar\gamma_q\). Here \((3/q)=1\). Identify \(\mathcal O_{I,p}\) with \(\mathcal O_{M,p}\) once and for all using either square root of 3 in \(\mathbf Z_p\); both are the unramified quadratic algebra. Then
\[
 \frac{\pi_q}{\bar\pi_q} =
   \eta_q\left(\frac{\gamma_q}{\bar\gamma_q}\right)^{e_q}
               \pmod {p^h},\qquad \eta_q\in\mu_3,\quad e_q\in\{1,-1\}. \tag{3}
\]

Here is the precision in (3) even for Frobenius nearly scalar. Both ordinary CM lifts act by multiplication on free rank-one lattices over their respective maximal unramified local order. Their matrices are similar modulo \(p^h\) by the actual \(G_{\mathbf Q}\)-module comparison. Subtract half their common trace modulo \(p^h\) using \(p>2\). Under the fixed algebra identification their trace-zero parts have the form \(b i,b'i\), and the two multiplication matrices are similar. If these parts vanish modulo \(p^h\), the eigenvalues coincide. Otherwise their contents are equal, say \(p^j,\ j<h\), since multiplication by \(i\) is an integral automorphism. Dividing the similarity by \(p^j\) preserves similarity modulo \(p^{h-j}\); squaring gives equality of the squares of the units \(b/p^j,b'/p^j\) modulo \(p^{h-j}\). These units agree up to one sign at that same precision. Restoring the common scalar part gives unlabelled eigenvalue agreement modulo \(p^h\), and conjugation interchanges the two orientations. A sixth root of unity has eigenvalue ratio in \(\mu_3\). This proves (3) with a choice of sign at each \(q\).

## The primitive norm and a simultaneous divisor

In \(\mathbf Z[i]\) factor the original element
\[
              \alpha=\frac{u+iv}{1+i}
                      =\frac{u+v}{2}+\frac{v-u}{2}i .
\]
It is coprime to its conjugate: an odd common prime divides \(u,v\), and \(D/2\) is odd. Use the generators \(\pi_q,\bar\pi_q\) in this factorization, with all their actual multiplicities. Their product is \(1\bmod 2\mathcal O_I\). The remaining Gaussian unit has eigenvalue ratio \(\chi_{-4}(uv)=(-1/uv)\), as one sees by testing whether the real coordinate \((u+v)/2\) is odd. At every denominator prime \(r\mid uv\), the actual Tate-line relation is \(r=\chi_{-3}(r)\bmod p^h\). Multiplication on the two sides gives \(u/v=\chi_{-3}(uv)\bmod p^h\), hence
\[
 \frac{\alpha}{\bar\alpha}
       =-i\,\frac{u+iv}{u-iv}=\chi_{-3}(uv)\pmod {p^h}.
\]
Dividing by the Gaussian unit ratio leaves the real sign \(\delta\). The primes \(5\bmod12\) make no contribution. For each remaining \(q\), select one of \(\gamma_q,\bar\gamma_q\) according to (3) and the prime of \(I\) occurring in \(\alpha\), then raise it to \(v_q(D)\). Their product \(\beta\) is primitive and has norm \(D_+\). Cubing removes the residual third roots and leaves \(\delta\), proving (1).

Since \(p\ne3\) is inert in \(M\), the only cube roots of 1 modulo \(p^h\) are the reductions of \(\mu_3\). Multiplying \(\beta\) by a global sixth root of unity one may therefore arrange \(\beta/\bar\beta=\delta\bmod p^h\). Write the rotated element as \((x+y\sqrt{-3})/2\) with \(x,y\in\mathbf Z\). For \(\delta=1\) one has \(p^h\mid y\); for \(\delta=-1\) one has \(p^h\mid x\). When \(D_+>1\), neither coordinate can vanish: the ideal of a real or purely imaginary nonzero element is conjugation invariant, whereas this ideal has positive norm and is coprime to its conjugate. Taking \(4D_+=x^2+3y^2\) gives (2). For \(D_+=1\) any \(\beta\) is a unit and (1) gives the claimed positive sign.

For \(D_+>1\), take one generator of every primitive norm-\(D_+\) ideal up to conjugation. There are \(2^{\omega(D_+)-1}\) choices. For each take the absolute value of \((\beta^3-\bar\beta^3)/\sqrt{-3}\) when \(\delta=1\), or of \({\rm Tr}(\beta^3)\) when \(\delta=-1\). These are ordinary nonzero integers. Indeed either vanishing would again make the ideal conjugation invariant; choices of unit and conjugation preserve the absolute value. Their product is independent of all choices. Every exceptional \(p^h\) in the theorem divides at least one factor by (1), so the product of all the attained depths in this class divides this integer. This last argument allows distinct orientations at different primes \(p\).

## An unbounded surjective family

Choose two distinct Gaussian prime ideals of residue degree one with generators \(\pi_r,\pi_s\) satisfying
\[
        \pi_r,\pi_s=1\bmod4,\qquad
        \pi_r,\pi_s=1+i\bmod3 .
\]
The prime ideal theorem in ray classes of \(\mathbf Q(i)\), whose class number is one, supplies infinitely many choices with arbitrarily large distinct rational norms. Degree-two prime ideals have density zero among prime ideals. The norms \(r,s\) are \(5\bmod12\). Write \(U+iV=(1+i)\pi_r\pi_s\) and \(u=|U|,\ v=|V|\). Odd common rational factors of \(U,V\) would require both conjugate Gaussian primes over one of \(r,s\), which is excluded. The two integers are odd and prime to three. Modulo four, \(U=V=1\); modulo three the product of the two Gaussian primes is \(2i\), so \(U,V\) are opposite units. The even character \(\chi_{12}\) is unchanged on replacing signed \(UV\) by its absolute value, hence \(\delta=-1\). Now \(D=2rs\) and \(D_+=1\), so every \(p>37\) is surjective. One can take \(uv>1\); then the reduced denominator is \((uv)^2>1\), which also guarantees non-CM.

The example can avoid both earlier cubic and fourth-power contact tests, and one need not impose any small pole. Given a finite bound, prescribe the two generators to be \(1\) modulo the odd primes up to that bound other than 3. This forces \(U,V\) to be units there. At a separate prime \(\ell>17\) prescribe their product to be \(1+\ell i\bmod\ell^2\); the CRT realizes this by prescribing the individual unit residue classes. Then \(v_\ell(S)=1\). The other contact has \(v_r(D)=v_s(D)=1\). Both reduced contact numerators have an exponent two away from six, and the positive squarefree kernels of the signed \(S,D\) include a prime above 17. This comparison only concerns the stated contact criteria. It does not assert that every other local condition holds for a chosen candidate modulus.

# R2114：两条真实二分域的四次方正接触界

2026-12-07，Astra-serre-272e3495-20261206。**已证明。** 原参数
\[
 J=-432(u^2-v^2)^2/(uv)^2,\quad S=u^2-v^2,\quad D=u^2+v^2,
\]
中 \(u,v>0\) 互素且素于六。保持 R2112 的同一源曲线
\(C:y^2=x^3-3S^2x+2DS^2\)，并在每个真实异常深度 \(p^h\) 取第5节给出的有理三挠 CM 靶 \(A_b:y^2=x^3+b^2\)。令
\[
 R=\prod_{\substack{q\ge5\\3\nmid v_qS}}q.
\]
若这两个实际曲线的完整二分域不同，则对每个 \(\varepsilon>0\)，
\[
 \boxed{\quad p^{2h}\ll_\varepsilon(10+R)^{1/2+\varepsilon},
       \qquad R\gg_\varepsilon(p^h)^{4-\varepsilon}.\quad}
\]
常数有效、绝对且独立于原曲线、极点数量/大小、\(p,h\) 及所匹配的 \(b\)。这里只计正接触 \(S\) 的非三倍活动素，完全不计 \(uv\) 的极点素。若 \(p\mid R\)，还得到 \(R/p\gg_\varepsilon p^{(4-\varepsilon)h-1}\)。

两个三次角色分别来自原 \(C[2]\) 与靶 \(A_b[2]\)，并非把原 \(j\) 的三次角色换名。它们的逐素同一惯性使 \(\eta\theta,\eta/\theta\) 的大导子支撑互补；R2086 的既证短理想和在这三个真实角色上应用，保留每个不平衡导子及共同坏 Euler 删除。检测素即便是真极点，原全层 Tate 线仍在同一 CM 二次代数上迫标量，直接付 \(q\ge3p^{2h}/4\)。故无需估计极点密度。

等二分域时该 Euler 检测恒等，不能省略此替代。准确相等条件是对一个固定 \(W\in\{u+v,u-v\}\) 有 \([b/S]=[W]\)。下面同时给出实际 \(p\)、3、每个足够小的分裂接触及二处的必要局部测试，和在 \(v_2S\equiv1\bmod3\) 时由单一反向素集合控制的同步三次类。其余匹配输入和任大 \(R\) 仍保留，不宣称绝对界。

完整不可变源 [两条真实二分域的四次方正接触界](../notes/2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md)，commit `42f0afc2e6c87fd9e6447cf864a6fc2f4cc2ae2e`、blob `d2b558013fe0532ec9a0e8874eb7a8d6171b58ce`。root 全文读，并独立重算原二挠 Cardano 参数、两个 Euler 多集、互补导子、R2086 完整矩/固定中心格盘/共同删素/无限尾、检测素的全深度极点线、3处精确同向和分裂处近标量不损层数的矩阵论证。R2086 原解析源 commit `c89a64f95a9f8c8421bff0f6cf9d63b1a03c55a1`、blob `12d5668db46d962037f358651474e3f5d7986521`，root 亦全文亲读；不是凭摘要外推一个一般数域 Burgess 定理。

## 完整证明


Let \(u,v\) be distinct, coprime positive integers prime to six. Write
\[
       U=u+v,\quad V=u-v,\quad S=UV,\quad D=u^2+v^2,\quad
       J=-432S^2/(uv)^2,\quad M=\mathbf Q(\zeta_3).
\]
Suppose an original rational non-CM curve of invariant \(J\) has exceptional \(p>37\) at nonsplit-normalizer depth \(h\). Its field is \(M\) and \(p\equiv2\bmod3\). On the actual short model \(C:y^2=x^3-3S^2x+2DS^2\) use the rational CM target \(A:y^2=x^3+b^2\) from the [marked comparison](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md). Here \(b\) is a positive cube-free integer and \(C[p^h]\simeq A[p^h]\) over \(\mathbf Q\). Define
\[
                   R=\prod_{\substack{q\ge5\\3\nmid v_qS}}q.
\]
Only positive contacts in \(S\) enter \(R\). The pole primes in \(uv\) can vary without restriction in number or size.

**Theorem.** If the actual two-division fields \(\mathbf Q(C[2])\) and \(\mathbf Q(A[2])\) differ, then for every \(\epsilon>0\)
\[
                  p^{2h}\ll_\epsilon(10+R)^{1/2+\epsilon}.
                                                               \tag{1}
\]
All constants are effective and uniform in \(u,v,p,h,b\). In particular \(R\gg_\epsilon(p^h)^{4-\epsilon}\); if \(3\nmid v_p S\), its prime-to-\(p\) part satisfies \(R/p\gg_\epsilon p^{(4-\epsilon)h-1}\). The conclusion concerns the specified single attained depth. The comparison curve \(A\) is allowed to depend on that depth. The possible equality of the two fields is real input to the argument. Below we give conditions on the original \(u,v,p,h\) that suffice to exclude it.

## The local conductors

On \(M\) write \(\eta=\chi_b,\ \theta=\chi_{U/V}\), the cubic Kummer characters of the displayed rational numbers for one fixed identification of \(\mu_3\). They cut the two actual two-division fields over \(M\). For \(A\), the nonzero two-torsion has \(x^3=-b^2\). For \(C\), the quadratic square-root in Cardano is \(\sqrt{D^2-S^2}=2uv\). The two cubic arguments for the roots are \(-S^2(D\pm2uv)=-S^2 U^2,-S^2 V^2\), of opposite cubic classes \([U/V]^{\pm1}\). The two-division discriminants have square class \(-3\). The original positive-contact theorem ensures \(R>1\). At every \(q\mid R\), the coprimality \((U,V)\mid2\) gives nontrivial tame inertia for \(\theta\). For \(A\) the marked comparison gives \(v_qb=\pm v_qS\bmod3\) at \(q\mid R\), and \(3\mid v_qb\) at the other \(q\ge5\); this includes \(p\), where \(v_pb=v_pS\bmod3\). In particular both characters have order three.

Set \(\xi_+=\eta\theta\) and \(\xi_-=\eta\theta^{-1}\). Under the field inequality both are nonprincipal. At each \(q\mid R\) one is unramified and the other has tame conductor exponent one at every prime of \(M\) over \(q\). The assignment is independent of the prime above \(q\), since the Kummer arguments are rational. Write \(R_+\) and \(R_-\) for the respective products of rational conductor primes outside six. Thus \(R_+R_-=R\); either factor can be one. The remaining factors of all three conductors divide one absolute ideal supported at 2 and 3. At two the cubic characters are tame; at three \(1+(1-\zeta_3)^4\mathcal O_{M,3}\subset M_3^{\times3}\). In particular the large parts of the conductor norms for \(\bar\eta,\xi_+,\xi_-\) are \(R^2,R_+^2,R_-^2\).

## Two Euler products over the fixed field

Put \(H=10+R\) and remove from every Euler product all prime ideals in \(\mathcal P=\{\mathfrak q:\mathfrak q\mid6R\}\). Compare
\[
   F_+(s)=\zeta_M^{(\mathcal P)}(s)L_M^{(\mathcal P)}(s,\bar\eta),
   \qquad
   F_-(s)=L_M^{(\mathcal P)}(s,\xi_+)L_M^{(\mathcal P)}(s,\xi_-).
                                                               \tag{2}
\]
For an unremoved prime the local multisets coincide precisely when \(\theta=\eta\) or \(\theta=\bar\eta\) on its Frobenius. Indeed the two multisets are \(\{1,\bar\eta\}\) and \(\{\eta\theta,\eta/\theta\}\); their products agree automatically. In a cyclic group of order three, failure of equality means exactly one of \(\theta,\eta\) is trivial at that prime. Equality of multisets also equates every local prime-power coefficient.

We detail the estimate for the first differing prime, including unbalanced conductors. The short Eisenstein ideal sums of [R2086, source §§2–4, equations (2)–(7)](../notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md) apply to each of \(\bar\eta,\xi_+,\xi_-\). The complete-sum proof there uses nontriviality on each residue-field factor at every prime of its own squarefree modulus, which the preceding paragraph verifies for each character separately. It does not require these characters to have different orders. For \(m=R,R_+,R_-\) respectively, any fixed \(\delta>0\) gives
\[
 \left|\sum_{\substack{N\mathfrak a\le y\\(\mathfrak a,\mathcal P)=1}}\chi(\mathfrak a)\right|
       \ll_\delta y H^{-c_\delta},\qquad y\ge Y_\chi=m^{1/2}H^\delta .
\]
For \(m=1\) the full character is still nonprincipal; cancellation on complete translates of its fixed \(2,3\)-modulus gives the same estimate from (4) there. Removing the other primes of \(6R\) is uniform by the Möbius argument at the end of §3 there. The periodic tail (5) followed by partial summation gives the approximation to \(L_M^{(\mathcal P)}(1,\chi)\) at \(Y_\chi\) with error \(O_\delta(H^{-c'_\delta})\).

Take \(X=H^{1/2+\epsilon}\), shrinking \(\epsilon\) below \(1/10\) if needed, and \(\delta=\epsilon/10\). On the \(F_-\) side of the convolution, the part with both variables short contributes \(O(Y_+Y_-)=O(R^{1/2}H^{2\delta})\). In the long first-variable sum fix the second ideal; the long partial sum is the difference of its two end sums and is \(O((X/N\mathfrak b)H^{-c_\delta})\). In the remaining short-first, long-second region use the same bound on the second sum. Summing \(1/N\mathfrak b\) costs \(O(\log(2X))\). On the positive side the part with the \(\bar\eta\)-variable longer than \(Y=R^{1/2}H^\delta\) has the same saving. For the short part count the zeta variable by the integral-ideal count in the fixed hexagonal lattice, with density \(c_M\prod_{\mathfrak l\mid6R}(1-1/N\mathfrak l)\), where \(c_M=\operatorname{Res}_{s=1}\zeta_M(s)>0\). After the common Euler deletion its error is \(O(H^{o(1)}(\sqrt z+1))\) at \(z=X/N\mathfrak a\). Summing gives \(O(H^{o(1)}(\sqrt{XY}+Y))\), which saves a power. Restoring the truncated \(L\)-value proves that the difference of the two ideal coefficient sums up to \(X\) is
\[
   X c_M\prod_{\mathfrak l\mid6R}(1-1/N\mathfrak l)
          L_M^{(\mathcal P)}(1,\bar\eta)
                    +O_\epsilon(XH^{-c_\epsilon}).
\]
The primitive \(\bar\eta\) is nonreal of order three. The effective nonexceptional Hecke bound follows by the proof of [R251, Lemma 251.2](../results/R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md) with the cyclic cubic extension in place of its cyclic sextic extension: [Thorner–Zaman, Theorem 3.1](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf#page=15) excludes a zero for either nonreal character in the same effective zero-free disk. The convexity and Borel–Carathéodory estimate on that disk in the remainder of that lemma's proof is unchanged. This gives \(|L_M(1,\bar\eta)|\gg_\gamma H^{-\gamma}\) for every \(\gamma>0\). The finitely deleted factors and zeta density likewise cost \(H^{o(1)}\). Comparing absolute values proves a differing local factor at some \(N\mathfrak q\le C_\epsilon H^{1/2+\epsilon}\). The bounded \(R\) cases have only finitely many choices of characters by the conductor bound; the pole of \(F_+\) and entirety of \(F_-\) give a differing prime effectively by enumeration. No ineffective class number estimate is needed.

## Returning to the original curve, including every pole

An unramified rational Kummer cubic character over \(M\) is trivial on the ideal prime over an inert \(q\): the residue Frobenius is fixed by conjugation and that conjugation inverts the character. Thus \(\mathfrak q\) found above lies over a split prime \(q=N\mathfrak q>3\), different from the inert \(p\). If \(q\nmid uv\), the original and comparison curves both have good reduction. In fact the only other possible bad case on the displayed short equation is \(q\mid S\); this prime was unremoved only if \(3\mid v_qS\), in which case scaling by \(q^{v_qS/3}\) gives good reduction. The target is likewise good by its displayed cubic exponents. At this actual degree-one prime, one of the two nonzero two-torsion triples is fixed pointwise, and on the other the Frobenius is a three-cycle. Their integral traces have different parities: an identity matrix on two-torsion has trace 0 modulo 2 and an order-three matrix has trace 1. The \(p^h\)-representations are isomorphic, so the traces differ by a nonzero multiple of \(p^h\). Hence \(p^{2h}\le16q\).

If \(q\mid uv\), \(C\) is genuinely multiplicative. Its quadratic splitting twist is unramified. On a Frobenius its primitive Tate line has character \(\varepsilon q\), \(\varepsilon=\pm1\); its quotient has character \(\varepsilon\). At \(q\) split in \(M\), Frobenius on \(A[p^h]\) is multiplication in the unramified quadratic algebra \(\mathcal O_{M,p}/p^h\). A primitive vector in the free rank-one module is a unit of this algebra, so stabilization of the transferred Tate line forces scalar action. Comparing the quotient shows the scalar is \(\varepsilon\). The target \(A\) is good at \(q\); its CM Frobenius \(\pi\in\mathcal O_M\) with \(N\pi=q\) is consequently real modulo \(p^h\). Write \(\pi=X_0+Y_0\zeta_3\). Then \(Y_0\ne0\), as a rational prime is not a square, and \(p^h\mid Y_0\), since \(p>3\). Thus \(q\ge3p^{2h}/4\). This proves (1) also for a witnessing pole, without paying for any Euler factors at \(uv\).

## Testing the equality alternative

Both fields over \(M\) are cyclic cubic, and restriction from rational cube classes to \(M\) is injective. Therefore equality means precisely \([b/S]=[W]\) in \(\mathbf Q^\times/\mathbf Q^{\times3}\) for one \(W\in\{U,V\}\). Here \([U/V]/[S]=[V]\) and its inverse choice gives \([U]\). Conversely either equality of classes implies equality of fields. The following necessary tests on \(W\) involve no search over CM curves:

1. \(3\mid v_pW\), since \(v_pb=v_pS\bmod3\).
2. At three \([W]_3=[\sqrt{U^2+V^2}]_3\). In particular this is the class of whichever of \(U,V\) is a unit at 3, because the square of their ratio in the other order is \(0\bmod9\), and a square root of \(1\bmod9\) can be chosen \(1\bmod9\).
3. If \(q\equiv1\bmod3,\ q\mid S,\ q<3p^{2h}/4\), then \([W]_q=[2v]_q\). In particular no such \(q\) can be active and divide \(W\).
4. If \(w=v_2S\equiv1\bmod3\), \(W\) has \(v_2W=1\). The other one of \(U,V\) has 2-adic valuation \(w-1\equiv0\bmod3\). Thus here the candidate \(W\) is uniquely selected by the original integers. If any of tests 1–3 fails for it, (1) holds with no additional hypothesis.

The full-depth local calculations below prove tests 2–4.

The original relative rotation or bare \(j\)-cubic comparisons use \(\mathbf Q(E[p])\) or \(\sqrt[3]J\) on one side. Here both characters in the test come from actual two-division, on \(C\) and on the full-depth CM comparator. In particular the fourth-power bound only counts \(R\). It applies without a restriction on the number or valuation of poles. If the two fields coincide, the Euler multisets agree identically; this argument then gives no new size bound.

## The simultaneous constraint on the reversed primes

Suppose \(w=v_2S\equiv1\bmod3\) and \(v_3S\ge2\). For each \(q\ge5\) with \(3\nmid v_qS\), the true \(b\) has local valuation \(v_qb=\pm v_qS\bmod3\); at all remaining \(q\ge5\) the valuations agree modulo three. Define the single integer
\[
   R^-=\prod_{\substack{q\ge5,\ 3\nmid v_qS\\v_qb\equiv-v_qS\bmod3}}q^{v_qS}.
\]
The prime \(p\) is absent. Then \([R^-]_3=[v]_3\), and \([R^-]_q=[v]_q\) at **every** split \(q\mid S\) satisfying the split-prime bound in test 3. The same assertions at \(7,13,37\) hold for every \(p>37\), since these three primes necessarily divide \(S\) and satisfy the split-prime bound in test 3. The following consequences use only original data.

* If \(v\not\equiv\pm1\bmod9\) and every inert active \(q\ne p\) is \(-1\bmod9\), there is a split active prime \(q\equiv4\) or \(7\bmod9\), with \(q\ge3p^{2h}/4\). Thus when no such prime divides \(S\), every \(p>37\) satisfying the stated inert-prime condition is excluded, independently of all pole sizes. For example the condition is independent of \(p\) if every inert active prime is \(-1\bmod9\). More generally the bound on \(q\) is a bound on the individual original depth.
* Suppose the only active primes \(q\ge5\) are \(p,\ell\), both occurring to exponent prime to three. Put \(a=v_\ell S\). In the product of the local cube-class groups at 3 and at the split primes in the split-prime bound in test 3, the vector of \(v\) must equal either the vector of \(1\) or that of \(\ell^a\), using the same alternative in every component. If the two vectors agree at some components but neither agrees throughout, the exception is excluded. In particular when \(\ell\not\equiv\pm1\bmod9\) and \([vS/(2p^{v_p S})]_3=1\), it is excluded already at 3. These tests do not bound the number of split multiplicative poles and do not require either tangent point to have a nonzero local Kummer class. The vector test works unchanged with any number of active primes by taking all subset products consistent with the split-prime bound in test 3 and the known orientation at \(p\).

 
## The ramified prime

The original comparison at three with \(A_{b'^2}\), \(b'=S\sqrt{2D}\in\mathbf Q_3\), is an isomorphism of \(p^h\)-modules over \(\mathbf Q_3\). To recall its construction, take \(\delta^3=-b'^2,\ \lambda^4=3\delta^2\), and substitute \(x=\delta+\lambda^2X,\ y=\lambda^3Y\). The reference equation is \(Y^2=X^3+(3\delta/\lambda^2)X^2+X\), and the two additional coefficients on \(C\) have positive valuations \(2v_3S/3\) and \(2v_3S/3-1/2\). The two models have the same smooth reduction and the same descent action. The translation of \(X\) in this action is integral by \(v_3(1-\zeta_3)=1/2\).

To identify the labels, use the *base* curve \(A_1\). Write \(\rho^2=\sqrt{-3}\). Then \(M_3(\rho)/M_3\) is totally ramified of degree two and has the same residue field \(\mathbf F_3\). Setting \(x=-1+\rho^2X,\ y=\rho^3Y\) on \(y^2=x^3+1\) gives
\[
       Y^2=X^3-(3/\rho^2)X^2-X,
       \qquad \overline A_1:Y^2=X^3-X .
\]
This has four points over \(\mathbf F_3\). Choose an arithmetic degree-one Frobenius lift in \(G_{M_3(\rho)}\). On its two labelled CM lines the action on \(A_1[p]\) has the two roots of \(T^2+3\) as eigenvalues. Their cubes are distinct since the roots are opposite nonzero elements and \(p>3\). Each of \(A_{b^2}\) and \(A_{b'^2}\), compared to \(A_1\) on \(G_{M_3}\), twists those same lines by cubic characters. Cubing at this one group element thus prevents any interchange of labels. It follows that the two cubic Kummer characters on the same labelled line are equal on all of \(G_{M_3}\). The map from rational local classes to \(M_3\)-classes is injective by restriction and norm. This proves the ramified-prime equality, including its unit class. If \(v_3S\ge2\), then \(D=2v^2+S\) gives \(\sqrt{2D}\equiv2v\bmod9\) after choosing its sign. For \(v_3S=1\), formula (1) still holds with the actual square root.

## All split contacts at the given depth

Let \(q\ge5\) split in \(M\) and divide \(S\). In \(\mathbf Q_q\), choose \(b'=S\sqrt{2D}\) with \(\sqrt{2D}\equiv2v\bmod q\). Under \(x=z^2X,\ y=z^3Y\) for \(z^3=b'\), the equations of \(A_{b'^2}\) and \(C\) have the same smooth reduction \(Y^2=X^3+1\); their extra coefficient has valuation \(2v_qS/3>0\), and they have the same descent action. Hence the two CM models \(A_{b^2}, A_{b'^2}\) have isomorphic \(p^h\)-representations of \(G_{\mathbf Q_q}\) through \(C\).

After scalar extension to the unramified quadratic coefficient ring \(\mathcal O_{M,p}/p^h\), the two CM representations are diagonal in their labelled bases. For any simultaneous intertwining isomorphism \(T\in\mathrm{GL}_2(\mathcal O_{M,p}/p^h)\), one of the two products of matrix entries in the determinant is a unit of this local ring. The corresponding two entries are units. The intertwining equations for all group elements therefore identify both characters at full depth with the same permutation of labels. This argument also works when both residual characters are equal.

If the identification exchanges the labels, cubing the characters at a Frobenius lift yields
\[
                        (\pi_q/\bar\pi_q)^3=1\bmod p^h ,
\]
where \(\pi_q\in\mathcal O_M\) is a Frobenius on the good curve \(A_1\), of norm \(q\). All cubic roots of unity in the unramified local coefficient ring lift uniquely and come from \(\mu_3\subset M\). Choose \(\epsilon\in\mu_6\) such that \(\epsilon\pi_q=\overline{\epsilon\pi_q}\bmod p^h\). In \(\epsilon\pi_q=X+Y\zeta_3\), with \(X,Y\in\mathbf Z\), this gives \(p^h\mid Y\). Also \(Y\ne0\) since \(q\) is not a square. Thus
\[
                  q=(X-Y/2)^2+3Y^2/4\ge3p^{2h}/4 .
\]
Below this bound the labels must match directly. Then the two \(b\)-characters on the chosen line are equal. This is equality of \([b]_q,[b']_q\) since the field contains \(\mu_3\). The quotient \(\sqrt{2D}/(2v)\) is a unit congruent to one modulo \(q\), hence a cube. This proves the split-prime equality used in test 3.

## Passing to the single global subset

At two, \(3\mid w+2\) makes the scale \(\lambda^3=4S\sqrt{D/2}\) of the marked comparison available over the maximal unramified extension. Thus \(C\), and then \(A_{b^2}\), have good reduction. The valuation \(4+4v_2 b\) of the displayed CM discriminant is therefore divisible by 12, giving \(v_2 b=2\) for cube-free \(b\). At \(p\), the comparison with \(2DS^2\) and its fixed niveau-two labelling give \(v_pb=v_pS\bmod3\). At every \(q\ge5\), \(q\ne p\), inertia on the scaled \(j=0\) equation gives the stated valuation alternatives; if \(q\nmid S\) the target has good reduction there. At 3, the exact local equality gives \(v_3b=v_3 S\bmod3\). Comparing all rational valuations now gives \([b/S]=[2R^-]\) in \(\mathbf Q^\times/\mathbf Q^{\times3}\), since \(-2v_qS\equiv v_qS\bmod3\) on the reversed primes and a rational sign is a cube. The ramified and split equalities give the claimed simultaneous local classes of \(R^-\).

At 3 a rational unit is a cube exactly in the residue classes \(\pm1\bmod9\). A noncube \([v]_3\) forces at least one reversed prime nontrivial in that group. Under the first stated condition it is neither \(p\) nor an inert prime. A split reversed prime can only occur at or above the bound proved in the preceding section. For the two-prime assertion only \(\ell\) can reverse. Finally in the indicated single-place exclusion, \([S]=[2p^{v_pS}\ell^a]\) globally up to a factor \(3^{v_3S}\); in its local 3-class one keeps that factor if \(3\nmid v_3S\). The hypothesis \([vS/(2p^{v_pS})]_3=1\) already forces \(3\mid v_3S\). It then says \([v]_3=[\ell^{-a}]_3\), distinct from both \([1]_3\) and \([\ell^a]_3\). This proves the exclusion.

## 非实三阶留数的有效性与复用范围

上面正边的留数是三阶非实角色，R251 Lemma 251.2 原陈述用六阶。这里确实可以复用其证明：取 \(\eta\) 切出的循环三次扩张 \(T/M\)，全部角色为 \(1,\eta,\bar\eta\)，导子都除 \(\mathfrak f_\eta\)。Thorner–Zaman, Theorem 3.1 的有效无零区至多含一个零；若有则是实角色的简单实零。因此 \(\eta,\bar\eta\) 在同一 \(c/\log(C_\eta(|t|+3)^2)\) 区域无零。

取 \(Q\ge\max(3,C_\eta)\)、\(r=c/(100\log(100Q))\)、\(z_0=1+2r\)。半径 \(4r\) 的圆盘完全在无零区；令 \(F(s)=\log L_M(s,\bar\eta)\) 取 Euler 分支。在圆心 \(|F(z_0)|\ll1+\log\log Q\)，圆盘上有效凸性给 \(\Re F\le u\log Q+O_u(1)\)（任固定 \(u>0\)）。Borel–Carathéodory 在半径 \(3r\) 内给
\[
 |F(1)|\le6u\log Q+O_u(1+\log\log Q).
\]
先把 \(u\) 取成所需 \(\gamma\) 的足够小倍数，得到有效
\(|L_M(1,\bar\eta)|\gg_\gamma Q^{-\gamma}\)。共同删除的有限 Euler 乘积与 zeta 密度仅损失 \(H^{o(1)}\)。这里从未调用变化实二次角色的 Siegel 下界。

root 已直接读 [Thorner–Zaman 原文 Theorem 3.1，印刷 p.1051](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf#page=15) 和 [R251 完整证明](R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md)。R2086 的固定六角格推导复用于各自真实模数 \(m=R,R_+,R_-\)：每一局部剩余域上的角色均非主，\(m=1\) 时完整固定小模数角色仍非主；在大导子不平衡时也保留各自阈值 \(Y_\chi=m^{1/2}H^\delta\)。其 [完整原源 §§2–4](../notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md) 证明共同删素后的式 (3)、尾式 (5)、\(L(1)\) 截断 (6)；本页两边卷积已重新计算，未重记原 R2086 的一般 \(K\ne M\) 结论。

本页所有界逐个真实 \(p^h\) 成立；不预设不同深度能选同一个 \(b\)、同一个反向集合或同一个 CM 差迹。其相等替代的后续辛型与两线性因子消费者须另以各自完整证明加入，不能由不相等支的界自动排掉相等支。

## 应用补充一：全局辛型与匹配二分域的原整数根

2026-12-07，Astra-serre-272e3495-20261206。**已证明。** 对本页同一 \(C\) 与同一个实际 \(A_b\)，每一个 \(G_{\mathbf Q}\)-同构 \(C[p^h]\to A_b[p^h]\) 的 Weil 乘子都是平方。原3处的同一好纤维给一个保 Weil 配对的局部同构，degree-one Frobenius 与外共轭使该局部模的中心化子仅为标量，所以这一符号对全部全局同构固定。

故每个反向三惯性素
\[
 q\ge5,\quad 3\nmid v_qS,\quad v_qb\equiv-v_qS\pmod3
\]
都满足 \(q\ne p\) 和 \((q/p)=+1\)。若 \(q\) 在 \(M\) 分裂，还必须 \(q\ge3p^{2h}/4\)。这把同一原全局同构的辛号加到已有的分裂大小条件上，不能在不同素处另选辛型。

等二分域时，前文的固定 \(F\in\{u+v,u-v\}\)、\([b/S]=[F]\) 进一步满足
\[
 v_2F\equiv1\pmod3,\qquad 3\mid v_3F,\qquad3\mid v_pF.
\]
当 \(w=v_2S\not\equiv2\bmod3\) 时，\(F\) 是二估值恰为一的那个因子；若又 \(3\nmid v_3S\) 或 \(3\nmid v_pS\)，必 \((3/uv)=+1\)。旧 \(p\equiv5\bmod12\) 已有该符号，新增的匹配消费者包含其余 \(p\equiv11\bmod12\) 行。

还有落到真正原整根 \(u=x^{p^h},v=y^{p^h}\) 的约束。去掉 \(F\) 的 \(2,3,p\) 部得正整数 \(B_F\)。若 \((B_F/p)=-1\)，则匹配迫一枚非二次剩余 \(q\) 在原 \(x+y\) 或 \(x-y\) 中恰以 \(3\bmod6\) 的估值出现。例如 \(p\equiv11\bmod12\)、\(u,v\equiv2\bmod3\)、\(v_2(u+v)=1\) 且 \(w\not\equiv2\bmod3\) 时，原 \(x+y\) 的奇部若为立方自由，等域支不可能，因而 R2114 的有效四次界适用。原 \(S,D\) 大小与极点数均不受限制。这里排的是准确匹配分支；余下非匹配且 \(R\) 任大的输入仍须处理。

完整源 [辛型与实际匹配二分域](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md)，commit `32e5162c5efec898ebb5258db77f9b991186d746`、blob `a458a2c8c868b43160b5eb7f4830526dd974ce8d`，root 全文独核。下文将源开头的 \(u,v>1\) 放宽为本页 \(u,v>0,\ u\ne v\)：四节均只用已有全层标记、3处精确同向、极点整幂和局部比较，不使用两点独立性；这些输入在前文已对包含 \(u=1\) 或 \(v=1\) 的参数证明。全部后续论证原样成立。

### 完整辛型和原根证明


Let \(p^h\) be an attained exceptional nonsplit-Cartan depth, with \(p>37\). Use the negative-square pole setting of [the two rational points](../notes/2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md). Thus \(M=\mathbf Q(\zeta_3)\) is the original Cartan field, \(p\equiv2\bmod3\), \(u,v>0\) are coprime, and \((uv,6)=1\). Put
\[
 S=u^2-v^2,\quad D=u^2+v^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
\]
Write \(w=v_2S\ge5\). By [the rational three-kernel result](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) there is a positive cube-free \(b\) and a \(G_{\mathbf Q}\)-module isomorphism \(C[p^h]\simeq A[p^h]\), where \(A:y^2=x^3+b^2\). All statements below concern this same \(A\). The original pole conditions give \(p^h\mid v_q(uv)\) and \(q\equiv\chi_{-3}(q)\bmod p^h\) at every \(q\mid uv\). In particular \(u=x^{p^h},v=y^{p^h}\) for positive coprime integers \(x,y\).

### 1. The local comparison at three determines the global symplectic type

The determinant of every \(G_{\mathbf Q}\)-isomorphism \(C[p^h]\to A[p^h]\), measured in symplectic bases, is a square in \((\mathbf Z/p^h)^\times\).

Set \(b'=S\sqrt{2D}\in\mathbf Q_3\). The square root exists since \(3\mid S\) and \(2D\equiv 4v^2\bmod3\). The comparison in [the cubic descent note, Section 3](../notes/2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md) gives \([b]_3=[b']_3\) in \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\). In particular \(A_{b'^2}:y^2=x^3+b'^2\) is isomorphic to \(A\) over \(\mathbf Q_3\). The isomorphism on \(p^h\)-torsion between \(C\) and \(A_{b'^2}\) used in that comparison preserves the Weil pairing. Indeed both curves have the same smooth special fibre over a common finite extension, with the same descent action. Specialization is an isometry for the prime-to-three Weil pairing, and the identification of the two special fibres is an isomorphism of elliptic curves sending origins to origins. Composing with the rational local isomorphism of the CM models gives a symplectic \(G_{\mathbf Q_3}\)-isomorphism.

To determine its centralizer modulo \(p\), take \(\lambda_0^2=\sqrt{-3}\) and \(L=M_3(\lambda_0)\), of residue field \(\mathbf F_3\). The reference \(A_1:y^2=x^3+1\) has good reduction \(Y^2=X^3-X\) there. Its degree-one Frobenius eigenvalues on the two CM lines have ratio \(-1\), by the count of four points over \(\mathbf F_3\). A cubic twist multiplies that ratio by a cube root of unity. Thus a lift of this Frobenius in \(G_L\) acts on \(A[p]\) by a nonscalar element in the nonsplit Cartan \(\mathbf F_{p^2}^\times\). Its centralizer is that Cartan. An element of \(G_{\mathbf Q_3}\setminus G_{M_3}\) exchanges the two CM lines, so the simultaneous centralizer consists of scalars. Every isomorphism restricted to this decomposition group consequently has the same symplectic type as the isomorphism constructed above. A unit which is a square modulo the odd prime \(p\) is a square modulo \(p^h\).

### 2. Every reversed cubic inertia prime is a quadratic residue

For \(q\ge5,\ 3\nmid v_qS\) put \(s_q=v_qS\). The matching exponents satisfy \(v_qb\equiv \pm s_q\bmod3\). Call the prime reversed if \(v_qb\equiv-s_q\bmod3\). The prime \(p\) cannot be reversed, by its actual local comparison. For every reversed \(q\) one has
\[
                           \left(\frac{q}{p}\right)=1.                    \tag{1}
\]
When \(q\) splits in \(M\), one also has \(q\ge 3p^{2h}/4\).

Indeed \(2D=4v^2+2S\) has a square root in \(\mathbf Q_q\) congruent to \(2v\bmod q\). Write \(b'_q=S\sqrt{2D}\). Over an extension containing \(\lambda^3=b'_q\), both \(C\) and \(A_{b_q'^2}\) reduce under \(x=\lambda^2X,\ y=\lambda^3Y\) to \(Y^2=X^3+1\), with the same descent action. The linear coefficient of the scaled \(C\) has positive valuation \(2s_q/3\). As in Section 1 this identifies their \(p^h\)-torsion symplectically over \(G_{\mathbf Q_q}\). On inertia the cubic twists by \(b\) and \(b'_q\) have opposite nontrivial characters on the specified CM line at a reversed prime. Thus a comparison between them exchanges the two CM lines.

If \(q\) splits, the ratio of the Frobenius eigenvalues of \(A_1\) is \(\pi/\bar\pi\) for an Eisenstein integer of norm \(q\). Both twisting characters have order dividing three. Exchanging the lines therefore gives \((\pi/\bar\pi)^3=1\bmod p^h\). The three roots of unity modulo \(p^h\mathcal O_M\) of order dividing three lift uniquely to \(\mu_3(M)\). Choose \(\epsilon\in\mu_6(M)\) so that \(\epsilon\pi\equiv\overline{\epsilon\pi}\bmod p^h\). If \(\epsilon\pi=X+Y\zeta_3\), then \(p^h\mid Y\) and \(Y\ne0\), since \(q\) is not a rational square. The norm is a nonzero square modulo \(p\) and is at least \(3Y^2/4\), proving both assertions for split \(q\).

If \(q\) is inert, use one symplectic identification over \(\overline{\mathbf Q}_q\) of each twist with \(A_1\), from its actual cube root. These identify the modules with the same \(\mathbf F_{p^2}\)-line modulo \(p\). Write \(\sigma(z)=z^p\). Arithmetic Frobenius on \(A_1[p]\) is \(c\sigma\) with \(N(c)=-q\bmod p\), by its trace zero and determinant \(q\). It acts on the two twists by \(c_1\sigma,c_2\sigma\), where \(c_i/c\in\mu_3\). The line-exchanging local comparison has the form \(a\sigma\), so \(a^{p-1}=c_1^p/c_2\), which belongs to \(c^{p-1}\mu_3\). Since \(3\mid(p+1)/2\), raising this relation to \((p+1)/2\) gives
\[
  \left(\frac{N(a)}p\right)=\left(\frac{N(c)}p\right)
                        =\left(\frac{-q}p\right).
\]
The determinant of \(\sigma\) is \(-1\). The symplectic type of this line-exchanging comparison is therefore \((q/p)\). Section 1 fixes it to \(+1\), proving (1).

### 3. Equality of the two genuine two-division fields

Suppose
\[
                        \mathbf Q(C[2])=\mathbf Q(A[2])
\]
and the common extension of \(M\) has degree three. There is an actual choice
\[
                 F\in\{u+v,u-v\}\quad\hbox{with}\quad[b/S]=[F]
                   \quad\hbox{in }\mathbf Q^\times/\mathbf Q^{\times3}. \tag{2}
\]
For either of the two signs of \(u-v\) this defines the same class. The choice does not vary with the place.

To verify (2), put \(U=u+v,\ V=u-v\) and \(z^3=U/V\). A root of the cubic for \(C[2]\) is \(-S(z+z^{-1})\), by \(S=UV\) and \(z^3+z^{-3}=2D/S\). Its splitting field over \(M\) is \(M(z)\) in the nontrivial case. For \(A\) the splitting field is \(M(\sqrt[3]b)\). Equality says \([b]=[U/V]^{\pm1}\) over \(M\) and also over \(\mathbf Q\), since the quadratic extension preserves injectivity on cubic classes. Dividing by \(S=UV\) gives \([F]=[V]\) or \([U]\).

One then has
\[
             v_2F\equiv1\bmod3,\qquad 3\mid v_3F,\qquad 3\mid v_pF.     \tag{3}
\]
For the first assertion, \(D/2=v^2+S/2\equiv v^2\bmod16\) since \(w\ge5\), so \(b'_2=S\sqrt{2D}\) is in \(\mathbf Q_2\) with valuation \(w+1\). The common good reduction used at 2 is \(Y^2+Y=X^3\) after \(\lambda^3=2b'_2,\ x=\lambda^2X,\ y=\lambda^3(Y+1/2)\). This is also the good model for \(A_{b_2'^2}\); for \(A\) replace \(b'_2\) by \(b\). Equivalently \(A_4:y^2=x^3+16\) is the good reference at 2. Over the unramified quadratic extension the cubic inertia characters in the comparison coincide or are inverse, with a trivial character on one side exactly when the other is trivial. Thus \(v_2 b+1\equiv\pm(w+2)\bmod3\). Subtracting \(w\) gives \(v_2 F\equiv 1\) or \(w\bmod3\). The two possible valuations are exactly 1 and \(w-1\). Their residues have only 1 in common with the allowed pair of residues. At 3, Section 1 gives \(v_3b\equiv v_3S\bmod3\). At \(p\) this follows from the actual good supersingular comparison in the rational three-kernel result.

In particular, when \(w\not\equiv2\bmod3\), \(F\) must be the factor of 2-adic valuation exactly one. The prime divisors 3 and \(p\) divide the same one of \(u+v,u-v\), since the pole conditions give
\[
                  u\equiv\chi_{-3}(u),\quad v\equiv\chi_{-3}(v)
                         \pmod {p^h}.
\]
If \(3\nmid v_3S\) or \(3\nmid v_pS\), (3) forces \(F\) to be the other factor. Consequently
\[
 \left.
 \begin{array}{c}
  w\not\equiv2\bmod3,\\
  3\nmid v_3S\ \text{or}\ 3\nmid v_pS
 \end{array}\right\}
 \quad\Longrightarrow\quad
                   \left(\frac{3}{uv}\right)=+1                       \tag{4}
\]
on the equal-field branch. Indeed the factor of 2-adic valuation one is \(u+v\) exactly when \(u,v\) agree modulo four. The factor prime to 3 is \(u+v\) exactly when \(u,v\) agree modulo three. Agreement of these two tests is \(\chi_{-4}(uv)\chi_{-3}(uv)=+1\). The earlier direct condition on \(p\equiv5\bmod12\) for the full negative-square locus already imposed this particular sign there. Formula (4) also covers \(p\equiv11\bmod12\) on the stated equal-field branch.

### 4. A necessary divisor of the original integer roots

At every \(q\ge5\) dividing \(F\) with \(3\nmid v_qF\), one has \(v_qS=v_qF\) since \((U,V)\mid2\). Equation (2) gives \(v_qb\equiv2v_qF\), so this \(q\) is reversed. In particular \(q\ne p\) and \((q/p)=1\). Write
\[
                 B_F=\frac{|F|}{2^{v_2F}3^{v_3F}p^{v_pF}} .
\]
If \((B_F/p)=-1\), there exists a prime \(q\ge5\), \(q\ne p\), with
\[
 \left(\frac qp\right)=-1,\qquad v_qF\equiv3\bmod6 .
\]
Moreover the same prime divides the original \(x+y\) or \(x-y\) with exactly that valuation, according as \(F=u+v\) or \(u-v\). Indeed \(x/y\bmod q\) has order dividing \(2p^h\). If that order is divisible by \(p\), then \(q\equiv1\bmod p\), which would make \(q\) a square modulo \(p\). Thus \(x/y\equiv-1\) for the plus factor and \(+1\) for the minus factor. The prime is odd and coprime to \(p\), so lifting the exponent gives the valuation equality.

For example, suppose \(p\equiv11\bmod12,\ u,v\equiv2\bmod3,\ v_2(u+v)=1\), and \(w\not\equiv2\bmod3\). Then \(F=u+v\), the numerator \(F/2\) is prime to \(6p\), and \(F/2\equiv-1\bmod p\). A matching of the two two-division fields forces an odd prime occurring to exponent \(3\bmod6\) in \(x+y\). The same conclusion holds with \(w\) unrestricted if instead \(3\nmid v_3S\) or \(3\nmid v_pS\). Thus a square-free or cube-free odd part of \(x+y\) excludes the matched field in this case even when both contact products and the number of split poles are unbounded. If the two-division fields differ, the estimates for that separate case must be applied to their genuine characters. None of the arguments here asserts a bound on \(p\) merely from the absence of a match.


## 应用补充二：两个线性因子各自的活动素与全二估值

沿用本条同一原模型，令 \(U=u+v,V=u-v\)。对于每个原异常 \(p>37\)，\(U,V\) **各自**至少有一个 \(q\ge5\) 的估值不是三的倍数。两素因 \((U,V)\mid2\) 而不同。因此任一因子在 \(6\) 外为带号立方，或整个 \(S\) 至多有一枚这样的活动素，就排除这条原曲线的全部 \(p>37\)。这里 \(u,v\) 可一边为一，不限极点数或 \(2,3\) 处估值；用的仍是同一原 \(C\)，没有把其反射不变量当成另一条异常曲线。

原模 \(p\) 外 Cartan 迹在固定 \(5,11,17\) 逐一迫 \(u/v=\pm1\)。两个实际 BVY 方程分别是 \(x^{p^h}\pm y^{p^h}=C_0z^3\)，\(C_0\mid36\) 立方自由。各自真正的 Frey 曲线在三个辅助素都好且迹零，故恰接入R2106第一份**已执行**层 \(972\) 证书的 \(d=-3\) 行。其全部35共轭轨和九个CM零轨已在R2106通过精确Sturm界识别，无新扫描或新层空间。BVY原刊Corollary 3.3、Lemma 3.4给新层，Proposition 4.3以 \(2\) 在 \(M\) 惰排CM残余；低指数例外均不在 \(p>37\)。[BVY原刊，§§3–4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/02082230C74B8B61E7F5916E85643E76/S0010437X04000983a.pdf/ternary_diophantine_equations_of_signature_p_p_3.pdf#page=7)

在本条等二分域替代中，固定 \(W\in\{U,V\}\) 的活动素全部反向，另一因子全部正向；因而两方向均确实非空。如果仅 \(p,\ell\) 活动，两素必分居两因子，匹配时 \(\ell\) 必为反向；非匹配仍有 \(p^{2h}\ll_\epsilon(10+p\ell)^{1/2+\epsilon}\)。当 \(\ell\) 裂于 \(M\) 时，这迫充分大 \(p\) 上一致于 \(h\) 的 \(\ell\ge3p^{2h}/4\)，而没有排掉满足增长的两素分支。

此外 \(p\equiv5,11\pmod{24}\) 时，全局正辛号排掉二处反向惯性，故**每个** \(w=v_2S\ge5\) 都有 \(v_2b\equiv w+1\pmod3\)。于是本条原先在 \(w\equiv1\pmod3\) 得到的 \([b/S]=[2R^-]\)、三处以及所有小分裂接触的完整单位类约束，在这两剩余类的全部 \(w\) 仍成立。其他两个 \(p\equiv2\pmod3\) 剩余类没有被删去反向可能性。

固定源为提交 `02cbe19ac158d1162899297a3d8303fe39972c8a`、blob `ff6ca89f035c80faf26ba11ea85fb7c072eac2c8`，[完整note](../notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md)。root按该提交全文读取，独立V8执行相同有限谓词得到 \(q=5,11,17\) 的允许比分别 \(\{1,4\},\{1,10\},\{1,16\}\)，参考曲线三迹皆零，并复核两项幂的互素、单位边界、972准确新层、全二位正辛号和一致于 \(h\) 的指数比较。\(w\equiv1\pmod3,3\mid v_3S\) 的旧单素 \(C=1,2\) BVY子支不另计新增。

### 完整两个因子及二位证明


Let \(u,v\) be distinct coprime positive integers with \((uv,6)=1\), and put
\[
 U=u+v,\quad V=u-v,\quad S=UV,\quad D=u^2+v^2,\quad
 J=-432S^2/(uv)^2,\quad M=\mathbf Q(\sqrt{-3}).
\]
Suppose a rational non-CM curve of this invariant has a nonsplit Cartan normalizer exception at \(p>37\), at depth \(h\ge1\). Use the actual model \(C:y^2=x^3-3S^2x+2DS^2\). Its Cartan field is \(M\), \(p\equiv2\bmod3\), and the poles give \(u=x^{p^h},v=y^{p^h}\) with positive coprime integers \(x,y\). The rational three-kernel comparison gives a positive cubefree \(b\) and a genuine isomorphism \(C[p^h]\simeq A[p^h]\) for \(A:y^2=x^3+b^2\). [Original models and rational three-kernel](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md).

**Theorem.** Each of the two integers \(U,V\) has a prime \(q\ge5\) with \(3\nmid v_q(U)\), respectively \(3\nmid v_q(V)\). The primes are distinct. In particular if either linear factor is a signed cube outside two and three, all primes \(p>37\) are surjective on the original rational curve. The same conclusion holds if \(S\) has at most one such prime. These conclusions allow any number of poles and arbitrary exponents at two and three.

The earlier alternatives for the two contacts of the square-\(c_4\) parameter concern \(S=u^2-v^2\) and \(D=u^2+v^2\). The assertion here locates separate primes inside the factorization of \(S\). In the single-prime subcase \(v_2S\equiv1\bmod3,\ 3\mid v_3S\), the equation with cubic coefficient 1 or 2 was already excluded by BVY Theorem 8.1, as observed in the [cubic descent note](../notes/2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md). For the unrestricted exponents the coefficient can be a cubefree divisor of 36. [R2106](../results/R2106-either-cubic-contact-and-all-integral-j-on-the-square-c4-locus.md).

### The two actual power equations

The primes \(5,11,17\) are inert in \(M\) and cannot divide \(uv\) by the original pole congruences. In each \(\mathbf F_q\) set \(r=u/v\), \(s=r^2-1\) and \(d=r^2+1\). If \(s\ne0\), the original equation has good reduction and scales by \(x_{\rm orig}=v^2 X,\ y_{\rm orig}=v^3Y\) to
\[
                       Y^2=X^3-3s^2X+2d s^2 .
\]
An outside-Cartan Frobenius has trace zero modulo \(p\), hence integer trace zero by Hasse. If \(s=0\), keep the parameter without making a good-reduction assertion. Testing these conditions yields, in the order \(q=5,11,17\), exactly \(\{1,4\},\{1,10\},\{1,16\}\). Thus \(u/v=\pm1\) at all three actual places. The following fixed computation also checks the reference auxiliary trace.

~~~python
for q in (5, 11, 17):
    squares = {i*i % q for i in range(1, q)}
    def symbol(a):
        a %= q
        return 0 if a == 0 else (1 if a in squares else -1)
    good = []
    for r in range(1, q):
        s, d = r*r-1, r*r+1
        trace = -sum(symbol(X**3-3*s*s*X+2*d*s*s) for X in range(q))
        if s % q == 0 or trace == 0:
            good.append(r)
    ref = -sum(symbol((3*X+(q+1)//2)**2+4*X**3) for X in range(q))
    assert good == [1, q-1] and ref == 0
~~~

If the universal assertion fails, write \(F=u+\epsilon v=C_0z^3\) for \(\epsilon=\pm1\), signed integer \(z\) and positive cubefree \(C_0\mid36\). This gives the primitive BVY equation \(a^p+b_0^p=C_0z^3\), with \(a=x^{p^{h-1}},\ b_0=\epsilon y^{p^{h-1}}\). Its three terms are pairwise coprime, \(p\nmid C_0\), and \(|ab_0|>1\) because \(u\ne v\). Simultaneous negation and term exchange give the prescribed normalization at 3. BVY Corollary 3.3 and Lemma 3.4 give the same \(\Gamma_0(N)\) new spaces of weight two with trivial character and \(N\mid4\cdot3^5=972\) as in R2106. This uses the actual Frey curve
\[
                 Y^2+3C_0zXY+C_0^2 b_0^pY=X^3 .
\]
At each of the three test primes its reduction is good since \(q\nmid6uvC_0\). If \(q\mid F\), then \(q\mid z\); the reduced equation is \(Y^2+kY=X^3\) with \(k\ne0\) and has trace zero, since cubing permutes \(\mathbf F_q\). If \(q\nmid F\), the two original summands are equal and nonzero in the residue field. After scaling by the unit \(C_0z\) the third coefficient is \(b_0^p/(C_0 z^3)=1/2\), giving \(Y^2+3XY+Y/2=X^3\). The fixed computation above gives zero at each \(q\). These two computations allow the term exchange and simultaneous sign normalization of BVY without a change in the list of traces. [BVY, §§2–4](https://doi.org/10.1112/S0010437X04000983).

Consequently the three Hecke eigenvalues at 5, 11 and 17 of the true residual newform must all vanish at the same prime above \(p\). This is exactly the \(d=-3\) row of the first [executed 972 certificate](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md). Its 35 orbits include all nonrational forms. All its nonzero eigenvalue-norm gcds have prime factors at most five. In that row the nine zero orbits are identified through their exact Sturm bounds with elliptic curves of invariant zero and CM by \(M\). For a primitive solution with \(|ab_0|>1\), BVY Proposition 4.3 excludes every one of these residual CM transfers: 2 is inert in \(M\) and \(p>37\). This proves the theorem. Since \((U,V)\mid2\), their active prime sets are disjoint.

### Consequences for a matched two-division field

Put \(R=\prod_{q\ge5,\,3\nmid v_q S}q\). If the two genuine two-division fields of \(A,C\) agree, the [matched-field comparison](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) supplies one fixed \(W\in\{U,V\}\) such that \([b/S]=[W]\). Here brackets denote a rational cube class. Every active prime of \(W\) is reversed, in the sense \(v_q b=-v_q S\bmod3\), whereas every active prime of the other factor is forward. The theorem proves that both directions actually occur on this branch. A reversed prime is distinct from \(p\), is a quadratic residue modulo \(p\), and if split in \(M\) satisfies \(q\ge3p^{2h}/4\). All conditions refer to that one prime. In particular if there is no active prime having these properties, the fields differ and the [effective fourth-power bound](../notes/2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md) gives \(p^{2h}\ll_\epsilon(10+R)^{1/2+\epsilon}\).

If \(p\) and \(\ell\) are the only two active primes, they necessarily divide different factors. On the matching branch \(\ell\) is the reversed prime. On the other branch the effective bound reads \(p^{2h}\ll_\epsilon(10+p\ell)^{1/2+\epsilon}\). For example, if \(\ell\) splits in \(M\), these two alternatives give \(\ell\ge3p^{2h}/4\) for all sufficiently large \(p\), uniformly in \(h\): if \(\ell<3p^{2h}/4\), the estimate in the nonmatching case contradicts \(p^{2h}\ll p^{(2h+1)(1/2+\epsilon)}\) on taking \(\epsilon<1/6\). If \((\ell/p)=-1\), the matching case is impossible and the fourth-power bound applies. These statements leave the two-prime case possible when its actual bounds are met.

### The positive dyadic orientation for every valuation when 2 is a quadratic nonresidue

Write \(w=v_2S\); the original local table gives \(w\ge5\). In the original full-depth comparison the symplectic type of any global isomorphism is positive, by the degree-one triadic Frobenius in the [symplectic-type proof, §1](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md). If \(p\equiv5\) or \(11\bmod24\), then at every such \(w\)
\[
                             v_2 b\equiv w+1\bmod3.                    \tag{1}
\]
Indeed \(D/2=v^2+S/2\equiv v^2\bmod16\); take \(b'=2S\sqrt{D/2}\in\mathbf Q_2\). Apply \(x_{\rm orig}=\lambda^2X,\ y_{\rm orig}=\lambda^3(Y+1/2)\), \(\lambda^3=2b'\), to both \(C\) and \(A_{b'^2}\). The second gives \(Y^2+Y=X^3\). The sole extra coefficient in the first is \(-3S^2/\lambda^4\), of valuation \((2w-8)/3>0\). The models have the same smooth special fibre, origin, and descent action. Their prime-to-two torsion identification preserves the Weil pairing.

Use \(A_{4^2}:y^2=x^3+16\) as good dyadic reference. It scales to \(Y^2+Y=X^3\) over \(\mathbf Q_2\), with three points over \(\mathbf F_2\). The cubic twists giving \(A_{b^2},A_{b'^2}\) are labelled by \([b/4]\) and \([b'/4]\). Rational dyadic units are cubes. If one character is trivial on inertia then both are; otherwise their common local representation identifies their inertia characters either directly or inversely. In the inverse case, using the symplectic identifications with the good reference over the algebraic closure, this isomorphism modulo \(p\) is \(a\sigma\) on the nonsplit CM line, where \(\sigma(z)=z^p\). On the reference an arithmetic Frobenius is \(c\sigma\) with \(N(c)=-2\bmod p\). The two cubic twists multiply \(c\) by elements of \(\mu_3\), so the intertwining equation gives \(a^{p-1}\in c^{p-1}\mu_3\). Since \(3\mid(p+1)/2\), this gives \((N(a)/p)=(-2/p)\). The determinant of \(\sigma\) is \(-1\); the symplectic type in this inverse case would be \((2/p)=-1\), contrary to the global type. Thus the local orientations agree, giving (1).

Let \(R^-=\prod_{q\ge5,\ v_q b=-v_q S\not\equiv0\ (3)}q^{v_q S}\). The fixed orientation at \(p\), and the triadic and split-prime comparisons in the fourth-power bound, now give \([b/S]=[2R^-]\) for both congruence classes of \(p\) **at every \(w\ge5\)**. Therefore \([R^-]_q=[v]_q\) at each split \(q\mid S\) with \(q<3p^{2h}/4\), including \(7,13,37\). At 3 one has \([2R^-]_3=[\sqrt{2D}]_3\), and \([R^-]_3=[v]_3\) if \(v_3S\ge2\). In particular when \(p,\ell\) are the only active primes and the fields match, the unique nonempty reversed product is \(\ell^{v_\ell S}\), so it must meet all of these cube-class constraints simultaneously. The other inert prime progressions retain the unrestricted two-orientation table when the dyadic character is nontrivial.


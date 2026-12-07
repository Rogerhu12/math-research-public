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



## 应用补充三：匹配曲线的两个真二 Selmer 类与同号配对

2026-12-07，Astra-serre-272e3495-20261206。**已证明。** 原曲线的两个具体点在同一个纯三次二分域给 \(\xi_\pm=z^2\pm z+1\)。以下支付每个类的真实局部 Kummer 条件：平方端点且 \(w\ge6\) 时两种匹配方向均成立，\(W=U\) 时还包括 \(w=5\)。这不从二挠表示同构直接推出 Selmer 条件；二处列出了曲线上的实际局部点。

若这些类被逐个检测且独立，在 \(w\ge8\) 时还有同一普通三次类群的两个独立二次号。平方端点的有效检测例子是 \(u,v\) 两边各有一处 \((3/q)=-1\) 的极点。一般参数下 \(D\) 的 \(5\bmod8\) 素因子检测仍正确，但在平方端点时 \(D=a^4+b^4\) 的奇因子全为 \(1\bmod8\)，故那个旧例在此为空，已撤，不作新覆盖。

在同一个正 Mordell 比较曲线上，两类的 Cassels–Tate 配对恒为零。于是秩零且有限 \(\Sha\) 时，这个独立平面迫 \(16\mid\#\Sha[2^\infty]\)；若同时已有实际 \(p\)-主类阶 \(p^e\)，则 \(16p^{2e}\mid\#\Sha\)。当整个二 Selmer 群维数为二时，两类都提升到四 Selmer；维数为三时至少一个独立类提升。本结论没有把非零 Selmer 类改称有理点，没有从同号配对零声称矛盾。

实际上平方端点的 \(W=V\) 正曲线上有下文的点 \((-1,2\sqrt{uv}/V)\)，其二下降类是已证非平的 \(\xi_+\xi_-\)。该曲线没有有理二挠，故任何有理挠点都可被二整除；这个点因此非挠。故秩零的实际正比较若匹配，必在 \(W=U\) 方向，以上全 \(w\ge5\) 的二 Selmer/配对结论可用。要消去此方向仍须实际秩或 \(\Sha\) 阶的额外输入；这里不限制 \(R\) 或支撑大小来伪造全称。

完整源一 [两个个别下降类](../notes/2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md)，commit `3e7042fb178ecb888e6f4d3fe9bdd68c6ec43b23`，blob `160c54653a7f23655c9920c5fe35dc9f7672b6c6`；源二 [同号 Cassels–Tate 配对](../notes/2026-12-07-the-cassels-tate-pairing-of-the-two-matched-cubic-field-classes.md)，commit `dbccb2f4eaffeaed24c791b7679a8e9b28a0646f`，blob `9649261e7f43d43a86529e71e438ea90706756fb`。root 全文核两源、二处 \(w=5,6,7,8\) 的真点及平方类、四次协变式的每个系数和七处小素残值。Fisher Theorem 3.1 / Remark 3.2(v) 及 Cremona–Fisher Theorem 11 / 13 原文直接核，尤其 \(I=0\) 的真等价没有略过。以下保留完整证明。

### 完整证明

Let \(u,v\) be distinct coprime positive integers prime to \(6\); put \(S=u^2-v^2,D=u^2+v^2,U=u+v,V=u-v\). In the original exceptional setting \(J=-432S^2/(uv)^2,\ w=v_2 S\ge5\), and \(t=U/V\) is not a rational cube. Write \(z^3=t,\ F=\mathbf Q(z)\) and \(C:y^2=x^3-3S^2x+2DS^2\). Its points \(P_+=(S,2vS)\) and \(P_-=(-S,2uS)\) have full two-descent classes
\[
         \xi_+=z^2+z+1,\qquad \xi_-=z^2-z+1
                       \quad\text{in }F^\times/F^{\times2}.                 \tag{1}
\]
Indeed the abscissa of a two-point is \(e=-S(z+z^{-1})\), and \(S/z=V^2z^2\). The odd-degree polynomial descent \(P\mapsto x(P)-e\) has kernel \(2C(\mathbf Q)\), also after any extension using the full étale cubic algebra. The global sign of the square root is irrelevant. See [Schaefer, *2-Descent on the Jacobians of Hyperelliptic Curves*](https://www.sciencedirect.com/science/article/pii/S0022314X8571044X).

The [sum-of-points calculation, §§5–7](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) proves that \(\xi_+\xi_-\ne1\) **for all the stated parameters**. It also identifies its quadratic extension with the block-interchange extension in the first escaping dyadic \(S_4\), whose relative discriminant has norm \(\operatorname{sf}(uv)^2\). Here \(\operatorname{sf}\) denotes positive square-free part. We use that result for the sum, and distinguish what each of the two individual points supplies.

### Detecting the individual classes

Any of the following certifies \(\xi_+\ne1\). Interchange \(u,v\) for the assertion about \(\xi_-\).

* A prime occurring in \(v\) to odd exponent.
* A prime \(q\mid v\) with \((3/q)=-1\).
* A prime \(q\mid u\) congruent to \(7\) or \(13\bmod24\).
* A prime \(q\mid D\) congruent to \(5\bmod8\). This same prime certifies **both** individual classes.

The first assertion follows directly from the odd valuations computed below. For the second, at \(q\mid v\) the equation is minimal multiplicative with double root \(S\bmod q\), and the tangent cone has splitting character \((3/q)\). Its geometric component group is cyclic of order \(2v_q(v)\), with Frobenius acting as \(-1\) in the nonsplit case. The rational component group has order two; since \(P_+\) specializes to the node, its nonzero component cannot be twice another rational component.

For the third assertion write \(T=u/v\). If \(P_+\) has a half over \(\mathbf Q_q\), the tangent at that half meets \(-P_+\); its finite slope \(m\), with \(k=m/v\), satisfies
\[
         (k^2-3(T^2-1))^2=16k(T^2-1).
\]
Put \(s=(k^2-3(T^2-1))/(4k)\), permissible since \(k=0\) would give \(S=0\). Then \(k=3s^2+4s\) and \(T^2=(s+1)^2(3s^2-2s+1)\). As \(q\ge5\) and \(q\mid T\), the leading term forces \(s\in\mathbf Z_q\). If \(s\equiv-1\bmod q\), the square \( (T/(s+1))^2\) has residue \(6\); the rational value \(s=-1\) gives \(T=0\) and is excluded. Otherwise \(3s^2-2s+1\) vanishes modulo \(q\), forcing \(-8\) to be a square. Both alternatives fail in the two stated congruence classes. This argument also detects a class at certain split multiplicative poles.

Finally for \(q\mid D,\ q\equiv5\bmod8\), \(t^2\equiv-1\bmod q\); \(-t\) is a simple root of \(X^3-t\) modulo \(q\). Use this one degree-one place of \(F\). The two residues of (1) are \(z\) and \(-z\), both nonsquares since \(z\) has order four and \(q\equiv5\bmod8\). Whenever both classes are individually detected, they are independent: their product was proved nontrivial over \(F\). This last step does not assert that the two local characters at a single witness are independent.

### Relative discriminants and ordinary class groups

For every \(q\mid v\), the place with \(z\equiv1\) has \(\xi_+\) a unit. On the remaining places, of total residue degree two, \(v_{\mathfrak q}(\xi_+)=v_q(v)\), by \((z-1)\xi_+=2v/V\). The cubic algebra is unramified at \(q\) and \(\xi_-\) is a unit throughout. For \(q\mid u\) interchange the roles and use \(z=-1\). At places over \(S\), including all places above three, \(z\) or \(z^{-1}\) is in the maximal ideal; after dividing by a square each \(\xi_\pm\) is congruent to one and hence is a local square at odd characteristic. At all other odd places the classes are units. At infinity both quadratics in (1) are positive.

At two the change \(z\mapsto z^{-1}\) preserves each square class. Take \(v_2(z)=(w-2)/3>0\) with \(v_2(2)=1\) on every completion. When \(w\ge8\), the individual units lie in \(1+4\mathcal O\). Such a square root yields at most an unramified quadratic extension, by the étale equation \(Y^2+Y=(\xi_\pm-1)/4\). Thus, for each nontrivial individual class at \(w\ge8\),
\[
 N\mathfrak d_{F(\sqrt{\xi_+})/F}=\operatorname{sf}(v)^2,\qquad
 N\mathfrak d_{F(\sqrt{\xi_-})/F}=\operatorname{sf}(u)^2.                 \tag{2}
\]
In particular if both coordinates are squares and both individual classes are detected, then the ordinary class group of \(F\) has two independent quadratic characters. For example, a nonsplit multiplicative pole on each side, one dividing \(u\) and another dividing \(v\), detects the two classes by the component calculations above. For the displayed representative these are poles with \((3/q)=-1\). The separate test using a \(5\bmod8\) divisor of \(D\) applies to general parameters only. Indeed when \(u=a^2,v=b^2\), every odd \(q\mid D=a^4+b^4\) has \((a/b)^4=-1\bmod q\), whence \(8\mid q-1\). The field here is the cubic field of a nonzero two-point, not the separate cubic resolvent of the three-division partition. Formula (2) is an arithmetic property of the parameters when its stated hypotheses hold; by itself it is not a new exceptional-prime exclusion.

### Transfer to the actual CM two-Selmer group

Suppose an original full-depth comparison \(C[p^h]\simeq A[p^h]\) is attained on \(A:y^2=x^3+b^2\), \(b>0\) cube-free, as in the [marked comparison](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md). In this section assume its actual two-division field equals that of \(C\). Then \([b]=[t]^{\pm1}\) in rational cube classes. Identify the étale cubic algebra of \(A\) with \(F\) using its real root and hence identify their norm-square cohomology groups. For every \(w\ge6\), if \(v\) is a square then \(\xi_+\in\operatorname{Sel}_2(A/\mathbf Q)\); if \(u\) is a square then \(\xi_-\in\operatorname{Sel}_2(A/\mathbf Q)\). At every \(w\ge5\) both coordinates square suffice for their nontrivial product to belong to \(\operatorname{Sel}_2(A/\mathbf Q)\).

At odd primes dividing \(6b\) each indicated class is already a local square: the odd divisors of \(b\) divide \(3S\). At every other odd prime \(A\) has good reduction and the Kummer image for 2 is the unramified subgroup. The above valuations are even under the claimed square-coordinate assumptions. Here one may use the split injection \(A[2]\to\operatorname{Res}_{F/\mathbf Q}\mu_2\) and the same split norm at each local place. Every real condition is trivial by positivity. It remains to check the true dyadic Kummer image; the residue characteristic is two.

For \(w>5\), \(\xi_+\xi_-\in1+z^2\mathcal O\) at normalized positive \(z\), and \(v_2(z^2)>2\). The product is a local square. For \(w\ge9\) each individual class is a square for the same reason. For \(w=5,8\), \(3\mid w-2\); rational dyadic units are cubes, so the matched \(b\) is a dyadic cube and \(F\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_4\), where \(\mathbf Q_4\) denotes the unramified quadratic completion. On the identified curve \(A_1:y^2=x^3+1\), the genuine point \(x=4,\ y=\sqrt{65}\) gives \(5\) and \(4+\zeta_3\). The latter is a square times \(1+4\zeta_3^2\) and generates the unramified quadratic extension of \(\mathbf Q_4\), since \(\mathrm{Tr}_{\mathbf F_4/\mathbf F_2}(\bar\zeta_3^2)=1\). The former gives the unramified quadratic extension of \(\mathbf Q_2\). These are the sole possible simultaneous nontrivial unramified components of a norm-square class: norm of the unramified unit class of \(\mathbf Q_4\) is the nontrivial unramified unit class of \(\mathbf Q_2\), as can also be checked on these representatives. The product at \(w=5\) and the individual classes at \(w=8\) lie in this image.

For \(w=6,7\) let \(\pi^3=2\) and \(L=\mathbf Q_2(\pi)=F\otimes\mathbf Q_2\). The normalized positive \(z\) is \(\pi^{w-2}a\) for \(a\in\mathbf Z_2^\times\). Write \(U_i=1+\pi^i\mathcal O_L\). At \(w=7\) each \(\xi_\pm\) is in \(U_5\) with nonzero image in \(U_5/U_6\). At \(w=6\), dividing each by \((1+\pi^2)^2=1+\pi^4+\pi^5\) gives the same assertion. Their norms are squares. There is at most one nontrivial norm-square square class of this form: \(U_7\) consists of squares, \(U_5/U_6\) has order two, and the sole nontrivial class from \(U_6\) is the unramified unit class of \(5=1+\pi^6\), whose norm \(5^3\) is not a square. The nonzero grade-five elements cannot be squares, since a unit congruent to \(1\) modulo \(\pi\) with initial increment of valuation \(1\) or \(2\) has square of initial increment valuation \(2\) or \(4\), and an increment of valuation at least \(3\) squares into \(U_6\).

Here the matching condition gives \(v_2 b\equiv\pm(w-2)\bmod3\), and the original marked local comparison gives \(v_2b+1\equiv\pm(w+2)\bmod3\). Their intersection forces \(v_2b=1\) at \(w=6\) and \(v_2b=2\) at \(w=7\). At \(w=6\) use the dyadically isomorphic \(y^2=x^3+4\) and its point \(x=5,\ y=\sqrt{129}\); its square class \(5+\pi^2\) divided by \((1+\pi+\pi^2)^2=5+\pi^2+\pi^5+\pi^7\) has nonzero grade five. At \(w=7\) the corresponding point on \(y^2=x^3+16\) has \(x=1,\ y=\sqrt{17}\); its class \(1+\pi^4\) divided by \((1+\pi^2)^2\) again has nonzero grade five. These true points supply the required norm-square class in both completions. This completes the local transfer rather than inferring it merely from isomorphic two-torsion.

Consequently, when \(u,v\) are squares, \(w\ge6\), and the tests above detect both points, every matched comparison has \(\dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)\ge2\). If this Selmer dimension is at most one for a genuine candidate \(A\) with the marked local data, that candidate cannot have matched two-division; for an attained comparison the [fourth-power bound](../notes/2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md) then applies. In analytic rank zero or one, the matching condition and the two independent classes force \(4\mid\#\Sha(A/\mathbf Q)[2^\infty]\): finiteness and equality of algebraic and analytic rank in these two cases, trivial \(A[2](\mathbf Q)\), and the alternating Cassels pairing give the assertion. Selmer dimension alone does not produce points on the comparison curve.

### 同一正曲线上的配对完整计算

### 完整证明

Let \(u=A^2,\ v=B^2\) be distinct coprime positive squares prime to \(6\). Write \(U=u+v,\ V=u-v,\ S=UV,\ w=v_2(S)\). Assume \(w\ge5\) and \(z^3=U/V\) defines the cubic field \(F=\mathbf Q(z)\). The original negative-square-pole curve \(C:y^2=x^3-3S^2x+2(u^2+v^2)S^2\) has two descent classes
\[
 \xi_+=z^2+z+1,\qquad \xi_-=z^2-z+1
 \quad\text{in }F^\times/F^{\times2}.
\]
Suppose the positive Mordell comparison has the same two-division field. The marked alternatives \(W=U,V\) give respectively the actual \(\mathbf Q\)-isomorphism classes
\[
 E_U:y^2=x^3+(V/U)^2,\qquad E_V:y^2=x^3+(U/V)^2.
\]
Cube-class representatives give these isomorphisms by rational changes of variables. For whichever \(W\) occurs, suppose both \(\xi_\pm\) lie in \(\operatorname{Sel}_2(E_W/\mathbf Q)\) under the real-root identification of the two cubic algebras. The original comparison supplies this hypothesis for both targets when \(w\ge6\). On the positive target \(E_U\) it also holds for **every** original square-coordinate case with \(w=5\), by the explicit dyadic calculation below.

**The pairing of \(\xi_+\) and \(\xi_-\) on \(E_W\) vanishes for either marked alternative.** In particular, when their span is two-dimensional and \(\operatorname{rank}E_U(\mathbf Q)=0\) with finite Tate–Shafarevich group, \(16\mid\#\Sha(E_U/\mathbf Q)\). If \(\dim\operatorname{Sel}_2(E_U/\mathbf Q)=2\), both classes lift to \(\operatorname{Sel}_4(E_U/\mathbf Q)\). The latter assertion requires that the indicated two classes span the entire 2-Selmer group. The positive target in the \(U\) case and its negative quadratic twist have separate groups of rational points throughout the calculation.

For the local transfer, the independence tests, and the marking, see [the two individual classes](../notes/2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md) and [the original symplectic comparison](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md).

### The individual classes on the positive target at depth five

The two-individual-classes result cited above proves all the local conditions away from two at \(w=5\). The remaining condition on \(E_U\) depends on the identified two-torsion point. Put \(r=1/z\). Since \(A,B\) are odd, \(v_2U=1\), \(v_2V=4\), and \(V/U=r_0^3\) for \(r_0=2a\in2\mathbf Z_2^\times\). The cube root of its unit part exists in \(\mathbf Q_2\). Let \(\omega^2+\omega+1=0\) in the unramified quadratic completion \(\mathbf Q_4\). In \(F\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_4\) take the two embeddings \(r\mapsto r_0,\omega r_0\). The two-torsion abscissa on \(E_U\) is \(-r^2\). After the rational scaling \((x,y)\mapsto (x/r_0^2,y/r_0^3)\) to \(A_1:y^2=x^3+1\), the two abscissae are \(-1,-\omega^2\). The true points \(T=(-1,0)\) and \(Q=(4,\sqrt{65})\) on \(A_1(\mathbf Q_2)\) have Kummer values
\[
   (3,\omega^2-1),\qquad (5,4+\omega^2).
\]

Multiplication by \(r^2\) replaces \(\xi_+\) by \(1+r+r^2\) in its square class. If \(a\equiv1\bmod4\), its two residues modulo \(8\) are \(7,\ 5+6\omega\). The first is the product of the two first Kummer values modulo squares. In the second component
\[
 5+6\omega\equiv(1+2\omega)^2(\omega^2-1)(4+\omega^2)\pmod8 .
\]
If \(a\equiv3\bmod4\) the residues are \(3,\ 5+2\omega\), and
\[
 5+2\omega\equiv(2+\omega)^2(\omega^2-1)\pmod8 .
\]
Every element of \(1+8\mathcal O\) is a square over these unramified dyadic fields by Hensel's lemma. Thus \(\xi_+\) is represented by \(T+Q\) in the first case and by \(T\) in the second. Replacing \(a\) by \(-a\) gives \(\xi_-\). This establishes the required two individual local conditions at \(w=5\) on \(E_U\). The choice of the second abscissa in this argument uses its specific cubic twist.

### The two positive targets

For \(W=V\), the point \((-1,2AB/V)\) belongs to \(E_V(\mathbf Q)\). At the two-torsion abscissa \(-z^2\) its Kummer class is \(z^2-1\). Since
\[
  (z^2-1)\xi_+\xi_-=z^6-1=4uv/V^2,
\]
the sum of the two Selmer classes comes from \(E_V(\mathbf Q)\). Alternation and the vanishing on global points give the assertion.

For \(W=U\) put \(L=V/U,\ r=1/z\), so \(r^3=L\). On \(E_U^{(-1)}:y^2=x^3-L^2\) there is a rational point \(Q_0=(1,2AB/U)\). On the distinct twist \(E_U^{(d)}:y^2=x^3+d^3L^2\) for \(d=2U\) there are rational points
\[
 Q_+=(-2V,4VB),\qquad Q_-=(2V,4VA).
\]
These three points give rational binary quartics for the classes on \(E_U\). For \(Q=(x_Q,y_Q)\) on the \(d\)-twist write
\[
 g_{d,Q}(X,Y)=\frac{X^4-6x_QX^2Y^2-8y_QXY^3-3x_Q^2Y^4}{d}.
 \tag{1}
\]
Use \(g_+,g_-\) for \(d=2U\) and \(g_0\) for \(d=-1\). Direct substitution gives \(I=0\), \(J=1728(x_Q^3-y_Q^2)/d^3=-1728L^2\). Thus their Jacobian in Fisher's normalization has coefficient \(-27J=6^6 L^2\) and is isomorphic to the positive \(E_U\) via the scale \(6\). The three-points construction also follows from [the two Mordell sections](../notes/2026-12-07-two-independent-mordell-sections-and-the-fixed-pole-division-point.md).

Take \(\varphi=12r^2\), so that \(\varphi^3+J=0\). The cubic invariant of (1) is \(16(x_Q/d^2+r^2/d)\). Its three values are
\[
 Z_+=8V(z-1)/U^2,\qquad Z_-=8V(z+1)/U^2,\qquad
 Z_0=16(z^2-1)/z^2.
\]
In particular \(2V(z-1)\xi_+=4v\) and \(2V(z+1)\xi_-=4u\). These equalities identify the two invariants with the required classes and \(Z_0\) with their product. They also verify all three local-solubility hypotheses for (1). Indeed the 2-Selmer classes already have everywhere soluble quartic representatives with the same invariants. The cubic-invariant criterion gives proper equivalence over \(\mathbf Q\), including the case \(I=0\). The point-to-cubic map is compatible with \(x-e\) under the same scale \(6\). See [Fisher, Lemma 2.1 and §2](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=2) and [Cremona–Fisher, Theorem 11 and the descent map in §4](https://johncremona.github.io/papers/quartequiv.pdf#page=7).

### The explicit Hilbert symbol

Use \(g_1=g_+,\ g_2=g_-,\ g_3=g_0\) in Fisher's Theorem 3.1. A square root of the product of their cubic invariants is \(m=32V(z^2-1)/(U^2z)\), so \(Z_-Z_0/m=4(1+r)\). With \(x=x_{Q_+}, y=y_{Q_+}\), the coefficients of \(X^2,XY,Y^2\) in Fisher's quadratic form \(H_1\), in that order, are
\[
 16(x/d^2+r^2/d),\quad 32y/d^2,\quad
 16x^2/d^2-16xr^2/d-32r^4 .
\]
They result by applying \(\frac1{12}\partial_X^2\) to \((4\varphi g_1+\operatorname{Hess}(g_1))/3\) and adding \(-2\varphi^2Y^2/9\), with the Hessian convention of that theorem. Since \(\varphi^2=144 Lr\), the coefficient of \(\varphi^2\) in \(4(1+r)H_1\) is
\[
 \gamma_1=-\frac{2}{9U}\Gamma,\qquad
 \Gamma(X,Y)=(X-2BY)^2+2U Y^2.                  \tag{2}
\]
More explicitly, the three coefficients of \(r\) in \((1+r)H_1\) are \(16/d^2\) times \(x,\ 2y,\ x^2-2Ld^2\). Substituting \(x=-2V,\ y=4VB,\ d=2U\) gives (2).

We may use \(g_3(1,0)=-1\) in the first slot of Fisher's formula. The factor \(-2/(9U)\) has globally trivial product of Hilbert symbols by reciprocity. In multiplicative notation the required pairing consequently equals
\[
 \prod_{\nu}(-1,\Gamma(X_\nu,Y_\nu))_\nu,
 \qquad g_+(X_\nu,Y_\nu)\in\mathbf Q_\nu^{\,2},\
 \Gamma(X_\nu,Y_\nu)\ne0.                        \tag{3}
\]
The local points can be chosen independently. At every place where a norm identity applies, any soluble local point away from the two zeroes of \(\Gamma\) suffices. See [Fisher, Theorem 3.1 and Remark 3.2(v)](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=3).

* At the real place \(\Gamma>0\). At an odd split prime \(q\equiv1\bmod4\), \(-1\) is a square.
* Since \(v_2(U)=1,\ w\ge5\) gives \(A^2\equiv B^2\bmod16\). Thus \(U/2\equiv1\bmod8\), and \(2U\) is a square in \(\mathbf Q_2\). Formula (2) is a sum of two squares.
* Let \(q\equiv3\bmod4\) be odd and divide \(6UV\). A prime dividing \(U=A^2+B^2\) would force \(q\mid A,B\). Also \(3\mid V\) since \(A,B\) are prime to \(3\). Thus \(q\mid V\) and \(2U\equiv(2B)^2\bmod q\) is a nonzero square. Hensel's lemma again makes (2) a quadratic norm.
* For \(q\equiv3\bmod4,\ q\nmid6UV,\ q\ge11\), the reduction of the double cover for \(g_+\) is smooth because the coefficients are integral and the discriminant is a unit. At most four points over the residue field lie above the roots of \(\Gamma\) on the projective line. The Hasse bound gives more than four points, so we can lift one for which \(\Gamma\) is a unit. Units are norms from the unramified quadratic extension.
* For \(q=7\) outside \(6UV\), first let \(7\nmid B\). Put \(k=A^2/B^2\bmod7\) and set \((X,Y)=(BT,1)\). For \(k=2,4\) choose \(T=6,5\), respectively. Direct substitution in (1) gives \(g_+(BT,1)/B^2=2\bmod7\) in both cases, and \(\Gamma(BT,1)/B^2=1,5\bmod7\), respectively. The case \(k=1\) has \(7\mid V\). For \(k=0\), take \(T=0\), giving \(g_+/B^2=1,\ \Gamma/B^2=6\bmod7\). If \(7\mid B\), take \(X=0,\ Y=1\) and divide both values by the square unit \(A^2\). The respective residues are \(1,2\). Each asserted square value lifts in \(\mathbf Q_7\).

This gives \(+1\) at every place in (3). It proves the vanishing on the positive curve even when the rational point \(Q_0\) used to manufacture the third quartic belongs to the negative twist.

### Rank zero and four-descent

Write \(H=\langle\xi_+,\xi_-\rangle\). When the two classes are independent, \(H\) is a totally isotropic plane. For instance the original component computation proves independence if \(u\) and \(v\) each have a prime divisor \(q\) with \((3/q)=-1\). There the two distinct original classes are individually nontrivial and the sum-of-points descent already shows their product is globally nontrivial. The criterion allows arbitrarily large pole primes.

If \(E=E_U\) has rank zero and finite \(\Sha\), its rational two-torsion vanishes since \(F\) is cubic, and \(H\) injects into \(\Sha(E)[2]\). The perfect pairing on the finite 2-primary subgroup gives \(|\Sha(E)[2^\infty]|=|H|\,|H^\perp|\). As \(H\subset H^\perp\), this proves divisibility by \(16\). More generally, if an independently computed 2-Selmer group has dimension \(d=2\) or \(3\), at least \(4-d\) independent members of \(H\) lift to the 4-Selmer group. Indeed the restriction of the pairing \(H\to\operatorname{Sel}_2(E)^\vee\) factors through the dual of \(\operatorname{Sel}_2(E)/H\). The kernel of the full 2-Selmer pairing is the image of the 4-Selmer group. If \(d=2\) and \(E\) has rank zero and finite \(\Sha\), the two lifts yield a subgroup \((\mathbf Z/4)^2\) in \(\Sha(E)\).

In the positive target's analytic-rank-zero case where the marked independent classes and the genuine local Kummer element of order \(p^e\) from the horizontal points are both available, the BSD order obeys
\[
             16p^{2e}\mid\#\Sha(E/\mathbf Q).
\]
Thus a computed order with smaller 2-part already excludes this matched case for the original curve, even if it passes the earlier odd-primary tests. Here \(e\) is the order exponent of the genuine \(p\)-primary class, and is taken to be zero when that class vanishes. The exponent \(2e\) comes from the alternating perfect \(p\)-primary pairing in rank zero. The CM rank-zero theorem and the marked local conditions for that calculation are those of [the positive 3-descent and BSD comparison](../notes/2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md). The square-coordinate hypothesis, the independence test, and the rank or Selmer dimension assumptions in these conclusions are all retained.



## 应用补充四：匹配自然底的 Gaussian 平方与非剩余素的完整局部立方类

2026-12-07，Astra-serre-272e3495-20261206。**已证明。** 本节在原自然根 \(u=x^P,v=y^P\) 上继续消费固定匹配方向 \(W=u\pm v\)。对于每个 \((q/p)=-1,\ q\ge5,\ q\mid W\)，不只保留 \(3\mid v_qW\)，而是得到
\[
 q\mid x\pm y,\qquad 4P(x\pm y)/y\in\mathbf Q_q^{\times3}.
\]
分裂 \(q\equiv1\bmod3\) 时，这包含正规化单位的三次剩余条件。证明直接比较同一真实 CM Frobenius 的互逆立方扭；若立方角非平，就迫该 Frobenius 的两特征值模 \(p\) 相等，使 \(q\) 成为二次剩余，矛盾。没有小 \(q\)、小 \(R\) 或有界支撑假设。

平方端点的自然底 \(u=a^{2P},v=b^{2P}\) 中，若 \(p\equiv11\bmod24\)、\((a^2+b^2)/2=c^2\)、\((3/ab)=-1\)，则 \(W=U\) 迫 \(c\) 中二次非剩余且估值 \(3\bmod6\) 的素数有奇数个。\(W=V\) 的三行互补检验和最后可能的 \(v_2t\equiv1\bmod6\) 分支完整保留。\(p\equiv5\bmod24\) 的同类底同余早被旧极点条件排除；\(p\equiv23\bmod24\) 不产生该负号，均不换名计新覆盖。

冻结源 [Gaussian 自然底与完整立方类](../notes/2026-12-07-the-gaussian-square-at-the-bottom-of-the-matched-positive-factor.md)，commit `c87656e756577dea37b4224d08452b4cbf44b54a`，blob `79acf176124c13027019f090a754c373c8a01365`。root 全文核 primary 单位的奇偶、模 \(P\) 的八次单位根范数、各互素因子的正号、相反 CM 角的真实迹和最后的原 \(P\) 次根下降。以下完整证明的参数均来自原曲线；所得仍是匹配分支的必要条件和相应消费者，未排所有任大接触。

### 完整原根证明

Let \(P=p^h\), where \(p>37\) and \(h\ge1\) is an attained exceptional depth. Work on the negative-square-pole locus with \(K=k=M=\mathbf Q(\sqrt{-3})\). Suppose that the coprime positive integers \(u,v\) are squares, \(u\ne v\), \((uv,6)=1\), and \(w=v_2(u^2-v^2)\ge5\). The actual pole conditions imply
\[
  u=a^{2P},\qquad v=b^{2P},\qquad
  q\equiv\chi_{-3}(q)\pmod P\quad(q\mid ab),
\]
for uniquely specified positive coprime \(a,b\). Put \(U=u+v,\ V=u-v,\ S=UV\). Assume the two genuine two-division fields of the original curve \(C:y^2=x^3-3S^2x+2(u^2+v^2)S^2\) and its full-depth CM comparison \(A:y^2=x^3+d^2\) are equal, with \([M(C[2]):M]=3\). Use the choice \(W\in\{U,V\}\) for which \([d/S]=[W]\) in \(\mathbf Q^\times/\mathbf Q^{\times3}\). These assumptions and the local symplectic signs are proved in [the matched-field note, sections 1–4](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md).

**Proposition.** Suppose \(p\equiv11\bmod24\), \(W=U\), and
\[
                     (a^2+b^2)/2=c^2,\qquad c>0.
\]
If \(\left(\frac3{ab}\right)=-1\), the set of primes \(q\mid c\) satisfying both
\[
              v_q(c)\equiv3\pmod6,\qquad \left(\frac qp\right)=-1
                                                               \tag{1}
\]
has odd cardinality. In particular, when \(c\) has no prime of valuation \(3\bmod6\), the matched choice \(W=U\) is excluded. There is no upper bound on the support of \(uv\), \(U\), or \(V\) in this test.

For square \(u,v\), the earlier local conditions already force \(W=U\) whenever \(w\not\equiv2\bmod3\), \(3\nmid v_3V\), or \(3\nmid v_pV\). Indeed \(v_2U=1,\ v_2V=w-1\), and \(3\mid v_3W,\ 3\mid v_pW\). Thus any of these alternatives gives an exclusion for the whole matched branch under the other hypotheses of the proposition.

### The norm at the attained depth

In \(\mathbf Z[i]\) take the primary associate \(\alpha\) of \(\alpha_0=(a+ib)/(1+i)\). Here primary means congruent to \(1\bmod (1+i)^3\). Its coordinates before choosing the unit are \((a+b)/2\) and \((b-a)/2\). They have opposite parity. The power of \(i\) needed to make the real coordinate odd is even for \(a\equiv b\bmod4\) and odd otherwise. Choosing the remaining sign to make the associate primary leaves that parity unchanged.

The conjugate ideals \((\alpha),(\bar\alpha)\) are coprime. They lie over odd primes, and any common Gaussian prime would divide both \(2a\) and \(2ib\). Because the norm is \(c^2\), every prime valuation of \((\alpha)\) is even. Choose the primary generator \(\gamma\) of its square-root ideal. Both \(\alpha\) and \(\gamma^2\) are primary generators of the same ideal, hence
\[
                        \gamma^2=\alpha,\qquad \gamma\bar\gamma=c .
\]
The positive integer \(c\) in the second equality is fixed by the complex norm. This factor also comes from the original upper layer. The ideal \((a+ib)\) divides \((a^P+i^P b^P)\), which is \((a^P+ib^P)\) or its conjugate. Thus the two choices interchange the Gaussian factors of the same \(U\).

Write \(\epsilon_a=\chi_{-3}(a)\) and \(\epsilon_b=\chi_{-3}(b)\). Multiplying the true pole congruences gives \(a\equiv\epsilon_a,\ b\equiv\epsilon_b\bmod P\). If \(\epsilon_a=\epsilon_b\), then \(\alpha_0\equiv\epsilon_a\bmod P\). Otherwise \(\alpha_0\equiv-i\epsilon_a\bmod P\). Combining this dichotomy with the parity of the primary unit just calculated gives
\[
 \alpha\bmod P\in
 \begin{cases}
     \{1,-1\},&\chi_{-4}(ab)\chi_{-3}(ab)=+1,\\
     \{i,-i\},&\chi_{-4}(ab)\chi_{-3}(ab)=-1 .
 \end{cases}
\]
The product of characters here is \(\left(\frac3{ab}\right)\), since \(ab\) is odd and prime to 3.

As \(p\equiv3\bmod8\), the completion \(\mathbf Q_p(i)\) is unramified quadratic. The image of \(\gamma\) modulo \(P\) satisfies \(\gamma^8=1\). Hensel lifting identifies it with a unique eighth root of unity in this completion. On these roots conjugation acts by the \(p\)-power map. Consequently
\[
       c\equiv\gamma^{p+1}=\gamma^4=\alpha^2
                    \equiv \left(\frac3{ab}\right)\pmod P .              \tag{2}
\]
This norm computation uses the \(p\)-power map only on roots of unity.

### Prime factors of the positive bottom

Every \(q\mid c\) is \(1\bmod4\), since it divides \(a^2+b^2\) and \((a,b)=1\). In particular \(q\notin\{2,3,p\}\). The lifting-the-exponent identity on the original positive factor gives
\[
                     v_q(U)=v_q(a^2+b^2)=2v_q(c).
\]
For \(3\nmid v_q(c)\), the choice \(W=U\) gives \(v_q(d)\equiv-v_q(S)\bmod3\). The matched-field theorem, section 2, gives \((q/p)=+1\) from the same globally symplectic comparison. Taking the Legendre symbol of (2), and using \((-1/p)=-1\), gives
\[
 \left(\frac3{ab}\right)=\left(\frac cp\right)
     =\prod_{\substack{q\mid c\\v_q(c)\equiv3\bmod6}}\left(\frac qp\right).
\]
This proves the claimed parity. The test on \(c\) retains information lost upon taking the symbol of \(c^2\). The earlier symbol \((3/uv)\) is identically \(+1\) for these square endpoints.

For \(p\equiv5\bmod24\) the same primary square can be reduced in either split Gaussian completion. There \(i,-i\) are nonsquares, so the negative value of \((3/ab)\) is already excluded by the pole congruences alone. For \(p\equiv23\bmod24\), the inert calculation instead gives \(\gamma^{p+1}=1\), and \(c\equiv1\bmod P\) for either value of \((3/ab)\). Neither row gives the exclusion (1) in that prime class.

### The other matched choice on the same square

Suppose again that \(p\equiv11\bmod24\), \((a^2+b^2)/2=c^2\) and \((3/ab)=-1\), but now \(W=V\). Write
\[
                  s=|\operatorname{Re}\gamma|,\qquad
                  t=|\operatorname{Im}\gamma|.
\]
Then \(s\) is odd, \(t\) is even and both are positive. In fact \(\alpha\bmod P\) is \(\pm i\), so the real part of \(\gamma^2\) is zero modulo \(P\). Equation (2) gives
\[
             s^2\equiv t^2\equiv-\tfrac12\pmod P .
\]
Neither coordinate vanishes, even modulo \(p\). The identity \(a+ib=\epsilon(1+i)\gamma^2\) for a Gaussian unit \(\epsilon\) gives the exact factorization
\[
                 |a^2-b^2|=8st\,|s-t|\,(s+t).
\]
The odd parts of \(s,t,|s-t|,s+t\) are pairwise coprime. This follows from \((s,t)=1\), itself a consequence of \((\gamma,\bar\gamma)=1\).

In each of the following rows there must be a prime \(q\ge5,\ q\ne p\) in the indicated positive odd integer \(L\), with \(v_qL\equiv3\bmod6\) and \((q/p)=-1\). The number of such primes in \(L\) is odd.

| Condition | \(L\) |
| --- | --- |
| \(s\equiv t\bmod p\) | \(s(s+t)\) |
| \(s\equiv-t\bmod p,\ s>t\) | \(s(s-t)\) |
| \(s\equiv-t\bmod p,\ t>s,\ v_2t\) even | \((t/2^{v_2t})(t-s)\) |

For the first two rows, \(L\equiv2s^2\equiv-1\bmod p\). In the third row \(2^{v_2t}L\equiv2t^2\equiv-1\bmod p\), with \(2^{v_2t}\) a square. Hence \((L/p)=-1\) in all three rows. The prime 3 is a square modulo \(p\). At every \(q\ge5\) dividing \(L\), the pairwise coprimality and lifting the exponent give \(v_qL=v_q(a^2-b^2)=v_q V\), since \(p\nmid L\). Once again, the choice \(W=V\) makes a valuation not divisible by three a reversed contact. Its Legendre symbol is positive. The asserted parity follows.

In particular the union of the two matched choices is excluded if \(s>t\) and none of the five odd parts of \(c,s,t,|s-t|,s+t\) has a prime of valuation \(3\bmod6\). Without the ordering assumption, the same valuation condition leaves only \(W=V,\ t>s,\ v_2t\) odd, \(p\mid s+t\). Here \(p\mid s+t\) strengthens to \(P\mid s+t\) since \(s^2-t^2\equiv0\bmod P\) and \(p\nmid st\). Also \(w=4+v_2t\), and \(W=V\) requires \(w\equiv2\bmod3\). Thus the remaining case has \(v_2t\equiv1\bmod6\). This statement preserves the positive absolute values in the three rows, which matter because \(-1\) is a nonsquare modulo \(p\).

### The complete cubic class at a nonresidue divisor

For this statement return to arbitrary coprime positive endpoints \(u=x^P,\ v=y^P\), still prime to six, and to either matched choice \(W=u+\epsilon v\), \(\epsilon\in\{1,-1\}\). Keep the nontrivial cubic field and the other original hypotheses of the matched-field note. This section does not assume that the endpoints or a Gaussian norm are squares. Let \(p\equiv2\bmod3\).

For every \(q\ge5\) dividing \(W\) with \((q/p)=-1\), one has
\[
 q\mid x+\epsilon y,\qquad
                     4P\,\frac{x+\epsilon y}{y}\in\mathbf Q_q^{\times3}. \tag{3}
\]
In particular at a split prime \(q\equiv1\bmod3\) both the valuation and the residue of the normalized unit must pass the cube test, however large \(q\) is. In the Gaussian-square setting of (1), the same \(q\), if split, must satisfy
\[
     [P]_q=[(c/q^{v_qc})/b]_q\quad\text{in }\mathbf F_q^\times/\mathbf F_q^{\times3}.
\]
Here \(x=a^2\) and \(y=b^2\). This gives a further exclusion if every candidate for (1) is split and fails this equality.

To prove (3), put \(W'=u-\epsilon v\) and choose \(r_q=\sqrt{2D}\equiv2v\bmod q\), where \(D=u^2+v^2\). Put \(d'_q=S r_q\). The same good-reduction comparison as in section 2 of the matched-field note gives \(C[P]\simeq A_{(d'_q)^2}[P]\) at \(q\) whether or not \(v_qW\) is a multiple of three. Here \(A_t\) denotes \(Y^2=X^3+t\). The reduction after the common scaling by \((d'_q)^{1/3}\) has linear coefficient of positive valuation \(2v_qS/3\). The globally chosen cube class of \(d\) gives
\[
              [d\,d'_q]_q=[(W')^2r_q]_q=[8v^3]_q=1 ,
\]
because \(W'\equiv-2\epsilon v\bmod q\) and principal units at \(q\) are cubes.

If \(q\) splits in \(M\), the two local curves are therefore inverse cubic twists of \(A_1\). On the first CM line let their characters be \(\psi\vartheta\) and \(\psi\vartheta^{-1}\). For any arithmetic Frobenius lift, equality of the original two traces modulo \(P\) gives
\[
               (\pi-\bar\pi)(\vartheta-\vartheta^{-1})=0\bmod P ,
\]
where \(\pi\) is the actual Frobenius of \(A_1\) at the chosen prime above \(q\). Its norm is \(q\). If the cubic character is nontrivial, one can take a Frobenius lift with \(\vartheta\ne1\): this holds for the unramified nontrivial character and follows by changing the lift by inertia in the ramified case. The difference of the nontrivial cube roots is a \(p\)-unit. Hence \(\pi\equiv\bar\pi\bmod P\), which would make \(q\) a square modulo \(p\). Thus \(\vartheta\) is trivial and \(d'_q\) is an actual local cube. This trace identity also gives the alternative \(\pi\equiv\bar\pi\bmod P\) or \(4W/v\in\mathbf Q_q^{\times3}\) at every split \(q\mid W\), without imposing a Legendre symbol. At an inert \(q\) with \((q/p)=-1\), the matched-field result forces \(3\mid v_qW\); every rational \(q\)-adic unit is a cube. Again \(d'_q\) is a cube.

The residue of \(W'r_q\) is \(-4\epsilon v^2\). Since signs are cubes, the preceding assertion is equivalent to \(4W/v\in\mathbf Q_q^{\times3}\). Finally the order of \(x/y\) modulo \(q\) divides \(2P\) and cannot be divisible by \(p\), since \(q\equiv1\bmod p\) would contradict \((q/p)=-1\). Thus \(q\mid x+\epsilon y\), and
\[
 \frac{x^P+\epsilon y^P}{x+\epsilon y}\equiv P y^{P-1}\pmod q .
\]
The quotient is a \(q\)-adic unit with the indicated residue, which proves (3). In the Gaussian-square setting, \(4P(x+y)/y=8P(c/b)^2\); removing its cube valuation gives the stated residue test.



## 应用补充：原二分三次域的 p 主理想类与大立方分裂

完整证明见同母附页[两指定理想类与加权接触](R2114-p-primary-ideal-classes-and-weighted-contact.md)。不要求两二分域匹配或uv平方；两枚显式P虚单位给普通类群中指定阶，其指数控制原高层Fermat商的非三倍估值质量。指数小于P时须有大立方部分；后者的绝大质量进一步在原二分域与实际CM二分域、或普通P射线域的指定复合完全分裂，三个原局部探针给明确非空分裂因子。所有相容的任大分裂支仍保留。既有二号、四次接触、CT与完整NR单位证明全不改。


## 应用补充：自然根每层的活动因子

完整证明与固定35轨证书见[自然根塔附页](R2114-active-primes-at-the-natural-root-tower.md)。两原端点取共同d次根且根仍为p次幂时，5∤d且6∤d足以迫两线各有三活动素。共同2^k次根使原S的k+2个奇素互素因子各付互异活动素，故所有平方端点的两素支撑全排，且有明确乘积界。不限制二、三接触或原极点分裂。逐p取根的线可共享旧活动素，未作相同计数。母稿既有匹配、理想类、NR单位与CT结论不改。


## 应用补充：每个已达本原层的两个活动素

完整证明见[本原层与全三进深度附页](R2114-primitive-active-primes-at-every-attained-layer.md)。u=x^(p^h)、v=y^(p^h)的两根不同时为三进立方单位时，每个t有准确阶p^t、2p^t的互异活动素；共同2^k根进一步逐层k+2种准确阶。7/13/37实际接触给剩余立方根部分支的独立检测。一般三进深度控制每层估值的最大公三次幂，m>0不转作活动数。完整论证只用整Stickelberger元，无类数限制。任大R及所有相容原输入仍保留，既有全文不改。


## 应用补充：双齐次范数与原首层活动

完整证明见[双范数与首层附页](R2114-two-homogeneous-cyclotomic-norms-and-the-first-active-layer.md)。保留明确的相对三类数或原全实类群反不变商条件；原全部已达层有深度必要式、曲率单射与缺失数。两因子恒等式补齐单素幂端及单浅两阶gap端的首层，每层至少一枚准确阶活动素，不限制总支撑大小。类群测试不满足及全部活动相容输入仍留；既有无条件三进层结论不改。


## 任端点的支撑35排除

**R2114应用补充：任端点的支撑35全排**：[完整证明](R2114-exclusion-of-contact-support-thirty-five.md)。任原因子 \(F=u\pm v\) 若 \(3\mid v_3F\)，则活动支撑既不包含于 \(\{5\}\) 也不包含于 \(\{7\}\)，另一边支撑任意。因两边至少一边三进估值为零，结合各边非空得到全部原端点 \(R\ne35\)，无需平方或共同根假设。两个固定层2700/5292的全部125/200轨与所有零轨的全Sturm核验已根实际通过；任大相容支撑及绝对原p界仍未付。


## 原极点立方剩余与固定共幂域

**R2114应用补充：原极点立方剩余与固定共幂域**：[完整证明](R2114-cubic-residues-and-primitive-split-factors.md)。原split M极点若p非立方则每层至少一准确阶活动；p立方而互补根非立方则两号皆活动。一般d保顶层修正，固定d的虚S单位域B_d及联合剩余向量测试给所有 \(jp^t\) 阶，\(j\mid2d,j>2\)，无类数假设。额外p立方且p∤d给τ(2d)h枚及显式支撑积界；3|j者真split M且两原符号明确。d=9只需四个明确立方测试。与实际CM相位的重叠已核，任大相容支撑仍未排。


## 应用补充：同一原本原塔的 Runge 估计和全部立方相位

**R2114应用补充：同一原本原塔的Runge估计与全部立方相位**：[完整证明](results/R2114-runge-estimates-and-all-original-cubic-residue-labels.md)。任指定s个原因子，以两整性行的共同核J和b=|J|构造非零整Padé行；近轴/对角的指数为b/(b−1)+ε，惰质量指数1/b+ε。若各因子皆不活动，则实际V的每个非平立方相位对都须有H₀^(2/b±ε)大小的真实split素幂支撑，共至少(b−1)/2个不同素；匹配对角任两层有b=3。首p两号的有效高度门为logH₀=Oε(p logp)，无类数假设；任大相容支撑及绝对p界仍未排。
完整附页给出全部初等证明、真实Kummer标签、可能有理零及首p有效常数，不依赖类群消失。其原始冻结源ab63eef9/c232e570已由root全文逐式复核。没有比较常数时，不把同为p logp的两个高度尺度当作矛盾。


## 应用补充：统一缺层与原平方根的惰质量门

**R2114应用补充：全塔统一缺层与平方根的惰质量门**：[完整证明](results/R2114-uniform-gaps-and-inert-mass-at-square-endpoints.md)。原u=a^(p^h),v=b^(p^h)任意互素根，若v₁是两根split M素因子数的较小者，则全部2h本原层只有O(log(2+v₁)log(2+h))个可能不活动，常数有效绝对。任k=2+⌈log₃(4v₁+2)⌉个缺层另有明确间距界。若u=a^(2p^h),v=b^(2p^h)，任t≥2的两号同时不活动迫H₀≤20^((p−1)/p^(t−1))min(B(a),B(b))^p；任一根仅惰素或等于1时每个t≥2必活动，另一根任意。首层另保H₀>650^(p−1)条件。
附页完整给出绝对常数的层间距与倍增计数，并分别支付平方端辅助式非零/有理零两支。t≥2的原下界只用q≥2p−1；首层和混合质量余门明确保留。


## 应用补充：原极点三深与全部对应分裂阶

**R2114应用补充：实际极点三深与全部对应分裂阶**：[完整证明](results/R2114-three-adic-depth-at-every-original-split-order.md)。原u=a^D,v=b^D、3p|D，记j*=min_{r|ab}v₃(r^ord₃r−1)，s=v₃D,h=v_pD。若2D除3外仅惰M素，则每个n=3^i p^t c（c|D₋）均有准确阶Q且3^(1+max(0,j*−i))不整除v_QS；i≥j*给τ(D₋)h(s−j*+1)₊枚真split活动素、明确原符号及支撑积。一般D只按可能抵消顶层估值的实际split素收费，每素至多损一阶；浅三层另有有效二维缺层界。无需未知类数条件，全部相容R仍留。
附页从Qζ3^i的完整定向范数给出证明，不借助未知类数假设，并证明原两符号分布与支撑积式(9)。首层i=1仅是其子情形，不重复记为另一结论。


## 应用补充：单个立方根的首层实际相位质量

**R2114应用补充：一个立方根与首层的真实相位质量**：[完整证明](results/R2114-one-cube-root-and-the-first-primitive-residue-mass.md)。同一原塔若一根为cube，任实际层令W=w³为此根、V为另根的实际幂，H=max(V,W)。未带p的指定一号若为cube，则其真实非平立方相位素幂积B必须满足H≤(20B)^((p+1)/2)；logH>Cεp时另有H^(2/3−ε)<B<H^(2/3+ε)，有效绝对。另一根仅惰素/1时首层超过20^((p+1)/2)即活动，所有j≥2均活动；两根cube时两个实际轴各自适用。小高度及全部相位相容仍留。
附页把首p常数完全支付到logH=Oε(p)，包含可能为零的辅助式和单位端点。一般原根、小高度及所有实际相位质量相容的输入不被删去。

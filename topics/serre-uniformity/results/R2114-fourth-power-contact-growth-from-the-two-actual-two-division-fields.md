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

# R2109 应用附页：原极点的完整定向 CM 字符

**状态：已证明；不代表全部原曲线的绝对排除。** 本页是[R2109](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md)的同母应用，保留原曲线、同一全局 CM 比较及实际达到的层 \(P=p^h\)。冻结源 `9a91c79ffc66bcc55195a29c2ecdd40c04782263`，blob `b8bbf799dd8b4e5859b7c49d72589b99d4df63c6`；root 全文复核方向、两相邻范数、局部范数交域与无限族。

新增消费者是完整三阶与二阶相位。旧普通 CM 单位商遗漏的符号不能在每个极点重新选择；下述负相位族也不声称在检测极点通过固定 \(A_1[P]\) 的 Frobenius 恒等比较。此前 \(T=2^n,6^n\) 的两族已被旧 Tate 条件排空，不作新增结果。

## The oriented cubic character at the poles of the negative-square family

Write \(M=\mathbf Q(\omega)\), \(\omega^2+\omega+1=0\). Let \(u,v>0\) be distinct coprime integers prime to \(6\). Put \(U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2\). The curve and its invariant are
\[
 C:\ y^2=x^3-3S^2x+2DS^2,\qquad j(C)=-432S^2/(uv)^2 .
\]
Assume the original non-CM curve has an attained exceptional normalizer at \(P=p^h\), \(p>37\). The [rational three-kernel comparison](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) and R2112 give \(p\equiv2\bmod3\) and a single rational cube-free \(b>0\) with
\(C[P]\simeq A_b[P]\), \(A_b:y^2=x^3+b^2\). The two-division fields match when \([b]=[(U/V)^{\pm1}]\) in \(\mathbf Q^\times/\mathbf Q^{\times3}\). At every prime \(q\ge5\) of \(uv\), \(b\) is a unit. At a split prime \(\mathfrak q\) of \(M\) we use the cubic residue symbol determined by \(c^{(q-1)/3}\bmod\mathfrak q\) with its value in \(\{1,\omega,\omega^2\}\).

## A fixed orientation across the denominator

Let \(\alpha\in\mathcal O_M\) have all its prime divisors over primes of \(uv\) that split in \(M\). If \(\alpha\) is prime to \(6p\), there is a unique \(\mu\in\mu_6\) satisfying
\[
                  \mu\alpha\equiv1\pmod {P\mathcal O_M}.
\]
It obeys the additional identity
\[
                  (b^2/\alpha)_3=\mu\alpha\bmod 2
                  \quad\text{in }\mathbf F_4^\times .                         \tag{1}
\]
Here and below reduction modulo \(2\) identifies \(\mu_3\) with \(\mathbf F_4^\times\). The sign of the Frobenius has been fixed using the minus twist. Thus the equality can be multiplied over different prime ideals without making a fresh choice of twist or sign at each one.

To see this, at \(q\mid uv\) the special cubic of \(C\) has the shape \((x-a^2)^2(x+2a^2)\) with \(a\) the other, nonzero, coordinate. Its tangent square class is \(3\). On \(C^{(-1)}\) it is \(-3\), so the minus twist has split multiplicative reduction at every pole splitting in \(M\). Its Tate module modulo \(P\) has a free rank-one quotient with arithmetic Frobenius \(+1\). The comparison carries this quotient to \(A_b^{(-1)}:y^2=x^3-b^2\), with good reduction there. Over \(M\) its module is free of rank one over the unramified quadratic ring \(\mathcal O_M/P\). A primitive linear functional on this module generates its dual over that ring by the perfect trace pairing. It follows that CM Frobenius acts as \(1\bmod P\), including the sign.

Fix the CM orientation \([\omega](x,y)=(\omega x,y)\), and the embedding of the residue field at \(\mathfrak q\) induced by reduction. Arithmetic Frobenius is given by the ordinary Frobenius endomorphism \(\pi_{\mathfrak q}\in\mathcal O_M\). Its norm \(q\) and its zero derivative show that \((\pi_{\mathfrak q})=\mathfrak q\). Indeed the differential of \([\omega]\) on the tangent space is \(\omega\bmod\mathfrak q\). The three abscissas of the nonzero two-torsion points are the cube roots of \(b^2\); the action on them gives \(\pi_{\mathfrak q}\bmod2=(b^2/\mathfrak q)_3\) in precisely this orientation. Multiply the endomorphisms with the ideal exponents of \(\alpha\). Their product is \(\mu\alpha\) for a global unit \(\mu\), and is \(1\bmod P\). Reduction is injective on \(\mu_6\) for \(p>3\). This gives (1) with no choice remaining.

For a convenient rational evaluation take \(\alpha=T-\omega\), where \(T\) is an integer and all primes of \(T^2+T+1>1\) divide \(uv\). The norm is prime to \(6p\), and the only possible common prime of \(\alpha,\bar\alpha\) is over \(3\). Every rational prime in the norm splits in \(M\) and is \(1\bmod P\) by the original Tate condition. Thus \(P\mid T(T+1)\), with exactly one of its factors divisible by \(P\). Formula (1) gives

| | \(P\mid T\) | \(P\mid T+1\) |
|---|---|---|
| \(T\) even | \((b/\alpha)_3=1\) | \((b/\alpha)_3=\omega\) |
| \(T\) odd | \((b/\alpha)_3=\omega^2\) | \((b/\alpha)_3=1\) |

In fact \(\mu=-\omega^2\) in the first column and \(\mu=\omega\) in the second. If the two-division fields match, \(U/V\) is \(1\) or \(-1\) at every pole, both cubes in the residue field. Consequently \(P\) must divide the **even** member of \(\{T,T+1\}\). This applies to every tested \(T\) supported on the original poles. Fixed small-base powers such as \(T=2^n\) or \(6^n\) do not supply independent examples: writing \(k=v_3(n)\), already \(\Phi_3(A^{3^k})\mid\Phi_3(A^n)\); its pole congruences imply \(p\mid A(A+1)\), since cubing is bijective in \(\mathbf F_p^\times\).

For a version before deciding the two-division comparison, put
\[
 R^-=\prod_{\substack{\ell\ge5,\ v_\ell(S)\not\equiv0\ (3)\\
                       v_\ell(b)\equiv-v_\ell(S)\ (3)}}\ell^{v_\ell(S)} .
\]
The original comparisons at \(3,p\) are in the forward direction; away from \(2,3,p\) each active place gives one of the two directions, and all other valuations of \(b/S\) are multiples of three. Hence \([b/S]=[2^jR^-]\) globally, where \(j=v_2(b/S)\bmod3\). At each prime of \(R^-\) the original symplectic comparison gives \((\ell/p)=+1\) [R2112, symplectic supplement]. If \(u\) is a rational cube, \(\operatorname{rad}(T^2+T+1)\mid v\), \(6\mid T\) and \(P\mid T+1\), this particular product must satisfy
\[
                              (R^-/ (T-\omega))_3=\omega.                    \tag{2}
\]
Indeed \(S\equiv u^2\) at these primes. Also \(\omega^2(T-\omega)\) is primary (congruent to \(-1\bmod3\)) and is \(1\bmod2\). Cubic reciprocity with the primary prime \(2\) gives \((2/(T-\omega))_3=1\). Thus the actual reversed set must contain a prime \(\ell\) with \((\ell/p)=+1\) and \((\ell/(T-\omega))_3\ne1\). If all possible reversed contacts fail this last test, the original \(p\) is excluded, also on the unequal-field branch. The weights in (2) are the actual exponents, with the same \(b\) in every test.

## The missing half of the ordinary CM-unit ray

Let \(q\mid uv\) split in \(M\). On \(E_-:y^2=x^3-1\), write \(\pi_-(\mathfrak q)\) for the actual Frobenius at \(\mathfrak q\). It is obtained without point counting: among the six generators of \(\mathfrak q\), take the unique one congruent to \(1\bmod2\) and to \(\left(\frac{-1}{q}\right)\bmod(1-\omega)\). The two-torsion is rational since \(q\) splits in \(M\). In the order-three kernel of \(1-\omega\) the nonzero points are \((0,\pm i)\); Frobenius acts on them by the indicated quadratic character. The two residue tests distinguish all six generator units. The same tests at \(1-\omega\) on \(A_b^{(-1)}\) use \((0,\pm ib)\), so its Frobenius differs from \(\pi_-(\mathfrak q)\) by a factor in \(\mu_3\). In particular **every** split pole satisfies
\[
                 \pi_-(\mathfrak q)^3\equiv1\bmod P\mathcal O_M.                \tag{3}
\]
Equivalently this follows by writing \(A_b^{(-1)}\) as the cubic twist of \(E_-\) obtained over \(M(\sqrt[3]b)\). If the two-division fields match, the condition strengthens to \(\pi_-(\mathfrak q)\equiv1\bmod P\). Both are independent of the choice between the two primes above \(q\). Ordinary CM-unit rays test \(\pi_-^6=1\); the generator normalization in (3) decides the sign which that test forgets. The three-kernel results at \(7,13,37\) compare good reductions away from the poles. Here the split Tate quotient fixes the sign at the actual varying prime in the denominator.

### A divisor of the exceptional level in ordinary integers

For every \(T\) in the preceding norm test, the product of the actual Frobenius endomorphisms used in (1) satisfies
\[
        \mu(T-\omega)\equiv \chi_{-4}(T^2+T+1)\pmod{1-\omega}.
\]
This also holds at primes \(q=7\bmod12\), since their two nonzero points \((0,\pm ib)\) are exchanged. At the prime over \(3\) we have \(\omega=1\). As \((T^2+T+1,3)=1\), \(T\) is \(0\) or \(2\bmod3\). The character on the right is \(+1\) for \(T=0,3\bmod4\), and \(-1\) for \(T=1,2\bmod4\). Substituting the respective values \(-\omega^2,\omega\) of \(\mu\) from (1) gives the unconditional divisor test below for **all** attained levels, regardless of the two-division fields.
\[
 \begin{array}{c|c}
 T\bmod12&\text{necessary divisibility}\\ \hline
 0,2,3,5 & P\mid T\\
 6,8,9,11 & P\mid T+1 .
 \end{array}                                                               \tag{5}
\]
Thus each such \(T\) contributes the indicated integer to a simultaneous gcd bound for the product of all attained prime powers. For \(T=3,5,6,8\bmod12\), (5) takes the odd member of \(\{T,T+1\}\), whereas a matched field requires the even member. A single such norm in the actual pole support excludes the matched branch at every \(p>37\).

Write \(N(T)=T^2+T+1\). If \(T>1\), \(T=2,5,8\bmod12\), and \(\operatorname{rad}(N(T)N(T+1))\mid uv\), the original curve has full residual image at **every** prime \(p>37\). The integers in (5) for \(T,T+1\) are respectively \((T,T+1)\), \((T,T+2)\), and \((T+1,T+2)\). Their gcd is at most two. This uses only those two positive norm divisors; all other poles and all positive contact valuations are unrestricted. In contrast the pair of elementary rational norm congruences at the same \(T,T+1\) leaves their shared factor \(T+1\). The condition is realized by coprime coordinates \(u=N(T)^{2k},v=N(T+1)^{2k}\) for any \(k\ge1\): a common prime would divide \(2(T+1)\) and \(N(T)\), impossible. Both are prime to six and the invariant is nonintegral. All prime factors in these two norms may be made larger than any specified bound by also taking \(T=0\bmod\ell\) for every prime \(5\le\ell\) up to that bound: the two residues are then \(1,3\). This does not require that the individual prime factors in these explicit norms satisfy the two separate CM-ray tests. The next construction enforces the earlier individual pole tests separately.

## Families after the Tate and both CM-unit ray tests

For every fixed prime \(p>37,\ p\equiv2\bmod3\) there exist arbitrarily large primes \(q\), and for each \(q\) infinitely many primes \(r\ne q\), such that
\[
                            u=r^{6p},\qquad v=q^{2p}                            \tag{4}
\]
give **full residual image at every prime above \(37\)**. Both actual poles split in \(F=\mathbf Q(i,\omega)\); they satisfy the Gaussian and Eisenstein CM-unit ray requirements at \(p\), are \(1\bmod p\), and \(432\) is a \(p\)th power at each. Indeed the original \(C[p]\) is trivial locally at these two poles. For any preassigned finite set of rational primes \(\mathcal S\) and integer \(N\ge1\), the construction may additionally require \(C[N]\simeq A_1[N]\) symplectically over every \(\mathbf Q_\ell,\ \ell\in\mathcal S\), using the same \(A_1:y^2=x^3+1\); take both poles outside \(\mathcal S\). The positive-contact radical \(R=\prod_{\ell\ge5,\,3\nmid v_\ell S}\ell\) is unbounded, and both \(U\) and \(V\) can have arbitrarily many arbitrarily large distinct prime divisors of valuation one.

The CM sign at \(q\) has a second choice. Choose any element \(\delta\in\mu_6\smallsetminus\{1\}\). Up to conjugation, the construction gives \(\pi_-(\mathfrak q)\equiv\delta\bmod p\) and \(\pi_-(\mathfrak r)\equiv1\bmod p\). Every choice \(\delta\in-\mu_3\) excludes the original \(p\) by (3), including \(\delta=-1\). If \(\delta\) is instead a primitive cube root, it excludes the matched branch, requires \((R^-/\mathfrak q)_3\ne1\) on the other branch, and gives the effective bound \(p^2\ll_\epsilon(10+R)^{1/2+\epsilon}\) of R2114. The full-image assertion in (4) uses the first choice of sign.

### Local norm maps and compatibility of all finite splitting conditions

Write \(I=\mathbf Q(i)\). Over \(F\) use the compositum of the ray fields of \(I,M\) with modulus \(6c\,p^a\), where \(a\ge1\) and \(c\) is an arbitrarily large integer prime to \(p\), the desired rational cyclotomic field, and \(F(\sqrt[3]2)\). All are Galois over \(\mathbf Q\); their compositum is abelian over \(F\). Construct its Artin element by a finite idèle of \(F\) that is a Teichmüller unit at the two places above \(p\) and \(1\) everywhere else.

* For \(p\equiv11\bmod12\), \(p\) is inert in both \(I,M\). In the residue identifications in [the joint ray computation, equation (4)](../notes/2026-12-07-a-single-pole-excluding-all-exceptional-primes-of-a-primitive-short-equation.md) the ordered norms \((N_{F/I},N_{F/M})\) on the two unramified quadratic completions are \((xy,xy^p)\) for Teichmüller units. Taking \((x,y)=(-i,i)\) gives \((1,-1)\); taking \((\omega,\omega^{-1})\) gives \((1,\omega^2)\). Products give every \((1,\delta)\). In both cases the individual norms to \(\mathbf Q_p\) are \(1\).
* For \(p\equiv5\bmod12\), \(p\) splits in \(I\) and is inert in \(M\). Both completions of \(F\) are now identified with \(M_p\) using their common embedding of \(M\). Norm to \(I\) means the two separate norms \(M_p\to\mathbf Q_p\), while norm to \(M\) is multiplication. At the two places use \((\delta,1)\); each norm to \(\mathbf Q_p\) is \(1\).

These formulas for actual Teichmüller lifts give the indicated norms at all finite \(p\)-power precisions. Rational cyclotomic fields are fixed, and the cubic Kummer extension by \(2\), unramified at \(p\), is fixed. The resulting element has order dividing \(12\). To adjoin the condition that \(432\) be a \(p\)th power, take the extra splitting field \(K'=F(\mu_p,432^{1/p})\). Include \(F(\mu_p)\) in the first compositum. On its intersection with \(K'\) the element fixes \(F(\mu_p)\) and therefore has restriction of order dividing \(p\); that restriction also has order dividing \(12\), so it is trivial. The two Galois extensions admit the prescribed automorphism and the identity on \(K'\) simultaneously.

In the \(M\)-ray the element is \(1\) at the prime-to-\(p\) part of the modulus and \(\delta\) at \(p\). In the \(I\)-ray its image is the identity. For a degree-one prime over a split rational \(q\) realizing these classes, the ray exact sequence (ordinary class number one) gives a generator of its \(M\)-prime congruent to \(1\bmod 2(1-\omega)\) and \(\delta^{\pm1}\bmod p^a\). The possible inversion is only the global reciprocity convention. As \(q\) splits in \(F\), this is the actual \(\pi_-\) just identified. On the Gaussian side there is a generator congruent to \(1\) at the modulus. Chebotarev over \(\mathbf Q\) gives arbitrarily large such \(q\): its rational conjugates can invert the specified root and retain the required coset. Choose \(r\) splitting completely in the same finite extension. Both poles now satisfy all the claimed residue and ray conditions. The tangent class \(3\) is square as \(q,r\equiv1\bmod12\); in the split Tate parameter the valuations of \(j^{-1}\) are multiples of \(p\), its leading units are \(p\)th powers by \(432\in\mathbf F_q^{\times p},\mathbf F_r^{\times p}\) and by (4), and principal units at these primes are \(p\)-divisible. The Tate parameters themselves are \(p\)th powers since they are \(j^{-1}(1+O(j^{-1}))\). The local representations on \(C[p]\) are trivial because the roots of unity are also present.

The valuation of the reduced \(j\)-denominator at \(q\) is \(4p\), so any exceptional prime above \(37\) must equal \(p\), with depth one. The invariant is nonintegral and hence non-CM. If \(\delta\in-\mu_3\), (3) excludes it. Otherwise take \(\delta\in\mu_3\smallsetminus\{1\}\). If the two-division fields matched, \(b\) would be a local cube at \(q\); the actual Frobenius \(\delta^{\pm1}\pmod p\) on \(E_-\) then contradicts split Tate. For arbitrary \(b\) the quotient of the actual Frobenius on \(A_b^{(-1)}\) by \(\pi_-\) is in \(\mu_3\) and is \(\delta^{\pm1}\pmod p\). Its reduction modulo \(2\) is \((b^2/\mathfrak q)_3\ne1\). Since \(2\) is a cube at \(q\) and \(S\equiv u^2\) is a cube there, the displayed formula for \(b/S\) forces \((R^-/\mathfrak q)_3\ne1\).

For fixed \(q,p\), bounded \(R\) along infinitely many \(r\) would put the cube-free part \(c_0\) of \(r^{12p}-q^{4p}\) in a finite set, including the finitely many choices at \(2,3\). For \(c_0>1\), the irreducible Thue equation \(X^3-c_0Y^3=q^{4p}\) has only finitely many integral solutions. For \(c_0=1\) use the factorization of a difference of cubes. Taking \(X=r^{4p}\) proves unboundedness. To prescribe many prime contacts on each linear factor, choose distinct auxiliary primes \(\ell\) splitting in \(\mathbf Q(\mu_{12p},\sqrt[3]q)\) and unramified in all the preceding fields and progressions. Modulo each \(\ell\) choose \(r\) with \(r^{6p}=\pm q^{2p}\): a cube root of \(q\) works for the positive sign, and a multiplier of order \(12p\) changes to the negative sign. Avoid the single lift modulo \(\ell^2\) giving equality at that precision. Each new cyclotomic field of conductor \(\ell^2\) is totally ramified at \(\ell\) and intersects the previously imposed finite Galois extension trivially, which makes these progressions compatible with all previous Frobenius prescriptions.

For the finite local comparison, first take the composite \(L_0\) imposed of the two ray fields, the prescribed Kummer fields, and any initial rational cyclotomic conditions. It is finite Galois over \(\mathbf Q\). Its maximal abelian subextension has a finite rational cyclotomic conductor \(m_0\) by Kronecker–Weber. We may add \(\mu_{m_0}\) and arbitrarily high powers of the primes in \(\mathcal S\) as extra congruences for \(q\) alone: the idèle still fixes these fields and the extension by the \(p\)-th root of \(432\) can still be given the identity. At each \(\ell\in\mathcal S\) take \(q\) sufficiently close to \(1\), so a cube root \(q^{1/3}\) close to \(1\) exists. Choose \(r\) close to
\[
                       q^{1/3}(1+4t_\ell^3)^{1/(12p)}
\]
for a sufficiently small nonzero \(t_\ell\in\mathbf Q_\ell\). This prescription may be taken \(1\bmod\ell^{v_\ell(m_0)}\). At primes over the rest of \(m_0\) also prescribe \(r\equiv1\). These unit congruences are compatible with complete splitting of \(r\) in \(L_0\) since they are trivial on the maximal abelian subextension. Chebotarev applied to the combined fields supplies infinitely many such \(r\); impose separately the original rational congruences on \(r\) from the pole tests, choosing \(q\) and the centers sufficiently close to \(1\) there. With \(v=q^{2p}\) first rescale \(C\) by \(v\); the new ratio \(u/v\) is near \((1+4t_\ell^3)^{1/2}\). Scaling by \(2t_\ell\) gives a curve near \(Y^2=X^3-3t_\ell^2 X+1+2t_\ell^3\). The latter has the desired marked \(N\)-torsion for all small \(t_\ell\), by finite étaleness in the smooth characteristic-zero family at \(0\) and the identity symplectic frame there. The marked condition stays open when choosing the rational congruence for \(r\). This proves the stated comparison for the same \(A_1\) at every designated finite place. Apply these finite local progressions before choosing the additional contact primes above, so that each new cyclotomic prime is unramified in the compositum already used. The negative-sign family consequently meets the specified finite local tests while its only candidate prime fails (3). At the detecting pole itself, the ordinary CM-unit ray is satisfied but the actual torsion of the fixed curve \(E_-\) has nonidentity Frobenius; no identity comparison with this fixed curve is asserted there. For the separate positive-sign family, the unmatched global branch is still subject to R2114 and the stated orientation test.


## 原输入与剩余量词

相邻范数消费者给一整个明确参数族的全 \(p>37\) 满射。负相位 Chebotarev 构造针对每一个固定候选 \(p\)，保全所列有限局部条件并使实际正接触支撑无界；它是新的原参数排除族，绝不是异常反例族。一般原 \(u,v\) 未必包含所需两个范数支撑，也未必具有检测相位。本页不把这些充分证书扩大为全输入覆盖。

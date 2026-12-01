# A moving maximal CM field, a horizontal 2-cycle, and its first Hilbert-class derivative on the fixed curve

**已证明。** 对每个充分大的研究素数 \(p\)，可显式构造 \(\gg 2^{p/2}\) 个不同的虚二次域 \(K\)，保留 \(X_0(32)\) 与 \(\chi_{137}\) 全属标记，且 \(2\) 上方理想的类阶恰为 \(p\)。下文给出真实水平 \(p\) 圈到完整类群一次导数的双迹公式，以及未分歧类群方向的 Selmer 判据。只要这些指定导数之一在模 \(p\) 非零，就有 \(\Sha(E_{137}/\mathbf Q)[p^\infty]=0\)。尚未证明该非零对无穷多个 \(p\) 成立。

## 1. Many distinct maximal fields for each prime

Fix \(X=X_0(32)\), pointed at infinity, \(E=X^{137}\) and \(V=E[p]\). The fixed rational isogeny from \(X\) to \(y^2=x^3-x\) identifies the \(p\)-primary arithmetic of \(E\) with that of \(E_{137}\) away from its fixed degree. The latter has two independent rational points. Set \(I=\mathbf Q(i)\). For a sufficiently large odd prime \(p\ne137\), take a positive odd integer \(a<2^{(p+2)/2}\) such that
\[
 v_{137}(a^2-2^{p+2})=1,\qquad p\nmid a^2-2^{p+2}.
\]
The square class of 2 modulo 137 is trivial. Fix a root modulo 137 and one of its lifts modulo \(137^2\) giving exact order one for the difference. In the resulting odd progression there are at most two forbidden classes modulo \(p\). The interval therefore gives \(\gg 2^{p/2}\) choices with an absolute positive constant and uniform error \(O(p)\).

Let \(K=\mathbf Q(\sqrt{a^2-2^{p+2}})\) and let \(d_K\) be its fundamental discriminant. Removing an odd square preserves residue one modulo 8 and preserves valuation one at 137. Thus \(2\) splits in \(K\), \(137\) ramifies, \(p\) is unramified, and \(d_K=137d'\) with \(d'<0\) another fundamental discriminant prime to 137. The character \(\gamma=\chi_{137}|_{G_K}\) is exactly the unramified genus character of this factorization. The algebraic integer \(\beta=(a+\sqrt{a^2-2^{p+2}})/2\) has norm \(2^p\) and odd trace. Its ideal is \(\mathfrak l^p\) for exactly one of the primes over 2, since it is not divisible by both. A nonreal integer of norm 2 forces \(|d_K|\le8\) by its discriminant, and no rational integer has norm 2. Hence \([\mathfrak l]\) has order exactly \(p\) in the maximal class group. In one such \(K\) there are only the two ideals \(\mathfrak l^p,\bar{\mathfrak l}^p\), either with generators differing by \(\{\pm1\}\). Conjugation gives the same trace and changing sign reverses it. Each positive \(a\) in this construction gives a distinct \(K\).

For the earlier fixed graph of \(E_{389}\), the norm-\(2^p\) maximal-order argument and the distinction between a single cycle and the entire class trace appear in [R296, §§3, 6–7](R296-closed-walk-maximal-p-class-and-complete-hilbert-trace.md). Here the congruence at 137 retains the fixed genus character and supplies the family size independently of a fixed observation graph.

The original horizontal cyclic 32-flag is the quotient by \(\mathfrak l^5\). Its \(p\) translates under \([\mathfrak l]\) are the five-consecutive-edge windows on the actual horizontal 2-isogeny cycle. This uses invertible ideals of the maximal order even when \(a^2-2^{p+2}\ne d_K\). We do not impose primality or squarefreeness of this integer.

## 2. Recovering the full Hilbert-class derivative from that cycle

Write \(G=\operatorname{Pic}(\mathcal O_K)\), \(s=[\mathfrak l]\) (or its inverse according to the Artin convention). There is a decomposition \(G=C\times A\), \(C=\langle\tau\rangle\) of order \(n=p^e\), with \(s=\tau^m\), \(m=p^{e-1}\). Indeed in elementary-divisor coordinates on \(G_p\), each nonzero component of \(s\) is \(p^{e_i-1}\) times a unit. Select the least \(e_i\) for such a component and take \(e=e_i\). Lift \(s\) under \(p^{e-1}\) with a unit in that coordinate and components divisible by \(p^{e_j-e}\) in the remaining nonzero coordinates. This lift has order \(p^e\), and its projection to the selected coordinate is an isomorphism, giving a direct complement. The complement can contain \(p\)-torsion and is traced integrally.

With the Artin action on marked points write \(x_1\) for the point attached to \(\mathcal O_K,\mathfrak l^5\), and set
\[
 P_1=b\,2(1-c)\sum_{a_0\in A}\gamma(a_0)a_0(x_1-\infty)
       \in E(H_K^A).
\]
Here \(c\) is actual complex conjugation, the formula uses the twist by \(\chi_{137}\), and \(b\) is one fixed torsion-killing integer independent of \(K,p\). Indeed the full signed genus trace is torsion. Its Gross–Zagier height is zero since its Rankin series factors as \(L(X^{137},s)L(X^{d'},s)\) and the first factor has order at least two at the center. Analytic order zero or one is excluded by the two fixed independent points and the analytic-rank-zero/one theorem. The full genus trace is in \(E(K)\). Its torsion is uniformly killed by one fixed integer: choose the good primes 3 and 5 of the fixed \(E\). Over any quadratic \(K\) their residue degrees are at most two, and good reduction injects the prime-to-3 and prime-to-5 torsion into \(E(\mathbf F_9)\) and \(E(\mathbf F_{25})\), respectively. Thus \(b=\#E(\mathbf F_9)\#E(\mathbf F_{25})\), enlarged by the fixed isogeny exceptions, annihilates every such torsion point. The same fixed multiplier is used at every later conductor. Exclude its prime divisors. In particular \(N_\tau P_1=0\) exactly.

For \(\xi\) of finite order \(k\), use \(N_\xi=\sum_{j<k}\xi^j\) and \(D_\xi=\sum_{j<k}j\xi^j\). Define \(B=\sum_{j<m}\tau^j\). In \(\mathbf F_p[C]\) one has
\[
 B^2D_s =
 \begin{cases}D_\tau,&e=1,\\D_\tau+N_\tau,&e>1.\end{cases}
\]
In fact \(B=(\tau-1)^{m-1}\), \(D_\tau=-\tau(\tau-1)^{n-2}\), \(D_s=-\tau^m(\tau-1)^{m(p-2)}\). When \(m>1\), the difference is \((\tau-\tau^m)(\tau-1)^{n-2}=N_\tau\). After application to \(P_1\) both formulas give the same full derivative. Arithmetically \(D_s B P_1\bmod p\) is invariant under \(s\), since \(N_sB P_1=0\), and therefore its Kummer class descends to the fixed field of \(s\) in \(H_K^A\). Corestriction from that intermediate field to \(K\), followed by restriction upstairs, supplies the second \(B\). There is no division by \(m\). No \(p\)-torsion occurs over these unramified fields, as follows from the local CM inertia argument below. Denote the resulting class by \(x_\tau\in H^1(K,V)^+\). Equivalently this is the degree-\(p\) quotient derivative on the full trace to that quotient, since the integral coefficient \(j\) reduces to \(j\bmod p\). The double trace above specifies which true order-\(p\) geometric cycle yields it even when \(s\in pG\).

The ordinary Hilbert-class construction in the case \(p\Vert h_K\) is described by Lazar Radičević, §§2.3–2.4. The double trace and the tests below retain arbitrary complementary factors and the physical genus character. [Radičević, original article](https://doi.org/10.1007/s40993-022-00374-1)

## 3. Choosing testing primes without splitting assumptions on the class group

Choose integral ideals \(\mathfrak a_i\) prime to the marked places representing generators of all cyclic factors of \(G_p\). Write
\(\mathfrak a_i^{p^{e_i}}=(\alpha_i)\). At an auxiliary rational prime \(\ell\) choose Frobenius conjugate to actual complex conjugation on
\[
 F_0=K\big(\mu_{p^{e_{\max}}},\,
           \alpha_i^{1/p^{e_i}},\bar\alpha_i^{1/p^{e_i}}\ (i)\big)
\]
and on the residual torsion field as required by the selected Kummer evaluations. Use the Galois closure as in this displayed formula, containing both conjugate sets of radicals. Make \(\ell\) inert in \(K,I\), avoid the given finite list, and require nonzero values in the prescribed conjugation-sign lines. These requirements are compatible. Over \(K(E[p],I)\) the cyclotomic part of \(F_0\) has successive elementary subquotients with trivial \(G_K\)-action; the radical part, after adjoining the roots of unity, has a filtration with subquotients of sums of cyclotomic one-dimensional characters. This follows by action on the ratios \(g(\alpha_i^{1/p^j})/\alpha_i^{1/p^j}\) in successive radical layers, since the radicands are fixed by \(G_K\). Thus its intersection with a residual evaluation extension with group \(V\), or \(V^2\) for independent classes, is trivial over the residual base. Every nonzero quotient of \(V^r\) there has a composition factor \(V\), an absolutely irreducible two-dimensional \(G_K\)-module. For large \(p\), irreducibility follows from the two different Gaussian inertial characters and the element of \(G_K\) interchanging them. At a Gaussian-inert \(p\) the characters are \(\omega_2,\omega_2^p\); at a split \(p\) they occur on the two axes with separately varying inertia at the two primes of \(KI\). Unramifiedness of \(K\) at \(p\) preserves these inertia images. They give the common scalar \(-I\), proving injectivity of restriction for the residual \(H^1\) by Sah and absence of \(p\)-torsion over ring class fields unramified at \(p\). The two opposite signs give independent classes. Composing a permitted evaluation in the kernel of the auxiliary radical/cyclotomic extension with actual \(c\) gives the desired nonzero square-Frobenius projections by \(1\pm c_V\), just as in the fixed-field Selmer test.

At such \(\ell\) the elements \(\alpha_i\) are \(p^{e_i}\)-th powers in \(\mathbf F_{\ell^2}^\times\), since the residue-degree-two Frobenius fixes all their roots. In the exact ring-class sequence the \(\ell\)-kernel is \(\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times\). The image of the \(p^{e_i}\)-th power of the lift of \(\mathfrak a_i\) in its \(p\)-part is consequently a \(p^{e_i}\)-th power. Correct that lift by the appropriate kernel element so that its \(p^{e_i}\)-th power is one. First project to the \(p\)-Sylow, which is canonical in a finite abelian group. The corrected ideal lifts give a section of the whole \(G_p\) with no division by its order. By CRT the corrections at distinct auxiliary primes can be chosen once, one prime at a time, and retained at every subsequent subset of the set of conductors. Conjugation inverts all sections. Prime-to-\(p\) factors are retained by their full Hall trace, with \(\gamma\) inflated from \(G\).

## 4. Comparing the unramified direction with classical ring-prime derivatives

At squarefree conductor \(j\) supported on these primes retain the lifted \(C\) and each ray factor \(C_\ell\) of order \(m_\ell=p^{v_p(\ell+1)}\). Trace all the other factors with the genus weight, including the part of \(A\) of \(p\)-power order. Use \(b\,2(1-c)\) throughout, with the same \(\mathfrak l^5\)-mark transported through conductor descent. Call the actual point \(P_j\), now on \(E\) over the product extension. Write \(Q_j=N_\tau P_j\), \(D_j=\prod_{\ell\mid j}D_\ell\). In each ray factor \(N_\ell P_j=0\) exactly because all \(\ell+1\) neighbors descend and \(a_\ell(X)=0\). This computation uses the prime-to-\(p\) multiplicities inside \(P_j\). The point \(Q_j\) is the classical full-parent point in the complementary ray extension. Its descended Kummer derivative is denoted \(c_j\).

For \(c_t\ne0\) the usual positive Selmer group has dimension at most two by two further inert testers. For \(c_{tu}\ne0\) the same bound follows with one further tester \(v\): if three positive dimensions existed, choose a nonzero class vanishing at \(t,u\), then detect that class and the negative \(c_{tu}\) jointly at \(v\); \(c_{tuv}^+\) gives the unique nonzero local pairing at \(v\). The sections above are extended compatibly for all these testers. The full fixed-curve proof of these local statements uses only the actual norm-zero relation and reduction of the complete descending neighbor circle, and applies after the Hall and complementary traces used here. At \(p\) the good curve is over an unramified local field; at \(2\) the residual local \(H^1\) vanishes for large \(p\); at 137 the genus twist is unramified over \(K\). At any other prime of \(d_K\) the curve is good and all these ring extensions are unramified. [Fixed-curve finite–singular comparison and usual Selmer bound](R1082-fixed-elliptic-quotient-angular-derivative-and-usual-selmer-bound.md)

Suppose now \(x_\tau\ne0\) but that every permitted classical \(c_t,c_{tu}\) vanishes. Set \(R_1=0\); for \(j=t,u,tu\), let \(pR_j=D_jQ_j\) in the original complementary ray field. Such a point exists because the ordinary Kummer derivative vanishes there, and is unique because the field has no \(p\)-torsion. For \(W_j=D_\tau D_jP_j\) the actual coboundary corrections on the cyclic generators, in the convention of subtracting the corrections from the Kummer cocycle of a division point upstairs, are
\[
 B_\tau=(n/p)D_jP_j-R_j,\qquad
 B_\ell=(m_\ell/p)D_\tau D_{j/\ell}P_j .
\]
Indeed \(pB_\xi=(\xi-1)W_j\). Their norms in their respective factors are zero: for \(\tau\) use \(nR_j=(n/p)D_jQ_j\). For commutation of \(\tau,\ell\) use the exact identity
\[
 (\ell_{\rm gen}-1)R_j=(m_\ell/p)D_{j/\ell}Q_j,
\]
obtained after multiplication by \(p\) and cancellation using vanishing of \(p\)-torsion. Other pairs commute by the same norm-zero calculation. These identities define an actual cocycle correction on the product, not merely a cohomological choice of zero faces. Thus \(W_j\bmod p\) gives a descended class \(x_{\tau j}\). Its conjugation sign is \((-1)^{\#\{\ell:\ell\mid j\}}\), by inversion of all the cyclic generators and \(cP_j=-P_j\); the extra term \(D_jQ_j\) at the \(\tau\)-face is \(pR_j\).

All old factors split at \((\ell)\) for \(\ell\mid j\), since the rational integer \(\ell\) defines the principal ideal there in every order of conductor prime to \(\ell\). The local cocycle on inertia at \(\ell\) thus uses \(B_\ell\) as displayed, with no \(B_\tau\) term. Choosing compatible generators and primes, reduction of each marked descending child gives
\[
 x_{\tau j}(\xi_\ell)
       =\Phi_\ell\,x_{\tau,j/\ell}(\operatorname{Fr}_{\ell^2})
             \quad\text{in }V ,
\]
where \(\xi_\ell\) is the normalized inertia lift, and \(\Phi_\ell\) includes the same quadratic twist sign as in the classical formula. To see that this compares the stated section-dependent sums, descend the \(\ell\)-flag of each lifted ideal using the section at \(j/\ell\). The \(\ell\)-component of an ideal lift merely permutes the children, all of which have the same Frobenius-parent reduction. The Hall trace at this edge supplies \((\ell+1)/m_\ell\); \(\operatorname{Fr}_{\ell^2}=[-\ell]\) supplies the remaining factor \(m_\ell/p\). The local class is transverse at the ramified testers and usual finite elsewhere, including at \(p\) by unramified descent for the good model. The Hilbert factor is unramified everywhere.

Choose \(t\) detecting \(x_\tau^+\). Then \(x_{\tau t}^-\ne0\). Choose a nonzero positive usual class \(y\) vanishing at \(t\), using the two fixed rational points. Choose \(u\) detecting \(x_{\tau t}\) and \(y\) jointly by §3. At \(u\) the singular \(x_{\tau tu}^+\) has nonzero pairing with \(y\), since its vector is in the negative Frobenius line, while the finite vector of \(y\) is in the positive line. At \(t\) the class \(y\) vanishes; every other place contributes zero by self-duality of the usual local condition. This contradicts global reciprocity. Consequently one of the classical \(c_t,c_{tu}\) must be nonzero and yields the stated Selmer bound. The known rank at least two and the Kummer sequence now give \(\Sha(E_{137}/\mathbf Q)[p^\infty]=0\).

Constructing the fields and cycles in §1 does not determine a nonzero \(x_\tau\). One needs the signed full-parent value of §§2–4 to survive divisibility by \(p\). Neither the cardinality of this family nor characteristic-zero non-torsion of individual CM points yields such a value.

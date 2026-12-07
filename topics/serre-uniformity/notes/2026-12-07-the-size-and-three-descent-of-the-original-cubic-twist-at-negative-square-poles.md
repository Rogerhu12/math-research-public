# The size of the actual cubic twist and its three-descent on the negative-square pole locus

Let \(p>37\), and let \(p^h\) be an attained nonsplit-Cartan depth for a non-CM rational elliptic curve in the negative-square pole case of the square-\(c_4\) comparison. In the coprime signed pole coordinates of that result assume \(a=u^2,\ b_0=-v^2,\ u,v>1,\ (u,v)=1,\ (uv,6)=1\). Put
\[
 S=u^2-v^2,\qquad D=u^2+v^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
\]
The sign convention exchanges \(u,v\) without affecting the assertions. We use the two-point result in [the original tangent note](2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md) and [its component-mass refinement](2026-12-07-the-split-pole-mass-and-the-two-rational-eisenstein-selmer-classes.md). The original Cartan field on this branch is \(M=\mathbf Q(\zeta_3)\). Let \(t\) be the number of split multiplicative primes of \(C\) in that result, let \(s=v_p S\), and set
\[
 R=\prod_{\substack{q\ge5\\3\nmid v_q S}}q,\qquad e=\max(0,h-\lfloor(s-1)/3\rfloor).
\]
Here \(s\ge2h\) by the original Tate conditions on \(u,v\). The elementary constants in Sections 1–5 are absolute and effective. The estimates in Sections 6–7 have constants depending on the indicated saving, with no explicit threshold claimed.

## 1. Two quantities belonging to the same curve

There is a positive cube-free integer \(b\) such that the true \(p^h\)-comparison target, up to a rational 3-isogeny, is
\[
 A:y^2=x^3+b^2 .
\]
It has the rational point \(T=(0,b)\) of order three. The isogeny has degree prime to \(p\) and preserves the Selmer groups and the orders of the two transported point classes. The tangent result on \(\mathbf Q\) gives a subgroup of \(\operatorname{Sel}_{p^h}(A/\mathbf Q)\) of cardinality at least \(c p^{2h}/(1+t)^2\). Its localization contains an element of order \(p^e\) at \(p\). Write \(R_2=\prod_{q\mid R,\ v_qb=2}q\). The actual parameter satisfies \(b\le36 R R_2\). The bounded factors here come from 2 and 3. Local signs which give the two possible exponents of a prime dividing \(R\) belong to this one \(b\).

We recall the local arguments for the precise normalization. At 2, \(w=v_2 S\ge5\) in this original case. Over an unramified extension one may choose \(\sqrt{D/2}\) since \(D/2\equiv1\bmod4\). For \(\lambda^3=4S\sqrt{D/2}\) substitute \(x=\lambda^2 X,\ y=\lambda^3(Y+1/2)\). The new equation is \(Y^2+Y=X^3-3S^2\lambda^{-4}X\), whose last coefficient has positive valuation \((2w-8)/3\). Thus the true inertia is killed by a tame cubic extension. The reference \(y^2=x^3+1\) is also good over a tame cubic at 2. In the two actual CM models all automorphisms used in comparing sixth roots commute with \(\mathcal O_M\). Therefore the quadratic component of their quotient character is unramified at 2. At every odd \(q\ge5,\ q\ne p\), away from \(S\) the target has unramified inertia or the source is Tate with its full \(p^h\)-torsion unramified. At \(q\mid S\) the source inertia has order one or three, read by the good \(j=0\) model after scaling. At \(p\), the true finite-level comparison with \(y^2=x^3+2DS^2\) gives the same quadratic component, which is unramified since \(p\mid S\) and \(2D\) is a square unit. For this last comparison the inertia quotient of the two basic good CM characters has order \(p+1\) and remains nontrivial after the common tame good extensions of degree dividing six. Matching the two CM lines cannot switch this quotient on that subgroup. This gives \(v_p b\equiv v_pS\bmod3\) on the square-coefficient model, including \(p\mid b\). The only rational squareclasses supported at 3 and unramified at 2 are \(1,-3\). The 3-isogeny of the \(j=0\) model sends its constant term \(d\) to \(-27d\), so one member has square constant term. At \(q\ge5,\ q\ne p\), the cube-free \(b\) has \(v_q b=0\) if \(3\mid v_qS\), and \(v_q b\equiv \pm v_qS\bmod3\) otherwise. This follows by comparing the two true inertia characters of the \(j=0\) good model, with \(\mu_3\) faithful on \(p^h\)-torsion. See also [the proof of the rational three-kernel for this comparison](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md).

## 2. Central nonvanishing gives a uniform upper bound

If \(L(A,1)\ne0\), then
\[
 \#\Sha(A/\mathbf Q)
 \ll b^{1/3} R^{1/2}\log(2R)
 \ll R^{5/6}R_2^{1/3}\log(2R).                                      \tag{1}
\]
This inequality includes the primes of additive reduction, in particular the case \(p\mid b\). Burungale–Flach, Corollary 2 and the sentence following its proof, proves the full rank-zero BSD formula for this rational CM curve. Its real Néron period is at least \(b^{-1/3}\Omega(y^2=x^3+1)\). Indeed the displayed integral equation scales to that curve over \(\mathbf R\), and the global minimal differential is a positive integral multiple of the displayed differential up to sign. Each Tamagawa factor is at least one and rational torsion has absolute bounded order. At \(q\ge5\) only primes dividing \(b\) may occur in the conductor, each with exponent two. The universally bounded conductor exponents at 2 and 3 give \(N_A\ll R^2\). In the nonzero case the root number is positive, and the Mellin split of the weight-two newform at \(1/\sqrt{N_A}\) gives
\[
 L(A,1)=2\sum_{m\ge1}\frac{a_m}{m}\exp(-2\pi m/\sqrt{N_A}).
\]
The bound \(|a_m|\le d(m)\sqrt m\), followed by partial summation of \(\sum_{m\le x}d(m)\ll x\log(2x)\), gives \(|L(A,1)|\ll N_A^{1/4}\log(2N_A)\). These estimates in the exact BSD formula give (1).

Rank zero and \(A(\mathbf Q)[p]=0\) identify the original Selmer subgroup with a subgroup of \(\Sha(A/\mathbf Q)[p^h]\). Since the latter is finite the Cassels pairing is perfect and alternating on its full \(p\)-primary group. An element of order \(p^e\) implies a group order divisible by \(p^{2e}\). If the measured subgroup is nonzero, the group order is divisible by \(p^2\) even when the measured cardinality bound is smaller than \(p^2\). Consequently in the nonzero \(L\)-value case one has
\[
 \max\{p^{2e},\, c p^{2h}/(1+t)^2\}\ll
 R^{5/6}R_2^{1/3}\log(2R).                                           \tag{2}
\]
If \(e>0\) or \(1+t<c_0p^h\) for a sufficiently small absolute \(c_0\), one may add \(p^2\) to the maximum. Thus, under either condition, \(R\le p^{12/7-\epsilon}\) forces \(L(A,1)=0\) for sufficiently large \(p\). By the CM rank-zero 3-converse of Burungale–Tian, Theorem 1.1, the \(3^\infty\)-Selmer group of this **actual** \(A/\mathbf Q\) then has positive corank. A computation showing minimal 3-Selmer rank excludes the original point. Corollary 8 of Burungale–Flach also directly gives BSD for the weight-two CM newform attached to \(A\). Their Corollary 2 applies over \(M\) with fixed field \(\mathbf Q\) and proves the stated rational formula at every prime.

## 3. A one-prime descent and the existing primitive Fermat exclusion

This one-prime application gives an explicit analytic bound for the two possible CM curves. The original one-prime locus in this section already has a stronger direct exclusion. Indeed R2 gives \(u=x^{p^h}\), \(v=y^{p^h}\). The two integers \(u-v,u+v\) have greatest common divisor two, and their 2-adic valuations are \(1,w-1\). If only one prime \(\ell\ge5\) has a noncubic valuation in \(S\), one of the two integers has all its odd valuations divisible by three under \(3\mid v_3S\). Since \(3\mid w-1\), it is a signed cube or twice one. Bennett–Vatsal–Yazdani, Theorem 8.1, excludes both equations \(X^p+Y^p=C_0 Z^3\) for \(C_0=1,2\) and \(|XY|>1\). In particular the later numerical case \(\ell=p\) supplies no additional original point exclusion. Independently, when \(p\) is the only active prime, the off-\(p\) conductor in the ramified comparison can be trivial. Section 4 allows different active primes in the two factors.

Assume in addition that \(w=v_2S\equiv1\bmod3\), \(3\mid v_3S\), and \(R=\ell\) is a single prime with \(\ell\equiv2,5\bmod9\). Then \(b=4\ell^j\) for one \(j\in\{1,2\}\), and \(L(A,1)\ne0\). In particular (2) holds with right side \(C\ell^{1/2+j/3}\log(2\ell)\). For either \(s\le3h\) or \(1+t<c_0p^h\), this proves
\[
                   p^2\ll \ell^{7/6}\log(2\ell).                     \tag{3}
\]
When \(j=1\) the exponent is \(5/6\). In the local alternative \(s\le3h\) the assertion has no restriction on the number or size of the poles. For example it excludes \(\ell=p\) with \(s=2,h=1,\ p\equiv2,5\bmod9\) for all sufficiently large \(p\) under the displayed contact conditions.

For the 2-part, \(3\mid w+2\) makes the above cubic scale available over the maximal unramified extension. Thus \(C\) and its matching \(A\) have good reduction after an unramified extension. The integral discriminant \(-432b^4\) of \(A\) then has valuation divisible by 12, which gives \(v_2 b=2\) for cube-free \(b\).

Here are details at 3, including units. Since \(u,v\) are prime to 3, set \(s_3=v_3S\ge1\) and choose \(b'=S\sqrt{2D}\in\mathbf Q_3\) by \(2D\equiv4v^2\bmod3\). Let \(\gamma^3=-b'^2,\ \lambda^4=3\gamma^2\). In \(x=\gamma+\lambda^2X,\ y=\lambda^3Y\), the reference \(A_{b'^2}\) has equation \(Y^2=X^3+(3\gamma/\lambda^2)X^2+X\). The scaled \(C\) differs by a linear coefficient of valuation \(2s_3/3\) and a constant of valuation \(2s_3/3-1/2\), both positive. This gives the same smooth special fibre and the same descent action. The affine translation in that action is integral since \(v_3(\zeta_3-1)=1/2\). The two models therefore give isomorphic representations on the prime-to-3 torsion at the specified \(p^h\). On inertia over \(M_3\) the reference \(A_1\) has only scalar characters, since it has good reduction over the tame quartic \(\lambda^4=3,\ \gamma=-1\), with the quadratic tame subextension contained in the maximal unramified extension of \(M_3=\mathbf Q_3(\sqrt{-3})\). It follows that the cubic Kummer characters of \(b,b'\) coincide or are inverse on this inertia. If one is trivial the other is trivial there as well. Their quotient with the appropriate sign is unramified and anticyclotomic, hence trivial on \(G_{M_3}\) because \(M_3/\mathbf Q_3\) is ramified quadratic. Restriction of rational cubic Kummer classes to \(M_3\) is injective. Thus \(v_3 b\equiv\pm s_3\bmod3\), which gives \(v_3 b=0\). This proves the asserted list of two possible \(b\)'s.

The local sign at 3 can in fact be fixed before the descent. In \(M_3=\mathbf Q_3(\sqrt{-3})\) take \(\lambda_0^2=\sqrt{-3}\). Over the totally ramified quadratic extension \(L=M_3(\lambda_0)\) the reference \(y^2=x^3+1\), in the coordinates \(x=-1+\lambda_0^2X,\ y=\lambda_0^3Y\), reduces to \(Y^2=X^3-X\). Its four \(\mathbf F_3\)-points give Frobenius polynomial \(T^2+3\). A degree-one Frobenius lift from \(G_L\) therefore has unequal cubes on the two reference CM lines modulo every \(p>37\). The cubic twisting characters of \(b\) and \(b'\) disappear on cubing. A switch of the two lines in the local comparison would interchange these two unequal cubes. This rules out a switch and proves \([b]_3=[b']_3\) with the fixed algebraic CM orientation. Cubic Kummer classes on \(\mathbf Q_3\) inject after extension to \(M_3\). These statements use the prime-to-three \(p^h\)-comparison at 3. For \(s_3=v_3S\ge2\), choose the square root satisfying \(\sqrt{2D}\equiv 2v\bmod9\), possible since \(2D=4v^2+2S\). Then \([b/S]_3=[2v]_3\). In Section 4, \(3\mid s_3\) and \(n_0=b/4\), so the test \(n_0\equiv\pm1\bmod9\) is equivalent to
\[
                    (v/2)(S/3^{s_3})\equiv\pm1\bmod9.
\]
This uses only the original integers.

For either \(j\), do the descent over \(M\) using \(\phi=1-\zeta_3\). Its kernel is generated by \(T=(0,b)\), and the descent function \(f=y-b\) has divisor \(3(T)-3(O)\). Up to inversion of the character, the descent image lies in \(M^\times/M^{\times3}\). At good primes away from 3 it is unramified. There is good reduction at 2, and the only candidates are therefore represented by
\[
        \zeta_3^i(1-\zeta_3)^k\ell^l \qquad (i,k,l\bmod3),
\]
using class number one and the inertness of \(\ell\). At the prime above 3, \(b\) is a unit. A positive valuation of \(y-b\) leaves \(y+b\) a unit, so \((y-b)(y+b)=x^3\) forces that valuation to be a multiple of three. If \(y-b\) has negative valuation then \(2v(y)=3v(x)\), with the same conclusion. The exceptional evaluations at \(T,O\) also have valuation zero, since \(f(-T)=-2b\) and the descent map is a homomorphism. This forces \(k=0\). At the prime over \(\ell\), the local Kummer image has size three by the local isogeny index formula: the differential multiplier \(1-\zeta_3\) is a unit and the local kernel has order three. The value \(f(-T)=-8\ell^j\) generates that image by its valuation. Since \(9\nmid\ell^2-1\), the unit \(\zeta_3\) is not a cube in the residue field; thus \(i=0\). The single remaining line is generated by the global torsion value \(\ell^j\). Hence \(\operatorname{Sel}_\phi(A/M)\) has exactly three elements. The Mordell–Weil quotient already contains the indicated torsion class, so it has no free \(\mathcal O_M\)-part and \(\Sha(A/M)[\phi]=0\). Since \(\phi^2\) is an associate of 3, the \(3^\infty\)-Selmer group has corank zero. The quadratic restriction to \(M\) preserves the vanishing of that corank over \(\mathbf Q\). Theorem 1.1 of Burungale–Tian now gives \(L(A,1)\ne0\), proving (3).

### The bound for \(\ell\le p\) has no unspecified threshold

For the two curves in Section 3 a global integral model is
\[
 Y^2+\ell^jY=X^3,\qquad \Delta=-27\ell^{4j}.
\]
At 3 the conductor exponent is at most three by the minimal discriminant bound (or Ogg's formula), at \(\ell\) it is two, and all other primes are good. Thus \(N_A\le27\ell^2\). The rational torsion has order three. Indeed for every auxiliary inert prime \(q\ge5\) of good reduction, the group has \(q+1\) elements. By Dirichlet one can choose such \(q\) with \(v_3(q+1)=1\), and, for any prescribed prime \(r\ge5\), with \(r\nmid q(q+1)\). There is no rational point of order two because \(16\ell^{2j}\) is not a rational cube. At \(\ell\) the displayed model is minimal, since the discriminant valuation is four or eight. The rational 3-torsion point specializes to its singular point. Its image in the component group has order three, so \(c_\ell\ge3\).

Let \(\Omega_1=\int_{-1}^\infty dx/\sqrt{x^3+1}\). The intervals \([-1,0],[0,1],[1,\infty)\) give \(\Omega_1\ge1+1/\sqrt2+\sqrt2\). The differential of the displayed model is twice that of the short equation \(y^2=x^3+16\ell^{2j}\) under \(x=4X,\ y=8Y+4\ell^j\). In particular its minimal real period is at least \(2\cdot4^{-1/3}\ell^{-j/3}\Omega_1\). With \(X_0=\sqrt{N_A}/(2\pi)\), comparison with the integral of the decreasing function \(x^{-1/2}e^{-a x/(2X_0)}\) gives
\[
 \sum_{b_1\ge1}b_1^{-1/2} e^{-ab_1/X_0}
 \le e^{-a/(2X_0)}\sqrt{2\pi X_0/a}.
\]
Writing \(d(m)=\sum_{ab_1=m}1\) in the Mellin series, and using \(e^{-z}\le(1+z)^{-1}\), gives
\[
 |L(A,1)|\le 2\sqrt{2\pi X_0}\log(1+2X_0)
 \le 2\,27^{1/4}\sqrt\ell\log(1+\sqrt{27}\ell/\pi).
\]
The exact rank-zero BSD formula, with rational torsion of order three and the Tamagawa factor \(c_\ell\ge3\), therefore yields
\[
 \#\Sha(A/\mathbf Q)<3.5\,\ell^{1/2+j/3}\log(1+1.66\ell).
\]
For \(p\ge41\) and \(\ell\le p\) this is smaller than \(p^2\). Indeed \(3.5\log(1+1.66\cdot41)<41^{5/6}\) and \(x^{-5/6}\log(1+1.66x)\) decreases for \(x\ge41\). Hence no \(p>37\) on this single-prime locus can have \(s\le3h\) and \(\ell\le p\). The same conclusion holds whenever the rational transported subgroup is nonzero, including the stated small-\(t\) alternative.

## 4. Two inert contact primes in different factors

Assume \(w\equiv1\bmod3,\ 3\mid v_3S\), and \(R=\ell_1\ell_2\) for distinct primes inert in \(M\), at least one of which is \(2\) or \(5\bmod9\). Allow \(\ell_1\mid u-v,\ \ell_2\mid u+v\), or the reverse. Write \(b=4n_0\), \(n_0=\ell_1^{j_1}\ell_2^{j_2}\) with \(j_i\in\{1,2\}\). If \(n_0\equiv\pm1\bmod9\), then \(L(A,1)\ne0\). In particular, if \(s\le3h\) or \(1+t<c_0 p^h\), then
\[
            p^2\ll n_0^{1/3}(\ell_1\ell_2)^{1/2}
                        \log(2\ell_1\ell_2).                          \tag{4}
\]
Taking \(p\nmid R,\ s=3,\ h=1\) gives a local alternative requiring no information about the split multiplicative primes. In this case the original two-division angle at \(p\) is unramified, since after a quadratic twist the source has good reduction there. The bare two-division near-linear window and (4) have different exponents. The ramified-direction theorem R2091 instead requires the two-division angle to ramify at \(p\). Statements about noncubic poles in R2040 and R2086 still charge such primes dividing \(uv\). Both \(S\) and \(D\) are allowed to have noncubic valuations in (4).

To prove the descent, its candidates over \(M\) are \(\zeta_3^a\ell_1^{d_1}\ell_2^{d_2}\) after the valuation test at 3. At an inert \(\ell_i\) with \(9\nmid\ell_i^2-1\), the other rational prime is a local cube, as is every rational \(\ell_i\)-adic unit. The same local index and torsion calculation as above gives \(a=0\). At 3, \(n_0\equiv\pm1\bmod9\) is a cube in \(\mathbf Q_3\), so scaling by its cube root reduces the descent to \(y^2=x^3+16\) and preserves the classes of the descent function. The nontrivial rational unit subgroup of \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\) is generated by 2 and meets the image of this descent over \(M_3\) trivially. Indeed an image class 2 would imply
\[
                           V^3-4U^3=16,\qquad U,V\in M_3 .
\]
Write \(\pi=1-\zeta_3\). Every integral unit cube is \(\pm1\bmod\pi^3\). If one of \(U,V\) has negative valuation then both have that valuation, say \(-k\); the valuation of \((V/U)^3-4\) is zero or two, while the equation requires \(3k\). Otherwise \(U^3,V^3\bmod\pi^3\) are in \(\{0,1,-1\}\). The rational integers modulo \(\pi^3\) give \(\mathbf Z/9\); no difference of an element of this set and four times another is \(16\bmod9\). This proves the assertion. One \(\ell_i\) is not a local rational cube at 3, so the two-dimensional rational exponent space has a one-dimensional kernel under this necessary local condition. Its nonzero torsion line \(n_0\) belongs to the kernel. Thus the whole \(\phi\)-Selmer group consists of that line and the same converse as in Section 3 gives \(L(A,1)\ne0\).

The criterion \(n_0\equiv\pm1\bmod9\) can also be certified using only the original integers without searching amongst possible matching curves. Suppose \(7\mid S\) and the local class of \(vS/2\) is trivial in \(\mathbf Q_7^\times/\mathbf Q_7^{\times3}\). Suppose further that an isomorphism
\[
       (\mathbf Z/9)^\times/\{\pm1\}\ \simeq\
                    \mathbf F_7^\times/\mathbf F_7^{\times3}
\]
takes each of \(\ell_1,\ell_2\) to its reduction in the group on the right. These two hypotheses imply \(n_0\equiv\pm1\bmod9\) for the actual exponents. To see this take \(b_7=S\sqrt{2D}\) over \(\mathbf Q_7\), using the square root congruent to \(2v\bmod7\). Scaling \(C\) by \(\lambda^3=b_7\) gives the same good \(j=0\) reduction and the same descent action as scaling \(A_{b_7^2}\); the extra linear coefficient has valuation \(2v_7S/3>0\). In the canonical pair of CM lines the Frobenius of \(y^2=x^3+1\) at 7 has eigenvalues \(-2\pm\sqrt{-3}\), of norm 7 and trace \(-4\). Switching these lines in a comparison between the two cubic twists would require the ratio of these eigenvalues to be in \(\mu_3\bmod p\); their cubes differ by \(18\sqrt{-3}\), so this cannot happen for \(p>37\). Consequently \([b]_7=[b_7]_7=[2vS]_7\). This makes \(n_0=b/4\) a cube at 7, hence a cube at 3 by the displayed agreement on each factor. The local small-prime conditions do not force the two active primes into the same one of \(u-v,u+v\). The bound applies with both primes variable. No existence of exceptional curves with these parameters is asserted.

The condition on \(R\) only tests positive contacts in \(S\). For the noncube graphs, conductor bounds which count every pole \(q\) with \(3\nmid v_qj(E)\) can charge independent primes dividing \(uv\). Estimate (3) does not charge their product. It imposes the stated alternatives on their number or on the actual depth at \(p\). It gives no unrestricted conclusion when both alternatives fail.

## 5. One inert prime and split contact primes

Keep \(w\equiv1\bmod3\) and \(3\mid v_3S\). Suppose first that \(R=r\ell\), where \(r\equiv2,5\bmod9\), \(\ell\equiv1\bmod9\), and \(r\) is a noncube modulo \(\ell\). Then \(L(A,1)\ne0\) for every choice of the actual two exponents in \(n_0=b/4=\ell^i r^j\). In particular (4) holds with these two primes whenever \(e>0\) or \(1+t<c_0p^h\). The local unit of \(n_0\) at 3 may be any of the three rational unit classes. The two indicated primes may divide different factors of \(u^2-v^2\).

Write \(\ell=\lambda\bar\lambda\) with the two primary generators of the prime ideals of \(\mathcal O_M\), each congruent to \(2\bmod3\). At \(\lambda\) the conjugate generator \(\bar\lambda\) is a cube. Here is a derivation using the version of cubic reciprocity for unequal prime norms. Let \(T=\lambda+\bar\lambda\), a rational integer prime to \(3\ell\). The character \(\chi_\lambda\) takes the same value on \(T\) and \(\bar\lambda\). Factor the rational ideal \((T)\) into its primary prime factors. Their generator product differs from \(T\) by a sign, since the factors of split rational primes come in conjugate pairs and those of inert primes are rational. Cubic reciprocity on these factors therefore gives \(\chi_\lambda(T)=\chi_{(T)}(\lambda)\). Complex conjugation sends this last value to its inverse and to \(\chi_{(T)}(\bar\lambda)\). Since \(\bar\lambda\equiv-\lambda\bmod T\) and \(-1\) is a cube, the values coincide. Thus both are one. This also covers \(T=\pm1\). The unequal-norm reciprocity statement used here is (1.1) of Friesen, Spearman and Williams.

The global \(\phi\)-Selmer candidates over \(M\) are generated by \(\zeta_3,r,\lambda,\bar\lambda\). The good model at 2 and the valuation of \(y-b\) at 3 prove this just as in Section 3. The image defined by \(y-b\) is stable under complex conjugation, since the function and \(T=(0,b)\) are rational. The conjugate isogeny differs from \(\phi\) by a unit of \(\mathcal O_M\). As 2 is invertible on this \(\mathbf F_3\)-space, a Selmer class has its invariant and anti-invariant parts separately in Selmer. The respective candidate spaces are
\[
             \langle\ell,r\rangle,\qquad
             \langle\zeta_3,\lambda/\bar\lambda\rangle .
\]
At each prime above \(r\ell\), the entire local image is the line generated by \(f(-T)=-8n_0\), by the local index calculation of Section 3. Its valuation is nonzero modulo three. For an invariant candidate \(\ell^x r^z\), divide by \(n_0^{x/i}\) to get a unit at \(\lambda\), where \(x/i\) is computed modulo three. Its residue \(r^{z-jx/i}\) must be a cube, so \(z=jx/i\). This leaves exactly the torsion line. For the anti-invariant candidate \(\zeta_3^a(\lambda/\bar\lambda)^d\), removal of \(n_0^{d/i}\) leaves the unit class
\[
                  \zeta_3^a\bar\lambda^{-2d}r^{-jd/i}.
\]
Here \(\zeta_3\) is a cube because \(\ell\equiv1\bmod9\), and \(\bar\lambda\) is a cube by the preceding calculation. The noncubic residue of \(r\) forces \(d=0\). Finally \(\zeta_3\) is a noncube at \(r\), where the unit part of the local line is trivial, so \(a=0\). The global Selmer group is precisely the torsion line. Section 3 now gives \(L(A,1)\ne0\). This argument is independent of the signs occurring in the original inertia comparisons.

The same criterion works with any number of split contact primes. Let \(R=r\prod_{i=1}^m\ell_i\), with \(m\ge1\), the same residue conditions for every pair \(r,\ell_i\), and primary \(\ell_i=\lambda_i\bar\lambda_i\). Suppose both \(\lambda_j,\bar\lambda_j\) are cubes modulo \(\lambda_i\) for \(i\ne j\). Write \(n_0=r^j\prod_i\ell_i^{i_i}\), with all exponents 1 or 2. At \(\lambda_i\) the invariant constraint on \(r^z\prod\ell_i^{x_i}\) is \(z=jx_i/i_i\). The anti-invariant constraint on \(\zeta_3^a\prod(\lambda_i/\bar\lambda_i)^{d_i}\) forces \(d_i=0\) independently at each \(i\). The place \(r\) kills \(a\). Again only the global torsion class survives, giving
\[
             p^2\ll n_0^{1/3}R^{1/2}\log(2R)
\]
under the same condition on \(e\) or \(t\), with the absolute constant of (1). The residue conditions themselves permit arbitrarily many unbounded contact primes. Inductively choose a new split prime completely split in the normal closure of the ray class field of \(M\) of modulus \(9\prod_{i\le m}\ell_i\). Its primary generator is \(-1\) modulo that modulus after choosing a generator of its trivial ray class. Cubic reciprocity in both conjugate primes gives the required pairwise cubes. Once the split primes have been chosen, Dirichlet's theorem gives an \(r\) in the required class modulo nine and in a noncube class modulo every \(\ell_i\). This constructs residue data for the test and makes no assertion that an exceptional curve realizes them.

## 6. A conductor bound from the CM character

Let \(\chi=\psi_b|\cdot|^{-1/2}\) be the unitary Hecke character of \(M\) whose central value is \(L(A,1)\). Its angular character is fixed. Write \(Q=\prod_{q\mid R}q^2=R^2\). Its conductor outside 2 and 3 has norm \(Q\). Indeed at each such rational prime dividing \(b\) the inertia twist is cubic and tame, at both primes if it splits and at the unique prime of degree two if it is inert. Its conductor at 2 and 3 is bounded absolutely. For every \(\epsilon>0\),
\[
 |L(A,1)|+|L'(A,1)|\ll_\epsilon R^{1/3+\epsilon}.                    \tag{6}
\]
Here the derivative is of the finite Hasse--Weil \(L\)-series in its arithmetic normalization. We give the fixed-local-type argument for (6), since the statement of Nelson's Theorem 1.6 requires trivial infinite component.

Use the cubic-moment argument for \(\sigma_0=\mathcal I(\chi)\) in P. D. Nelson, *Eisenstein series and the cubic moment for \(\mathrm{PGL}_2\)*, pp. 22--26 of the 77-page manuscript, in particular Remark 4.6(ii), the proof headed “The case of Theorem 1.6”, and equations (4.7)--(4.9). Put the complex place and **all** places over 2 and 3 into \(S_0\). At each of these places the representations \(\mathcal I(\chi_v|\cdot|_v^{it})\), for \(|t|\le 2\), are in a fixed compact set of unitary principal series. At the finite places their restrictions to the units range over a finite set. At the complex place the weight is the fixed CM weight and only the bounded continuous parameter varies. Use the basic nonnegative weights of that remark, positive at any prescribed unitary generic representation. A finite sum majorizes the indicated compact set. The corresponding dual transforms are bounded and have bounded conductor support at the finite places and rapid decay at the infinite place. These majorants have no dependence on \(R\).

At the remaining ramified places \(v\), use exactly the weights of Nelson's Proposition 3.3 with \(Q_v=C(\chi_v)\). The conductor exponents are all one, so there are no terms from the atypical support in that proposition. Unramified places use the spherical weight. The fourth-moment estimate (4.6) then gives (4.7) with right hand side \(O_\epsilon(Q^{1+\epsilon})\): the fixed \(S_0\) contributes only a constant. The degenerate terms have the same bound by (4.9) and Section 15, whose constants allow the fixed choices of basic weights. If \(R=1\) there are only finitely many curves and one enlarges the constant. Positivity on the primary side now gives a bound \(O_\epsilon(Q^{1+\epsilon})\) for the integral over a unit interval of \(|L(1/2+it,\chi)|^6\), with the continuous-spectrum denominator absorbed by the usual \(L(1+2it,\chi^2)\ll_\epsilon Q^\epsilon\). The squared character has nontrivial angular weight. The omitted finite Euler factors cost \(O_\epsilon(Q^\epsilon)\), uniformly on that interval. The local-mean-to-value estimate in the Eisenstein case of (4.8) gives \(|L(1/2+it,\chi)|\ll_\epsilon Q^{1/6+\epsilon}\) for \(|t|\le1\). This uses only compact archimedean types. No uniformity in growing angular weight or unbounded small-prime conductor is required here.

For the derivative, apply the three-lines estimate on \(1/2\le\Re s\le 3/2\) to \(L(s,\chi)\exp((s-1/2)^2 A)\) with \(A\) a sufficiently large constant times \(\log(2Q)\). On the central boundary \(|\Im s|\le1\) use the preceding bound, and outside it use convexity and Gaussian decay. On the right boundary the Dirichlet series is absolutely bounded before the exponential factor. Interpolation at distance \(O(1/\log(2Q))\) from the central line costs an absolute factor. On the left half of this disk use the functional equation, including its bounded gamma quotient and its conductor factor \(O(1)\). Cauchy's formula on the disk gives the derivative estimate with a logarithm absorbed in \(\epsilon\). The conjugate character obeys the same compact-type bounds. As an independent bound for the central value, L. Yang, *Relative trace formula and twisted \(L\)-functions: the Burgess bound*, Corollary 1.2 (1.3), gives \(O_\epsilon(Q^{3/16+\epsilon})\) directly for arbitrary unitary Hecke characters.

Consequently, if \(L(A,1)\ne0\), the maximum on the left of (2), including \(p^2\) under its stated nonzero-subgroup hypothesis, satisfies
\[
 \max\{p^{2e},\,c p^{2h}/(1+t)^2\}\ll_\epsilon
                   R^{2/3+\epsilon} R_2^{1/3}.                         \tag{7}
\]
Thus \(R\le p^{2-\epsilon}\) forces \(L(A,1)=0\) whenever \(e>0\) or \(1+t<c_0p^h\), for all sufficiently large \(p\) depending on \(\epsilon\). Bounded \(R_2\) permits \(R\le p^{3-\epsilon}\). The same improvements apply in Sections 4 and 5 when their descent proves nonvanishing. The previously explicit elementary constant in Section 3 does not use any subconvexity theorem. No numerical value for the power-saving thresholds in (7) is asserted.

## 7. The two-division field of the comparison curve

Suppose \(b\notin\mathbf Q_3^{\times3}\), and put \(F=\mathbf Q(\sqrt[3]b)\). This is the cubic field of a nonzero point of \(A[2]\), since the roots of \(X^3+b^2\) have the same fields as the corresponding cube roots of \(b\). If the two division fields of \(A\) and \(C\) agree, \(F\) is also a cubic field of an actual nonzero point of \(C[2]\). The cubic field of the three-partition of \(C[3]\) is a different construction.

If the ordinary class number of \(F\) is odd, the following statements hold.

* If the root number of \(A\) is \(+1\), then \(L(A,1)\ne0\). In particular (7) applies.
* If the root number of \(A\) is \(-1\) and \(v_2b=2\), then the analytic rank and the Mordell--Weil rank of \(A/\mathbf Q\) are both one.

Here is a direct verification of the two-descent. The Kummer map in \(F^\times/F^{\times2}\) uses \(x-\alpha\), where \(\alpha^3=-b^2\), with square norm. The local classes have even valuations at all prime ideals. If \(q\mid b\), the cubic polynomial is irreducible over \(\mathbf Q_q\), because \(3\nmid v_qb\). Its root field is totally ramified by the denominator of the root valuation. The square norm forces the unique valuation to be even. The same argument applies at 3 when \(3\mid b\). If \(3\nmid b\), the noncube assumption again gives irreducibility at 3. Its degree-three root field cannot be unramified, since the unramified cubic extension is Galois whereas the polynomial's nonsquare discriminant has squareclass \(-3\). Thus 3 has a single place with residue degree one. For every other prime, including 2 if \(b\) is odd, the integral root algebra for \(X^3+b^2\) is unramified with separable reduction. If \(v_qx<0\), then \(2v_qy=3v_qx\), so all valuations of \(x-\alpha\) are even. If \(x\) is integral, at most one place can divide \(x-\alpha\); that place has residue degree one, and its valuation is even by the square norm. The usual value at a local two-torsion point follows by continuity from nearby points. These calculations yield the upper bound
\[
        \dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)
              \le 1+\dim_{\mathbf F_2}\operatorname{Cl}(F)[2].
\]
Indeed the square ideal defines a 2-class, and its kernel is contained in the units positive at the unique real embedding modulo squares, of dimension one. This is the elementary upper-bound direction of the cubic-field description of two-descent; compare Barrera Salazar, Pacetti and Tornaría, *On 2-Selmer groups and quadratic twists of elliptic curves*, §2.

When the class number is odd, 2-parity and \(A(\mathbf Q)[2]=0\) give Selmer dimension zero for root number \(+1\), and one for root number \(-1\). The former case gives the first assertion by the Burungale--Tian zero-corank theorem. In the latter case the nonzero Selmer class is a totally positive unit modulo squares. If its localization at 2 vanished, this unit would be square in every completion over 2. Its square root would give a nontrivial quadratic extension of \(F\) split at the dyadic and real places and unramified at all odd places. This contradicts the odd class number. Consequently the class has nonzero localization at 2. If \(b=4b_1\) with \(b_1\) odd, the rational model \(Y^2+b_1Y=X^3\) has good supersingular reduction at 2. Burungale and Skinner, Corollary A.2 in the appendix to Alpöge--Bhargava--Shnidman, now gives the second assertion with genuine analytic rank one. Both local hypotheses of their corollary have been used.

### A consequence using the rank-one BSD preprint

The following addition uses Theorem 1.1 of the November 2026 preprint of Wan, Xiang and Xu on the **full** rank-one BSD formula for rational CM curves. Equations (6)--(7) and the two sign assertions above are independent of this preprint.

Assume only that \(A\) has analytic rank one. The cited formula gives
\[
 \#\Sha(A/\mathbf Q)\operatorname{Reg}(A/\mathbf Q)
                \ll b^{1/3}|L'(A,1)| .
\]
The regulator is bounded below by an absolute positive constant. Indeed a generator maps under the cubic-twist isomorphism to a nontorsion point of \(y^2=x^3+1\) of degree at most three, with unchanged canonical height. Northcott finiteness gives the positive lower bound on this fixed curve. A stronger lower bound of order \(\log(2R)\) follows directly: its new \(x\)-coordinate is \(x_0/b^{2/3}\) with \(x_0\in\mathbf Q^\times\). For every \(q\mid R\), the valuation of \(x_0^3/b^2\) is nonzero. Half the sum of the absolute logarithmic valuations is the rational logarithmic height, so \(h(x_0^3/b^2)\ge(\log R)/2\). The bounded difference between the fixed curve's canonical height and half its \(x\)-height gives the assertion for large \(R\).

The rank-one rational Mordell--Weil quotient modulo \(p^h\) has size \(p^h\). Therefore
\[
        \#\Sha(A/\mathbf Q)[p^h]\ge c\, p^h/(1+t)^2 .
\]
When \(1+t<c_1p^{h/2}\), this group is nonzero and the alternating Cassels pairing forces \(p^2\mid\#\Sha(A/\mathbf Q)\). The rank-one BSD formula and (6) then give the same power-saving exclusions as (7). Thus with this additional preprint input, \(1+t<c_1p^{h/2}\) and \(R\le p^{2-\epsilon}\) imply analytic rank at least two for large \(p\), and at least three if the sign is negative. If \(b\notin\mathbf Q_3^{\times3}\), \(h_F\) is odd and \(v_2b=2\), the preceding two sign assertions instead force rank zero or one. Under these same size conditions the original point is therefore excluded for either sign. The original restriction on \(t\) is required on the rank-one side.

## References

* P. D. Nelson, *Eisenstein series and the cubic moment for PGL(2)*, §§4.3–4.7, especially pp. 22–26. https://arxiv.org/pdf/1911.06310#page=22
* L. Yang, *Relative trace formula and twisted L-functions: the Burgess bound*, Corollary 1.2. https://arxiv.org/pdf/2305.10719#page=3
* D. Barrera Salazar, A. Pacetti and G. Tornaría, *On 2-Selmer groups and quadratic twists of elliptic curves*, §2. https://arxiv.org/abs/2001.02263
* A. Burungale and C. Skinner, Appendix A, especially Corollary A.2 and Remark A.5, in L. Alpöge, M. Bhargava and A. Shnidman, *Integers expressible as the sum of two rational cubes*. https://people.math.harvard.edu/~alpoge/papers/integers%20expressible%20as%20the%20sum%20of%20two%20rational%20cubes.pdf#page=48
* X. Wan, Z. Xiang and R. Xu, *The Birch and Swinnerton-Dyer formula for CM elliptic curves of analytic rank one*, preprint, Theorem 1.1. https://arxiv.org/abs/2611.29641

* C. Friesen, B. K. Spearman and K. S. Williams, *Another proof of Eisenstein’s law of cubic reciprocity and its supplement*, Rocky Mountain Journal of Mathematics 16 (1986), equation (1.1). https://people.math.carleton.ca/~williams/papers/pdf/141.pdf

* M. A. Bennett, V. Vatsal and S. Yazdani, *Ternary Diophantine equations of signature (p,p,3)*, Theorem 8.1. https://personal.math.ubc.ca/~bennett/paper33.pdf
* A. Burungale and M. Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Theorem 1.1 and Corollary 2. https://arxiv.org/abs/2206.09874
* A. Burungale and Y. Tian, *A rank zero \(p\)-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, Theorem 1.1, Annals of Mathematics 203 (2026), 1–13. https://annals.math.princeton.edu/2026/203-1/p01

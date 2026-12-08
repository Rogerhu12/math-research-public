# R1382 — 原负主单位特化与固定驯字符的参考塔

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-negative-principal-unit-specializations-and-the-fixed-tame-reference-towers.md)。以下保留全部证明正文。

# Negative principal-unit weights of the same signed CM class and an exact tame reference tower

Use the notation of [the opposite chart](../notes/2026-12-08-the-opposite-period-chart-and-the-tame-central-values-of-the-original-supersingular-branch.md). The curves are \(D:y^2=x^3-648\) and the rank-zero reference \(R_0:y^2=x^3+5625\), \(K=\mathbf Q(\sqrt{-3})\), and \(p\equiv5\bmod6\) is sufficiently large. Write \(e=p+1,\ q=p^2\), \(u_C=\rho_C/\bar\rho_C\) for the quotient of the two CM \(p\)-adic Tate characters, and \(\xi_C=\operatorname{Teich}(u_C)\). The principal-unit character \(u_C/\xi_C\) is independent of \(C\), as the quotient for the two curves differs by a prime-to-\(p\) root of unity. For \(a\ge1\) such that \(e\nmid a\), put
\[
       j=a-1,\qquad \nu^-_a=\langle u_C\rangle^{-a}.
\]
The two primitive conductor-\(f_Cp\) central values \(H_C^-(a-1;p)\) in the opposite chart use the actual finite character \(\xi_C^a\). They satisfy the following relative comparison at the original inert prime:
\[
 v_p\frac{H_D^-(a-1;p)}{H_{R_0}^-(a-1;p)}
   =v_p\frac{\mathscr L_D(\nu^-_a)}{\mathscr L_{R_0}(\nu^-_a)}
                   \qquad(H_{R_0}^-(a-1;p)\ne0).                   \tag{1}
\]
Here \(\mathscr L_C\) is the original Rubin signed function of the curve. The denominator on the right is an integral unit. When the reference on the left vanishes, the numerator vanishes too.

For every \(a=p^r,\ r\ge0\), the reference on the left is nonzero and has exact valuation
\[
 v_p H_{R_0}^-(p^r-1;p)
       =v_p((p^r-1)!)+p^r/(p+1)-p^r+1.                              \tag{2}
\]
At \(r=0\) this gives \(1/(p+1)\). At all **even** \(r\) the finite character is exactly the same \(\xi_C\) as at this genuine weight-two value. If \(d_p=\operatorname{ord}_{\gamma-1}\mathscr L_D\) and \(b_p=v_p([(\gamma-1)^{d_p}]\mathscr L_D)\), the left side of (1) at \(a=p^r\) is \((r+1)d_p+b_p\) for sufficiently large \(r\). For all \(a\) with nonzero reference it is at least \((1+v_pa)d_p\). In particular an infinite usual primary group of \(D\) requires that this last lower bound hold with \(d_p\) replaced by \(4\).

## The two tensors and the finite layer

Take the coefficient convention of [the positive-weight signed comparison](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md): the coefficient of the original elliptic-unit class before the conjugation identification in BKO (3.1) is \(T_C^{-1}(1)\). Specialization at \(\nu\) applies the further tensor character \(\nu^{-1}\) to the class. The principal-unit character factors through the anticyclotomic \(\Gamma\). This follows either from class number one and the local norm quotient or by removing the prime-to-\(p\) character from \(u_C\). Its value at a topological generator satisfies
\[
                   v_p(\nu^-_a(\gamma)-1)=1+v_pa:
\]
the logarithm of \(\langle u_C\rangle(\gamma)\) generates \(p\mathcal O_{K,p}^{-}\) over \(\mathbf Z_p\). Use the same orientation in both signed functions.

The specialized coefficient before and after the nontrivial automorphism of the **external** coefficient ring \(\mathcal O_{K,p}\) is respectively
\[
 T_C^{a-1}\bar T_C^{-a}(1)\xi_C^{-a},\qquad
 T_C^{-a}\bar T_C^{a-1}(1)\xi_C^{a}.                                \tag{3}
\]
Conjugating this coefficient changes neither the places of the ray tower nor the order of its transfers. On scalars in the signed function it conjugates the entire specialized value, which preserves its valuation at the unique place of \(K\) over \(p\). In particular the second tensor has the positive ordered Tsuji indices \(k=a,\ j=a-1\), and contains a generally nontrivial *finite* character. The Hecke character at \(s=0\) is
\[
       \phi_C^{-a}\bar\phi_C^{a-1}\xi_C^a
            =\Psi_{C,a-1,p} N^{-a}.
\]
The specialization of the ray elliptic unit is precisely the direct twist by (3). Modulo any integral power of \(p\), the further principal-unit twist factors through a finite level of the original \(\Gamma\)-tower. Apply the projection formula for transfer there, then take the inverse limit. The coefficient-conjugate generator of the Tate module is still the same underlying compatible family of division points, now in the conjugate coefficient module. This argument starts with the ray Kummer class and therefore preserves the true source used in the signed decomposition.

At the inert completion take the common first LT field \(L=K_p(C[p])\). The two curves are CM-linearly isomorphic over \(K_p\): a rational unit \(d_D/d_{R_0}\) has a cube root in \(\mathbf Q_p\), and this root has a square root in \(K_p\). Thus \(L\) and the two local characters \(\xi_C\) agree. One can form the following scalar functional without dividing by a Gauss sum. Restrict the second tensor class in (3) to \(L\), strip off its now trivial finite tensor in a fixed basis, take the dual exponential for \(T_C^{-a}\bar T_C^{a-1}(1)\), and use the Néron frame of its \(\operatorname{coLie}(C)^{\otimes(2a-1)}\) factor. The value lies in the \(\xi_C^{-a}\)-eigenspace of \(L\). Restriction, the basis, and coefficient conjugation are the same operations on the actual two localized signed generators; no rational generator has replaced an integral one.

This target is a ramified line with a specific lattice. In the LT model with parameter \(-p\) and multiplication \(X^q-pX\), a primitive first-layer parameter \(\theta\) satisfies \(\theta^{q-1}=p\), and inertia acts on it by the Teichmüller lift of its residual multiplier. Indeed the \(\mu_{q-1}\)-action is scalar in this model, and the principal units fix the first layer. Equivalence of LT groups with this parameter identifies their first fields and changes compatible generators by units. For \(g\) acting by residual multiplier \(u\), \(\xi_C(g)=\operatorname{Teich}(u)^{1-p}\). If \(b\) is the least nonnegative residue of \((p-1)a\) modulo \(q-1\), the eigenspace is \(\theta^b K_p\) and its integral lattice is \(\theta^b\mathcal O_{K,p}\). This also follows at once from the integral Eisenstein basis \(1,\theta,\ldots,\theta^{q-2}\). In particular the cost of division by an integral generator is \(b/(q-1)=\{a/(p+1)\}\), common to the two curves. For computing (1) the values can simply be compared in \(L\) before this division.

## Explicit reciprocity with the original tame character

Use [Tsuji, Theorem 4.1, Proposition 1.7, Theorem 1.4, and the stated finite-character application](https://swc-math.github.io/notes/files/DLSTsuji1.pdf), or Theorems 6.3 and 12.8 of the [full paper](https://doi.org/10.1515/crll.2004.022). The finite character can be used here since \(k-j=1\). At LT layer one the scalar for the derivative of the translated theta unit is
\[
                 \frac{(-1)^j}{j!}(-p)^{-a}(-p)^{a-1}
                             = \frac{(-1)^j}{(-p)j!}.
\]
Here the CM derivative \(J_j\) itself includes \(j!\). In taking the finite twist, restriction of the transfer is the sum over the entire first-layer group: for \(x\) in the untwisted class over \(L\), restriction of transfer of \(x\otimes e_{\xi^a}\), stripped of \(e_{\xi^a}\), is \(\sum_g \xi(g)^a\,gx\). There is no nonzero trivial-character correction from the omitted identity point of the *elliptic* group. Indeed the sum is over nonzero \(p\)-division points \(P_u\), \(u\in\mathbf F_q^\times\), and \(\xi(u)^a\) is nontrivial because \(e\nmid a\). If one instead uses the idempotent averaged by \(q-1\), its factor \(q-1\) is a common \(p\)-unit.

For detail on the full primitive central value read by this formula, the Tsuji derivative at an old mark plus \(P_u\) is the previous lattice kernel \(j! A_C^{-j}\bar z^j/z^{j+1}\), with \(A_C=\sqrt3|\Omega_C|^2/(2\pi)\). In (3), the finite parts of the algebraic twist and \(\xi_C^a\) at the old units multiply to \(\epsilon_C\), as follows also from \(\phi_C^{-a}\bar\phi_C^{a-1}\xi_C^a\). In the lattice labeling, the complete sum at \(u\) thus has the old weight \(\epsilon_C\), up to a common root of unity from the chosen old primitive generator. The first-layer points have multiplier \(\operatorname{Teich}(u/\bar u)^a\), precisely the one in the opposite chart. Summing over the \(u\) in a fixed projective line and then over all lines gives that chart's weighted superlattices: the added zero point has total coefficient zero. Equivalently, write \(z=(\Omega_C/(f_Cp))b'\); the full lattice sum runs over every \(b'\) prime to \(f_Cp\). Its weight is \(\epsilon_C(b')\operatorname{Teich}(b'/\bar b')^a\) times a fixed unit determined by the starting generators. The six associates give the ideal sum in (1) of the opposite-chart paper. The residue-field Frobenius correction in Tsuji's formula acts on old marks by \([-p]^{-1}\) at this unramified CM completion and contributes only a root of unity to their full old character. The unit change of primitive \(p\)-torsion generator gives another Teichmüller factor. In particular the base Euler \(1+1/p\) in the positive, unramified character comparison is absent: the \(p\)-factor of this character of conductor \(f_Cp\) is one.

One may begin with a common old modulus supported at \(2,3,5\), as in the positive-weight comparison. At the extra \(5\) for \(D\), \(\phi_D((5))=\bar\phi_D((5))=-5,\ \xi_D((5))=1\), so the imprimitive factor at zero is the same \(6/5\). Both curves are already ramified at \(2,3\). Smoothing by a fixed rational \(c\equiv1\) at the common old modulus gives \(c^2-c\), since every anticyclotomic ratio and its finite part are trivial on this rational ideal. It can be divided out away from its fixed prime factors. Consequently, in the level-one target *before* division by \(\theta^b\), the valuation of the scalar attached to the actual class on \(C\) is
\[
                    v_p H_C^-(j;p)-1-v_p(j!).                       \tag{4}
\]
A Betti or Tate generator change contributes only fixed old factors, their powers, and units of the local Tate coefficient ring. There is no assertion that \(j!\), \(-p\), or \(\theta^b\) is a unit.

The signed localization is \(\mathscr L_C v_{+,C}\). The CM isomorphism over \(K_p\) identifies the two integral signed lines, since their definitions use the finite characters of each parity and functorial local Kummer/dual-exponential maps. Choose corresponding bases or retain a \(\Lambda^\times\) in this identification. On the Néron coefficient frame the isomorphism scales by a unit, also after any of the tensor powers in (3). It follows that the valuation of the functional on the two specialized bases is the same, including the first-layer eigenspace just described. The reference \(\mathscr L_{R_0}\) is an integral unit by BKO Corollary 4.11(i) as used in the positive comparison. Formula (4) gives (1) by cancellation. If the reference functional vanishes on its original class, it vanishes on its basis, hence on the transported numerator class. This also proves the stated zero case.

## A reference at every height, with fixed finite character on two subtowers

At a simple root of the first period \(A\) in the opposite chart, retain the residue \(\bar R\) of the scaled root and write \(s=\bar R v,\ X=\bar R Y\) in the reduction \(v=1/X+a_0X^p\), \(a_0\bar R^{\,p+1}=-1\). Then \(Y(0)=1\) and
\[
                          Y^{p+1}+sY=1 .
\]
Thus the residual coefficient of degree \(j+1\) of the full reference function in that chart is \(H_{R_0}(0)\bar R^{j+1}[s^j]Y\). Indeed each root contributes the same number after multiplication by its prescribed \(\tau^{-j-1}\). This holds in all degrees, using the whole implicit reduction, and not merely the truncated expansion through degree \(p-1\).

Lift the equation to \(\mathbf Z_p[[s]]\) with constant 1, uniquely by Hensel. Its reduction is \(Y\). Lagrange inversion applied to \(sY=s(1-sY)^{1/(p+1)}\) gives
\[
 [s^j]Y=\frac{(-1)^j}{j+1}\binom{(j+1)/(p+1)}{j}
       =\frac{(-1)^j}{(p+1)j}
           \binom{(j+1)/(p+1)-1}{j-1}\quad(j>0)
\]
after reduction of the integral coefficient. When \(j=p^r-1,\ r\ge1\), the second denominator is a unit and the upper binomial parameter is \(-1\bmod p^r\). Lucas's congruence extends to \(\mathbf Z_p\) in the upper parameter by continuity. The binomial is then \((-1)^{j-1}\bmod p\), so the displayed coefficient is \(1\bmod p\). The coefficient at \(j=0\) is \(1\) too. The opposite-chart comparison with \(v_p(\mu)=1/e\), \(v_p(\alpha)=1\) now proves (2).

Finally \(\mathscr L_D\ne0\) by the positive-weight comparison and nonvanishing at sufficiently high weights. For \(a=p^r\) the augmentation argument \(\nu^-_a(\gamma)-1\) has valuation \(r+1\). Writing the signed function as \(t^{d_p}(c_p+tG_p(t))\) with \(c_p\ne0\), the first coefficient has strictly smaller valuation than the remainder for \(r+1>v_p(c_p)\). Apply (1) and (2). Since \(\xi_C\) has order dividing \(p+1\), its \(p^r\)-th power is \(\xi_C\) or \(\xi_C^{-1}\) according to the parity of \(r\). This establishes an absolute tower formula in each of two fixed finite tame characters at the chosen prime. No estimate here bounds \(d_p\) at infinitely many distinct primes.

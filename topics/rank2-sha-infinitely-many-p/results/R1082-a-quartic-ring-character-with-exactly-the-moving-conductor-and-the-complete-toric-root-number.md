# A quartic ring character with exactly the moving conductor and the complete toric root number on the new axes

**已证明。** 在判别式 \(-7\) 的惰性辅助素数射线上，可同时保留原研究素的环类坐标与高斯射线条件，并使改换环面后的四次角和每一个本原 \(p\) 角具有真实全局 Hecke 角色。四次角色在 \(\mathbf Q(\sqrt{-137})\) 上的有限导子恰为 \(q\)，\(p\) 角来自另一虚二次子域 \(\mathbf Q(\sqrt{-959})\)。两者在同一原局部坐标上相乘。全部允许的无穷权都可匹配中央特征，对应的完整八次 CM Hecke \(L\) 函数在中心具有正号。

Write \(I=\mathbf Q(i)\), \(K=\mathbf Q(\sqrt{-7})\), \(F=\mathbf Q(\sqrt7)\), \(F_0=\mathbf Q(\sqrt{137})\), \(I'=\mathbf Q(\sqrt{-137})\), \(K'=\mathbf Q(\sqrt{-959})\) and \(H'=F I'=F K'\). The shell is the inert-\(K\), split-\(I\) shell on the subray \((137/q)=+1\); thus \(q\) is inert in \(F,K'\) and splits in \(I'\). The weight in the actual new split coordinate \(w\in\mathbf F_{q^2}^{\times}\) has a measured component in the character
\[
       \omega(N_{\mathbf F_{q^2}/\mathbf F_q}w)\,\eta(w),
\]
where \(\omega\) has order four on \(\mathbf F_q^\times\) and \(\eta\) is on the actual \(p\)-primary quotient of \(\mathbf F_{q^2}^\times/\mathbf F_q^\times\). The full Fourier coefficient and its valuation at a primitive \(p\) angle are given in [the change of torus on the original inert shell](R1082-a-primitive-quartic-fourier-coefficient-after-changing-the-torus-of-the-original-inert-shell.md). The new requirements below cost a fixed finite set of study primes.

## A common choice of the auxiliary prime

Fix \(p\equiv7\bmod8\) split in \(K\), with \((137/p)=-1\), and \(m=p^M,\ M\ge1\). In addition to \(q\equiv-1+p^M\bmod p^{M+1}\) impose complete splitting in the normal closure \(B\) of the narrow \(2^7\)-ray class field of \(F_0\). Then a prime above \(q\) has a totally positive generator congruent to \(1\bmod 2^7 O_{F_0}\). Since \(O_{F_0}=\mathbf Z[(1+\sqrt{137})/2]\), we obtain integers
\[
          q=y^2-137 z^2,\qquad y\equiv1\bmod32,\qquad z\equiv0\bmod32.      \tag{1}
\]
In particular \(q\equiv1\bmod 8\), \(z\ne0\), and \(\gcd(y,z)=1\). The field \(B\) is unramified outside \(2,137\).

Here are the intersections with the original prescriptions. Exclude \(p\mid[BIK:\mathbf Q]\), and take \(p>137\). Since \(BI\) is unramified at \(7\), the Frobenius prescribed to be trivial on \(BI\) can act nontrivially on \(K\). The Gaussian ray field of modulus \((1+i)^3p^{M+1}\) is totally ramified at the one prime of \(I\) above \(p\): the ray with the dyadic factor alone is trivial, as the four Gaussian units exhaust its residue units and \(I\) has class number one. Thus the Gaussian ray field and \(BIK\) intersect over \(I\) in \(I\). Prescribe the Gaussian ray coordinate of \(q\) by a primary generator with norm \(-1+p^M\bmod p^{M+1}\) and
\[
       v_p\big((\pi_q/\bar\pi_q)^{p+1}-1\big)=1.
\]
For existence first take a Teichmüller unit of norm \(-1\) in the unramified quadratic study field, multiply by \(1+pi\), and then by a rational principal unit to correct its norm. The Teichmüller ratio to its conjugate has \((p+1)\)-st power one, and the new ratio has nonzero first digit since \(2(p+1)i\) is a unit. The rational correction has no effect on that ratio.

The original independent Kummer ratios in \(K\) for the study-prime and dyadic ideal generators have valuation differences represented by \(+1,-1\) at their respective split pairs and zero at the other pair. They remain independent modulo \(p\)-powers over \(L_0=BIK(\mu_{p^{M+1}})\). In fact restriction from \(K\) to the cyclotomic extension is injective on \(K^\times/K^{\times p^M}\) by inflation-restriction, since the abelian cyclotomic Galois group contains a central element acting on \(\mu_{p^M}\) by a scalar different from \(1\bmod p\). Adding the fixed prime-to-\(p\) degree field preserves injectivity by norm. Over \(BIK\), the Gaussian-ray/cyclotomic compositum is abelian. On the Kummer group over \(L_0\) the same cyclotomic scalar acts by that scalar, because it fixes the underlying ratios. Such a scalar still exists, as \(BIK\) is unramified at \(p\). Its commutators fill the Kummer group, so the intersection with the abelian compositum over \(L_0\) is \(L_0\). For Frobenius inert in \(K\) and \(-1\bmod p^M\) on roots of unity, inversion of the ratios and inversion of the roots cancel; changing its lift by a Kummer translation changes its square by twice the translation. One can prescribe the primitive study digit and the fixed zero dyadic displacement in the original orientations. Chebotarev over \(I\) now gives the desired degree-one primes, with all conditions at once. This uses the stated study and dyadic Kummer conditions, and does not presume an arbitrary extra nonabelian prescription.

## An explicit dihedral extension ramified only at \(q\) over \(I'\)

For a prime just chosen put \(d=-137,\ A=2(q+y\sqrt q),\ A'=2(q-y\sqrt q)\). Then \(AA'=4dqz^2\). Put \(U^2=A,\ V^2=A'\) and \(D_q=\mathbf Q(\sqrt q,U,V)\), choosing signs so that \(UV=2z\sqrt q\sqrt d\). At the single prime over \(q\) of \(\mathbf Q(\sqrt q)\), both \(A,A'\) have valuation one. Their product is a nonsquare in this real field since \(d<0\). Their two squareclasses are therefore independent. The splitting field \(D_q/\mathbf Q\) has degree eight. The automorphism
\[
       (\sqrt q,U,V)\longmapsto(-\sqrt q,V,-U)
\]
has order four and fixes \(\sqrt d\). With \(y>0\), complex conjugation can be taken to fix \(U\) and negate \(V\), and conjugates this rotation to its inverse. Thus \(D_q/I'\) is cyclic of degree four, its quadratic subextension is \(I'(\sqrt q)\), and either faithful character \(\xi_q\) is anticyclotomic.

At \(q\), \(I'\) is split and its quadratic subextension is ramified on each branch. Any subgroup of \(C_4\) mapping onto the order-two quotient is the whole group. Hence \(\xi_q\) is tamely ramified of conductor exponent one on both branches; its two unit characters are inverse primitive quartic characters. Choose \(\xi_q\) or \(\xi_q^{-1}\) so that its first unit character equals the prescribed \(\omega\).

At odd \(r\notin\{137,q\}\), \(\mathbf Q(\sqrt q)\) is unramified. If \(r\mid z\), the sum \(A+A'=4q\) is a unit, so the positive valuation on the single divisible factor is even by the product formula for \(AA'\); if \(r\nmid z\) both factors are units. Only unramified quadratic extensions can result there. At \(137\) the integer \(q\) is a nonzero square modulo \(137\) by (1), and one of \(A,A'\) is a unit in each completion. Over \(I'_{137}\) both square roots are obtained by adjoining the square root of that unit, using \(UV=2z\sqrt q\sqrt d\). The extension is unramified there. At \(2\), choose \(\sqrt q\equiv1\bmod16\); then \(A/4=(q+y\sqrt q)/2\equiv1\bmod8\) is a square in \(\mathbf Q_2^\times\). The other root belongs to \(I'_2\), up to the choice of the two embeddings of \(\sqrt q\). This proves the precise conductor \(qO_{I'}\). The restriction of \(\xi_q\) to the rational ideles is trivial: it is unramified away from \(q\), the two unit characters at \(q\) cancel on the rational diagonal, and the infinite-order restriction is trivial as the character is finite with complex archimedean place. The everywhere unramified rational character so obtained is trivial. Equivalently this is a genuine ring class character. Its square is \(\chi_q\circ N_{I'/\mathbf Q}\), with \(\chi_q\) the primitive quadratic character of discriminant \(q\).

## The two local factors are one global angle

Exclude \(p\mid h(K')\). The kernel of \(\operatorname{Pic}(O_{K',q})\to\operatorname{Pic}(O_{K'})\) is \(\mathbf F_{q^2}^{\times}/\mathbf F_q^\times\) since \(q\) is inert and \(O_{K'}^\times=\{\pm1\}\). On \(p\)-parts this is an isomorphism from the local kernel's \(p\)-part to the full ring class group's \(p\)-part. Thus every specified moving \(\eta\) extends to a \(p\)-power ring class character \(\eta'\) of \(K'\), with precisely the chosen local convention.

At the place of \(F\) above \(q\) write \(E=\mathbf Q_{q^2}\) for its unramified quadratic completion and put \(H'_q=E\times E\). Use ordered embeddings of \(i'=\sqrt{-137}\) into the two split \(I'\) coordinates. The norm to \(I'\) is \((N_E w_1,N_E w_2)\). In the second component the element \(\sqrt{7}\,i'\) generating \(K'\) is the \(E/\mathbf Q_q\) conjugate of its first value. Thus the norm to \(K'\), in the fixed first embedding, is \(w_1\bar w_2\). Consequently the genuine Hecke character
\[
       (\xi_q\circ N_{H'/I'})(\eta'\circ N_{H'/K'})
\]
has on the two unit legs exactly \(\omega(N_E(w_1/w_2))\eta(w_1/w_2)\) after reduction. This equality uses the actual ratio defining the original angular coordinate. With a reversed orientation use the transported inverse characters. It retains both the required prime-to-\(p\) component and the full selected \(p\)-component; it does not identify the values at either uniformizer with one.

## Infinity types, the full \(L\)-function and its sign

Let \(\Pi=\operatorname{BC}_{F/\mathbf Q}\operatorname{AI}_{K/\mathbf Q}(\nu\Lambda)\) be the unitary Hilbert representation of parallel weight \(\kappa+1\) in the [twisted Hilbert model](R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md). Its central character is \(\chi_K\circ N_F=\chi_I\circ N_F\), with the latter equality since \(\chi_K\chi_I=\chi_F\). For its definite quaternionic representation choose any pair of actual infinity weights \(m_1,m_2\in\{-\kappa+1,-\kappa+3,\ldots,\kappa-1\}\), using \((z/|z|)^{m_j}\) for the embedding's circle coordinate. All are odd. Fix the \(I'\) orientation at both real places of \(F\); the \(K'\) orientations are opposite. Put \(l=(m_1+m_2)/2,\ j=(m_1-m_2)/2\). Choose unitary Hecke characters \(\lambda_1,\lambda_0\) of \(I',K'\) of respective infinity exponents \(l,j\), unramified outside \(2\), such that the odd-exponent one restricts to \(\chi_I\) on rational ideles and the even one restricts trivially. To see existence take the even-exponent finite unit character trivial. For odd exponent on \(I'\), use \(I'_2\simeq I_2\) and the Gaussian unit character restricting to \(\chi_{I,2}\). For odd exponent on \(K'\), \(2\) splits and one may use \(\chi_{I,2}\) on one unit coordinate and the trivial character on the other. In each field the only global units are \(\pm1\), on which the product with its infinity character is trivial. The induced character of principal ideals prime to \(2\) extends to the ideal group because roots of circle values exist. Its stated central restriction follows on all finite units, on the archimedean place and by the rational product formula. These constructions require only fixed dyadic conductors.

Use
\[
      \Omega=((\lambda_1\xi_q)\circ N_{H'/I'})
                  ((\lambda_0\eta')\circ N_{H'/K'}).
\]
It has the required central restriction and infinity weights. On the \(q\)-unit coordinates the fixed characters are unramified. Write \(L=F K H'=\mathbf Q(i,\sqrt7,\sqrt{137})\). The base change to \(H'\) of \(\Pi\) is the induction from \(L/H'\) of \((\nu\Lambda)\circ N_{L/K}\). Artin formalism for quadratic automorphic induction gives the equality of completed, unitary \(L\)-functions, including all finite and infinite factors,
\[
 L(s,\operatorname{BC}_{H'/F}\Pi\otimes\Omega)
  =L_L\!\left(s,\ ((\nu\Lambda)\circ N_{L/K})\,
                   ((\lambda_1\xi_q)\circ N_{L/I'})\,
                   ((\lambda_0\eta')\circ N_{L/K'})\right).                 \tag{2}
\]
Use all inverse characters if the period functional is defined with the opposite convention. In particular the nontrivial moving \(p\) angle and the quartic part have been retained from their two different quadratic subfields.

The quaternion algebra \((-1,-7)_\mathbf Q\) has discriminant \(7\) and is definite. After base change to \(F\) its finite ramification at \(7\) disappears, since \(F_7/\mathbf Q_7\) has degree two. At every finite place the actual \(\Pi_v\) is a principal series: the original theta representation is unramified away from \(7,137\), it is split-induced at \(137\), and at \(7\) it is \(1\boxplus\chi_{-7,7}\) in the stated family. The latter follows from \(\nu((\sqrt{-7}))=1\) and \(\Lambda((\sqrt{-7}))=1\). Local base change preserves these principal series. Thus the Tunnell–Saito dichotomy selects the split quaternion algebra at every finite place. At infinity the compact quaternionic representation has \(\operatorname{Sym}^{\kappa-1}\) as its algebraic part. It contains the character of each indicated circle weight. The local invariant in the dichotomy is therefore the one for the ramified algebra at *both* real places. The product of the two negative Hasse signs is \(+1\); the central and quadratic character evaluations on \(-1\) multiply to one globally. Consequently the completed Hecke \(L\)-function in (2) has central sign \(+1\). [Cai–Shu–Tian, §3A, toric sign criterion and Lemma 3.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf).

This establishes the arithmetic character, all local places of the \(L\)-function and the global positive-sign choice of algebra. It leaves two separate arithmetic requirements for using this channel to prove the original nonvanishing. The actual source at \(2,137,\infty\) has its transported marked lattice and its original harmonic polynomial, and must be evaluated on the specified line. In addition the full original contraction sums all its angular components. Existence of the local functional, or a nonzero change-of-coordinate coefficient in this component, does not by itself evaluate that contraction.

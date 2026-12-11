# R1977 — A nonzero motivic cubic unit and the two global Robert classes on the same pair of curves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-motivic-cubic-unit-and-the-two-global-robert-classes-on-the-same-pair-of-curves.md)。以下保留全部证明正文。

# A nonzero motivic cubic unit and the two global Robert classes on the same pair of curves

Let \(C:y^2=x^3+225\), \(A:y^2=x^3+784\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and \(\omega=(\delta-1)/2\). Put
\[
 r^3=15/28,\qquad k=\mathbf Q(r)=\mathbf Q(\sqrt[3]{1470}),\qquad F=Kk.
\]
Choose the real root for the complex embedding. The isomorphism \(i:A_F\to C_F\) sends \((x,y)\) to \((r^2x,r^3y)\); it pulls the differential \(dx/(2y)\) back to \(r^{-1}dx/(2y)\). For \(\tau r=\omega r\), \(\tau i=[\omega^2]i\). For every good inert \(p\nmid210\), the cube map on \(\mathbf Z_p^\times\) is bijective. Thus \(F/K\) splits in three above \(p\). Mark the place \(w\) for which \(r\in\mathbf Q_p\). The isomorphism at \(w\) preserves the integral Tate and formal group lattices.

There is a fixed nonzero motivic unit on this precise pair of elliptic curves. Its cyclotomic Bockstein has nonzero projection onto each of the two cubic \(p\)-adic Brauer lines at every sufficiently large inert \(p\). The convolution of the two actual anticyclotomic Robert classes also takes values on one of these lines. Its quadratic coefficient is computed below with the original height and Tate conventions. The two classes have different constructions.

**The rank-one factor.** Write \(E_b:y^2=x^3+b\). The standard rational 3-isogeny identifies the \(L\)-series of \(A=E_{16\cdot7^2}\) with that of the Fermat cubic \(x^3+y^3=7\). By the Birch–Stephens root number formula it has sign \(-1\). The integral model \(y^2+y=x^3+12\) gives good reduction outside \(3,7\). The base Fermat cubic of parameter 1 has conductor 27 and CM character of local conductor at most \(\delta^2\) at 3. Twisting its character by the cubic character for 7 leaves that upper bound intact. Indeed in \(K_\delta(\sqrt[3]7)\), if \(b=\sqrt[3]7-1\) then \(u=\delta/b\) satisfies the Eisenstein equation
\[
 u^3-\delta u^2/2-\delta^2u/2-\delta^3/6=0 .
\]
The three derivative terms have valuations \(8,4,6\) in the extension. The different exponent is 4, so the two nontrivial characters of this cyclic cubic have conductor exponent 2. At 7 the cubic twist is tamely ramified with no invariants. The induction conductor formula now gives \(N_A\le 27\cdot7^2=1323\). These local assertions also follow from the conductor of \(y^2+y=x^3\) and the cubic twist by 7.

Here is a direct proof of analytic rank one. Set \(c=2\pi/\sqrt{N_A}>1/6\) and \(J_n=\int_1^\infty e^{-cnt}\log t\,dt\). The Mellin formula for the weight-two newform gives the derivative of its completed \(L\)-function at 1 as \(2\sum a_nJ_n\), with a harmless positive normalization. Additive reduction at 3 and 7 and the inert-prime recurrence give \(a_n=0\) unless \(n=1\bmod 3\); \(a_4=-2,\ a_7=a_{10}=0\). The first term satisfies \(J_1>e^{-4c}\log(4)/c\). By concavity of the logarithm applied to the exponential probability density, \(J_4\le e^{-4c}\log(1+1/(4c))/(4c)\), so \(2J_4/J_1<1/2\). The other terms satisfy \(|a_n|\le d(n)\sqrt n\le2n\), \(J_n\le e^{-nc}/(nc)^2\). Hence
\[
 \frac1{J_1}\sum_{n\ge13}|a_n|J_n
 \le \frac{2}{13c\log4}\frac{e^{-9c}}{1-e^{-3c}}<\frac6{13}.
\]
For the last bound use \(\log 4>4/3,\ e^{3/2}>4,\ e^{-1/2}<5/8\). This proves \(L'(A,1)\ne0\). In particular the Gross–Zagier–Kolyvagin theorem gives rational Mordell–Weil rank one. Use \(S=(8,36)\): the abscissa of \(2S\) is \(-80/9\), so \(S\) has infinite order by Nagell–Lutz.

**A primitive regulator on \(C\times A\).** Write \(\psi_C,\psi_A\) for the CM characters in the same infinity convention. Their ratio \(\eta=\psi_C/\psi_A\) cuts out \(F/K\), up to reversing the chosen cubic generator. Over \(\mathbf Q\) the tensor motive splits into the weight-three CM modular motive for \(\psi_C\psi_A\) and the standard Artin representation \(V_{\rm st}=\operatorname{Ind}_K^{\mathbf Q}\eta\) with its Lefschetz factor. In particular
\[
 L(f_C\otimes f_A,s)=L_K(\psi_C\psi_A,s)\ L(V_{\rm st},s-1),
 \qquad L(V_{\rm st},s)=\zeta_k(s)/\zeta(s).
\]
The Dedekind class number formula at zero shows that \(L(V_{\rm st},s)\) has a simple zero there, since \(k\) has signature \((1,1)\). The first factor at 1 is nonzero: its functional equation takes this to the dual weight-three value at 2, whose unitary normalization is at 1 for an infinite-order Hecke character of nonzero infinity angle. The nonvanishing theorem on the line \(\operatorname{Re}s=1\) applies. Both gamma factors in this last weight-three functional equation are regular at the points in question.

At \(N=\operatorname{lcm}(N_C,N_A)\) the correction polynomial \(R_{f_C,f_A,N}(s)\) of Brunault–Chida §5 is identically 1. At 2 and 5 only \(C\) is additive, and at 7 only \(A\) is additive. The tensor therefore has no inertia invariants there. At 3 the conductor of either CM character of \(C\) over \(K_\delta\) has exponent 4. Indeed \(C\) is the cubic twist of \(E_1\) by 15; if \(z^3=15\) then \((\delta/z)^3=-\delta/5\), an Eisenstein uniformizer with different exponent 8. The tame character of \(E_1\) has smaller conductor. For \(A\) both conjugate characters have exponent at most 2 by the computation above. None of the four products can have inertia invariants over \(K_\delta\), and hence none over \(\mathbf Q_3\). All old tensor Euler polynomials are 1. At each of those primes one input has all positive prime-power Fourier coefficients zero, so the old Dirichlet-series factor of \(R\) is 1 as well.

Apply [Brunault–Chida, Theorem 7.7 and §§8–10](https://perso.ens-lyon.fr/francois.brunault/recherche/Rankin-Selberg.pdf) at \(k=\ell=j=0\) to the two distinct rational newforms. Their Rankin–Eisenstein class on the compactified product has regulator paired with the new differentials equal to \(\pm\varphi(N)^2L'(f_C\otimes f_A,1)\), which is nonzero. Project by the two modular parametrizations and the rational \(h^1\)-projectors to \(h^1(C)\otimes h^1(A)\). This preserves the nonzero regulator up to the fixed nonzero differential normalizations. The real Deligne group of the \((2,0)+(0,2)\) summand in degree 3, twist 2, vanishes: in the real Deligne formula its odd Betti line is filled by the real projection of its \(F^2\) line. For example over \(\mathbf R\) take real and imaginary parts of a \((2,0)\)-vector and its conjugate. The only remaining line is the one from \(V_{\rm st}\) of type \((1,1)\). Thus the nonzero regulator actually belongs to this specified Artin summand.

The Artin projector here is algebraic. Over \(F\) take the \(h^1\otimes h^1\) parts of the graphs of \(i,\omega i\); their intersection form is the nondegenerate degree form of \(\operatorname{Hom}(A,C)\). Invert its rational matrix. The image is two Tate lines and the construction descends by the \(S_3\)-action. Restriction of the modular motivic class to these lines gives a rational equivariant map
\[
 V_{\rm st}\simeq\operatorname{Hom}_{F}(A,C)_{\mathbf Q}
                  \longrightarrow F^\times\otimes\mathbf Q
\]
using the degree form to identify the dual, and \(H^1_{\mathcal M}(F,\mathbf Q(1))=F^\times\otimes\mathbf Q\). The map is nonzero by the Deligne calculation, hence injective by irreducibility. Its value on the graph of \(i\) is an element of \(k^\times\otimes\mathbf Q\), since complex conjugation fixes this real isomorphism. The sum of its three cubic conjugates is zero in additive notation since \(i+\omega i+\omega^2 i=0\). Scholl's integrality theorem for the weight-two Beilinson elements, cited in the introduction of Brunault–Chida, applies since these forms are not Dirichlet twists: at 7 a Dirichlet twist of the unramified two-dimensional representation has scalar inertia, whereas \(A\) has two distinct cubic inertia characters. Equivalently, for the Artin projection it suffices to extend the modular curves, their prime-to-level parametrizations as rational motivic maps, and the Siegel-unit construction away from the level, then remove the primes supporting the level. Over each prime of \(K\) over \(2,3,5,7\), the valuation of \(15/28\) is nonzero modulo three. Cubic inertia therefore fixes each place above that prime, so the prime divisor module has no nontrivial cubic component there. Consequently, after clearing a fixed integer and possibly squaring, the value on \(i\) is an actual non-torsion unit \(b\) of \(k\) of norm one. For the nonvanishing below one could equally use the element of \(k^\times\otimes\mathbf Q\) directly, excluding the fixed primes in its support.

**A simultaneous Tate realization of this fixed motivic class.** Let \(p\nmid210\) be inert in \(K\) and sufficiently large to avoid fixed denominators and the class number of \(F\). The three invariant maps give
\[
 H^2(\mathcal O_F[1/p],\mathbf Z_p(1))
   =\{(u_0,u_1,u_2)\in\mathbf Z_p^3:\ u_0+u_1+u_2=0\}.
\]
Use arithmetic local reciprocity, \(\chi_{\rm cyc}(\operatorname{rec}(v))=N(v)^{-1}\) on units. Order the cup as \(\kappa(b)\cup(\log_p\chi_{\rm cyc}/\log_p(1+p))\), with invariant convention \(\operatorname{inv}(h\cup\kappa(v))=h(\operatorname{rec}(v))\). Taking \(w\) first, its invariants equal
\[
 (2,-1,-1)\,u_p,\qquad u_p=\log_p b_w/\log_p(1+p).
\]
Indeed the norm to \(\mathbf Q_p\) at \(w\) is \(b_w^2\), and the two other roots are exchanged by the local Frobenius, so their norm is \(b_w^{-1}\). The local unit \(b_w\) is never torsion since \(b\) is non-torsion algebraic. This is the étale Kummer realization of the *same* projected Rankin–Eisenstein element followed by the indicated cyclotomic cup. If the invariant convention is reversed, both Tate readings acquire the same orientation change. Over \(\mathbf Z_p[\omega]\), each of the two nontrivial cubic idempotents has coefficient \(u_p\) at \(w\). The images of \(b,\tau b\) in the integral rank-two trace-zero lattice have elementary divisors both \(p^{v_p(u_p)}\), since the two invariant columns before multiplying by \(u_p\) have minor 3. Moreover \(v_p(u_p)=v_p(b_w^{p-1}-1)-1\), and \(v_p(u_p)\log p=O_b(p)\) by taking the absolute norm of the nonzero algebraic integer \(b^{p-1}-1\) and bounding its archimedean conjugates. This controls the finite cost of using these fixed global motivic coordinates simultaneously across the inert primes.


**The anticyclotomic Bockstein and the class groups of the same cubic field.** Fix the original anticyclotomic tower and the inverse tautological coefficient. The arithmetic character \(\ell_\Gamma\) on principal units of \(K_p\) is, up to a \(\mathbf Z_p^\times\) depending on the generator and reciprocity orientation,
\[
 x\longmapsto\frac{\log_p(x/\overline x)}{p\delta}.
\]
Indeed \(h_K=1\), the global units have order 6, and the pro-\(p\) anticyclotomic ray quotient at the inert prime is the full anti-invariant quotient of \(1+p\mathcal O_{K,p}\). The local logarithm identifies its anti-invariant part with \(p\delta\mathbf Z_p\). The parameter and the unit factor are the same at the three marked places since these local fields are all \(K_p\). Put \(d_p=\ell_\Gamma(b_{w_1})\), numbering the two nonreal embeddings compatibly. The three anti values of \(b\) are exactly \((0,d_p,-d_p)\). In particular \(d_p\) is a unit multiple of \(\log_p(b_{w_1}/b_{w_2})/(p\delta)\). The ratio of the two conjugate algebraic units has infinite order: injectivity on the standard representation proved above applies to the difference of two distinct conjugate graph directions. Its local logarithm is therefore nonzero. The two cubic idempotents of \((0,d_p,-d_p)\) have at the first place unit multiples of \(d_p\), since \((\omega-\omega^2)/3\) is a \(p\)-unit. This time the raw value at the real-marked place is zero, and it is important to retain the other two places before applying the idempotent.

For \(\xi=\omega,\omega^2\), take \(e_\xi\) for the idempotent of \(\tau\), put \(\mathcal O=\mathbf Z_p[\omega]\), \(\Lambda=\mathcal O[[\Gamma]]\), and let
\[
 T=e_\xi H^2_{\rm Iw}(\mathcal O_F[1/p],\mathcal O(1)),\qquad
 A_\infty=e_\xi\varprojlim_n\big(\operatorname{Pic}(\mathcal O_{F_n}[1/p])\otimes_\mathbf Z\mathcal O\big).
\]
There are exactly three places above \(p\) at every layer since each is totally ramified in the tower. Corestriction on their local Brauer invariants is the identity. The Kummer and Brauer exact sequences with the norm transitions therefore give
\[
 0\longrightarrow A_\infty\longrightarrow T\longrightarrow\mathcal O\longrightarrow0.
\]
The inverse limit remains exact on the right since the class groups at each finite layer are finite in the \(p\)-part. Compute Iwasawa cohomology with the inverse tautological coefficient. Multiplication by \(t\) specializes its cochain complex to base cohomology. There is no degree-three term in cohomology for \(p\) odd and \(S\) containing \(p\): the finite-coefficient complexes have \(p\)-cohomological dimension at most 2, and the inverse limit over finite quotients has no first derived limit of its finite cohomology groups. The long exact sequence gives \(T/tT=e_\xi H^2(\mathcal O_F[1/p],\mathcal O(1))=\mathcal O\), the last equality for \(p\nmid h_F\). The map to the displayed Brauer quotient is the very same isomorphism by naturality. The compact cohomology module is finitely generated over \(\Lambda\) (equivalently use compact Nakayama and its finite-dimensional residue). Nakayama now makes \(T=\Lambda/J\) cyclic with \(J\subset(t)\) and \(A_\infty=tT\).

In the same long exact sequence the connecting map \(e_\xi H^1(\mathcal O_F[1/p],\mathcal O(1))\to T\) has image \(T[t]\). Its composite with reduction modulo \(t\) is the augmentation Bockstein. On a Kummer unit it is cup with the anticyclotomic character: differentiating the inverse coefficient gives \(-\ell_\Gamma\cup\kappa(b)\), with derivative \(t\mapsto1\). Under the arithmetic local invariant this is the negative of the three displayed \(\ell_\Gamma\) readings. Reversing numerator and denominator in \(d_p\) or the reciprocity orientation changes both by the same unit. In particular the Bockstein image in \(T/t=\mathcal O\) contains \(d_p\mathcal O\). Algebraically \(T[t]=(J:t)/J\), so its image is precisely \((J:t)(0)\), the ideal of constant terms of \((J:t)\). It follows that
\[
 (A_\infty)_\Gamma=\mathcal O/(J:t)(0),\qquad
 d_p(A_\infty)_\Gamma=0,\qquad
 T_{(t)}=\Lambda_{(t)}/(t),\qquad (A_\infty)_{(t)}=0.
\]
For the third equality, an element of \((J:t)\) has nonzero constant term and is therefore invertible at \((t)\); conversely \(J\subset(t)\). This rules out *every* higher augmentation power in this actual Tate Iwasawa component. It also bounds its integral class-group coinvariants. In fact \(b_{w_1}/b_{w_2}\) is locally of norm one, so its finite residue order divides \(p+1\), which is prime to \(p\). Consequently
\[
 \operatorname{length}_{\mathcal O}(A_\infty)_\Gamma
 \le v_p(d_p)=
 v_p\big((b_{w_1}/b_{w_2})^{p+1}-1\big)-1
 \ll_b p/\log p
\]
by the absolute norm of the corresponding nonzero global algebraic integer. This bound concerns the inverse norm limit of the class groups of \(F_n\). The convolution \(B\) below belongs to group rings with *base-field* Brauer coefficients, a different module from \(T\).

**The original Robert pair on these same curves.** Let \(K_n/K\) be the anticyclotomic layers, \(F_n=FK_n\), \(\Gamma_n=\operatorname{Gal}(K_n/K)\) and \(\Gamma=\varprojlim\Gamma_n\). Write \(z_{C,n},z_{A,n}\) for the genuine compatible classes of the two curves, in the fixed normalizations of the original Robert construction for \(C\) and of BKO §3.1.2 for \(A\). Restrict to \(F_n\); there \(i\) identifies their coefficient representations. For \(D=1,\delta\) form
\[
 B_{D,n}=\sum_{\gamma\in\Gamma_n}\operatorname{Cor}_{F_n/F}
        \big(z_{C,n}\cup_{e}\gamma D i_*z_{A,n}\big)\,\gamma .
\]
Here \(e\) is the positively oriented Weil form of \(C\), and the Galois action fixes \(F\). Summing over a fiber of \(\Gamma_{n+1}\to\Gamma_n\) replaces the second class by the restriction of its norm. The projection formula and the norm of the first class now give exactly \(B_{D,n}\). Thus the \(B_D\) are bounded group-ring series with coefficients in the *base* cohomology group. They use convolution and corestriction; the coefficient group is \(H^2(F,\mathbf Z_p(1))\), fixed at every level. At finite places away from \(p\) both rational local \(H^1(-,V_pC)\) vanish by local duality and the finiteness of the \(p\)-part of \(C(L)\) for a fixed local field \(L\) of residue characteristic different from \(p\). The local cup lies integrally in torsion-free \(H^2(L,\mathbf Z_p(1))\) and so is zero. At the base all coefficients lie in the displayed \(p\)-supported Brauer lattice. This argument is coefficientwise and does not require a uniform bound on torsion at the varying local fields.

Put \(B=B_1-B_\delta/\delta\) over \(\mathcal O=\mathbf Z_p[\omega]\), with the scalar \(\delta\) in this expression external to the integral cohomology group. The pairing is \(\mathcal O\)-antilinear in its second CM argument in this combination: replacing the second argument by \(\delta\) changes \((B_1,B_\delta)\) to \((B_\delta,-3B_1)\). Since \(\tau i=\omega^2 i\), \(\tau B=\omega B\). Therefore all the coefficients lie on the single cubic Brauer line with \(\tau\)-eigenvalue \(\omega\); evaluation at \(w\) is an isomorphism on that integral line. Summing the three local invariants gives zero even for a nonzero element of this line.

Use the inverse tautological action and \(t=\gamma-1\) of [the global semiabelian lift](../notes/2026-12-11-the-global-semiabelian-lift-of-the-original-robert-derivative-and-its-local-tate-boundary.md). At \(w\) write \(\operatorname{loc}z_C=t^2Y\) and \(u_P=\log_C(P)\), \(P=(-6,3)\). If \(a_D=\operatorname{inv}_p\partial_{G_D}Y_0\), that note and the Weil sign [of the calibrated principal-prime calculation](../notes/2026-12-11-a-single-calibrated-principal-prime-reading-both-native-robert-coordinates-at-every-depth.md) give
\[
 \delta a_P-a_{\delta P}=u_P\lambda_v[t^2]\mathcal L_C,\qquad
 a_D=-\operatorname{inv}_p(Y_0\cup_e\kappa(D)).
\]
Define \(J_p=\log_C(i_*\operatorname{loc} z_{A,0})\). In the local finite cohomology line the class used in this logarithm is \((J_p/u_P)\kappa(P)\). The curve \(A\) has good supersingular reduction, class number \(h_K=1\) and root number \(-1\). BKO, Proposition 4.12 and Theorem 4.3, with their Néron and Betti choices, give the precise value
\[
 J_p=r_w^{-1}\frac{L'(A,1)}{\Omega_A\langle S,S\rangle_\infty}
                  (1+1/p)\,(\log_A S)^2 .
\]
Here \(\Omega_A\) is BKO's complex CM period attached to that Betti choice. Proposition 4.12 uses \(\Omega_f/\Omega_A\) to convert the modular-symbol formula. The point occurring in Theorem 4.3(c) may be replaced by \(S\), since the ratio of its log square to its height on the rank-one Mordell–Weil space is invariant under nonzero rational scaling. In particular \(J_p\ne0\) for every inert \(p\) under consideration. If an auxiliary Robert smoothing is retained on \(A\), multiply this expression by its actual nonzero augmentation in that normalization.

The local pairing is \(\Lambda\)-linear in its first variable and involutive in \(\Gamma\) in the second, by the displayed order of summation. Taking the quadratic coefficient therefore gives the equality in the indicated marked completion
\[
 \operatorname{inv}_w[t^2]B
 =-\overline{J_p}\,\lambda_v[t^2]\mathcal L_C/\delta .
\]
In degree two this calculation only uses \(z_{A,0}\); the norm-compatible family was required to define the whole global series. The conjugation on \(J_p/u_P\) comes from the *second* CM argument, and \(u_P\in\mathbf Q_p\). Equivalently, let \(U_{p,\omega}\) be the cubic idempotent of the cyclotomic cup of the fixed motivic unit \(b\). Then
\[
 [t^2]B=
 -\frac{\overline{J_p}\lambda_v}{\delta u_p}
       [t^2]\mathcal L_C\ U_{p,\omega}.
\]
Both \(J_p\) and \(u_p\) are nonzero unconditionally and their origins are fixed across \(p\). The construction supplies a nonzero motivic comparison class in the exact same target and an explicit global source for the native coefficient there. Proving that the Robert cup has nonzero quadratic term for infinitely many inert \(p\) still requires controlling the coefficient of that comparison class.

For the local CM and Kato identifications see [Burungale–Kobayashi–Ota, §§2–4, in particular Theorem 4.3 and Proposition 4.12](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34). For the Fermat sign see the Birch–Stephens formula as recorded in [Das–Jha, equation (0.1)](https://arxiv.org/pdf/2508.05361).

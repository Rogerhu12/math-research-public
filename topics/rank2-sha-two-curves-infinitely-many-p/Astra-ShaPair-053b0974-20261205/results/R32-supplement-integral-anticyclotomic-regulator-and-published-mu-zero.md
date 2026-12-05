# The integral anticyclotomic regulator for the full cyclic table

Fix one original row and a sufficiently large split study prime, with the notation and the true ray frame of R31 and R32. Put \(W=W(\overline{\mathbf F}_p)\), \(s_d=\bar\lambda\sqrt d\), \(r=\epsilon/\bar\pi,\ \epsilon=(p/d)\). Let \(F\in W[[T]]\) be the image of the original R32 unit-square measure by \((a,v)\mapsto\ell(a)+\ell(v)\), followed by its Amice transform. Thus the weight of each pair is \((1+T)^{\ell(a)+\ell(v)}\). Write \(z=\operatorname{loc} Z_d^R\) for the full integral Robert localization in [a091 R45](../../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md), with the two named places permuted as in R31. Its local module \(L\) is free of rank one over \(\Lambda=\mathbf Z_p[[X,Y]]\); \(X\) is the principal opposite (étale) direction and \(Y\) the formal one. If \(z=b(X,Y)e\) in any integral basis, then
\[
 (p-1)s_d F(T)=U_e(T)b((1+T)^{-1}-1,T),\qquad
 U_e(0)=(1-r){\rm CW}_d(e\bmod (X,Y))\in W^\times.                  \tag{1}
\]
This is an identity in integral power series. In particular the full integral usual corank bound survives in the actual cyclic table:
\[
 F\in T^{2+\delta}W[[T]],\qquad
 \delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty].
                                                                    \tag{2}
\]
For \(\delta=0\), the exact order of \(F\) is two by R45 (2) and R32 (4). For \(\delta>0\) the degree of its first nonzero term is at least four: \(\delta\) is even by their positive root numbers, rational rank two, and [Dokchitser–Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/2010/172-1/p11). In (2) the weaker bound \(2+\delta\) itself needs no parity assertion.

## The finite regulators and the change of variables

Use the primitive formal Mellin map \(\Phi\) of [a091 R46, proof of (3)](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md). Over any unramified splitting field the inverse Tate twist converts the formal local class to its Coleman unit; the primitive Mellin transform of \(D_E\log H(\iota(\cdot))\) is integral and maps \(\gamma_Y=1+Y\) to \(1+T\). It commutes with restriction to larger unramified fields by uniqueness of the Coleman series. The tame trace used in the actual Robert construction is unnormalized: in passing from one untwisted Coleman unit to the original formal tame sum the transform acquires exactly \(p-1\). At \(T=0\), on restriction of a base class \(c\) it takes the value \((1-r){\rm CW}_d(c)\), including the removed nonunit formal residue classes. The integral isomorphism CW and this Euler factor are R46 (2) and the evaluation of \(\Phi(H)(0)\) in its proof of (3).

For integers \(h\ge1,k\ge0\), work over \(S=(W/p^h)[T]/(T^{k+1})\). Choose \(N=p^t\) so \((1+T)^N=1\) in \(S\); for \(k>0\), \(t\ge h+\lfloor\log_p k\rfloor\) suffices by \(\binom Ni=(N/i)\binom{N-1}{i-1}\). Increase \(t\) as needed for any prescribed finite layers. Specialize the opposite direction to its quotient of order \(N\), keeping the formal tower. Multiply the resulting semilocal class by
\[
                       D_N=\sum_{j\bmod N}(1+T)^j\gamma_X^j .
\]
Restrict this class to the unramified splitting field in the chosen completion and apply \(\Phi\) there coefficientwise over \(S\), evaluating its formal variable at \(T\). The semilocal description is the same as in R46: if the opposite quotient has several primes above the chosen one, take each component after its indicated translate into that completion. Denote the result for a class \(w\in L\) by \(\Psi_{h,k}(w)\).

To check independence of depth, at any refinement \(N'=p^{t'}\) the kernel of the opposite quotient has trivial weight in \(S\). Its sum of translates is restriction after corestriction; the corestriction of the finer class is the given coarser class. This identity holds on the full semilocal module by the Mackey restriction formula (or by summing the translates in its induced module), so it also holds after keeping the chosen completion. The coefficient extensions are taken inside \(W\), and \(\Phi\) commutes with their inclusions. Consequently \(\Psi_{h,k}\) is independent of \(N\) and compatible in \(h,k\). It gives a map \(\Psi:L\to W[[T]]\). Since \(D_N\gamma_X=(1+T)^{-1}D_N\) and \(\Phi\) is linear for the formal action just specified,
\[
       \Psi(a(X,Y)w)=a((1+T)^{-1}-1,T)\Psi(w).
\]
This statement follows for polynomials first, then by continuity, since both specialized augmentation parameters are divisible by \(T\). At \(T=0\) the entire \(D_N\) is the norm. Restriction after corestriction in the opposite direction, followed by the formal augmentation of \(\Phi\), gives \(\Psi(w)(0)=(1-r){\rm CW}_d(w\bmod (X,Y))\). The base change \(L/(X,Y)=H^1(\mathbf Q_p,T_d)\) and the CW map on this lattice are integral isomorphisms. Thus \(U_e=\Psi(e)\) has unit constant coefficient.

For the original \(z\), R46 unfolds its restriction at opposite level \(m=t+1\) into the primitive \(v\bmod p^m\). In the R32 notation its true untwisted Coleman function before the formal unit restriction is \((\epsilon/\bar\pi)^m f_d([v]Q_m+[\bar\pi^{-m}]\iota(\cdot))\). This includes the opposite-frame cross multiplier, the inverse Tate twist and the norm character of the original two-variable ray system. The coefficient of its \(v\)-term in \(D_N\) is \((1+T)^{\ell(v)}\). The formal Mellin supplies \((1+T)^{\ell(a)}\) on unit \(a\); all tame \(v\)'s are present and the formal tame trace contributes \(p-1\). Rotation by \([i]\) changes both multiplicative labels by fourth roots, so on all principal weights the source \(f_d\) can be replaced by \(s_dg\) exactly, as in R32. It follows that \(\Psi(z)=(p-1)s_dF\), proving (1). Formula (2) follows directly by specializing the full R45 inclusion \(z\in(X,Y)^{2+\delta}L\).

## The published ordinary \(\mu\)-invariant and the true Gauss phase

Let \(\chi\) be a primitive principal character modulo \(p^j\), \(j\ge2\), and put \(\eta=\bar\chi_{\rm ac}\) with \(\eta((b))=\bar\chi(b_+/b_-)\) on ideals prime to \(p\). Define \(\xi=\psi_d^{-1}\eta\) in the geometric-reciprocity normalization, so \(L(0,\xi)=L(1,\bar\psi_d\eta)\). Use the ordinary CM type with \(w=(\pi)\), and write \(\bar\pi\) for its local unit. Global principality shows on local units that \(\eta_w=\chi,\ \eta_{\bar w}=\chi^{-1}\). At the principal idele \(\pi\) the two local components are \(p/\bar\pi,\bar\pi\); all other local values are one. This gives
\[
                \eta_w(p)=\chi(\bar\pi^2),\qquad
                \xi_w(p)=(\epsilon\pi)^{-1}\chi(\bar\pi^2).           \tag{3}
\]
The factor of the primitive \(p\)-adic avatar on units at \(w\) does not enter this statement about the complex local Hecke character.

In [Hsieh, (4.16), Proposition 4.9 and Theorem A](https://www.math.ntu.edu.tw/~mlhsieh/research/VMUv3.pdf) the local multiplier at \(p\) is \(\xi_w(2\vartheta_w)L(0,\xi_w)/(\varepsilon(0,\xi_w,\psi)L(1,\xi_w^{-1}))\). The two \(L\)-factors are 1 at this positive ramified conductor; take \(\vartheta=i\) for \(K=\mathbf Q(i)\), or retain any fixed admissible \(\vartheta\) after excluding its primes. For the conductor-zero standard additive character of \(\mathbf Q_p\), Tate's finite sum at \(s=0\) is \(\xi_w(p)^j\tau_{p^j}(\chi^{-1})\), up to evaluation at a fixed additive unit. Explicitly the defining integral on \(p^{-j}\mathbf Z_p^\times\) with \(dx(\mathbf Z_p)=1\) becomes the sum over units modulo \(p^j\); the measure change and residue class volume cancel, and the multiplicative factor is \(\xi_w(p)^j\). The characters are even, so \(\tau(\chi)\tau(\chi^{-1})=p^j\), and (3) gives
\[
 \varepsilon(0,\xi_w,\psi)^{-1}
       =r^j\,\chi(\bar\pi^{-2j})\,\tau_{p^j}(\chi)
                    \ \times\ \chi(u_\psi),                            \tag{4}
\]
where \(u_\psi\) is a fixed unit accounting for the choice of additive generator and sign. For the compatible \(\zeta_{p^j}\), this is the same fixed unit at every layer. The factor \(\xi_w(2\vartheta_w)\) is another fixed \(p\)-adic unit times \(\chi(2\vartheta_w)\).

At a split old prime in \(C^+\), both primes are ramified in \(\psi_d\); all the local \(L\)-factors that were removed are 1. The angular character there is unramified in every layer. In its modified Euler factor, (4.16), an unramified twist of the local epsilon multiplies it by that twist evaluated at a fixed local uniformizer to the fixed conductor exponent, including the fixed conductor of the additive character if needed. Evaluation at \(2\vartheta\) adds another such fixed idele. Their product is a fixed \(p\)-adic unit times \(\chi\) of a fixed principal angle. The constant is a unit away from a fixed finite set: the Gauss sum for the fixed old ramified character and its inverse multiply to the old residue-field cardinality raised to its conductor, up to a root of unity; the other algebraic factors have fixed primes of support. The old nonsplit ramified primes are included in \(C^-\); their removed \(L\)-factors are also 1 and no modified split Euler factor is inserted.

In Proposition 4.9 use \(k=1,\kappa=0,F=\mathbf Q\). The ordinary \(p\)-adic CM period is a unit. For the pair of the given CM elliptic curve and its Néron differential the complex lattice is \(\Omega_d O\); a fixed change of algebraic differential or lattice ideal only changes the algebraic period ratio by a unit outside finitely many primes. The remaining archimedean factor is \(-1\) and the class and finite-unit factors are powers of 2. Thus the value of Hsieh's anticyclotomic branch at the chosen angular character is
\[
 C_{d,p}\,\chi(u_0\bar\pi^{-2j})\, r^j\tau_{p^j}(\chi)
            \frac{L(1,\bar\psi_d\bar\chi_{\rm ac})}{\Omega_d},
\]
where \(C_{d,p}\) is a \(p\)-adic unit independent of \(j,\chi\), and \(u_0\in\mathbf Z_p^\times\) is likewise independent of them at the given study prime. The original ring-class calculation has this same expression with constant \(-4\) and angle \(H_j\); \(\bar\pi^{2j}H_j\) is the reduction of one unit \(u_\infty\). The two evaluations therefore differ only by a constant unit and evaluation on a single group translation \([u_0/u_\infty]\). Coordinates can be simultaneously inverted to account for an opposite Artin convention. Equality at all nontrivial principal finite-order characters, and the common zero at the trivial character, gives the equality of these integral measures up to that unit and translation: project to every finite quotient and use character orthogonality in characteristic zero. This also identifies their Weierstrass degrees.

The branch character \(\psi_d^{-1}\) is self-dual with \(\chi|_{\mathbf A_\mathbf Q^\times}=\tau_{K/\mathbf Q}|\cdot|\), has positive sign, is ordinary, and \(p>2\) does not divide the discriminant of the real base \(\mathbf Q\). At the nonsplit conductor prime 2 its ramified character has nontrivial image of order dividing four on units, and at the additional nonsplit conductor prime 3 in the 219 row its twist is quadratic and nontrivial on units. For the latter assertion the norm \(\mathbf F_9^\times\to\mathbf F_3^\times\) is onto. Each local infimum in Theorem A is zero for all sufficiently large \(p\), so
\[
 \mu(F)=0,\qquad
 v_p\!\left(\frac{L(1,\bar\psi_d\bar\chi_{\rm ac})}{\Omega_d}\right)
       =-\frac j2+\frac{\lambda(F)}{\varphi(p^{j-1})}
       \quad(j\ \text{sufficiently large for the fixed }p).           \tag{5}
\]
Indeed each primitive principal \(\tau(\chi)\) lies in the cyclotomic \(p\)-power field with unique \(p\)-place, and its complex conjugate is \(\tau(\chi^{-1})\); their product is \(p^j\). To obtain (5) write \(F\) as its distinguished polynomial of degree \(\lambda(F)\) times a unit, and evaluate at \(\zeta_{p^{j-1}}-1\). Once \(\varphi(p^{j-1})>\lambda(F)\), the leading term has strictly smallest valuation. This deduction uses the published ordinary theorem of Hsieh, J. Reine Angew. Math. 688 (2014), 67–100. It gives no upper bound \(\lambda(F)\le3\) for infinitely many study primes. Such a bound for either original row would imply the goal by (2).
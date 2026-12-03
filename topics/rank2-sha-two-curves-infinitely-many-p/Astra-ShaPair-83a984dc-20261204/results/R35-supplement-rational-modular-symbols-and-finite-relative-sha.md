# R35 supplement — A rational modular-symbol norm equals the \(p\)-part of the finite relative Shafarevich–Tate group

Fix \(E=E_d/\mathbf Q\), \(d=137\) or \(219\), and a sufficiently large \(p>5\) outside the fixed exceptions in the [main R35 proof](R35-finite-augmentation-sha-and-the-original-cubic-hall-test.md). Let \(\ell\nmid2dp\) be prime, \(p\mid\ell-1\), \(p\nmid\#E(\mathbf F_\ell)\). The last condition holds for both curves whenever \(\ell\equiv3\bmod4\): the CM trace is then zero. Denote by \(M\) the actual degree-\(p\) subfield of \(\mathbf Q(\mu_\ell)\), with generator \(\sigma\), and put
\[
 B=\ker(\operatorname{Tr}:\operatorname{Res}_{M/\mathbf Q}E\to E),\quad
 \varpi=\sigma-1,\qquad K=\mathbf Q(i),\quad A=KM,\quad L=K(\zeta_p).
\]
We use only this degree-\(p\) extension. The principal assertions are exact finite-group identities
\[
 \operatorname{Sel}_p(E/\mathbf Q)=\Sha(B/\mathbf Q)[\varpi],\qquad
 \log_p|\Sha(B/\mathbf Q)[p^\infty]|
    =2v_p(R_{\ell,p})-(p-1)v_p(D)                                    \tag{1}
\]
whenever the integer \(R_{\ell,p}\) defined below is nonzero. Both \(B(\mathbf Q)\) and the entire usual \(\Sha(B/\mathbf Q)\) are then finite.

## The rational integer and its actual analytic source

Write \(f=f_E\), \(N=N_E\), \(\Omega=\Omega_E^+>0\) for the real Néron period and choose the actual integral denominator \(D>0\) for the rational plus modular symbols
\[
 \mu(a)=\frac{\operatorname{Re}(2\pi\int_0^\infty f(a/\ell+iy)\,dy)}{\Omega},
 \qquad a\in(\mathbf Z/\ell)^\times .
\]
Take the surjective exponent \(t:(\mathbf Z/\ell)^\times\to\mathbf Z/p\) relative to the chosen generator, and \(c=t(-N^{-1})/2\), \(b(a)=t(a)-c\). For \(\chi(a)=\zeta_p^{t(a)}\) let
\[
 \Theta^c(X)=D\sum_{a}^{*}\mu(a)X^{b(a)}\in\mathbf Z[C_p],\qquad
 R_{\ell,p}=N_{\mathbf Q(\zeta_p)^+/\mathbf Q}\Theta^c(\zeta_p).
\]
The actual finite coefficient identity is
\[
 \Theta^c(\zeta_p)=D\zeta_p^{-c}\tau_\ell(\chi)L(E,\chi^{-1},1)/\Omega .   \tag{2}
\]
Indeed the real additive symbol is the mean of the symbols at \(a,-a\) since \(f\) has real Fourier coefficients. Summing against the even \(\chi\) and using the finite Gauss identity gives (2), by Mellin continuation of the additive twist. Its Gauss factor is a unit at \(p\), since \(\tau_\ell(\chi)\tau_\ell(\chi^{-1})=\ell\). The centered symbol is invariant under inversion: the Fricke involution with root sign \(+1\) sends \(a\) to \(-N^{-1}/a\), preserves \(\mu(a)\), and changes \(b\) to \(-b\). The zero augmentation is the Hecke identity \(\sum_a^*\mu(a)=(a_\ell-2)L(E,1)/\Omega=0\). These also show the displayed real norm is defined over the indicated maximal real subfield. The finite identities are the elementary depth-one part of the original integral Green quotient computation; no large residual image is needed for them.

If \(R_{\ell,p}\ne0\), every nontrivial power of \(\chi\) has nonzero central value in (2), by Galois conjugation of the integer symbol. Artin formalism gives \(L_K(\overline{\psi_d}(\chi\circ N_{K/\mathbf Q}),s)=L(E,\chi,s)\), with the same identity for the conjugate CM branch after relabeling. Over \(A\), the descent lattice of \(B_K\) is \(I=(\sigma-1)\mathbf Z[C_p]\simeq\mathbf Z[\zeta_p]\). Its full \(K\)-endomorphism ring is the cyclic centralizer on \(\mathcal O_K\otimes I\), namely \(\mathcal O_K[\zeta_p]=\mathcal O_L\) since the discriminants are coprime. Its degree is \(2\dim B\). The Serre–Tate values under all embeddings are those nonzero twists. Burungale–Flach Theorem 1.2 gives finiteness of \(B(K)\), the full \(\Sha(B/K)\), and the equivariant BSD identity. Finiteness descends to \(\mathbf Q\): the restriction kernel on \(\Sha\) is killed by two and finite by the usual 2-Selmer bound. [Burungale–Flach, *Cambridge J. Math.* **12** (2024), 357–415, Definition 1 and Theorem 1.2](https://doi.org/10.4310/CJM.2024.V12.N2.A2).

## Usual local conditions over \(\mathbf Q\)

The diagonal identifies \(B[\varpi]=E[p]\): a \(\sigma\)-fixed tuple in the trace kernel has all entries equal to a point killed by \(p\). At every place \(v\) of \(\mathbf Q\) the norm from \(E(M\otimes\mathbf Q_v)\) onto \(E(\mathbf Q_v)\) is surjective. At \(\ell\) this follows already from bijectivity of multiplication by \(p\) on \(E(\mathbf Q_\ell)\). At other finite places the extension is unramified, so residue trace on the graded formal group is surjective at every step (including \(v=p\)), as is the norm on the connected reduction by Lang. At old bad places the component groups have order prime to \(p\). Real places split since \(M\) is totally real. Local Tate duality for the principally polarized \(E\) makes restriction on \(H^1(\mathbf Q_v,E)\) injective. Thus \(\sigma-1\) maps the local points of the restriction of scalars onto \(B(\mathbf Q_v)\). If \(Y\) is such a point, \(NY=Q,\ pU=Q\), then \(W=Y-\operatorname{diag}U\) is a geometric point of \(B\) with \(\varpi W=(\sigma-1)Y\) and \(dW=-\operatorname{diag}dU\). Surjectivity of both maps gives equality of the usual Kummer images on the common module \(E[p]\). Since \(B(\mathbf Q)\) is finite and \(B(\mathbf Q)[\varpi]=E(\mathbf Q)[p]=0\), the first identity (1) follows.

## Equivariant length and quadratic descent

At primes of \(K\) above \(\ell\) we still have \(E(k_v)[p]=0\): for a split \(\ell\) use the hypothesis, and for an inert \(\ell\), \(\#E(\mathbf F_{\ell^2})=(\ell+1)^2\equiv4\bmod p\). Inertia acts through \(C_p\) on \(I\), and \(H^1(C_p,I\otimes T_pE)=E[p]\) with its original residue Frobenius action. After passing to the kernel of inertia onto \(C_p\), its \(H^1\) is torsion-free. Thus the rational component group of \(B_K\) has trivial \(p\)-part by the usual identification with the Frobenius invariants of inertia \(H^1\)-torsion. There can be two ramified places over \(\ell\); this verifies each. At old bad places inertia on the original Tate module has finite order prime to all sufficiently large \(p\) and \(I\) is unramified, so its \(H^1\)-torsion is zero. All other places, including those over \(p\), have good reduction. Both \(B(K)\) and \(B^t(K)\) are prime to \(p\): \(B[\varpi]=E[p]\), \(p\) is a unit times \(\varpi^{p-1}\), and the dual lattice \(I^\vee=\mathbf Z[C_p]/(\sum C_p)\) is integrally isomorphic to \(I\).

Here the period calculation is over \(K\) even though the symbol is rational. Choose \(x\in A\) giving a normal integral basis in the unramified étale algebra at each place of \(K\) above \(p\), possible by weak approximation. Its trace is a unit there. The restriction to \(B\) of \(\omega_x=\sum_j\sigma^j(x)\operatorname{pr}_j^*\omega_d\) generates the integral Néron differential lattice locally at \(p\) over \(\mathcal O_K[\zeta_p]\), by unramified descent from the split product and quotient by the diagonal sum. On Betti \(H^1\) the zeroth coordinate of the elliptic primitive functional \((\beta/\sqrt d)(a+bi)\mapsto a\) similarly generates the \(\mathcal O_L\)-lattice because \(I^\vee\) is the integral quotient by that sum. Definition 1 of BF uses \(2\operatorname{Re}\) of the integral. Hence the component period is \(2(\beta/\sqrt d)\sum_j\sigma^j(x)\zeta_p^{\pm jt}\), \(t\ne0\bmod p\). Its algebraic sum reduces modulo \(\zeta_p-1\) to \(\operatorname{Tr}x\), a unit. The inverse different of \(K/\mathbf Q\) is a unit at \(p\), the indicated bases make the fractional period ideal a unit there, and the fixed elliptic period \(\Omega/(\beta/\sqrt d)\) is a \(p\)-unit. In particular this comparison introduces no hidden \(\varpi\)-power.

BF, (2) and these local checks give for every \(w\mid p\)
\[
 \operatorname{length}_{\mathcal O_{L,w}}\Sha(B/K)_w
     = v_{\zeta_p-1}(\Theta^c(\zeta_p))-(p-1)v_p(D)
     =2v_p(R_{\ell,p})-(p-1)v_p(D).
\]
For the second equality the real cyclotomic completion is totally ramified with residue degree one; its uniformizer \(y=\zeta_p+\zeta_p^{-1}-2\) has valuation two in \(\mathbf Q_p(\zeta_p)\). The sum of the residue degrees for \(w\mid p\) in \(L\) equals two, whether \(p\) splits or is inert in \(K\). Thus the logarithmic size over \(K\) is twice this displayed length. By restriction-corestriction, with \(2\) invertible, the \(\pm\)-parts of \(\Sha(B/K)[p^\infty]\) are the usual rational groups for \(B\) and its quadratic \((-1)\)-twist. Indeed invariants on global and local \(H^1\) agree with the downstairs \(p\)-primary cohomology, and the twist gives the anti-invariants by quadratic descent. Twisting the trace-kernel construction commutes with its rational lattice and replaces \(E\) by \(E^{(-1)}\), whose rational equation equals that of \(E\) since its constant coefficient is zero. The two groups therefore have the same order, which proves the second identity (1).

Finally let \(M_r=D\sum_{b(a)=r}\mu(a)\) for \(1\le r\le(p-1)/2\) and \(C_\ell=\sum_r r^2M_r\). The symmetry and zero augmentation give \(\Theta^c=YA(Y)\), \(Y=X+X^{-1}-2\), \(A(0)=C_\ell\): indeed \((X^r+X^{-r}-2)/Y\) is an integral polynomial in \(Y\) with constant \(r^2\). Thus \(v_p(R_{\ell,p})=1\) exactly when \(p\nmid C_\ell\). If \(p\nmid D\), this condition or \(0<R_{\ell,p}^2<p^4\) forces the right side of (1) to equal two. The original rational Mordell–Weil rank is two, so the entire rational \(p\)-Selmer then has dimension two and \(\Sha(E/\mathbf Q)[p^\infty]=0\). The argument has not established such nonvanishing of \(C_\ell\bmod p\) for infinitely many \(p\).


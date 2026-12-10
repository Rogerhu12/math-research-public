# Two projected Robert units span the inert local unit space on at least one original curve

R57 Supplement 323. Fix a sufficiently large good prime \(p\equiv3\bmod4\). For \(d=137,219\) put \(K=\mathbf Q(i)\), \(F_d=K(E_d[p])\), \(K_0=K_{\mathfrak p}=\mathbf Q_{p^2}\), \(O=\mathcal O_{K_0}\), \(q=p^2\), \(N=q-1\). Use the two actual full \(f=8d\) smoothed Robert inputs of R313. Write \(u_d\) for the target unit and \(u_d^\star\) for its dyadic reference on the same marked curve, each evaluated at \(P_{\star,d}=-\Omega_d/p\). Constant factors may be removed by the normalization at the origin. The nontrivial character projections kill the constants. Let \(e\) be the rational idempotent for the residual division representation as in R159 and R301. At the unique place \(w\mid p\) of \(F_d\), the local module
\[
 U_d=e(\mathcal O_{F_{d,w}}^\times\widehat\otimes\mathbf Z_p)
\]
is free of rank two over \(O\). Use R301's specified isomorphism \({\bf W}_d=(W_0,W_1):U_d\longrightarrow O^2\). Define
\[
 D_d=\det\bigl({\bf W}_d(u_d^\star),{\bf W}_d(u_d)\bigr).
\]
Then **at least one of \(D_{137},D_{219}\) is nonzero at every such \(p\)**. Consequently for one fixed original curve this holds at infinitely many inert study primes. For each nonzero determinant its valuation is the exact length of a global abelian class-field quotient described below.

## The six logarithms before changing local coordinates

Fix an embedding of \(\overline{\mathbf Q}\) into \(\mathbf C_p\). The common-negative-point comparison R318 identifies the references, after \(E_d\to E_1\), with elements of \(F_1^\times\otimes\mathbf Q\), \(F_1=K(E_1[p])\), and the targets with elements of \(F_d^\times\otimes\mathbf Q\). Here and in the logarithms all factors are units at the chosen \(p\)-place. On the complex markings the map is \(z\mapsto\sqrt d\,z\) and carries \(P_{\star,d}\) to \(P_{\star,1}\). The normalized reference uses the \(\ker\varepsilon_1\)-orbit on the classes prime to \(8d\). The target uses \(\ker\varepsilon_d\). This retains both actual odd Euler deletions in the reference for \(219\).

Use the common field \(L=F_1(\sqrt{137},\sqrt{219})\) and write \(\Delta_1=\mathbf F_q^\times\). Its Galois group over \(K\) is the direct product of \(\Delta_1\) with the two independent signs. Indeed every nontrivial quadratic subfield of the second factor ramifies at an odd prime dividing \(137\cdot219\), whereas \(F_1/K\) is unramified away from \(2,p\). The division characters of \(F_d\) are \(\bar\psi_1\chi_d\), where \(\bar\psi_1\) denotes the reduction of the division character and \(\chi_d\) the corresponding old sign. In particular \(F_d\subset L\). The local fields \(F_{1,w}\) and \(F_{d,w}\) inside the chosen completion coincide: \(\sqrt d\) belongs to the unramified quadratic \(K_0\) for \(p\nmid 2d\), and the indicated twist is then an isomorphism over \(K_0\). This permits the actual reference to enter \(U_d\).

For a rational group element \(u\), meaning the class of a unit or a rational multiple of such a class, write
\[
 U_k(u)=\frac1N\sum_{a\in\mathbf F_q^\times}\omega(a)^{-k}\otimes u_a,
 \qquad L_k(u)=\log_p U_k(u),\qquad k=1,p .
\]
Here \(u_a\) is the same Robert function evaluated at \([a]P_\star\) and the logarithm acts linearly on the second factor. Thus \(U_k\) is a tensor over \(\mathbf Q(\mu_N)\). The action on the field factor alone has character \((\omega\bar\psi_1)^k\chi_d\) for a target, and \((\omega\bar\psi_1)^k\) for a reference. Both exponents are odd. The three \(k=1\) tensors for a common reference and the two targets are nonzero by the negative-point comparison. Explicitly, (1)–(2) of R159 give the finite index of the target component, and R313's starred analytic unit at \(-1/N\) gives the nonzero reference. The \(k=p\) tensors are their conjugates under the coefficient-only automorphism \(\sigma_0:\omega(a)\mapsto\omega(a)^p\) of \(\mathbf Q(\mu_N)\); hence they too are nonzero.

Choose one lift \(c_p\in G_{\mathbf Q_p}\) of unramified coefficient Frobenius \(\sigma\) on \(K_0\). It preserves \(L\) because \(L/\mathbf Q\) is normal. On \(\mu_N\) it acts by \(p\). On \(\operatorname{Gal}(L/K)\) conjugation carries the Gaussian division multiplier to its \(p\)-th power and fixes each quadratic sign. Indeed \(c_p\) acts semilinearly on the one-dimensional \(\mathbf F_q\)-line of \(E_1[p]\), since it conjugates \([i]\) to \([-i]\). Thus after applying \(c_p\) simultaneously to coefficients and field entries of \(U_p\), the field-only character is **still** \((\omega\bar\psi_1)^p\chi_d\) for the target, and likewise without \(\chi_d\) for the reference. Explicitly its value on \(g\) is \(c_p(\theta_p(c_p^{-1}gc_p))\) for the original character \(\theta_p\); the two \(p\)-power actions on the Gaussian factor cancel modulo \(N\).

Form the \(2\)-by-\(3\) matrix with columns
\[
 Z(u)=\begin{pmatrix}L_1(u)\\c_pL_p(u)\end{pmatrix},\qquad
 u=u^\star,\ u_{137},\ u_{219},
\]
where \(u^\star\) is either one of the two references on \(E_1\). Its six underlying tensors are nonzero in distinct field-only character spaces: the three old signs are distinct, and the tame exponents \(1,p\) are distinct modulo \(N\). They are therefore linearly independent over \(\overline{\mathbf Q}\). Brumer's \(p\)-adic logarithm theorem preserves this independence for the six entries. To see the hypotheses directly, take a finite set of generators modulo roots of unity for the multiplicative subgroup generated by all factors and their relevant conjugates. These generators have valuation zero at the chosen place, so their scalar logarithms are rationally independent: any rational relation raises to a product in the torsion kernel of the local unit logarithm. Brumer then gives independence over \(\overline{\mathbf Q}\). In particular all entries belong to the \(\overline{\mathbf Q}\)-linear span of actual logarithms of algebraic numbers.

Roy's strong six exponentials theorem now gives \(\operatorname{rank}_{\mathbf C_p}Z=2\). The criterion applies to matrices whose entries are algebraic linear combinations of logarithms, assuming row and column independence over \(\overline{\mathbf Q}\); the independence of all six entries gives both. Use D. Roy, *Matrices whose coefficients are linear forms in logarithms*, J. Number Theory 41 (1992), 22–47, §4, Corollary 2, p. 38. Its local field can be \(\mathbf C_p\), as specified on pp. 22–24. A second published statement, applied to the transpose, is A. Maksoud, *On the rank of Leopoldt's and Gross's regulator maps*, Doc. Math. 28 (2023), 1441–1471, §2, Proposition 2.2 and Corollary 2.4, pp. 1445–1446. [Published PDF](https://ems.press/content/serial-article-files/31139?nt=1)

## Both rows of the reference and the Honda factors

The two actual reference columns in this matrix are proportional with the **same** scalar in the two rows. For \(k=1\) their tensors differ by a factor \(\alpha\in\mathbf Q(\mu_N)^\times\). Indeed the \(\omega\)-eigenspace in the global units of \(F_1\) over this splitting field has dimension one by Dirichlet, and both tensors are already defined over it. If one uses normalized \(S\)-units, the finite old primes introduce no copy of this faithful character: dyadic inertia is nontrivial, the study place is unique, and the Frobenius at any other fixed prime is a fixed Gaussian generator unequal to one, hence remains unequal to one modulo every sufficiently large \(p\). This is the same multiplicity-one argument as in the common-negative-point comparison. For \(k=p\) the ratio becomes \(\sigma_0\alpha\) by coefficient-only conjugation. Applying \(c_p\) to the second row restores \(\alpha\), since \(p^2\equiv1\bmod N\). This handles the genuinely different old reference moduli and possible rational smoothing factors.

In each column put \(X=t^{-1}L_1(u)\) and \(Y=t^{-p}L_p(u)\), where \(t\) is the specified strict Honda parameter of that column's marked first-division point. R301 gives
\[
 W_0=pX,\qquad W_1=((1-p)X-\sigma Y)/p .
\]
The columns use the same standard Honda logarithm, so their \(t\)'s are roots of the same complete first-division equation, related by elements of \(\mu_N\). Indeed the \(N\) nonzero roots are precisely all \(\xi t\) by strict Honda equivariance. In particular \(t^N=p\tau\) is the same in all columns; it need not be replaced by \(p\). For a chosen common strict root \(t_\circ\) write \(t=\xi t_\circ\). Then
\[
 \binom{X}{\sigma Y}
 =\xi^{-1}
 \begin{pmatrix}t_\circ^{-1}&0\\0&c_p(t_\circ)^{-p}\end{pmatrix}
 \binom{L_1(u)}{c_p L_p(u)}
\]
because \(c_p(\xi)^p=\xi^{p^2}=\xi\). The comparison consists of an invertible diagonal row change and nonzero column scalings. Finally the change from \((X,\sigma Y)\) to \((W_0,W_1)\) is the same invertible matrix over \(K_0\) in all columns. No algebraicity is required of the Honda parameters, since they are inserted only after applying Roy. If both target determinants vanished, then each target would be proportional to its own nonzero reference; their proportional reference columns would make the entire matrix have rank one. This proves the assertion.

## The exact global quotient and the usual Selmer comparison

Let \(\mathfrak X_d=\operatorname{Gal}(F_d^{\mathrm{ab},p,S}/F_d)\), with \(F_d^{\mathrm{ab},p,S}\) the maximal abelian pro-\(p\) extension unramified at all finite places outside \(w\). Write \(\mathrm{rec}_w\) for local reciprocity into this global group and put
\[
 \mathfrak X_d^\star=e\mathfrak X_d\big/
            \mathrm{rec}_w(O\,e u_d^\star).
\]
The image is compact and closed. The reference vector is primitive since \(W_0(u_d^\star)=\mathcal S_{G_d^\star}(-1/N)\) is a unit. Thus \(U_d/O\,e u_d^\star\) is free of rank one. By the global idèle sequence, or by taking the inverse limit of ray class sequences of conductor \(w^n\), there is an exact sequence
\[
 \mathcal E_d=e(\mathcal O_{F_d}^{\times}\widehat\otimes\mathbf Z_p)
   \longrightarrow U_d\longrightarrow e\mathfrak X_d
   \longrightarrow A_d=e(\mathrm{Cl}(F_d)\otimes\mathbf Z_p)
   \longrightarrow0 .
\]
The local terms before the limit are units modulo the \(n\)-th principal-unit subgroup. The kernel in the limit is the closure of the global unit image, equal to the image of its compact \(p\)-adic completion. The idempotent is integral because \(N\) is a \(p\)-unit. Roots of unity have zero faithful component here. Consequently
\[
 0\longrightarrow U_d/(\operatorname{loc}_w\mathcal E_d+Oe u_d^\star)
 \longrightarrow\mathfrak X_d^\star\longrightarrow A_d\longrightarrow0.
\]
R159 gives \(Oe u_d=p^{\ell_d}\mathcal E_d\) with \(\ell_d=\operatorname{length}_O A_d\). The full \(8d\) target has the same \(O\)-line as the minimal old modulus: their ratio is supported on the already-present dyadic prime, so the full preimages of the primitive old points are again primitive, distribution replaces the first-division point by its Gaussian unit-modulo-\(p\) multiple, and the smoothing factor and the fixed power 12 are \(p\)-units. More explicitly, take a generator \(\beta=f/f_0\), of norm eight for \(f_0=(2+2i)d\). The old character factors through \(f_0\). Above a primitive old mark \(S\) at that conductor each preimage by \([\beta]\) is still primitive at \(f\): its Gaussian coordinate agrees with the unit coordinate modulo \(f_0\), and the two moduli have the same prime support. In the product of smoothing factors \(\Theta\), distribution over the fiber gives
\(\prod_{[\beta]Q=S}\Theta(P+Q)={\rm const}\cdot\Theta([\beta]P+S)\):
compare divisors using \((c,\beta)=1\) for the smoothing integer \(c\), so that \([c]\) is bijective on the kernel. The constant is killed by the weighted sum and the change of primitive \(p\)-point acts by an \(O\)-unit. This is exactly the target comparison used in R301 and R318. Relative to the primitive reference, the determinant on the image of a generator of \(\mathcal E_d\) thus has valuation \(v_p(D_d)-\ell_d\) if \(D_d\ne0\). This is the length of the first quotient in the last sequence, since \({\bf W}_d\) identifies \(U_d\) with \(O^2\). It follows that
\[
 \mathfrak X_d^\star\text{ is finite}\ \Longleftrightarrow\ D_d\ne0,
 \qquad \operatorname{length}_O\mathfrak X_d^\star=v_p(D_d)
       \quad\text{if finite}.
\]
If \(D_d=0\), the local quotient in the exact sequence has rank one. Thus at every sufficiently large inert prime the quotient is finite for at least one of the two original labels.

For the original usual Selmer group, R301 proves that nonzero \(\mathrm{Sha}(E_d/\mathbf Q)[p]\) forces \(W_0(u_d)\in p^4O\) and \(W_1(u_d)\in p^3O\). In particular it forces \(D_d\in p^3O\). If a finite \(\mathfrak X_d^\star\) has length at most two, R159 also gives \(r_d=\dim_{O/p} A_d/p A_d\le2\), and the rank-two usual parity and \(r_d\le s_d\le r_d+1\) give \(s_d=2\) and \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]=0\). Finiteness of the quotient alone does not give this length bound. R301 allows a primitive reference \((1,0)\) and a target \((p^4,p^k)\) with arbitrarily large \(k\ge3\); this example concerns the local estimates only.

At the rational Galois level the character singled out here is the finite-image Teichmüller lift of the residual representation. The original Gaussian Tate character is its product with the infinite principal Lubin–Tate character. These differ nontrivially on wild inertia. The class-field quotient above controls the former with its specified donor local line; the whole usual \(p\)-primary group and its central Taylor derivatives involve the latter. Passing to the common biquadratic extension does not identify their global classes: the reference and target have distinct old quadratic characters, and the semilocal conditions at all primes above \(p\) still decompose according to those characters. The proven exact determinant nonvanishing therefore supplies a finite index, while the necessary higher-order divisibilities at the original weight and the quadratic and cubic Taylor values at the center remain to be decided.

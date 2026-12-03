# R28 — A fixed nonzero Katz value attached to the other imaginary quadratic induction of the two weight-one forms

**已证明；中间进展。** This is an application of published Kronecker-limit formulas to the same Artin representations, not a finiteness theorem for either original usual Tate–Shafarevich group. For each \(\ell=137,73\) use the fixed representation of the weight-one cuspidal form of [R23](https://github.com/Rogerhu12/math-research-public/blob/60c47f64f85292a9122212888a009a92c5aecff4/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). Its original CM field is \(I=\mathbf Q(i)\). Write \(J_\ell=\mathbf Q(\sqrt{-\ell})\). There is a nontrivial primitive quadratic character \(\lambda_\ell\) of \(J_\ell\) and one fixed algebraic unit \(U_\ell\) such that

\[
 \mathrm{Ind}_{G_{J_\ell}}^{G_\mathbf Q}\lambda_\ell \simeq \rho_\ell,\qquad
 L_{\mathfrak p,\mathrm{Katz}}^{J_\ell}(\lambda_\ell)
       =-\frac{2}{e_\ell}(1-p^{-1})\log_{\mathfrak p} U_\ell\ne0 .
\]

This holds for every sufficiently large rational prime inert in \(I\) with \((\ell/p)=-1\), with the \(p\)-adic CM type specified below. Here \(e_\ell\) is the number of roots of unity in the fixed field cut out by \(\lambda_\ell\) over \(J_\ell\). The two sets of primes have intersection of natural density \(1/8\). The comparison concerns a primitive untwisted Artin character in the alternate CM field. The original elliptic curve and its first-quotient Cauchy integral use \(I\).

## The other induction and its conductor

In R23 the representation is \(\rho_\ell=\mathrm{Ind}_{G_I}^{G_\mathbf Q}\vartheta\), with \(\vartheta\) a primitive finite character of order four, \(\vartheta^c=\vartheta^{-1}\) and \(\vartheta^2=\chi_\ell\circ N_{I/\mathbf Q}\). Let \(c\) be complex conjugation. In an induced basis its image is the swap matrix. An element of \(G_I\) with \(\vartheta=i\) acts as \(r=\mathrm{diag}(i,-i)\). Thus the image is the dihedral group \(\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle\) of order eight, with \(s=\rho_\ell(c)\). The determinant is \(\eta=\chi_{-4}\), since it equals one on rotations and minus one on \(s\). The character \(\chi_\ell\) factors through this image: it is \(-1\) on \(r\) and \(+1\) on \(s\), by the displayed square and the reality of \(\mathbf Q(\sqrt\ell)\). The product \(\eta\chi_\ell\) cuts out \(J_\ell\). Its kernel in the image is \(\{1,r^2,rs,r^3s\}\), of type \(C_2\times C_2\). The restriction splits into two distinct quadratic characters whose values on \(r^2\) are both \(-1\); the two characters have opposite values on \(rs\). They are conjugate under \(G_\mathbf Q\). Inducing either one gives \(\rho_\ell\), by Frobenius reciprocity and irreducibility. Fix one and denote it by \(\lambda_\ell\). Its finite Hecke character has infinity type zero.

The conductor of \(\rho_\ell\) obtained from the original induction is \(4\ell^2\), since the conductor of \(\vartheta\) in \(I\) is the product of the two Gaussian primes over \(\ell\), of norm \(\ell^2\). The conductor formula for an induced character gives \(4\ell^2=|D_{J_\ell}|N\mathfrak f_{\lambda_\ell}\). It is also recorded for dihedral weight-one forms in Ferrara, introduction, preceding (4). Both primes \(\ell\) are \(1\bmod4\), so \(D_{J_\ell}=-4\ell\). Thus \(\mathfrak f_{\lambda_\ell}\) is the unique prime of norm \(\ell\), and the associated quadratic extension \(H_\ell/J_\ell\) ramifies there.

## A single algebraic unit at all primes in the stated set

Write \(\sigma\) for the nontrivial automorphism of \(H_\ell/J_\ell\). For this fixed conductor choose the imaginary quadratic Stark element \(u_{H_\ell}\) of Ferrara, Definition 2.10, defined up to a root of unity. Let
\[
 U_\ell=u_{H_\ell}/\sigma(u_{H_\ell}).
\]
The element \(u_{H_\ell}\) is a unit away from the prime above \(\ell\) by Proposition 2.7, Lemma 2.9, and Definition 2.10 of that paper. This prime in \(H_\ell\) is unique because the quadratic extension ramifies there. Hence the valuations in the quotient cancel there too, and \(U_\ell\) is a global unit. Kronecker's second limit formula (Ferrara, Theorem 2.11) gives
\[
 -e_\ell^{-1}\log|U_\ell|_v=L'(\lambda_\ell,0).
\]
Here \(|\cdot|_v\) is exactly the infinite-place absolute value in Ferrara's Theorem 2.11; no change to an unnormalized complex modulus is made. The \(L\)-series is primitive at the sole prime dividing the conductor. The identity \(\zeta_{H_\ell}(s)/\zeta_{J_\ell}(s)=L(\lambda_\ell,s)\) and the orders of these Dedekind zeta functions at zero give a simple zero: the totally imaginary quartic has order one, the imaginary quadratic has order zero. Thus \(U_\ell\) has infinite order. At every finite prime above \(p\) its image is a unit in a finite extension of \(\mathbf Q_p\). The kernel of the local logarithm on the group of units consists of roots of unity, as follows by raising to a power in the domain of the local logarithm-exponential isomorphism. Thus \(\log_p U_\ell\ne0\) at every such embedding. This argument uses the quadraticity of \(\lambda_\ell\), so the single projected unit is an actual quotient of two fixed algebraic numbers.

If \(p\nmid2\ell\), \(\eta(p)=-1\), and \(\chi_\ell(p)=-1\), then \(p\) splits in \(J_\ell\). Its Frobenius in the original representation has determinant \(-1\) and trace zero, since it is outside \(G_I\). The two Frobenius values of \(\lambda_\ell\) at the primes over \(p\) consequently equal \(+1,-1\) in some order. Choose \(\mathfrak p\) with \(\lambda_\ell(\mathfrak p)=+1\), so that \(\lambda_\ell(\overline{\mathfrak p})=-1\). Katz's \(p\)-adic Kronecker second limit formula in Ferrara, Theorem 5.5, with \(\psi=1,\ n=0,\ \tau(1)=1\), reads
\[
 L_{\mathfrak p,\mathrm{Katz}}^{J_\ell}(\lambda_\ell)
 =-\frac{1}{e_\ell}
 (1-\lambda_\ell^{-1}(\mathfrak p)/p)(1-\lambda_\ell(\overline{\mathfrak p}))
 \sum_{\tau\in\mathrm{Gal}(H_\ell/J_\ell)}\lambda_\ell(\tau)\log_p\tau(u_{H_\ell}).
\]
This proves the assertion with its indicated choice of orientation. The other orientation has a zero Euler factor. Finally \(\chi_{-4},\chi_{137},\chi_{73}\) are three independent quadratic characters, as seen from the squareclasses \(-1,137,73\). The density statements are Dirichlet's theorem in the finite residue classes giving the indicated signs.

For clarity on normalization, Ferrara also proves that for the **same** \(p\)-regular weight-one eigenpacket, the quotient of its cyclotomic specializations at two auxiliary \(p\)-power-order Dirichlet characters has an expression in projected Stark logarithms (Theorem 5.13; projector in §5.7). The modular symbol is evaluated at the cusp divisor \(\{0\}-\{\infty\}\). Corollary 5.11 has a meromorphic period factor when relating unnormalized eigencurve and Katz \(L\)-functions, with a qualification in Remark 5.10. The absolute nonzero number proved above is the canonically normalized Katz value in Theorem 5.5. Ferrara, [published paper](https://www.impan.pl/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/193/4/113478/a-p-adic-stark-conjecture-in-the-rank-one-setting), [author PDF](https://mathweb.ucsd.edu/~jferrara/pAdicStarkRankOne.pdf).

## Comparison with the original Cauchy period

The actual integral of [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md) on the Gaussian modular curve evaluates a mean of integrals from the marked CM point to its cyclic \(p\)-quotients. In complex coordinates its differential is a fixed multiple of \(F_\theta^{\rm per}(z)\,dz/(z-i)\). The zero of \(F_\theta^{\rm per}\) at \(i\) makes this regular at its base point. The Artin value above comes from \(J_\ell\), its split \(p\)-adic CM type, and a single algebraic unit on a fixed quadratic character. Identifying that value with the mean of integrals on the original \(I\)-supersingular residue disc, including periods and any local Euler factors, remains a separate assertion. The proved support/normalizations of the original finite vector must be respected. Nonzero logarithm by itself gives no uniform upper bound on its \(p\)-adic valuation.

Bruggeman–Choie–Diamantis, Theorem A and (2)–(3), prove that \(F\mapsto(\gamma\mapsto\int_{\gamma^{-1}z_0}^{z_0}(z-w)^{r-2}F(z)\,dz)\) induces an injection into a first cohomology group with analytic coefficient functions when \(r=1\). Thus the Cauchy kernel belongs to an established global complex theory. The variable \(w\) there belongs to the lower half-plane, the endpoints are in one modular-group orbit, and injectivity concerns the entire cocycle. The original mean takes \(w=i\) and sums over an isogeny orbit; it is one specialized functional. [Author preprint, Theorem A](https://arxiv.org/pdf/1404.6718).

At nonsplit primes the cuspidal branch in Andreatta–Iovita assumes weight \(k\ge 2\), with geometric primitives in \(\operatorname{Sym}^{k-2}\). The interpolation construction uses conductor \(p^n\) sufficiently deep, \(n\ge2\) for \(p\ge5\). These hypotheses differ from the weight-one first-quotient mean. The Kronecker limit formula in their paper uses its Eisenstein branch. [Published article](https://ems.press/journals/cmh/articles/14298283), [authors' PDF, introduction and §7](https://arxiv.org/pdf/1905.00792). Ehlen's Theorems 1.1–1.3 express CM values of regularized theta lifts in terms of harmonic weak Maaß lifts; the logarithms are Fourier coefficients of selected harmonic preimages. They do not identify this Cauchy mean with a logarithm. [Author paper](https://arxiv.org/pdf/1701.03662).

There is also a direct obstruction to obtaining the comparison by just changing the inducing field in the complex toric family. Put \(B=IJ_\ell\). The image of \(G_B\) is the center \(\{1,r^2\}\) of the dihedral image. Both characters on restriction equal its nontrivial character. Consequently
\[
  \lambda_\ell\circ N_{B/J_\ell}=\vartheta\circ N_{B/I}.
\]
Base change and tensor induction of characters identify the R23 toric \(L\)-series, whose torus character is \(\xi_m=\rho_b^{2m+1}\vartheta^{-1}\), as
\[
 L_I(s,\mathrm{BC}_I(\pi)\otimes\xi_m)
  =L_B(s,(\lambda_\ell\circ N_{B/J_\ell})(\xi_m\circ N_{B/I}))
  =L_B(s,\rho_b^{2m+1}\circ N_{B/I}).
\]
Equivalently this is \(L_I(s,\rho_b^{2m+1})L_I(s,\rho_b^{2m+1}(\chi_\ell\circ N_{I/\mathbf Q}))\). This calculation uses unitary normalizations as in R23. The fixed finite character from the other quadratic induction cancels identically. Even replacing its remaining exponent formally by zero would give the trivial character over \(B\). It would not isolate \(\lambda_\ell\) as a factor.

At the indicated inert primes there is an additional obstruction at infinity types. The two \(p\)-adic places of \(B\) each have degree two. Over one of the two split embeddings of \(J_\ell\), both embeddings of \(I\) occur. A \(p\)-ordinary CM type must select all embeddings at one of the two places (and none at its conjugate), hence it is induced from \(J_\ell\). The weight difference between a selected embedding and its complex conjugate has opposite signs at the two selected embeddings for every nonzero exponent induced from \(I\). A parallel norm shift does not change these differences. Katz's interpolation types \(k\Sigma+\kappa(1-c)\) on either critical cone have strictly positive differences \(k+2\kappa_\sigma\) at all \(\sigma\in\Sigma\). Therefore the Gaussian toric weights never belong to this ordinary interpolation cone at these primes. This argument uses only the classical interpolation property, and places no restriction on possible separately proved values away from that cone. See Burungale–Hsieh, [introduction, (ord) and the interpolation formula (i)](https://www.math.ntu.edu.tw/~mlhsieh/research/VVMU.pdf).

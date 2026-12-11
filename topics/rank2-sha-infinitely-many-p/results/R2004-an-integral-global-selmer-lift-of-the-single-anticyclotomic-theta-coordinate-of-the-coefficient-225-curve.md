# R2004 — An integral global Selmer lift of the single anticyclotomic theta coordinate of the coefficient-225 curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-integral-global-selmer-lift-of-the-single-anticyclotomic-theta-coordinate-of-the-coefficient-225-curve.md)。以下保留全部证明正文。

# An integral global Selmer lift of the single anticyclotomic theta coordinate of the coefficient-225 curve

Let \(C/\mathbf Q\) be \(y^2=x^3+225\), with its actual CM character \(\psi\) over \(K=\mathbf Q(\sqrt{-3})\). Let \(p\) be a sufficiently large good inert prime in the range of the integral comparison for the original graph. Put \(\mathcal O=\mathcal O_{K_p}\), \(k=K_p\), \(T_C=T_pC\), \(\Gamma=\operatorname{Gal}(K_\infty/K)\) for the anticyclotomic \(\mathbf Z_p\)-extension, \(\Lambda=\mathcal O[[\Gamma]]\), and \(T=\gamma-1\). All characteristic ideals below use the same Iwasawa action. In particular the Pontryagin dual in Agboola–Howard has its contragredient action. Use the root-number signed local line \(\mathcal H_\epsilon\) **containing** the localized Robert system. Write \(v\) for its chosen integral \(\Lambda\)-basis.

The input from the [original integral graph comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) is the equality of complete characteristic ideals
\[
         \operatorname{char}_\Lambda(\mathcal H_\epsilon/\operatorname{loc}\mathcal C)=(F^2).
          \tag{1}
\]
Here \(\mathcal C\) is the module of the twisted elliptic units and \(F\) denotes the one graph coordinate of the target, up to an integral unit in the common comparison ring. The quotient by the arithmetic rank-zero reference uses the section for coefficient 5625. The distinction from a bare unit theta frame is explained in the [reference correction](../notes/2026-12-10-keeping-the-arithmetic-reference-separate-from-the-unit-theta-frame.md). A unit change to \(F\) scales the class below by the same unit. The integral assertion about the ideal and the assertion about a specific coordinate after a coefficient or frame change are distinguished in §3.

**Theorem.** In the native coefficient ring choose a generator \(F_0\) of the single-factor ideal of (1). There is a unique class
\[
                      c_{F_0}\in\mathcal S_{\rm rel}=\mathcal S_\epsilon,
           \qquad \operatorname{loc}_p c_{F_0}=F_0v.                 \tag{2}
\]
Here \(\mathcal S_{\rm rel}=\varprojlim_n\operatorname{Sel}_{\rm rel}(K_n,T_C)\), with corestriction transition maps. If \(u\) is an integral generator of this global module and \(c_{F_0}=Hu\), then
\[
              (H^2)=\operatorname{char}_\Lambda(X_{\epsilon,\rm tor}).
                                                                         \tag{3}
\]
The square in (3) is an element square. At the bottom of the tower,
\[
       c_{F_0}(K)\otimes 1\ne0\text{ in }H^1(K,T_C)\otimes_{\mathcal O} k
             \quad\Longleftrightarrow\quad
                   \Sha(C/\mathbf Q)[p^\infty]\text{ is finite}.       \tag{4}
\]
In particular a finite nonzero usual primary group satisfies (4). Equations (2) and (3) concern the full Iwasawa algebra, including its height-one prime over \(p\).

## 1. Freeness of the compact global module

The local decomposition of Burungale–Kobayashi–Ota gives \(\mathcal H=\mathcal H_\epsilon\oplus\mathcal H_{-\epsilon}\), both lines free of rank one (Burungale–Kobayashi–Ota, *Rubin’s conjecture on local units in the anticyclotomic tower at inert primes*, Theorem 5.8). Agboola–Howard, Proposition 3.3(i), Theorems 3.6 and 4.2, then give rank one and torsion-freeness of \(\mathcal S_{\rm rel}\), its equality with \(\mathcal S_\epsilon\), and injectivity of localization into \(\mathcal H_\epsilon\). Indeed the kernel is the zero compact strict group and the quotient by \(\mathcal S_\epsilon\) is torsion inside \(\mathcal H/\mathcal H_\epsilon\). [Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*, §§3–4](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf).

We also need integral freeness. Write \(\mathbf T=T_C\otimes_\mathcal O\Lambda\) with the tautological inverse action for cohomological Shapiro, so that \(H^1(G_{K,S},\mathbf T)\) is compact Iwasawa cohomology (corestriction at finite levels). Take \(S\) to contain the primes over \(2,3,5,p\) and the archimedean place. At the old primes the nontrivial finite inertia of the primitive CM character has order dividing six, prime to \(p\). The residual representation and its Tate dual have no inertia invariants there. Local duality and the local Euler characteristic away from \(p\) give zero residual local cohomology. Passing up the finite powers of the maximal ideal by their residual subquotients and taking inverse limits gives the same vanishing for the deformation. Thus the above \(H^1\) is the actual compact relaxed group.

Here is an elementary depth check on this \(H^1\). The residual character at \(p\) has tame image of order \(p^2-1\); in particular \(H^0(G_{K,S},T_C/p)=0\). One also has \(H^0(G_{K,S},\mathbf T/p)=0\), since a nonzero invariant would give a nonzero invariant in the first nonzero graded piece for \(T\) and that graded piece is a copy of \(T_C/p\). The long exact sequence for multiplication by \(p\) on \(\mathbf T\) shows that \(p\) is injective on the global \(H^1\) and that its quotient modulo \(p\) embeds into \(H^1(G_{K,S},\mathbf T/p)\). Multiplication by \(T\) on this last module is injective by the long exact sequence for \(\mathbf T/p\) and the vanishing of \(H^0(G_{K,S},T_C/p)\). Hence \((p,T)\) is a regular sequence on the finite global module. The two-dimensional regular local ring \(\Lambda\) has finite global dimension, so the Auslander–Buchsbaum formula gives projective dimension zero. The module is free, and it has rank one by Agboola–Howard. This proves the needed integral saturation without replacing a rank-one module by its double dual.

## 2. The divisibility on every height-one prime

Write \(\operatorname{loc}_p u=Gv\). This gives \(0\ne G\in\Lambda\) and \(\operatorname{char}(\mathcal H_\epsilon/\operatorname{loc}\mathcal S_{\rm rel})=(G)\). Put \((B)=\operatorname{char}(\mathcal S_{\rm rel}/\mathcal C)\). The exact sequence comparing these two quotients and (1) imply \((GB)=(F_0^2)\). Agboola–Howard (4.1), with precisely the root-number sign above, gives
\[
           (G)\operatorname{char}_\Lambda(X_{\epsilon,\rm tor})=(B).
                                                                         \tag{5}
\]
In particular \(G\mid B\). For every height-one \(P\) of \(\Lambda\), write \(g_P=\operatorname{ord}_P G\), \(b_P=\operatorname{ord}_P B\), \(f_P=\operatorname{ord}_P F_0\). Then \(2 f_P=g_P+b_P\) and \(b_P-g_P\ge0\), whence \(g_P\le f_P\le b_P\). Including \(P=(p)\) gives the two integral divisibilities \(G\mid F_0\mid B\). Now put \(c_{F_0}=(F_0/G)u\). This is an element of the original global lattice. Injectivity of localization proves uniqueness and shows that the answer is independent of \(u\). Formula (5) gives
\[
                      \operatorname{char}(X_{\epsilon,\rm tor})
                                  =\big((F_0/G)^2\big).
\]
This proof used characteristic ideals of the elliptic-unit submodule and did not require it to be saturated.

There is also a direct equation with the actual original Robert class. For the fixed smoothing \(s=(11)\), the two-smoothing distribution relation is \(d_s z_{\mathfrak a}=d_{\mathfrak a}z_s\) in the compact module. It follows by applying the commuting two norm-minus-Artin operators to the same Robert distribution before applying Kummer and the CM twist. In the norm-minus-CM convention the augmentation of \(d_s\) is \(121-\psi((11))=132\), since \(11\) is inert and \(\psi((11))=-11\). A change to the inverse-Artin convention moves the corresponding unit throughout. For the study primes at issue this smoothing element is a \(\Lambda\)-unit; the old degree 648 is also a unit. Consequently the actual smoothed \(z=z_s\) generates \(\mathcal C\). If \(\operatorname{loc}z=\mathscr L v\), there is \(\eta\in\Lambda^\times\) with \(\mathscr L=\eta F_0^2\). Injectivity of localization gives the **global** equality \(z=\eta F_0 c_{F_0}\). This proves integral division of the compatible system, including cases in which a finite-level image of \(F_0\) is a zero divisor: the images of (2) under corestriction-compatible specialization supply the divisions. No cancellation in a finite group ring was used.

## 3. Coordinate choices and the bottom specialization

Here is the coefficient-ring form of the construction. When the chosen physical graph has coefficients in a comparison extension and differs from \(F_0\) by a unit \(u_F\) there, its exact lift is \(u_F c_{F_0}\) in the base-changed global module. The native ideal and class up to native units can be obtained by Weierstrass descent in (1). In an unramified complete discrete coefficient extension, let \(F_{\rm phys}=p^\mu P(T)U(T)\) with \(P\) monic distinguished and \(U\) a unit. The native Rubin element then has \(\mu\)-invariant \(2\mu\) and distinguished polynomial \(P^2\), by uniqueness of preparation. The coefficients of \(P\) descend to \(\mathcal O\) by successively comparing coefficients from the top of the monic square; two is invertible. Thus \(p^\mu P\) gives \(F_0\). In any comparison over which the established Rubin \(\mu\)-invariant vanishes, the identical argument uses only the distinguished monic polynomials and no uniformizer factor. Equivalently, if the original comparison is already made over \(\Lambda\), one may work with its own \(F\) directly. These assertions never identify a transcendental or unramified frame unit with a unit of the native global module.

For the bottom point localize at \(P=(T)\). The primitive \(u\) specializes to a nonzero rational global cohomology class: the exact sequence for multiplication by \(T\) on \(\mathbf T\) injects \(\mathcal S_{\rm rel}/T\mathcal S_{\rm rel}\) into \(H^1(G_{K,S},T_C)\). The image of the generator of this copy of \(\mathcal O\) remains nonzero after tensoring with \(k\). Hence \(c_{F_0}(K)\otimes k\ne0\) exactly when \(H=F_0/G\) is a unit at \((T)\). The [original capitulation and signed calculation, (4)–(5)](../notes/2026-12-11-the-original-tate-shafarevich-classes-that-capitulate-in-the-supersingular-anticyclotomic-tower.md) identifies
\[
 \dim_k\left((X_{\epsilon,\rm tor})_{(T)}/T(X_{\epsilon,\rm tor})_{(T)}\right)
       =\operatorname{corank}_{\mathcal O}\Sha(C/K)[p^\infty].
\]
For \(C/\mathbf Q\) the right side equals the rational \(\mathbf Z_p\)-corank: restriction and the order-two idempotents give the two complex-conjugation spaces, and multiplication by \(\sqrt{-3}\) exchanges them by an isomorphism at these \(p\). A cofinitely generated primary group is finite precisely when its corank is zero. Nakayama at the DVR and (3) now prove (4).

There is an exact bottom identity in the oriented height normalization. Write
\[
  e=(\log_C Q)P-(\log_C P)Q,\qquad
  P=(-6,3),\quad Q=(6,21),
\]
and retain \(\lambda_v,h_0\) and the anticyclotomic parameter of [the signed Bockstein computation, (4)–(6)](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). The original coordinate has \(F_0(0)=0\): its ideal is that of the single \(T\)-divisible angular graph factor. Hence \(c_{F_0}(K)\) is strict. If it is zero, it lies in \(k e\). If it is nonzero, (4) makes the rational usual group the Mordell–Weil space and its strict subspace is \(k e\), the kernel of the local logarithm. In either case write it as \(c e\). The cone definition of the signed Bockstein applied to the integral lift (2) pairs its bottom class with a usual class \(y\) by the oriented local pairing of \(\big(\operatorname{loc}c_{F_0}/T\big)(0)=F_0'(0)v_0\) with \(y_p\). This is the boundary computation of the cited proof for an arbitrary global lift with strict bottom: its global coboundary is zero, and the only localization to divide by \(T\) is at \(p\). To remove a possible real scalar ambiguity one can apply the identity also to every \(a c_{F_0}\), \(a\in\mathcal O\). With \(I_\delta(z)=(z-\bar z)/(2\delta)\), the two sides in that normalization are
\[
 h_0 I_\delta(a c\,\overline{\ell(y_p)}),\qquad
 I_\delta(a F_0'(0)\lambda_v\,\overline{\ell(y_p)}).
\]
Use \(y=P\), whose logarithm is nonzero, and the nondegenerate \(\mathbf Q_p\)-bilinear trace coordinate with \(a=1,\delta\). This gives
\[
         c_{F_0}(K)\otimes 1
               =\frac{\lambda_v}{h_0}\,F_0'(0)\,e.                  \tag{6}
\]
The supersingular mixed-height theorem used in the cited computation supplies \(h_0\ne0\); transversality and local Tate duality give \(\lambda_v\ne0\). This proof never cancels \(F_0'(0)\), so (6) includes primes at which the derivative vanishes. For \(z=\eta F_0c_{F_0}\), the first global derivative of \(z\) accordingly recovers the previously normalized \([T^2]\mathscr L\) formula, with its original smoothing and sign.

The full graph comparison provides the squared ideal in the local line. The signed characteristic-ideal product gives the two factors in (5), and the capitulation calculation identifies their difference of orders at augmentation. The additional consequence here is (2) in the integral global cohomology module, together with the specialization (6) for that single-coordinate class. The nonzero class over \(\Lambda\) can have zero bottom specialization. Proving that this specialization survives for infinitely many different \(p\), or identifying it with a fixed arithmetic class whose specializations survive, would settle the stated usual-primary problem.

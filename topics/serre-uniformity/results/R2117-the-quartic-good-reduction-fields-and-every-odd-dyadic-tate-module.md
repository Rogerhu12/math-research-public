# R2117: the exact quartic good-reduction fields and all odd local Tate modules

This is the dyadic consumer for the actual rational-half Frey curves. It identifies the full local Galois modules and their pairing multipliers for every odd prime, including five. In particular, the previously exhibited multiplier from a degree-five isogeny is not a necessary restriction at two.

The reconstructed source [quartic good-reduction fields](../notes/2026-12-08-the-quartic-good-reduction-fields-and-all-odd-tate-modules-at-two.md) was read in full at immutable commit 83c8109dd2d77dc6a91802a28b9458bde7ff8e85, blob 1ac3e9eb21636792f5a3d3f86e4221adda20a757. Its complete proof follows.


Let \(p>37\), \(P=p^h\), and use an actual original half
\[
 U-V=2z^2,\qquad U=3^jX^{4P},\quad V=Y^{4P},\qquad j\in\{1,5\},
 \quad (z,6XY)=1,\quad e=(z/3)=(-1)^{(z-1)/2}.
\]
The sign identity is the one proved for the original positive denominator factorization in the [local Frey comparison](../notes/2026-12-08-full-local-frey-torsion-at-the-original-prime-two-and-the-endpoints.md). Use the unprimed and primed Frey curves
\[
 E:y^2=x^3+4zx^2+2Ux,\qquad E':y^2=x^3-8zx^2-8Vx
\]
and \(F:y^2=x^3+4x^2+6x\). Set
\[
 L_+=\mathbf Q_2(\zeta_{16}-\zeta_{16}^{-1}),\qquad
 L_-=\mathbf Q_2(\zeta_{16}+\zeta_{16}^{-1}).
\]
Each is cyclic, totally ramified of degree four. The three curves \(E,E',F^{(e)}\) acquire good reduction over \(L_e\). Their inertia image is exactly \(C_4\); any finite extension giving good reduction has ramification index divisible by four. Over the maximal unramified extension the minimal good-reduction field is its compositum with \(L_e\). Over \(L_e\) the residue field is \(\mathbf F_2\), and each of the three good special fibres has five points and Frobenius polynomial \(T^2+2T+2\).

For **every** odd prime \(\ell\), including five, one has locally at two
\[
 T_\ell E \simeq T_\ell E' \simeq T_\ell F^{(e)}
\]
by Galois-equivariant maps preserving the Weil pairing. Indeed the full centralizer on each of these lattices has determinant group \(\mathbf Z_\ell^\times\). This removes the apparent exceptional prime \(5\) and the apparent restriction to multiplier squareclass \(5\) in the two residue classes where the fixed comparison goes through a rational \(5\)-isogeny. The earlier comparison gave an available multiplier furnished by that isogeny.

## 1. The character of the four nonzero points on a rational five-isogeny

Write \(F^{(s)}:y^2=x^3+4s x^2+6x\) for \(s=\pm1\). Its four points with
\[
 x^2+4s x+2=0,\qquad y^2=4x
\]
are the nonzero points of a rational cyclic subgroup of order five. For each point \(Q\), the tangent slope is \(-2s x/y\), with square \(x\). Hence \(x(2Q)=-4s-x\) is the other root. Doubling again gives \(4Q=\pm Q\); \(4Q=Q\) would imply \(2Q=-Q\) with the same abscissa, impossible. This proves the assertion and its Galois stability.

For \(s=+\), take \(x=-2+\sqrt2\); its square roots are \(\pm(\zeta_{16}-\zeta_{16}^{-1})\) with a consistent choice of \(\sqrt2=\zeta_8+\zeta_8^{-1}\). For \(s=-\), take \(x=2+\sqrt2\); its square roots are \(\pm(\zeta_{16}+\zeta_{16}^{-1})\). Thus each \(L_s\) is precisely the field of a generator of this subgroup. It already contains every multiple. In \((\mathbf Z/16)^\times\) the stabilizers of the two generators are \(\{1,7\}\) and \(\{1,15\}\), respectively. The quotient in both cases is cyclic of order four (the image of \(3\) has order four). The primitive \(16\)-th cyclotomic extension of \(\mathbf Q_2\) is totally ramified, by the Eisenstein polynomial for \(\zeta_{16}-1\), so both assertions about degree and ramification follow.

The invariant \(j(F^{(s)})\) is integral at two: \(v_2(c_4)=5\), \(v_2(\Delta)=9\). Thus the inertia action on \(T_5F^{(s)}\) is finite by potential good reduction. This finite image has order prime to five, because an element of order five on a two-dimensional \(\mathbf Q_5\)-space would require the fourth-degree irreducible fifth cyclotomic polynomial. Reduction modulo five is faithful on that finite image, its kernel being pro-five. The determinant on dyadic inertia is one. An inertia element acting trivially on the indicated five-line therefore reduces to an upper triangular unipotent, whose order is one or five, and must be trivial. Conversely, inertia acting trivially on \(T_5\) fixes every point of the line. The true inertia kernel is exactly the intersection with the kernel of the \(L_s\) character; its quotient is \(C_4\) since \(L_s\) is totally ramified. Néron–Ogg–Shafarevich gives good reduction over \(L_s\). For any finite good-reduction extension the corresponding inertia subgroup lies in this kernel, forcing ramification index a multiple of four. These statements concern minimal degree and the canonical field over \(\mathbf Q_2^{\rm nr}\), so no uniqueness of a totally ramified descent over \(\mathbf Q_2\) is needed.

Over \(L_s\), the five-line consists of rational points and specializes injectively by prime-to-two good reduction. Therefore the reduced group over \(\mathbf F_2\) has order divisible by five. Hasse gives the integer interval \(1\le\#\le5\), hence precisely five and trace \(-2\).

## 2. Integral centralizers and the sign of Frobenius

On the good geometric special fibre over \(L_s\), the inertia action comes from automorphisms fixing the origin. Choose a generator \(\mathcal J\) of its faithful \(C_4\). Its square is \([-1]\): the endomorphism ring of an elliptic curve has no zero divisors, so a nontrivial endomorphism of order two is \([-1]\). Each prime-to-two Tate module identifies with the corresponding one on the good geometric fibre. The inertia kernel is the same on every such module, since elliptic-curve endomorphisms act faithfully there. In particular the decomposition action factors through
\[
 \operatorname{Gal}(L_s\mathbf Q_2^{\rm nr}/\mathbf Q_2)
   =C_4\times\operatorname{Gal}(\overline{\mathbf F}_2/\mathbf F_2).
\]
The product description uses the fact that \(L_s/\mathbf Q_2\) is Galois and totally ramified. Let \(\pi\) denote arithmetic Frobenius fixing \(L_s\), acting by the Frobenius endomorphism on the fibre. It commutes with \(\mathcal J\); this follows on the Tate module from the product and hence on the endomorphisms by faithfulness. Its Frobenius polynomial gives \((\pi+1)^2=[-1]\). Since it commutes with \(\mathcal J\), the factorization of \((\pi+1)^2-\mathcal J^2\) implies \(\pi+1=\mathcal J\) or \(-\mathcal J\). Choosing the sign of the inertia generator therefore gives \(\pi=-1+\mathcal J\). This choice uses the Frobenius fixing the stated quartic field.

For every odd \(\ell\), the order \(A_\ell=\mathbf Z_\ell[i]\), with \(i\) acting by \(\mathcal J\), is either the ring of integers in an unramified quadratic field or the product of two copies of \(\mathbf Z_\ell\). In its split case both eigenspaces have rank one: inertia has determinant one whereas a scalar square root of \(-1\) in dimension two has determinant \(-1\). Thus \(T_\ell F^{(s)}\) is free of rank one over \(A_\ell\). The centralizer on its rational representation is \(\mathbf Q_\ell[i]\) and the integral automorphism centralizer is \(A_\ell^\times\): commuting with \(\mathcal J\) suffices as \(\pi=-1+\mathcal J\). Its determinant is the quadratic-algebra norm, surjective onto \(\mathbf Z_\ell^\times\). In the split algebra this is multiplication of the two coordinates. In the unramified case the residue norm is onto; at depth \(n\ge1\), the norm of \(1+\ell^n t\) has first term \(1+\ell^n\operatorname{Tr}(t)\bmod\ell^{n+1}\). Surjectivity of the residual trace and completeness lift all principal units.

It follows more generally that every isogenous model over \(\mathbf Q_2\) has the same integral odd Tate module with the same possible pairing multipliers. An isogeny identifies the rational representations, hence transports the other lattice into the same \(\mathbf Q_\ell[i]\)-line. It is stable under \(\mathcal J\), so is a full fractional \(A_\ell\)-ideal. All such ideals are principal, also for the split product. Multiplication by a suitable invertible element of \(\mathbf Q_\ell[i]\) carries the first lattice onto it and commutes with Galois. On rank-two Tate modules a lattice isomorphism has unit Weil-pairing multiplier in compatible symplectic frames. By composing with a lattice automorphism of any prescribed unit determinant, one can give the isomorphism multiplier one. This argument applies when the degree of the isogeny is divisible by \(\ell\).

## 3. The actual Frey curves

The [good-model descent comparison](../notes/2026-12-08-full-local-frey-torsion-at-the-original-prime-two-and-the-endpoints.md) provides a Galois-equivariant symplectic identification at two of the full odd Tate module of \(E\) with that of the fixed model \(F_0\) in this table:
\[
\begin{array}{c|cccc}
 z\bmod 8 &1&7&3&5\\ \hline
 F_0& F_{1,+}&F_{1,-}&F_{5,+}&F_{5,-}\\
 e&+&-&-&+
\end{array}
\]
Here \(F_{1,s}=F^{(s)}\) and \(F_{5,s}:y^2=x^3+44s x^2+486x\). The comparison used the same good-model coordinate transformation on the two equations congruent modulo \(32\) and the same descent action, and holds also at \(\ell=5\). The sign in the second line uses quadratic reciprocity at the prime factors of \(z\).

To verify the degree-five link in the last two columns without any missing kernel convention, put \(D=x^2+4x+2\) and
\[
 f=x+\frac{32(x+1)}D-\frac{64(x^2+2x+2)}{D^2}.
\]
Direct substitution and differentiation give
\[
 (x^3+4x^2+6x)\,(f')^2=f^3+4f^2-154f+608 .
\]
Thus \((f+16,yf')\) maps \(F\) to \(F_{5,-}\). The distinct poles at the two roots of \(D\) have order two as rational functions of \(x\), since \(x^2+2x+2=-2x\ne0\) there. At infinity \(f=x+O(1/x)\), so the map sends the identity to the identity and has degree five (the degree of \(f\) on the abscissa line). Its kernel is the five-line from §1. Twisting the map by \(-1\) gives \(F^{(-1)}\to F_{5,+}\). Consequently \(F_0\) is isogenous to \(F^{(e)}\) in all four columns. Section 2 gives an integral symplectic comparison even at five. Finally \(E\to E'\) is the rational quotient by \((0,0)\); either the same fractional-ideal argument after identifying the rational modules, or the degree-two isogeny followed by a centralizing unit of norm \(1/2\), gives the symplectic comparison for \(E'\) at every odd \(\ell\).

Using the \(5\)-adic identification, the kernel on inertia is the previously computed one for \(F^{(e)}\). This proves all assertions on good reduction of \(E,E'\), and the trace \(-2\) of their good fibre over \(L_e\) follows from the identical representation at a Frobenius fixing \(L_e\). In particular any globally imposed unit Weil-multiplier class passes this specific dyadic test at every odd power.


## Independent polynomial certificate and scope

Here is an integer polynomial certificate for the isogeny used above. With \(D=x^2+4x+2\), put
\[
\begin{split}
 N={}&x^5+8x^4+52x^3+112x^2+68x-64,\\
 M={}&x^6+12x^5+22x^4+48x^3+108x^2+432x+648.
\end{split}
\]
Then \(f=N/D^2\), \(M=N'D-2ND'\), and the full polynomial identity is
\[
 (x^3+4x^2+6x)M^2-N^3-4N^2D^2+154ND^4-608D^6=0.
\]
The root independently multiplied the integer coefficient arrays using arbitrary precision integers and obtained the zero polynomial. Translating \(f\) to \(f+16\) changes the target to
\[
 y^2=x^3-44x^2+486x,
\]
as required for the \(j=5\) column. This checks all coefficients, signs and the kernel convention used in the dyadic comparison.

The full proof also explains why the isogeny at five causes no missing Tate lattice. A lattice stable under the actual \(C_4\) inertia is a fractional ideal in the maximal étale quadratic algebra \(\mathbf Z_\ell[i]\). Its ideal is principal; a Galois-equivariant lattice isomorphism can therefore be chosen even if the original isogeny has degree divisible by \(\ell\). The surjective norm on its automorphism group then adjusts the unit pairing multiplier to one. There is no appeal to reduction of a rational isogeny modulo its degree.

Thus two contributes no obstruction to any of the globally required **unit** multiplier classes in this branch, at any odd power. It continues to impose the exact good-reduction field and inertia kernel found here. This local conclusion leaves the odd endpoint tests and the global rational-half problem in [open.md](../open.md). It neither establishes an actual half nor eliminates one by the existence of a local comparison.

The root read and checked the source and the preceding good-model descent proof in full. The degree-four kernel, the residue-field trace, the commuting Frobenius, and the integral centralizer argument were checked separately. The good-reduction equivalence invoked in Section 1 is the Néron--Ogg--Shafarevich criterion: Serre--Tate, [*Good reduction of abelian varieties*, Theorem 1](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf), Annals of Mathematics 88 (1968), 492--517.

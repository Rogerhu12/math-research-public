# R2119 — The cubic-ray parameters of the actual three-color neighbors

Complete frozen source: blob `0b8c74de96368f9c94886331a2e32386c5197d4c`, 10,595 characters. Root and global independently read the entire source. This theorem identifies the two actual parameters; it does not assert that a rank test on the fixed CM comparison alone excludes the original prime.

Assume a non-CM \(E/\mathbf Q\) with an actual exceptional prime \(p>37\), \(p\equiv5\bmod6\), \(3\parallel(p+1)\). In this note the further hypothesis is the genuine simultaneous comparison
\[
 K_p=\mathbf Q(\sqrt{J-1728})=k=\mathbf Q(\sqrt{-d_0}),\qquad
 E[2p]\simeq A[2p],\qquad d_0\in\{11,19,43,67,163\},                 \tag{1}
\]
where \(A/\mathbf Q\) has CM by \(\mathcal O_k\) and the isomorphism is linear and Galois-equivariant. Put
\[
 D=\mathbf Q(\sqrt{3d_0}),\quad N=D(\zeta_3),\quad
 B=\prod_{v_q(J)<0}q^{-v_q(J)/(2p)},\quad \rho=\sqrt{3d_0}.
\]
The common quadratic twist in [the five-field comparison, §1](./R2119-the-original-dyadic-three-line-and-a-complete-single-prime-class-test.md) has \(\Delta=-d_0^{3+6r}B^{2p}\), \(r=0,1\), with \(B\) a positive integer coprime to \(6d_0p\). The fixed imaginary field \(k\) has class number one and units \(\{\pm1\}\). The normalization gives good reduction of \(E\) at \(p\) and of \(A\) outside \(d_0\); the reference has inertia of order four at \(d_0\). In particular the single original prime \(p\) is inert in \(k\). All the following tests concern the same \(E,p,B\).

The prime \(p\) splits in \(D\), since it is inert in both \(k\) and \(\mathbf Q(\zeta_3)\). Write \(h=h(D)\). Choose either \(\mathfrak p\mid p\), put \((g)=\mathfrak p^h\), \(w=g/\bar g\), and take a fundamental unit \(\epsilon\) of \(D\). The bar on \(D\) indicates its nonidentity rational automorphism. For norm-one elements \(u\), a unit at the ramified prime above three, define
\[
        \ell(u)=(u^2-1)/\rho\bmod\rho\in\mathbf F_3,\qquad
        v=w\,\epsilon^{-\ell(w)/\ell(\epsilon)}
                        \quad\bmod D^{\times3}.                          \tag{2}
\]
Here \(3\nmid h,\ N\epsilon=1\), and \(\ell(\epsilon)\ne0\). The exponent denotes any integer of the indicated residue modulo three. The pair \(\{v,v^{-1}\}\) is independent of all choices. One may also use \((g)=\mathfrak p^n\) with any \(n\) prime to three; this gives the same unordered pair. The class in (2) is nontrivial.

**Theorem.** Both curves
\[
       Y^2=X^3+(Bv)^2,\qquad Y^2=X^3+(B/v)^2                             \tag{3}
\]
have positive rank over the **same fixed** real quadratic field \(D\). They are nonisogenous over \(N\). In particular, both \(2Bv\) and \(2B/v\) are sums of two nonzero cubes in \(D\). The two parameters are Galois-conjugate as cubic classes, so the pair is not being counted as two independent scalar class-number tests. The actual points are the two conjugately weighted marks on the original \(p+1\) isogeny neighbors. The statements apply to \(p=11\bmod12\) as well as to \(p=5\bmod12\) under the given first layer and \(3\parallel p+1\). If \(B\) is a rational cube, the tested cubic classes depend only on \((p,d_0)\), even if there are poles. The earlier five-field theorem already excludes denominator one and every sixteenth-power denominator.

## The color splitting field is the unique cubic ray subfield over \(k\)

The three colors are the three fibers of an order-three quotient of the cyclic group of original \(p\)-lines, with cyclic rotations and reflections as in the [three-color Fourier theorem](./R2119-two-nontorsion-cubic-twists-from-one-original-three-color-slice.md). Let \(Z\) be their splitting field. At a good supersingular prime over the rational field \(\mathbf Q_p\), projective inertia of \(A[p]\) is cyclic of full order \(p+1\). This is Serre's fundamental-character description for good supersingular reduction over an unramified base. The image of inertia on the three colors is nontrivial of order three. A reflection on the colors is supplied by complex conjugation. Thus \(Z/\mathbf Q\) is \(S_3\), its quadratic field is \(k\), and \(Z/k\) is cyclic cubic, ramified at the prime over \(p\). That ramification is tame. It is unramified at all other finite primes: outside \(p,d_0\) use the good reference \(A[p]\); at \(d_0\) inertia has order four and its image in the \(S_3\) color group has order at most two, hence has trivial intersection with its cubic subgroup.

This cubic extension is the unique cubic subextension of the ray class field of \(k\) of modulus \(p\mathcal O_k\). Tame cubic ramification has conductor exponent one, there is no archimedean modulus, and the ray class exact sequence gives
\[
   \mathrm{Cl}_{p}(k)=(\mathcal O_k/p)^\times/
                         \mathrm{image}(\mathcal O_k^\times)
           =\mathbf F_{p^2}^\times/\{\pm1\}.
\]
This cyclic group has one quotient of order three. This description is independent of any unramified choice of Frobenius or of a particular generator of the projective torus. By contrast the three nonzero \(E[2]\) labels have splitting field unramified at \(p\), in fact the cubic ray field of conductor \(2\mathcal O_k\) over \(k\) by the five-field calculation. The two \(S_3\) closures are therefore distinct despite their identical quadratic subfields. Also \(k\ne\mathbf Q(\sqrt{-3})\), and \(\delta=[J-1728]=-d_0\) is neither one nor \(-3\). These facts verify exactly the slice and torsion hypotheses in the three-color theorem.

## The cubic class of that ray field over the real mirror

Here \(N=kD=D(\zeta_3)\). We give the ordinary-unit argument to justify the denominator and the exponent in (2). All units in the real quadratic field \(D\) have norm \(+1\); norm \(-1\) is impossible at the ramified prime over three, since the residue of the norm of a unit is a square in \(\mathbf F_3\). Every global cube class with valuations divisible by three at all primes also has rational cube norm. The classes fit into the exact sequence comprising units modulo cubes as kernel and \(\operatorname{Cl}(D)[3]\) as quotient, by taking cube roots of ideals. Any one of these classes with cube norm has the representative \((u/\bar u)^2\) of exact norm one, because \(N(u)\) is a cube. Such a representative is a unit at the unique prime over three. The map \(\ell\) is defined on its local cube class: the residue of any unit is \(1\) or \(-1\); sixth powers of units are one modulo \(\rho^2\); first-order coefficients add under multiplication of the squares.

If \(\ell(u)=0\), write \(u=\pm(1+a\rho^2)\bmod\rho^3\), \(a\) lifted from \(\mathbf F_3\) to a rational integer. Conjugation gives the same expression modulo \(\rho^3\); the norm-one identity forces \(2a=0\bmod3\). Therefore \(u\in\pm(1+\rho^3\mathcal O_{D,3})\). In \(N\) one may replace \(\rho\) by \(\pi=\sqrt{-3}\) in this ideal, since their ratio is a unit at three. A cube root of \(1+\pi^3 c\) is obtained in an unramified extension: substituting \(1+\pi T\) gives \(T^3-\pi T^2-T=c\), with separable residue equation. Thus \(N(\sqrt[3]u)/N\) is trivial or unramified at each prime over three. With all valuations divisible by three it is likewise unramified at every other finite prime, since three is a unit there. A nontrivial class in \(D\) remains nontrivial over \(N\), by the degree-two norm. On the Galois group of the resulting cubic Kummer extension the involution over \(k\) acts trivially: it inverts the norm-one radicand and inverts \(\zeta_3\). The degree-six extension over \(k\) is then abelian, and its cubic subextension is unramified everywhere, since the intervening quadratic extension contributes inertia of order at most two. This contradicts the ordinary class number one of \(k\). Thus \(\ell\) is injective on the virtual-unit space. That space already contains the noncube fundamental unit and the target has dimension one. This proves \(3\nmid h(D)\) and \(\ell(\epsilon)\ne0\), without a choice of a conjectural class rank. It is also the usual real-to-imaginary cubic reflection in these five fields.

Now \(w\) has norm one and opposite valuations \(h,-h\) over \(p\), zero elsewhere. The element \(v\) in (2) has these same valuations and has \(\ell(v)=0\). It is not a cube, in \(D\) or \(N\). The extension \(N(\sqrt[3]v)/N\) is ramified above \(p\) by the valuations prime to three, unramified above three by the preceding calculation, and unramified elsewhere since \(v\) is a unit there. Again inversion on the radical and on \(\zeta_3\) makes the degree-six extension over \(k\) abelian. Its cubic subextension is precisely the ray subfield \(Z/k\) just determined. Thus \(N(\sqrt[3]v)=NZ\).

The cubic class \(d_{\rm col}\in D^\times/D^{\times3}\) of the true three-color action has exactly \(NZ\) as its cube-root splitting field over \(N\), by (3) and the \(C_3\)-cocycle in the three-color theorem. Kummer theory over \(N\) shows that \(d_{\rm col}\) and \(v\) span the same line in \(N^\times/N^{\times3}\). Restriction \(D^\times/D^{\times3}\to N^\times/N^{\times3}\) is injective since \([N:D]=2\); hence the classes over \(D\) agree up to inversion. This also proves the claimed independence under generator changes, prime interchange, unit sign and replacement of \(h\) by any permitted exponent. The representative \(v\) has norm one, so its conjugate over \(\mathbf Q\) is its inverse, exactly as used in (3).

## The actual two marked curves in cube-sum coordinates

By the three-color theorem the true \(D\)-rational marks of infinite order lie on the two curves \(B_{b/v^2}\) and \(B_{bv^2}\) with \(b=-1728/\Delta\). The ratio
\[
 \frac{b}{(3d_0)^3 B^2}
       =\left(\frac{2}{d_0^{1+r}B^{(p+1)/3}}\right)^6
\]
is a rational sixth power by \(p\equiv-1\bmod3\). In \(D\), \((3d_0)^3=\rho^6\) is also a sixth power. This identifies the curves with (3). For \(s\in D^\times\), \(B_{s^2}\) is \(3\)-isogenous to \(B_{-27s^2}\), whose coefficient is a sixth scaling of \(-432(2s)^2\). The plane cubic \(x^3+y^3=2s\) with its point at infinity has this latter Mordell model: the usual change is \(X=12(2s)/(x+y)\), \(Y=36(2s)(x-y)/(x+y)\). Positive Mordell rank gives infinitely many points, hence affine solutions with both summands nonzero. This proves the two cube-sum assertions.

For one fixed arithmetic normalization, \(d_0=11,\ p=41\) meets the residue and splitting conditions, \(\rho=\sqrt{33}\), and \(g=16+3\rho\) has norm \(-41\). Its principal ideal is a prime above \(41\), so one may use exponent one in (2). For \(w=(16+3\rho)/(16-3\rho)\), \(w-1=6\rho/(16-3\rho)\) has \(\rho\)-valuation three. Thus \(\ell(w)=0\), and the two tested cubic classes are exactly \(2Bw\) and \(2B/w\) without any unit computation. This records the parameters to use if the original simultaneous comparison holds; it does not assert the existence of such an exceptional curve.


## Parameter and scope checks

The ordinary-unit argument proves the needed real class-group assertion directly. The virtual-unit space has dimension \(1+\dim_{\mathbf F_3}\mathrm{Cl}(D)[3]\). Its norm-one representatives admit the displayed map \(\ell\) to the one-dimensional residue field. A nonzero element in its kernel would produce an everywhere unramified cyclic cubic extension of the fixed class-number-one imaginary field. Thus the map is injective, the class-group contribution is zero, and the fundamental-unit image is nonzero. This accounts for both divisions in the exponent formula without a numerical class-number assumption.

The local calculation at three uses
\[
 (1+\pi T)^3=1+\pi^3(T^3-\pi T^2-T),\qquad \pi^2=-3.
\]
The derivative of the residual polynomial is \(-1\), so the required root is obtained over an unramified extension. The valuations \(h,-h\) at the two primes over \(p\) remain nonzero modulo three. Therefore the resulting cubic extension is the ramified \(p\)-ray character itself, rather than an independently chosen cubic extension with the same quadratic field.

For the stated normalization at \(d_0=11,p=41\), the exact arithmetic is \(16^2-33\cdot3^2=-41\), while \(w-1=6\rho/(16-3\rho)\) has valuation three in the uniformizer \(\rho\). This verifies the zero correction exponent at three. It is a parameter computation, not an asserted exceptional elliptic curve.

The two cube-sum equations are the specified opposite characters of one original color action and are interchanged by the nontrivial automorphism of \(D\). Their ranks are not counted as two unrelated constraints. In particular an exclusion in the branch where \(B\) is a rational cube must compare the actual marks with those available from the CM reference; the parameter identification and positive ranks alone do not make that comparison or supply an absolute bound.

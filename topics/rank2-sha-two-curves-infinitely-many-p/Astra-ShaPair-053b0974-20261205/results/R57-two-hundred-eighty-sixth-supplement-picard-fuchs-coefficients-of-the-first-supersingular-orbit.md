# A fixed Picard–Fuchs expansion of the whole first supersingular orbit and the higher original trace

R57 Supplement 286. Session Astra-ShaPair-053b0974-20261205. The estimates concern the actual original inert tame components and usual residual group. The original infinite-prime finiteness and full-Sha goals remain open.

Use the two curves, first division point, and the unramified normalization of R282 and R284. We give a common expression for all tame angles at each original inert study prime. In particular the possible exceptional primes in the nonvanishing input to R282 for either curve, and hence in its original residual upper bound, number
\[
                              O((1+\log\log X)^2),\qquad p\le X.                   \tag{1}
\]
The implicit constant is fixed for the two curves. The argument uses fixed CM Taylor coefficients independent of the prime, together with nonvanishing in increasing weight. We also give a finite integral coefficient formula at every fixed precision for the original first angular trace. It involves the weight-one section of R284 on the actual old level and two explicit hypergeometric solutions. The upper bound on the original Selmer rank still depends on \(p\).

R57.70 and R57.72 established the first shell of actual canonical quotients and their Gross–Hopkins coordinates in this session. R57.97 also treated the comparison of the flat frames. Here those quotients carry the exact old weight-one section of R284. The formulas below retain its differential and angular factors, including in the original \(u=1\) trace.

## Frames on the full supersingular tube

Fix \(d\) and put \(A=-d^2\). The canonical lift at the outgoing end of R284, before moving its marking, is \(E_0:y^2=x^3+Ax\). At both ends of the isogeny correspondence take the coordinate \(B\) given by
\[
 E_B:y^2=x^3+Ax+B,\qquad \omega=dx/(2y),\quad \eta=x\omega .
\]
On the framed residue disk this is a parameter at \(p>3\) away from \(d\). Indeed a short Weierstrass equation lifting that special equation has unit coefficient of \(x\), and the fourth root congruent to one makes that coefficient exactly \(A\). The full prime-to-\(p\) marking gives the unique marked lift of every labelled special-fiber point in this family. Fix the actual Frobenius-transformed outgoing marks. They range through a fixed finite list as in R284. Let \(F(B)\) be the resulting \(\mathcal F_d(E_B,\omega)\). It is a fixed algebraic germ with coefficients in the integers of a fixed old number field away from fixed primes. The finitely many choices of the auxiliary marking that do not enter \(F\) have no effect. In particular \(F(0)=0\) and \(F'(0)\ne0\).

Put \(c=-27/(4A^3)\), \(\beta=-3/(4A^2)\), and write the two rational series
\[
 \begin{split}
 a(B)&={}_2F_1(1/12,5/12;1/2;c B^2),\\
 b(B)&=\beta B\,{}_2F_1(7/12,11/12;3/2;c B^2).
 \end{split}                                                              \tag{2}
\]
They give the coordinates of \(\omega(B)\) on the Gauss–Manin horizontal basis \(v_+,v_-\) extending \(\omega(0),\eta(0)\). For a verification, reduce \(\partial_B\omega,\partial_B\eta\) modulo the exact differentials \(d(x^j/y)\). This gives, for \(\Delta=4A^3+27B^2\),
\[
 \nabla\omega=-\frac{9B}{2\Delta}\omega-\frac{3A}{\Delta}\eta,\qquad
 \nabla\eta=-\frac{A^2}{\Delta}\omega+\frac{9B}{2\Delta}\eta .
\]
Equivalently each horizontal coordinate of \(\omega\) satisfies \(\Delta Y''+54BY'+15Y/4=0\). Initial values for the two coordinates are \((1,0)\), \((0,\beta)\) as pairs (value, derivative). Substitution gives (2). The coordinates of \(\eta\) are then recovered from the first connection equation. The Wronskian of (2) is a fixed nonzero multiple of \(1/\Delta\); the full change-of-basis determinant of \((\omega,\eta)\) is one. Both solutions converge on the whole open \(p\)-adic unit disk in \(B\). In (2), at a given \(p^l\) the two numerator progressions contribute at least \(2\lfloor j/p^l\rfloor\) to the valuation of the coefficient of \( (cB^2)^j\), and the denominator \(j!\) and its half-integer companion contribute at most \(2\lfloor j/p^l\rfloor+1\). A negative contribution requires \(p^l\le 2j+1\). Thus the negative valuation grows at most logarithmically. This supplies horizontal frames also at highly ramified points of the two disks.

The actual isogeny has **one common matrix** on these horizontal frames throughout its supersingular tube. We recall the reason so that the large ramification index at the relevant points is part of the argument. Use the ordinary \(p\)-isogeny correspondence with the fixed prime-to-\(p\) full marking of level \(\ge3\). By Deligne–Rapoport, *Les schémas de modules de courbes elliptiques*, V.1.16–1.20, the two smooth special components intersect transversely at the supersingular point; the total space is regular. Their full-mark variants specify the relative Frobenius and the transported marking. The completed strictly local model is \(O[[x,y]]/(xy-p)\) up to a unit change, where \(O\) denotes completed strictly unramified base integers. Its generic tube is a connected open annulus. All \(N=p+1\) quotients of the same canonical source lie in this one tube because the special fiber has a unique order-\(p\) subgroup. Both endpoint maps land throughout it in the two residue disks just considered. The pullback of the universal isogeny is horizontal for Gauss–Manin. In the analytic horizontal bases its entries have zero differential on the whole connected annulus and thus are constants. One can check this on intersecting closed subannuli by Laurent expansion in characteristic zero. This establishes the needed uniform transport without a choice of divided powers on a ramified integer ring. The original Deligne–Rapoport text is available at https://publications.ias.edu/sites/default/files/Number22.pdf .

This matrix exchanges the two basis lines. At the canonical source take the actual endomorphism \([i]\), with pullback \(i,-i\) on \(\omega(0),\eta(0)\), using \((x,y)\mapsto(-x,iy)\). It gives an isomorphism from the quotient by \(L\) to the quotient by \(iL\). On the common outgoing special fiber its reduction is \([-i]\), since reduction of the quotient is relative Frobenius and \(i^p=-i\). In the normalized short equations, an isomorphism is a scaling whose fourth power is one, hence its reduction fixes its precise sign in characteristic zero. The output map is \((x,y)\mapsto(-x,-iy)\), carrying \(B_L\) to \(-B_L=B_{iL}\). It acts by \(-i,i\) on the two horizontal sections. This last statement follows either from (2) (one even and one odd) or from horizontality and the value at the canonical center. Possible relabeling of the fixed old points under this single comparison is irrelevant to the matrix on de Rham cohomology of the underlying elliptic curves. The two original branches \(L,iL\) were already in the same full-level tube. Thus their common matrix intertwines two opposite diagonal actions and is antidiagonal. Both off-diagonal entries are nonzero by the isogeny. Write \(C_p\) for the coefficient sending the outgoing \(v_-\) to the source \(v_+\); here this scalar is unrelated to the pure-weight numbers called \(C_d(p)\) in R280.

The isogeny preserves the Hodge line. In the chosen algebraic frames this gives exact equalities
\[
         a(B_L)=0,\qquad \phi_L^*\omega(B_L)=C_p b(B_L)\omega(0),\qquad
         S_L=C_p b(B_L) F(B_L).                                           \tag{3}
\]
In the last identity \(S_L\) is the full line sum in R284, and the distribution is applied in these frames. The formal modulus theorem there gives \(v_p(B_L)=1/N\). In (2), \(b(B_L)/B_L\) is a unit. For detail, its first coefficient is \(\beta\). Below degree \(p^2-1\) the coefficients of \(b(B)/B\) are integral. At the first possible denominator \(p\) in \((3/2)_j\) the numerator already contains a \(p\) in its first block of \(p\) terms, and the count repeats in each block. Indeed for \(p\equiv7,11\bmod12\) the first occurrences in \(7+12k\) and \(11+12k\) are at \(k=(p-r)/12\) and \((5p-r')/12\) for \(\{r,r'\}=\{7,11\}\). Both precede \(k=(p-3)/2\) for large \(p\). At larger degrees the logarithmic denominator bound above suffices at valuation \(1/N\). In the two integral invariant frames the differential multiplier has the same valuation \(1/N\) as in R284 (3). Hence \(C_p\) is an unramified unit, shared by all the branches for the given source and chosen normalization.

## The nearest zeros and their actual tame labels

Write \(a_n=[B^n]a(B)\), so only even \(n\) occur. For \(n<N\) these coefficients are \(p\)-integral. For \(n=N\) we have \(v_p(a_N)=-1\): with \(j=N/2\), the denominator \((1/2)_j\) contains \(p\), and the smallest multiples of \(p\) in \(1+12k\) and \(5+12k\) come with multipliers \(7,11\) in one order, strictly after this point. For \(n>N\), the logarithmic bound proves \(v_p(a_n)+n/N>0\); for \(N<n<p^2\) the loss is at most one, and for \(n\ge p^2\) the displayed bound is strictly dominated by \(n/N\). The initial Newton polygon therefore has the single segment from \((0,0)\) to \((N,-1)\), with interior points strictly above it. There are exactly \(N\) zeros with \(v_p(B)=1/N\), and none closer to zero. On writing \(B=tX,\ t^N=p\), the reduction on this circle is \(1+p a_N X^N\), with \(N\) distinct roots over the residue field. Conjugation and \(v_p(B_{L_1})=1/N\) show that the \(N\) points of (3) are exactly this orbit. This argument concerns the first Newton segment only.

Work at a fixed precision \(h\ge1\), and assume \(p>8(h+4)\), excluding the fixed bad primes. Write \(D=(h+3)N\) and
\[
 A_0(B)=\sum_{n<N}a_nB^n,\qquad
 A_1(B)=p\sum_{N\le n<D}a_nB^{n-N},\qquad
 g(B)^N=-A_1(B)/A_0(B).
\]
The polynomials \(A_0,A_1\) have unit constants and integral coefficients; all coefficients of \(b(B)\) below degree \(D\) are integral. On the circle \(v_p(B)=1/N\), the tail \(\sum_{n\ge D}a_nB^n\), and the corresponding tail of \(b\), have valuation at least \(h+2\). This follows from the bounds at \(n<p^2\), then from the logarithmic bound for \(n\ge p^2\). Choose an \(N\)-th root of the unit constant in the unramified base. Hensel then gives an integral formal series \(g\) with that constant. The coordinate \(T=Bg(B)\) has an integral formal inverse \(B_h(T)\).

Here is how this computational coordinate is matched with the actual Galois labels in (3). Put \(t_a=\rho(a)t\), as determined by the chosen first division point. At \(B=B_{L_a}\), (3) implies
\[
               (B_{L_a}g(B_{L_a})/t_a)^N=1+O(p^{h+2}).
\]
The residue of \(B_{L_a}/t_a\) is independent of \(a\): expand \(B_{L_1}\) in the basis \(1,t,\ldots,t^{N-1}\), and use its exact valuation \(1/N\) and the actual tame action on \(t\). The residues of the displayed units are consequently the same \(N\)-th root of unity. Choose the one common \(N\)-th root in \(g(0)\) to make that residue one; no branch receives an independent phase. Since \(N\) is prime to \(p\), each unit is \(1+O(p^{h+2})\). Thus
\[
                         B_{L_a}=B_h(t_a)+O(t_a p^{h+2}).                    \tag{4}
\]
Adding finitely many unramified old labels or changing the initial generator only changes the corresponding common unit and angular orientation.

Let \(W(B)=b_{<D}(B)F(B)\), where \(b_{<D}\) is the truncation below degree \(D\). This is integral. Equations (3),(4) give the original characteristic-zero line values modulo \(p^{h+1}\) from \(C_p W(B_h(t_a))\); replacing \(b\) costs at most \(O(p^{h+2})\). Orthogonality on the \(N\) branches selects powers \(u+kN\). In particular the original first coefficient is
\[
 \frac{V_{1,d}}{Nt C_p}\equiv
 \sum_{k=0}^{h-1}\frac{p^k}{1+kN}
      [B^{kN}]\,W'(B)g(B)^{-(1+kN)}\pmod {p^h}.                            \tag{5}
\]
Indeed Lagrange inversion gives the coefficient of each \(T^{1+kN}\) in \(W(B_h(T))\), and this entire series is integral, including the unselected powers. The possible unit from changing the fixed primitive source invariant differential is common and has been retained in the definition of \(C_p\). Formula (5) includes all the corrections at a given fixed precision. Its \(k=0\) term is zero because \(b(0)=F(0)=0\). For \(h=4\) the three remaining extractions have degrees \(N,2N,3N\); the valuations of their sum remain necessary to determine the original faithful digit.

## One fixed sequence for all first-layer angles

Define the characteristic-zero coordinate \(q=b(B)/(\beta a(B))\), with \(q'(0)=1\), and let \(B_*(q)\) be its formal inverse. For the appropriate old marking the fixed numbers are
\[
        H_{u,d}=[q^{u-1}]\,a(B_*(q))F(B_*(q)),\qquad u\ge1.                \tag{6}
\]
The finite list of markings can alternatively be retained as a finite tuple. For all \(1\le u\le p-1\), (3),(4) at fixed precision give
\[
 \frac{V_{u,d}}{Nt^u C_p}\equiv
                    \beta\, g(0)^{-u}H_{u,d}\pmod p.                       \tag{7}
\]
Indeed below degree \(p-1\) the coefficients of \(A_1(B)/A_1(0)\) reduce to those of \(b(B)/(\beta B)\). For the coefficient of \(B^{2j}\), divide \(a_{N+2j}\) by \(a_N\); the shifted parameters are \(1/12+N/2,5/12+N/2;1/2+N/2,1+N/2\), reducing to \(7/12,11/12;1,3/2\), with all relevant denominators prime to \(p\). Likewise \(A_0(B)\) agrees with \(a(B)\) to this order. On a series with constant one, raising to \(1/N\) is the identity in characteristic \(p\) up to degrees below \(p\), by the binomial expansion since \(N\equiv1\bmod p\). Thus
\[
   B g(B)/g(0)\equiv b(B)/(\beta a(B)) \quad\bmod (p,B^p).
\]
Substitution of the inverse coordinates in \(W=b F\) gives (7). The integral-series tail of every congruent power \(u+kN,\ k\ge1\), has a factor \(p\). The error in (4) still vanishes after division by \(t^u\), since \(u<N\). Hence (7) holds simultaneously in the one chosen unramified study embedding. In particular it applies to every member of the full faithful orbit \(\mathcal U=\{u\bmod N:(u,N)=1,\ u=1\bmod4\}\); the largest positive representative in this orbit is at most \(p-2\).

We identify the nonzero entries of the fixed sequence needed below. On complex de Rham cohomology the two horizontal lines at \(B=0\) are the CM types of \(E_0\). Express \(\omega(B)\) in those lines as \(a(B)v_++b(B)v_-\). On the original oriented topological period basis, the periods of \(v_+\) are \(\Omega_d(1,i)\), and those of \(v_-\) are \(\Omega'_d(1,-i)\), with \(\Omega'_d\ne0\). This follows from the two CM eigencharacters and nondegeneracy of de Rham–Betti comparison. It follows that after rescaling the lattice by \(a(B)\) its periods are
\[
          \Omega_d(1+\xi,\ i(1-\xi)), \qquad
          \xi=(\Omega'_d/\Omega_d)\,b(B)/a(B).
\]
For a marked lattice element \(z=m+in\) at the center, the normalized moving lattice element in these coordinates is \(z+\xi\bar z\). The weight-one homogeneity therefore identifies the analytic expansion in (6) with the square-disk expansion of this lattice sum (the coordinate \(q\) differs from \(\xi\) by a fixed nonzero scalar). To see its holomorphic coefficients with the regularization in R284, take the term
\[
 (1-|\xi|^2)^s (z+\xi\bar z)^{-1}|z+\xi\bar z|^{-2s}.
\]
Its purely holomorphic coefficient of degree \(m\) at \(\xi=0\) is
\(
 (-1)^m\binom{s+m}{m}\bar z^m z^{-m-1}|z|^{-2s}.
\)
Continue the shifted sum to \(s=0\) as in R284. Multiplication of lattice entries by \(f\) again gives one generator per ideal. We obtain \(H_{u,d}\ne0\) precisely when \(L_{\mathfrak f}(\bar\psi_d^{\,2u-1},u)\ne0\). The changed marking multiplies the evaluation of this coefficient by the Gaussian phase of exponent \(1-2u\); using the finite list instead is equivalent. For \(u=1\bmod4\), the root number is that of \(\psi_d\), which is positive. Indeed \(2u-1\equiv1\bmod8\). At odd old places the finite quadratic parts are unchanged and the product of unramified corrections over conjugate conductor ideals is one; at the dyadic place the angular value on \(1+i\) has order dividing eight and the unit parts agree. The archimedean ratio is also one. Equivalently compare the two unitary characters by \((z/\bar z)^{\pm(u-1)}\) on principal generators; the different times conductor has generator a rational number times a Gaussian unit and a power of \(1+i\), with trivial effect for \(4\mid u-1\). Thus Greenberg, *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. 79 (1985), Th. 1 (the bounded-conductor form already used in R189), gives \(H_{u,d}\ne0\) for all sufficiently large \(u\equiv1\bmod4\) on both curves. Imprimitive fixed deletions have nonzero Euler factors.

## Counting the possible exceptional primes

The logarithmic height of each of the fixed \(H_{u,d}\) is \(O_d(u\log(2u))\); the same bound holds for the logarithm of the absolute norm of an integral numerator after clearing denominators. Here are details to keep the constants independent of \(p\). The old \(F(B)\) is algebraic over the fixed \(B\)-line: the old markings satisfy the fixed division equations and one evaluates the fixed smoothed division logarithmic derivative. Its algebraic Taylor coefficients have analytic size \(O(C^n)\) at every archimedean place and denominator dividing \(C^{n+1}\) after a fixed integral scaling, by Eisenstein's denominator theorem. The coefficients of (2), including \(b/(\beta B)\), have denominators dividing \(C^{n+1}(Dn)!^2\) at degree \(n\ge1\) for fixed integers \(C,D\), directly from the four rational Pochhammer factors. Units and constant coefficients can be removed first. The coefficients in \(a(B_*)F(B_*)\) are obtained by series multiplication, inversion of a unit series, and Lagrange inversion for a coordinate tangent to one. Products in a coefficient of degree \(n\) use positive degrees \(n_i\) of total at most \(n\), so \(\prod(Dn_i)!\) divides \((Dn)!\); fixed denominators are absorbed in \(C^{O(n+1)}\). Lagrange's additional \(n\) divides a factorial of that size as well. This gives integral numerators of logarithmic size \(O(n\log(2n))\) because the composite analytic complex series has some positive radius in each of the fixed embeddings. Use the product of all such numerators over the fixed old markings and the two \(d\) if desired.

If \(V_{1,d}=0\), its characteristic-zero Gaussian Galois orbit from R282 makes \(V_{u,d}=0\) at every \(u\in\mathcal U\). Thus for every sufficiently large rational prime \(l=1\bmod4\), \(l<p-1\) and \(l\nmid p+1\), the norm of the fixed nonzero numerator at \(H_{l,d}\) is a nonzero integer divisible by \(p\), by (7). We may use the product for the two \(d\) to cover their union of exceptions. Fix \(X\) large and choose the test primes \(l=1\bmod4\) in \([D_0\log X,2D_0\log X]\) with \(D_0\) a sufficiently large absolute constant. The prime number theorem in this fixed progression gives a set of size \(\gg D_0\log X/\log\log X\). Any one \(p\in[\sqrt X,X]\) can have at most \(\log(X+1)/\log(D_0\log X)\) of these \(l\)'s dividing \(p+1\). Taking \(D_0\) large leaves an absolute positive proportion of tests available at every exceptional \(p\). Sum \(\log p\) over the resulting pairs \((p,l)\). On the upper side each \(l\) contributes at most \(O(l\log(2l))\) by the fixed integer height estimate. On the lower side each exceptional \(p\) contributes at least a constant times the number of tests times \(\log X\). This bounds the number of exceptional primes in \([\sqrt X,X]\) by \(O(\log\log X)\). Iterate with \(X^{1/2},X^{1/4},\ldots\) to obtain (1). In conjunction with the full norm budget of R282, the simultaneous residual bound there now holds outside this smaller exceptional set. This argument transfers exact vanishing around its algebraic orbit. It does not transfer a large valuation from \(u=1\) to the other local angles.

In (5) the first surviving terms depend on coefficients at degrees increasing with the study prime, even though the input germs and their differential equation are fixed. There is currently no prime-uniform upper bound of three on the valuation of their sum.

## Exact source and review scope

The registered first-shell and frame inputs are [R70](R57-seventieth-supplement-the-marked-second-kind-differential-and-the-dual-weil-unit-at-the-study-prime.md), [R72](R57-seventy-second-supplement-one-exact-global-gaussian-matrix-for-the-original-finite-jet-lattice.md), and [R97](R57-ninety-seventh-supplement-a-single-norm-one-function-and-the-complete-unweighted-hecke-product-at-the-original-mark.md). The actual full tame elliptic-unit comparison is [R282](R57-two-hundred-eighty-second-supplement-faithful-tame-weight-one-and-sublinear-original-selmer-ranks.md), and the old weight-one section with its two exact local factors is [R284](R57-two-hundred-eighty-fourth-supplement-fixed-weight-one-eisenstein-jets-on-supersingular-neighbors.md), main a0db7fe358c9171e79024b231f856ac834871dcf.

Both root and the independent overall reviewer read the complete proof, including the first Newton segment, common tame phase, fixed precision error and the numerator count. Root independently reduced the two Gauss–Manin derivatives algebraically and read the original Deligne–Rapoport V.1.16–1.20 statements and local regularity argument. The comparison is also consistent with Gross–Hopkins, Equivariant vector bundles on the Lubin–Tate moduli space, §23 (23.10) and Proposition 23.11, https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf , and their Bulletin AMS 30 (1994), Theorem 1, https://people.math.rochester.edu/faculty/doug/otherpapers/grosshopkins.pdf ; root read these specific original statements. Their projective comparison alone is not substituted for the actual common scalar C_p paid in (3).

In R282 the analytic orbit average is needed to exclude exact zero; the Parseval/norm budget (12)–(13) itself holds whenever the orbit is nonzero. Thus (1) improves that exceptional set without asserting a sharper valuation for the original factor. Formula (5) retains the entire high-precision trace sum rather than identifying it with a nonzero coefficient at a different angle.

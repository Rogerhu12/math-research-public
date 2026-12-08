# A simple non-torsion zero on the equality fiber of the two original rank-two measures

Let \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and \(E:y^2=x^3+1\). Use the actual two degree-360 theta sections \(s_A=-27s_{225}(2z)/64\), \(s_B=h_{-200}(\delta z)\) with the same differential \(dz=dx/(2y)\). On \(E\) they satisfy
\[
 s_A=\mathcal U s_B,\qquad
 \mathcal U=\rho/\rho_0,\quad \rho_0=(2/\delta)^5,\qquad
 \rho=\frac{\prod_{\alpha\in I}\sigma(\alpha z)}
             {\prod_{\beta\in J}\sigma(\beta z)}
\]
where \(I=(4\delta,10,2\lambda,2\bar\lambda), J=(\delta,5\delta,3\lambda,3\bar\lambda)\) and \(\lambda=2+\delta\). Both norm sums are 204. The [original division-polynomial expressions](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) put \(\mathcal U\) in \(\mathbf Q(x^3)\) and give \(\mathcal U(O)=1\). We prove that the fiber at this specific value contains a simple non-torsion orbit reducing to \(O\) at 11. We also compute an absolute norm on all primitive prime-to-old division orbits and relate it to the actual difference of the two physical measures.

## The fixed fiber at the inert prime 11

Use \(w=x^{-3}\) at the image of \(O\) under \(E\to E/\mu_6\). The marked old kernel points of all eight multipliers are torsion of order supported at \(2,3,5,7\). In the good model over \(\mathbf Z_{11}\) they remain distinct over an unramified extension: reduction is injective on the finite prime-to-11 group containing all their differences. After cancellation, the horizontal zero and pole divisors of \(\mathcal U\) have disjoint reductions and neither contains \(O\). On the smooth model the vertical divisor is a multiple of its irreducible special fiber; specializing at \(O\) and using \(\mathcal U(O)=1\) shows that this multiple is zero. The reduction is nonconstant, as a point of exact annihilator \(10\) is still a zero and a point of exact annihilator \(3\lambda\) is still a pole. In particular the \(w\)-series of \(\mathcal U\) belongs to \(1+w\mathbf Z_{11}[[w]]\). Equivalently one can take the \(\mu_6\)-invariants on the good formal disk of \(O\): \(w\) is a parameter on the quotient, with leading term of degree six and unit coefficient.

Write \(\mathcal U=1+7150w+B w^2+O(w^3)\); the linear coefficient is computed in [the same-label comparison, (7)](2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md). We claim \(B\equiv1\bmod11\). Indeed, write \(\wp(z)=z^{-2}+a z^4+b z^{10}+\cdots\). The identity \((\wp')^2=4\wp^3+4\) gives \(a=-1/7\), and \(\wp''=6\wp^2\) gives \(b=a^2/13\). As \(-(\log\sigma)''=\wp\) the \(z^{12}\) coefficient of \(\log(\sigma(z)/z)\) is \(-1/(12\cdot11\cdot13\cdot49)\). Let \(S_{12}\) denote the sum of twelfth powers of the four numerator multipliers minus the corresponding denominator sum. With \(x_0=2^6,\ y_0=\delta^6=-27,\ c=5^6,\ l=\lambda^6+\bar\lambda^6=-286\) it equals
\[
 S_{12}=y_0^2(x_0^4-1)+(x_0^2-y_0^2)c^2
                 +(x_0^2-y_0^4)(l^2-2\cdot7^6).
\]
The residues modulo 121 of \(x_0^2,y_0^2,x_0^4,y_0^4,c^2,l^2-2\cdot7^6\) are \(103,3,82,9,14,47\). Thus the three summands have residues \(1,69,62\), and \(S_{12}\equiv11\bmod121\). Exponentiating \(\log\mathcal U\) only adds \(7150^2/2\) to the twelfth coefficient. Changing the variable from \(z^6\) to \(w=z^6(1-3az^6+\cdots)\) only adds an 11-integral multiple of 7150 to its second coefficient. Hence \(B\equiv-1/(12\cdot13\cdot49)\equiv1\bmod11\).

The integral equation \((\mathcal U(w)-1)/w=0\) has a simple root modulo 11 at \(w=0\). Hensel's lemma gives exactly one solution \(w_*\in11\mathbf Z_{11}\). It is nonzero since the constant term 7150 is nonzero in characteristic zero. Its next digit satisfies
\[
                     w_*/11\equiv-1\bmod11.                           \tag{1}
\]
Indeed \(7150/11=650\equiv1\bmod11\). Since \(\mathcal U\) is a fixed rational function, \(w_*\) is algebraic over \(\mathbf Q\). Its six preimages on \(E\) form a single \(\mu_6\)-orbit; they are simple points of the fiber \(\mathcal U=1\), because Hensel gives a simple root and the only branch values of the quotient are \(x^3=0,-1,\infty\). These six points all reduce to \(O\) at 11. In an integral parameter \(t\) there, \(w\) has order six with unit leading coefficient. Thus
\[
                            v_{11}(t)=1/6                              \tag{2}
\]
on the whole orbit.

Here is an independent torsion check including the full local orbit. The curve is supersingular at 11 (the cube map is bijective on \(\mathbf F_{11}\), giving trace zero). Its integral height-two formal group has \([11](t)=11t+\cdots +u t^{121}+\cdots\), \(u\) a unit, with all intervening coefficients divisible by 11. The first Newton polygon for nonzero 11-division parameters gives \(v(t)=1/120\). For a lift of a primitive point of order \(11^{a-1}\), \(a\ge2\), the constant term has valuation at most \(1/120\); the Newton segment to its 121st coefficient now divides that valuation by 121. Thus a point of exact order \(11^a\) has valuation \(1/(120\cdot121^{a-1})\). No such valuation is (2), and the kernel of reduction has no prime-to-11 torsion. All six points are non-torsion. Alternatively each primitive level is a single local Galois orbit even over the unramified field \(K_{11}\): the denominator of its valuation gives at least \(120\cdot121^{a-1}\) conjugates, which is already the total number of points of exact order \(11^a\). For \(a\ge2\) this exceeds the degree bound 204 for the fiber. The first-level orbit is also ruled out by the absolute norm below. This latter proof of non-torsion needs only a nonzero formal root, for which divisibility of 7150 and nonconstancy of the reduction already suffice by Weierstrass preparation.

## Absolute norm on every primitive prime-to-old orbit

Let \(\mathfrak a\ne(1)\) be an ideal prime to \(2\cdot3\cdot5\cdot7\), and let \(S_{\mathfrak a}\) be the set of points with exact \(\mathcal O_K\)-annihilator \(\mathfrak a\). Use the fixed complex embedding of the sigma formulas. The absolute value of \(\widehat\sigma(z)=\sigma(z)e^{-|z|^2/(2A)}\), \(A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\), is periodic. The two norm sums being equal, their Gaussian factors cancel exactly in \(|\rho(z)|\). Each of the eight multipliers acts bijectively on \(S_{\mathfrak a}\). No point of this set meets the old zero or pole divisor. Multiplying the four numerator and four denominator factors over the full set consequently gives
\[
 \prod_{T\in S_{\mathfrak a}}|\rho(T)|=1,\qquad
 \prod_{T\in S_{\mathfrak a}}|\mathcal U(T)|=|\rho_0|^{-\#S_{\mathfrak a}}.       \tag{3}
\]
In particular if one primitive 11-division value were 1, local transitivity and \(\mathcal U\in K(E)\) would force that value on all 120 points, contradicting \(|\rho_0|=(2/\sqrt3)^5>1\).

For a general permitted \(\mathfrak a\), CM reciprocity gives transitivity on the primitive points up to the scalar units \(\mu_6\). One way to see this here is to use the weight-one CM character of \(y^2=x^3+1\). It is unramified off 2 and 3, and at a principal ideal generated by an element congruent to 1 modulo its conductor the value is that generator. Given any unit residue \(b\) modulo \(\mathfrak a\), the Chinese remainder theorem gives a generator congruent to \(b\) there and to 1 at the conductor. Its ideal is coprime to both moduli, and Artin on the division module acts by \(b\), with the inverse under the reverse Artin convention. One may also use the Weber-function form of complex multiplication since \(\mathcal U\) is invariant under all six scalar units. Thus the conjugates of any \(\mathcal U(T)\) over \(K\) are the values on \(S_{\mathfrak a}\), with equal multiplicities in (3). For \(F=K(\mathcal U(T))\) we obtain the exact rational absolute norm
\[
 \big|N_{F/K}\mathcal U(T)\big|^2
          =\left(\frac34\right)^{5[F:K]}.                               \tag{4}
\]
This is an archimedean absolute norm; it does not assert that the relative norm has trivial phase. It proves that \(\mathcal U(T)\ne c\) for every \(c\in K\) with \(|c|\ne(\sqrt3/2)^5\), simultaneously over all these ideals. In particular the two physical masses in (1) of the same-label comparison differ at every primitive cell on its ordinary split ray. The genuine section \(s_A-s_B=s_B(\mathcal U-1)\) has order twelve at \(O\) and a simple zero on each member of the non-torsion orbit just constructed, since \(s_B\)'s divisor consists of torsion. Its primitive masses there are \(b^B_{k,c}(\mathcal U(Q_{k,c})-1)\), all nonzero in characteristic zero.

## Marks from the specified Mordell–Weil group

The original rational points give another way to specify fibers using only this same two-dimensional space of physical sections. For \(P=(x_P,y_P)\) on \(C:y^2=x^3+225\), its sextic isomorphism into \(E\) gives \(x_E^3=x_P^3/225\), independent of the chosen sixth root. Consequently \(c_P=\mathcal U(x_P^3/225)\) is rational for every rational non-torsion point of \(C\), and the fixed physical combination \(s_A-c_Ps_B\) vanishes on its image. Here \(\mathcal U(X)\) means the rational function in \(X=x_E^3\). Neither its zero nor its pole set contains such a point. The two certified independent points \((-6,3),(6,21)\) give \(X=-24/25,24/25\), respectively. More generally the infinitely many multiples of either point give infinitely many distinct rational \(c_P\), since the map is nonconstant and finite. A nonzero rational \(c_P\) cannot have absolute value \((\sqrt3/2)^5\), so (4) proves that **none** of the corresponding original prime-to-old primitive cells vanishes. These are characteristic-zero statements about the original section pencil, whose logarithmic moment is \(\mathcal M_A-c_P\mathcal M_B\) by linearity.

At the simple equality orbit \(D\log\mathcal U\) is nonzero. Translating this local reading to the origin changes the theta line: for any non-torsion \(P\), translation pulls \(\mathcal O_E(360[O])\) back to a line differing from it in \(\mathrm{Pic}^0(E)\) by the nonzero class \(-360P\). Any homomorphism from this translated line into the original one is zero, since their quotient is a nontrivial line of degree zero. Even the direct sum of the six individual translated lines has no such map. Their product returns after summing the six flat classes to zero, in degree 2160. Thus a derivative at one of these fixed points cannot be substituted by translation for the original physical Mellin derivative. The usual-group criterion still requires nonvanishing of \(\mathcal M_A\) or \(\mathcal M_B\) at infinitely many original places.


## The unweighted traces of the genuine conditional means at every depth

Fix an ordinary split study prime on the ray of the same-label comparison, write \(p=\pi V\), \(V=\bar\pi\), and set \(g=\mathcal U-1\). For \(k\ge0\) put
\[
   g_k=N_{[V^k]}g,\qquad
   g_k(P)=\prod_{[V^k]T=P}g(T).
\]
All functions are in \(K(E)\) and \({\rm div}(g_k)=[V^k]_*{\rm div}(g)\). The zero and pole divisors of \(g\) each have degree at most 204; its poles are old torsion. Those bounds carry over to every \(g_k\), regardless of the degree \(p^k\) of the isogeny. The non-torsion zero above makes the Néron–Tate heights of the zeros significant here. With the symmetric origin polarization let \(H\) be the maximum height among the zeros of \(g\). It is positive. The canonical height over \(\overline{\mathbf Q}\) satisfies \(\hat h([V^k]T)=p^k\hat h(T)\), since \([V]^*[O]\) is numerically \(p[O]\) and the corresponding symmetric heights differ only by the canonical torsion-line contribution zero. The image of a zero of height \(H\) gives a zero of \(g_k\) of height \(p^kH\). It cannot cancel a pole, all of which have height zero, nor occur in the support of any \({\rm div}(g_j)\), \(j<k\), whose heights are at most \(p^jH\). In characteristic zero its residue in \(d\log g_k\) is its positive integral multiplicity. The sequence \(d\log g_k\) is therefore linearly independent over \(\overline{\mathbf Q}\), even modulo the span of logarithmic differentials of torsion-supported functions. A finite relation can be tested at a zero of greatest height belonging to its last nonzero term.

On input \(s_C=s_A-s_B\) the primitive cell masses are nonzero by (3)–(4). The first conditional mean is defined as a characteristic-zero quotient, including when one does not impose any unit estimate on the mass. The notation \(B^i_{m,T}\) of the same-label comparison is valid for \(i=B,C\) since the local division value is nonzero. The derivative identity with common degree 360 gives \(B^C_{m,T}-B^B_{m,T}=-(p^m/360)D\log g(T)\). If \(P=Q_{h,c}\) is a true parent of exact order \(V^h\), its depth-\(k\) descendants are the entire fiber \([V^k]T=[\pi^k]P\), with the physical labels fixed as in (1) of that comparison. Differentiating the norm gives
\[
 \sum_{c'\equiv c\bmod p^h}
       \big(B^C_{h+k,Q_{h+k,c'}}-B^B_{h+k,Q_{h+k,c'}}\big)
   =-\frac{p^{h+k}V^k}{360}
                        D\log g_k([\pi^k]P).                            \tag{5}
\]
Here the sum is over residues modulo \(p^{h+k}\) above the specified residue. Each inverse isogeny branch scales the invariant differential by \(1/V^k\), which accounts for the factor on the right. Both sides of (5) are evaluated away from zeros and poles of the division values: all the actual descendants have the same prime-to-old primitive annihilator, and both underlying sections and \(g\) are nonzero there.

For every \(k\), the differential \(d\log g_k\) is nonzero and has at most 408 poles counted with multiplicities (all its poles are simple). It therefore has at most 408 zeros since \(E\) has genus one. The factor \([\pi^k]P\) still has exact order \(V^h\), and for this prime-to-old ideal all \((p-1)p^{h-1}\) primitive points are Galois conjugate by the CM character argument above. Alternatively, transitivity up to \(\mu_6\) suffices since \(g_k\) is itself rotation-invariant, so the zero set of \(d\log g_k\) is rotation-invariant. A zero at one such point would force a zero at every one of them. Hence (5) is nonzero for **every** primitive parent and **every** \(k\ge0\) whenever \((p-1)p^{h-1}>408\). For sufficiently large study primes \(h=1\) already works. This traces the differences of the actual conditional means without weights. In the original logarithmic moment the summands carry the physical cell masses and a logarithm. Equation (5) gives no identity replacing those weighted sums by this unweighted trace.

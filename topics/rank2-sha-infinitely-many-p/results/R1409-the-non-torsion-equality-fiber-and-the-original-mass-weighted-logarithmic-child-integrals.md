# R1409 — 两原质量的完整非挠等值纤维与真质量加权子球对数积分

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-complete-non-torsion-fiber-and-the-two-original-weighted-logarithmic-tests.md)。以下保留全部证明正文。

# 两原质量的完整非挠等值纤维与真质量加权子球对数积分

固定比U的degree162纤维由六重原点和156个简单非挠点构成，有限点单一G_Q及G_K轨；两个指定MW有理标值整纤维亦全非挠，模7/17给26次不可约证书。证明原无权每层trace独立及不消失，并在同一物理位付完整原b_B权、真实父子相位与log积分，所有深度除有界坏父外估值恰h+k。完整总矩保留两种原权和同阶项；新非挠极在乘回差行质量后一阶逐点消去，尚未排除全原Mellin相消。

以下完整保留三份互相独立复核的证明与计算回执。


## 完整证明 1

[完整原稿](../notes/2026-12-08-a-simple-non-torsion-zero-on-the-equality-fiber-of-the-two-original-rank-two-measures.md)。

# A simple non-torsion zero on the equality fiber of the two original rank-two measures

Let \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and \(E:y^2=x^3+1\). Use the actual two degree-360 theta sections \(s_A=-27s_{225}(2z)/64\), \(s_B=h_{-200}(\delta z)\) with the same differential \(dz=dx/(2y)\). On \(E\) they satisfy
\[
 s_A=\mathcal U s_B,\qquad
 \mathcal U=\rho/\rho_0,\quad \rho_0=(2/\delta)^5,\qquad
 \rho=\frac{\prod_{\alpha\in I}\sigma(\alpha z)}
             {\prod_{\beta\in J}\sigma(\beta z)}
\]
where \(I=(4\delta,10,2\lambda,2\bar\lambda), J=(\delta,5\delta,3\lambda,3\bar\lambda)\) and \(\lambda=2+\delta\). Both norm sums are 204. The [original division-polynomial expressions](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) put \(\mathcal U\) in \(\mathbf Q(x^3)\) and give \(\mathcal U(O)=1\). We prove that the fiber at this specific value contains a simple non-torsion orbit reducing to \(O\) at 11. We also compute an absolute norm on all primitive prime-to-old division orbits and relate it to the actual difference of the two physical measures.

## The fixed fiber at the inert prime 11

Use \(w=x^{-3}\) at the image of \(O\) under \(E\to E/\mu_6\). The marked old kernel points of all eight multipliers are torsion of order supported at \(2,3,5,7\). In the good model over \(\mathbf Z_{11}\) they remain distinct over an unramified extension: reduction is injective on the finite prime-to-11 group containing all their differences. After cancellation, the horizontal zero and pole divisors of \(\mathcal U\) have disjoint reductions and neither contains \(O\). On the smooth model the vertical divisor is a multiple of its irreducible special fiber; specializing at \(O\) and using \(\mathcal U(O)=1\) shows that this multiple is zero. The reduction is nonconstant, as a point of exact annihilator \(10\) is still a zero and a point of exact annihilator \(3\lambda\) is still a pole. In particular the \(w\)-series of \(\mathcal U\) belongs to \(1+w\mathbf Z_{11}[[w]]\). Equivalently one can take the \(\mu_6\)-invariants on the good formal disk of \(O\): \(w\) is a parameter on the quotient, with leading term of degree six and unit coefficient.

Write \(\mathcal U=1+7150w+B w^2+O(w^3)\); the linear coefficient is computed in [the same-label comparison, (7)](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md). We claim \(B\equiv1\bmod11\). Indeed, write \(\wp(z)=z^{-2}+a z^4+b z^{10}+\cdots\). The identity \((\wp')^2=4\wp^3+4\) gives \(a=-1/7\), and \(\wp''=6\wp^2\) gives \(b=a^2/13\). As \(-(\log\sigma)''=\wp\) the \(z^{12}\) coefficient of \(\log(\sigma(z)/z)\) is \(-1/(12\cdot11\cdot13\cdot49)\). Let \(S_{12}\) denote the sum of twelfth powers of the four numerator multipliers minus the corresponding denominator sum. With \(x_0=2^6,\ y_0=\delta^6=-27,\ c=5^6,\ l=\lambda^6+\bar\lambda^6=-286\) it equals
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


## 完整证明 2

[完整原稿](../notes/2026-12-08-actions-certificate-for-the-complete-equality-fiber-and-the-two-mordell-weil-marks.md)。

# The complete original equality fiber and the two rational Mordell–Weil marks

Use \(E:y^2=x^3+1\), \(X=x^3\), \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), and the common degree-360 sections \(s_A=-27s_{225}(2z)/64\), \(s_B=h_{-200}(\delta z)\). Their actual ratio \(\mathcal U=s_A/s_B\) belongs to \(\mathbf Q(X)\). This certificate determines its degree, its complete zero fiber after subtracting one, and its values at the two original independent rational points on \(E_{225}\). The nonzero primitive cell masses in these fibers give characteristic-zero readings. Their mass-weighted Mellin derivatives are the ones in the original Selmer criteria. [Two physical sections and their normalizations](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md), [non-torsion point and the fixed fiber at 11](../notes/2026-12-08-a-simple-non-torsion-zero-on-the-equality-fiber-of-the-two-original-rank-two-measures.md).

## Rational functions used in the certificate

Write \(Y=X+1,\ Z=X-8,\ C=X+4,\ J=X^2+20X-8\), and set
\[
L=X^3-96X^2+48X+64,\quad B_3=X^3+228X^2+48X+64,\quad
\Psi_5=32Y^2J-27XC^3,\quad W=7C^6+108X^2C^3+11664X^4 .
\]
Let \(P=XYZ^2 CL\Psi_5(7X^2-4X+16)\) and \(Q=XYZJC B_3\Psi_5 W\).
For a polynomial \(F\) put \(F^{\rm hom}(a,b)=b^{\deg F}F(a/b)\).
Before common-factor cancellation, the exact ratio is
\[
  \mathcal U(X)=
 \frac{-Y^3 P^{\rm hom}(XZ^3,64Y^3)}
      {X^2 Q^{\rm hom}(-C^3,27X^2)} .
\]
In fact \(x(2z)^3=XZ^3/(64Y^3)\) and \(x(\delta z)^3=-C^3/(27X^2)\). The sigma division factors are \(\sigma(2z)/\sigma(z)^4=-2y\) and \(\sigma(\delta z)/\sigma(z)^3=\delta x\). Raising them to the required powers 90 and 120, respectively, and retaining the physical coefficient \(-27/64\), gives precisely this expression. Both polynomials upstairs have degree 59 and their gcd has degree 32. Calling their coprime monic reductions \(N,D\), one obtains \(\deg N=\deg D=27\). The map \(E\to\mathbf P^1_X\) has degree six, so \(\mathcal U\) has degree 162 on \(E\).

There is an independent divisor calculation. Identify \(E[420]\) with \(\mathcal O_K/(420)\) and write its elements in the basis \(1,\omega\), \(\omega^2+\omega+1=0\). On this group enumerate the four positive kernels \(4\delta,10,2(2+\delta),2(2-\delta)\) and the four negative kernels \(\delta,5\delta,3(2+\delta),3(2-\delta)\). Their signed multiplicities, after cancellation, are as follows.

| Exact additive order | Multiplicity in \({\rm div}(\mathcal U)\) | Number of points |
|---:|---:|---:|
| 2 | 4 | 3 |
| 3 | −3 | 2 |
| 3 | −2 | 6 |
| 4 | 1 | 12 |
| 6 | 1 | 6 |
| 10 | 1 | 72 |
| 12 | 1 | 24 |
| 14 | 1 | 36 |
| 15 | −1 | 48 |
| 21 | −1 | 96 |

Each of its positive and negative parts has degree 162. The root and denominator lists, including multiplicities, are printed in full in the Actions transcript.

## The entire fiber \(\mathcal U=1\)

Putting \(w=1/X\), the reduced ratio has expansion
\[
 \mathcal U(1/w)=1+7150 w+14673825 w^2+O(w^3).
\]
The quadratic coefficient is 1 modulo 11. The two first terms give the nontrivial Hensel root \(w_*\in11\mathbf Z_{11}\), with \(v_{11}(w_*)=1\), as in the fixed-fiber proof. The finite equality polynomial \(N-D\) has degree 26 and is irreducible over \(\mathbf Q\). Exact factorization over \(\mathbf Q\) is recorded in the transcript below.

Consequently the finite values of \(X\) in this fiber form one Galois orbit, with no multiplicities. In fact the **156 points of \(E\)** above them form one Galois orbit over \(\mathbf Q\). Put \(X_*=w_*^{-1}\). The field \(\mathbf Q(X_*)\) embeds into \(\mathbf Q_{11}\). For each point above it, \(x^3=X_*\) and \(y^2=X_*+1\); both right-hand sides have valuation \(-1\). The local ramification index of \(\mathbf Q_{11}(x,y)/\mathbf Q_{11}\) is therefore divisible by both 3 and 2. Its degree is at most six by the two equations, hence exactly six. This proves \([\mathbf Q(x,y):\mathbf Q(X_*)]=6\) and \([\mathbf Q(x,y):\mathbf Q]=156\). None of the finite \(X\)'s is \(0,-1\) since an irreducible degree-26 polynomial has no rational roots. Thus the quotient by \(\mu_6\) is unramified at all those points. The sixth-order point \(O\) accounts for the rest of the degree 162.

At the chosen place above 11 all six points above \(X_*\) reduce to \(O\) and have formal-parameter valuation \(1/6\). The supersingular height-two Newton polygon gives \(1/(120\cdot121^{r-1})\) on points of exact order \(11^r\), and the kernel of reduction has no prime-to-11 torsion. Hence these six points are non-torsion. Galois conjugacy proves the same for all 156 points. In particular \(O\) is the **only torsion point** of the entire equality fiber. The statement concerns the ratio \(\mathcal U\); the difference section \(s_A-s_B=s_B(\mathcal U-1)\) can have additional old zeros where the two sections already vanish.

## The original two marks and torsion specialization

The independent points \((-6,3)\) and \((6,21)\) on \(E_{225}\) have invariant coordinates \(X=-24/25\) and \(24/25\) on \(E\). Their exact values are
\[
 \mathcal U(-24/25)= -\frac{318539213255649115789682524936341521753}
 {4802006259886097440985652676529108811372},
 \qquad
 \mathcal U(24/25)= -\frac{92634952806658585050375866145913849361983331}
 {230125530422548664996305278496364397918803544}.
\]
Both values are nonzero, distinct and different from one. They determine two additional pencils \(s_A-cs_B\) with zeros on the named Mordell–Weil orbits.

For any torsion point \(T\) with \(0\ne\mathcal U(T)\ne\infty\), its value can have a nonzero valuation over **at most one rational prime outside \(2,3,5,7\)**. Indeed at any place above such a rational prime \(\ell\) the fixed rational function has no vertical divisor, by \(\mathcal U(O)=1\) on the smooth good model. If its value has nonzero valuation then \(T\) specializes to the reduction of a zero or pole \(S\) of the original eight-kernel divisor. This \(S\) is supported at the old primes. The difference \(T-S\) is a nonzero torsion point in the kernel of reduction and thus has \(\ell\)-power order. This forces \(\ell\mid {\rm ord}(T)\) and forces every other prime of that order into the old set. A second different prime outside the old set is impossible. In each of the two displayed reduced fractions, both the numerator and the denominator still exceed one in absolute value after removing all old prime factors. They are coprime. Each rational value therefore violates the necessary condition, so **both marked rational fibers consist entirely of non-torsion points**. This argument does not need a transitivity assumption for those two fibers.

Finally only finitely many rational values \(c\) can occur as \(\mathcal U(T)\) at a torsion point \(T\). For a finite such \(c\), the point has degree at most 162 over \(\mathbf Q\), and the canonical height is zero. Northcott finiteness applies to this one fixed elliptic curve. Thus all but finitely many of the distinct rational fibers obtained from the multiples of the original Mordell–Weil points also have no torsion points.

## Computation

The named script constructs the two physical functions in \(\mathbf Q[X]\), counts the independent eight-kernel divisor on all of \(E[420]\), factors the finite equality polynomial exactly, and evaluates both points as rational numbers. The original run used Python 3.12 and SymPy 1.13.3, script commit `93eb35cd6c069390536593e10d74c22dc70c86fa`, SHA-256 `c7519912d253d24dd2738dd868585ea05908ac7428739d49ff0ca79566c52da1`. Workflow commit `ed90cbb781ff76af728fb1f20379ba995ff2e511`, run `48065239214`, job `147473455419`, completed successfully. [Script](../scripts/check_original_equality_fiber.py), [original certificate log](https://github.com/Rogerhu12/math-research-public/actions/runs/48065239214/job/147473455419).

The finite-field witness for irreducibility uses only 7 and 17. The leading coefficient of the primitive integral equality polynomial is a unit at both primes. Both reductions are square-free. The degrees of the irreducible factors modulo 7 are \(4,4,7,11\), so a rational factor of degree at most 13 could only have degree \(4,7,8,11\). Modulo 17 the two degrees are \(9,17\), which allow only 9 in that range. Gauss's lemma therefore rules out every proper rational factor. The ramification calculation also shows that \(\mathbf Q(x,y)\cap K=\mathbf Q\): its completion above the chosen embedding is totally ramified of degree six, whereas \(K_{11}\) is unramified quadratic. Thus the 156 finite zeros also form one orbit over \(K\).

The absolute values remaining after all factors of 2, 3, 5 and 7 have been removed from the reduced numerator and denominator are as follows.

| Original rational mark | Remaining numerator | Remaining denominator |
|---|---:|---:|
| \((-6,3)\) | 45505601893664159398526074990905931679 | 400167188323841453415471056377425734281 |
| \((6,21)\) | 5511688749131825135382630222283206364133 | 9588563767606194374846053270681849913283481 |

The additional check used script commit `e5f15cfd25c7187707c47d19f99bd56c3f7038b7`, blob `ca4eeb000de4c580d56b70127bb30e1547e45449`, SHA-256 `32ac1525153f1acc4094b2ad26943b5d4be13803fc95553b1523383ed824170b`. Actions run `48067500498`, job `147481248762`, completed successfully and reproduced both original rational values. [Finite-field and prime-to-old certificate log](https://github.com/Rogerhu12/math-research-public/actions/runs/48067500498/job/147481248762).


## 完整证明 3

[完整原稿](../notes/2026-12-08-the-mass-weighted-logarithmic-integrals-of-both-original-curves-on-complete-systems-of-primitive-children.md)。

# The mass-weighted logarithmic integrals of both original curves on complete systems of primitive children

On \(E:y^2=x^3+1\) take the two physical sections
\[
 s_A=-27s_{225}(2z)/64,\qquad s_B=h_{-200}(\delta z),\qquad
 d=360,\quad s_A=\mathcal U s_B .
\]
Use the [complete division formulas](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) and the [common ordinary Fourier normalization](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md). This calculation uses the original two rows \(A,B\) and their two integrals of \(\log_p x\). The parent has positive division level throughout.

Take a sufficiently large split prime \(p=\pi V\) of that ordinary split ray, with \(\pi\) nonunit in the physical completion. We further impose \(\pi,V\equiv1\) modulo twice the fixed old torsion exponent and modulo \(2d\), by a fixed ray condition of positive density. Enlarge the unramified coefficient field to contain the fixed algebraic data. Denote by \(b^i_{h,c}\) the actual mass of \(c+p^h\mathbf Z_p\) in \(\mu_i\), \(h\ge1,\ p\nmid c\). Both masses are units in the physical completion, since their complete divisors are supported at prime-to-\(p\) torsion, disjoint in reduction from the primitive étale mark and the common half-period rigidification is a unit there. Put
\[
 t^i_{h,c}=(b^i_{h,c})^{-1}\int_{c+p^h\mathbf Z_p} x\,d\mu_i,\qquad
 L_i(h,c)=(b^i_{h,c})^{-1}\int_{c+p^h\mathbf Z_p}\log_p x\,d\mu_i .
\]
Thus \(t^i_{h,c}\equiv c\bmod p^h\). If \(P=Q_{h,c}\) is the ordinary opposite-division label, the original derivative identity is
\[
 t^i_{h,c}=\eta_h B^i_{h,P},\qquad
 B^A_{h,P}-B^B_{h,P}=-\frac{p^h}{d}f(P),\qquad f=D\log\mathcal U,
                                                               \tag{1}
\]
where \(D=d/dz\) and \(\eta_h\) is independent of \(i,c\) and a unit. For clarity the full cell germ is \(V^{-h}(T_P^d s_i)((\pi/V)^hz(T))\); its logarithmic derivative at \(T=0\) is \(\Omega_* d(\pi/V)^h A_i(P)\), for \(A_i=d^{-1}D\log s_i-\bar P/A_\Lambda\). Since \(B^i=-p^h A_i\), the common factor is exactly \(\eta_h=-d\Omega_*V^{-2h}\), a unit by the chosen ordinary formal-group frame. The \(p\)-adic logarithm uses its branch zero on roots of unity.

## The true mass in a child is an algebraic isogeny ratio

Fix \(k\ge0\), \(a=\pi^k,\ \bar a=V^k,\ N=p^k\), and define the rational functions
\[
 q_a(L)=\frac{s_B(aL)}{s_B(\bar a L)},\qquad
 K_k=\operatorname{Tr}_{[\bar a]}\!\left(q_a\,[a]^* f\right).       \tag{2}
\]
The first ratio uses matching reduced theta coordinates. Both pullbacks have the same degree and multiplier, so their ratio is elliptic. Its divisor is \(([a]^*-[\bar a]^*){\rm div}(s_B)\), defined over \(K\). At \(O\) its value is the ratio of the leading terms, \((a/\bar a)^6\). Thus it is rational over \(K\), including the scalar. The trace in (2) is the additive trace of rational functions of the indicated finite isogeny.

For each \(L\) with \([\bar a]L=P\), \(Q'=[a]L\) gives a distinct true descendant. All \(N\) points are obtained, with \([\bar a]Q'=[a]P\). The exact individual weight is
\[
           \frac{b^B_{h+k,c'}}{b^B_{h,c}}=V^{-k}q_a(L).              \tag{3}
\]
Here is a check of the phase at a nonzero parent. Write \(b=\pi^h,\ \bar b=V^h\). Take a lift \(\widetilde P=bB/\bar b,\ B\in\Lambda\), one of the allowed lifts in the coprime-power rigidification of the same-label comparison. Use \(\widetilde L=(\widetilde P+b\lambda)/\bar a\), with \(\lambda\) running over \(\Lambda/\bar a\Lambda\); \(b\) is invertible modulo \(\bar a\). Then \(a\widetilde L=ab(B+\bar b\lambda)/(\bar a\bar b)\) is an allowed lift of the actual child. In the two reduced values at \(a\widetilde L,\bar a\widetilde L\) the Gaussian norms cancel since \(N(a)=N(\bar a)\). Replacing \(\bar a\widetilde L=\widetilde P+b\lambda\) by \(\widetilde P\) changes its phase by
\[
       \exp\{d(b\bar\lambda B-\bar b\lambda\bar B)/(2A_\Lambda)\}=1.
\]
Indeed the alternating form on two periods is integral in the normalization \(1/(2\pi i A_\Lambda)\) and \(d\) is even; the semicharacter is trivial. The Fourier identity for the two reduced values, with factors \(V^{h+k}\) and \(V^h\), now gives (3). The calculation uses complex representatives only to fix a root of unity. All values in (3) are the algebraic values in their original physical embedding. It follows that
\[
 \sum_{c'\equiv c\bmod p^h}\frac{b^B_{h+k,c'}}{b^B_{h,c}}f(Q_{h+k,c'})
                    = V^{-k}K_k(P).                                 \tag{4}
\]
The residues on the left are taken modulo \(p^{h+k}\). The weights in (4) are the full original masses, including their old factors.

## Nonvanishing of this trace after physical reduction

The polar degree of \(K_k\) over \(K\) is at most \((360+408)p^k\): \(q_a\) has polar degree at most \(360p^k\), while \(f\) has at most 408 simple poles from the balanced division function. Under a finite map the polar divisor of the additive trace is bounded by pushforward of the pole divisor. Locally this last assertion follows by multiplying with a power of a uniformizer of the target which clears all source poles, or from the valuation bound on the conjugate terms. No bound on the order of a theta derivative is used in this degree estimate.

In fact \(K_k\) is integral at the generic point of the good special fiber and its reduction is nonzero, for every \(k\). To see the normalization of \(q_a\), fix a point \(T_*\) of exact annihilator 10. The complete divisors show that \(\mathcal U\) has a simple zero there and \(s_B(T_*)\ne0\). On the chosen ray \([a]T_*=[\bar a]T_*=T_*\). The scalar \(q_a(T_*)\) is a unit: its numerator and denominator can be compared using the reduced metric on the two equal-norm arguments; their lifts differ from the same torsion lift by periods, with phases roots of unity of fixed old order. This also follows by taking large powers in the algebraic rigidification. Neither horizontal divisor of \(q_a\) meets this section in reduction because \(s_B\) is nonzero there in the fixed good model. Thus the vertical multiplicity of \(q_a\) is zero. Likewise \(f\) is integral generically with a simple pole of nonzero residue in \(f\,dz\) at \(T_*\); at good primes this follows from the disjoint old points in the divisor and the multiplicity one.

On this ordinary special fiber \([a]\) is radicial of degree \(p^k\), and \([\bar a]\) is étale of degree \(p^k\). The latter isogeny gives a separable trace on the special fiber, even though its degree is a multiple of \(p\) when \(k>0\). The trace commutes with reduction where the displayed input is regular, by finite locally free base change. At the special point \(T_*\) in the target, the source point \(L=T_*\) is the unique branch where \([a]L\) belongs to \({\rm div}\mathcal U\). Indeed all other branches add a nonzero point of the étale \(V^k\)-kernel and \([a]\) permutes that kernel. Their images under \([a]\) have a nonzero \(p\)-primary component, disjoint from all the old supports. Also \(q_a\) is regular on every such branch because \([\bar a]L=T_*\), and is a unit on the distinguished branch. Thus \(\bar q_a[a]^*\bar f\) has a pole of order \(p^k\) on precisely that branch. The étale trace preserves it. In particular \(\bar K_k\ne0\); both at \(k=0\) and at every higher depth the trace has vertical valuation zero. Its polar degree in the special fiber is at most \(768p^k\), by the same argument with the specialized divisors or intersection with a generic horizontal divisor. On primitive parents \(P\), the trace has no pole in reduction since every \([a]L\) in (4) is primitive étale and all fixed poles are old. Consequently at most \(768p^k\) of the primitive level-\(h\) parents can have \(K_k(P)\) a nonunit. For fixed \(p,k\) all sufficiently deep primitive parents give units: the finite zero set of \(\bar K_k\) on the elliptic special fiber contains points of only finitely many possible exact \(V\)-power orders.

## The actual logarithmic test on every child of a parent

For \(m\ge1\) on a primitive cell, Taylor's formula for \(\log_p x\) at \(t^i_{m,c'}\) has identically zero integrated linear term. Bounded integrality and \(b^i_{m,c'}\) a unit therefore give
\[
             L_i(m,c')=\log_p t^i_{m,c'}+O(p^{2m}).                 \tag{5}
\]
The error is uniform in the primitive labels: \(x-t^i_{m,c'}\in p^m\mathcal O\), and \(jm-v_p(j)\ge2m\) for \(j\ge2\), \(p\ge5\). The function \(f\) is integral at every opposite primitive point because its poles are old. Equations (1) and (5) then imply, with \(m=h+k\) and \(c'\equiv c\bmod p^h\),
\[
           L_A(m,c')-L_B(m,c')
            =-\frac{p^m\eta_m}{dc} f(Q_{m,c'})+O(p^{m+h}).           \tag{6}
\]
Indeed \(t^A-t^B=-(p^m\eta_m/d)f(Q_{m,c'})\), and \(1/t^B\equiv1/c\bmod p^h\). The quadratic logarithmic Taylor remainder is \(O(p^{2m})\), including when \(k=0\). Any unit representative of the parent residue \(c\bmod p^h\) can be used in (6).

Weighting (6) by the original integral ratios (3) and taking the complete sum gives
\[
 \sum_{c'\equiv c\bmod p^h}\frac{b^B_{m,c'}}{b^B_{h,c}}
                   \big(L_A(m,c')-L_B(m,c')\big)
       =-\frac{p^m\eta_m}{dcV^k}K_k(Q_{h,c})+O(p^{m+h}).            \tag{7}
\]
Whenever \(\bar K_k(Q_{h,c})\ne0\) the left hand side of (7) has valuation **exactly \(h+k\)**. For every \(k\), this holds on all but at most \(768p^k\) of the \((p-1)p^{h-1}\) primitive parents. No loss in the error comes from summing over the \(p^k\) children. These are original cell integrals of the logarithm itself, weighted by the true conditional masses. In particular the Euler factors and the common zero-mass center have not been replaced by a constant reference central value.

One can also keep the difference between the two systems of weights. Write \(w_i(c')=b^i_{m,c'}/b^i_{h,c}\). The exact tower identity and \(b^A_{m,c'}/b^B_{m,c'}=\mathcal U(Q_{m,c'})\) give
\[
 \begin{split}
 L_A(h,c)-L_B(h,c)
 &=\sum_{c'}w_B(c')\big(L_A(m,c')-L_B(m,c')\big)\\
 &\quad+\sum_{c'}w_B(c')
   \left(\frac{\mathcal U(Q_{m,c'})}{\mathcal U(Q_{h,c})}-1\right)
                    L_A(m,c').                                      \tag{8}
 \end{split}
\]
Every sum is over the same actual children. For \(k\ge1\), the first term has valuation at least \(h+k\), whereas the left side has valuation exactly \(h\) whenever \(\bar f(Q_{h,c})\ne0\), by (6) applied to the parent itself. On each such parent the second term in (8) has valuation exactly \(h\). The two complete logarithmic tests on \(\mathbf Z_p^\times\) sum the parent integrals with *their respective original masses*. Both total masses are zero, so there is no normalized parent at level zero to which (7) or (8) could simply be applied. The formulas do not bound the cancellation in those two final sums, which is still needed for the usual-group criterion at infinitely many primes.


More explicitly, for any fixed \(h\ge1\) and any scalar \(C\) one has the characteristic-zero equality
\[
 \mathcal M_A-C\mathcal M_B
   =\sum_{c\ {\rm primitive}} b^B_{h,c}
      \left[(\mathcal U(P)-C)L_B(h,c)
                   +\mathcal U(P)\{L_A(h,c)-L_B(h,c)\}\right].       \tag{9}
\]
The braces in (9) are exactly the two terms of (8); the first summand in brackets retains the complete varying weight even when \(C=1\). Both \(\sum_c b^B_{h,c}\) and \(\sum_c b^B_{h,c}\mathcal U(P)\) vanish, by the zero centers and the original nonunit Euler factor. Thus any constant added to the logarithmic test cancels from (9) exactly. For \(h=1\) each \(L_B(1,c)\) lies in \(p\mathcal O\) because its unit residue may be lifted by its Teichmüller representative; the braces also lie in \(p\mathcal O\) by (6). The two bracketed terms can therefore contribute at the same first physical digit. Their finite sum in (9) is required even when (7) has its exact nonzero valuation on many parents.


There is a second exact cancellation in a proposed specialization to \(O\). On each complete primitive level both \(b^B_{m,c}\) and the old section \(s_B\) are invariant under simultaneous \(\mu_6\)-rotation of the mark and its physical label. On the other hand \(f(\epsilon P)=\epsilon^{-1}f(P)\), since \(\mathcal U\) is rotation-invariant and \(D\) uses its Néron coordinate. The unprojected sum \(\sum_c b^B_{m,c} f(Q_{m,c})\) over units is consequently exactly zero by orbit summation. The true term in (6) includes \(1/c\); on labels rotation acts by the opposite local embedding of \(\epsilon\), so its inverse supplies the compensating character in the physical residue formula. The zero of the unprojected sum is fully compatible with (7)–(9).

One can normalize a level-zero comparison by adding the same measure of nonzero mass to both rows. Concretely take the fixed same-degree rotation-invariant section \((-y\sigma^3)^{120}\), of value one at \(O\); the original Euler identity gives its nonzero mass \(M_R=1-V^{-1}\) on the units. One can instead use a physical rank-zero reference on the same chart with nonzero center, multiplying its mass by that fixed center. The two augmented measures have equal mass \(M_R\). Their conditional means of \(x\) on the units are zero by \(-1\) symmetry, so the expansion (5) at that mean does not apply. For the principal-unit variable \(y=x^{p-1}\) there is a legitimate expansion near one on each unit. The difference of its normalized first moments on the two augmented measures is exactly
\[
 \frac{\big(1-V^{-1}(\pi/V)^{p-1}\big)\Omega_*^{p-1}}{M_R}
       \left(s_A^{(p-1)}(0)-s_B^{(p-1)}(0)\right).
\]
Thus normalization with nonzero common reference recovers the original unknown high physical jet difference. The nonzero child estimates do not evaluate that difference.


## Multiplication by the actual difference mass cancels the new first-moment poles

For any fixed scalar \(c\), put \(s_C=s_A-cs_B\) and \(g=\mathcal U-c\). At a primitive cell of depth \(m\) with nonzero difference mass, the exact same-line identities give
\[
 b^C_{m,a}=b^B_{m,a}g(Q_{m,a}),\qquad
 t^C_{m,a}-t^B_{m,a}=-\frac{p^m\eta_m}{d}D\log g(Q_{m,a}).
\]
Multiplying these two characteristic-zero identities yields
\[
 b^C_{m,a}\big(t^C_{m,a}-t^B_{m,a}\big)
 =-\frac{p^m\eta_m}{d}\,b^B_{m,a}D\mathcal U(Q_{m,a}).
\]
The right side is independent of \(c\). In particular every new non-torsion zero of \(\mathcal U-c\) contributes no pole to this actual mass-weighted first conditional-moment difference: the zero of the mass cancels the logarithmic pole point by point. This is an identity of the original meromorphic expressions and extends across these zeros after the multiplication, without assuming that the quotient defining the conditional mean extends there. It does not evaluate the complete logarithmic moment. Together with the two-weight identity (9), it specifies the cancellation that any argument using these non-torsion fibers must still overcome.

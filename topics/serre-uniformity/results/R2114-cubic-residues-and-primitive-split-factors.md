# R2114应用补充：原极点立方剩余、固定共幂域与全部指定阶活动素

本页接续[R2114母稿](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md)与[每个实际本原层](R2114-primitive-active-primes-at-every-attained-layer.md)。以下所有活动素都按**同一原 \(S=u^2-v^2\) 的顶层估值**计数。一般共幂含大素因子时必须保留式(2)的顶层修正。固定 \(d\) 的虚 \(S\)-单位域消除类数假设，不把该域的完全分裂自动强加给任意原曲线。

Let \(p>37\) be an original exceptional prime of
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad S=u^2-v^2,\qquad D=u^2+v^2 ,
\]
in the negative-square-pole family. The coprime distinct positive endpoints are prime to 6. Put \(P=p^h\), \(h\ge1\). We use \(u=a^{dP}, v=b^{dP}\) only when these are actual integer powers, where \(a,b>0\) are coprime and \(d\ge1\). Each pole prime \(r\mid ab\) satisfies \(r\equiv\chi_{-3}(r)\bmod p\), and \(p\equiv2\bmod3\). In particular \(a/b\equiv e=\chi_{-3}(ab)\bmod p\). These are residual conditions. The exponent in the endpoints does not assert a lift of the representation.

A prime \(q\nmid6p\) is active when \(3\nmid v_q(S)\) and \(v_q(S)>0\). The conclusions below concern prime factors of a specified exact order, with no condition on a class group or on the number or the 3-adic classes of the pole primes.

## The two factors at a pole

First take \(d=1\). Fix \(1\le t\le h\), \(m=p^{t-1}\), and \(\sigma=\pm1\). The positive integer
\[
 Z_{\sigma,t}=\frac{\Phi_p(a^m,\sigma b^m)}{p^{[\,\sigma=e\,]}}
\]
has only prime divisors of exact order \(p^t\) for \(a/b\) if \(\sigma=1\), or \(2p^t\) if \(\sigma=-1\). Its valuations are those in \(S\). At any original pole \(r\equiv1\bmod3\), use additive notation in \(\mathbf F_r^\times/(\mathbf F_r^\times)^3\). Put \(c_r=a\) if \(r\mid b\), and \(c_r=b\) if \(r\mid a\). Then
\[
      [Z_{\sigma,t}]_r=(-1)^{t-1}[c_r]_r-[\,\sigma=e\,][p]_r.       \tag{1}
\]
Indeed both unnormalized homogeneous polynomials reduce to \(c_r^{m(p-1)}\), and \(m(p-1)\equiv(-1)^{t-1}\bmod3\).

If \(p\) is a noncube at one such pole, at least one of the two orders occurs at an active prime at every \(t\). If \(p\) is a cube and \(c_r\) is a noncube at one such pole, **both** orders occur at every \(t\). More generally use (1) in the product of all the indicated residue groups. Independence of the vectors \(([c_r]_r)_r\) and \(([p]_r)_r\) forces both orders throughout. The same formula holds for a prime \(r\equiv1\bmod3\) dividing \(a^2+b^2\), with \(c_r=b\): here \(a^m/b^m\) has order four, and at a fourth root \(z\) both sums are either 1 or \(\pm z^{-1}\), according to \(p\bmod4\). Every fourth root of unity is a cube in this residue field. This last test is at a contact, separate from the pole tests above.

## The actual valuation at the top of an arbitrary tower

Let \(n=j p^t\mid2dP\), with \(1\le t\le h\) and \((j,p)=1\). Write \(\Phi_n\) for the homogeneous cyclotomic polynomial, and form
\[
 B_n=\frac{\Phi_n(a,b)}{\displaystyle\prod_{r\mid n}r^{v_r(\Phi_n(a,b))}}
       \prod_{\substack{r\mid 2dP,\;r\nmid nab\\
               \operatorname{ord}_r(a/b)=n}}r^{v_r(2dP)}.           \tag{2}
\]
This integer is exactly the product of \(q^{v_q(S)}\) over primes of exact order \(n\) for \(a/b\). To see this, outside \(n ab\) the roots of \(\Phi_n\) modulo a prime are exactly the elements of order \(n\), and such primes have \(q\equiv1\bmod n\), hence \(q>p\). For each, \(v_q(\Phi_n(a,b))=v_q(a^n-b^n)\). Passing to \(2dP\) adds exactly \(v_q(2dP)\) by lifting the exponent. A prime dividing \(n\) cannot have order \(n\). This proves (2), including the correction when a prime above \(p\) in size divides the top exponent. At a pole the rational factor \(B_n/\Phi_n(a,b)\) is a unit, so that
\[
 [B_n]_r=\varphi(n)[c_r]_r+[B_n/\Phi_n(a,b)]_r.                  \tag{3}
\]
A nonzero value in this formula forces a genuine active prime of that order for the original \(S\).

When every prime divisor of \(d\) is at most \(p\), the second product of (2) is empty. For \(j>2\) the first product is also empty. Indeed for a prime \(s\mid n\), writing \(n=s^\alpha n_0\) with \((s,n_0)=1\) shows by reduction of cyclotomic polynomials that \(s\mid\Phi_n(a,b)\) requires \(\operatorname{ord}_s(a/b)=n_0\). For \(s\ne p\) this order would be divisible by \(p>s-1\). For \(s=p\) the observed order modulo \(p\) is 1 or 2. For \(j=1,2\) the lone possible factor is exactly \(p\) on the matching sign, by the usual lifting calculation.

Under the stated condition that every prime divisor of \(d\) is at most \(p\), a single pole with \([c_r]_r\ne0\) gives a distinct active prime of every order
\[
  j p^t,\qquad j\mid2d,\quad j>2,\quad (j,p)=1,\quad
       3\nmid\varphi(j),\qquad 1\le t\le h .                      \tag{4}
\]
This uses \(3\nmid\varphi(p^t)\). It includes every allowed \(j\) having one factor of 3 and otherwise arbitrary powers of primes \(2\bmod3\). Every order with \(3\mid j\) occurs at a prime **split in** \(M=\mathbf Q(\sqrt{-3})\). For example, if \(d=3\), there is a split active prime of exact order \(3p^t\) and another of exact order \(6p^t\) at each \(t\). If also \([p]_r=0\), (1) supplies the orders \(p^t,2p^t\) for these same roots, so all four types occur at each level. For \(d=2^k3\), the witnesses with \(3\mid j\) alone give \((k+2)h\) different split active primes. For general top exponents one can use (3) directly. A prime attaining the right order before passage to the top is only counted if its top valuation is nonzero modulo three.

## Comparison with the original CM phases

For a split pole \(r\), choose an Eisenstein prime \(\pi\mid r\) primary in the convention \(\pi\equiv2\bmod3\), and use the same CM embedding for \(A_1:y^2=x^3+1\). Let \(\pi_1\) denote its Frobenius generator for this prime. Since all of \(A_1[2]\) is rational over \(M\), one has \(\pi_1\equiv1\bmod2\). Write \(\pi/\pi_1=\pm\omega^i\), \(\omega=\zeta_3\). Cubic reciprocity gives the exact identity
\[
 \left(\frac p\pi\right)_3=
 \left(\frac{\pi_1}p\right)_3
 \left(\frac2\pi\right)_3^{(p^2-1)/3}.                           \tag{5}
\]
Indeed \(2,p\) are both primary Eisenstein primes, and \((2/\pi)_3=(\pi/2)_3=\omega^i\), since \(\mathbf F_4^\times=\mu_3\). Now apply reciprocity to \((p/\pi)_3=(\pi/p)_3\) in \(\mathbf F_{p^2}\); \(-1\) is a cube. Reversing the embedding conjugates both sides. The symbol at an inert rational prime uses the full residue field \(\mathbf F_{p^2}\) and exponent \((p^2-1)/3\). At the inert prime 2 the same definition gives \((\omega/2)_3=\omega\) in \(\mathbf F_4\). The primary convention, the norm-based definition on p. 395, formula (1.1) and its split–inert proof in §2(a) are in [Friesen, Spearman and Williams, *Another proof of Eisenstein's law of cubic reciprocity and its supplement*](https://people.math.carleton.ca/~williams/papers/pdf/141.pdf).

In particular when the old CM condition gives \(\pi_1\bmod p\in\mu_6\) and \(9\mid p+1\), one necessarily has \([p]_r=0\). In the range \(3\parallel p+1\) and \(\pi_1\equiv1\bmod p\), \(p\) is a cube at \(r\) exactly when 2 is. Thus imposing both exact reference Frobenius and the cubic splitting of 2 can already decide the first phase in (1). Even when that phase vanishes the complementary root in (1) and (4) can have nonzero cubic class.

Here are two compatibility statements for the pole conditions. For \(3\parallel p+1\) take
\[
 B=\mathbf Q(\mu_{12P},A_1[P],A_i[P],432^{1/P}),\qquad
                    A_i:y^2=x^3-x .
\]
Its inertia at 3 has order prime to 3. Indeed \(A_i\) has good reduction there; \(A_1\) has good reduction after adjoining \(\varpi^4=3\), as \(x+1=\varpi^2 X,\ y=\varpi^3Y\) gives \(Y^2=X^3-\varpi^2X^2+X\). The roots of unity contribute ramification index at most two at 3 and the remaining radical has \(p\)-power relative degree. In contrast \(M(\sqrt[3]p)\) has inertia divisible by 3 at 3: \((Z-1)^3-p\) is Eisenstein since \(3\parallel p+1\). Thus its intersection with \(B\) is just \(M\). This remains true after adjoining any fixed abelian extension of \(\mathbf Q\) to \(B\): its compositum embeds in the product of the two Galois groups, and any 3-Sylow of inertia at 3 projects trivially on \(B\), so is central there. It cannot surject onto the noncentral wild inertia \(C_3\) of the \(S_3\) quotient. Chebotarev therefore gives relative density \(2/3\) of noncubes \(p\bmod r\) among the rational primes splitting completely in this specified compositum. This assertion does not impose splitting of \(\sqrt[3]2\).

For **every** \(p\equiv2\bmod3\) one can impose the stronger reference tests and still realize a noncube complementary endpoint. Let \(B_0/\mathbf Q\) be any fixed finite Galois extension containing \(B\), \(M(\sqrt[3]p,\sqrt[3]2)\), and, if desired, the cyclotomic conditions \(a,b\equiv1\bmod 9\cdot7\cdot13\cdot37\). Choose a fresh rational prime \(a_0\) completely split in \(B_0\). The group of \(M(\sqrt[3]{a_0})/\mathbf Q\) is \(S_3\), and its inertia at \(a_0\) contains \(C_3\). Since \(B_0\) is unramified at \(a_0\), the intersection over \(M\) is trivial. We may take a second pole \(r\) completely split in \(B_0\) and with \(a_0\) a noncube modulo \(r\), again with relative density \(2/3\). The roots \(a=a_0,\ b=r\) have \([p]_r=0,\ [c_r]_r\ne0\). For prime supports of any prescribed larger sizes, multiply \(a\) and \(b\) by disjoint products of further primes split in \(B_0(\mu_r)\). This preserves both readings at \(r\). All these poles have the identity on both reference division groups, have 432 a \(P\)-th power, and can give identically trivial old \(7,13,37\) residue tests and 3-adic cube tests. These constructions exhibit simultaneous local and factorization conditions on integral inputs and do not assert the existence of an exceptional curve with the chosen data. For a given exceptional input, (4) excludes it whenever the actual split active support lacks any required order, independently of how large that support is.


## One field depending only on the common exponent

There is a finite residue test, independent of \(p,h,a,b\), which removes the restriction \(3\nmid\varphi(j)\) from (4) and allows large primes in \(d\). For each \(j\mid2d,\ j>2\), let \(K_j\) be the maximal subextension of \(\mathbf Q(\zeta_j)/\mathbf Q\) of 3-power degree. It is totally real. Let
\[
 V_j=\{\gamma\in K_j^\times/K_j^{\times3}:
       v_{\mathfrak q}(\gamma)=0\bmod3\ \text{for }\mathfrak q\nmid2d\}.
\]
This group is finite: taking the cube root of the ideal outside \(2d\) maps it to the 3-torsion of the class group of the ring of \(2d\)-integers, with kernel the corresponding unit group modulo cubes. Let \(B_d\) be the compositum of the Galois closures of \(K_j(\mu_3,\sqrt[3]{V_j})\) for these \(j\), together with \(M\).

Suppose a pole \(r\nmid6d\) splits completely in \(B_d\) and its complementary root \(c_r\) is a noncube modulo \(r\). Then there is a distinct active prime of **every** order
\[
                 jp^t,\qquad j\mid2d,\ j>2,\ (j,p)=1,\quad 1\le t\le h .
                                                                    \tag{6}
\]
If also \([p]_r=0\), the orders with \(j=1,2\) are included. For \(d=1\) this is (1). For \(d>1\), the field for \(j=2d\) in the definition of \(B_d\) contains cube roots of all rational primes dividing \(2d\), since their classes lie in \(V_{2d}\). Thus the additional numerator of (2) supported at \(2d\) does not change the residue of the two normalized factors at \(r\).

To prove (6), take \(n=jp^t\). The degree \(D_n=[\mathbf Q(\zeta_n):K_j]\) is prime to 3: \((j,p)=1\) and \(\varphi(p^t)\) is prime to 3. The minimal polynomial over \(K_j\) of \(\zeta_n\) is monic integral of this degree. Let \(A(a,b)\) be its homogeneous value. Its constant coefficient is 1 since complex conjugation pairs the roots with their inverses; \(n>2\). The rational norm from \(K_j\) equals \(\Phi_n(a,b)\). At \(p\) the latter is a unit: reduction requires order \(j>2\) while the actual order of \(a/b\) is at most two. Outside \(2dp\), any rational prime \(q\) dividing this norm is completely split in \(\mathbf Q(\zeta_n)\), since its order for \(a/b\) is \(n\). Distinct roots of \(T^n-1\) remain distinct there. It follows that any prime of \(K_j\) dividing \(A(a,b)\) above such a \(q\) has valuation exactly \(v_q(\Phi_n(a,b))=v_q(S)\). The latter equality here uses \(q\nmid 2dP\); all possible extra valuations at the top have already been placed in the set over \(2d\). If order \(n\) had no active prime at the top, the class of \(A(a,b)\) would therefore lie in \(V_j\). At a prime over \(r\) it would be a cube in the residue field \(\mathbf F_r\). Its reduction is \(c_r^{D_n}\) by the monic and constant coefficients. This is a noncube. All primes so obtained with \(3\mid j\) split in \(M\). The compatibility construction above can include \(B_d\) in \(B_0\), so these splitting and noncube requirements are compatible with the specified prior division fields at each fixed \(p\).

Individual pole primes need not split the cube roots of all virtual units. Fix \(j\), and take any collection of pole primes \(r\nmid6d\) with \(r\equiv1\bmod3\) completely split in \(K_j\). Reduce \(V_j\) at all the primes of \(K_j\) above this collection, with values in the product of \(\mathbf F_r^\times/(\mathbf F_r^\times)^3\). The valuation of a representative is a multiple of three at these places; division by a cube first makes it a unit, and the resulting class is well defined. Form the vector with component \([c_r]_r\) at each place over \(r\). If this vector is outside the image of \(V_j\), every order \(jp^t\) in (6) has an active prime. Indeed a missing order would place \(A(a,b)\) in \(V_j\) and its image would be \(D_n\) times this same vector. Multiplication by \(D_n\) is invertible on the product and preserves the image. This finite vector-space test uses the given poles jointly, even if each of their individual residue tests allows a virtual unit.

For \(d=9\) the field and unit tests in (6) can be made explicit. Take \(K=\mathbf Q(\theta)\), \(\theta=\zeta_9+\zeta_9^{-1}\), with polynomial \(T^3-3T+1\). For \(j=9,18\) this is \(K_j\); for \(j=3,6\), \(K_j=\mathbf Q\). The discriminant bound 81 gives Minkowski bound at most 2 in this totally real cubic field. The polynomial is irreducible modulo 2 and its discriminant is odd, so 2 is inert and there is no ideal of norm 2. Thus \(K\) has class number one. At 3 there is one totally ramified prime, generated by \(2-\theta\) of norm 3. Together with 2 these generate the prime ideals above \(2d\).

The units \(\theta,\theta'=\theta^2-2\) generate the global units modulo cubes. Their norm has absolute value 1, and they are successive cubic Galois conjugates. To check independence, 19 splits completely, with the three reductions of \(\theta\) equal to \(3,7,9\) in cyclic order under \(T\mapsto T^2-2\). Their sixth powers are respectively \(7,1,11\bmod19\). The resulting vector of three cubic characters and its cyclic translate are independent over \(\mathbf F_3\): a scalar dependence would make the vector an eigenvector of a 3-cycle, whose only eigenvalue in characteristic 3 is 1, while this vector is nonconstant. Dirichlet's unit theorem now gives the assertion, since the rank is two and the torsion units are cubes. Thus \(V_9\) is spanned by \(2,2-\theta,\theta,\theta'\).

At an original pole \(r\equiv1\bmod9\), take any root \(t_0\) of \(T^3-3T+1\) modulo \(r\). If
\[
       2,\quad 2-t_0,\quad t_0,\quad t_0^2-2
\]
are cubes modulo \(r\) and \(c_r\) is a noncube, **four different split active primes** of orders \(3p^t,6p^t,9p^t,18p^t\) occur for each attained \(t\). Indeed all virtual classes over \(K\) evaluate trivially, at this prime and its conjugates by stability of \(V_9\). The rational virtual classes over the primes 2 and 3 evaluate trivially as well: 3 is the norm of \(2-\theta\), all of whose conjugates are in \(V_9\). This gives the required places for \(K_3,K_6\). When also \([p]_r=0\), (1) yields the two additional primitive orders \(p^t,2p^t\). This last fixed-field check uses only the arithmetic of conductor nine.


## Counts, the two original signs, and the size of the support

Assume \(p\nmid d\), and suppose the pole in the fixed-field test splits completely in \(B_d\), its complementary root is a noncube, and \(p\) is a cube at that pole. These are conditions on the actual original input. For every \(j\mid2d\) and \(1\le t\le h\) there is an active prime of exact order \(jp^t\). Distinct pairs \((j,t)\) give distinct primes, because \(p\nmid j\). Thus, writing
\[
 R=\prod_{\substack{q\ge5\\v_q(S)>0\\3\nmid v_q(S)}}q,
\]
there are at least \(\tau(2d)h\) distinct factors in \(R\), and
\[
 R>(2d)^{\tau(2d)h/2}\,
      p^{\tau(2d)h(h+1)/2}.                                      \tag{7}
\]
Indeed each witness is \(1\bmod jp^t\), hence larger than \(jp^t\). Multiplying these lower bounds and using \(\prod_{j\mid2d}j=(2d)^{\tau(2d)/2}\) gives (7).

A witness is on the original factor \(u-v\) exactly when \(j\mid d\). Otherwise \(j\mid2d\), \(j\nmid d\), and it is on \(u+v\). To verify this, raise the element \(a/b\) of order \(jp^t\) to \(dP\). The result is1 in the first case; in the second it has order2 and equals−1 in the residue field. Equivalently the plus case is \(v_2(j)=v_2(d)+1\).

In particular for \(d=2^k3^a\), the orders with \(3\mid j\) alone give \((k+2)ah\) distinct active primes split in \(M\): \((k+1)ah\) lie on \(u-v\) and \(ah\) on \(u+v\). This part does not require the extra assumption that \(p\) is a cube at the testing pole, since it uses only \(j>2\). With that assumption all \((k+2)(a+1)h\) orders are obtained. For \(d=9\), the four explicit residue values in the preceding section give all the split orders \(3,6,9,18\) at each attained \(p\)-layer, by a computation in the single real cubic field of conductor9.

## Scope and checked sources

The full mathematical source was frozen at
`fe15adc3600f79f46f1b4db18801a09028b6f6bf / d474fc907c38c47274b5ba5d5eb6c171e105cfd1`
(15,359 characters), and was read in full by the root session. The reference correction alone is
`ab69661962fc38706b380d90a6a00c2e55d8e2b8 / b6228d24fc8806b6a4e3f93da40b2f4ba78da988`;
the root checked that exact text difference. The root also checked the valuation correction in (2), the prime-to-3 relative cyclotomic degree, the separate valuations of the minimal polynomial, the virtual-unit exact sequence, the noncentral inertia argument, and the conductor-nine class-number and unit test. The counts in (7) follow directly as proved above.

The cubic symbol in (5) is always the full residue-field character
\[
 \left(\frac{\gamma}{\lambda}\right)_3
 \equiv \gamma^{(N\lambda-1)/3}\pmod\lambda .
\]
Thus the denominator \(p\) in \(M\) uses \(Np=p^2\); at denominator2 it uses \(N2=4\). The root directly read the definition, law(1.1), and the split–inert case of the proof in Friesen–Spearman–Williams, pp.395–397. An inert rational denominator cannot be declared to have trivial cubic character on every Eisenstein numerator: \((\omega/2)_3=\omega\) is already a counterexample. This convention issue does not alter (5), whose proof explicitly uses the full field.

The auxiliary field \(B_d\) is fixed when \(d\) is fixed; it is not claimed that every original pole splits in it. The compatibility examples show that the new residue conditions can coexist with the listed reference division fields and finite congruences; they construct integral inputs, not exceptional elliptic curves. Conversely, (7) is a necessary support bound when the stated actual residue conditions hold. Arbitrarily large compatible support, failure of the joint virtual-unit test, and the absolute bound for all original exceptional primes remain open.

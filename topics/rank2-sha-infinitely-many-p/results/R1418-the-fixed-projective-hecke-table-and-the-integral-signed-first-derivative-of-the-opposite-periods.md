# R1418 — 固定原CM表的全野层整signed首导、统一有理整数与准确平方

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md)。以下保留全部证明正文。

# The original signed quadratic coefficient in one integral definite theta distribution

Let \(K=\mathbf Q(\sqrt{-3})\) and let \(s_i\), for \(i=A,D,0\), be the physical scalar-five sections of degree 360 for \(E_{225},E_{-200},E_{25}\), respectively. We use the [rational normalizations and the common reference](../notes/2026-12-08-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md), so \(s_A(0)=s_D(0)=0,\ s_0(0)=1\). Fix a sufficiently large inert prime \(p\). We keep the original Artin generator, the oscillator for each full old row and the stabilizer convention of [the opposite primitive products](../notes/2026-12-08-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md), equations (1)–(6). Write \(F_i(T)\) for the established bounded integral series with
\[
 F_i(\zeta-1)=Q_i(\zeta)^2,\quad
 Q_i(\zeta)=\Theta_i(\xi;v)/\Theta_0(\xi;v),\qquad h_i=[T^2]F_i .
\]
Here \(\xi(\gamma)=\zeta\) has order \(p^{2m-1}\), with Hecke conductor exponent \(2m\). For \(i=A,D\), \(T^2\mid F_i\) and \(h_i\ne0\) suffices for finiteness of the entire usual \(p\)-primary Tate–Shafarevich group over \(\mathbf Q\). We prove that each \(h_i\), up to sign and the explicit unit \(p+1\), is the quadratic coefficient of a signed distribution on one fixed finite definite class set. All the local entries of its defining measures have a common *rational integer* denominator independent of \(p\) and of the depth. At good primes its distance-two Hecke operators have the original projective elliptic eigensystem.

## Identifying each primitive period at every depth

Put \(T_K=K_p^1,\ T_b=T_K\cap(1+p^b\mathcal O_{K,p})\), \(N=p^m\), \(q=p^{2m-1}\). Let \(\alpha\in\mu_{p^2-1}\) have norm \(-1\). Write \(G=\mathrm{SU}(K^2,x\bar x+y\bar y)\), \(L_0=\mathcal O_{K,p}^2\). Let \({\cal H}_{ij}\) be the global binary theta functional and \(\varphi_{ij}\) its function on the definite class set, evaluated with the same two fixed old rows as in the opposite-products construction. Its local spherical vector is \(V\). Compactness at infinity and the fixed compact open stabilizer at the finite places give a finite class set independent of \(p,m\). Normalize the functional on decomposable local vectors as the product of the original unary evaluations. For an exact norm-minus-one lift \(\beta\) of a class in \(\alpha T_K/T_{2m}\), put
\[
 V_{\beta,m}=\frac1N\sum_{x\in\mathcal O_{K,p}/N}
       D_{(x,\beta x)/N} V,\qquad
 A_{ij}(\beta,m)={\cal H}_{ij}(V_{\beta,m}).
\]
An arbitrary integral lift of \(x\) can be used. The two Weyl pairings from changing this lift cancel since \(N_{K_p/\mathbf Q_p}\beta=-1\); changing \(\beta\bmod N^2\) has no effect either. Its summands are orthogonal, so the vector has norm one. Its self-dual lattice is \(p^{-m}\mathcal O e+p^m\mathcal O e'\), with \(e=(1,\beta)\) and \(e'\) an integral isotropic dual. Indeed these groups act trivially, hence characterize the vacuum up to a scalar, fixed by its overlap \(1/N\) with \(V\). The lattices are all the vertices of distance \(2m\): a primitive isotropic line modulo \(p^{2m}\) is uniquely the graph of a slope of norm \(-1\bmod p^{2m}\), by anisotropy of the norm in one residue coordinate. Two successive lattice truncations are reduction of this slope by two powers of \(p\), with the odd intermediate vertex given by the intervening single truncation. There are \((p+1)p^{2m-1}\) vertices. In the hyperbolic polarization the Levi of \(\mathrm{SL}_2(\mathbf Q_p)\) has character \(\chi_{K_p/\mathbf Q_p}\) and absolute factor \(1/N\) on this norm plane. Thus
\[
               A_{ij}(\beta,m)=(-1)^m\varphi_{ij}(g_{\beta,m}).
                                                                    \tag{1}
\]
The group element has translation lattice the indicated vertex. The unitary/quadratic identification and phase are the same as the \(m=1\) calculation, now taking the diagonal parameter \(p^m\). In particular these entries belong to a single finite set for each \(i,j\).

They are algebraic with a fixed denominator. For each \(x\ne0\) in the vacuum sum, its two individual reduced values have labels \(v=x/N,\beta v\). Write \(v=p^{-r}v_0\) with \(v_0\) primitive. The proof of equation (2) of the opposite-products construction before the torus summation works with an integral multiplier \(a\equiv\bar\beta\bmod p^{2r}\), \(a\equiv1\) at the old modulus. It uses the integer exponent \(-(1+a\bar a)/p^{2r}\) to eliminate the common Gaussian radical. At every \(K\)-automorphism the two labels are multiplied by the same CM scalar modulo \(p^r\); the Weyl phases of any change of simultaneous lifts cancel by \(N\beta=-1\). Consequently the whole \(x\)-sum, including \(x=0\), is invariant over \(K\). This argument works at each imprimitive depth as well. For a self-product it is real: simultaneous complex conjugation replaces the labels according to the reduced real structure, interchanging the slopes \(\beta,\bar\beta\); the sum is unchanged since \(\bar\beta=-\beta^{-1}\), exchanging its identical factors inverts the slope, and the second unary row is even. Equivalently apply conjugation to the rational functions \(s_i/B\) in that construction and reindex \(x\). Hence \(A_{ii}\in\mathbf Q\) and \(A_{ii}(\beta,m)=A_{ii}(\beta^{-1},m)\) by swapping the two coordinates. Even without this reality assertion the coefficients after summation over the tame orbit below are rational, by cyclotomic descent at every primitive even-conductor character, the trace relations, and inversion. Since the entire attained list is finite by (1), a single integer \(d>0\) clears all its algebraic denominators for every sufficiently large \(p,m\).

For each character at this conductor, take the actual primitive \(v=p^{-m}v_0\) specified by its stabilizer. Then the **unnormalized** opposite product has the exact formula
\[
 T_{ij}(\zeta)=\Theta_i(\xi;v)\Theta_j(\xi^{-1};\alpha v)
      =\sum_{\beta\in\alpha T_K/T_{2m}}
              \xi(\beta/\alpha)^{-1}\, A_{ij}(\beta,m).              \tag{2}
\]
To see this, first fix \(\beta_0\bmod T_m\) and sum over \(\beta=\beta_0g\), \(g=1+p^m\delta y\bmod p^{2m}\). On the second Weyl label this introduces \(\psi_p(-15N(\beta_0 x)y/(2p^m))\). Its product with \(\xi(g)^{-1}\) is trivial for all \(y\) precisely when \(N(x)\equiv N(v_0)\bmod p^m\), by the original first stabilizer with opposite sign. Orthogonality contributes \(N\), canceling the vacuum factor \(1/N\), and all other \(x\), including zero, disappear. The allowed \(x\) are one free \(T_K/T_m\) orbit, since the norm-one group lifts surjectively at this unramified odd place. Choose \(x=t v_0\) *exactly* as a lift for this summand. For the second label write \(\beta_0 t=\alpha u\), and choose any system of exact \(u\)'s representing \(T_K/T_m\); for this summand one may take \(\beta_0=\alpha u/t\), because the previous inner average is independent of the representative. Thus the coefficient is \(\xi(t)/\xi(u)\) and the two Weyl vectors are at \(tv,\alpha uv\). The two independent complete angular orbits give exactly the original two theta sums. This verifies the choices of lift and the stabilizer even for wildly ramified characters.

## The order-two Hecke operators of this fixed class table

At an unramified \(\ell\nmid 30\) let \({\cal T}_{\ell,2}\) be the unnormalized sum over all \(\ell(\ell+1)\) distance-two neighbors for \(G\). At an inert \(\ell\) the first-layer vacuum identity \(\sum_{k\bmod\ell}V_{\lambda,k}=V\) holds for *each* residue line \(\lambda\): all terms of nonzero residue norm disappear by the sum of a nontrivial additive character. Together with (1) this gives
\[
              {\cal T}_{\ell,2}\varphi_{ij}=-(\ell+1)\varphi_{ij}.
                                                                    \tag{3}
\]
This is an identity at every class, since the local identity can be translated before applying the global functional.

At a split place \(\ell=\mathfrak l\bar{\mathfrak l}\) work in the split Schrödinger polarization on \(\mathbf Q_\ell^2\). Here \(G=\mathrm{SL}_2\) acts by linear change of variable (inverse change gives the same spherical sum), with no determinant factor on \(G\). The good vacuum is \(1_L,\ L=\mathbf Z_\ell^2\). In the split unary realization the integral polarization change preserves the good spherical vector; see Yang, §§2.2–2.3, (2.21), (2.26)–(2.30), Corollary 2.14. If \(L'\) runs over the distance-two lattices, then \(\ell L\subset L'\subset\ell^{-1}L\) and each corresponds to a primitive line over \(\mathbf Z/\ell^2\). A vector in \(\ell^{-1}L\setminus L\) lies in one such lattice, a vector in \(L\setminus\ell L\) in \(\ell\) and a vector in \(\ell L\) in all. With \(R_a H(x)=|a|_\ell H(ax)\) one obtains
\[
 \sum_{L'}1_{L'}=1_{\ell^{-1}L}+(\ell-1)1_L+\ell^2 1_{\ell L}
         =\big(\ell R_\ell+(\ell-1)+\ell R_{\ell^{-1}}\big)1_L .
                                                                    \tag{4}
\]
These radial changes do not themselves belong to \(G\). Their global evaluation uses the commuting scalar norm-one torus and the original old characters.

More explicitly, use the same global unary splitting character \(\chi\) of the scalar-five model for the two factors and write their unitary CM characters as \(\theta_i=\chi\widetilde\eta_i,\ \widetilde\eta_i(a)=\eta_i(a/\bar a)\). These are the original characters for \(E_i\), with the archimedean convention chosen together for all rows. The finite old slots are precisely the \(\eta_{i,v}^{-1}\) eigenvectors of the chosen splitting on the compact norm-one groups. At a split good place the norm-one units fix the spherical vector (the characters there are unramified). At infinity the vacuum is the indicated compact torus eigenline. These assertions use the compact projections themselves, including the ramified uniformizer at 3. They are not deductions from a list of unramified traces. [The common scalar-five local tests and the Hermite rows](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md), [Yang, *Theta liftings and Hecke L-functions*, §§2.2–2.3](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

In the split multiplication polarization the scalar \(t=(a,a^{-1})\) acts on the single unary factor by \(\chi_{\mathfrak l}(a)|a|_\ell^{1/2}f(ax)\), where \(\chi_{\mathfrak l}(a)\) refers to \((a,1)\in K_\ell^\times\). This is Yang's Corollary 2.10(i), in the split bases (2.21)–(2.24); switching to the other polarization inverts all the characters at that place. On the binary factor the radial operator acquires \(\chi_{\mathfrak l}(a)^2\). The scalar torus commutes with the special unitary action also on the lifted oscillator: equivalently restrict the unitary splitting to the center and the derived group; changing a splitting by a character is scalar and has no effect on this commutation. For any \(g\) evaluating the class table, rational elements of this scalar torus act trivially on the global theta functional, with the same rational Weil splitting, by theta automorphy. The quotient of \(T_K(\mathbf A_\mathbf Q)\) by rational elements, the compact archimedean group and the maximal finite compacts is trivial. Indeed prescribe the valuations at one place in each split pair and choose an element of \(K^\times\) generating the corresponding fractional ideal, using class number one; its quotient by its conjugate realizes the desired valuations. At nonsplit places the entire local norm-one group is compact. Thus a scalar idele supported at \(\ell\) acts on the value by \((\eta_i\eta_j)(t)^{-1}\), since this holds at all the compacts and each \(\eta_i\) is automorphic. In particular the evaluations of \(R_\ell\) and \(R_{\ell^{-1}}\) equal those of the original vector times mutually inverse scalars, namely \((\theta_{i,\mathfrak l}(\ell)\theta_{j,\mathfrak l}(\ell))^{\mp1}\). This argument applies at any \(G\)-translate, so (4) gives a Hecke eigenrelation on the whole class set.

For \(i=j\), the unitary CM eigenvalues at \(\ell\) are \(z=\theta_{i,\mathfrak l}(\ell)\) and \(z^{-1}\), with \(a_\ell(E_i)=\sqrt\ell(z+z^{-1})\). At inert \(\ell\) this trace is zero. Therefore (3) and (4) give at every good prime
\[
          {\cal T}_{\ell,2}\varphi_{ii}
                =\big(a_\ell(E_i)^2-(\ell+1)\big)\varphi_{ii}.       \tag{5}
\]
The original diagonal table is nonzero. For instance, for one inert \(p\) outside the fixed exceptions, Theorem 1.1 of Burungale–He–Kobayashi–Ota, applied with any auxiliary prime distinct from the study prime, at least 5 and prime to both finite conductors, gives nonzero \(L(1,\phi_i\xi)\) and \(L(1,\phi_i\xi^{-1})\) simultaneously outside a finite subset of its positive-root-number strata. The genuine unary compact test on the even conductor exponents realizes these values by the previously used theta identity. Formula (2) therefore cannot vanish at every such character. [Burungale–He–Kobayashi–Ota, *Hecke L-values, definite Shimura sets and mod \(\ell\) non-vanishing*, Theorem 1.1](https://arxiv.org/abs/2408.13932), [the original primitive tests and their signed comparison](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). The operator in (5) sees the projective eigensystem. Quadratic twists have the same eigenvalues here. Our construction supplies the actual old row by the theta functional; (5) on its own would not specify an extension to \(\mathrm{GL}_2\) at the bad primes.

## Removing the intermediate odd vertices

For an odd vertex \(w\) adjacent to an even vertex \(v\), the other \(p\) even neighbors of \(w\) have \(\varphi_{ij}\)-sum \(-\varphi_{ij}(v)\). At the base this is the per-line identity used in (3). An integral change of basis and translation by the split group, transitive on even vertices and on incident directions, prove it at every such pair. This finer statement gives the trace relation through each odd vertex, including the multiplicity of each lift.

Let \(X=1+T\), \(\omega_b=X^{p^b}-1\) and \(C_j(X)=\prod_{a=1}^j\Phi_{p^{2a}}(X)\). Identify the principal unit torus quotient \(T_1/T_{2m}\) with the cyclic group of order \(q=p^{2m-1}\) using the chosen \(\gamma\). Use exponent \(s\) for the principal coordinate \(\gamma^{-s}\), so its evaluation at \(X=\zeta\) agrees with (2). Set
\[
 z_{ij,m}(s)=\sum_{\lambda\in\alpha\mu_{p+1}}
                    A_{ij}(\lambda\gamma^{-s},m),\qquad
 Z_{ij,m}(X)=\sum_{s\bmod q}z_{ij,m}(s)X^s \pmod{\omega_{2m-1}}.
\]
The finite denominators already proved allow coefficients in \(\mathcal O=\mathcal O_{K,p}\), or in one finite unramified extension if necessary, for all the sufficiently large \(p\) in question. Given a slope modulo \(p^{2m+1}\), its \(p\) lifts modulo \(p^{2m+2}\) are the \(p\) even children of its odd vertex, and its parent even slope is its reduction modulo \(p^{2m}\). Thus, including the change of sign in (1), the sum of the \(p\) new \(A\)-values equals the one old \(A\)-value. Applying this before tame summation proves
\[
         Z_{ij,m+1}\equiv \Phi_{p^{2m}}(X)\,Z_{ij,m}
                          \pmod{\omega_{2m}},\qquad
         Z_{ij,1}(1)=(p+1)s_i(0)s_j(0).                             \tag{6}
\]
The right side is independent of the chosen lift of \(Z_{ij,m}\) because
\(\Phi_{p^{2m}}\omega_{2m-1}=\omega_{2m}\). The factor \(\Phi_{p^{2m}}\) arises by replicating each even parent on the \(p\) adjacent odd vertices. Projecting directly to the parent layer gives \(pZ_{ij,m}\). Evaluating at the new intermediate primitive orders \(p^{2m}\) gives zero.

Inductively in the integral Laurent polynomial ring or in its completion \(\mathcal O[[T]]\), every lift of \(Z_{ij,m}\) is divisible by \(C_{m-1}\). Indeed an error multiple of \(\omega_{2m}\) in (6) is already divisible by \(C_m\). After division, consecutive quotients agree modulo
\[
             \omega_{2m}/C_m
               =T P_m(1+T),\qquad P_m(X)=\prod_{a=1}^m\Phi_{p^{2a-1}}(X).
\]
Changing any original lift modulo \(\omega_{2m-1}\) gives the same quotient modulo \(TP_m\). The bounded compatible quotients give a unique \({\cal N}_{ij}\in\mathcal O[[T]]\). For example take integral polynomial representatives of the quotients and use compactness of the power-series ring in its coefficientwise topology, with each congruence condition closed by division by a monic distinguished polynomial. Uniqueness follows since a nonzero bounded integral series has only finitely many distinct roots in the open unit disk, by Weierstrass preparation after dividing its coefficient content. We have proved
\[
 {\cal N}_{ij}(0)=(p+1)s_i(0)s_j(0),\qquad
 {\cal N}_{ij}(\zeta-1)=\frac{T_{ij}(\zeta)}{C_{m-1}(\zeta)},\qquad
 {\cal N}_{ij}\equiv Z_{ij,m}/C_{m-1}\pmod {TP_m}.                 \tag{7}
\]
Here and below a translated group polynomial denotes the expression in \(X=1+T\). The quotient by the even cyclotomic factors is needed for boundedness. In particular \({\cal N}_{00}\) is an integral unit by its explicit value \(p+1\). At deeper primitive strata its *raw* reference is \(C_{m-1}(\zeta)\) times a unit.

## An integral first derivative, and the diagonal second derivative

Set \(\iota T=X^{-1}-1\). Exact primitive comparisons, followed by bounded uniqueness, give
\[
 \left(\frac{{\cal N}_{i0}}{{\cal N}_{00}}\right)^2=F_i(T),\qquad
 \left(\frac{{\cal N}_{ii}}{{\cal N}_{00}}\right)^2
                         =F_i(T)F_i(\iota T).                         \tag{8}
\]
In the first identity the entire second unary factor \(\Theta_0(\xi^{-1};\alpha v)\) cancels. In the second both physical strata remain. For \(i=A,D\), \(T\mid{\cal N}_{i0}\) and \(T^2\mid{\cal N}_{ii}\), and the prescribed derivatives satisfy
\[
              \big([T]{\cal N}_{i0}\big)^2=(p+1)^2h_i,\qquad
              \big([T^2]{\cal N}_{ii}\big)^2=(p+1)^2h_i^2.           \tag{9}
\]
These identities also hold if \(h_i=0\). In particular the mixed *first* derivative and the usual-group test have the same nonvanishing at this physical prime.

For all finite roots of \(X^q=1\), \(Z_{ij,m}\) has real values. At exact order \(p^{2j-1}\), \(1\le j\le m\), it equals \(p^{m-j}T_{ij}(\zeta)\) by (6) and the reality of the opposite product. At even exponents it vanishes by (6), and at 1 its value is real by normalization. Ordinary complex Fourier inversion consequently gives \(\overline{z_{ij,m}(s)}=z_{ij,m}(-s)\). In the diagonal case the swap of factors sends \(\lambda\gamma^{-s}\) to \(\lambda^{-1}\gamma^s\); tame slopes are permuted because \(\alpha^2\) has norm one. Hence diagonal coefficients are symmetric and rational. Mixed coefficients are in \(K\) and conjugate under \(s\mapsto-s\).

Choose balanced integers \(|s|\le(q-1)/2\). The Laurent lift so defined of \(Z_{i0,m}\) has zero augmentation. The diagonal lift of \(Z_{ii,m}\) has both zero augmentation and zero first derivative, by its symmetry. Since \(C_{m-1}(1)=p^{m-1}\) and \(P_m(1)=p^m\), taking the first, respectively second, coefficient at \(T=0\) in (7) gives
\[
 \begin{split}
   [T]{\cal N}_{i0}&\equiv p^{1-m}\sum_s s\,z_{i0,m}(s)
                                          \pmod {p^m\mathcal O},\\
   [T^2]{\cal N}_{ii}&\equiv \frac{p^{1-m}}2\sum_s s^2 z_{ii,m}(s)
                                          \pmod {p^m\mathcal O}.      \tag{10}
 \end{split}
\]
For the second equality the error \(TP_m B\) has zero first coefficient, so \(p^m B(0)=0\) in the characteristic-zero coefficient ring and the whole error is divisible by \(T^2P_m\). No analogous cancellation for uncentered arbitrary lifts is presumed. Integrality at \(p\) of both displayed finite sums follows already by differentiating the integral Laurent quotient \(Z_{ij,m}/C_{m-1}\), using the indicated origin zeros. Away from \(p\) the only possible denominators are the fixed integer \(2d\). In the first line the sum is anti-real in \(K\); dividing by \(\delta=\sqrt{-3}\) makes it rational. There is therefore one fixed rational integer \(d_0>0\) making the first sum divided by \(\delta\), and the second sum as written, *ordinary rational integers*, for all sufficiently large inert \(p\) and all \(m\). In particular \([T]{\cal N}_{i0}/\delta\in\mathbf Z_p\) by convergence, and its square times \(-3/(p+1)^2\) is \(h_i\).

The new-layer distance in the *mixed* approximation has a direct digit formula. Write \(M_m=p^{1-m}\sum_s s z_{i0,m}(s)\), \(q=p^{2m-1}\). Every balanced exponent at level \(m+1\) has a unique expression \(s+q u+pq v\), with \(s\) balanced as above and \(|u|,|v|\le(p-1)/2\). Before multiplication by \(s+qu+pq v\), the sum over \(v\) of the new coefficients equals \(z_{i0,m}(s)\) for every \(u\), by the odd-vertex relation. Since \(\sum u=0\), it follows that
\[
  M_{m+1}-M_m=p^m\sum_{s,u,v} v\,z_{i0,m+1}(s+q u+pq v).           \tag{11}
\]
This is a characteristic-zero equality with a fixed algebraic denominator. It describes precisely which signed child masses contribute a new physical digit. It does not require computing or inverting a rank-zero period.

Alternatively one can retain the original trace inverse-interpolation kernel at **all** depths. Denote \(t_\zeta=2-\zeta-\zeta^{-1}\). Then
\[
 [T^2]{\cal N}_{ii}\equiv
 \sum_{j=1}^m p^{1-j}\!\sum_{\operatorname{ord}\zeta=p^{2j-1}}
                    \frac{T_{ii}(\zeta)}{t_\zeta}\pmod {p^m}.         \tag{12}
\]
For completeness divide the integral \({\cal N}_{ii}(T)/T^2\) by the distinguished translate of \(P_m(X)\), calling the integral remainder \(B_m(X)\). Its value at 1 approximates \([T^2]{\cal N}_{ii}\) modulo \(p^m\). The Lagrange weight at an exact-order \(p^{2j-1}\) root is \(-p^{1-j}\zeta C_{j-1}(\zeta)\), by differentiating \(P_m\) and cancelling the other odd factors. Multiplying by \({\cal N}_{ii}(\zeta-1)/(\zeta-1)^2\) cancels \(C_{j-1}\) by (7) and uses \(t_\zeta=-(\zeta-1)^2/\zeta\). Thus the right side is exactly \(B_m(1)\), including its sign. In particular the individual \(j\)-th summand is \(B_j(1)-B_{j-1}(1)\) for \(j>1\). Since *each* integral remainder independently represents the same origin value, this difference belongs to \(p^{j-1}\mathcal O\). At \(j=1\) the single remainder is integral. This proves the separate \(p\)-divisibilities from integral interpolation, without assuming them termwise for the summands inside the primitive trace. Every such slice is rational; a fixed \(d\) clears all non-\(p\) denominators by integral opposite products and the fact that \(t_\zeta\) is a unit away from \(p\). [The signed inverse-interpolation weights](../notes/2026-12-08-the-entire-quadratic-signed-coefficient-from-the-primitive-wild-theta-values-at-every-precision.md).

One can quantify what follows at the complex places from the finite class table alone. Let \(B\) bound the absolute values of the entries in (1) and their conjugates, uniformly in the indices. Then \(|z_{ij,m}(s)|\le(p+1)B\). The complex size of the mixed integer before a fixed scale is bounded by \((p+1)B(q^2-1)/(4p^{m-1})\), and that of the diagonal one by \((p+1)B q(q^2-1)/(24p^{m-1})\), using the exact sums of \(|s|\) and \(s^2\) over the balanced representatives. The mixed raw numerator has the stronger bound of the two, but even this upper bound grows on the scale of \(p^{3m}\). It exceeds the \(p^m\) modulus in (10). No archimedean lower bound for a moving reference, its norm, or its prime divisors occurs in these estimates. A nonzero residue of (10) at some depth suffices for the usual-primary conclusion. Showing such a residue for infinitely many \(p\) on at least one fixed curve is still open.

## The sign and all crossed entries

Set \(Q_i^*(T)={\cal N}_{i0}(T)/{\cal N}_{00}(T)\), including \(Q_0^*=1\). By (2) and (7) its value at \(\zeta-1\) is the original **ordered** \(Q_i(\zeta)\); the potentially varying reference factors and \(C_{m-1}\) cancel on the same layer. The same assertion at \(\zeta^{-1}-1\) uses the opposite primitive label \(\alpha v\) and the inverse character. Therefore the unsquared bounded series satisfy
\[
 {\cal N}_{ij}(T)={\cal N}_{00}(T)Q_i^*(T)Q_j^*(\iota T)
  =\frac{{\cal N}_{i0}(T){\cal N}_{j0}(\iota T)}
               {{\cal N}_{00}(\iota T)}.                            \tag{13}
\]
Indeed the two sides agree at every primitive interpolation point and the denominator is an integral unit. In particular the matrix \(({\cal N}_{ij})\) has rank one and for either numerator the exact coefficient is
\[
                    [T^2]{\cal N}_{ii}=-(p+1)h_i .
\]
The minus sign comes from \(\iota T=-T+O(T^2)\), with \((Q_i^*)^2=F_i\) and \(Q_i^*(0)=0\); it remains valid for a vanishing coefficient. For the raw transpose one can also follow the even cyclotomic factors under inversion. Their degree up to \(m-1\) equals \((p^{2m-1}-p)/(p+1)\), so \(C_{m-1}(\zeta^{-1})=\zeta^{p/(p+1)} C_{m-1}(\zeta)\). The exponent on the root of unity denotes reduction of this \(p\)-adic integer modulo \(p^{2m-1}\). Since \(T_{ij}(\zeta^{-1})=T_{ji}(\zeta)\), uniqueness gives \({\cal N}_{ij}(\iota T)=X^{-p/(p+1)}{\cal N}_{ji}(T)\). This same normalization on all entries explains why (13) requires no independent opposite-character unit.


---

## 完整补篇：原首数位的mixed线性切向矩与固定有理整数

本补篇原稿为 [原mixed线性首位](../notes/2026-12-08-the-linear-tangent-moment-of-the-mixed-table-and-the-original-supersingular-first-digit.md)，源提交eae4a9b841640c42581078f1135a1d35808ee34e、blob5d409aa234399ad7886f0dbeeae9a51048736436。根审与两位独审全文通过。首层指数与上篇的γ逆编号按各自明确的原Artin约定读取，固定方向差已在系数中保留。

# The linear tangent moment of the mixed finite table recovers the original supersingular first digit

Let \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and use the original two degree-\(360\) rank-two sections \(s_A,s_B\) for \(E_{225},E_{-200}\), respectively. Write \(s_0\) for the common actual rank-zero reference in the [cyclotomic descent](../notes/2026-12-08-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md). For either target put \(s=s_C,\ r_0=s_0(0)\), and use the Néron normalization of both sections. In particular \(s(0)=0\), both sections are even and invariant under the sixth roots, and \(r_0\) is a fixed nonzero algebraic unit away from fixed primes. Let \(J_C(n)=s^{(n)}(0)\) and \(J_0(n)=s_0^{(n)}(0)\).

Take a sufficiently large inert prime \(p\), \(e=p+1\). We use the [complete opposite primitive products](../notes/2026-12-08-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md) in an ordered pair. The first factor is always the target and the second is always the reference. At this order write
\[
 a_{C0}(\lambda,k)=\mathcal H_{C0}(V_{\lambda,k})\in K,\qquad
 \lambda\in{\cal I}=\{\lambda\in\mu_{p^2-1}:N\lambda=-1\},\quad k\in\mathbf F_p .
\]
These entries are values in one fixed finite list for each \(C\), including the common minus sign of the special-unitary Levi action. The set of labels varies with \(p\). The dimension of the fixed class table and a common integer clearing all its denominators are independent of \(p\). The coordinate \(k\) includes the original stabilizer character and additive orientation. We establish
\[
 \boxed{\quad \sum_{\lambda\in{\cal I}}\sum_{k\in\mathbf F_p}
              k\,a_{C0}(\lambda,k)
       =-e^2\kappa_p r_0\,\frac{J_C(e)}{e!}\pmod{\mathfrak p}.
       \quad}                                                        \tag{1}
\]
Residue equality is taken in the common local algebraic closure; \(\mathfrak p\) denotes reduction at the chosen place, with \(\kappa_p\ne0\) specified below. It is the same factor for both original targets with the same marking. Every interior Hermite coefficient is present on a single slope and is removed by the full sum in (1). In particular (1) applies to **all sufficiently large inert primes**, without choosing those split in the Gaussian field. Its left side is nonzero precisely when \(J_C(p+1)/p\) is a unit. This gives the [usual-primary finiteness test on the full inert progression](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md) for the indicated curve. The test is sufficient for finiteness; finiteness need not give this unit.

## The original graph sums and the endpoint

Choose \(c\in\mathbf F_p^\times\), \(\epsilon\in\mu_p\) and a common Weyl labeling exactly as in (4)–(5) of the opposite products. In particular \(n=cN(x)\) and multiplication of the second label by its \(k\)-th norm-one principal lift produces \(\epsilon^{kn}\). For a fixed \(\lambda\) put
\[
 b_\lambda(n)=\sum_{cN(x)=n}\widehat s([x]/p)
                                      \widehat s_0(\lambda[x]/p).
\]
The reduced values here use the original rigidifier. From the normalized vacuum (coefficient \(p^{-1}\)) and the geometric sum \(\sum_{k=0}^{p-1}k\epsilon^{kn}=p/(\epsilon^n-1)\) we have
\[
 \sum_k a_{C0}(\lambda,k)=s(0)s_0(0)=0,\qquad
 \sum_{k=0}^{p-1} k\,a_{C0}(\lambda,k)
                  =\sum_{n\ne0}\frac{b_\lambda(n)}{\epsilon^n-1}.   \tag{2}
\]
Both equalities hold in characteristic zero. The excluded zero vector contributes zero because the first factor vanishes at the center. Thus independent changes of origins \(k\mapsto k+\beta(\lambda)\), for any choice at each line, have no effect modulo \(p\). This also applies after an arbitrary residual change of frame, since the transformed pairing is linear and the fiber mass vanishes separately for each line. The multiplicative scale induced by a residual frame change still matters.

Here are the integral details for a nonzero reference mass. On the supersingular formal group let \(t=-x/y\) be the parameter and \(w(t)=(p^2-1)^{-1}\sum_{u\in\mu_{p^2-1}}u^{-1}[u](t)\) its integral angular parameter. Then \(w([u]P)=u w(P)\) and \(z=w+O(w^{p^2})\) as a formal expansion in characteristic zero, where \(z\) is the Néron logarithm. One must not evaluate this truncated logarithm at a division point. As in the [opposite-graph formal calculation, (4)](../notes/2026-12-08-principal-changes-of-the-tangent-frame-and-all-complementary-hermite-coefficients-in-a-self-product.md), the integral germ at the origin reading the product is
\[
               G_{C0,\lambda}(t)=s(z(t))s_0(\bar\lambda z(t)).        \tag{3}
\]
Indeed let \(B=S_Z^{360}\) be the common rigidifier and \(s=B f,\ s_0=B f_0\). The two elliptic functions \(f,f_0\) are integral near the origin outside fixed primes since the fixed divisor of \(B\) avoids it. Choose global \(a_\nu\equiv1\) at the required old places tending to \(\bar\lambda\) at \(p\). The normalized multiplication functions \(B(a_\nu z)/B(z)^{N a_\nu}\) are integral germs with constant 1 on the good formal model. Since \(N a_\nu\to-1\), their limit is the germ with Lie expansion \(B(\bar\lambda z)B(z)\). Integrality gives uniform tails at a fixed division label. For \(a_\nu\equiv\bar\lambda\bmod p^2\) the two physical Weyl factors differ from this multiplication function by \(b(v)^{1+Na_\nu}\to1\) with the common marked principal unit \(b(v)\). Multiplication by \(f(P_v)f_0([\bar\lambda]P_v)\) gives exactly (3) on this graph. This proof never divides by the value of the target or of the reference on the orbit.

On expansion in \(w\), all coefficients of (3) are integral. Its degree \(e\) coefficient is the value at \(Y=\bar\lambda\) of
\[
  P_{C0}(Y)=\frac{J_C(e)}{e!} r_0
   +\sum_{\substack{6\le j\le e-6\\6\mid j}}
             \frac{J_C(e-j)}{(e-j)!}\frac{J_0(j)}{j!}\,Y^j .         \tag{4}
\]
Indeed \(e<p^2\), and the possible top term \(J_C(0)J_0(e)/e!\) is identically zero in characteristic zero. There is a direct integral argument that covers even the endpoint: the polynomial (4) has degree less than \(e\) in characteristic zero, and all its values at the coset of \(e\) Teichmüller points are integral coefficients of (3). Fourier inversion on this coset divides only by \(e\) and by Teichmüller units. Consequently **all coefficients in (4) are integral**. Since \(r_0\) is a unit, this proves integrality of \(J_C(e)/e!\) directly from the mixed graph germs. The expression does not presume \(J_0(e)/e!\) integral.

Averaging (3) at \(P_n\) over the \(e\) norm-one Teichmüller rotations kills every exponent not a multiple of \(e\); its constant term is zero. Consequently
\[
     b_\lambda(n)=e\,[w^e]G_{C0,\lambda}\,w(P_n)^e
                      +O\big(w(P_n)^{2e}\big).
\]
Every term of the error is integral before evaluation. The valuation of \(w(P_n)^e\) is \(1/(p-1)\), the same as that of \(\epsilon^n-1\). The residue of the quotient of these two is a common nonzero \(\kappa_p\): inertia on primitive division points runs through \(\mathbf F_{p^2}^\times\) and its action on \(\epsilon\) is the norm, with the same \(cN(x)\) stabilizer convention. Inertia fixes the residue of a unit. The choice of a norm-one rotation within a stratum does not change the numerator. Formula (2) now gives, on each graph,
\[
             m_1(\lambda):=\sum_k k\,a_{C0}(\lambda,k)
                       =-e\kappa_p P_{C0}(\bar\lambda)
                       \pmod{\mathfrak p}.                           \tag{5}
\]
Finally \(\mathcal I\) is a full coset of \(\mu_e\). The sum of \(\bar\lambda^j\) is zero for every \(0<j<e\). Summing (5) proves (1); it is here that ordering the two different physical rows keeps a genuine constant endpoint. For either self-product of two rank-two rows that endpoint is zero.

## A single rational weighted integer

Take the centered representative \(\tilde k\in[-(p-1)/2,(p-1)/2]\cap\mathbf Z\) and set \(M_{C,p}=\sum_{\lambda,k}\tilde k\,a_{C0}(\lambda,k)\). Complex conjugation on the complete two real rows carries the slope \(\lambda u_k\) to \(\bar\lambda u_{-k}\). The original sum over all first labels is unchanged by its corresponding conjugation or sign. Thus
\[
                       \overline{M_{C,p}}=-M_{C,p}.
\]
This step uses no exchange of the target and reference. Choose once an integer \(D_*\) clearing the fixed finite list. Then
\[
       L_{C,p}=D_*\,{\rm Tr}_{K/\mathbf Q}(\delta M_{C,p})\in\mathbf Z,\qquad
       L_{C,p}\equiv-2D_*\delta\, e^2\kappa_p r_0\,J_C(e)/e!
                             \pmod{\mathfrak p}.                     \tag{6}
\]
Thus the physical first test is equivalent to \(p\nmid L_{C,p}\) outside the fixed exclusions. The same \(D_*\) works for the two tables. In characteristic zero this weighted sum is bounded by a fixed constant times \(p^3\) using the fixed finite list and the centered weights. No lower bound modulo \(p\) follows from this size.

## The fixed Gaussian graph

On \(p\equiv5\bmod12\) let \(i\) be either fourth root of unity with \(i^2=-1\) in \(\mathbf Z_p\). This is itself a Teichmüller element with norm \(-1\) in \(K_p/\mathbf Q_p\). In the notation of the [one-Cartier formula](../notes/2026-12-08-one-cartier-image-of-a-weight-three-gaussian-form-at-the-original-supersingular-point.md), keep the unrotated reference \(g=f_0\). The holomorphic divided form \(K_{f,g}=(B_{e/2}(f,g)-\chi E_{p-1}B_1(f,g))/p\) is regular by the same Gaussian Fourier proof, and (1) there computes its restriction at the marked point with this original fixed low tame level. Its characteristic-zero CM value is
\[
        K_{f,g}(\omega_0)=
             -\,\frac{e!}{p\,l_C l_0 u^{e/2}}\,P_{C0}(i),
                       \qquad u=2\Im(\omega_0)\lambda_{\rm osc}^{\,2}. \tag{7}
\]
Here \(P_{C0}\) is its characteristic-zero polynomial in (4), and the old scales and oscillator coordinate are those of the degree-360 rows (both in one scalar-five chart). Indeed \(E_{p-1}(\omega_0)=0\), and (1) of the joint Gaussian bracket with the full covariant raises gives exactly the coefficient of \(z^e\) in \(s_C(iz)s_0(z)\). Since \(i^e=-1\) and the sections are even, this is \(-P_{C0}(i)\). The usual Néron weight factor \(k_0^{p+2}\) makes the non-factorial period here a unit by the shared weight-one reference and \(k_0^2/u\) calibrations. Thus this fixed-level Gaussian value tests **one** complete slope of (5), with all interior products present, while (1) uses all slopes to return precisely the original first digit. No varying old level is needed in the finite special-unitary table.

## The residual change of coordinates

On the residue conic write the physical tangent field as \(H(s)\partial_s\) in a rational projective coordinate. Then \(H\) is a binary quadratic with two conjugate nonsplit roots. The first moment on a fiber determines a tangent vector value \(m_1(s)H(s)\partial_s\); the vanishing of the fiber mass in (2) makes this independent of the tangent origin. The ambient induced module is the direct sum of these tangent lines on \(\mathbf P^1(\mathbf F_p)\). The global degree-two vector fields \(H^0(\mathbf P^1,T\mathbf P^1)\) embed by evaluation, as a three-dimensional subspace. The dual linear weights on the fibers have this space's dual as a quotient, so factoring the physical functional through that quotient would require the actual vector to belong to the evaluated subspace.

In the geometric slope coordinate \(\lambda\), \(H(s)\partial_s\) is a fixed nonzero multiple of \(\delta\lambda\partial_\lambda\). A regular vector field divided by this field has values of the form \(c_{-1}/\lambda+c_0+c_1\lambda\). The actual \(m_1(\lambda)\) is invariant under \(\lambda\mapsto u\lambda\) for every \(u\in\mu_6\), by the physical second slot or directly by (5). It follows that the actual tangent vector belongs to the evaluated three-dimensional space if and only if \(m_1(\lambda)\) is constant. As (4) has degree strictly less than \(e\), this is equivalent to vanishing of **every** interior coefficient in (4) modulo \(\mathfrak p\). Vanishing of the scalar (1) imposes precisely the constant coefficient; it does not impose the interior conditions. Likewise, at a different class of the definite quaternion quotient the unsummed vacuum has value \(\varphi_{C0}(g)\), which need not vanish. Formula (2) establishes its vanishing at the physical basepoint. A global weight-four Brandt quotient, or a proof that at least one of the two integers (6) avoids divisibility by \(p\) for infinitely many inert primes, would need more arithmetic input.

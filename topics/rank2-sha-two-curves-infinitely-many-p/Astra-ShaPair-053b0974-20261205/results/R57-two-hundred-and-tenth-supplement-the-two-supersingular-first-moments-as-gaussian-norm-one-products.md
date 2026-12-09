# The two individual supersingular first moments as Gaussian norm-one products on the primitive norm shells

Fix the two same characters and rational quaternionic function as in R195. Let \(K=\mathbf Q(i)\), \(a=\chi_{137}\circ N,\ c=\chi_{73}\circ N,\ \theta=\delta_{-3}^{-1},\ \kappa=\theta^2=\chi_{-3}\circ N\); \(\lambda=a,c\) corresponds respectively to \(E_{137},E_{219}\). The rational model giving the single weight-two quaternionic representation is \(E':y^2=x^3+3x\), on \(\mathcal D=K+Kj,\ j^2=-3,\ jz=\bar z j\). Write \(\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]\) for its norm-Euclidean maximal order with \(\omega=(-1+j)/2\). At the fixed old support \(S=\{2,3,73,137\}\) use the actual level and torus unit quotient \(H\) of R195; \(v\) is its chosen integral, rational-valued vector. In particular \(R(j_S)v=v\), the products of the old local toric forms on \(v\) at \(\theta,a\theta,c\theta\) are all nonzero, and away from \(S\) the vector is spherical. The two **global central** periods at \(a\theta,c\theta\) vanish; the central period at \(\theta\) is nonzero. We retain the unshifted old weights of R201:
\[
 w_e(x)=\sum_{b\in H} e(b)\,v((x_l^{-1}b_l)_{l\in S},1^S)\in\mathbf Z[i],
 \qquad e=\lambda\theta,\quad x=X+Yj,\quad (Nx,\prod S)=1.
\]
These weights are fixed periodic functions in the old lattice. The prime \(p\) in this note is the study prime itself, inert in \(K\), sufficiently large, with no auxiliary-prime selection. In particular its residue field on \(K\) is \(\mathbf F_{p^2}\). Write \(\mathcal O_p=\mathbf Z_{p^2}\) for the coefficient ring, \(v(p)=1\), and let \(\epsilon_{\mathrm{loc}}=-1\) for the Artin convention of R195 in which the angular coordinate of a local ratio unit has a minus sign. Put
\[
 g_p=(1+ip)/(1-ip),\qquad g_p\bar g_p=1,\quad v(\log g_p)=1.
\]
The Teichmüller part is removed in every local logarithm below.

There are two fixed sequences of Gaussian numbers of norm one. To define \(V_\lambda(n)\) at \(n\) coprime to the old support, take all primitive \(x\in\mathcal O,\ Nx=n\) with \(XY\ne0\) and put
\[
 V_\lambda(n)=\prod_x (XY/\overline{XY})^{\operatorname{Im}w_e(x)}.
                                                               \tag{1}
\]
Here primitive means outside \(l\mathcal O\) for every rational prime \(l\). We only require \(n=p^{2k}\) and on these shells every primitive element has \(XY\ne0\). There is also a formulation with one term per primitive ideal and the intrinsic sextic \(D(X,Y)=XY(X^2-Y^2)(X^2-9Y^2)\), given below. On every such primitive shell define \(W_\lambda(p^{2k})\) by the ideal formulation; \(V_\lambda=W_\lambda^4\) exactly. The following is an integral test on the specified, unmodified \(v\):
\[
 \boxed{\quad
 W_\lambda(p^{2k})^{p+1}\not\equiv1\bmod p^{2k}\ \text{for some }k\ge1
 \quad\Longrightarrow\quad
 \#\Sha(E_d/\mathbf Q)[p^\infty]<\infty .\quad}                \tag{2}
\]
The logarithmic coefficient on these even-depth shells is the full linear coefficient of a bounded **supersingular signed** toric series. In fact failure of all the violations in (2) is equivalent to vanishing of that linear coefficient. The two \(d\)'s use the same norm shells, generator \(g_p\), sextic and \(v\); they keep their separate integer weight \(\operatorname{Im}w_{\lambda\theta}\).

**1. The signed primitive and its complete finite-level derivative.** At the inert place take integral coordinates on \(\mathcal O_{K_p}\) in which \(\mathcal D_p=\operatorname{End}_{\mathbf Q_p}(K_p)\), its maximal order acts integrally, \(z\in K_p\) acts by multiplication, and \(j:z\mapsto\tau\bar z\) for a unit \(\tau\) with \(\tau\bar\tau=-3\). Such a model exists: the norm on units in an unramified quadratic extension is onto, and an \(\mathcal O_{K_p}\)-stable base lattice is a fractional ideal. A change of its generator only changes the chosen local frame and \(\tau\); the global formula (1) is independent of it. Take the line vertex \(L_r=\mathbf Z_p+p^r\mathcal O_{K_p}\), with \(L_0=\mathcal O_{K_p}\). The inert projective torus \(K_p^\times/\mathbf Q_p^\times\) acts transitively on all the vertices at distance \(r\) from \(L_0\): reduce a generator of the image line modulo \(p^r\); it is a unit and determines the line up to a rational unit, and the stabilizer is \(\mathbf Z_p^\times(1+p^r\mathcal O_{K_p})\). There are \((p+1)p^{r-1}\) such lines for \(r\ge1\). The pro-\(p\) component is \(\Gamma_{r-1}=\mathbf Z/p^{r-1}\) via
\[
       \xi(t)=\epsilon_{\rm loc}\log(t/\bar t)/\log g_p\bmod p^{r-1}.
\]
The numerator and denominator belong to the same anti-invariant rational line. The map on the pro-\(p\) projective torus is an isomorphism since the usual log identifies principal units with \(p\mathcal O_{K_p}\) and \(2\) is invertible.

Define \(G_r\) as the full old torus quotient paired with this depth-\(r\) torus packet, modulo global \(K^\times\) and the rational center, just as in R195. Class number one gives \(G_r=(H\times(\mathcal O_{K_p}^\times/(\mathbf Z_p^\times(1+p^r\mathcal O_{K_p}))))/(\mu_4/\{\pm1\})\) for \(r\ge1\), with the global units embedded diagonally. For \(r=0\) omit the second factor. The primitive old level eliminates the extra noncentral units in \(H\), so the displayed action has order two. The pro-\(p\) coordinate of the compact old factor is zero. We use the same definition also for \(\lambda=1\) as reference. The local \(e=\lambda\theta\) is trivial on the whole projective torus: it is unramified at \(p\) and \(p\in\mathbf Q_p^\times\) generates its valuation factor in \(K_p^\times\). Let
\[
 A_r^e(x)=\sum_{t\in G_r:\,[t]=x} e(t)v(t L_r),\qquad
 A_0^e=\sum_{t\in G_0}e(t)v(t L_0).
\]
This is notation for the usual adelic evaluation of the fixed old vector and the specified \(p\)-vertex. Write \(A_r^e(T)\) for its group-ring polynomial by \([1]\mapsto1+T\), with coefficients in \(\mathbf Z[i]\). All fibers are counted, without averaging the forward neighbors.

At \(p\) the spherical eigenvalue is \(a_p(E')=0\) by inert CM. The tree relations are \(\operatorname{Tr}A_1^e=0,\ \operatorname{Tr}A_2^e=-(p+1)A_0^e\) down to \(\Gamma_0\); and for \(r\ge3\),
\[
     \operatorname{Tr}_{\Gamma_{r-1}/\Gamma_{r-2}} A_r^e
                     =-\operatorname{inf}A_{r-2}^e .
\]
Indeed over a vertex of positive distance its \(p\) forward neighbors have total equal to the full sphere eigenvalue minus the one predecessor. For \(r=2\) the predecessor occurs \(p+1\) times per old class at depth zero. Projection to the pro-\(p\) group commutes with this formula since the tame factors are preserved. On the even shells put \(\omega_s(T)=(1+T)^{p^s}-1\) and \(P_k(T)=\prod_{j=1}^{k-1}\Phi_{p^{2j}}(1+T)\). The relation implies the integral divisibility \(P_k\mid A_{2k}\) modulo \(\omega_{2k-1}\). To see it directly, restriction to a character of exact order \(p^{2j},\ 1\le j<k\), vanishes because there is a step where the polynomial is the inflation from the preceding level, and the sum on that last fiber is zero. Each monic integral cyclotomic divides an integral polynomial representative by ordinary division; their product divides over the fraction field and then integrally. The group ring quotient \(\omega_{2k-1}\) is itself divisible by the product. The negative signed polynomials
\[
     B_k(T)=(-1)^k A_{2k}^e(T)/P_k(T)
                \bmod \omega_{2k-1}(T)/P_k(T)                   \tag{3}
\]
are compatible. Indeed \(\operatorname{Tr}A_{2k+2}^e=-\Phi_{p^{2k}}(1+T)A_{2k}^e\) modulo \(\omega_{2k}\); divide by the monic \(P_{k+1}\). The moduli left in (3) are \(T\prod_{j\ {\rm odd},\,1\le j\le2k-1}\Phi_{p^j}(1+T)\); they tend to zero in the maximal ideal topology and are nested divisors. Integral representatives thus have one limit \(\Theta^-_e\in\mathcal O_p[[T]]\). Its value at zero is \((p+1)A_0^e\). The sign convention matches Burungale--He--Kobayashi--Ota §4.3, Proposition 4.7, Theorem 4.9 and Remark 4.10: it is the nonexceptional branch at the identity. The opposite sign has zero mass even on the rank-zero donor. Formula (3) was checked directly here for the actual old characters, levels and vector.

The finite involution given by the rational \(j\) has at \(p\) the effect \(t L_r\mapsto \tau\bar t L_r\), since \(\bar L_r=L_r\). At old places \(j_S\) fixes \(v\); at other good places it is a maximal-order unit. Therefore, for \(\delta=[\tau]\in\Gamma_{r-1}\),
\[
           \overline{A_r^e(x)}=A_r^e(\delta-x).
\]
At every finite vertical character \(\nu\) the factor \(\nu(-\delta/2)\) makes the raw toric period real in the complex embedding. The same factor works for all three \(e\)'s, before any signed normalization. For target old characters \(e=a\theta,c\theta\), all \(A_r\) have zero total mass since \(A_0^e=0\). Let \(j_r(x)\) be the integer in the symmetric residue interval representing \(x-\delta/2\bmod p^{r-1}\). Set
\[
        S_{e,r}=i^{-1}\sum_{x\in\Gamma_{r-1}} j_r(x) A_r^e(x)
              =\sum_x j_r(x)\operatorname{Im}A_r^e(x)\in\mathbf Z .
\]
The equality and integrality follow by pairing \(x,\delta-x\). Thus \(A_{2k}^{e\,\prime}(0)\equiv i S_{e,2k}\bmod p^{2k-1}\) for any polynomial representative: shifting all weights by a fixed center changes the derivative only by its zero mass and multiples of \(p^{2k-1}\). Since \(P_k(0)=p^{k-1}\) and \((\omega_{2k-1}/P_k)'(0)=p^k\), (3) gives the **exact precision**
\[
  \Theta_e^{-\,\prime}(0)\equiv
       (-1)^k i S_{e,2k}/p^{k-1}\pmod {p^k}.                    \tag{4}
\]
In particular the numerator is divisible by \(p^{k-1}\). The linear coefficient vanishes if and only if \(p^{2k-1}\mid S_{e,2k}\) at every \(k\).

**2. Comparison with the Rubin series of the two original curves.** Work in the localization at \((T)\) of the one-variable Iwasawa algebra, allowing a finite extension of the coefficient field. It suffices to compare orders; no assertion that an arbitrary pair of adjoint or Betti periods has quotient a unit is needed. Write \(\mathcal R_\gamma(T)\) for Rubin's series for the Hecke character \(\psi_1\gamma\), \(\gamma\) one of \(1,\kappa,a,a\kappa,c,c\kappa\), using the positive root sign in every case. Use the embedding at the unique inert place \(K_p\). The anticyclotomic inversion is \(\iota(T)=(1+T)^{-1}-1\). The comparison gives
\[
  2\operatorname{ord}_T\Theta^-_{\lambda\theta}
   =\operatorname{ord}_T\mathcal R_{\lambda\kappa}
        +\operatorname{ord}_T\mathcal R_\lambda^\iota
   =\begin{cases}
        \operatorname{ord}_T\mathcal R_a,&\lambda=a,\\
        \operatorname{ord}_T\mathcal R_{c\kappa},&\lambda=c .
     \end{cases}                                                \tag{5}
\]
Here \(\Theta^-_\theta(0)\ne0\) by the initial sphere calculation, and the four donor Rubin series are nonzero at zero. The signs in this display refer to two different conventions: \(\Theta^-\) is the quaternionic series obtained from even local conductor powers, and \(\mathcal R\) uses the Rubin local line of sign \(W(\psi_1\gamma)=+1\). Burungale--Kobayashi--Ota, JIMJ **23** (2024), §1.2.1 (1.2)–(1.5), §3.3.1 Lemma 3.14, define \(\Xi^+\) by even **conductor exponent** and include the trivial character in it. Burungale--He--Kobayashi--Ota, §4.3, call the *nontrivial characters of odd order exponent* the minus quaternionic branch. These are exactly the characters of even positive conductor exponent.

Here are the comparisons establishing (5). At a primitive character \(\nu\) of order \(p^{2k-1}\), evaluate (3). The passage from the ordinary raw toric period \(A^e_{2k}(\nu)\) to \(\Theta^-_e(\nu)\) multiplies it by the same nonzero \((-1)^k/P_k(\nu)\) for the donor and either target. By the \(j\)-involution the three complex squares of the raw periods become their absolute squares by the same phase \(\nu(-\delta)\). Thus classical Waldspurger for the same representation and vector, followed by cross multiplication, compares the signed squares without dividing by any individual specialized period. Its two primitive Hecke factors are exactly
\[
 L(E'/K,(\lambda\theta)\nu,1)
       =L(\psi_1\lambda\kappa\nu,1)
                         L(\psi_1\lambda\nu^{-1},1),             \tag{6}
\]
as in R195 (3a). At the inert trial place all the old toric characters are identical and trivial on the whole projective torus; their local test for \(\nu\) is the same spherical translate. It is nonzero on the given exact conductor: this is the Gross-point test of BHKO Proposition 4.7 and Theorem 4.9. One can also see the nonzero local functional on the spherical vector translated to depth \(r\) directly. For an unramified tempered principal series in the compact flag model, a vector at a vertex \(r\) has constant angular values on the concentric strata about the path end. On the last depth-\((r-1)\) class containing this end, its value on the last distinguished line differs from that on its siblings by the ratio of successive Borel factors, of complex absolute value \(p\) or \(p^{-1}\). The primitive torus character is nontrivial on that fiber and trivial on the next; it sees exactly this nonzero difference. At \(p\) the Satake ratio is \(-1\), and the moduli are still unequal. Equivalently use the local Gross-point formula before taking the old tensor product. At all other good places the unramified normalized factors are one. At the fixed places the split torus integrals are exactly the finite sums and the two geometric tails in the varying unramified variable of R195; their denominators \(1-bX^{\pm1}\) satisfy \(|b|_\infty=l^{-1/2}\) and are nonzero at \(X=1\). An unramified pro-\(p\) character is trivial on nonsplit compact projective tori. The weights there are unchanged including \(2,3\); the translating \(j\) is simultaneous over the old places. The old bilinear factors including omitted fixed Euler factors give bounded rational analytic germs with nonzero values at zero by the actual three choices on \(v\), since all relevant normalized axis forms there are nonzero. The archimedean, adjoint, volume and cardinality factors in the ratio all cancel. All these assertions apply by bilinearity to the chosen \(v\), without assuming that it is a pure tensor. This is the local content of R195 (7) with the ordinary \(p\)-place replaced by the present inert spherical test.

For the comparison on the Hecke side use the same anticyclotomic local generator for the Rubin interpolation. All the curves \(E_b\) in (6) are quadratic twists of \(E_1\), and \(b\) is a unit which is a square in the unramified quadratic field \(K_p\). The isomorphism \((x,y)\mapsto(bx,b\sqrt b\,y)\) from \(E_1\) to \(E_b\) is defined there and changes its invariant differential by the fixed factor \(1/\sqrt b\). When the negative quadratic discriminant is used for the label, its ratio with the positive model is the Gaussian-unit change from the same twist over \(K\). The \(K_p\)-linear local Tate lattices with their conjugate CM action are thus genuinely isomorphic at this prime. Transport one basis of the free positive Rubin local line on the anticyclotomic extension by these isomorphisms, using their dual twists for the dual exponentials. Naturality of the local dual exponential and the differential comparison give \(\delta_{\nu^{-1}}(v_+)\) for every row up to a nonzero scalar independent of \(\nu\); the inverse-frequency factor is \(\delta_\nu(v_+)\). The same two distinct factors consequently cancel between the two products in (6) and the reference, without replacing either by one. Changing one of these local bases afterward multiplies the corresponding Rubin series by an Iwasawa unit. The complex CM periods of the six models likewise differ by fixed algebraic factors from the same square-lattice period by the explicit quadratic isomorphisms. Conjugating ideals identifies \(L(\overline{\psi_1\gamma\nu},1)\) in the Rubin formula with \(L(\psi_1\gamma\nu,1)\); the two opposite frequencies in (6) remain opposite. The removed \(p\)-factor is one for every primitive \(\nu\) used. At the identity the removed factors in a nonzero donor central value remain nonzero: the inert eigenvalue on the Gaussian prime \((p)\) is \(-p\) and its norm is \(p^2\), and the fixed removed Euler coefficients at the other good places have central absolute value \(<1\).

It follows, by the same cross multiplication, that
\[
 (\Theta^-_{\lambda\theta})^2\mathcal R_\kappa\mathcal R_1^\iota U_1
        =(\Theta^-_{\theta})^2\mathcal R_{\lambda\kappa}
                                      \mathcal R_\lambda^\iota U_\lambda .
\]
The \(U\)'s include the fixed nonzero period ratios and the old bilinear factors and are invertible at \(T=0\). More explicitly one may first cross multiply their finitely many geometric denominators to obtain bounded series, use the identity at the infinitely many primitive characters above, and then localize at \((T)\). Weierstrass preparation gives the identity of series; no finite zero specialization was canceled. The donor central \(L\)-values for \(E_1,E_3,E_{411},E_{73}\) are nonzero by the fixed Tunnell counts of R195. The interpolation of BKO Lemma 3.14 at \(1\in\Xi^+\) shows that the four corresponding Rubin values are nonzero as asserted, since \(\delta_1(v_+)\ne0\). This proves (5).

For clarity we include a usual-Selmer implication which only needs the signed main conjecture and strict local restriction. If \(\Sha(E_d/\mathbf Q)[p^\infty]\) is infinite, the usual rational Selmer corank is at least four: the original Mordell--Weil rank is two, the infinite primary supplies additional corank, and usual \(p\)-parity is even, as recalled in R57.15. Over \(K\) the usual Selmer corank over \(\mathcal O_p\) equals the rational corank over \(\mathbf Z_p\). Indeed restriction identifies the plus eigenspace for complex conjugation, the minus eigenspace is the quadratic twist by \(-1\), and multiplication by the Gaussian CM endomorphism \(i\) interchanges them and preserves Kummer conditions. Imposing zero local restriction at the unique \(p\)-place loses at most one \(\mathcal O_p\)-direction, since the ordinary elliptic Kummer subgroup there is \(E_d(K_p)\otimes\mathbf Q_p/\mathbf Z_p\) of \(\mathcal O_p\)-corank one. Here “ordinary elliptic Kummer” simply means the usual good-reduction condition on this supersingular curve. Thus the ground strict subgroup has corank at least three.

Under restriction to the anticyclotomic \(\mathbf Z_p\)-extension this strict subgroup maps injectively into invariants of the discrete signed Selmer group whose dual has Rubin characteristic ideal. The only kernel comes from \(H^1(\Gamma,E_d(K_\infty)[p^\infty])=0\): already on the local supersingular CM \(p\)-torsion a nontrivial tame scalar, for instance \(-1\) in the Lubin--Tate unit group, survives over the pro-\(p\) tower. There is no rational \(p\)-torsion there. Zero local classes satisfy either signed local condition by definition; the prime-to-\(p\) Kummer conditions restrict to the unramified conditions in the tower, with any fixed bad component costs absent for sufficiently large \(p\) (finite kernels would suffice for corank). For the torsion signed module with characteristic ideal generated by \(\mathcal R_{m_d}\), use BKO, *Annals of Mathematics* **194** (2021), Theorem 6.1, equivalently the signed main-conjecture input in BHKO Corollary 1.7. This statement needs no usual-primary finiteness or height hypothesis.
In the notation of BKO Theorem 6.1 the dual used here is \(X_{-\epsilon}\) with \(\epsilon=+\). This Selmer sign is separate from the chosen positive Rubin interpolation line \(v_+\), and from the label \(\Theta^-\) of the raw even-conductor quaternionic construction. The strict subgroup maps to that signed Selmer condition because its local class at the unique prime above \(p\) is zero.
 The character \(\psi_1m_d\) has positive root sign, good supersingular reduction, \(h_K=1\), and is an actual elliptic CM character over \(K\). For a torsion Iwasawa module the corank of its \(T\)-coinvariants is at most its length at \((T)\), by the elementary-divisor theorem over that local discrete valuation ring. Character inversion or coefficient conjugation preserves this length. We obtain
\[
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ infinite}
       \ \Longrightarrow\ 
           3\le\operatorname{ord}_{T=0}\mathcal R_{m_d}
              =2\operatorname{ord}_{T=0}\Theta^-_{\lambda\theta}.
                                                               \tag{7}
\]
In particular the signed linear coefficient vanishes. This only uses a lower bound, so no equality of a derived regulator with the original Mordell--Weil determinant is required. If the two usual groups are infinite at the same prime, (7) applies separately to both original weights on the same \(v\).

**3. The literal Gaussian product, including the old and unit multiplicities.** Under the integral model at \(p\) a quaternion in the primitive norm-\(p^r\) shell acts by
\[
            y\longmapsto Xy+\tau Y\bar y .
\]
Its determinant is \(NX+3NY=p^r\). If either \(X\) or \(Y\) is divisible by \(p\), then both are, because \(K_p\) is unramified quadratic and \(p\ne2,3\); it would then be a nonprimitive quaternion. Thus both are units on the shell. Its image lattice modulo \(p^r\) is a free rational line with primitive generator \(\alpha\), and
\[
 z_x=X/(\bar\tau\bar Y)\equiv\tau Y/\bar X\pmod {p^r},
 \quad N z_x\equiv1\pmod {p^r},\qquad
                \alpha/\bar\alpha\equiv z_x\pmod {p^r}.        \tag{8}
\]
The first identity is the norm equality, and to see the last multiply the conjugate of \(Xy+\tau Y\bar y\) by \(z_x\) and use the first identity. Choose \(y\) for which this image is primitive; it exists by Smith form. The line's pro-\(p\) coordinate therefore equals \(\epsilon_{\rm loc}\log z_x/\log g_p\bmod p^{r-1}\). Although the unprojected \(\log z_x\) need not be exactly anti-invariant, it is anti-invariant modulo \(p^r\) in (8).

The map from primitive generators \(x\) to image lattices has exactly twelve elements in each fiber. Indeed a lattice determines the right ideal of the maximal order with this local image and full lattice elsewhere. The order has class number one and units \(\mathcal O^\times\) of order twelve; generators differ by right multiplication by these units. The lattice index gives the positive reduced norm \(p^r\). Equivalently this is the unweighted physical norm-shell count \(12(p+1)p^{r-1}\). For every such generator, reduction of the adelic ideal by \(x^{-1}\) gives the actual old argument \(x_S^{-1}b\) of \(v\), with the vertex now \(L_0\) at \(p\) and a maximal-level unit at each other good place. Hence summing \(w_e(x)\) on the generators counts the product of the old \(H\) and the complete set of vertices. Passing from that product to \(G_r\) divides by the additional two projective global Gaussian units. The quotient preserves the summand including its character and pro-\(p\) slope: multiplication by the diagonal \(i\) is a principal idele and does not affect the logarithm. It follows that a sum over the original \(G_r\) matches the complete quaternion-generator sum with factor \(24\). For the unshifted \(s=1\) the individual \(w_e(x)\) are right \(\mathcal O^\times\)-invariant. Applying the global left unit to \(v((u^{-1}x^{-1}b)_S,1^S)\) removes \(u^{-1}\), since \(u\) is integral and invertible outside \(S\) and the infinite weight is two. This reasoning would not establish such invariance for arbitrary right-shifted old labels.

All targets have zero uncentered mass. Thus \(\sum_x\operatorname{Im}w_e(x)=0\) on each shell. Using (8) in the real integer centered sum (4) eliminates its constant half-translation. Since \(N z_x\equiv1\bmod p^r\),
\[
       2\log z_x\equiv\log(z_x/\bar z_x)
        =\log(XY/\overline{XY})+\log(\tau/\bar\tau)
                                                \pmod {p^r}.
\]
Summing with the entire integer old weights eliminates the \(\tau\)-constant as well. We obtain the fully oriented equality, including the ratio generator,
\[
       \epsilon_{\rm loc}\log V_\lambda(p^r)
                    \equiv48\,\log(g_p)\,S_{e,r}\pmod {p^r}.     \tag{9}
\]
It is an equality in \(\mathcal O_{K_p}/p^r\), and one may divide both sides by \(\log g_p\) in the fractional field while reducing precision by precisely one. In particular all global coefficients in (1) were formed in characteristic zero, before choosing an inert embedding or a Teichmüller lift.

To prove the canonical fourth-power assertion, use \(\mathcal O^\times=\coprod_{j=0}^2\omega^j\langle i\rangle\), with \(|\langle i\rangle|=4\). Right \(i\) sends \((X,Y)\) to \((iX,-iY)\) and fixes \(XY\). The three values of \(XY\) after the powers \(1,\omega,\omega^2\) have product
\[
   XY\cdot\frac{-(X+3Y)(X-Y)}4\cdot
                \frac{(X-3Y)(X+Y)}4=-D(X,Y)/16.
\]
The form \(D\) itself is invariant under \(\omega\) by cyclic rearrangement and under \(i\) by simultaneous sign changes in its two quadratic factors. Neither \(D\) nor its conjugate vanishes on a primitive inert shell because every unit translate has both coordinates units. Thus define
\[
  W_\lambda(p^r)=\prod_{\substack{\mathfrak a=x\mathcal O\ {\rm primitive}\\
                         N\mathfrak a=p^r}}
            (D(X,Y)/\overline{D(X,Y)})^{\operatorname{Im}w_e(x)}
          \ \in K^\times .
\]
The expression is independent of every generator choice, and \(V_\lambda(p^r)=W_\lambda(p^r)^4\) by the unshifted invariance. It can equally be defined by this rule on every primitive norm shell away from \(S\) after dropping the entire unit-orbits on which \(D=0\); no omission occurs at the required \(p^r\). Replacing \(V\) by \(W\) in (9) replaces \(48\) by \(12\). Since \(W\) is a genuine norm-one \(p\)-unit in the unramified quadratic extension, \(W^{p+1}\) lies in \(1+p\mathcal O_p\) and
\[
 W_\lambda(p^{2k})^{p+1}\equiv1\bmod p^{2k}
       \quad\Longleftrightarrow\quad p^{2k-1}\mid S_{e,2k}.
\]
This uses \(v(p+1)=0\) and the isometry of the logarithm on principal units. Now (4) and (7) give (2). In particular even a single first-level violation \(W_\lambda(p^2)^{p+1}\not\equiv1\bmod p^2\) suffices for the specified original curve; no nonvanishing assertion for this violation as \(p\) varies is supplied. The trivial height estimate \(\log H(W_\lambda(p^r))\ll r p^r\log p\) follows from the number of ideals, bounded old integer weights, fixed degree six and \(|2X|,|2Y|\ll p^{r/2}\) at both Gaussian embeddings. This estimate alone does not force a violation.

There is a concrete relation to the raw harmonic weights of R201 which helps specify what further comparison would be needed for the native five-column determinant. For \(r\ge2\) take \(t=(p^2-1)p^{r-2}\). Because all \(X,\bar\tau\bar Y\) are units and \(v(t)=r-2\), their \(t\)-th powers are \(1\bmod p^{r-1}\), and on each primitive norm-\(p^r\) element
\[
       X^t-(\bar\tau\bar Y)^t
                 \equiv t\log z_x\pmod {p^{2(r-1)}}.
\]
Indeed the Teichmüller parts of both factors disappear separately and the quadratic exponential errors have this valuation. The same norm coefficient with all generators may be used on the left: the extra nonprimitive terms have each coordinate divisible by \(p\), and vanish modulo \(p^{2(r-1)}\). Hence the bad implication is a fixed-precision congruence on the actual \(q^{p^{2k}}\)-coefficients of the harmonic polynomials \(X^t,\bar Y^t\) with weights \(\operatorname{Im}w_e(x)\). If \((-3/p)=1\), one may take \(\tau=\sqrt{-3}\in\mathbf Q_p^\times\) with its ordinary rational quadratic norm \(\tau^2=-3\); its even \(t\)-power is then an ordinary rational number. Formula (9) already treats all inert \(p\) without this restriction. These are full shell coefficients *before* the characteristic-zero cuspidal projectors in R201. The normalized CM form \(f_t\) has \(a_p(f_t)=0\) at an inert prime and both \(p\)-stabilizations have slope \((t+1)/2\). Its two roots for \(t\) tending to zero \(p\)-adically through arbitrarily large positive weights do not specialize to either of the nonzero weight-two roots. The ordinary-unit-root comparison of R201/R204 therefore supplies no equality with the unshifted projected Taylor coefficient \(h_{\lambda,t}\) here. R57.15/79 use separate tame auxiliary grids \(s,\ell\) with \(p^a\mid(s+1,\ell+1)\), distinct from the present norm-\(p^{2k}\) study shells. The supersingular cost in R206 and the prime-by-prime estimates in R207 have not been improved on the strength of (9) alone.

Primary references for the signed inputs are Burungale--Kobayashi--Ota, *Rubin's conjecture on local units in the anticyclotomic tower at inert primes*, Annals of Mathematics **194** (2021), §§2,6, especially Theorem 6.1 (signed main conjecture), DOI 10.4007/annals.2021.194.3.8; the same authors, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, J. Inst. Math. Jussieu **23** (2024), §1.2.1 and Definition 3.13 / Lemma 3.14 (including the trivial character), DOI 10.1017/S147474802300021X; and Burungale--He--Kobayashi--Ota, *Hecke L-values, definite Shimura sets and mod l non-vanishing*, arXiv:2408.13932, §§4.3–4.4 (signed normalizations), Corollary 1.7 and its invocation of the signed main conjecture. The old fixed toric model, local Waldspurger ratios and the physical weights are as in this series R195 and R201.


## Root verification and exact source scope

The root read the complete 28,916-byte source proof in actual blob 52aedc69fdafb742388d8210863102e0eb95b297. The even-shell recursion retains its first exceptional predecessor multiplicity \(p+1\); \(P_k(0)=p^{k-1}\) and the derivative of its quotient modulus has valuation \(k\). Thus the condition in (4) requires the full exponent \(2k-1\). The right-unit count twelve, additional Gaussian quotient two, logarithmic ratio factor two and canonical fourth-power descent give respectively \(24,48,12\). Each of these factors is prime to all the study primes under consideration.

The original usual-group implication was checked separately from interpolation: the known rational rank and usual parity give corank at least four; CM restriction gives that same corank over the local quadratic coefficient ring; making the unique local condition strict loses at most one direction. The surviving tame scalar rules out a restriction kernel in the pro-\(p\) tower. The dual signed module is \(X_{-\epsilon}\) with \(\epsilon=+\); its length at \((T)\) bounds those strict invariants. This produces order at least three for the original Rubin series, and hence order at least two for the original quaternionic square root. No equality of a height determinant, or prior usual-primary finiteness, was inserted.

The root directly read the signed construction in BHKO Proposition 4.7 and Theorem 4.9 / Remark 4.10, and the published JIMJ Definition 3.13 / Lemma 3.14, including the identity character on the positive Rubin line. The Annals main-conjecture assertion is also explicitly invoked by the primary BHKO Corollary 1.7. Direct retrieval of the original Annals PDF was unavailable; the source record does not claim a full-text read of that theorem. An independent complete reading by the global reviewer found no change to the proof beyond clarifying the three sign conventions. No numerical experiment is used for the across-prime claim, which remains open.

Primary links: [BHKO, arXiv:2408.13932](https://arxiv.org/abs/2408.13932), [BKO, JIMJ published article](https://doi.org/10.1017/S147474802300021X), [BKO, Annals published record](https://annals.math.princeton.edu/2021/194-3/p08). Internal source references are the unchanged R195, R201 and the explicit scope of R206--207.

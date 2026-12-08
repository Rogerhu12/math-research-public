# R1400 — 原两条 theta 截面的精确 Fourier 对偶、全非单位测度与物理单元

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md)。以下保留全部证明正文。

# The exact Fourier duality of the two old theta sections on the opposite CM division towers

Let \(K=\mathbf Q(\sqrt{-3})\), \(E:y^2=x^3+1\), \(\omega=dx/(2y)\), \(Q_0=(-1,0)\), and \(A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\), where \(\Lambda\) is the period lattice for \(\omega\). Use the two actual old rows for \(C_1=D=E_{-648}\) and \(C_0=D_0=E_{81}\) on the **common degree \(d=288\) frame** of [the explicit sigma quotient, (6)–(8)](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md). Namely take \(s_i(z)=F_i(cz)\) in its notation, up to fixed nonzero scalars (normalize \(s_0(0)=1\)). Both have the same trivial semicharacter on \(\Lambda\) and have expressions \(s_i(z)=S(z)^dP_i(Q_0+z)\) with algebraic coefficients in the normalization of [the two ordinary measures](../notes/2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md). In the smaller coordinate the reference is \(G\), and the target uses the six reduced four-torsion translates of \(G\). On pulling the entire expression back by \([4]\) all the order-two multiplier changes of the translates vanish and the degree is \(18\cdot4^2=288\). In particular the two source sections and the auxiliary sections below do belong to the very same theta representation. The target has \(s_1(0)=0\); it has a nonzero sixth jet.

Take sufficiently large split study primes as in those notes. Impose the further fixed splitting condition
\[
                 \pi\equiv\bar\pi\equiv1\bmod 2d\,\mathcal O_K,
                 \qquad p=\pi\bar\pi ,
\]
by taking rational primes completely split in the relevant ray class field, its conjugate, and the fixed fields of the original split family. Taking a conjugation-stable finite compositum gives a positive-density set. The displayed congruence uses the generator selected by this ray condition. Other fixed exclusions of density zero from the original comparison can still be imposed. Choose a complex embedding and the \(p\)-adic embedding under which \(\pi\) is nonunit. For \(k\ge1\) put \(a=\pi^k,\ \bar a=\bar\pi^k,\ N=p^k,\ D=dN\). Choose the formal-group frame \(P(T)\) and a primitive \(\zeta_N\) as in the two-measure construction. Thus \(P_k=P(\zeta_N-1)\) generates \(E[a]\), and \(P^*\omega=\Omega_*\,dT/(1+T)\).

The additive cell \(b_{i,k,c}=\mu_{i,p}(c+N\mathbf Z_p)\) is a single algebraic torsion value of the same old section on \(E[\bar a]\), divided by \(\bar a\). We give the label, the scalar, and the entire local expansion. A priori finite Fourier inversion gives a sum of \(N\) numbers on \(E[a]\). The normalization of that sum matters in the Euler factor and in comparison between the two places over \(p\).

## Descent and the central character

Degree \(m=d,D\) has trivial semicharacter since it is even and the multipliers of \(S\) have signs. In reduced coordinates its multiplier on \(\lambda\in\Lambda\) is \(\exp(m\bar\lambda(z+\lambda/2)/A)\). For \(v\) with \(mv\in\Lambda\) use
\[
 (T_v^m f)(z)=\exp[-m\bar v(z+v/2)/A]f(z+v),\qquad
 e_m(v,w)=\exp[m(\bar v w-v\bar w)/A].
\]
Their product differs from \(T_{v+w}^m\) by \(\exp(m(\bar v w-v\bar w)/(2A))\), with commutator \(e_m(v,w)\). Translation by a period acts as the identity. For degree \(D\), translation by a lift of any point of \(E[a]\) is unchanged upon adding any period: \(Nv\in\Lambda\) and \(d\) is even. On \(a^{-1}\Lambda\) the entire product cocycle is trivial because \(|a|^2=N\); the same statements hold on \(\bar a^{-1}\Lambda\). The cross pairing \(E[\bar a]\times E[a]\to\mu_N\) given by \(e_D\) is perfect. Indeed on \(E[N]\) it is the usual perfect alternating pairing at level \(N\), raised to \(d\), with the orientation fixed by the formula above. The two cyclic factors are complementary and \((d,N)=1\).

Let \(s\) be any section at degree \(d\), and set \(f(z)=s(\bar a z)\), of degree \(D\). Substitution in the multiplier shows \(T_t^D f=f\) for every \(t\in E[\bar a]\). Then
\[
      H(z)=\sum_{v\in E[a]}T_v^D f(z)=s'(a z).                    \tag{1}
\]
Indeed the sum is invariant under every \(T_v^D,\ v\in E[a]\). Applying this invariance with \(v=\lambda/a\) gives the degree-\(d\) multiplier on \(\lambda\) for the entire function \(s'(w)=H(w/a)\). In particular no translated degree-zero line occurs in descent.

For every \(du\in\Lambda\) one has \(T_u^D[a]^*=[a]^* T_{au}^d\) and the corresponding formula for \(\bar a\). Since \(au-u,\bar a u-u\in2\Lambda\), their degree-\(d\) operators equal \(T_u^d\), including their central factors. Also \(e_D(u,v)=1\) for \(v\in E[a]\), by \(du,Nv\in\Lambda\). Consequently \(s\mapsto s'\) commutes with the degree-\(d\) theta group on the whole \(d\)-dimensional space. For example the two generators coming from a symplectic basis of \(E[d]\) have primitive commutator of order \(d\). Diagonalizing one gives \(d\) distinct eigenlines cyclically permuted by the other, so their joint commutant is scalar. Write \(s'=c_k s\), the same scalar for every old section.

For the invariant probability measure on the complex torus take the squared norm with metric \(\exp(-m|z|^2/A)\) in degree \(m\). Both pullbacks in (1) preserve squared norm, since \(|a|^2=N\). Translation by \(T_v^D\) is unitary. The \(N\) terms in the sum belong to different characters of the same unitary subgroup \(E[\bar a]\) by the perfect pairing. Thus for any nonzero \(s\)
\[
                              |c_k|^2=N.                          \tag{2}
\]

## The actual algebraic value, including its phase

For \(v\in E[a]\), represented in \(a^{-1}\Lambda\), set \(U=\bar a v\bmod\Lambda\), and put
\[
       \mathcal S_a(U)=\exp[-d|\bar a v|^2/(2A)]S(\bar a v)^d .
\]
This quantity is independent of the representative \(v\). Under \(v\mapsto v+\lambda\) its phase is \(\exp(dN(\bar\lambda v-\lambda\bar v)/(2A))=1\). Since multiplication by \(\bar a\) induces an automorphism of \(E[a]\), it defines a value at each \(U\). To identify it with the algebraic value \(S_{\mathfrak p}(U)^d\) of the connected measure, write \(r_\gamma(z)=S(\gamma z)/S(z)^{N_K\gamma}\) for \(\gamma\equiv1\bmod2\). The rational function \(r_\gamma\) has its prescribed divisor and \(r_\gamma(O)=1\), so belongs to \(K(E)\). The quadratic exponential in \(\mathcal S_a\) cancels upon division, giving
\[
   \mathcal S_a([\gamma]U)=r_\gamma(U)^d\,\mathcal S_a(U)^{N_K\gamma}.
\]
This includes \(\gamma=N\), with value 1 at the origin. Choose \(\gamma\) a unit at both split places with distinct residues, \(\gamma\equiv1\bmod2\), and an odd rational integer \(l\equiv\gamma\bmod a\). Then \(l^2-N_K\gamma\) is prime to \(p\). The \(N^2\)-th and the \((l^2-N_K\gamma)\)-th powers of \(\mathcal S_a(U)\) are exactly the corresponding powers of \(S_{\mathfrak p}(U)^d\) in the Bezout construction of the ordinary measures. These two exponents are coprime. This proves equality and Galois equivariance, with no root of unity left. Interchanging \(a,\bar a\) gives a rigidified opposite value \(S_{\bar{\mathfrak p}}(U')^d\) at \(U'\in E[\bar a]\). Here the other completion defines the connected interpolation; the final scalar and each value so obtained are algebraic.

Taking \(s=S^d\) in (1) at \(z=0\) gives
\[
             c_k=\sum_{U\in E[a]} S_{\mathfrak p}(U)^d\in K .
\]
The field assertion uses the full CM endomorphisms over \(K\), the preceding normalized rational functions, and stability of the subgroup under \(\mathrm{Gal}(\overline K/K)\). This sum equals \(N\) times the zero cell of the integral ordinary measure for \(S^d\), so \(v_{\mathfrak p}(c_k)\ge k\). Each summand has denominators only over 2. Indeed at a good model over any potentially good base the valuations at \(U\ne O\) of \(S_{\mathfrak p}(U)\) are \(-I(O,Q_0)\), as follows by intersecting the normalized function \(r_N\) with \(U\) and \(O\). Outside 2 the half-period stays disjoint from \(O\). These facts and (2), with 2 inert in \(K\), give \(c_k=\epsilon_k a\) for \(\epsilon_k\in\mu_6\): at primes outside \(2p\) integrality at both conjugates gives valuation zero, at 2 the norm fixes valuation zero, and at \(p\) the two integral valuations sum to \(k\).

To remove \(\epsilon_k\), use the other section of degree \(d=288\)
\[
                 s_*(z)=(-y(z)\sigma(z)^3)^{d/3}.
\]
Its value at zero is one. It is invariant as a function under \(\mu_6\), since \(\sigma(uz)=u\sigma(z)\) and \(y(uz)=u^{-3}y(z)\). Its zero divisor is supported on the three nonzero two-torsion points, with multiplicity \(d/3\) each. At every place over 3 those points reduce away from \(O\) and every \(p\)-primary point (after potential good reduction). The rational function \(s_*(Nz)/s_*(z)^{N^2}\) has the difference of the above pulled-back divisors, and is 1 at \(O\). Intersect with \(O\), then with each \(p\)-power torsion section. The vertical correction and both horizontal intersections are zero. Thus the metrically reduced value of \(s_*\) at each \(U\) in (1) is integral at 3, by raising it to its \(N^2\)-th power. The value itself is algebraic: \(s_*/S^d\) is a rational function with algebraic divisor and value 1 at \(O\), or apply the same coprime-power argument directly. The \(\mu_6\)-orbits of nonzero points of \(E[a]\) all have size six since \(p>3\); the reduced values of \(s_*\) are exactly invariant on each orbit. Taking \(s=s_*\) in (1) gives \(c_k\equiv1\bmod3\). Since \(a\equiv1\bmod 2d\), the unit \(\epsilon_k\) is 1 modulo 3. Only 1 in \(\mu_6\) has this congruence. We have proved
\[
                                  c_k=\pi^k.                      \tag{3}
\]
## The Fourier labels and the complete germ

For \(c\bmod N\) let \(t_c\in E[\bar a]\) be the unique element such that
\[
 e_D(t_c,v)=\zeta_N^{-cj}
           \quad\hbox{whenever}\quad [\bar a]v=[j]P_k,
 \qquad Q_{k,c}=[a]t_c\in E[\bar a].
\]
In the complex formula \(\zeta_N\) denotes the chosen complex value of that same algebraic root. This fixes the index direction and includes the factor \(d\) in the perfect pairing. In particular \(Q_{k,c}=[c]Q_{k,1}\), and \(Q_{k,1}\) is primitive. Using \(T_{t_c}^Df=f\) on the input before translation and the displayed commutator yields
\[
 \sum_{v\in E[a]}e_D(t_c,v)\,T_v^Df(z)
       =T_{t_c}^D H(z)=a (T_{a t_c}^d s)(a z).                   \tag{4}
\]
Evaluation at \(z=0\), the two coprime-power identifications on the two sides, and finite Fourier inversion now give
\[
       \boxed{\ \bar\pi^k\, b_{i,k,c}
           = S_{\bar{\mathfrak p}}(Q_{k,c})^d
                          P_i(Q_0+Q_{k,c}).\ }                    \tag{5}
\]
At \(c=0\) the right side is \(s_i(0)\). For arbitrary \(c\), the right side is the rigidified value at a single actual opposite division point. The bound on its complex absolute value, uniformly in \(p,k,c\) and all embeddings, follows from the continuous theta metric on the compact complex torus for finitely many conjugate old rows. In contrast to the mean-square bound in the preceding work, this gives a uniform bound on each conjugate separately.

It is important that the same normalization holds upon differentiating. Here are details avoiding evaluation of a complex exponent or a formal logarithm at a \(p\)-power torsion argument in the wrong completion. Take \(w=\bar a v\) and set
\[
       b_w(Z)=\exp[-d\bar w(Z+w/2)/A]\,S(w+Z)^d .
\]
When \(Z=0\) this is \(\mathcal S_a(U)\). Its characteristic-zero germ satisfies the exact identity
\[
              b_w(Z)^{N^2}=\frac{S(NZ)^d}{r_N(U+Z)^d}.           \tag{6}
\]
Indeed \(Nw\) is a period and the degree-\(d\) multiplier of \(S^d\) at \(Nw\) cancels the exponential in the \(N^2\)-th power. In this formula \(U+Z\) denotes addition of the fixed algebraic point and the origin germ in invariant logarithm coordinates. The right side has algebraic Taylor coefficients and the constant on the left is nonzero. Together with its fixed constant, (6) uniquely determines a characteristic-zero series. At the chosen place, \(S_{\mathfrak p}(U+Z)^d\), with \(U\) connected, satisfies the same equation by the multiplication formula and equality \([N](U+Z)=[N]Z\). Its constant has already been identified, which proves equality of these entire Taylor germs. The identical construction with the roles interchanged gives the algebraic germ at \(Q_{k,c}\). On the original \(p\)-adic side an opposite torsion point is étale; the germ there is transported coefficient by coefficient using (6), rather than substituting this point into an origin power series outside its domain. Multiplication by the algebraic translated rational function \(P_i\) gives the claim for each complete old section, including points where the section vanishes.

Write \(z(T)=\Omega_*\log(1+T)\) as the **origin germ**. In the full cell series one evaluates \(\mathcal F_{i,p}(\zeta_N^j(1+T)-1)\), which is the connected analytic translate by \([j]P_k\), and then averages with \(\zeta_N^{-cj}\). The preceding argument identifies its germ with the corresponding reduced translate of \(s_i\). Taking \(z=z(T)/\bar a\) in (4) proves
\[
 \int_{c+N\mathbf Z_p}(1+T)^x\,d\mu_{i,p}(x)
       =\bar a^{-1}
            (T_{a t_c}^d s_i)\bigl((a/\bar a)\,z(T)\bigr).        \tag{7}
\]
On the right the translated germ has exactly the normalization of (4)–(6). We infer equality on the disk from the bounded Amice series on the left, or use the equality as a germ for all derivatives. In particular when \(c=0\) both sides are bounded Amice series corresponding to measures: at this place \(a/\bar a\in p^k\mathbf Z_p^\times\) and on the right one can compose the original Amice series with \((1+T)^{a/\bar a}-1\). Uniqueness of the Amice transform gives the simultaneous distribution identity
\[
   \left.\mu_{i,p}\right|_{p^k\mathbf Z_p}
     =\bar\pi^{-k}\,[\,(\pi/\bar\pi)^k\,]_*\,\mu_{i,p}.           \tag{8}
\]
Here a bracket denotes pushforward of measures under multiplication by the indicated \(p\)-adic number. In particular on subtracting the \(k=1\) part, for all integral \(n\ge0\),
\[
 \int_{\mathbf Z_p^\times}x^n\,d\mu_{i,p}(x)
       =\bigl(1-\bar\pi^{-1}(\pi/\bar\pi)^n\bigr)
                   \Omega_*^n u_{i,n}.                            \tag{9}
\]
This gives the same factor for both old rows, including the \(n=0\) endpoint and the whole nonunit mass at every level. At the original rank-two row every ball \(p^k\mathbf Z_p\) has zero mass. The formula involves no inversion relation for the original derivative in its single chosen completion.

## Finite multiplicative characters in the two actual orientations

At the opposite connected place use any analogous frame with primitive generator \(P'_k\) and the same algebraic primitive \(\zeta_N\) for Fourier inversion. The complex algebraic numbers attached to either construction are fixed by the coprime-power prescription. Define \(\nu_k\in(\mathbf Z/N)^\times\) by \(Q_{k,1}=[\nu_k]P'_k\). No compatibility across \(k\) is needed for this label. Write \(M_{\pi,i}(\chi)=\sum_{c\in(\mathbf Z/N)^\times}\chi(c)b_{i,k,c}\), and similarly for \(\bar\pi\). For any character primitive of conductor \(N\) the exact algebraic identity is
\[
  M_{\pi,i}(\chi)
      =\bar\pi^{-k}\chi(\nu_k)^{-1}
            \left(\sum_{c\in(\mathbf Z/N)^\times}\chi(c)\zeta_N^c\right)
                           M_{\bar\pi,i}(\chi^{-1}).               \tag{10}
\]
Indeed the right hand value of (5) is \(\sum_b\zeta_N^{\nu_k c b} b'_{i,k,b}\) by inversion of the opposite measure. The inner sum over \(c\) vanishes for \(p\mid b\) by primitivity and otherwise gives the displayed factor times \(\chi(b)^{-1}\). In particular for pure wild characters of exact conductor \(p^k\), \(k\ge2\), the quotient of the two old rows at \((\pi,\chi)\) equals the quotient at \((\bar\pi,\chi^{-1})\) with no calibration. The reference evaluates to a unit at the first place because wild \(\chi\equiv1\) modulo the maximal ideal and its unit-restricted reference mass is a unit. The same applies in the other orientation; algebraic nonzeroness follows in either case.

For completeness, normalize the target by its nonzero sixth coefficient and the reference by its constant. Both old rows can be chosen over \(\mathbf Q\) in the common reduced frame. For the reference it is \(G(4z)\) on the common cover: divide its explicit formula by \(S^{288}\) using the rational four-division function \(\sigma(4z)/\sigma(z)^{16}\) and \(S^2=(x-x(Q_0))\sigma^2\). For the target this is the rational primitive row on the same \(d=288\) frame obtained by [phase recovery for the original two finite functions](../notes/2026-12-08-phase-recovery-for-the-absolute-primitive-central-values-on-the-fixed-cubic-curve.md): its real Hermite variable, argument scaling, and two finite functions are those of the present common cover. The scalar in (3) and the identities (5)–(10) are independent of such a normalization. For \(\sigma\) fixing \(K(\chi)\), the action on \(b_{i,k,c}\) reindexes \(c\) by the opposite CM character, giving exactly the same character factor in both rows. Their quotient is therefore in \(K(\chi)\). Under complex conjugation the reduced values and both division groups are interchanged, and \(\chi\) is inverted; a change of primitive Fourier generators accounts only for another common character factor. Equation (10) shows that the quotient for the rational rows lies in \(K(\chi)^+\). There is one prime of this real subfield over \(p\) for pure wild \(\chi\): in \(K(\chi)=K\mathbf Q(\mu_{p^m})\), \(p\) has two primes, exchanged by conjugation, each totally ramified over its place of \(K\). Complex conjugation acts also on \(K\); its action does not produce inversion in a single ordinary branch with \(K\) held fixed. The preceding identities and Euler factors hold for the original old rows independently of any rational rescaling.

## Simultaneous units of all nonzero cells at the study place

There is a fixed finite Galois extension \(L/\mathbf Q\) containing the coefficients and the zeros and poles of the two nonzero rational functions \(U\mapsto P_i(Q_0+U)\), and all of \(E[2]\). The section divisors in this assertion are on the common, fixed 288-degree cover. Outside a fixed finite set of primes the curve and points spread out over the ring of integers of \(L\), and the rational functions have these horizontal zero and pole divisors and no vertical component. One way to see this is to take the closures of the two principal divisors on a smooth model and discard the finite set of places supporting any remaining vertical part. Thus outside these places evaluation at any point whose reduction misses these finitely many sections has valuation zero.

Let \(f\le [L:\mathbf Q]\) be the residue degree of a chosen prime of \(L\) over \(p\). The reduced zeros and poles are defined over \(\mathbf F_{p^f}\). At the physical place where \((\pi)\) is connected, reduction on \(E[\bar a]\) is injective since this group scheme is étale on the good model. If \(c\ne0\bmod N\), the reduction of \(Q_{k,c}\) therefore has nontrivial \(p\)-power order, even when the label is imprimitive. In particular it misses all of those sections as soon as
\[
                         p\nmid \# E(\mathbf F_{p^f}).              \tag{11}
\]
The reduced theta trivializer \(S_{\bar{\mathfrak p}}(Q_{k,c})^d\) is a unit at the **physical** place too: use the normalized \(r_N\) intersection formula and the prime-to-\(p\) half-period \(Q_0\), regardless of which complex algebraic embedding defined the value by the two powers. Finally \(\bar a\) is a unit there. Equation (5) now proves \(v_{\mathfrak p}(b_{i,k,c})=0\) for both \(i\), all \(k\), and every \(c\ne0\bmod p^k\). The same proof works after interchanging the two places, on the same set of rational primes. At the zero label \(b_{1,k,0}=0\) and \(b_{0,k,0}=\bar\pi^{-k}s_0(0)\) by (5), exactly.

In fact (11) fails for at most \(O_L(\sqrt X)\) split study primes \(p\le X\), even without completely splitting \(L\). Let \(t=t_p=p+1-\#E(\mathbf F_p)\); the Frobenius recurrence for the two roots of \(x^2-tx+p\) gives \(\#E(\mathbf F_{p^f})\equiv1-t^f\bmod p\). For \(|t|\le2\sqrt X,\ t\ne1,-1\), the nonzero integer \(\prod_{j=1}^{[L:\mathbf Q]}(t^j-1)\) has size \(O_L((1+\sqrt X)^{O_L(1)})\). It has \(O_L(1)\) prime divisors above \(\sqrt X\). Sum over \(O(\sqrt X)\) possible integers \(t\), and count the primes below \(\sqrt X\) trivially. For \(t=\pm1\) use the CM Frobenius on \(E\): at a split good prime it is an algebraic integer in \(\mathcal O_K\) of trace \(t\) and norm \(p\). Thus \(4p=t^2+3b^2\) for an integer \(b\), which permits only \(O(\sqrt X)\) further primes. This proves the claimed bound and gives relative density one on the positive-density ray used above.

One also has an exact constraint on the distinct residual values of the two rows at a given level. Where the reference does not vanish, (5) gives
\[
       b_{1,k,c}/b_{0,k,c}=(P_1/P_0)(Q_0+Q_{k,c}).
\]
The fixed map on the right is nonconstant by the two different origin values and the nonzero target section. Its degree \(d'\) is at most 288, since it is the ratio of two sections of this degree. After discarding finitely many further primes its reduction is nonconstant of the same degree (extend the reduced map of smooth projective curves to good models and discard the finite resultant locus). Hence on the preceding set of primes at least \(\lceil\varphi(p^k)/d'\rceil\) distinct **residues** occur among the primitive physical cells at level \(k\). This uses the actual distinct étale points and a fixed fiber bound; it does not require transitivity of a chosen local Frobenius on the labels. The same proof gives simultaneous avoidance of any fixed finite set of nonexceptional algebraic target ratios at all nonzero labels after adjoining their fibers to \(L\) and repeating (11).

The physical criterion remains the nonvanishing of \(\int_{\mathbf Z_p^\times}\log_p\langle x\rangle\,d\mu_{1,p}\). Equations (5), (8), and (10) identify the exact opposite-ray values, the complete additive nonunit contribution, and the same Gauss factor for both rows. They do not bound the order of this zero at the original place as \(p\) varies.

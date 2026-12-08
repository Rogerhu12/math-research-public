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


## 同号补篇：原角向测度的剩余独立性及定中心原函数

**状态：已证明（以下中间结论）；主目标仍未完成。** 完整源稿提交 `12ab211a626df26a5ad9fdf8307e747e9b57c17b`，blob `8e06430327f50b01e4bfd053e12bb32e5a40d877`。补篇证明原两行在每个相容角分量的模 p 剩余独立性，以及固定二次域中的整性判据；不以 μ=0 或复处上界代替中央首导数非零。

# Residual independence and centered primitives of the two physical theta measures

We use the [exact duality on the opposite ray](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md), with the common degree \(d=288\), \(K=\mathbf Q(\sqrt{-3})\), \(E:y^2=x^3+1\), and actual sections \(s_1,s_0\) of the rank-two and rank-zero curves. Choose their rational frames, normalized by the sixth jet and the constant respectively. Let \(p=\pi\bar\pi\) belong to the fixed completely split ray of that proof, and put \(V=[\bar\pi]\) on the special fiber at the \((\pi)\) place. It is étale of degree \(p\). Discard finitely many fixed primes of bad reduction of the two sections or their ratio. We use the natural multiplicative measure coordinate \(\gamma=1+p,\ T=[\gamma]-1\), with the principal unit part \(\langle x\rangle\), for all assertions about rational functions in \(T\).

We first prove that in each compatible angular component the two measures have nonzero reductions which are linearly independent over \(\overline{\mathbf F}_p(T)\). This applies to the complete, individually specified measures. For comparison, the [previous one-prime \(\mu\)-invariant calculation](../notes/2026-11-12-coleman-mu-lambda-attempt.md) used the CM main conjecture for a Gaussian elliptic unit. Here the argument uses the theta multiplication law on the étale tower and distinct polarizations. We then give fixed-quadratic-field formulas for the first primitive on the physical rank-two component. Dividing by the augmentation parameter and vanishing of its new constant are separate operations.

## A difference equation for each division value

Put \(k_0=\overline{\mathbf F}_p\) and \({\cal H}=E[\bar\pi^\infty](k_0)\), a group isomorphic to \(\mathbf Q_p/\mathbf Z_p\). The ordinary reduction identifies the étale characteristic-zero points with this group, compatibly with the CM action. Write \(b(P)\) for the reduction, at the physical place \((\pi)\), of the rigidified opposite \(S_{\bar{\mathfrak p}}(P)^d\) from the duality note. Its definition is independent of finite level by the normalized two-power formula there, or by using the unique \(p\)-power root of the normalized division ratio after reduction. It is nonzero at every \(P\in{\cal H}\): the zero half-period has order two and the intersection calculation has valuation zero at \(p>3\). There is an exact equation
\[
           b(VP)=r(P)\,b(P)^p,\qquad
        \operatorname{div}(r)= V^* Z-pZ,\qquad Z=d[Q_0].
                                                               \tag{1}
\]
Indeed take \(r\) to be the reduction of \(S(\bar\pi z)^d/S(z)^{dp}\). It is a rational function with value one at the origin. In good reduction both horizontal divisors miss the origin, so the normalization fixes its vertical correction at zero. The two-power construction, or ordinary connected evaluation at the opposite place in characteristic zero followed by algebraic reduction at the physical place, gives (1). The true reduced sections on this group are \(b(P)P_i(Q_0+P)\).

For a finite list of slopes \(w_i\in\mathbf Z_p^\times\), let \(A\) be the reduced Zariski closure of \(P\mapsto([w_i]P)_i\), \(P\in{\cal H}\), in \(E^h\). This notation for profinite scalar multiplication only uses multiplication on the abstract group \({\cal H}\). The closure is a subgroup because the sum and inversion are morphisms. The image in its finite component group is zero by divisibility of \({\cal H}\). Thus \(A\) is an abelian variety. Write \(l_i:A\to E\) for coordinate projection. Each is onto. The diagonal \(V\) preserves the dense subgroup and maps it onto itself. Its restriction to \(A\) is a finite étale isogeny: its kernel is a subgroup scheme of the étale kernel on \(E^h\).

Let \(L=k_0(A)^{\mathrm{perf}}\), viewed as functions on the dense subgroup outside proper algebraic closed subsets, taking unique \(p\)-power roots in \(k_0\). Rational functions enter this ring injectively and it is a vector space module over \(L\) (identify functions which agree on the subgroup outside a proper closed subset). If the numerical classes \(l_i^*Z\) are pairwise distinct, the functions \(P\mapsto b(l_i(P))\) are linearly independent over \(L\). In proof take a relation of minimal support; a one-term relation is impossible since \(b\) has no zero. Pull back the relation by \(V\), use (1), and take \(p\)-th roots in \(k_0\) point by point. This is another relation with the same support. The regular domains still meet the dense subgroup densely, as finite surjective pullback preserves properness. After scaling one coefficient to cancel, minimality shows the two coefficient lists are proportional. For two distinct indices \(i,j\), some \(h\in L^\times\) therefore satisfies
\[
           (V^*h)/h^p=(r\circ l_j)/(r\circ l_i).
\]
Taking divisors and using (1) gives
\[
      (V^*-p)\{\operatorname{div}h+l_i^*Z-l_j^*Z\}=0.           \tag{2}
\]
Here the divisor of a function in the perfection is the usual divisor with bounded \(p\)-power denominators. The kernel of \(V^*-p\) on this divisor group is zero. For any finite nonzero divisor the largest absolute component multiplicity is preserved by the pullback of a finite étale surjection, whereas multiplication by \(p\) strictly increases it. Clearing denominators in (2) would thus make \(l_i^*Z,l_j^*Z\) numerically equal. This proves independence.

## Ordinary angular measures and their full ratio modulo \(p\)

For a fixed tame angular character \(\theta\) of \(\mathbf Z_p^\times\), multiply the measures on units by \(\theta(x)\), then push onto \(\Gamma=1+p\mathbf Z_p\) using \(x\mapsto \langle x\rangle\). Denote the two integral measure series by \(H_{1,\theta}, H_{0,\theta}\). The complete old rows are \(\mu_6\)-invariant, in the actual degree-288 frame, by their unary construction (all coefficients outside \(6\mathbf Z\) vanish). The corresponding rigidified values on the étale points also have this invariance by the reduced translation formula and \(|u|=1\). Components with \(\theta|_{\mu_6}\ne1\) vanish. For each \(\theta|_{\mu_6}=1\), we claim
\[
  \overline H_{1,\theta},\ \overline H_{0,\theta}
                 \quad\hbox{are linearly independent over }k_0(T). \tag{3}
\]
Bars here indicate coefficientwise reduction at the physical place.

A polynomial relation after clearing denominators would be a finite linear combination of the multiplicative translates \([\gamma]^jH_{i,\theta}\), since \(T=[\gamma]-1\). Evaluating at every finite principal-unit cell gives the same relation on the whole of \({\cal H}\setminus\{O\}\): every point of exact order \(p^k\) occurs as a primitive label at its level. Concretely, the duality formula contributes a common nonzero \(\bar\pi^{-k}\) and the angular sum has terms
\[
        \overline{\theta(u)}\, b([u\gamma^{-j}]P)\,
                  \overline P_i(Q_0+[u\gamma^{-j}]P),
                      \qquad u\in\mu_{p-1}/\mu_6 .
\]
The six omitted repeats give the nonzero factor 6. For a general primitive label one may multiply all terms of the same relation by its common Teichmüller factor. This is valid because \(\theta\) is fixed and \(\gamma\) is principal. The orientations of \(Q_{k,1}\) may change with \(k\) without affecting this assertion at all points of order \(p^k\).

The slopes in this display have distinct numerical pullback classes. For the same \(u\) with distinct \(j\)'s, multiply the two maps by suitable powers of the rational integer \(1+p\) to make them equal; equality on the subgroup gives equality of morphisms. At least one of the nontrivial integer powers has isogeny degree greater than one, so the numerical classes differ. For distinct classes of \(u\), their kernels cannot have the same connected part. Otherwise both would factor up to isogeny through a common elliptic quotient of \(A\), and would be proportional by an element of \(\operatorname{End}^0(E)=K\) (the reduction is ordinary and has full CM by \(\mathcal O_K\)). Evaluating on the dense subgroup would put the quotient of the two \(u\)'s in the étale \(p\)-adic embedding of \(K\), after removing the rational powers of \(\gamma\). A root of unity in \(K\) belongs to \(\mu_6\), contradiction. Restricting to the connected kernel of one projection then gives numerical degree zero for that projection and a nonzero nef class for the other. The two pullbacks of \(Z\) differ.

Apply (2) to these slopes. For each \(j\) the coefficient of its rigidifier must be zero as a rational function on \(A\). The two remaining old functions at this projection are linearly independent over \(k_0\), since the reduced \(P_1/P_0\) is a nonconstant map and the projection is surjective. Thus both polynomial coefficients at each \(j\) vanish. This proves (3). In particular each of these original angular measures has a unit coefficient. For the trivial tame component the rank-zero constant is a unit, and its quotient with the rank-two row is an integral series with nonrational reduction in the specified natural \(\Gamma\)-coordinate. No uniform bound on the index of its first unit coefficient has been used.

The same argument specifies what a finite theta model of an Iwasawa primitive would require. For example no finite Laurent polynomial in integer \(\gamma\)-translates of these two theta rows represents a primitive of \(H_{1,1}\) with nonzero reference coefficient. Indeed multiplication by \([\gamma]-1\) would give a forbidden relation in (3); if only target translates were allowed, the resulting polynomial would have to invert \([\gamma]-1\). This already applies to the first primitive whose existence as a bounded measure follows simply from zero mass. Residual nonrationality alone does not exclude two augmentation factors.

## The fixed quadratic coefficient field and the centered primitive

We now take the trivial tame component. At level \(k\ge1\) let \(L=p^{k-1}\) and \(\Gamma_k=\langle\gamma\rangle/\langle\gamma^L\rangle\). Write \(U_{i,k}=\sum_j h_{i,k,j}[\gamma]^j\) for the unit-restricted pushforward. Finite Fourier evaluation at any character \(\chi\) of \(\Gamma_k\) gives the \(M_{\pi,i}(\chi)\) of the duality note, including characters of smaller conductor via distribution. All \(M_{\pi,0}(\chi)\) are units at the physical place since the constant is a unit and \(\chi\) has \(p\)-power order. There is therefore a quotient \(R_k=U_{1,k}/U_{0,k}\) already in the finite characteristic-zero group algebra, as well as \(R=H_{1,1}/H_{0,1}\) in the physical integral Iwasawa algebra. We have \(\operatorname{aug}R_k=0\). The first derivative of \(R\) is zero exactly when that of the original rank-two row is zero.

In fact \(R_k\) belongs to \(K[\Gamma_k]\). Every Galois element over \(K\) acts on the actual additive cells by simultaneous multiplication of the unit label, by the determinant reindexing in the two-measure note. The two pushed-forward group elements therefore both acquire the same group translation which cancels in their quotient. Write \(\iota\) for inversion on \(\Gamma_k\), \(\mathrm c\) for complex conjugation of coefficients. By the duality note (10) the evaluation \(R_k(\chi)\) is real as an algebraic number in the chosen complex embedding. This includes the zero augmentation. Finite Fourier inversion gives
\[
                            \mathrm c R_k=\iota R_k .              \tag{4}
\]
This is a statement about all coefficients in their fixed quadratic field; it does not identify the two \(p\)-adic embeddings of \(K\).

For \(v\) prime to \(p\) write \(\eta=\gamma^v\), any generator of \(\Gamma_k\). In characteristic zero, on the augmentation-zero subspace multiplication by \(\eta-1\) is invertible. If \(R_k=\sum_j r_j\eta^j\), its unique mean-zero primitive \(G_k^\circ=\sum_j g_j^\circ\eta^j\) is given by
\[
 g^\circ_{L-1}=-L^{-1}\sum_{j=0}^{L-1}j r_j,\qquad
 g^\circ_j=g^\circ_{L-1}-\sum_{a=0}^j r_a,\qquad
 \mathrm c G^\circ_k=-\eta^{-1}\iota G^\circ_k .                 \tag{5}
\]
The first two formulas solve \(r_j=g_{j-1}-g_j\) and impose zero sum. The last follows by applying (4) and \(\iota(\eta-1)=-\eta^{-1}(\eta-1)\). The fractions are in \(K\). The actual bounded primitive \(G^{(v)}=R/(\gamma^v-1)\) exists integrally even if \(R'(0)\ne0\): \((\gamma^v-1)/(\gamma-1)\) is an Iwasawa unit of augmentation \(v\). Hence the difference between its finite image and the centered one is the constant vector with all coefficients \(R'(0)/(vL)\). In particular a zero derivative is equivalent to integrality of every centered coefficient at the physical place for all \(k\); (5) then supplies the opposite place as well. If the derivative is nonzero, for every sufficiently large \(k\) and every \(j,v\),
\[
                v_\pi(g^\circ_j)=v_p(R'(0))-(k-1).               \tag{6}
\]
This holds even when the choice of \(v\) varies with \(k\). The argument only needs the true primitive to have integral coefficients, which is uniform in \(p\)-unit \(v\).

## A denominator-free reference comparison at all primes away from \(p\)

Use instead the product
\[
     W=H_{1,1}\,\iota H_{0,1},\qquad
     W_k=U_{1,k}\,\iota U_{0,k}\in K[\Gamma_k].                   \tag{7}
\]
Here the group translations under \(\mathrm{Gal}(\overline K/K)\) cancel with opposite exponents. Again \(W(0)=0,\ W'(0)=H_{0,1}(0)H_{1,1}'(0)\), with \(H_{0,1}(0)\) a unit. All of (5)'s partial-sum calculation and (6)'s derivative dichotomy apply with \(W\) in place of \(R\), using \(W'(0)\). The conjugation in (5) for the quotient is replaced by a separate scalar on each conductor for this product. This replacement removes the potentially varying tame denominators from inversion of the reference circulant.

For \(k\ge2\) let \(W_k^{\rm new}=W_k-p^{-1}\mathrm{Inf}(W_{k-1})\), where inflation repeats each coefficient at all \(p\) lifts. Its character evaluations agree with \(W_k\) at exact conductor \(p^k\) and vanish on the remaining characters. Multiplying (10) of the duality note at \(\chi\) and \(\chi^{-1}\) cancels \(\nu_k\); the product of their two Gauss sums is \(p^k\), because the pure wild characters are even. Complex conjugation of the two sets of ordinary finite vectors interchanges the places. The generator change for the opposite formal-group frame gives a common shift on each \(U_{i,k}\), which disappears in (7). It follows that
\[
    W_k^{\rm new}=(\pi/\bar\pi)^k\,\iota\,\mathrm c W_k^{\rm new}.
                                                                    \tag{8}
\]
For instance, on a primitive \(\chi\) the right side is \((\pi/\bar\pi)^k M_{\bar\pi,1}(\chi^{-1})M_{\bar\pi,0}(\chi)\), which is exactly the left side. At level one \(W_1=0\).

Let \(J_k^{(v)}\) be the mean-zero primitive of \(W_k\) with respect to \(\eta-1\), and \(J_k^{(v),\mathrm{new}}\) its new conductor part. Since the true bounded primitive \(W/(\gamma^v-1)\) has image differing from \(J_k^{(v)}\) by a constant multiple of the norm vector, it has precisely the same new part. The physical valuations of that new part are at least \(-1\), from subtraction of one \(p^{-1}\)-inflation of integral coefficients. Equation (8), applied on the invertible new subspace, gives
\[
         \mathrm c(\bar\pi^k J_k^{(v),\mathrm{new}})
                    =-\eta^{-1}\iota(\bar\pi^kJ_k^{(v),\mathrm{new}}).
                                                                    \tag{9}
\]
Consequently the opposite valuations of \(J_k^{(v),\mathrm{new}}\) are at least \(-k-1\), independently of \(v\) and of the central derivative. By successive inflation, the contribution to \(J_k^{(v)}\) of the \(m\)-th shell is repeated with factor \(p^{m-k}\); on lower levels \(\eta\) is the reduction of the chosen generator. Thus
\[
                   v_{\bar\pi}((J_k^{(v)})_j)\ \ge -k-1.          \tag{10}
\]
This is an upper bound on the loss over the opposite prime, not an assumed bound on a denominator of a central \(L\)-value.

Choose a fixed integer \(D_*\) clearing the denominators of the individual \(\bar\pi^k b_{i,k,a}\) at every finite place, from the duality note. For all study primes prime to this integer, \(D_*^2W_k\) is integral outside \(p\); centering, partial sums, and projection to a conductor can divide there only by \(p\)-powers. Equations (5), (6), and (10) now give the exact criterion
\[
   H_{1,1}'(0)=0
    \quad\Longleftrightarrow\quad
    D_*^2\bar\pi^{k+1}J_k^{(v)}\in\mathcal O_K[\Gamma_k]
                         \quad\hbox{at all levels } k\ge2.         \tag{11}
\]
Any sequence of choices \(v=v_k\in(\mathbf Z/L)^\times\) works, including positive least representatives. In the nonzero case all coefficients at the physical place lose exactly the number of digits in (6) in large levels. The complex-conjugate direction in (9) is essential in the opposite bound. This criterion involves neither an unspecified growing coefficient field nor division by the norm of the changing rank-zero toric values.

There is also a uniform archimedean bound after choosing generators. By the complete cell identity and the compact metric there is a fixed \(C\) such that
\[
 |h_{i,k,j}|\le C(p-1)/\sqrt{p^k},\qquad
             \sum_j|h_{i,k,j}|^2\le C^2(p-1)^2/p .
\]
Unnormalized finite Fourier transform and Cauchy--Schwarz therefore give \(L^{-1}\sum_\chi|\widehat W_k(\chi)|\le C^2(p-1)^2/p\), where the two factors in (7) pair opposite characters. For fixed nontrivial \(\chi\), of order \(p^m\), averaging over unit \(v\bmod L\) makes \(\chi(\eta)\) range uniformly over primitive \(p^m\)-th roots of unity. Their mean value of \(1/|1-\chi(\eta)|\) is \(O(1+\log L)\), by pairing opposite angles and using \(\sin(\pi j/p^m)\gg j/p^m\) for \(j\le p^m/2\). In Fourier inversion the centered primitive has no trivial character and its other coefficients divide by \(\chi(\eta)-1\). The triangle inequality thus bounds the average, over \(v\), of its largest coefficient:
\[
              \mathbb E_v\max_j |(J_k^{(v)})_j|
                      \ll C^2 p(1+\log L).                         \tag{12}
\]
At least half the generators satisfy twice this bound. This controls the actual algebraic primitives in (11) at the complex place as well. The extra factor \(|\bar\pi^{k+1}|=p^{(k+1)/2}\) in their integral scale still permits nonzero algebraic integers of this size. Neither (12) nor finite-translate independence by itself contradicts a zero first derivative on infinitely many study primes.


## 同号补篇：保留原两行的双变量截面及全分布

**状态：已证明（下列中间结论）；主目标未完成。** 原稿提交998dae46c7ef7a2675027296f7bc58dd63e3a65e，blob6901fc2a88cd04dac2807583b8a85f78fe66c222。以下保留全证明；双变量分布没有产生独立的非零强迫项。

# The divided difference of the two original theta sections and its ordinary distribution

Use the fixed curve \(E:y^2=x^3+1\), the invariant differential \(\omega=dx/(2y)=dz\), and the Weierstrass sigma function for its period lattice \(\Lambda\). Put \(d=72\). On the smaller common frame take the two sections
\[
 g_i(z)=\sigma(z)^d P_i(x(z)^3),\qquad r=g_1/g_0.
\]
The polynomials, including the common old normalizations and the physical pullback by \([2]\), are specified in [the complete polynomial comparison and its six-kernel supplement](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). In these coordinates \(g_0(0)=1\), \(g_1(z)=7z^6+O(z^{12})\). The simpler formula for the normalized individual factors is in [the six-kernel supplement](../notes/2026-12-08-the-six-cm-kernels-of-the-complete-rank-two-section-and-the-norm-of-the-physical-cell-ratios.md). All valuations and ordinary measures below are for sufficiently large primes in the stated ray. A fixed nonzero normalization on either row rescales the corresponding conclusion.

## A fixed section on the product

Every pole of \(r\) is simple. Indeed the zeros of \(g_0\) are the preimages under \([2]\) of the distinct primitive four-torsion zeros of \(G\) and its six zeros in \(E[3]\setminus E[\sqrt{-3}]\). These two sets are disjoint and all preimages are simple in characteristic zero. Cancellation with \(g_1\) can remove poles. Let \(\mathcal B\) be the remaining poles, all of them nonzero old torsion points. Write \(a_T=\operatorname{res}_{T}(r\omega)\). They belong to one fixed number field and \(\sum_{T\in\mathcal B}a_T=0\).

For \(T\in\mathcal B\) choose a complex logarithm with the same notation. Put
\[
 K_T(z,w)=
 \frac{\sigma(z+w-T)\sigma(-T)}
      {\sigma(z-T)\sigma(w-T)} .
\]
Changing the lift of \(T\) cancels by the sigma transformation rule. As a function of the two *displayed* arguments this is a section of the Poincaré line: translation of \(z\) by a period \(\lambda\) gives the multiplier \(\exp(\eta(\lambda)w)\), and the analogous multiplier for \(w\) is \(\exp(\eta(\lambda)z)\). In the present equianharmonic normalization \(\eta(\lambda)=\bar\lambda/A\) with \(A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\). On either axis \(K_T=1\). Its first \(w\)-derivative on the axis is \(\zeta(z-T)-\zeta(-T)\).

To sum all marks with their actual residues, fix generic \(z,w\) and regard \(t\mapsto K_t(z,w)\) as an elliptic function. Its two poles are \(z,w\), with residues \(+\sigma(z)\sigma(w)/\sigma(w-z)\) and its negative, respectively. Applying the residue theorem to \(r(t)K_t(z,w)\,dt\) and continuing the resulting identity gives
\[
 \sum_T a_T K_T(z,w)=\big(r(w)-r(z)\big)
                       \frac{\sigma(z)\sigma(w)}{\sigma(w-z)} .
\]
Thus the following section keeps both original rows:
\[
 H(z,w)=g_0(z)g_0(w)\sum_T a_T K_T(z,w)
  =\frac{\sigma(z)\sigma(w)}{\sigma(w-z)}
       \big(g_0(z)g_1(w)-g_1(z)g_0(w)\big).                 \tag{1}
\]
The simple polar factor on the diagonal cancels with the alternating numerator. All poles of the individual translated terms cancel there or against the factors \(g_0\) at the fixed old marks. The resulting section is symmetric. Its polarization has matrix \(\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)\). The sign on simultaneous lattice translates is the one furnished by the Poincaré prime form; it need not be trivial on the full product lattice. Its evaluations and normal derivatives include
\[
 H(z,0)=H(0,w)=0,\qquad H_w(z,0)=g_1(z),\quad H_z(0,w)=g_1(w),
 \quad H(z,z)=\sigma(z)^2(g_0g_1'-g_1g_0')(z).
                                                               \tag{2}
\]
The principal parts at the poles, the exterior difference of the two sections and the cubical prime form give the construction over the fixed algebraic model. For the local arithmetic assertions it suffices that (1) is a characteristic-zero power series in the fixed de Rham chart with algebraic coefficients; the sigma differential equations verify this directly.

There is a distinction between (1) and a deformation that balances two marks before taking the sum. For distinct \(T,S\) in \(\mathcal B\) move the two simple zeros oppositely and normalize at \(z=0\). The factor multiplying \(g_0(z)\) is
\[
 Q_{TS}=
 \frac{\sigma(z-T+w)\sigma(z-S-w)\sigma(-T)\sigma(-S)}
      {\sigma(z-T)\sigma(z-S)\sigma(-T+w)\sigma(-S-w)} .
\]
This is an elliptic function in each variable. As a function of \(z\) it belongs to the two-dimensional space with simple poles allowed only at \(T,S\). Put
\[
 A_{TS}(z)=\zeta(z-T)-\zeta(z-S)-\zeta(-T)+\zeta(-S).
\]
Since \(Q_{TS}(0,w)=1\), comparing the residue at \(T\) gives exactly
\[
 Q_{TS}=1+A_{TS}(z) B_{TS}(w),\qquad
 B_{TS}(w)=\frac{\sigma(w)\sigma(T-S-w)\sigma(-T)\sigma(-S)}
                  {\sigma(T-S)\sigma(-T+w)\sigma(-S-w)} .
\]
Here \(B_{TS}(0)=0,\ B_{TS}'(0)=1\). This separates the two variables in the balanced construction; the cross term in the polarization of (1) survives summing the individual one-mark sections.

## The original first mixed moment

At a good ordinary split \(p\), take the original formal group map \(\beta:\widehat{\mathbf G}_m\to\widehat E\) with \(\beta^*\omega=\Omega_*dT/(1+T)\). Thus its logarithm coordinate is \(z=\Omega_*\log(1+T)\) as a germ. In formulas with two variables use the same map on both. The genuine physical rows in [the opposite-division Fourier identity](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md) are \(g_i([2]\beta(T))\) with their fixed old calibrations. Write \(\mu_i\) for the corresponding bounded measures in the calibrations above.

The integral ordinary sigma in this frame is the Mazur–Tate sigma: the ordinary unit-root complement agrees with the reduced CM splitting, whose holomorphic correction vanishes by the order-three automorphism. Its Néron-normalized series has unit linear coefficient in the formal parameter. Equivalently this is the normalization already used to construct \(\mu_i\). For an explicit local proof that (1) gives a bounded two-variable Amice transform, substitute \(z=[2]\beta(X),\ w=[2]\beta(Y)\). The formal substitution \(\sigma(w-z)\) factors as \(Y-X\) times a unit of the completed integral power series ring, since \(w-z\) is the formal elliptic difference, \([2]\) is invertible and the Néron differential frame is a unit. The numerator difference in (1) is integral and vanishes identically modulo \(Y-X\). Division therefore stays integral. The two factors \(\sigma(z),\sigma(w)\) are integral. Fixed scalar denominators are excluded once. Denote the resulting bounded measure on \(\mathbf Z_p^2\) by \(\nu\). Symmetry and (2) give identities of bounded one-variable measures and their moments:
\[
   \int_{\mathbf Z_p}d_y\nu(x,y)=0,\qquad
   \int_{\mathbf Z_p}y\,d_y\nu(x,y)=2\Omega_*\,d\mu_1(x).
\]
In particular for \(\ell(x)=\log_p\langle x\rangle\) on units,
\[
  \int_{\mathbf Z_p^\times}\ell(x)d\mu_1(x)
     =\frac{1}{2\Omega_*}
       \int_{\mathbf Z_p^\times\times\mathbf Z_p}
                          \ell(x)y\,d\nu(x,y).                    \tag{3}
\]
Both the indicator on \(x\) and the unrestricted \(y\)-variable matter. Interchanging \(x\) and \(y\) gives the same number by symmetry.

## The full two-axis distribution in an explicit common ray

We first supply the ordinary scalar for any even one-dimensional degree \(m>0\). Take \(\pi,\bar\pi\equiv1\bmod 6m\), \(a=\pi^k,\ \bar a=\bar\pi^k,\ N=p^k\). The connected place is \((\pi)\). For the even degree-\(m\) line with trivial semicharacter and reduced multipliers, the Heisenberg trace
\(\sum_{v\in E[a]}T_v^{mN}s(\bar a z)=c_m s(a z)\)
has the same scalar for all sections. The proof in the opposite-division Fourier identity up through its norm calculation works for \(m\) even: the old Heisenberg commutant is scalar, the opposite cyclic characters are orthogonal, and \(|c_m|^2=N\). Testing with \(S_T^m\) for a nonzero half period \(T\), the coprime-power rigidification of the complete torsion sum gives \(c_m\in K\). Its valuation at \((\pi)\) is at least \(k\) by the integral zero additive cell; its individual terms outside 2 are integral by the fixed half-period intersection formula. The inert prime 2 is harmless in the norm. Thus \(c_m/a\in\mu_6\).

Two auxiliary sections determine the phase when \(3\nmid m\). The invariant section \(x(z)^{m/2}\sigma(z)^m\) has value one at zero, with all zeros at nonzero three-division. At places over 2 its reduced algebraic values on \(E[a]\) are integral. In detail the normalized multiplication function of \([N]\) for this section is one at \(O\); after potentially good reduction its old zeros are disjoint from \(O\) and from the nonzero prime-to-2 points of \(E[a]\). Evaluating the multiplication function at \(O\) fixes its vertical correction to zero and evaluating at the torsion points gives the assertion by taking the \(N^2\)-th powers. The six-element nonzero orbits have equal reduced values, so \(c_m\equiv1\bmod2\). This leaves only the signs in \(c_m/a\). At places over 3 the half-period test \(S_T^m\) is integral by the same argument with the prime-to-3 old half-period. Cubing the summands gives exactly the summands of \(S_T^{3m}\) in the new trace, including the cubed metric factor. Hence \(c_m^3\equiv c_{3m}\bmod3\). At degree \(3m\) the test \((-y\sigma^3)^m\) has value one, is invariant under all six units and has its zeros at the nonzero two-division points. The same orbit argument at 3 gives \(c_{3m}\equiv1\bmod3\). We used \(\pi\equiv1\bmod6m\) for the Heisenberg commutant through degree \(3m\). Consequently the remaining sign is plus and \(c_m=a\).

For (1) take the further fixed ray enforcing the foregoing congruences for \(m_+=2(d+1)=146,\ m_-=2(d-1)=142\), as well as the original level. The isogeny \(J(u,v)=(u+v,u-v)\) pulls the polarization to the product of these even degrees. Its pulled-back semicharacter is trivial: the cross sign is \((-1)^{\langle\lambda+\eta,\lambda-\eta\rangle}=1\), using the integral lattice alternating pairing. The kernel of \(J\) has order four, prime to \(p\); thus both connected and opposite \(p^k\)-subgroups are carried bijectively to themselves. The proved trace for \(m_+\) and \(m_-\) applies to every finite sum of exterior sections, and therefore to \(J^*H\). Pullback commutes with the reduced translations when the corresponding polarizations are used. Period phases may equivalently be handled by using even lifts of all odd-primary torsion points, which make the semicharacter trivial on each chosen isotropic component. Injectivity of pullback gives the full two-axis scalar \(a^2\) for \(H\). Equivalently one may first perform the following disk identity on the separated \(J\)-coordinates, where it is the product of the two one-variable identities, then make the invertible \(\mathbf Z_p\)-linear change of both Amice variables. The simultaneous \([2]\) of the physical frame likewise preserves the scalar disk and commutes with its dilation.

With \(\lambda_k=(\pi/\bar\pi)^k\), the integral identity is
\[
 \left.\nu\right|_{p^k\mathbf Z_p\times p^k\mathbf Z_p}
    =\bar\pi^{-2k}[(x,y)\mapsto(\lambda_k x,\lambda_k y)]_*\nu.   \tag{4}
\]
This states a simultaneous disk restriction. At a one-axis translate, differentiating a Poincaré factor in the \(w\)-direction would multiply the value \(H(z+v,0)\), which vanishes identically for every \(v\). Any \(w\)-linear shear of the first coordinate similarly multiplies \(H_z(z+v,0)=0\). Thus restriction of the first normal derivative to a first-axis Fourier trace gives the trace of \(g_1\) itself. This also follows immediately by first applying the identity of marginal measures preceding (3).

Finally interpret \(\ell\) on a single shell by removing the power of \(p\) from its argument. For each \(k\), the coefficient of \(k\log_p(\pi/\bar\pi)\) obtained by differentiating the scalar dilation on the image of \(\mathbf Z_p^\times\times\mathbf Z_p\) in (4) is proportional to
\[
 \int_{\mathbf Z_p^\times\times\mathbf Z_p}y\,d\nu
       =2\Omega_*\,\mu_1(\mathbf Z_p^\times)=0.
\]
The last equality uses the original one-axis Euler identity and \(g_1(0)=0\). This computation avoids integration of an unbounded weight at the origin. The nonzero logarithm furnished by the norm of an individual elliptic-unit product has a different mass: that norm gives \(\prod_{0\ne Q\in E[\bar a]}\rho(Q)=\bar a^{144}\) by comparing the leading terms at \(O\); dividing successive layers gives \(\bar\pi^{144}\) at every primitive layer. Formula (3) retains the original reference and logarithm of the multiplicative label. The divided difference and its exact distribution leave its nonvanishing at infinitely many ordinary study primes open.


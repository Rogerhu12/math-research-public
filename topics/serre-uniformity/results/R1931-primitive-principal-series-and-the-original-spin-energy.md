# R1931应用补充：原极点的本原主系列全轨与同阶spin反向能量

本页是[R1931母稿](R1931-original-three-torsion-cover-and-full-height.md)及[原spin的素数层反向测试](R1931-prime-level-reverse-test-for-the-original-spin.md)的应用补充。原非立方 \(J\) 必须有真分母极点；全轨正向结论在所写显式数值条件下成立。反向能量式另外要求原spin在 \(p\) 经允许二扭后未分歧。密度结论所计的是主系列系统，不能扩成全部超尖系统，也不是密度一素数已经被排除。

Let \(p>37\) be an exceptional prime of a non-CM \(E/\mathbf Q\). Let \(J=m/n\) be a noncube in lowest terms, \(n>1\). Write \(D=(p-1)/2\), \(H=\mathbf F_p^\times/\{\pm1\}\), \(s=2^{\omega(D)}\), and take any prime \(q\mid n\). This note concerns the true standard representation \(T=\mathbf Q[\mathbf P(E[3])]^{\rm aug}\) and \(\delta=\chi_{-3}\). A character of exact order \(D\) on \(H\) is called primitive here, irrespective of its prime conductor as a Dirichlet character.

Suppose
\[
                 p/2^{2s}> 5s(\sqrt p+1).                         \tag{1}
\]
For **every** weight-two, trivial-character, level-\(p^2\) system \(g\) of primitive even principal-series type, the true four 3-neighbors give a \(T\) in its Mordell–Weil representation, and
\[
                    L(g\delta,1)L(gT,1)=0.                       \tag{2}
\]
Condition (1) holds for a set of primes of density one. The same physical assertion holds under the explicit condition (1) individually, with no hypothesis on the size of \(n\) or the rank of \(A_g\).

There is a converse test on the **same orbit**. Suppose the true octahedral weight-one spin form \(h\) attached to \(E[3]\), after an allowed quadratic twist, is unramified at \(p\). Form any symmetric holomorphic biform in the two copies of \(h\) with diagonal \(\mathrm{GL}_2(\widehat{\mathbf Z})\)-invariants away from \(p\), and the spherical vectors at \(p\). In an actual cusp frame of tame width \(N\) prime to \(p\), let \(c_m\), \(m\in\mathbf F_p\), be its folded coefficient row of total Fourier index \(k\), \(p\nmid k\), as specified below. Put
\[
        E_k=\sum_{m\ne 0,k}|c_m|^2,\qquad L_k=\sum_{m\ne0,k}|c_m|.
\]
For the exceptional \(E\) under (1), every such row satisfies
\[
        p E_k\ \ll\  (s\sqrt p+s^2)L_k^2.                        \tag{3}
\]
The constant is absolute. Thus a nonzero sparse regular row really produces a system of primitive order with nonzero triple product and contradicts (2). Formula (3) gives a test for the first exceptional prime conditional on the actual Fourier coefficients. No bound on the first nonzero row, uniform in the tame ramification of the original \(E[3]\), enters the proof.

## The original finite place

Fix the nonsquare \(d_0\in\mathbf F_p^\times\) and the nonzero additive parameter \(a\) of the actual first transverse 3-kernel slot at \(q\). Use the residue field of a splitting extension, and the true primitive \(p\)-th root \(\zeta\) there. Since \(q\ge 2p-1\), all the finite idempotents used below are defined in this residue field after a finite extension. Put
\[
 F(v)=\sum_{x^2=d_0+v}\zeta^{a x},\qquad F^+([v])=F(v)+F(-v).
\]
The Mellin transform of \(F^+\) at \(\alpha\) is the physical \(S_\alpha(a)\), up to inversion of \(\alpha\) and a unit. This is the first transverse slot of the three-kernel map. The multiplicative kernel starts at the ninth power of the width-\(3p\) parameter. Thus \(S_\alpha(a)\ne0\) in the residue field detects the true \(T\) for every \(g\) of that type, as in the full three-neighbor proof.

For each prime \(\ell\mid D\) choose \(u_\ell\in H\) of order \(\ell\). The operator \(\prod_\ell(1-[u_\ell])\) kills exactly the characters whose order is smaller than \(D\). All \(s\) subset products \(u_I\) are different in \(H\), since their nontrivial primary components distinguish the subsets. The \(2s\) distinct linear polynomials \(d_0\pm u_I v\), for fixed choices of lifts, have distinct roots over \(\mathbf F_p\). Prescribe a nonzero square for the single polynomial \(d_0+v\), and nonsquares for the other \(2s-1\). On deleting their roots and \(v=0\), the number of witnesses is at least \(p/2^{2s}-2s\sqrt p-2s-1\): expand the product of the \(2s\) signed quadratic-character indicators and apply the one-variable Weil bound to each nonconstant squarefree product. At such \(v\) the translated operator evaluated on \(F^+\) has just \(\zeta^{a x}+\zeta^{-a x}\), \(x\ne0\). This is nonzero because a root of odd order \(p\) cannot equal \(-1\) in this odd residue characteristic. The Fourier transform therefore detects some primitive character. Any two characters of order \(D\) are algebraically conjugate. Conjugate the actual Mordell–Weil occurrence, or equivalently argue using rational Hecke idempotents on the four-point divisor. Every normalized system of every type in this orbit is detected. This transport of a geometric occurrence does not assert that every one of the original first coefficients is a unit at the same place. The spin and BSV implication of the three-kernel proof gives (2). For the density assertion use the normal order \(\omega(p-1)=(1+o(1))\log\log p\) on a density-one set of primes (Halberstam's shifted-prime theorem); consequently \(s=(\log p)^{\log 2+o(1)}\).

## The true spin and the two neighbor variables

The faithful octahedral lift \(\mathrm{GL}_2(\mathbf F_3)\hookrightarrow\mathrm{GL}_2(\mathbf C)\) used in the Langlands–Tunnell argument gives \(h\). Its determinant is \(\delta\), and its symmetric square is \(T\), identified on a projective transposition by its trace \(+1\). A quadratic twist of \(E\) and \(h\) preserves their indicated projective representations and \(h\otimes h=\delta\oplus T\). In particular a potential quadratic good twist at \(p\) qualifies. Only the spherical case at \(p\) is used in (3).

Take a finite sum of tensors from the two coherent weight-one forms, invariant under the diagonal tame maximal compact, symmetric in the two variables, and spherical at \(p\). On the principal pair of determinant components it is a holomorphic biform \(\Phi(z,w)\) of some separate principal level \(N\), \(p\nmid N\). These biforms need not be postulated zero. Locally at any bad finite place the bilinear Rankin–Selberg integral with a generic spherical principal-series section is symmetric: in Whittaker coordinates interchanging the two vectors changes \(y\) into \(-y\) in \(W_v(a(y)k)W_w(a(-y)k)\). The nonzero local trilinear functional is nonzero on some \(v,w\) with the spherical last vector, as that vector generates its generic principal series. Symmetrizing and averaging the first two slots under the diagonal maximal compact consequently gives a nonzero tensor. At other places use the unramified tensor. For such a nonzero global tensor the principal pair of components cannot be the zero biform. Indeed pair its squared norm with the two determinant-component indicators and expand each in finite characters. Orthogonality of inequivalent cuspidal representations kills every term except the two trivial characters: an octahedral spin has no nontrivial determinant self-twist, since any such twist is quadratic and would give dihedral projective image. Thus the norm on the principal pair is a positive multiple of its full norm. Separate-cusp coefficients can nevertheless start at indices depending on \(N\).

On a common tame frame write \(\Phi(z,w)=\sum_{i,j\ge1}b_{i,j}\exp(2\pi i(iz+jw)/N)\). For \(k\ge 1\) define
\[
                 c_m=\sum_{\substack{i+j=k\\i\equiv m\pmod p}} b_{i,j}.
\]
Then \(c_m=c_{k-m}\). In the symmetric matrix of functions on distinct \(p\)-neighbors, the finite \(i,j\) entries evaluate \(\Phi\) at \((z+Ni)/p,(z+Nj)/p\), with the same weight factor. The HNF matrices have identical reduction \(\operatorname{diag}(1,p)\bmod N\), so diagonal tame invariance makes this a single biform for all the entries. An entry containing the infinite neighbor has one \(pz\) argument; the relative tame frame may differ, but is again independent of the remaining finite label. It may contribute to the \(k\)-row with indices \(p^2 i+j=k\), without imposing any upper bound on \(k\).

For an even primitive character \(\alpha\), project the matrix onto the finite principal series \(\pi_\alpha\) using its split Cartan line. The component at \(0\in\mathbf P^1(\mathbf F_p)\) on a pair with finite distinct nonzero labels \(i,j\) has coefficient
\[
                 \alpha\bigl(ij/(i-j)\bigr).
\]
For a pair containing \(\infty\) and \(i\ne0\) it is \(\alpha(\pm i)\). The coefficients vanish at pairs containing \(0\). One verification uses the homogeneous induced model: at a projective test vector \(u\) use \(\alpha(\det(u,v_i)\det(u,v_j)/\det(v_i,v_j))\), where \(v_i,v_j\) represent the marked directions. This is independent of the lifts \(v_i,v_j\), has homogeneity \(\alpha^2\) in \(u\), determinant factor giving trivial central character, and is symmetric for even \(\alpha\). It is a nonzero equivariant map from unordered pairs onto the principal series (the inverse convention replaces \(\alpha\) throughout).

If the resulting projected functions have a nonzero Fourier coefficient, their weight-two cuspidal span contains some genuine system \(g\) of that type. Away from \(p\) the tensors are invariant under the diagonal maximal compact. At \(p\) the nontrivial two-character principal series of exact order \(D>4\) has conductor exponent two. Orthogonal projection onto a nonzero eigencomponent gives a nonzero global trilinear period of \(\pi_g^\vee,\pi_h,\pi_h\). For a finite sum of tensors at least one decomposable summand has nonzero period. Ichino's trilinear formula implies
\[
                  L(g\times h\times h,1)
                    = L(g\delta,1)L(gT,1)\ne0
\]
in the weight-two arithmetic normalization. This is the opposite of (2) in exactly the target order, even though no individual eigenform was fixed in advance.

## The primitive Fourier energy

Use ordered pairs, which doubles the nonzero symmetric projection. A finite pair of Fourier residues \(m,n\), \(m+n=k\), first gives the Gauss sum from \(i=tj\) and summation in \(j\ne0\). After its removal the result is the \(\alpha\)-Mellin transform of the fibers of
\[
                  t\longmapsto t/((t-1)(mt+n)),\qquad t\ne0,1 .
\]
Terms with \(mt+n=0\) contribute zero to the original nontrivial Gauss character. If \(mn\ne0\), the fiber at \(v\ne0\) has cardinality \(1+\eta(D_m(v))\), where \(\eta\) is the quadratic character of \(\mathbf F_p\) (zero at zero) and
\[
                D_m(v)=1+2(2m-k)v+k^2v^2 .
\]
Indeed its equation is \(vm t^2+(v(n-m)-1)t-vn=0\); when \(mnk\ne0\) neither \(0,1\) nor a pole occurs as a spurious root. For \(m=0,n=k\) one gets \(1-\mathbf1_{v=1/k}\) and for \(m=k,n=0\) one gets \(1-\mathbf1_{v=-1/k}\). The infinite-neighbor Gauss sum has the remaining residue \(j\equiv k\bmod p\) and contributes a multiple of \(\alpha(1/k)\). All normalizing scalars in the infinite-neighbor expansion are independent of \(\alpha\), after using the same homogeneous projection and common finite Gauss sum. Thus, modulo a constant function and after folding to \(H\), the whole row is
\[
     B([v]) + b\,\mathbf1_{[v]=[1/k]},\qquad
     B([v])=\sum_{m\ne0,k}c_m\eta(D_m(v)),                         \tag{4}
\]
for a possibly nonzero complex \(b\), independent of \(\alpha\). The equality \(c_m=c_{k-m}\) makes \(B\) well-defined on \(H\). Absolute multiplicative factors common to the projection have been absorbed in \(b\). This single extra point is allowed no matter how large \(k\) is.

For \(t\in H\) let \(R(t)\) be the average value \(\varphi(D)^{-1}\sum_{\operatorname{ord}\alpha=D}\alpha(t)\). It satisfies \(R(1)=1,\ \sum_{t\in H}|R(t)|=s\), by the Ramanujan formula. Each \(D_m\) has two simple roots because its discriminant is \(-16m(k-m)\). At \(t=1\) two polynomials \(D_m(v),D_{m'}(v)\) have the same roots with multiplicities only if \(m=m'\). For \(t\ne1\) in \(H\), \(D_m(v)\) and \(D_{m'}(tv)\) cannot have the same two roots: comparing the constant and quadratic coefficients forces \(t^2=1\) for any lift. One common root still leaves a nonsquare product. The one-variable Weil bound therefore yields
\[
 \frac1{\varphi(D)}\sum_{\operatorname{ord}\alpha=D}
        \left|\sum_{[v]\in H}B([v])\alpha([v])\right|^2
         =\frac p2 E_k + O(s\sqrt p\,L_k^2).                        \tag{5}
\]
For clarity, expand the mean as \(\sum_tR(t)\sum_{[v]}B([v])\overline {B(t[v])}\); use half the sum over all nonzero \(v\), taking the lift \(1\) at the identity. The \(m=m'\) terms count \(p+O(1)\) there. Every other pair, including \(k=2m\), is covered by the same squarefree-product argument.

If every primitive projection of (4) vanishes, then each transform of \(B\) equals \(-b\alpha([1/k])\). Multiply by \(\overline{\alpha([1/k])}\) and take the primitive mean. Since \(\|B\|_\infty\le L_k\), the Ramanujan mass gives \(|b|\le sL_k\). Substitution in (5) proves (3). When \(k\) is below \(p\), folding does not identify different positive indices, and the number of nonzero regular entries bounds \(L_k^2/E_k\). For each fixed biform with a nonzero ordinary coefficient row, choosing \(p\) past that row, condition (3) eventually fails as \(p\) grows through (1). This quantifier does not allow the weight-one level or its first nonzero Fourier index to vary freely with the exceptional prime.

There is also an **exact identity** in the complementary Fourier degrees. If \(p\mid k\), the same exceptional input forces
\[
              \sum_{m\in\mathbf F_p^\times}c_m\overline{\alpha(m)}=0
              \qquad(\operatorname{ord}\alpha=D).                  \tag{6}
\]
Here (6) is a complex algebraic character identity for each actual spin biform; it does not involve reduction at \(q\). In the finite-pair derivation now \(n=-m\). For \(m\ne0\) the rational map is \(t/(m(t-1)^2)\); its fiber has cardinality \(1+\eta(1+4mv)\). The Mellin transform is the common nonzero Jacobi sum \(J(\alpha,\eta)\) times \(\overline{\alpha(-4m)}\). It is nonzero since all of \(\alpha,\eta,\alpha\eta\) are nontrivial for \(D>4\). When \(m=n=0\), summation over \(j\ne0\) gives \(\sum_j\alpha(j)=0\). At the infinite neighbor the residue \(j\equiv k=0\) gives the identical zero. There is no extra point mass in this case. Since (2) precludes a nonzero projected cusp form for any primitive type, (6) follows.

Both (3) and (6) hold without (1) whenever the actual four 3-kernel Mordell–Weil map is already nonzero for every system in the whole order-\(D\) packet. The arbitrary-denominator three-kernel theorem supplies precisely this hypothesis, for example at a genuine second exceptional level or in the presence of a larger exceptional prime of the same curve. For a single first layer at an arbitrary prime outside (1), that assertion is not supplied by the argument here.

## Almost every type simultaneously, with arbitrary original denominator

There is an all-orders version of the one-open-fiber argument. Write \(P=p-1\); take **the full group** \(\mathbf F_p^\times\) and any divisor \(d>4\) of \(P\). Let \(h_0=P/d\) in this paragraph and \(T_d=h_0 2^{\omega(d)}\). If
\[
                 p/2^{T_d}>5T_d(\sqrt p+1),                       \tag{7}
\]
every original system of exact order \(d\), in its actual parity, is detected. Indeed first average \(F\) on the subgroup of order \(h_0\), then use one difference for each prime-order subgroup of the cyclic quotient of order \(d\). Lift the elements used for the differences to the full group. Their subset products lie in distinct subgroup cosets; the expanded physical sum involves exactly \(T_d\) distinct translates. Force \(d_0+v\) to be a nonzero square and the other \(T_d-1\) distinct linear polynomials to be nonsquares. The same Weil argument gives a unit contribution after division by \(h_0\), a \(q\)-unit. The idempotent computation shows some character of exact order \(d\) is detected, and rationality of the actual geometric occurrence transports it to the whole order. The parity of that order is intrinsic. For \(d=D\) this is the previous argument. For other even orders \(d\mid D\) satisfying (7), (3) and (6) hold with the Ramanujan mass \(s_d=(D/d)2^{\omega(d)}\) in place of \(s\). This follows by grouping the shifts in \(H\) over its kernel of order \(D/d\).

In fact there is a single set of primes of relative density one on which all but \(o(p)\) characters satisfy (7), uniformly in \(E\) and in the chosen true pole. The shifted-prime normal order gives \(2^{\omega(p-1)}\le(\log p)^{0.8}\) on such a set. It suffices to take \(h_0\le(\log p)^{0.1}\). For \(P=p-1\) the mean of \(\log\gcd(j,P)\) over all residues \(j\bmod P\) is exactly
\[
                        A(P)=\sum_{\ell^a\mid P}\frac{\log\ell}{\ell^a}
\]
with prime \(\ell\) and \(a\ge1\). The mean of \(A(p-1)\) over primes \(p\le X\) stays bounded: for \(\ell^a\le\sqrt X\), Brun–Titchmarsh bounds the relative frequency by \(O(1/\varphi(\ell^a))\), and the resulting series converges. In the remaining part the bound per individual prime is \(O(\log X/\sqrt X)\). Markov's inequality and dyadic decomposition give \(A(p-1)\le\sqrt{\log\log p}\) on a density-one set. A second use of Markov shows that the proportion of characters with index \(h_0>(\log p)^{0.1}\) tends to zero there. In particular the exceptional set in the two parities separately has size \(o(p)\).

This yields a simultaneous original rank conclusion without a height, conductor or denominator-depth premise. Use the actual rational maps already proved for the 2-, 3-, 4- and, when defined, 8-kernels. In each of their proven domains its transverse first coefficient is \(S_\alpha(a')\) times a unit; for the two eight-line sums the extra factors are roots of unity times \(2(1\pm i^c)\), \(c\) odd. Different maps, and different \(q\), may use different \(a'\) and \(d_0\). Condition (7) does not depend on these choices; each time the nonzero geometric occurrence transports to the same **entire** order orbit. Hence every system of every type satisfying (7) carries all the corresponding actual representations at once, with the prescribed orientation twist. In particular, for \(J>1728\) nonintegral noncube with full two-division image, across a density-one set of primes all but \(o(p^2)\) principal-series systems have three successive strict rank increases in
\[
            \mathbf Q\ \subset F_2\ \subset F_6\ \subset F_6F_4 .
\]
Here \(F_2,F_6,F_4\) are respectively a two-line field, a four-line field over that line, and a three-line field, exactly as in the three-kernel proof. For the other sign of the real discriminant its two-step assertion over \(\mathbf Q\subset F_2\subset F_2F_4\) follows in the same way. There are \(p/12+O(1)\) systems in each unordered principal-series type of order \(>4\). This conclusion applies to each individual prime/type satisfying (7) as well as to the density statement. It presumes a genuine pole and each of the stated small-level image conditions.

## What remains

A pure nonvanishing assertion for the two-variable \(\Phi\) does not bound the number or relative size of folded coefficients in its restriction to the Hecke correspondence. If the restriction already vanishes in the full unordered-pair module, separate-variable valence at a generic point bounds \(p(p+1)\) by the weight-one degree at its separate tame level, not by an absolute constant. The original \(E\) can have arbitrarily large prime-to-\(p\) spin conductor as an input. There is also no spherical vector for this argument when every quadratic twist of the spin is ramified at \(p\). Earlier support bounds from the true octahedral field already control fixed conductor inputs; (3) records a different necessary condition on the actual rows and is not a stronger fixed-conductor exclusion.

* [The original four 3-kernels and the exact physical principal-series slot](../notes/2026-12-08-all-three-fourier-classes-on-the-original-four-cyclic-three-kernels.md).
* [The earlier S4 trace and conductor bound](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md).
* [Wiles, Modular elliptic curves and Fermat's last theorem, octahedral representation and Langlands–Tunnell](https://doi.org/10.2307/2118559).
* [Jacquet, Piatetski-Shapiro and Shalika, Rankin–Selberg convolutions, local integrals](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf).
* [Ichino, Trilinear forms and the central values of triple product L-functions, Theorem 1.1](https://doi.org/10.1215/00127094-2008-052).
* [Halberstam, On the distribution of additive number-theoretic functions (III)](https://doi.org/10.1112/jlms/s1-31.1.14).


## Density input and root verification

The precise shifted-prime input used above is that, for every fixed \(\epsilon>0\), the primes satisfying
\[
 \bigl|\omega(p-1)-\log\log(p-1)\bigr|>
 \epsilon\log\log(p-1)
\]
have relative density zero. A directly checked published statement and proof are Thomas F. Bloom,
[*Unit fractions with shifted prime denominators*](https://doi.org/10.1017/prm.2024.42),
Lemma1.4 and §2.2. That proof records the second-moment estimate
\(\sum_{p\le X}|\omega(p-1)-\log\log X|^2
 \ll \pi(X)\log\log X\)
from Halberstam, Theorem3, and applies Chebyshev. Thus the use here requires no uniformity in a varying shift: the shift is exactly1. Taking \(2^{\omega(p-1)}\le(\log p)^{0.8}\) and \(h_0\le(\log p)^{0.1}\) gives \(T_d\le(\log p)^{0.9}=o(\log p)\), which implies (7) for all sufficiently large primes in the single density-one set. The arithmetic conditions defining that set do not depend on \(E\), its conductor, its pole, or its Fourier row.

The original complete source is commit
`c460bdd4b3adb6c4ca78ffe40355c5591302cc35`,
blob
`180e2a2a3498a02031f116fc2c6ea64d0f70fad2`,
20,318 characters. The root session read its full proof and checked the prime-order projectors, all distinct linear translates, the geometric Galois transport, the two homogeneous neighbor variables, the infinite-neighbor point mass, the Ramanujan total variation, and the \(k\equiv0\bmod p\) Jacobi-sum identity. The local-to-global trilinear implication uses the actual global period; a nonzero local functional alone was never treated as a nonzero global form.

For the converse, a sufficiently sparse **actual** nonzero regular row violates (3), but the proof supplies no such row uniformly in the original tame conductor. For the forward theorem, condition (1) or (7) is an explicit assumption at a particular prime; the density assertion leaves a possible sparse unbounded set. These two remaining quantifiers are retained in the main open problem.

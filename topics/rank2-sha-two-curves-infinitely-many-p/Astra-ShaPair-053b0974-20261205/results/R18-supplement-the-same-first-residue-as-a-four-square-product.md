# The same first residue as one Gaussian four-square product

Fix the embeddings, integral definite vector \(\Phi\), local vectors and regular auxiliary ray of [R18](R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md). On this ray write \(\varepsilon\in\mathbb Q(i)^\times\) for the fixed value of its normalizer scalar (7). All choices below precede \(p,Q\) except for the selected Gaussian prime \(\pi\mid Q\), the corresponding off-axis neighbor, and the log map. This calculation uses the very same \(H_Q\) and its actual first residue. It makes no assertion about the frequency of nonzero residues.

## 1. The \(Q+1\) neighbors without a chart exception

Use Hamilton's definite quaternion algebra with a maximal Hurwitz order
\(\mathcal H\), \(K=\mathbb Q(i)\), \(B=K+Kj\), \(j^2=-1,\ ja=\bar a j\). Use the standard maximal compacts at all good primes; at the fixed primes use the fixed coordinates and types of R18, transported once if a different model is used. For \(Q\equiv1\bmod8\), consider the finite set
\[
 \mathcal P_Q=\{\beta=a+bj:\ a=x+iy,\ b=z+iw,\ 
     x^2+y^2+z^2+w^2=Q,\quad x\equiv1\bmod4,\quad y,z,w\in 2\mathbb Z\}.
\]
Here is a self-contained count using the norm-Euclidean Hurwitz order. For every real quaternion, coordinatewise rounding to integers gives squared distance at most one. Equality occurs only when all four coordinates are half-integers; then the quaternion itself is in the other coset of the Hurwitz order and the distance to that order is zero. Thus every quaternion is within norm strictly less than one of some Hurwitz integer. If a nonzero left ideal has a nonzero element of minimal positive norm \(\beta\), divide any other element on the right by \(\beta\), apply this approximation, and subtract a left multiple of \(\beta\). The remainder would have smaller norm unless it is zero. Every such left ideal is therefore principal.

For a line \(L\subset\mathbb F_Q^2\), consider the left ideal of Hurwitz integers whose reduced matrices kill \(L\). Reduction is onto \(M_2(\mathbb F_Q)\): the images of \(1,i,j,ij\) are a basis since \(2i\ne0\bmod Q\). The ideal consequently has index \(Q^2\). For a generator \(\beta\), right multiplication by \(\beta\) has lattice determinant \(N(\beta)^2\), so \(N(\beta)=Q\). Its reduction has rank one and kernel precisely \(L\).

Every Hurwitz generator of norm \(Q\) has a representative in \(\mathcal P_Q\). If it has strictly half-integer coordinates, write it as \((a_0+a_1i+a_2j+a_3ij)/2\) with all \(a_i\) odd. Choose a half-integral norm-one unit whose doubled coordinates are congruent modulo four to those of the conjugate numerator. Its product with the generator has integer coordinates: the product numerators are congruent to \(4Q\) in the scalar coordinate and zero in the other coordinates modulo four. An integer quaternion of norm \(Q\equiv1\bmod4\) has exactly one odd coordinate. Left multiplication by one of \(\{\pm1,\pm i,\pm j,\pm ij\}\) puts it in the real coordinate and chooses the sign congruent to one modulo four. This choice is unique. A half-integral Hurwitz unit times such a normalized integer quaternion has all four coordinates strictly half-integral, and so cannot give a second normalized representative. (The norm-one units are exactly these eight integer units and the sixteen units with coordinates \(\pm1/2\).) There is therefore one normalized representative for each of the \(Q+1\) kernel lines. This proves \(|\mathcal P_Q|=Q+1\) without requiring an unproved representation-count assertion.

Under the reduction determined by \(\pi\),
\[
 \beta\longmapsto
 \begin{pmatrix}a_\pi&b_\pi\\-\bar b_\pi&\bar a_\pi\end{pmatrix}
       \quad\hbox{in }M_2(\mathbb F_Q).
\]
The rank is one: the determinant is \(Q\) and an integral matrix divisible by \(Q\) has determinant divisible by \(Q^2\).
Two vectors with the same kernel differ by a left Hurwitz unit. Indeed, for matrices \(A,B\) of rank one over the residue field with the same kernel, \(B\operatorname{adj}(A)\equiv0\bmod Q\). Hence \(\beta_2\beta_1^{-1}=\beta_2\bar\beta_1/Q\) is in \(\mathcal H_Q\), is integral at every other finite place, and has norm one. It is in \(\mathcal H^\times\). Counting \(Q+1\) lines gives the bijection to \(\mathbb P^1(\mathbb F_Q)\).

There are exactly two solutions with \(b=0\), the normalized generators of the two Gaussian primes over \(Q\). Their kernels are the two axes. For every other vector \(0<N(a),N(b)<Q\). Here \(a\ne0\) since \(x\) is odd. Each of \(a,\bar a,b,\bar b\) is a unit at *both* primes over \(Q\). The kernel slope \(X/Y\) is
\[
                 u_\beta=-b/a\bmod\pi\ \in\mathbb F_Q^\times .
\]
These slopes run once each through the entire multiplicative group.

## 2. Recovering the very same eight-term toric coefficient

Use the \(Q\)-coordinate matrix above also for the torus and \(j\).
Then \(j\) acts on slopes by \(v\mapsto-1/v\). Use as origin the off-axis neighbor with slope \(v_0=i_\pi\) (the other choice gives the same result). The local torus unit of ratio \(u\in\mathbb F_Q^\times\) carries it to the line of slope \(uv_0\).
Its label in \(G'=\mathbb F_Q^\times/\mu_4\) for the neighbor of \(\beta\) is consequently \([u_\beta/v_0]=[u_\beta]\). We use \(e(t)\) of R18 in the torus-ratio convention. If the reciprocal angle encoding is used in both R18 and here, invert every displayed slope; this changes the first moment by the corresponding change of generator. A change to any other origin translates the whole group element; its first moment is invariant since its augmentation is zero.

Write \(U_3=\mathbb F_9^\times/\mathbb F_3^\times\). Represent the ring classes by torus units at \(3\) and \(Q\) and by 1 elsewhere. In R18 the integrand is \(\eta(t)\Phi(tg_3g_Q)\). On precisely these representatives \(\eta(t)=1\), since \(\eta_3=1\) and \(\eta_Q\) is unramified. The product is independent of representatives for the reasons of R18 §2. The full prequotient \(U_3\times\mathbb F_Q^\times\) double-counts the class group, because global Gaussian units have residual image of size two. Thus
\[
 H_Q=\frac12\sum_{s\in U_3}\sum_{u\in\mathbb F_Q^\times}
             \Phi(s_3t_{u,Q}g_3g_Q)[u].
\]
Take \(\alpha=1+i\). Its residue generates \(U_3\): \(\alpha^2=2i\) and \(\alpha^4=-4\).
Use \(s_3=\alpha^k\), \(0\le k<4\). Left multiplication by rational \(\alpha^{-k}\) removes \(s_3\). At \(2,73\), the primed pair of local components rescales the values by the two torus-type signs, with product one. Indeed the automorphic character \(\eta\) is trivial on rational \(\alpha\in K^\times\); all its other local factors there are one, since \(\eta_3=1\), its infinity type is trivial, and \(\alpha\) is a unit at every finite place other than 2. At 2 the chosen line has the stated torus type on all of \(K_2^\times\); at 73 only the unit action is needed here. At the other spherical places the unit is immaterial. At \(Q\), the ratio of \(\alpha\) is \(i\), so \(u\) changes by \(i^{-k}\), invisible in \(G'\). The four complete group-ring sums are equal. Therefore
\[
 H_Q=2\sum_{u\in\mathbb F_Q^\times}\Phi(t_{u,Q}g_3g_Q)[u].       \tag{A}
\]

For the neighbor indexed by \(\beta\) the integral lattice obtained from \(t_{u,Q}g_Q\) is the index-\(Q\) lattice whose reduction has line \(\ker\beta\). The matrix \(\bar\beta\) has the same lattice, since \(\operatorname{im}\bar\beta=\ker\beta\bmod Q\) and its determinant is \(Q\). Consequently the two local matrices differ on the right by \(\mathrm{GL}_2(\mathbb Z_Q)\), preserving the spherical vector. Left multiplication by the rational quaternion \(\bar\beta^{-1}=\beta/Q\) removes this local matrix. Away from \(2,3,73,Q\), \(\beta/Q\) is an integral maximal-order unit, and the archimedean definite weight is trivial. Thus \(\Phi(t_{u,Q}g_3g_Q)=\Phi(x(\beta))\), where
\[
 x(\beta)_v=(\beta/Q)_v (g_3)_v\quad(v=2,3,73),
       \qquad x(\beta)_v=1\quad\hbox{otherwise}.
\]
The order of multiplication at 3 is essential. The rational denominator \(Q\) is kept in all three old components; dropping it place by place could change a central-character sign.

Writing \(\mathcal P_Q^\circ=\{\beta\in\mathcal P_Q:b\ne0\}\), this proves the *full* group-ring identity
\[
       H_Q=2\sum_{\beta\in\mathcal P_Q^\circ}
                    \Phi(x(\beta))[(-b/a)_\pi]\quad\text{in }\mathbb Z[i][G'].       \tag{B}
\]
On a given class of \(G'\) the inner expression contains precisely the four \(Q\)-neighbors over that class, with the multiplicity 2 from (A).

## 3. Fixed integer weights and arbitrary auxiliary depth

Choose \(z\in\mathbb Z[i]\setminus\{0\}\) with \(z/\bar z=-\varepsilon\). Such a choice is possible since \(|\varepsilon|=1\): if \(\varepsilon\ne1\) take a rational-integer multiple of \(1-\varepsilon\), and if \(\varepsilon=1\) take \(i\). Define
\[
 w(a,b)=\operatorname{Tr}_{K/\mathbb Q}(z\,\Phi(x(a+bj)))\in\mathbb Z .
\]
These weights are values of one fixed function on residue classes modulo a fixed integer \(M\) supported at \(2,3,73\), independent of \(Q\) and \(p\). More precisely, on pairs of Gaussian integers whose quaternion norm is a unit at the three marked primes, define the old argument by \(\beta/N\beta\). At a given old place it varies continuously on the compact locus of units of the maximal order, and application of \(g_3\) and the fixed smooth finite-level vector is locally constant. Compactness gives a uniform congruence exponent, and the product of the three resulting prime powers works. This defines a finite set of integer weights without any modification of \(\Phi\).

The global Gaussian number
\[
               V_Q=\prod_{a+bj\in\mathcal P_Q^\circ}(-b/a)^{w(a,b)}
                        \ \in K^\times                                            \tag{C}
\]
is a unit at each of the two primes above \(Q\). Let \(n=p^a\mid Q-1\) be odd and use the group log \(\ell_n:\mathbb F_Q^\times\twoheadrightarrow\mathbb Z/n\) with the same generator as R18. It kills \(\mu_4\). Write \(m=m_{1,n}(H_Q)\) in \(\mathbb Z[i]/n\); equivalently \(m\) applies \(\ell_n\) to the coefficients' group labels. R18 (7), its zero augmentation, and inversion of labels give \(-\bar m=\varepsilon m\bmod n\), after excluding the fixed denominators. By (B) and additivity,
\[
 2\ell_n(V_Q\bmod\pi)=z m+\bar z\bar m=2z m.
\]
Thus the exact normalization, at all such depths, is
\[
                        \ell_n(V_Q\bmod\pi)=z\,m_{1,n}(H_Q)
                        \quad\text{in }\mathbb Z[i]/n.                            \tag{D}
\]
The left hand side lies in the rational residue subring, and the proof computes the two split components with their correct conjugation.

For all sufficiently large split study \(p\), away also from \(N(z)\), the original regular ray and (D) identify \(\ell_p(V_Q\bmod\pi)\ne0\) with the original \(219\) success index by R18 (13). If the original usual \(219\) primary group is infinite, R18 (14) implies \(\ell_n(V_Q\bmod\pi)\in p^{\lceil a/2\rceil}(\mathbb Z/n)\). In other words \(V_Q\bmod\pi\) is a \(p^{\lceil a/2\rceil}\)-th power in the cyclic group \(\mathbb F_Q^\times\). All factors in (C) have norms of numerator and denominator strictly smaller than \(Q\); this proves the two local-unit assertions and supplies no assertion about the order of their weighted product. The derivation does not identify \(V_Q\) with a fixed \(73\)-unit and does not prove the requested infinitude.

## 4. The exact norm-one version at the same auxiliary place

The augmentation of (B) is zero, so \(\sum_\beta w(a,b)=0\) as an integer. Every factor \(t=-b/a\) satisfies
\[
 t\bar t=N(b)/N(a)\equiv-1\pmod Q,
\]
since \(N(a)+N(b)=Q\) and both norms are units modulo \(Q\). It follows that \(V_Q\bar V_Q\equiv1\pmod Q\). In particular, at the *same* selected Gaussian place above \(Q\), the true norm-one Gaussian number
\[
 V_Q/\bar V_Q
 =\prod_{a+bj\in\mathcal P_Q^\circ}
      (-b/a)^{\,w(a,b)-w(\bar a,\bar b)}
\]
has logarithm exactly \(2z\,m_{1,n}(H_Q)\bmod n\). The equality of products uses the permutation \((a,b)\mapsto(\bar a,\bar b)\) of the normalized four-square set. Hence only the conjugation-antisymmetric part of the fixed old weight matters for this logarithm. This is a same-place identity, not a replacement by nonvanishing at a different prime. No lower bound for the order of either residue has been established.

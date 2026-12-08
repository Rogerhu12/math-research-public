# R1408 — 两个原超奇异theta截面的整角商与联合CM图上的超越独立

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-integral-angular-quotients-of-the-original-theta-sections-on-the-supersingular-formal-group.md)。以下保留全部证明正文。

# The integral angular quotients of the two original theta sections on the supersingular formal group

Let \(E:y^2=x^3+1\), \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), and take the original common degree \(d=360\) and Néron differential \(dz=dx/(2y)\). Use the two physical sections
\[
 s_A(z)=-\frac{27}{64}s_{225}(2z),\qquad s_B(z)=h_{-200}(\delta z).
\]
Both have the same semicharacter, are invariant under \(z\mapsto\epsilon z\) for \(\epsilon\in\mu _6\), and have a zero of order six at the origin. Their ratio \(\mathcal U=s_A/s_B\) is a fixed nonconstant elliptic function. One can see nonconstancy independently at a primitive point in the kernel of 10, where the numerator of the balanced division-function quotient vanishes but the denominator does not. Here and below discard a fixed finite set of primes of bad reduction of these divisors, coefficients and normalizations. [The two original sections and their balanced ratio](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md).

Fix a sufficiently large inert prime \(p\), put \(e=p+1\), and write \(k=\overline{\mathbf F}_p\). We use an unramified coefficient ring containing the fixed coefficients and \(\mu_e\), and work in characteristic zero in its fraction field when composing nonintegral formal series. The following statements concern the special fiber of the *whole* normalized formal germ. Write \(t=-x/y\), \(P=P(t)\) for the formal point with this parameter and \(z=\log_E(t)\). With \(Z=(-1,0)\) and the normalized reduced translate \(S_Z(0)=1\), set
\[
 B(P)=S_Z(z)^d,\qquad F_i(P)=s_i(z)/B(P)\quad(i=A,B).
\]
The \(F_i\) are rational on \(E\), regular at \(O\) and integral in its formal neighborhood after the fixed exclusions. Indeed \(S_Z(z)^2=(x(z)+1)\sigma(z)^2\), and the \(s_i/\sigma^d\) are the fixed elliptic functions of the physical sections. The denominator has no zero at the origin in its normalized trivialization. For a character \(\chi:\mu_e\to\mu_e\) put
\[
 J_{i,\chi}(t)=\frac1{e B(P)}\sum_{u\in\mu_e}\chi(u)^{-1}s_i([u]P).
                                                               \tag{1}
\]
In this formula \([u]\) is a formal CM endomorphism, and \(s_i([u]P)\) is the formal pullback in the given Néron coordinate. We prove that (1) is integral. For every \(\chi\) trivial on \(\mu_6\), the reductions of \(J_{A,\chi},J_{B,\chi}\) are linearly independent even over the algebraic closure of the joint function field of the formal CM graphs described below. In particular their quotient is transcendental over that field. For an incompatible \(\chi\), each sum vanishes by the actual \(\mu_6\) invariance. Order six at the center and the value of any particular higher coefficient are separate issues from linear independence of entire germs.

## Integral angular multipliers

For \(a\in\mathcal O_K\setminus\{0\}\) with \(a\equiv1\bmod 2\mathcal O_K\) and \(p\nmid N(a)\), use the normalized division function
\[
 r_a(P)=\frac{B([a]P)}{B(P)^{N(a)}},\qquad
 \operatorname{div}(r_a)=([a]^*-N(a))\,d[-Z],\qquad r_a(O)=1.        \tag{2}
\]
The ratio is rational with the indicated normalization. For example, square the translate first using \(S_Z^2=(x+1)\sigma^2\). In the multiplier of \(\sigma(az)/\sigma(z)^{N(a)}\) the linear and quadratic exponentials agree because the equianharmonic quasiperiod of \(a\lambda\) is \(\bar a\) times that of \(\lambda\). The remaining signs disappear in the even power; all \(x\)-ratios are rational. Equivalently the divisor and rigidification descend the resulting elliptic function. Its formal Taylor expansion belongs to \(1+t\mathcal O[[t]]\). On the smooth model the horizontal zero and pole divisors stay away from the special origin: their supports are the preimages of \(-Z\) and \(-Z\) itself. The only possible vertical divisor is a multiple of the irreducible special fiber. Restriction to the origin section and \(r_a(O)=1\) force that multiplicity to be zero. The same argument applies to the inverse in the formal local ring.

For \(u\in\mu_e\subset\mathcal O_{K,p}^{\times}\) choose \(a_j\equiv1\bmod 2\) tending to \(u\) in \(\mathcal O_{K,p}\). The integral CM action extends continuously coefficient by coefficient. Indeed \([a](t)=\exp_E(a\log_E(t))\) has coefficients polynomial in \(a\) over the local fraction field, and the genuine endomorphisms \([a_j]\) have integral coefficients. Their limits respect the formal group law and composition. As \(N(a_j)\to u\bar u=1\), the coefficients of \(B(P)^{N(a_j)}\) tend to those of \(B(P)\): in each fixed degree the binomial expression involves only finitely many fixed coefficients of \(B\). Therefore
\[
 M_u(t):=\frac{B([u]P)}{B(P)}
          =\lim_j r_{a_j}(P)\in1+t\mathcal O[[t]],\qquad
 J_{i,\chi}=\frac1e\sum_u\chi(u)^{-1}M_u F_i([u]P).                 \tag{3}
\]
No individual supersingular Néron sigma integrality is needed. The normalized series in (3) converge at each point of the open residue disk. The integral change \(w=e^{-1}\sum_u u^{-1}[u](t)=t+O(t^2)\) linearizes the finite action on the independent variable. Multiplication by \(B\) and the evaluation of the unnormalized sections in (1) can throughout be interpreted coefficientwise in characteristic zero.

## The joint graph and its polarizations

Choose representatives \(u_1=1,u_2,\ldots,u_h\) of \(\mu_e/\mu_6\), where \(h=e/6>1\). In the special fiber bars on formal maps mean reduction of the *endomorphisms*, including their higher coefficients. Take the Zariski closure \(A\subset E_k^h\) of the one-parameter formal map
\[
 t\longmapsto (\overline{[u_1]}P,\ldots,\overline{[u_h]}P).
\]
It is a connected abelian subvariety. Indeed the kernel of substitution on an affine neighborhood is prime, and the closure contains the identity. Taking two independent formal parameters gives a dense formal image in \(A\times A\): on affine coordinate rings the tensor product of the two injective evaluation maps remains injective into the two-variable series field. To see the last assertion, choose a \(k\)-linearly independent finite list of series in the second variable; finitely many coefficient functionals already have full rank on their span. Formal addition and inversion preserve the map, so they preserve its reduced closure. Denote by \(l_i:A\to E_k\) the coordinate homomorphisms. Each surjects since its formal component has nonzero linear term. Write \(D_i=l_i^*(d[-Z])\). For \(i\ne j\) one has
\[
  (l_i,l_j): A\longrightarrow E_k^2\ \hbox{surjective},\qquad
  [D_i]\ne[D_j]\quad\hbox{in }{\rm NS}(A)_{\mathbf Q}.               \tag{4}
\]

Indeed if the pair had dimension-one image, either projection would give an isogeny from the image to \(E_k\). This would give \(l_i=b\,l_j\) in rational homomorphisms, for \(b\in{\rm End}^0(E_k)\). Evaluation on the formal curve would identify the formal rational endomorphism of \(b\) with the \(p\)-adic CM scalar \(u_i/u_j\); clear any integer denominators before evaluating. Restriction of a global nonzero endomorphism of \(E_k\) to its formal group is nonzero, since it is a finite morphism. The action of \(\mathcal O_{K,p}\) on the reduced formal group is faithful as well: a nonzero element is \(p^l\) times a unit, and the supersingular multiplication series \([p]\) is nonzero. Thus \(b\) centralizes \(K\) globally. Its centralizer equals \(K\). For instance, on the rational Tate module at an auxiliary prime inert in \(K\), different from \(p\), the quadratic field acts by its regular representation and its centralizer has dimension two. Injectivity of the Tate realization after tensoring at that prime proves the assertion in \({\rm End}^0(E_k)\). [Milne, *Abelian varieties*, Theorem 12.5](https://www.jmilne.org/math/articles/1986b.pdf). The equality in the formal group would now put \(u_i/u_j\) in \(K\); the roots of unity of \(K\) are exactly \(\mu _6\). This contradicts the choice of representatives. Finally \(l_i\) is constant on the connected reduced kernel of \(l_i\), while \(l_j\) maps that kernel onto \(E_k\) by surjectivity of the pair. Restriction to that kernel separates the two numerical classes, proving (4).

Put \(\mathfrak C=\overline{k((t))}\) and \(L=\overline{k(A)}\) inside \(\mathfrak C\), using the injective evaluation from the graph. Set \(y_i=\overline{M}_{u_i}(t)\), so \(y_1=1\). The following independence is the main geometric step:
\[
                        y_1,\ldots,y_h\ \hbox{are linearly independent over }L.
                                                                         \tag{5}
\]
We prove (5) using a fixed odd integer \(m>1\), prime to \(p\); one may use 5 throughout the stated range. Put \(n=m^2\). Substituting \([m]t\) is an automorphism \(\sigma_m\) of \(k((t))\) since its linear term is a unit. Extend it to \(\mathfrak C\) by the extension theorem for embeddings of algebraic closures. It preserves \(L\) in both directions. In fact on \(k(A)\) substitution is \([m]^*\), and \(k(A)\) is finite over the image, so the two fields have exactly the same algebraic closure inside \(\mathfrak C\). The exact division formula (2) gives
\[
 \sigma_m(y_i)=c_i y_i^n,\qquad
 c_i=\bar r_m(l_i)/\bar r_m(l_1)\in k(A)^\times.                      \tag{6}
\]

Let \(Y\) be the reduced Zariski locus of \(y=(y_i)_i\) in the torus over the algebraically closed field \(L\), and let \(b=\dim Y\). It is irreducible. Its conjugate \(\sigma_m Y\) is the translate by \(c=(c_i)_i\) of its image under coordinatewise \(n\)-th power. Iterating shows that \([n^j]Y\) has the same degree as \(Y\) in the polarization \(\mathcal O(1,\ldots,1)\) of \((\mathbf P^1)^h\): translation on the torus extends to a coordinatewise projective linear map, and field conjugation preserves all intersection numbers. The coordinatewise power morphism pulls that polarization back to its \(n^j\)-th tensor power. Taking the top intersection on the closure of \(Y\) therefore gives
\[
                  \deg([n^j]|_Y)=n^{jb}.                               \tag{7}
\]
On the torus this power map is finite étale. Its restriction to \(Y\) has separable generic fiber, and its generic multiplicity equals the number of \(n^j\)-torsion translations stabilizing \(Y\). For each of the finitely many kernel elements that do not stabilize \(Y\), the intersection with its translate is a proper closed subset; remove their union to count the generic fiber. Equivalently separability follows from the finite étale ambient map by restricting its base change over the generic point of \([n^j]Y\). The reduced identity component of the stabilizer is a torus of dimension \(b_0\), and the stabilizer has a fixed finite number of components. Hence the fiber cardinality is at most \(C n^{jb_0}\). Letting \(j\) grow gives \(b_0\ge b\); the reverse inequality follows from any stabilizer orbit. Consequently \(Y\) is a coset of a subtorus over \(L\). In a linear relation among its coordinate characters, two of the characters must restrict to the same character on this subtorus, by linear independence of Laurent monomials. Their quotient would be constant on \(Y\). Thus it remains to rule out \(y_i/y_j\in L\) for \(i\ne j\).

## The bounded ramification argument

Suppose \(h_{ij}=y_i/y_j\in L^\times\), and form the finite extension \(F=k(A)(h_{ij})\). By (6), \(\sigma_m F\subset F\), with finite index. Normalize \(A\) in \(F\) to obtain \(\pi:C\to A\), finite and surjective, with \(C\) normal and projective. The embedding \(\sigma_m|_F\) gives a finite surjective morphism \(g:C\to C\) over \([m]\). To check regularity, take an affine open \(U\subset A\); its inverse under \([m]\) is affine. Applying \(\sigma_m\) to an element integral over \(\mathcal O(U)\) gives an element of \(F\) integral over \(\mathcal O([m]^{-1}U)\), hence in its integral closure. These maps glue to \(g\). The map is proper with finite fibers because \(\pi\circ g=[m]\circ\pi\) is finite. Its dominance follows from the field embedding.

The divisor \(D=D_i-D_j\) is Cartier downstairs. Formula (2) and good reduction of \(r_m\) give \({\rm div}(c_i/c_j)=([m]^*-n)D\). Applying (6) to \(h_{ij}\) therefore yields the equality of Weil divisors on \(C\)
\[
                    g^*T=nT,\qquad T={\rm div}(h_{ij})-\pi^*D .       \tag{8}
\]
For any prime divisor \(W\subset C\), multiplicativity of ramification indices applied to \(\pi\circ g^a=[m]^a\circ\pi\) gives
\[
 e(g^a,W)e(\pi,g^a W)=e(\pi,W),
\]
since \([m]^a\) is étale on \(A\). The ramification index of any iterate at any such divisor is thus bounded by \([F:k(A)]\), including when \(\pi\) has an inseparable part. If \(T\ne0\), the coefficients of \((g^a)^*T\) stay uniformly bounded by this number times the largest absolute coefficient of \(T\); those of \(n^aT\) do not. Consequently \(T=0\). Taking the norm of \(h_{ij}\), or pushing its principal divisor down to \(A\), shows \([F:k(A)]D\) is principal. This contradicts (4), proving (5).

## Recovering both marked rows

In a compatible character the six equal terms from each coset in (1) give
\[
 \overline J_{C,\chi}
     =\frac{6}{e}\sum_{j=1}^h\bar\chi(u_j)^{-1}y_j\,\bar F_C(l_j),
                         \qquad C=A,B .                                \tag{9}
\]
The coset grouping applies to the product \(M_uF_C([u]P)=s_C([u]P)/B(P)\). The multiplier alone need not be constant along a coset. Suppose \(a\overline J_{A,\chi}+b\overline J_{B,\chi}=0\) for \(a,b\in L\). By (5), every \(a\bar F_A(l_j)+b\bar F_B(l_j)\) vanishes. Each \(\bar F_B(l_j)\) is nonzero by surjectivity, so a nontrivial relation would give \(\bar{\mathcal U}(l_1)=\bar{\mathcal U}(l_2)\). The map \((l_1,l_2)\) surjects onto \(E_k^2\); a nonconstant function on the first factor cannot equal its pullback from the second. This proves independence over \(L\), and since \(L\) is algebraically closed it also proves transcendence of the quotient. The same argument with one row shows its normalized angular germ is nonzero. In fact for any finite set of same-line, same-angle sections whose rational parts are independent over \(k\), (5) proves independence of their sums over \(k\) just by taking \(j=1\). The stronger two-row assertion over \(L\) uses the independent pair of graph projections.

The Fourier operations also give an integral normalized coordinate for the trivial angle: take any fixed same-line \(\mu_6\)-invariant reference section nonvanishing at \(O\), normalized to value one there. For example, \(\sigma^d x^{d/2}\) has these properties. Its \(J_{\rm ref,1}\) has constant term one and integral inverse. Thus \(J_{i,1}/J_{\rm ref,1}\) is integral and in the linearized coordinate belongs to \(\mathcal O[[w^e]]\). Its reduction is nonzero; it has zero constant term because \(s_A(O)=s_B(O)=0\). This compares integral full-disk quotients to the original invariant angle without assigning a unit to its first coefficient. In particular the proof supplies neither a uniform bound for the first unit index nor an implication from the vanishing of the physical first weighted moment to the vanishing of (9). The frequency of nonzero original Selmer derivatives as \(p\) varies remains open.

# R1416 — 相反wild层的无变动分母原乘积与完整SU2邻点加权整数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md)。以下保留全部证明正文。

# Opposite primitive strata give algebraic integers before division by a rank-zero theta value

Retain the two original scalar-five, degree-360 numerator rows \(A,D\) and the common reference \(0\) of the [real cyclotomic descent](../notes/2026-12-08-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md). We keep its rational normalizations, Weyl and Artin signs. Let \(p>5\) be a sufficiently large inert prime, \(N=p^m,\ q=p^{2m-1}\), and choose a primitive character \(\xi\) on the positive-parity shell with \(\xi(\gamma)=\zeta\) of order \(q\). Write \(\Theta_i(\xi;v)\) for the **unnormalized** physical torus sum on its specified label in (5) of the wild calculation, including the fixed old normalization. A square-root oscillator norm is not introduced. In particular \(\Theta_i(\xi;v)/\Theta_0(\xi;v)=Q_i(\zeta)\).

Choose \(\alpha\in\mu_{p^2-1}\subset\mathcal O_{K,p}^\times\) with \(\alpha\bar\alpha=-1\). This is possible by the norm on the unramified Teichmüller group. Use the initial label \(v\) of \(\xi\) and the initial label \(\alpha v\) of **\(\xi^{-1}\)** in the second factor. The exact sign reversal in the two stabilizer characters follows from their common formula \(\psi_p(-15N(v_0)x/(2p^m))\), with \(v=p^{-m}v_0\). The norm-one tame group is \(\mu_{p+1}\), on which all our characters are trivial. For any \(i,j\) among the three rows set
\[
       T_{ij}(\zeta)=\Theta_i(\xi;v)\Theta_j(\xi^{-1};\alpha v).
\]
The conclusions are
\[
 \begin{gathered}
 T_{ij}(\zeta)\in K(\zeta)^+,\quad
 T_{ij}(\zeta)=T_{ji}(\zeta^{-1}),\qquad
 T_{ii}(\zeta)\in\mathbf Q(\zeta)^+,\\
 D_*T_{ij}(\zeta)\text{ is an algebraic integer},\qquad
 \frac{T_{ij}(\zeta)}{T_{00}(\zeta)}
                 =Q_i(\zeta)Q_j(\zeta^{-1}).                         \tag{1}
 \end{gathered}
\]
Here \(Q_0=1\) and the positive integer \(D_*\) is fixed for every \(p,m,i,j\). The last denominator never vanishes. The individual objects in the first two lines of (1) no longer have any varying non-\(p\) denominator. Complex positivity of each individual self-product is not required. Its two arguments are opposite primitive norm strata; they are in general two different physical points.

## A product in the torsion field with no moving root

The product is independent of the representative \(v\) and of the choice of \(\alpha\). Multiplying \(\alpha\) by another admissible Teichmüller factor changes the second label by an element of \(\mu_{p+1}\), with trivial character. Changing \(v\) to \(t v\) for \(t\in T_K=K_p^1\) multiplies the two torus sums respectively by \(\xi(t)^{-1},\xi(t)\). If \(v\) changes by \(l\in\mathcal O_{K,p}\), the two individual Weyl factors acquire the phases with exponents \(-[v,l]/2\) and \(-[\alpha v,\alpha l]/2\). Their sum is zero since the pairing scales by \(N\alpha=-1\); after any common torus rotation each separate pairing is the same. These two changes account for all choices in the prescribed primitive norm orbit. This calculation is essential for the unnormalized product.

Take a single \(a\in\mathcal O_K\) with \(a\equiv\bar\alpha\bmod N^2\) and \(a\equiv1\) on the fixed old modulus. The physical conjugation on the label gives \(P_{\alpha v}=aP_v\). With the notation \(b(v),A_i,r_a\) of (2)–(3) of the real cyclotomic descent, the product is
\[
 T_{ij}(\zeta)
   =r_a(P)\,r_N(P)^{-(1+a\bar a)/N^2}
                 A_i(P,\xi)\,A_j(aP,\xi^{-1}),\qquad P=P_v .       \tag{2}
\]
Indeed \(b(\alpha v)=r_a(P)b(v)^{a\bar a}\), with exact lifts on every old place and modulo \(N^2\) at \(p\). The exponent \(1+a\bar a\) is a multiple of \(N^2\), and \(b(v)^{N^2}=r_N(P)^{-1}\). Thus (2) belongs to \(K(E[N],\mu_q)\). Formula (7) of the real cyclotomic descent bounds the denominators of both \(b(v)\) and \(b(\alpha v)\) by a fixed integer at all finite places. Formula (3) there gives the same statement for \(A_i,A_j\), before division by a reference. This proves the uniform integrality assertion in (1).

For an automorphism fixing \(K\) write \(P^\sigma=cP,\ \zeta^\sigma=\zeta^l\); then \(N(c)\equiv l\bmod N\). Under (2), its new physical label is a lift of \(\bar c v_0\) on the numerator, and the other is \(\alpha\) times this same lift. The stabilizers correspond to \(\xi^l,\xi^{-l}\). The exact product just shown independent of representatives is therefore \(T_{ij}(\zeta^l)\). This proves descent to \(K(\zeta)\). For complex conjugation, the change of variables in the physical torus sum at \(v\) gives phase \(\xi(t_v)^{-1}\), \(t_v=-\bar v/v\); the second phase is \(\xi(t_{\alpha v})\). Their quotient is \(\xi(\bar\alpha/\alpha)=1\). Hence the product is real. At the inverted character take \(\alpha v\) for the new initial vector. The second new label \(\alpha^2v\) differs from \(v\) by a **tame norm-one** element, hence has trivial character. This proves the transposition in (1); for a diagonal entry the automorphism fixing \(K\) and sending \(\zeta\) to \(\zeta^{-1}\) fixes the value. Together with reality and the disjointness of \(K,\mathbf Q(\zeta)\) this puts the diagonal entries in \(\mathbf Q(\zeta)^+\), as claimed. It also puts \(T_{ij}+T_{ji}\) in that same field. The quotient assertion in (1) follows from the definition with no comparison factor between signs.

In particular at the first layer \(T_{00}\) is a \(p\)-adic unit, since each of its two sums reduces to \((p+1)\) times a unit in the rigidified frame. If the whole usual primary of \(C_i\) is infinite, then \(T^4\) divides the signed series compared with \(Q_i(\zeta)^2\). Thus \(v_p T_{ii}(\zeta)\ge4/(p-1)\) there. For two bad numerator rows the same bound holds for their crossed product. Put \(t_\zeta=2-\zeta-\zeta^{-1}\); it has valuation \(2/(p-1)\) and has no nonunit places outside \(p\). For each of these diagonal products we obtain
\[
 L_{i,p}:=\sum_{\operatorname{ord}\zeta=p}\frac{T_{ii}(\zeta)}{t_\zeta}
      \in\mathbf Q,\qquad
 C_i\text{ bad at }p\ \Longrightarrow\ D_* L_{i,p}\in p\mathbf Z . \tag{3}
\]
The last assertion follows because all summands are integral at \(p\) with strictly positive valuation, the sum is rational, and \(D_*\) clears every other prime. Without assuming badness they are already integral at \(p\): rank two gives order at least two for the signed series and hence \(v_p T_{ii}\ge2/(p-1)\). The trace with \(T_{ii}^2/t_\zeta\) yields a nonnegative version with \(D_*^2\), although the complex upper bound increases upon squaring. At deeper layers (1) retains the reference valuation in the identity; it has only been shown to be zero at the first layer in this argument.

## The complete \(p(p+1)\) tangent evaluations at the first layer

Here is a finite evaluation of (3). It uses the two-dimensional oscillator obtained by tensoring the actual unary rows. Write \({\cal H}_{ij}\) for its global theta functional with the fixed old Schwartz rows and positive Gaussian kept; only its local input at \(p\) will vary. Normalize the complex scalar so that on a decomposable local input it gives the product of the two unary theta functionals. Put \(V=\phi\boxtimes\phi\), the original product of the two unit spherical vacua. A change of the global analytic theta normalization by fixed row constants is understood identically on both sides. Let \([x]\) denote the Teichmüller lift of \(x\in\mathbf F_{p^2}\), with \([0]=0\).

The primitive characters at this layer correspond bijectively to \(n\in\mathbf F_p^\times\). Fix \(\epsilon=\exp(2\pi i/p)\) with the choice of Artin and additive character in the oscillator. By the stabilizer formula there is one \(c\in\mathbf F_p^\times\) such that \(\xi(\gamma)=\epsilon^n\) selects \(n=c\,N(x)\). Explicitly one reads \(c\) from the phase of \(v=[x]/p\) on the chosen generator modulo \(T_2\); this convention allows either common Artin orientation. There is no unknown scaling of a physical fiber. Put \({\cal I}=\alpha\mu_{p+1}\), the set of norm-minus-one Teichmüller elements. The \(p\)-level sum (5) of the wild calculation has trivial weights on \(\mu_{p+1}\). Unfolding its two factors consequently gives the exact identity
\[
 T_{ij}(\epsilon^n)=
   \sum_{\lambda\in{\cal I}}\ \sum_{\substack{x\in\mathbf F_{p^2}^\times\\cN(x)=n}}
 {\cal H}_{ij}\!\left(D_{([x],\,\lambda[x])/p}V\right).             \tag{4}
\]
Here \(D\) on the two entries is the external product of the original Weyl translations. The \(p+1\) choices for the first point of given norm, followed by the \(p+1\) choices for the second point of opposite norm, are all present exactly once; the independence of the two angular orbits has not been replaced by a common diagonal orbit.

For each \(\lambda\) and \(k\bmod p\) use the unique norm-one first-principal class \(u_k\bmod p^2\) satisfying, for all \(x\),
\[
 D_{([x],\lambda u_k[x])/p}V
    =\epsilon^{\,k\,cN(x)} D_{([x],\lambda[x])/p}V.                 \tag{5}
\]
This class exists uniquely and is independent of \(\lambda\). In fact \(u_k=1+p\delta y_k\bmod p^2\); only the second Weyl label changes and the relative phase is \(\psi_p(-15N(\lambda[x])\,y_k/(2p))\). Since \(N(\lambda)=-1\), the induced additive character of \(y_k\) at \(x=1\) is primitive and determines \(y_k\) linearly. Choose any exact norm-one lift in this class. Put
\[
    V_{\lambda,k}=p^{-1}\sum_{x\in\mathbf F_{p^2}}
                       D_{([x],\lambda u_k[x])/p}V .
\]
The summands are mutually orthogonal unit vectors and \(V_{\lambda,k}\) has norm one. Each vector is an actual normalized vacuum: the \(K_p\)-line spanned by \(e=(1,\lambda u_k)\) is totally isotropic, so its Weyl translations have no internal pairing. It follows that \(V_{\lambda,k}\) is invariant under \(p^{-1}\mathcal O_{K,p}e\), and under all \(y\in L_0=\mathcal O_{K,p}^2\) pairing integrally with that subgroup. These groups span the self-dual lattice \(L_e=p^{-1}\mathcal O_{K,p}e+p\mathcal O_{K,p}e'\) for any integral isotropic dual line \(e'\) completing \(e\) to a hyperbolic basis (rescale it by a unit as needed). Invariance and uniqueness of the self-dual vacuum can also be checked in the Schrödinger polarization by this pair: translation averaging replaces \({\bf1}_{\mathcal O_{K,p}}\) by \(p^{-1}{\bf1}_{p^{-1}\mathcal O_{K,p}}\). The scalar has been fixed by the overlap \(\langle V,V_{\lambda,k}\rangle=1/p\).

These \(p(p+1)\) self-dual lattices are distinct. Intersection with \(p^{-1}L_0\) records the primitive isotropic line modulo \(p^2\) in \(p^{-1}L_0/pL_0\). Such a line has a first coordinate that is a unit when written primitively, since the residue norm is anisotropic in one \(K_p\) coordinate. Writing its representative as \((1,\beta)\) gives \(N\beta=-1\bmod p^2\). There are precisely \(p+1\) residue lines and \(p\) lifts of each, exactly the \(\lambda u_k\) above. Thus this is the entire sphere of self-dual lattices with elementary divisors \((-1,1)\) relative to \(L_0\); in the split special-unitary \(p\)-adic tree its distance is two.

Finite Fourier inversion in (5), with \(n\ne0\), now gives
\[
 \begin{split}
 T_{ij}(\epsilon^n)
   &=\sum_{\lambda\in{\cal I}}\sum_{k\bmod p}
               \epsilon^{-kn}{\cal H}_{ij}(V_{\lambda,k}),\\
 L_{i,p}
   &=\sum_{\lambda\in{\cal I}}\sum_{k=0}^{p-1}
       \left(\frac{p^2-1}{12}-\frac{k(p-k)}2\right)
                            {\cal H}_{ii}(V_{\lambda,k}).            \tag{6}
 \end{split}
\]
For the first equality, the \(p^{-1}\) in the norm-one vacuum cancels the size of the additive Fourier group. The zero vector in the sum of vacua has zero Fourier transform at every \(n\ne0\). For the second, the finite inverse-Laplacian identity says that the sum over \(1\le n<p\) of \(\epsilon^{-kn}/(2-\epsilon^n-\epsilon^{-n})\) equals the displayed Bernoulli polynomial. Applying the cyclic second-difference operator gives \(p\,{\bf1}_{k=0}-1\); the polynomial has this same difference and has mean zero, proving the formula including its constant. In contrast, summing all vacua with coefficient one gives \((p+1)V\), since for each \(x\ne0\) the \(p\) tangent characters cancel. Thus a spherical unweighted Hecke eigenvalue cannot be substituted for the physical weighted evaluations in (6).


## A fixed finite theta module and the dependence on the tangent frame

For clarity one can put all the unweighted values \({\cal H}_{ij}(V_{\lambda,k})\), for all sufficiently large inert primes at once, in one fixed finite list for each pair \(i,j\). Keep the anisotropic rational group \(G=\operatorname{SU}(K^2,X\bar X+Y\bar Y)\). It acts on the two-variable oscillator through the usual global unitary splitting; on the split \(G(\mathbf Q_p)\simeq\mathrm{SL}_2(\mathbf Q_p)\) the special-unitary action is unique, since this group has no characters. At the archimedean place the Gaussian line in the Fock model is \(U(2)\)-stable, hence its character is trivial on \(SU(2)\). At the finitely many old places fix an open compact stabilizing both old Schwartz vectors under the **binary** action (with \(i,j\) fixed); at the remaining good places use the integral stabilizers of the vacuum. The resulting automorphic theta function \(\varphi_{ij}\) on \(G(\mathbf A)\) is left invariant by \(G(\mathbf Q)\), right invariant by this fixed compact-open at the finite places and by \(G(\mathbf R)\). Its quotient is discrete and compact, hence finite. The theta series is evaluated at the original finite vector; passing to the binary group does not project its two old components to a new torus type. [Prasad, *Theta correspondence for unitary groups*, §1, on the splittings and their global analogues](https://www.math.iitb.ac.in/~dprasad/pacific.pdf), [Chan, *Period identities of CM forms*, on the local and global unitary Weil splittings](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/145838/charchan_1.pdf).

Here is the local scalar. In an integral hyperbolic basis \(e,e'\) as above identify the Schrödinger polarization with \(K_p e\). After scaling the second basis vector by a trace-zero unit, \(G\) acts as \(\mathrm{SL}_2(\mathbf Q_p)\) on the two coordinates with the multiplicity space \(K_p\). The quadratic form of this multiplicity space is a rational unit times \(N_{K_p/\mathbf Q_p}\): its polar form is a scalar times the trace of \(x\bar y\), as follows directly from the two original alternating pairings. The compact-invariant unit vector in the new polarization is \({\bf1}_{\mathcal O_{K,p}}\) up to one scalar common to it and its translates, since the original self-dual lattice is integral in the hyperbolic basis. Let \(g_{\lambda,k}\) dilate the first lattice direction by \(p^{-1}\) and the other by \(p\), acting on the translation label so as to take \(L_0\) to \(L_e\). In the Schrödinger function variable this is the substitution \(x\mapsto px\). The even-dimensional quadratic Weil formula for the Levi gives
\[
 \omega(g_{\lambda,k})V
   =\chi_{K_p/\mathbf Q_p}(p)\,p^{-1}
           {\bf1}_{p^{-1}\mathcal O_{K,p}}
   =-V_{\lambda,k}.
\]
Indeed the discriminant character of a unit multiple of the two-dimensional norm form is \(\chi_{K_p/\mathbf Q_p}\); it takes value \(-1\) on \(p\) at an inert place, and the scalar \(p^{-1}\) is the square root of the Jacobian on \(K_p\). One can see directly that the special unitary and quadratic Weil actions agree: their upper unipotents act on the new polarization by the additive character of this same norm form; the corresponding \(\mathrm{SL}_2\)-intertwining action is unique since two lifts differ by a character. The inverse diagonal convention has the same quadratic sign. This identifies \({\cal H}_{ij}(V_{\lambda,k})=-\varphi_{ij}(g_{\lambda,k})\) with the above fixed finite list. [Du–Yang, *Quaternions and Kudla's matching principle*, §2, the Levi action for an even-dimensional quadratic space](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf).

These particular finite-list values are algebraic independently of a choice of CM period for the whole finite class space. Indeed for fixed \(\lambda,k\) sum over \(x\) in the defining formula for \(V_{\lambda,k}\) before Fourier transformation. For \(x\ne0\) the same single multiplication formula as (2) gives the product of the two **individual** reduced values at the labels \(v,\lambda u_k v\) in \(K(E[p])\), with \(a\equiv\overline{\lambda u_k}\bmod p^2\). A change of the integral lift of \(x\) has cancelling phases because \(1+N(\lambda u_k)=0\). Galois over \(K\) therefore permutes the \(x\)'s in the sum, including the fixed \(x=0\) term. Thus \({\cal H}_{ij}(V_{\lambda,k})\in K\) for every attained neighbor. There are finitely many such values over all \(p\); in particular one integer makes all of them integral. This argument is independent of the choice of a basis of classical eigenforms for \(G\).

In (6), after excluding the finitely many denominators of this list, the weight reduces modulo \(p\) to \(k^2/2-1/12\). Its constant part drops on a self-product of either rank-two row since \({\cal H}_{ii}(V)=s_i(0)^2=0\). The coefficient \(k\) has been defined with the original stabilizer and Teichmüller section at every \(\lambda\). Its dependence cannot be ignored when interpreting the remaining sum on the finite module. For example an integral norm-one diagonal \(\operatorname{diag}(s,s^{-1})\) with \(s\equiv1\bmod p\) fixes every residue line and multiplies every line slope by \(s^{-2}\bmod p^2\). The action on its label is \(k\mapsto k+a\); arbitrary \(a\in\mathbf F_p\) occur by (5). The coefficient function \(k^2\) on the neighbor set therefore has a nontrivial first-congruence action even after reduction. An integral algebraic representation of fixed degree in the standard two coordinates, reduced in its usual polynomial lattice, has trivial action of the principal congruence subgroup. Consequently one cannot identify this **coefficient function on the whole neighbor set** with an ordinary unweighted vector or a value depending only on the residue line. A particular contraction with \(\varphi_{ii}\) can annihilate lower-degree changes of the tangent coordinate: for instance the global transposition in (1) accounts for symmetric primitive Fourier values. No assertion that every such quotient is impossible is needed here.

The new arithmetic test thus uses the original theta numerators in a finite module, retains the complete \(p\)-dependent tangent weights and has a fixed denominator. Establishing that the actual weighted integer in (3) fails its bad-prime divisibility for infinitely many \(p\), for at least one fixed original curve, still requires an additional input.


---

## 完整补篇：原切向标架的主同余作用与所有互补Hermite系数

本补篇原稿为 [全部标架的精确判据](../notes/2026-12-08-principal-changes-of-the-tangent-frame-and-all-complementary-hermite-coefficients-in-a-self-product.md)，源提交 e6b00883ba7023924d710d2a983d68c01f5c0b27、blob fda6f6401435bb40b1c2a134ccfcce1e63da97d9。根审与两位独审通过；下文保留全部证明。判据仅决定真实加权配对的标架不变性，未把它当作主目标非零结论。

# Principal changes of the tangent frame and all complementary Hermite coefficients in a self-product

Use the [opposite primitive products, (4)–(6)](../notes/2026-12-08-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md) at a sufficiently large inert \(p\), and take either of the two actual rank-two degree-360 sections \(s=s_i\). Both variables in the product are this same section. Its normalization is the one fixed there: \(s(0)=0\), it is even, invariant under the six rational CM unit rotations, and its first nonzero Taylor term has degree six. Write \(e=p+1,\ J(j)=s^{(j)}(0)\). Put \(a(\lambda,k)={\cal H}_{ii}(V_{\lambda,k})\) for the normalized self-dual vacua in that calculation and take the residues of these fixed-denominator values in \(\overline{\mathbf F}_p\). In fact all these values are rational. Complex conjugation of the two original Gaussian-normalized sections takes the line \(\lambda u_k\) to \(\bar\lambda u_{-k}\). Interchanging the two identical factors takes it to \(\lambda^{-1}u_{-k}\); the reparametrization of \(x\) on the line does not contribute a Weyl scalar since the line is isotropic. We have \(\bar\lambda=-\lambda^{-1}\), and a sign in the second slot fixes the even original section. The values were already shown to lie in \(K\); these symmetries prove the rationality assertion separately at each neighbor. A rotation in \(\mu_6\) in the second slot likewise preserves \(a\).

For \(b=0,1,2\) use the \(k\) moments \(m_b(\lambda)=\sum_{k\in\mathbf F_p}k^b a(\lambda,k)\bmod p\). The contribution to the physical Green trace at one half its second moment uses every residue line. One has
\[
       m_0(\lambda)=0,\qquad
       m_1(u\lambda)=m_1(\lambda)\ (u\in\mu_6),\qquad
       m_1(\lambda^{-1})=-m_1(\lambda).                               \tag{1}
\]
Indeed the exact sum of the normalized vacua over \(k\) for **one** fixed \(\lambda\) equals the unshifted product vacuum by additive orthogonality. Its value is \(s(0)^2=0\). The other two equalities follow from the preceding actual symmetries; the negative sign in the last is on the tangent coordinate.

These relations make all first-principal changes of the original frame cancel in its scalar pairing. There is a sharper question in which one first permits an arbitrary change of residual \(G(\mathbf F_p)\)-frame, \(G=\mathrm{SU}(2)\) for the unramified local Hermitian plane, and then asks whether different lifts of that frame have the same weighted pairing. The answer for this actual section is the following finite criterion:
\[
 \begin{gathered}
 \text{The \(k^2\)-pairing is independent of the lift of every residual frame}\\
 \Longleftrightarrow\quad
  J(j)\,J(e-j)\equiv0\bmod p\quad\hbox{for all }6\le j\le e-6,\ 6\mid j.
                                                                       \tag{2}
 \end{gathered}
\]
The frame changes in this statement act on the neighbor labels in the coefficient polynomial \(k^2\); the global theta functional is fixed. Validity of the right side would establish this particular invariance property. It would not by itself identify a fixed holomorphic algebraic weight carrying the full arithmetic reading. We prove the equivalence without assuming the right side.

## The first tangent moment on a fixed residue line

Keep the same primitive root \(\epsilon\), integer \(c\bmod p\) and physical map \(v\mapsto P_v\) as in (4)–(5) of the opposite primitive products. For a fixed norm-minus-one Teichmüller \(\lambda\) write
\[
 b_\lambda(n)=\sum_{\substack{x\in\mathbf F_{p^2}^\times\\cN(x)=n}}
                  \widehat s([x]/p)\widehat s(\lambda[x]/p),
 \qquad
 M_1(\lambda)=\sum_{k=0}^{p-1} k\,a(\lambda,k).
\]
Here \([x]\) denotes the multiplicative lift. This is a coupled angular sum on one fixed graph, before summing the \(p+1\) distinct graph slopes. By the original tangent Fourier identity and \(m_0=0\) in characteristic zero,
\[
        M_1(\lambda)=
                  \sum_{n\in\mathbf F_p^\times}\frac{b_\lambda(n)}
                                                       {\epsilon^n-1}. \tag{3}
\]
The geometric sum gives \(\sum_{k=0}^{p-1} k\epsilon^{kn}=p/(\epsilon^n-1)\), canceling the \(p^{-1}\) in the normalized vacuum. The sign thus follows the original (5) convention in which the Weyl multiplier is \(\epsilon^{k cN(x)}\). Each \(M_1(\lambda)\) has the fixed denominator of the finite table. To identify its residue one also needs the individual summands in (3) to be integral in the ramified evaluation field, not just this final sum.

Choose integral coordinate \(t=-x/y\) at \(O\) and denote its Néron logarithm by \(z(t)=t+O(t^2)\). Put
\[
 w(t)=\frac1{p^2-1}\sum_{v\in\mu_{p^2-1}}v^{-1}[v](t).
\]
Here \([v]\) in this formula is the CM formal endomorphism for the full unramified quadratic integer \(v\). This is an integral uniformizer with linear coefficient one and \(w([u]P)=u w(P)\) for every \(u\) in that group. Thus in characteristic zero \(z=w+O(w^{p^2})\) by equivariance of the Lie logarithm: all higher exponents are \(1\bmod(p^2-1)\). We only use this Lie expansion for finite coefficients, without evaluating the logarithmic change back at an actual torsion point.

For this fixed \(\lambda\) there is an integral formal germ with Lie expansion
\[
 G_\lambda(t)= s(z(t))s(\bar\lambda z(t)),\qquad
 G_\lambda(t(P_v))=\widehat s(v)\widehat s(\lambda v)
                    \quad (v=[x]/p,\ x\ne0).                        \tag{4}
\]
To justify integrality and the evaluation, use the same \(B=S_Z^{360}\), \(f=s/B\) as in the real cyclotomic descent. Approximate \(\bar\lambda\) by algebraic integers \(a_\nu\) tending to it at \(p\), all congruent to one on the fixed old stabilizers. The multiplication functions \(r_{a_\nu}(t)=B(a_\nu z)/B(z)^{a_\nu\bar a_\nu}\) are integral about \(O\), with constant one: the normalized Cartier divisor of their numerator and denominator is supported away from \(O\) on the good special fiber, and their value at \(O\) fixes the vertical coefficient. Each finite coefficient in the Lie expansion tends to the one of \(B(\bar\lambda z)B(z)\) since \(N a_\nu\to-1\). Coefficientwise convergence therefore gives an integral limit in the \(t\) chart. At \(P_v\) with positive \(t\)-valuation the tails are uniformly small by integrality. The actual rigidifying factor has
\(b(v)b(\lambda v)=r_{a_\nu}(P_v)b(v)^{1+Na_\nu}\) for sufficiently advanced approximations, with full numerator congruence modulo \(p^2\). Its last power tends to one because \(b(v)\) is a principal \(p\)-adic unit and \(1+Na_\nu\to0\). Multiplying by \(f(P_v)f([\bar\lambda]P_v)\) proves (4), including every old factor. All integrality here is at the fixed study place.

Define the polynomial over the residue field
\[
        P_{s,p}(Y)=
         \sum_{\substack{6\le j\le e-6\\6\mid j}}
             \frac{J(e-j)}{(e-j)!}\frac{J(j)}{j!}\,Y^j \pmod p.       \tag{5}
\]
These factorials are all prime to \(p\). Integrality of the individual low jets follows, for example, from the fixed integral polynomial recurrence of the [Hermite degree-360 rows](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md), outside fixed primes. Equation (5) is the coefficient of \(w^e\) of the unaveraged (4) at \(Y=\bar\lambda\). The endpoints vanish because the section has a zero of order six and \(z=w+O(w^{p^2})\). Averaging (4) over the \(e\) norm-one rotations kills all exponents not divisible by \(e\) and retains exactly this coefficient. In particular for a representative \(P_n\) of the original stratum \(cN(x)=n\),
\[
          b_\lambda(n)=
               e\,[w^e]G_\lambda\,w(P_n)^e+O(w(P_n)^{2e})
\]
with integral remainder. Since \(v_p w(P_n)=1/(p^2-1)\) and \(v_p(\epsilon^n-1)=1/(p-1)\), the quotient in (3) is integral, and the indicated error after division has *strictly positive* valuation. The residues of \(w(P_n)^e/(\epsilon^n-1)\) for different \(n\ne0\) are all one common nonzero \(\kappa_p\). Indeed the division-field CM multiplier \(b\) at this unramified LT place sends the norm stratum to \(nN b\) and the chosen \(\epsilon^n\) to \(\epsilon^{nN b}\) by the Weil pairing. Its inertia realizes all such norms (the full first-layer LT inertia is \(\mathbf F_{p^2}^\times\)); it fixes the unramified parameters of \(w\). The choice within each stratum likewise does not change \(w^e\). This argument compares integral residues in a common ramified extension before reducing; it does not replace the unit by an arbitrary variable depending on \(\lambda\) or on \(n\). Consequently
\[
                m_1(\lambda)=-e\,\kappa_p P_{s,p}(\bar\lambda)
                              \quad\hbox{in }\mathbf F_{p^2}.         \tag{6}
\]
The factor \(p-1\) from the \(n\)-sum contributes its residue \(-1\). In particular simultaneous vanishing of all \(m_1(\lambda)\) is equivalent to the coefficient conditions on the right of (2): there are \(e\) different arguments and the degree is strictly less than \(e\).

## First-principal action and the other residual frames

On a norm-minus-one line \(\beta\) write the first column \((1,\beta)\). A special-unitary matrix congruent to the identity modulo \(p\) has modulo \(p^2\) the form \(1+pX\), with \(X\) of trace zero and skew-Hermitian. Its effect on the tangent label at \(\lambda\) is addition of a fixed common coordinate scale times
\[
                \frac{C+(D-A)\lambda-B\lambda^2}{\delta\lambda},
                   \qquad X=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
\]
The scale in (5) of the opposite primitive products is linear and nonzero. By (1), summing \(m_1(\lambda)\), \(\lambda m_1(\lambda)\), or \(\lambda^{-1}m_1(\lambda)\) gives zero, using transposition for the first sum and a nontrivial cube root rotation for the last two. Every principal change of the starting frame therefore preserves \(\sum_{\lambda,k} k^2 a(\lambda,k)\bmod p\): the first correction is twice this linear combination and the second correction is a multiple of \(m_0(\lambda)=0\) for each line.

To treat all residual frames, parametrize their smooth conic by \(\mathbf P^1_{\mathbf F_p}\). The tangent coordinate \(k\) is measured in the rational anisotropic-torus vector field which in the \(\lambda\) coordinate is a nonzero constant times \(\delta\lambda\partial_\lambda\). Its zeros on the geometric projective line are two different degree-two-conjugate points; neither is an \(\mathbf F_p\) point. In a rational affine coordinate \(s\) this vector field is \(H(s)\partial_s\) with \(H\) an irreducible quadratic and nonzero leading coefficient \(H_\infty\); that leading coefficient is the homogeneous value at infinity. The tangent fields of the whole Lie algebra are the \(q(s)\partial_s\) for arbitrary quadratic forms \(q\) of degree at most two. For example the projective action of \(\mathrm{SL}_2\) gives \(c_0+c_1s+c_2s^2\) with all three coefficients free in characteristic \(p>3\). The first congruence subgroup realizes every such infinitesimal action, by lifting the Lie matrix modulo \(p^2\) and smoothness. In particular its shifts in units of the physical frame are \(q/H\).

For a lift of a residual projective matrix \(g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\), define \(H_g(s)=H(as+b,cs+d)\) in the homogeneous binary notation. Reducing the transformation of the \(p\)-level affine fibers gives an affine map
\[
       k\longmapsto J_g(s)k+\beta_g(s),\qquad
       J_g(s)=\det(g)H(s)/H_g(s).
\]
Indeed \(g'(s)=\det(g)/(cs+d)^2\) and the two tangent scales are \(H(s)\) and \(H(gs)\). The offset \(\beta_g(s)\) measures the difference between the chosen Teichmüller basepoints; no vanishing of this offset is assumed. Precomposing with a principal frame change adds \(J_g(s)q(s)/H(s)\). Upon comparing the two squared weights, the terms with \(\beta_g\) and the whole pure squared shift vanish after contraction, since \(m_0(s)=0\) at every line. Independence under all choices of lift of \(g\) therefore requires and suffices that
\[
           \sum_{s\in\mathbf P^1(\mathbf F_p)}
               m_1(s)\frac{H(s)q(s)}{H_g(s)^2}=0
             \quad\text{for all }q.                                  \tag{7}
\]
We suppressed the common nonzero factor \(2\det(g)^2\). Values at infinity in (7) are ratios of homogeneous forms of equal degree.

The conjugate pair of roots of \(H_g\) ranges over all nonsplit pairs as \(g\) varies: the image of the split derived group is \(\mathrm{PSL}_2(\mathbf F_p)\), transitive even on \(\mathbf P^1(\mathbf F_{p^2})\setminus\mathbf P^1(\mathbf F_p)\). For example the stabilizer of one such point in \(\mathrm{PGL}_2(\mathbf F_p)\) is its nonsplit torus of order \(p+1\); the determinants of its representatives have both squareclasses by the finite norm, so the stabilizer index in the derived projective group is the same \(p^2-p\). Extend the \(q\)-coefficients in (7) to \(\mathbf F_{p^2}\) by linearity. For \(H_g(s)\) a multiple of \((s-\gamma)(s-\gamma^p)\) take \(q=(s-\gamma^p)^2\). As \(g\) varies this makes
\[
     D(T)=m_1(\infty)H_\infty+
                  \sum_{s\in\mathbf F_p}\frac{m_1(s)H(s)}{(s-T)^2}
\]
zero at all \(p^2-p\) points \(T=\gamma\). On multiplication by \((T^p-T)^2\) its numerator has degree at most \(2p\). Thus the rational function is identically zero; its double-pole coefficients at the rational points force every \(m_1(s)=0\), and its remaining constant gives \(m_1(\infty)=0\). Conversely these vanishings imply (7) for every frame. This proves (2) by (6). In contrast, the cancellation in the starting frame above needed no such vanishing.

The products in (5) are between original lower Hermite coefficients. Their joint behavior at complementary \(p+1\) weights is not determined by an individual fixed nonzero coefficient. Neither their vanishing nor nonvanishing at varying primes directly supplies a failure of the original integer divisibility in the physical frame.

# The complete Gaussian product on a fixed four-dimensional lattice and its two Cartier steps

**已证明。** 在类数一的 \(K=\mathbf Q(\sqrt{-7})\) 方案中，原 Gaussian \(p\)-去除原函数与完整权一 theta 的乘积可在固定正定空间 \(\mathbf Q(i)\oplus K\) 上逐项读取。一次 \(U_p\) 使用型 \(Q/p\) 的中间格，两次 \(U_p\) 使用自对偶 \(p\)-邻格。所有原 \(137\) 和 \(\ell\) 标都随同一向量搬运。在精度 \(p^a\)，两步输出是研究素数以外水平的特征零调和 theta 形式模 \(p^a\)，权为 \(1+\varphi(p^a)\)。这些等式计算普通投影施于输入时的整个 \(q\)-展开，尚未证明原目标特征系的一阶系数非零。

## The marked product before ordinary projection

Use \(I=\mathbf Q(i), K=\mathbf Q(\sqrt{-7}), r=137\). Let \(p>137\) satisfy \(p\equiv7\pmod8\), \(\chi_{-7}(p)=1,\chi_{137}(p)=-1\). Let \(\ell\) be one of the original ring primes, split in \(I\), inert in \(K\), with \(p^a\parallel\ell+1\) and \(d(\mathfrak p)=1\) for the chosen study-prime ideal. Write \(m=p^a\), let \(R=\mathcal O[Z]/(Z^m-1)\) over an unramified \(p\)-adic coefficient DVR containing \(i\), and use \(q\) for the Fourier variable. The original \(K\)-source at conductor \(r\) has two split horizontal flags and 136 descending flags. Its character on the latter is \(\nu(u)=\mu(u)\) for a fixed quartic character of \(\mathbf F_r^\times\); \(\nu^2\) is the physical quadratic genus. At \(\ell\) retain the digit \(d\) on all \(\ell+1\) lines, including every element in its kernel. Fix the two orderings and the same Artin convention on all ideals.

Let \(G^{[p]}(q,Z)\) be the genuine ideal theta series for \(\nu Z^{d/2}\) with ideals nonprime to \(r,\ell,p\) removed, where \(1/2\) means the inverse of 2 modulo \(m\). Let \(C(q)=(d^{-1}f^{[p]})(q^\ell)\) with zero constant term, for the original level-32 form \(f\) of \(E_1\). These are the inputs occurring in the ordinary computation. In particular if \(G_\alpha,G_\beta\) are its two ordinary refinements at \(p\) before \(p\)-depletion, then \(U_p(CG_\alpha)=U_p(CG_\beta)=U_p(CG^{[p]})\), by the product identity \(U_p(A\,V_pB)=(U_pA)B\) and \(U_pC=0\). Thus the two-step statement below concerns the common input even at \(Z=1\), with the original depletion at \(\ell\). Absolute-squared normalization of a local triple integral is not used.

Take the primary Gaussian generator of each ideal prime to 2, so \(\psi((x))=x\) in the fixed CM orientation. On coefficients prime to \(p\), dividing the Fourier coefficient at \(N_I x\) by its index replaces \(x\) by \(1/\bar x\). Choose a primary Gaussian integer \(\varpi\) of norm \(\ell\), and make the change \(X=\varpi x\). Then the exact norm space and maximal lattice for all \(\ell\) are
\[
 V=I\oplus K,\quad Q(X,y)=N_I X+N_K y,\qquad
 L=\mathbf Z[i]\oplus\mathcal O_K .
\]
The entire \(CG^{[p]}\) is the series
\[
 \frac12\sum_{v=(X,y)\in L}
 \Phi^{(p)}(v)\phi_p(v)\,q^{Q(v)},\qquad
 \phi_p(v)=
 \begin{cases}\bar\varpi/\bar X,& p\nmid N_I X,\ p\nmid N_K y,\\
 0,&\text{otherwise}.
 \end{cases}                                                     \tag{1}
\]
The tame function \(\Phi^{(p)}\) imposes \(\varpi\mid X\), \(X/\varpi\) primary and prime to 2, \(y\) prime to \(r\ell\), and multiplies by \(\nu((y))Z^{d((y))/2}\). The class number of \(K\) is one and its two units give the factor \(1/2\). In the split \(r\)-coordinates the character is \(\mu(y_1/y_2)\); removing either zero coordinate gives precisely the descending-unit test. At inert \(\ell\) the digit is the original logarithm on \(y/\bar y\) in the finite norm-one torus. Rational signs from the generator \(y\mapsto-y\) have trivial digit. This proves (1) by multiplication of the two ideal expansions. In particular, on its \(q^{p^b}\) shell \(N_K y\equiv p^b\bmod\ell\), since \(N_I X\) is a multiple of \(\ell\). If \(\mathfrak p=(\beta)\), then \(y/\beta^b\bmod\ell\) has norm one and the additive identity \(d((y))=b\,d((\beta))+d((y/\beta^b))\) retains both terms. A change of Gaussian choice conjugates the finite marking and its unit multiplier together. Finite linear combinations of fixed tame Schwartz functions can be kept termwise throughout what follows. In particular the constructions preserve any already specified tame degeneration; (1) states explicitly which scalar \(q\)-series is being computed.

## Two exact lattice identities

Let \(B(v,w)=Q(v+w)-Q(v)-Q(w)\). At \(p\) this lattice is self-dual. Its reduction has nonsquare discriminant 7, since \(I\) is inert and \(K\) is split. Writing \(y=(y_+,y_-)\), the projective isotropic lines of \(L/pL\) have in the chart \(y_-=1\) the coordinates
\[
 D_t=(t,-t t^p,1),\quad t\in\mathbf F_{p^2},
\]
and there is one further line at \(y_-=0\). Thus exactly \(p^2-1\) lines have nonzero Gaussian coordinate. Any primitive vector on a shell whose norm is divisible by \(p\) and whose Gaussian coordinate is a unit automatically has both \(K\)-coordinates units. In the reverse direction, the original function is identically zero on \(pL_p\).

For each isotropic line \(D\) put \(M_D=\{v\in L:v\bmod p\in D\}\), and use \(Q/p\) on it. The form has integral values there. The first exact identity is
\[
 U_p(CG^{[p]})=\tfrac12\sum_D\ \sum_{v\in M_D}
       \Phi^{(p)}(v)\phi_p(v)\,q^{Q(v)/p}.                       \tag{2}
\]
Indeed every primitive input of norm \(pn\) selects its single line, and all imprimitive terms have weight zero. Locally split off a hyperbolic pair \(e,f\) with \(e\) lifting \(D\) and \(B(e,f)=1\). The orthogonal binary complement \(A\) is unimodular and anisotropic modulo \(p\). In \(M_D\) the basis consists of \(e,pf,pA\); for \(Q/p\) the Jordan decomposition thus has a unimodular hyperbolic plane and \(pA\). Such a local isotropic lift follows by Hensel lifting any nonzero isotropic vector in the nonsingular special quadric. This intermediate genus has determinant valuation 2 in the displayed lattice. It is relevant when distinguishing the roots \(+i,-i\) at \(p\).

For the second identity use the usual integral \(p\)-neighbor
\[
 L_D=\{v\in L:B(v,e_D)=0\bmod p\}+\mathbf Z\,e_D/p ,
\]
where \(e_D\) is a primitive lift of \(D\) with \(Q(e_D)=0\bmod p^2\). Such an integral lift follows from smoothness of the quadric and reduction modulo \(p^2\). Changing it by another such lift with the same reduced generator adds an element of the first summand to \(e_D/p\), and changing the generator does not change the lattice. Away from \(p\) the lattice is \(L\), and at \(p\) it is self-dual, with basis \(e/p,pf,A\) in a local isotropic frame. In particular \(pL_D\subset L\). Then
\[
 U_p^2(CG^{[p]})
    =\tfrac12\sum_D\ \sum_{w\in L_D}
      \Phi^{(p)}(pw)\,\phi_p(pw)\,q^{Q(w)}.                      \tag{3}
\]
To check this, write a primitive \(v\in L\) with \(Q(v)\in p^2\mathbf Z\) and \(v\bmod p\in D\) as \(v=z e_D+p b\) with \(z\in\mathbf Z_p^\times\) locally. Reduction of \(Q(v)\) modulo \(p^2\) gives \(B(e_D,b)=0\bmod p\); this is exactly \(v/p\in L_D\). The reconstruction from \(w\) is \(v=pw\). Duplicate imprimitive terms have zero weight. This also controls iteration: the transported function \(w\mapsto \phi_p(pw)\) vanishes on \(pL_D\), since \(p^2L_D\subset pL\), and restriction along an immediate reverse neighbor again evaluates the original function on \(pL\). Equations (2)–(3) preserve the local \(137\) character and \(\ell\) digit on the actual argument \(v\), including under transport; replacing them by a free character on the next vertex would compute a different series.

## A classical form of weight \(1+\varphi(p^a)\) at the original precision

Put \(b=(p-1)p^{a-1}\), \(d_0=b-1\). Let \(\beta_D\in\mathbf F_{p^2}^\times\) be the Gaussian coordinate of a chosen generator of one of the \(p^2-1\) lines with nonzero such coordinate. Let \([\bar\beta_D]\) be the Teichmüller lift of its conjugate. All \(w\in L_D\) satisfy \(pw\bmod p\in D\). On the unit locus,
\(\overline{X(pw)}/[\bar\beta_D]\) is a unit with residue in \(\mathbf F_p^\times\). Hence its \(b\)-th power is \(1\bmod p^a\). On the complementary locus \(\overline{X(pw)}^{d_0}\) vanishes modulo \(p^a\), because \(d_0\ge a\). For a nonzero residual Gaussian component on an isotropic line both \(K\)-coordinates are nonzero. It follows everywhere on \(L_D\) that
\[
 \phi_p(pw)\equiv
   \bar\varpi\, [\bar\beta_D]^{-b}\,\overline{X(pw)}^{\,d_0}
                        \pmod {p^a}.                              \tag{4}
\]
The two omitted lines contribute zero in (3). Changing the generator of \(D\) multiplies its Gaussian coordinate by an element of \(\mathbf F_p^\times\), whose Teichmüller lift has \(b\)-th power 1, so the scalar in (4) is independent of that choice.

View \(\overline{X(pw)}\) as a characteristic-zero linear polynomial in the four rational coordinates, with coefficients in \(I\). It is an antiholomorphic coordinate in the Gaussian plane and independent of the \(K\)-plane. It is isotropic for the dual quadratic form; all its positive powers are harmonic. Choose compatible algebraic realizations of the finite Teichmüller roots; the congruence uses the specified \(p\)-embedding. Equations (3)–(4) express the entire two-step output modulo \(p^a\) as a sum of genuine classical harmonic theta series of degree \(d_0\). Their weight is \(2+d_0=1+\varphi(p^a)\), in particular \(p\) at the first precision. Their level can be chosen prime to \(p\). Indeed each underlying \(L_D\) is still self-dual at \(p\), every finite marking \(\Phi^{(p)}(pw)\) is locally constant away from \(p\), and the replacement at \(p\) is a global harmonic polynomial. More explicitly, separate the finite marking into cosets of \(M L_D\) for a single tame integer \(M\). Poisson summation for the polynomial times the positive Gaussian gives the standard theta transformation on the discriminant module, with weight \(2+d_0\); the component level divides a fixed multiple of the level of \(M L_D\), with the possible dyadic factor prime to \(p\). The discriminant groups are prime to \(p\) by local self-duality. The root-of-unity scalars and the group-ring coefficients amount to finite scalar extensions or linear combinations. [Walling, *The Eichler commutation relation for theta series with spherical harmonics*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/63/3/107781/the-eichler-commutation-relation-for-theta-series-with-spherical-harmonics)

There is also a finite calculation, for each fixed \(p,a,\ell\), of the ordinary projector on this input. After reduction modulo \(p^a\), the transported local weights in (3) are functions on \(L_D/p^aL_D\): \(pL_D\subset L\) ensures that evaluating the preceding weight at \(pw\) respects that level. The same holds after arbitrary iteration. Take representatives for the genus of the positive lattice \(L\) with the specified finite tame markings, retaining the actual isometry action on marks and on functions. There are finitely many such marked classes; one can equivalently work at a fixed full congruence level away from \(p\) that stabilizes the given tame test, allowing every transported mark. The transport in (3) is an endomorphism of a finite module of \(R/p^aR\)-valued functions at \(p\) on these classes, including the finite prime-to-\(p\) action of multiplying the argument by \(p\) on the tame markings. On weights vanishing on imprimitive vectors it realizes \(U_p^2\) under theta summation. Powers of an endomorphism of a finite module eventually give its ordinary idempotent along sufficiently divisible exponents. Thus \(U_p^{2n!}\) on (1) can be taken inside this finite marked calculation. Formula (2) is available when one further odd power is needed. The resulting classical tame-level representative and the ordinary operator concern the input before projection to the specified higher CM eigenline; an unrelated eigenprojection has not been inserted.

## Two fixed fields of this model

In the rational basis \(1,i,1,\sqrt{-7}\) the form is \(\langle1,1,1,7\rangle\). Its even Clifford algebra has center \(F_0=\mathbf Q(\sqrt7)\) and quaternion generators from the first three basis vectors giving \((-1,-1)\otimes F_0\). The two real places are ramified; at 2, ramified of degree two in \(F_0\), the local scalar extension doubles the invariant \(1/2\), so every finite place is split. The binary fields coincide after extension: \(H=F_0(i)=F_0 K\). Its class number is 1. Its discriminant is \((-4)(-7)28=784\) by the biquadratic discriminant formula, and the Minkowski bound is below 5. There is no prime of norm 3, since 3 is inert in both quadratic imaginary subfields. The algebraic integer \((-1+\sqrt{-7})/2+i\) has relative norm \(-(1+\sqrt{-7})/2\) over \(K\), hence absolute norm 2. All primes above 2 are its conjugates and are principal. An ideal of norm 4 is either supported over 2 or has a single prime of norm 4 over 2, and in this Galois field all the primes over 2 have norm 2. These facts settle the bound. The maximal torus in a further theta calculation can therefore be studied over fixed fields, but its actual level-\(\ell\) markings and the final CM eigenprojection still require their own integral comparison.

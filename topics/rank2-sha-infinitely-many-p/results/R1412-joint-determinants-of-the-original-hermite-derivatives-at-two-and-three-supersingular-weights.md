# R1412 — 原两行与三行Hermite行列式的联合五阶和九阶整门

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md)。以下保留全部证明正文。

# Joint determinants of the original Hermite derivatives at two and three supersingular weights

Put \(E:y^2=x^3+1\), \(z=\int dx/(2y)\) at its origin, and \(E_c:y^2=x^3+c\). We use the following three fixed sections on \(E\), in their indicated physical coordinates:
\[
 \begin{array}{c|c|c}
 i&s_i(z)&d_i\\ \hline
 A&-27s_{225}(2z)/64&360\\
 B&h_{-200}(\delta z)&360\\
 D&\sigma(z)^{72}P_1(x(z)^3)&72
 \end{array}
\]
Here \(\delta=\sqrt{-3}\); the last row is the full old section for \(E_{-648}\), with its nonzero fixed scalar absorbed as in the [two integral degree-72 polynomials, (1)](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). The first two rows and their two original references are specified in [the six-divisible weights](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md). Each section has zero constant term, is invariant under the sixth roots of unity and belongs to the indicated symmetric theta line with trivial semicharacter. Write \(J_i(n)=s_i^{(n)}(0)\), retaining the full invariant derivative. These are fixed algebraic sequences. All valuations are normalized by \(v(p)=1\), with \(v(0)=+\infty\).

Take an inert \(p\ge17\), put \(e=p+1,\ q=p^2\), and omit the fixed finite set for the actual primitive comparisons, normalized row constants, integral models and coefficient fields. In particular \(p\nmid d_i\). We use one unramified coefficient ring \(\mathcal O\) at the common physical place. For \(j\ge1\) put
\[
       b_p(j)=v(j!)+v{\binom{ej}{j}} .
\]
For \(k\ge1\) and a subset \(I\) of two or three of the displayed rows, let \(r=|I|\) and define
\[
 \Delta_I(p,k)=
      \det\big(d_i^{-jk}\,J_i(jek)\big)_{i\in I,\;1\le j\le r}.
\]
Alternating the rows changes only its sign. If **all the curves in \(I\)** have infinite usual \(\Sha(E_c/\mathbf Q)[p^\infty]\), then
\[
 \boxed{\quad
 v(\Delta_I(p,k))\ \ge\
 \begin{cases}
      5(1+v(k))+b_p(k)+b_p(2k),&r=2,\\
      9(1+v(k))+b_p(k)+b_p(2k)+b_p(3k),&r=3 .
 \end{cases} \quad}                                                     \tag{1}
\]
For \(I=\{A,B\}\) the factors \(d_i^{-jk}\) can be omitted since their column factors are units. For three rows the unequal degrees are retained. At \(k=1\) these are two fixed Casoratians in \(n=p+1\), with entries \(d_i^{-j}J_i(jn)\). Each factorial and binomial correction then has valuation zero. A valuation below the indicated bound certifies that at least one specified usual primary group is finite. The two bounds use the joint variations at the different weights; adding the separate bad estimates would give only \(4(1+v(k))\) and \(6(1+v(k))\) before the factorial terms.

## A common sixfold frame and integral Taylor estimates

Define, for any displayed even degree \(d\),
\[
  B_d(z)=\sigma(z)^d x(z)^{d/2},\qquad
  \beta_{d,p}=p[z^e]\log B_d(z)=d\,\beta_p .
\]
This sixfold-invariant frame has \(B_d(0)=1\); \(\sigma(z)=z+O(z^7)\), \(x(z)=z^{-2}+O(z^4)\). The quotient \(f_i=s_i/B_{d_i}\) is an elliptic function regular at the origin, integral there outside the fixed exclusions: \(B_d\) is a section of the same line, with divisor supported at \(x=0\) and nonzero rigidification at the origin. Its actual ratio with \(s_i\) is rational over a fixed number field. The normalization by \(B_d\) is common per unit of degree. In particular no isogeny of degree five between the two displayed lines is required.

Writing \(D=d/dz\), use \(D^2x=6x^2,\ (Dx)^2=4(x^3+1)\) to obtain
\[
                  (\log B_d)''=-2d/x^2 .
                                                                        \tag{2}
\]
The series \(\log B_d\) starts at degree six. All its exponents are divisible by six. The supersingular Cartier identity \(D^{p-1}x=-\kappa_p\) has
\(\kappa_p=\binom{(p-1)/2}{(p-2)/3}\ne0\bmod p\). Since
\(-2/x^2=-x+\tfrac12D(Dx/x)\) and \(D^p=0\) on the function field modulo \(p\), (2) implies \(\beta_{d,p}\equiv-d\kappa_p\bmod p\), by \((p+1)!/p\equiv-1\bmod p\). The rational identity may be differentiated at the generic point and evaluated after cancellation because \(1/x^2\) is regular at the origin. Thus \(\beta_p\) and every \(\beta_{d_i,p}\) are units.

For a row \(s\) of degree \(d\) define
\[
 a_j=p^j[z^{ej}]\,e^{-\beta_{d,p} z^e/p}s(z),\qquad
 \mathcal D_s(X)=\sum_{j\ge0}(X)_j\,\beta_{d,p}^{-j}a_j,\qquad
             (X)_j=X(X-1)\cdots(X-j+1).
\]
These expressions use the original Lie coefficients even though the \(a_j\) belong to the unramified ring. For the three-row result we will need the following uniform bounds, including the terms of arbitrarily high index:
\[
 v(a_j)\ge j\quad(0\le j\le5),\qquad
 v(a_j)\ge
 j\left(1-\frac1{p-1}-\frac{p+1}{6(p-1)}\right)
           \quad(j\ge0).                                               \tag{3}
\]
In particular \(v(a_j)\ge\min(j,5)\) for all \(j\): the parenthesis is at least \(3/4\) for \(p\ge17\), and for \(j\ge6\) the unramified valuation is integral.

For details, in \(t=-x/y\) the formal exponential \(t(z)=z+\cdots\) has its coefficient of \(z^\ell\) of valuation at least \(-(\ell-1)/(q-1)\). This follows by induction in \([p](t(z))=t(pz)\): apart from the linear term, coefficients of \([p]\) below degree \(q\) are divisible by \(p\), whereas a term of degree at least \(q\) pays the one power of \(p\) lost on dividing by \(p^\ell-p\). Consequently the coefficient of \(z^n\) in a formal integral function of \(t(z)\) is at least \(-n/(q-1)\), and is integral for \(n<q-1\). This applies both to \(1/x^2\) and to \(f_i\). [Formal exponential estimate and supersingular Cartier constant](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md).

Put \(L_d(z)=\log B_d(z)-\beta_{d,p}z^e/p\). For a nonzero coefficient at \(n\), one has \(6\mid n,\ n\ge6,\ n\ne e\); by (2) its denominator costs at most \(n/(q-1)+v(n(n-1))\). For every such \(n\)
\[
            (p-1)v(n(n-1))+1\le n/6.                                 \tag{4}
\]
If \(v=0\) this is immediate. If \(v=1\), the first remaining multiple of six divisible by \(p\) is \(6p\) and the first with \(p\mid n-1\) after deleting \(e\) is \(7p+1\). If \(v=h\ge2\), \(n\ge p^h\); for \(p\ge17\), \(p^2\ge6(2(p-1)+1)\), and multiplying the resulting lower bound by \(p\) pays each further increment of \(h\). This proves (4). A term \(([z^n]L_d)^b/b!\) in \(\exp L_d\) therefore costs at most
\(bn/(q-1)+bn/(6(p-1))\), using \(v(b!)\le b/(p-1)\) **once for that multiplicity**. Summing over the distinct \(n\) and multiplying by \(f_i\) gives the same linear cost for any coefficient of \(\exp(L_d)f_i\). Taking degree \(ej\) and multiplying by \(p^j\) proves the second estimate in (3).

Through total degree \(5e\), both \(1/x^2\) and \(f_i\) have integral Lie coefficients, since \(5e<q-1\). The only possible \(p\)-factor in \(n(n-1)\) for positive six-divisible \(n\le5e\) was at \(n=e\), and that coefficient of \(L_d\) is identically zero. Every nonconstant term of \(L_d\) has order at least six, so each factorial in the exponential up to this cutoff has index at most \(5e/6<p\). All the coefficients in the indicated range are integral before multiplication by \(p^j\). This gives the first bound, closing both the low window and its infinite tail.

The signed-comparison argument can now be applied in these frames. At any nonnegative integer \(k\), expanding \(\exp(\beta_{d,p}z^e/p)\) gives the exact identity
\[
         \mathcal D_s(k)
            =\frac{p^k k!\,J_s(ek)}{(ek)!\,\beta_{d,p}^k}.            \tag{5}
\]
The sup norm of \((X)_j\) in \(\mathcal O\langle X\rangle\) is at most one, so (3) makes \(\mathcal D_s\) an integral Tate series on the closed unit disk. Write it in **ordinary Taylor powers** as \(\mathcal D_s(X)=\sum_{\ell\ge0}c_{s,\ell}X^\ell\). In the \(j\)-th falling factorial all Taylor coefficients are integers and the degree is \(j\). Coefficient by coefficient (3) therefore gives
\[
           v(c_{s,\ell})\ge\min(\ell,5),\qquad
             c_{s,\ell}\longrightarrow0\ \text{\(p\)-adically}.       \tag{6}
\]
For any same-degree reference of center one the argument also gives \(a_0=1\) and all \(a_j,\ j>0\), divisible by \(p\), hence \(\mathcal D_{\rm ref}(k)\equiv1\bmod p\). In particular the beta in (5) need not equal on the nose the beta obtained with the former translated two-torsion frame. Their residues coincide; a change of frame introduces a power of a principal unit and the original \(J\)'s are preserved in (5).

## Where the ordinary Taylor linear coefficient vanishes

For \(i=A,B\), the actual signed comparison, its integral rank-zero reference, and the even corank lower bound for an infinite usual primary give, for every \(k\ge1\),
\[
              v(\mathcal D_{s_i}(k))\ge2(1+v(k))
                   \quad\text{if its usual primary is infinite}.     \tag{7}
\]
Indeed \(\mathcal D_{s_i}(k)/\mathcal D_{\rm ref}(k)\) is the ratio of the two full Hermite derivatives in the same frame, and its square, up to a unit at this prime, has valuation at least \(4(1+v(k))\). Here the valuations refer to the original finite and infinite test rows. [All-six signed comparison](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md), [original signed specialization](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md).

For the degree-72 row it suffices throughout to use \(k=2p^h\). Then \(12\mid ek\) at every inert \(p\). The signed bound for \(E_{-648}\), with \(E_{5625}\) in the primitive comparison, says \(v(H_{-648}(ek)/H_{5625}(ek))\ge4(1+h)\). In the actual degree-360 reference frame for \(E_{5625}\),
\(v(H_{5625}(ek))=2 b_p(k)\). On the degree-72 physical row,
\(v(H_{-648}(n))=2v(J_D(n))\) away from fixed primes for \(12\mid n\). For the latter equality, Yang's finite norm at a matching weight is a fixed scalar times \((4\pi)^n J_D(n)^2 a^{-2n}/n!\) with fixed archimedean coordinate scale \(a\); the primitive \(H\)-normalization multiplies by \(n!\) times a fixed constant and an \(n\)-th power. The real old Hermite vector gives its square in this normalization. In the resulting expression \(H_{-648}(n)=A B^nJ_D(n)^2\) the two constants can be chosen algebraic: two distinct nonzero matching weights give algebraic \(B^{n_1-n_0}\) and then \(A\). Such weights are present by the original simultaneous auxiliary-prime nonvanishing at large matching weights. This exact fixed-weight-class comparison preserves both the local degree-72 choice and the primitive arithmetic normalization. [Yang's original Hermite norm](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md), [physical four-division row](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md), [absolute reference formula](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), [simultaneous nonvanishing at a fixed auxiliary prime](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md).

From (5) and \(v((ek)!)-k-v(k!)=b_p(k)\), the preceding estimates give \(v(\mathcal D_{s_D}(2p^h))\ge2(1+h)\) if the usual primary for \(E_{-648}\) is infinite. All target series satisfy \(c_{s,0}=0\) exactly. The limit of \(\mathcal D_s(k)/k\) along the indicated sequence \(k\to0\) is \(c_{s,1}\), by its Tate expansion; (7) and its \(D\)-row version force \(c_{s,1}=0\). Thus each actual bad row belongs to \(p^2 X^2\mathcal O\langle X\rangle\). Division by \(X^2\) shifts the integral Taylor coefficients and preserves their convergence to zero, and (6) pays the simultaneous division by \(p^2\). In particular its reduction after these two divisions is the **constant** \(c_{s,2}/p^2\bmod p\). Pointwise division of congruences at nonzero integers alone would not supply this statement about the integral Tate series.

## Alternating the matched specializations

Form the determinant of the Tate functions \((\mathcal D_{s_i}(jX))\) with \(j=1,\ldots,r\). Expand its rows in their Taylor coefficients. For all rows with \(c_{s,1}=0\) the exponents occurring start at two. A tuple with two equal exponents contributes zero after alternation. More explicitly the summand at \(\ell_1<\cdots<\ell_r\) is
\[
 \det(c_{s_i,\ell_a})_{i,a}\,
       \det(j^{\ell_a})_{a,j}\ X^{\sum_a\ell_a}.
\]
One may truncate the input Taylor series first and then pass to the limit in the Tate algebra. The second determinant is an integer, and the first has valuation at least \(\sum_a\min(\ell_a,5)\). For two rows, both the sum of exponents and the valuation contribution are at least \(2+3=5\). For three they are at least \(2+3+4=9\). Consequently the determinant belongs to \(p^w X^w \mathcal O\langle X\rangle\) for \(w=5\) or \(9\). Evaluating at \(k\) gives \(w(1+v(k))\). In (5) factor \(p^{jk}(jk)!/((ejk)!\beta_p^{jk})\) from its \(j\)-th column. Its valuation is \(-b_p(jk)\) since \((ejk)!=(pjk)!(jk)!\binom{ejk}{jk}\). The matrix remaining inside is exactly \((d_i^{-jk}J_i(ejk))\). This proves (1).

For comparison, merely imposing \(J_i(e)/e!\in p\mathcal O\) on each row gives \(a_1\in p^2\mathcal O\), and gives \(v(c_{s,1})\ge2\) by (3). Those congruences alone retain the exponent-one column. Alternation then guarantees only \(p^4X^3\) for two rows and \(p^7X^6\) for three. The stronger ranges in (1) use the exact vanishing forced by the whole usual primary condition. No auxiliary-place nonzero determinant, nor nonvanishing as a characteristic-zero number, asserts that its valuation at the study prime lies below either bound.


---

## 同号补篇：同一个固定行列式在全部充分大有理素数处的整门

完整源稿提交28e74815b8cc35afdac8ccc588c2d24d775a9de9，blob 9247bda690a0c157717a59bb5952f40b4d7b013c；根与独立审查已核对原普通测度、全非单位误差及两种分解型的同一固定定标。

# The same fixed determinants at both reduction types

Use the original degree-360 Hermite rows \(J_A,J_B\) for \(E_{225},E_{-200}\) and the degree-72 row \(J_D\) for \(E_{-648}\), in their physical Néron charts, as in [the supersingular determinant bounds](../notes/2026-12-08-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md). Make the following fixed change on the sequence of even derivatives:
\[
       K_A(n)=J_A(n),\qquad K_B(n)=J_B(n),\qquad
       K_D(n)=5^{n/2}J_D(n).
\]
The third factor is an ordinary integer. No map of elliptic curves of degree five is involved. For **every** positive even \(n\) define one fixed algebraic array and its minors
\[
               U_I(n)=\det(K_i(jn))_{i\in I,\;1\le j\le r},
       \qquad I\subset\{A,B,D\},\quad r=|I|\in\{2,3\}.
\]
Put \(w_2=5,w_3=9\), and \(\varepsilon_p=(\frac{-3}p)\) for \(p>3\). For every sufficiently large rational prime \(p\) where all the curves indexed by \(I\) have infinite **usual** \(p\)-primary Tate–Shafarevich group, one has, simultaneously for all \(h\ge1\),
\[
 \begin{split}
 v_p U_I\big(2(p-\varepsilon_p)h\big)
 &\ge w_r(1+v_p h)\\
 &\quad+\begin{cases}
    \displaystyle\sum_{j=1}^r\left(v_p((2jh)!)
            +v_p\binom{(p+1)2jh}{2jh}\right),&\varepsilon_p=-1,\\
    0,&\varepsilon_p=1 .
  \end{cases}                                                     \tag{1}
 \end{split}
\]
The only exceptions in this statement are the finitely many fixed primes of the models, normalizations, old conductors and applicable ordinary or supersingular comparison theorems and the numerical cutoff \(p\ge17\). There is no condition on a split Frobenius class in the auxiliary old-mark field. We give the ordinary argument independently of any Fourier-transform identity that needs that condition. The factor two in the sampling index protects both the original twelve-divisible weights and the Teichmüller part of the fifth-power correction.

### Supersingular primes

Use \(e=p+1\), \(\beta_{d,p}=d\beta_p\) and the Tate functions (5) of the preceding note. For the degree-360 rows evaluate them at \(2X\). For the degree-72 row replace that series by
\[
                  (5^{p-1})^X\,\mathcal D_{s_D}(2X).
\]
This principal-unit power is defined by its ordinary exponential over \(\mathbf Z_p\). Its coefficient of \(X^\ell\) has valuation at least \(\ell-v_p(\ell!)\ge\min(\ell,5)\) for \(p\ge17\) (including \(\ell=0\)); the coefficients tend to zero. Convolution therefore preserves the bounds \(\min(\ell,5)\) on the Taylor coefficients, since \(\min(a,5)+\min(b,5)\ge\min(a+b,5)\). It also preserves a zero constant and linear term. If the \(D\)-row is present, the equality of its specialization to the same column factor as those of the other rows follows from
\[
       \frac{5^{(p+1)X}}{5^{2X}}=(5^{p-1})^X
                         \qquad(X\in\mathbf Z_{\ge0}).
\]
Indeed at \(n=2(p+1)X\) its fixed normalization is \(5^{n/2}\), whereas the change from \(\beta_{72,p}\) to \(\beta_{360,p}\) costs \(5^{-2X}\). This equality on integral \(X\) suffices; no analytic meaning is assigned to \(5^X\) alone. At the \(j\)-th column \(X=jh\), every row's remaining scalar is
\[
       \frac{p^{2jh}(2jh)!}{(2ejh)!\,\beta_{360,p}^{\,2jh}},
\]
of valuation \(-v_p((2jh)!)-v_p\binom{2ejh}{2jh}\). Now alternate the normalized Taylor rows with exponents \(2,3,\ldots\) as in the preceding note. Their determinant belongs to \(p^{w_r}X^{w_r}\mathcal O\langle X\rangle\); dividing the displayed column factors proves the inert line of (1).

### All ordinary primes and the nonunit part of a moment

Let \(p\) be any sufficiently large split prime. Fix one of the two ordinary embeddings. All sections here are formalized on the same curve \(E_1\) using \(dz=dx/(2y)\). Over the integers of the completed maximal unramified extension choose one isomorphism \(\widehat{\mathbf G}_m\to\widehat E_1\), taking the Néron Lie coordinate to \(z=\Omega_*\log(1+T)\), where \(\Omega_*\) is a unit. Each \(s_i\) gives a bounded integral Amice measure \(\mu_i\) on \(\mathbf Z_p\) in this single frame. For completeness, on \(E_1\) the ordinary normalized odd integral sigma series satisfies \(-D^2\log\sigma_p=x+c\). The order-three automorphism and uniqueness in Mazur–Stein–Tate force \(c=0\); oddness and its leading coefficient then identify the Lie expansion with the fixed \(\sigma(z)\). For every indicated degree the section \(\sigma^d x^{d/2}\) is an integral unit in \(t=-x/y\): use the integral series \(\sigma_p(t)/t\) with unit constant and \(t^2x(t)\) with unit constant. The remaining factor \(s_i/(\sigma^d x^{d/2})\) is the fixed elliptic function integral and regular at \(O\) outside the fixed exclusions. This gives all three integral Amice series on composition with the formal-group isomorphism. This part uses only ordinary good reduction; the congruence \(\pi,\bar\pi\equiv1\) modulo the old level in the separate opposite-cell identity was required for its specific finite Fourier identification. [Mazur–Stein–Tate, Theorem 1.3](https://ems.press/content/book-chapter-files/27479), [the ordinary measure construction, (1)](../notes/2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md).

For every positive integer \(n\) we then have
\[
       \int_{\mathbf Z_p} x^n\,d\mu_i(x)=\Omega_*^n J_i(n),\qquad
       \int_{p\mathbf Z_p}x^n\,d\mu_i(x)\in p^n\mathcal O .        \tag{2}
\]
The second assertion uses boundedness of the actual measure, since \(x^n/p^n\) is integral and continuous on \(p\mathbf Z_p\). It permits the entire nonunit part to be retained as a quantified error at every positive weight. No evaluation of its individual old translates is being extended to a new ray.

Use the ordinary Katz bound in the same primitive central normalization. For any of these three curves at its split good prime, a whole infinite usual primary gives Selmer corank at least four. The augmentation order of its \(\mathfrak q\)-Katz series on the anticyclotomic line is at least this corank. The reasons for this ordinary input are the CM main conjecture for the \(\mathfrak q\) branch, the usual Selmer restriction to \(K\) identified with one of the conjugate summands, and injectivity of restriction on its tame nontrivial \((p-1)\)-inertia to the pro-\(p\) anticyclotomic extension. These checks apply to each fixed sextic twist after the fixed bad exclusions; its old Hecke character has exponent dividing six. The Katz measure in the primitive ordinary differential frame is integral before restriction. At \(n=(p-1)b>0\) its anticyclotomic parameter has valuation \(1+v_p b\), and each of the two omitted ordinary Euler arguments has valuation \(n>0\). The factors one minus these arguments are units. Thus for the bad row
\[
                     v_p H_i((p-1)b)\ge4(1+v_p b).                  \tag{3}
\]
No condition at the constant Euler factor of a rank-zero reference is needed. [Integral primitive interpolation and augmentation bound, (4)–(5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), [ordinary test on the two scalar-five axes](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md).

Take \(b=2p^a\). The weight satisfies \(12\mid n\) throughout. The fixed algebraic calibration \(H_i(n)=A_i B_i^nJ_i(n)^2\) with \(A_i,B_i\) units outside fixed primes holds for the two scalar-five rows and for the degree-72 row in this weight class, as proved in the preceding note. Consequently (3) implies
\[
                  v_p J_i(2(p-1)p^a)\ge2(1+a).                     \tag{4}
\]
All three rows in (4) use the full Hermite derivative, including its original factorial. There is no division by a varying reference moment.

Now define
\[
   M_i(X)=\int_{\mathbf Z_p^\times}
        \exp\!\big(X\log(x^{2(p-1)})\big)\,d\mu_i(x)
           \quad\in\mathcal O\langle X\rangle .
\]
The logarithm here belongs to \(p\mathbf Z_p\); the coefficient at \(X^\ell\) is integral of valuation \(\ge\ell-v_p(\ell!)\ge\min(\ell,5)\) for \(p\ge17\). This bound tends to infinity with \(\ell\) in its first form, proving the uniform convergence needed for termwise integration. Applying (2) and (4) along \(X=p^a\) gives \(v_p M_i(p^a)\ge2(1+a)\) for a bad row: the omitted term has valuation at least \(2(p-1)p^a\ge2(1+a)\). First let \(a\to\infty\) to get \(M_i(0)=0\). Then divide by \(p^a\) and take the same limit, getting \(M_i'(0)=0\). These implications apply at every split prime under consideration, even when an opposite-cell formula has not identified the mass of the zero residue class there.

Retain \(M_A,M_B\) and multiply \(M_D\) by the integral exponential \((5^{p-1})^X\). The constant and linear vanishings and the stated Taylor bounds are preserved. For integers \(X=jh>0\) these functions now specialize to
\[
             \Omega_*^{\,2(p-1)jh}K_i(2(p-1)jh)
                        \pmod {p^{\,2(p-1)jh}\mathcal O},
\]
using the full nonunit error of (2). All entries are integral, so the determinants of the integral rows and of these full scaled derivatives agree modulo \(p^{2(p-1)h}\). The bound \(2(p-1)h\ge w_r(1+v_p h)\) holds for \(p\ge17\): \(p^a\ge a+1\) and \(h\ge p^{v_p h}\). Alternating the Taylor expansions, with the same distinct exponents as in the inert proof, gives (1) after removing the common unit in each column. This completes the all-prime comparison. A proof that one of these fixed determinants actually falls below its bound at infinitely many study primes is still needed for an infinite-prime finiteness conclusion.

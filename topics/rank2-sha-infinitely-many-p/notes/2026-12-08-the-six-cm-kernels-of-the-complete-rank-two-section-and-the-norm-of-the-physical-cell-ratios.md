# The six CM kernels of the complete rank-two section and the norm of the physical cell ratios

Use the two integral polynomials \(P_1,P_0\) of [the complete degree-seventy-two old row](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). Let \(s_i(z)=\sigma(z)^{72}P_i(x(z)^3)\) in the Néron coordinate \(dz=dx/(2y)\) of \(E:y^2=x^3+1\). In the last application of that result, the central-value ratio with a fixed calibration independent of the weight is \(b_n^2\) in [the indefinite comparison](2026-12-08-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md). Comparing instead the primitive \(H_D(n)/H_{D_0}(n)\) retains the previously computed powers of fixed algebraic numbers such as \(2^n\). Those factors have zero valuation outside the fixed exceptional primes. In particular the physical valuation test in the polynomial result is unchanged.

## Divisor with positive multiplicities

Write \(\delta=\sqrt{-3}\) and \(E[a]=\ker[a]\) also for the sum of its geometric points. The last factor of \(P_1\) factors further:
\[
 X(X-8)^3(7X+4)-512(X-2)(X+1)^3
       =(7X^2-4X+16)(X^3-96X^2+48X+64).
                                                               \tag{1}
\]
The cubic equals \((X+4)^3-108X^2\). Since the CM isogeny by \(\delta\) has \(x([\delta]P)=-(X+4)/(3x^2)\), its roots are exactly \(E[\delta^3]\setminus E[\delta^2]\). Here the points with \(x^3=-4\) are \(E[\delta^2]\setminus E[\delta]\). The quadratic in (1) is the equation
\[
                  x([2]P)=x([\delta]P),
\]
after clearing \(3X(X-8)=-4(X+1)(X+4)\). Consequently it consists of the nonzero kernels of \(2+\delta\) and \(2-\delta\). These are distinct prime ideals of norm seven. In particular no non-torsion zero survives the full projection. The empty denominators in these tests give no additional affine solutions: \(x=0\) is \(\delta\)-division, and \(y=0\) is nonzero two-division.

The following entries list the divisor cut out by each factor away from the origin, with the multiplicity of \(X=x^3\) included.

| Factor | Geometric divisor |
|---|---|
| \(X\) | \(3(E[\delta]-[O])\) |
| \(X+1\) | \(2(E[2]-[O])\) |
| \(X-8\) | \(E[2\delta]-E[2]-E[\delta]+[O]\) |
| \(X+4\) | \(E[\delta^2]-E[\delta]\) |
| \(X^2+20X-8\) | \(E[4]-E[2]\) |
| \(7X^2-4X+16\) | \(E[2+\delta]+E[2-\delta]-2[O]\) |
| \(X^3-96X^2+48X+64\) | \(E[\delta^3]-E[\delta^2]\) |

For \(X-8\) the duplication formula gives \(x([2]P)=0\), excluding \(E[\delta]\) which already has \(X=0\). For \(X+1\) use \(X+1=y^2\); all displayed unramified affine factors have simple roots in characteristic zero. At the origin the section has order six, with leading term \(7z^6\). Adding the entries and \(6[O]\) gives simply
\[
        \operatorname{div}(s_1)
         =E[\delta]+E[2\delta]+E[4]+E[\delta^3]
                                      +E[2+\delta]+E[2-\delta].   \tag{2}
\]
This is the entire degree-seventy-two target, including the six marked shifts before descending.

In particular, for every complex \(z\) one has the single product
\[
 s_1(z)=
 \frac{\sigma(\delta z)\sigma(2\delta z)\sigma(4z)
       \sigma(\delta^3 z)\sigma((2+\delta)z)\sigma((2-\delta)z)}
      {72\delta}.                                                 \tag{3}
\]
The sum of the six norms is \(3+12+16+27+7+7=72\). Their reduced multipliers therefore have the correct quadratic exponential. The two even arguments have trivial sigma semicharacter and the four odd arguments are all \(1\bmod2\mathcal O_K\), so their four signs cancel at every period. Equation (2) now makes the quotient constant; the product of the six linear arguments is \(504\delta\) and the leading term in (1) of the polynomial result is \(7z^6\). This gives the displayed scalar. Equivalently the six factors up to sixth-root units are the six differences of the four fixed points
\[
                       0,\quad \delta,\quad 3\delta,\quad 2+2\delta
                       \qquad\text{in }\mathcal O_K .
\]
Indeed the differences with the first point give \(\delta,3\delta,2+2\delta\); the other three give \(2\delta,2+\delta,2-\delta\). Here \(3\delta=-\delta^3\) and \((2+2\delta)/4\in\mu_6\). This is the \(A_3\) root-product arrangement; (3) fixes its actual phase before passing to that description. Its individual factors vanish at zero and its complete sixth derivative is nonzero. Higher derivatives at weights \(p-\epsilon(p)\) still involve the entire product.

## A fixed normalization with an exact norm law

The genuine ratio
\[
                  r(P)=\frac{s_1}{s_0}(P)=\frac{P_1(X(P))}{P_0(X(P))}
\]
is rational over \(\mathbf Q\), with \(r(P(z))=7z^6+O(z^{12})\). Its divisor is supported on torsion of order supported at \(2,3,7\): (2) handles \(s_1\), and \(s_0=G(2z)\) is the pullback by \([2]\) of the previously determined reference divisor. More precisely the latter is the sum of the two differences \(E[2\delta^2]-E[2\delta]\) and \(E[8]-E[4]\). For any nonzero \(\gamma\in\mathcal O_K\) prime to \(42\), multiplication by \(\gamma\) permutes all the points of every kernel in these divisors, also preserving their multiplicities. If
\[
       {\cal N}_\gamma r(P)=\prod_{Q\in E[\gamma]}r(P+Q),
\]
then \(\operatorname{div}{\cal N}_\gamma r=[\gamma]^*\operatorname{div}r\). Thus \({\cal N}_\gamma r=c_\gamma\,r\circ[\gamma]\) with \(c_\gamma\in K^\times\). Galois invariance of the complete fibers gives the field assertion. At \(\gamma=5\) the constant is rational and is given entirely by finite tame data:
\[
                      c_5=5^{-6}\prod_{0\ne Q\in E[5]}r(Q).
\]
Each entry is regular and nonzero, by the computed divisor. If \(\gamma,\eta\) have coprime ideals, then \([\gamma]\) permutes \(E[\eta]\) and the two complete product operations commute. Applying them in both orders gives
\[
                 c_\gamma^{N\eta-1}=c_\eta^{N\gamma-1}.
\]
Therefore for every \(\gamma\) prime to \(210\) there is a fixed exact normalization
\[
 \boxed{\quad \rho=r^{24}/c_5,\qquad
                     {\cal N}_\gamma\rho=\rho\circ[\gamma].\quad} \tag{4}
\]
In fact the same identity holds for nonzero \(\gamma\) prime to \(42\), even when \(5\mid\gamma\). The norm here is the field norm to the quotient, identified with \(E\) by \([\gamma]\). For example first take the product over the fibers of \([\gamma]\), then over the fibers of \([5]\); the result is the product over the fiber of \([5\gamma]\). Reversing these two operations gives \(c_{5\gamma}=c_\gamma^{25}c_5=c_5^{N\gamma}c_\gamma\), with no assumption that \([\gamma]\) permutes \(E[5]\). The coprime version alone suffices at every study prime under consideration.

Thus the same rational function gives a norm-compatible system of elliptic units at primitive opposite division points. To see the support assertion without terminology, discard the fixed primes of bad reduction, any fixed vertical components, and those over \(2,3,5,7\). At any other place away from the study prime a nontrivial point of order a power of \(p\) retains its exact order after reduction, as do the old divisor points. Their reductions are disjoint, so \(r\) has unit value there. At a physical split place where the points are étale the same argument applies without any degree or nonanomaly restriction on their reductions. At the opposite, connected place every nonzero \(p\)-division point reduces to \(O\), with the entire local order exactly six for \(r\) in the good integral parameter. Its valuation is \(6/\varphi(p^a)\) at a point of exact order \(p^a\), for sufficiently large \(p\), by the height-one formal group. These assertions concern both original cell rows through their quotient. The factors defining \(s_i\) also have exclusively old horizontal zeros.

## The orientation of the physical additive cells

Use the common degree \(d=288\) frame and the positive-density split ray of [the opposite-division Fourier identity, (4)–(8)](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). Use compatible \(\zeta_{p^k}\) and connected frame, so \([p]P_{k+1}=P_k\). Rescale the two measures once, by their common fixed old normalizations in the reference and target, so their ratio at every nonzero physical cell is \(r([2]Q_{k,c})\). The \([2]\) is required because the degree-288 frame there is pulled back from the present degree-72 frame. For almost all study primes the two denominators at these points are units, by the old torsion support, including at every imprimitive nonzero label.

Let \(q_k\in E[\bar\pi^k]\) be the unique element with \(e_{p^k}(q_k,P_k)^d=\zeta_{p^k}^{-1}\), using the Weil orientation of that identity. The compatibility of the Weil pairing gives \([p]q_{k+1}=q_k\). In the actual Fourier definition \(v\) with \([\bar\pi^k]v=P_k\) is \([\bar\pi^{-k}]P_k\) in the connected cyclic group. Its adjoint on the opposite cyclic group is multiplication by \(\pi^{-k}\). Consequently
\[
 Q_{k,c}=[c\pi^{2k}]q_k,\qquad
                     [\bar\pi]Q_{k+1,c}=[\pi]Q_{k,c}.            \tag{5}
\]
If \(c\ne0\bmod p^k\), the \(p\) points \(Q_{k+1,c+jp^k}\) are exactly the fiber above \([\pi]Q_{k,c}\) of \([\bar\pi]\), all nonzero. Equation (4) yields the true multiplicative relation for the original ratios:
\[
 \prod_{j=0}^{p-1}\rho\big([2]Q_{k+1,c+jp^k}\big)
                   =\rho\big([2\pi]Q_{k,c}\big).                \tag{6}
\]
In contrast, additive distribution puts the weighted arithmetic sum over the same children at the unrotated point. Writing \(b_{0,k,c}\) for the reference cells, it is exactly
\[
 \sum_{j=0}^{p-1} b_{0,k+1,c+jp^k}\,r\big([2]Q_{k+1,c+jp^k}\big)
                   =b_{0,k,c}\,r\big([2]Q_{k,c}\big).
\]
The label rotation in (6) can be removed by labeling level \(k\) by \(\pi^{-k}\) times its old opposite coordinate. The values then form an actual norm-compatible tower, also for the field traces in multiplicative notation: the extension at each stage acts transitively through its order-\(p\) translations by the ordinary Lubin–Tate action at the connected opposite place. For the original additive labels the order-\(p\) fiber is already complete, independently of this Galois reformulation. Relations (5) and (6) concern full physical cell ratios, while the physical derivative is a *sum* weighted by the reference cell values and the logarithm of the original label. A nonzero logarithm of an individual norm-compatible elliptic unit does not imply nonvanishing of this derivative.
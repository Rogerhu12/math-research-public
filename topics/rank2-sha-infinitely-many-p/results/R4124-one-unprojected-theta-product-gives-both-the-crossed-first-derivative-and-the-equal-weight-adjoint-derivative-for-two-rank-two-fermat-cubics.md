# R4124 — One unprojected theta product gives both the crossed first derivative and the equal-weight adjoint derivative for two rank-two Fermat cubics

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-unprojected-theta-product-gives-both-the-crossed-first-derivative-and-the-equal-weight-adjoint-derivative-for-two-rank-two-fermat-cubics.md)。以下保留全部证明正文。

# One unprojected theta product gives both the crossed first derivative and the equal-weight adjoint derivative for two rank-two Fermat cubics

Let $D$ be the CM character of the Fermat cubic $F_1:x^3+y^3=1$ over $K=\mathbf Q(\sqrt{-3})$, and let $f\in S_2(\Gamma_0(27))$ be its normalized newform. For $n=19,37$ let $\nu=\nu_n$ be the cubic Kummer character such that $A_n=D\nu$ is the character of the rational rank-two curve $F_n$ and $C_n=D\nu^2$ its rank-zero inverse twist. The [independent rational point pairs, both positive centres, and level $27$](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md) are fixed independently of the study prime.

The exterior character used there for a common four-centre reference can be omitted. Choose large study primes $p$ split in $K$ with both $\nu_{19}(\mathfrak p)\ne1$ and $\nu_{37}(\mathfrak p)\ne1$. The two cyclic cubic extensions of $K$ ramify at different split primes, so the simultaneous condition has positive density, including after deleting the density-zero trace exclusions in the four-coefficient comparison. The order-three root pairs are then distinguished modulo $p$. Each $\nu_n$ is locally trivial at $3$, since $n\in1+9\mathbf Z_3$. The Artin levels there have exponent one and that of $f$ has exponent three, so the squarefree common-level condition holds. The three modular nebentypes have product one.

## Crossed and equal-weight restrictions

Put $u=1+p$ and $\iota T=(1+T)^{-1}-1$. In the crossed triple use inducing characters $(\nu,\nu^{-1})$ and weights $1+S_1=u(1+T),1+S_2=u(1+T)^{-1}$. In the equal triple use $(\nu,\nu)$ and weights $1+S_1=1+S_2=u(1+T)$. These are respectively $(W_1,W_2)=(0,T),(T,0)$ in [Castella, Proposition 3.3.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). Their four central constituents are
$$
             (D,D,C_n,A_n),\qquad (C_n,A_n,D,D).
$$
In both cases the regulator squared is a nonzero constant times $K_D(0)^2 K_{C_n}(\iota T)K_{A_n}(T)$. In fact the primitive unprojected modular forms coincide coefficient by coefficient.

Write $G_\xi(T;q)$ for the ordinary CM theta family induced by $\xi$ at $1+S=u(1+T)$. At a $p$-unit index $m$ its coefficient is the sum over $(a)$ of norm $m$ prime to the primitive conductor of $\xi$, with summands $\xi((a))(1+T)^{\log_p(a)/\log_p(u)}$, in the marked embedding of $K$. The six possible units do not affect the logarithm. Conjugate the ideal and use $a\bar a=m$. For $p\nmid m$ one gets
$$
 a_m(G_{\nu^{-1}}(\iota T))=
     (1+T)^{-\log_p(m)/\log_p(u)} a_m(G_\nu(T)).                          \tag{1}
$$
The same identity holds with a common rational norm character on both sides, since that character is fixed by conjugation and the full primitive conductors on the two sides are conjugate.

For the actual minimal test triple of [Hsieh, Hypothesis 6.1 and §7.1](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf), choose a cubic Dirichlet character $\delta$ modulo $n$ agreeing on units with one of the two local inertia constituents of $\nu$. Twist the first theta family by $\delta$ and the second by $\delta^{-1}$ in both cases, taking the associated primitive families. At $n$ both resulting principal series have an unramified inducing character and exponent one. At $3$ the two minimal weight-one principal series of exponent one can serve as the smallest and third factors in Hypothesis 6.1. The full tensor and its ordinary $f$ filtration are unchanged. Set
$$
       G_+(T)=G_{\nu(\delta\circ N)}(T),\qquad
       G_-(T)=G_{\nu(\delta^{-1}\circ N)}(T).
$$
These are fixed opposite primitive tame twists of the same modular family. Equation (1) with $\delta^{-1}\circ N$ on both sides applies at all $p$-unit coefficients, including multiples of $n$.

For clarity the only nontrivial displacement in Hsieh's Definition 3.3 is on the first input. At $3$ the triple of conductor exponents is $(3,1,1)$ and $\mathbf d_f^{\max}=9$ contributes to $\mathbf d_g$ in (3.3). At $n$ the two ramified principal-series exponents are equal, the weight-two form is spherical and the prime belongs to $\Sigma_{gh}^{(\mathrm I)}$, with trivial adjustments. The type-II sets are empty. Thus $\mathbf d_f=\mathbf d_h=1$, $\mathbf d_g=9$, and (3.8) acts as the identity on the product. Hsieh's convention is $V_9g=9g(q^9)$.

Let $\Theta_0$ be the fixed central Teichmüller factor of the second-input twist, with the same critical square root for both triples. On the crossed slice the product of the two weight characters is constant, and the multiplier at $p$-unit indices is $\Theta_0(m)$. On the equal slice it is $\Theta_0(m)(1+T)^{-\log_p(m)/\log_p(u)}$. All $p$-multiple indices on the second input are deleted in both cases. By (1) the two genuine auxiliary forms before tame trace or projection are the same:
$$
 9G_+(T;q^9)
     \sum_{p\nmid m}\Theta_0(m)(1+T)^{-\log_p(m)/\log_p(u)}
                                      a_m(G_-(T))q^m.                     \tag{2}
$$
The first input, including its nonunit indices, is unchanged. Thus the raw Definition 3.5 regulators coincide in full. The interpolation-normalized functions in Castella include the tame units in Hsieh's §7.1. Their squares are equal as well. At a finite wild character the full self-dual triple representations are isomorphic, as is their ordinary $f$ filtration, by the induction calculation below or by their four actual factors. The weight-two period and the fixed Euler factors in Castella's Theorem 2.2.1 are identical. The exceptional-prime list is fixed by the same local types (the split prime $n$ has principal series). Thus interpolation gives identical squares on all the $p$-power roots, and boundedness gives equality of the squares as series. They differ by just one sign, which can be chosen compatibly. The equality in (2) before normalization has no sign ambiguity.

## The adjoint and the unmodified first derivative

At a finite wild character $\rho$ on the chosen side the actual crossed Artin tensor is $V\otimes V^\vee$ for $V=\mathrm{AI}_K^{\mathbf Q}(\nu\rho)$. In the equal family both factors are $V$ and their central normalization removes the rational norm character. Since $\det V$ differs from that rational character by $\chi_K$, the result differs from $\mathrm{End}(V)$ at most by $\chi_K$. This quadratic character is a self-twist of the CM representation of $f$, so the complete weight-two triple representations agree. Alternatively on $G_K$ their full decompositions and ordinary summands coincide after permuting the four slots as above. The reversed global balanced summand is constant $D$ on the crossed slice; on the equal slice its central coefficient is $A_n$ and varies with the weight. The scalar equality makes no identification of these two different global cohomology classes.

Put $[m]=\log_p(m)/\log_p(u)$ and use a dot for the CM weight derivative at zero. The common unprojected first coefficient of (2) in $T$ is
$$
  9\dot G_+(q^9)\sum_{p\nmid m}\Theta_0(m)a_m(G_-)q^m+
  9G_+(q^9)\sum_{p\nmid m}\Theta_0(m)
               (a_m(\dot G_-)-[m]a_m(G_-))q^m.                           \tag{3}
$$
Here the undotted forms are evaluated at zero. The rational norm logarithm is forced by the equal-weight twist. The complete tame trace and the four-coefficient projector of the cited comparison apply to (3). Both target centres vanish, so the raw and interpolation-normalized first derivatives differ only by their nonzero normalization at zero. A nonzero such reading for either curve gives finiteness of its entire usual primary at that prime. The appearance of the rank-zero $D$ representation in the adjoint decomposition does not itself evaluate (3).

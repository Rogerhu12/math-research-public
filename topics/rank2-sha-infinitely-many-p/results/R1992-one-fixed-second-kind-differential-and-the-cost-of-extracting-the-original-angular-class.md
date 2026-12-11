# R1992 — One fixed second-kind differential and the cost of extracting the original angular class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-fixed-second-kind-differential-and-the-cost-of-extracting-the-original-angular-class.md)。以下保留全部证明正文。

# One fixed second-kind differential and the cost of extracting the original angular class

Let \(p\) be any sufficiently large inert prime for \(E:y^2=x^3+225\). Keep the actual integral vector
\[
  Y_c=UD_c/p=\theta Z_c-\beta_p V f_{c/p}
\]
of [the linear precision window](../notes/2026-12-11-a-linear-precision-window-for-the-full-native-angular-derivative-and-the-contracted-harmonic-input.md), its curve, its Tate cusp \(o\), and the entire family of fixed rational CM forms \(f_c\). Thus \(Uf_c=-pV f_{c/p}\), \([q]f_1=1\), and \(\beta_p\) is a unit times the required derivative. We improve the precision of that construction, with a lower bound in the same linear problem.

For \(a\ge1\) take the least \(e\ge0\) such that
\[
         t=a+e,\qquad k=36(t+3),\qquad 2(k+1)\le p^{2e+2}.          \tag{1}
\]
Use \(c=p^{e+1}\bmod180\) and the previous length \(L=(2+(k+1)(p-1))\deg\mathcal L\). There is a row on the coefficients through \(L\) modulo \(p^t\) annihilating **every** derivative of a function with poles bounded by \(k\mathcal S\) and taking value \((-p)^e\) on \(V f_{c/p}\). In particular \(e=0\) throughout \(72(a+3)+2\le p^2\), including precisions growing quadratically with the study prime. In general \(e=\log_{p^2}(a)+O(1)\), with absolute implied constant. This follows from (1) and its failure at the preceding integer when \(e>0\), using \(e\le a\) for all sufficiently large \(p\).

The construction uses one differential independent of both \(p\) and the precision. It also gives a characteristic-zero identity for the target. The supersingular centers used for the expansions, and the trace at \(p\), do vary with \(p\).

## A residue functional

On the fixed proper curve choose a differential \(\psi\) with only pole at \(o\), with expansion
\[
                         \psi=(q^{-2}+O(1))\,dq .
\]
Existence follows by Riemann–Roch for \(\Omega^1(2o)\), since the only residue must be zero. Take it over the fixed field of definition of the marked curve and cusp. After fixed exclusions this is integral as a section of \(\Omega^1(2o)\). Let \(\mathcal S=(E_{p-1}=0)\), with disjoint sections after an unramified extension. At these sections \(x\) choose integral local parameters \(z_x\) as in [the uniform pole estimates](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md). Write
\[
       \psi=\sum_{i\ge0}h_{x,i}z_x^i dz_x,\qquad
       \omega=\sum_i w_{x,i}z_x^i dz_x .
\]
Here \(\omega\) is any overconvergent weight-two differential on a strict neighborhood of the ordinary locus, allowing logarithmic poles at cusps. We use also its weight-two expansion at \(o\), with the \(dq/q\) suppressed. Define
\[
  \mathfrak R(\omega)=[q]\omega-
              \sum_{x}\sum_{j\ge1} h_{x,j-1}\frac{w_{x,-j-1}}{j}.   \tag{2}
\]
The exponential decay of the negative coefficients proves convergence. The parameters can be chosen compatibly with descent, and the sum includes every geometric supersingular point on the component.

For a holomorphic differential this takes its first coefficient. For a derivative \(\omega=dH\), with \(H\) an overconvergent function regular at the cusps, it is zero. Indeed \(w_{x,-j-1}=-j[z_x^{-j}]H\), and the right side is exactly the total residue of \(H\psi\), including the cusp. To verify the residue argument directly one may approximate \(H\) by rational functions with poles only on \(\mathcal S\), to arbitrary integral precision on the closed ordinary locus after scaling. At each precision the punctured expansions have only finitely many negative terms, hence give a section with a finite pole allowance, and it lifts after enlarging that allowance by Riemann–Roch. Since \(h_{x,i}\) are integral, the residue of the product is continuous in this approximation, including at the cusp. This proves the assertion by the ordinary residue theorem.

In particular we have an exact formula, using \(c=p\bmod180\),
\[
 \boxed{\displaystyle
     \beta_p=-[q]U Y_p+
                \sum_x\sum_{j\ge1}h_{x,j-1}
                         \frac{[z_x^{-j-1}](U Y_p)}{j}.}            \tag{3}
\]
The Laurent coefficient in this formula is in the \(dz_x\) frame. Indeed \(U Y_p=p\theta U Z_p-\beta_p f_1\). The previously established extension of the primitive, or the ordinary-to-strict extension applied to this derivative, justifies the use of (2). All choices of \(\psi\) with the indicated principal part give exactly the same answer.

## Why the row is integral even with wide pole allowances

Write \(s=1/12\) and \(X(u)=\{v(E)\le u\}\) in the Hasse valuation. Suppose an integral ordinary weight-two form extends with valuation at least \(-m\) on \(X(s)\), for \(m\ge0\). Its valuation on \(X(s/p)\) is at least \(-m/p\). This follows on each end by interpolation between the two Gauss valuations of its Laurent expansion in an integral frame. The ordinary part already has valuation at least zero. By the noncanonical quotient estimate in the uniform proof, \(U\) of this form has valuation at least \(-1-m/p\) on \(X(s)\). It is still integral on the ordinary part by its expansion. Consequently after \(b\) applications a valid loss is
\[
                     m_b=\sum_{i=0}^{b-1}p^{-i}+m p^{-b}.           \tag{4}
\]
This uses renewed ordinary integrality at each step.

Take \(b=2e+1\) and \(m=(k+1)/12\). Every integral section of \(\mathcal L^2((k+1)\mathcal S)\) satisfies the initial bound, since it has integral numerator upon multiplication by \(E_{p-1}^{k+1}\). For the \(b\)-fold image the summands of (2) have valuations at least
\[
        (j+1)/12-m_b-v_p(j)
                    \ \ge\ (j+1)/12-2-p/24-v_p(j).
\]
This is positive for \(j\ge p\) and sufficiently large \(p\), using \(v_p(j)\le j/(p-1)\). For \(1\le j<p\) integrality follows from ordinary integrality in the punctured formal ring. The first coefficient is integral as well. Thus
\[
                            \mathfrak R\,U^{2e+1}                  \tag{5}
\]
is an integral linear functional on the whole indicated lattice. The loss \(m\) before applying \(U\) can be as large as a constant times \(p^{2e+2}\).

On the derivative columns of the linear window it is exactly zero by \(U^b\theta=p^b\theta U^b\). For the actual overconvergent column \(V f_{c/p}\),
\[
               U^{2e+1}V f_{p^e}=(-p)^e f_1 ,
\]
so (5) gives \((-p)^e\). To see that the same value holds modulo \(p^t\) on any integral section lifting its short representation, subtract the lift and divide the difference by \(p^t\). The result is ordinary integral. For a negative term of order \(j\le k+1\) on an end this already gives the required bound \(-(k+1)/12\) at \(s\). For \(j>k+1\) the lift contributes nothing and the actual column has bound \(-2\) before division on \(X(s)\). Thus after division the bound is at worst \(-2-t\), which also suffices. Positive and constant powers cause no loss. The identical argument works for \(Y_c\), which has the same original annular bound. This step ensures that the integral row on the algebraic lattice is applicable to the analytic columns at precisely the claimed precision.

Truncation to the stated \(L\) on that lattice has an integral left inverse by the degree and minor argument in the linear window. Composing with (5) proves the row assertion. In practice the short linear equations suffice without the evaluation of any iterated trace on a high expansion. For any solution \(\lambda\),
\[
                \lambda Y_c=-(-p)^e\beta_p\pmod {p^{a+e}}.
\]
For the norm-one products \(r_n=u_{pn,c}/u_{n/p,c/p}\) of that window, omitting the denominator for \(p\nmid n\), take integer representatives \(d_n\) of the normalized traces of the row entries. As there, divide the anti-invariant logarithms by \(\delta=\sqrt{-3}\) before tracing. This gives
\[
   \boxed{\displaystyle
        \log_p\prod_{n=1}^L r_n^{d_n}
                         \equiv (-p)^{e+1}\beta_p
                                               \pmod {p^{a+e+1}}.} \tag{6}
\]
The row was determined without the angular numerator. In (6) the exponent \(e+1\) includes the single \(p\) from \(Y_c=UD_c/p\). The binary harmonic evaluation of the linear window now uses \(t=a+e\) throughout, keeping its stated additional truncated-logarithm denominators.

## A lower bound on the same linear problem

The loss cannot be bounded by an absolute constant for all precisions in this row problem. More precisely, fix \(h\ge1\). For **any** old unit label \(d\), if
\[
                  k\ge 48(2h+4)p^{2h},\qquad t\ge2h,               \tag{7}
\]
then every integral row modulo \(p^t\) killing all derivatives with the pole allowance \(k\mathcal S\) takes a value in \(p^h\) on \(V f_d\). This holds for every finite coefficient window. Here we count the poles of the functions before differentiating. We prove this using genuine weight-zero modular functions modulo \(p^{2h}\).

Let
\[
          J_d=\sum_{p\nmid n}\frac{[q^n]f_d}{n}q^n,\qquad
               \theta J_d=f_d+p V^2f_{d/p}.                       \tag{8}
\]
The unit-index primitive calculation in [the full angular primitive](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md) makes \(J_d\) an integral function on the ordinary locus. In (8) the second equality follows from \(U f_d=-pV f_{d/p}\).

We record a radius for \(J_d\). As above \(V f_{d/p}\) has valuation at least \(-2\) on \(X(1/12)\). On \(X(1/(12p))\) the canonical quotient sends \(v\) to \(pv\) by [Katz–Lubin in Buzzard, Theorem 3.3(ii)](https://www.ma.ic.ac.uk/~buzzard/maths/research/papers/wild6.pdf). In weight two the normalized pullback for \(V\) costs at most two digits, since the isogeny pullback is integral and one divides by \(p\) on each Hodge factor. This normalization gives substitution \(q\mapsto q^p\) at the Tate cusp, using the tame change of marking. Hence the right side of (8) has valuation at least \(-3\) on that smaller extension. At a supersingular end its primitive has negative coefficients bounded by
\[
      v_p([z_x^{-j}]J_d)\ \ge\ j/(12p)-3-v_p(j)
                              \ \ge\ j/(24p)-4 .
\]
Indeed \(v_p(j)\le1+j/(p(p-1))\). These are punctured expansions of the already integral ordinary function. They give an extension to \(X(1/(48p))\) with valuation at least \(-4\), by the Laurent gluing argument of the full primitive. The nonnegative terms are integral. The weight-zero operator \(V\) now costs nothing in the value norm, while each application divides the allowed Hasse valuation by \(p\).

In particular the ordinary integral function
\[
          B_h=\sum_{i=0}^{h-1}(-1)^i p^{h-1-i}
                               V^{2i+1}J_{d/p^i}
\]
has valuation at least \(-4\) on \(X(1/(48p^{2h}))\). Its reduction modulo \(p^{2h}\) therefore has pole order at most \(48(2h+4)p^{2h}\) on \(\mathcal S\) and lifts to an integral section with the allowance (7), as in the linear window. Differentiating gives the exact cancellation
\[
                \theta B_h=p^h V f_d+
                          (-1)^{h-1}p^{2h}V^{2h+1}f_{d/p^h}.
\]
For example the adjacent terms at index \(2i+1\) have opposite signs and the same factor \(p^{h+i}\). A row satisfying the specified annihilation, reduced to precision \(2h\) and applied to the derivative of the lift, consequently kills \(p^h V f_d\bmod p^{2h}\). This proves (7).

For fixed sufficiently large \(p\) and \(k=36(t+3)\), the largest \(h\) available in (7), counting zero if necessary, is \(\log_{p^2}t-O_p(\log\log(t+3))\) as \(t\) grows. Indeed the condition on \(k\) is equivalent to \(h+\log_{p^2}(2h+4)\le\log_{p^2}(k/48)\). Together with (1) this determines the leading logarithmic cost for the full space of derivative columns. It gives no lower bound on the complexity of extracting the scalar by a method using extra identities of the original numerator.

Equations (3) and (6) concern the whole original derivative. They still require a nonzero evaluation for infinitely many distinct primes to give the desired usual-primary finiteness.

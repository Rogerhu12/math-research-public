# R1994 — Two fixed cusp residue sequences with a unit reference at every inert prime and the simultaneous polynomial content

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-fixed-cusp-residue-sequences-with-a-unit-reference-at-every-inert-prime-and-the-simultaneous-polynomial-content.md)。以下保留全部证明正文。

# Two fixed cusp residue sequences with a unit reference at every inert prime and the simultaneous polynomial content

Use the normalized weight-two CM form \(f_1\), the integer array \(w_1\) and the clearing integer \(D_{\rm old}\) of [the single fixed Jacobian calculation](../notes/2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md) for the original \(E:y^2=x^3+225\). We construct **two sequences over the fixed number field** \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), with a common definition at all indices. They have no local logarithm in their coefficients. At a subsequence for each large inert prime the second sequence has a known exact valuation and normalized residue, and their ratio converges to the whole original angular derivative with its explicit normalization. We also give a single polynomial at one common index that measures the corresponding valuations at any finite set of these primes.

Write \(x_Q=\alpha\beta,\ n_Q=N\alpha+N\beta\) for the original quaternions. For \(m\ge1\) put
\[
       T_m=\sum_Q w_1(Q)(x_Q^m-\bar x_Q^m)q^{n_Q}.
\]
These are fixed tame holomorphic forms of weight \(2m+2\) by harmonicity, with zero constant term. Use the following rational weight-four forms:
\[
  g_0=\tfrac16\sum_{\delta\nmid\alpha}
                \epsilon(\alpha)\alpha^3 q^{N\alpha},\qquad
  G=\frac{E_4(q)-E_4(q^2)}{240}-g_0,\qquad
  \epsilon(\alpha)=\alpha\bmod\delta\in\{1,-1\}.
\]
The factor \(\epsilon\) uses the indicated signs as integers. The first form is the weight-four CM theta series of the ideal character \((\alpha)\mapsto\epsilon(\alpha)\alpha^3\), well defined because \(\epsilon(e)e^3=1\) on all six units. Equivalently use the harmonic coset transformation with modulus \(\delta\). Conjugate generators give rational integers on each shell. We have
\[
     G=8q^2+O(q^3),\qquad [q^{p^2}]G=1+2p^3+p^6
                                 \quad(p>3\ \text{inert}).        \tag{1}
\]
Indeed \(g_0\) has first coefficient one, coefficient zero at two, and coefficient \(-p^3\) at \(p^2\), since the only ideal there is \((p)\). The Eisenstein difference uses \(\sigma_3(n)-\sigma_3(n/2)\), omitting the second term for odd \(n\).

Let \(B=G/f_1\), a **fixed** meromorphic weight-two form with \(B=8q+O(q^2)\). On a common fine curve define
\[
  R_m=\operatorname{Res}_\infty \frac{T_m}{mB^m}\frac{dq}{q},
   \qquad
   L_m=\operatorname{Res}_\infty \frac{f_1}{B^m}\frac{dq}{q}.       \tag{2}
\]
We use the width-one cusp and hence these are just constant terms of the two Laurent series. In (2) the first expression is a weight-two differential. For the second expression we use the fixed Tate frame of \(B\) at that cusp; it is a Laurent coefficient and does not require \(f_1/B^m\) to be modular of weight two. We have \(R_m\in\delta\mathbf Q,\ L_m\in\mathbf Q\).

## Exact reference valuation and precision

Put
\[
    \beta_p=-\frac{48D_{\rm old}(p+1)\log_p(g_p)}{p\delta}F'(0),
       \qquad g_p=(1+p\delta)/(1-p\delta).
\]
For every sufficiently large inert prime and every \(h\ge1\) with \(p^h\equiv1\bmod180\), take
\[
                         m=(p^2-1)p^{2h}.
\]
For example every positive multiple of 12 is admissible for \(h\). We claim
\[
        \boxed{\quad
          (-p)^{-h}L_m\equiv 1/8\pmod p,\qquad
          R_m\equiv\beta_p L_m\pmod{p^{2h}} .\quad}               \tag{3}
\]
The first congruence includes integrality of the quotient. In particular
\[
    R_m/L_m\equiv\beta_p\bmod p^h,\qquad
    \min\{v_p(R_m),2h\}=h+\min\{v_p(\beta_p),h\}.                  \tag{4}
\]
An infinite usual primary forces the additional full factor \(p^h\) at every one of these indices, and these conditions for arbitrarily large \(h\) suffice. If it is finite then \(v_p(R_m)=h+v_p(\beta_p)\) for all sufficiently large admissible \(h\).

To prove (3) we first allow any \(m>0\) with \(p^2-1\mid m,\ v_p(m)=2h\). We use the following full angular comparison in \(K_p[[q]]\):
\[
    T_m/m\equiv D_1 \pmod {p^{2h+2}},\qquad
    D_1=\beta_p f_1+\theta P_1,\qquad
    \theta=q\,d/dq,\quad P_1\in\mathcal O_{K,p}[[q]].             \tag{5}
\]
For a unit \(x=x_Q\), \(x^m=\exp(m\log_p x)\) since \(p^2-1\mid m\). The terms of degree at least two after division by \(m\) have valuation at least \(2h+2\), and the conjugate difference gives the angular logarithm exactly at degree one. The nonunit powers vanish to the required precision since \(m-2h\ge2h+2\). The second equality and the integral primitive are from [the full angular primitive](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md) and [the integral extension](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md). All old classes including nonunits at the tame primes are retained.

At the Tate cusp \(B=qH\) with \(H\) an integral unit series for all sufficiently large study primes. For a Laurent series write \(\operatorname{CT}\) for its constant term. The identity
\[
       \operatorname{CT}\big(B^{-m}\theta P_1\big)
             =m\operatorname{CT}\big(P_1 B^{-m}\theta B/B\big)
\]
gives the full \(p^{2h}\) divisibility, proving the second assertion in (3). In particular there is no need for a uniform estimate on the complex Laurent coefficients of \(B^{-m}\).

For \(m=Np^{2h}\), \(p\nmid N\), write \(h_j=[q^j]H^{-m}\). Then \(v_p(h_j)\ge 2h-v_p(j)\) for \(j>0\) by differentiating. In extracting \([q^m]f_1 H^{-m}\), every nonzero term of \(f_1\) at index \(n\) has even \(v_p(n)\). If \(v_p(n)=2d<2h\), its coefficient has valuation at least \(d\), by the fixed CM recursion \(Uf_c=-pV f_{c/p}\). Thus its product with \(h_{m-n}\) has valuation at least \(2h-d\ge h+1\). At \(p^{2h}\)-multiple indices we have \(U^{2h}f_1=(-p)^h f_{1/p^h}\), and \(H^{-m}\equiv V^{2h}H^{-N}\bmod p\) by rationality and integrality. This proves
\[
          (-p)^{-h} L_m
                       \equiv [q^N] f_{1/p^h}H^{-N}\pmod p .       \tag{6}
\]
When \(N=p^2-1,\ p^h\equiv1\bmod180\), the right side equals
\[
           [q^{p^2-1}]f_1(q) H(q)/H(q^{p^2})
                         = [q^{p^2}]G/8\bmod p ,
\]
giving precisely (3) by (1). This use of the moving exponent eliminates the extra convolution at the unit digit.

## One index for many primes

Keep \(B\) as above and use the fixed modular function \(u=1/j(q)=q+O(q^2)\) at infinity. Define the polynomials
\[
 \mathcal R_m(X)=\operatorname{CT}\frac{T_m}{m}
                    \left(\frac{1+Xu}{B}\right)^m,\qquad
 \mathcal L_m(X)=\operatorname{CT} f_1
                    \left(\frac{1+Xu}{B}\right)^m.                \tag{7}
\]
The constant terms in \(X\) are the two original sequences. Write \(v_p^{\min}\) for the minimum valuation of the polynomial coefficients. For any \(m=Np^{2h}\) with \(p\nmid N,\ p^2-1\mid m,\ h\ge1,\ p^h\equiv1\bmod180\), one has
\[
 \boxed{\begin{split}
   v_p^{\min}(\mathcal L_m)&=h,\\
   \min\{v_p^{\min}(\mathcal R_m),2h\}
                  &=h+\min\{v_p(\beta_p),h\}.
 \end{split}}                                                    \tag{8}
\]
Indeed integration by parts gives \(\mathcal R_m\equiv\beta_p\mathcal L_m\bmod p^{2h}\) coefficientwise, since \(1+Xu\) is a unit over the formal \(q\)-series ring with polynomial coefficients. The proof of (6), with \(H^{-1}\) replaced by \((1+Xu)/H\), gives
\[
      (-p)^{-h}\mathcal L_m(X)
        \equiv [q^N] f_1(q)\left(\frac{1+X^{p^{2h}}u(q)}{H(q)}\right)^N
                                                      \pmod p .
\]
The coefficient of \(X^{(N-1)p^{2h}}\) is \(N\,8^{-N}\) since \(u\) has order one with leading coefficient one and \(f_1=q+O(q^2)\). It is a unit. This proves (8), and the indicated individual coefficient suffices at that prime, even when the univariate constant term is not known to be a unit after division.

For any finite set of the indicated inert primes, take \(m\) to be a sufficiently large power with exponent divisible by 24 of
\(\prod_p p(p^2-1)\). Then the hypotheses of (8) hold simultaneously at each of them, with \(2h=v_p(m)\) as large as prescribed. In particular for any fixed finite set, the content of this **same** polynomial at these growing indices has limiting relative valuation \(1/2\) at each finite usual primary, after capping at \(v_p(m)\) and dividing by \(v_p(m)\). At an infinite usual primary the capped ratio is identically one.

## A single convergent complex integral and a fixed inverse series

Both inputs admit fixed generating germs. Put \(b_X(q)=B(q)/(1+Xu(q))\) and let \(q_X(t)\) be its inverse at zero. The reference sequence has ordinary generating function
\[
   \sum_{m\ge1}\mathcal L_m(X)t^m
      =\left.\frac{f_1(q)}{\theta b_X(q)/b_X(q)}
                                            \right|_{q=q_X(t)} .   \tag{9}
\]
This follows by substituting \(t=b_X(q)\) in the constant term expressed as a residue. In particular the differential of this series in the convention of multiplying by \(dt/t\) is the original weight-two differential in the new local parameter.

For the angular numerator take any sufficiently small complex circle \(|q|=\rho\) and \(X\) in a fixed small closed complex disk, so \(b_X\) is regular and nonzero on the circle, uniformly in \(X\). The following is one analytic germ at \(z=0\):
\[
 \sum_{m\ge1}\mathcal R_m(X)\frac{z^m}{(m-1)!}
  =\frac1{2\pi i}\int_{|q|=\rho}
      \sum_Q w_1(Q)
        \left(\exp\frac{zx_Q}{b_X(q)}
                   -\exp\frac{z\bar x_Q}{b_X(q)}\right)
                                      q^{n_Q}\frac{dq}{q}.          \tag{10}
\]
Here the circle is positively oriented. Since \(|x_Q|\le n_Q/2\) and the number of lattice points of norm \(n\) is polynomially bounded, uniform absolute convergence holds when \(\rho\exp(|z|/(2\min |b_X|))<1\). Termwise expansion proves (10). In particular \(\mathcal R_m\) has all complex coefficients bounded by \(C^m(m-1)!\) for a fixed constant \(C\), by the two Cauchy estimates. There is a fixed integer \(D>0\) with \(mD^m\mathcal R_m/\delta\) and \(D^m\mathcal L_m\) integral polynomials. Indeed the coefficients of \(f_1\) have bounded denominators by the finite old array formula, those of \(G\) are integral with leading coefficient eight, and \(T_m/\delta\) is integral by the conjugate differences. Expand \(H^{-1}=q f_1/G\) recursively after removing \(q^2\) from the denominator. At index \(j\) the denominator divides a fixed constant to power \(j+1\), and products of \(m\) factors through index \(m\) have exponent at most \(2m\) after increasing the constant. This proves the assertion including the coefficients in \(X\).

Thus the local derivatives at all the study primes are measured by coefficients of the same pair of fixed analytic germs with algebraic Taylor coefficients, with the factorial in (10) removed before testing (3) or (8). The arithmetic estimates here do not exclude the larger divisibility of \(\mathcal R_m\) at all but finitely many inert primes. Infinitude of primes with the smaller valuation remains to be established.

## The trivial Teichmüller projection of two fixed formal primitives

In characteristic zero put
\[
       \mathscr I_X(t)=\sum_{m\ge1}\mathcal R_m(X)t^m/m,\qquad
       \mathscr J_X(t)=\sum_{m\ge1}\mathcal L_m(X)t^m/m .
\]
The second is the fixed formal integral of \(f_1(q)dq/q\) in \(t=b_X(q)\). The derivative of the first has an alternative exact expression
\[
 t\,d\mathscr I_X/dt=
        \sum_{Q:\ n_Q>0}\frac{w_1(Q)}{n_Q}
          \left(q_X(x_Qt)^{n_Q}-q_X(\bar x_Qt)^{n_Q}\right).       \tag{11}
\]
Indeed the coefficient of \(t^m\) in \(q_X(t)^n/n\) is
\(\operatorname{CT}(q^n b_X(q)^{-m})/m\) by formal inversion. This proves (11) including its sign and both powers. Only finitely many terms enter at each degree. Both formal primitives are analytic for \(|t|_p<1,\ |X|_p\le1\) at all sufficiently large \(p\), by the denominator bounds after (10).

For a large inert prime let \(e_p G=(p^2-1)^{-1}\sum_{\xi\in\mu_{p^2-1}}G(\xi t)\). Then
\[
              e_p(\mathscr I_X-\beta_p\mathscr J_X)
                         \in t\mathcal O_{K,p}[X][[t]].            \tag{12}
\]
Indeed (5) and its integration-by-parts proof work with \(v_p(m)=v\) arbitrary, replacing the precision \(2h+2\) by \(v+2\) and the final \(2h\) by \(v\), for every \(p^2-1\mid m\). These are exactly the indices retained by \(e_p\). The scalar in (12) is unique even with a bounded denominator allowed, since already at \(X=0\) equation (3) gives valuations \(-h\) on the indicated subsequence of \(e_p\mathscr J_0\). In particular the usual primary is infinite if and only if \(e_p\mathscr I_0\) has bounded coefficients, in which case they are integral. This is an all-coefficient test on a fixed formal series with algebraic coefficients. The projection varies with \(p\), and no complex convergence of this untransformed primitive is used.

## Convergence at the complex place without factorials

There is a variant of the last two formal primitives in which **the very same ordinary series** converge on a complex neighborhood and on every open unit disk at the retained finite places. In the angular numerator only, make the fixed replacement
\[
           x_Q\longmapsto z_Q=x_Q/2^{\lceil\log_2 n_Q\rceil}
                        \qquad(n_Q\ge1).
\]
Use the conjugate of \(z_Q\) for the second term. Keep \(B\), \(u\), the reference and all weights unchanged. Denote the resulting coefficients and primitive by \(\mathcal R_m^\circ,\mathscr I_X^\circ\). Modularity of the varying \(T_m\) is not needed for this variant; use the constant-term definition (7). The new denominator is supported at the single fixed prime two. At every retained prime the unit mask is identical, and
\[
                   \log_p(z_Q/\bar z_Q)=\log_p(x_Q/\bar x_Q)
\]
on that mask. Hence the entire proof of (5) in expansions is unchanged. In particular (3), (4), (8), (11), (12) all hold with the circled inputs and the same \(\beta_p\), with \(z_Q\) in (11).

For complex convergence use \(|z_Q|\le1/2\). The inverse in (9) exists on a common disk for \(X\) near zero and is bounded in absolute value there by \(C|t|\), for a fixed \(C\). Thus the modified (11) converges normally on a sufficiently small complex disk by the same lattice point bound, with no factorials. Its integral with respect to \(dt/t\) is the desired analytic germ. At the good nonarchimedean places the coefficients of \(m^2\mathscr I_X^\circ\) in degree \(m\), meaning \(m\mathcal R_m^\circ\), are integral directly from (7). At two the additional loss from this construction can be as large as \(m\lceil\log_2 m\rceil\) digits at degree \(m\); only \(n_Q\le m\) enter. In particular complex convergence here does not supply an exponential bound for the global denominators.

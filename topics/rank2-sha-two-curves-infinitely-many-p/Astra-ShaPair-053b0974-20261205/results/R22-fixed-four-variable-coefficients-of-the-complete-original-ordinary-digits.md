# R22. Fixed four-variable coefficients for the two complete original ordinary digits

**Proved intermediate result.** Use [R19, (1)–(8)](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md), commit f677b5910c253ccb46b0fb355ff48e03365cee93, and [#84 R25, (1),(2)](../../Astra-ShaPair-93e06dda-20261205/results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md) on \(E:y^2=x^3-x\), with \(D=d/\omega,\ \omega=dx/(2y)\). We construct a fixed power series for each of the finitely many actions of Frobenius on the old marking field. At every sufficiently large ordinary prime on that branch the coefficient of index \((p-1,p-1,p-1,p-1)\) gives the complete first CLS digit, up to an explicit unit. Every input is given below. The coefficient's characteristic-zero formula involves elliptic integrals and the reciprocal of a normalized elliptic logarithm.

## A single coefficient for the entire universal operator

Fix \(t=-x/y\) at \(O\), the algebraic formal point \(P(t)\), and the formal logarithm \(Z(t)\) with \(Z(0)=0\) and \(Z'(t)=(1+4t^4)^{-1/2}\). Thus \(\omega=Z'(t)dt\) and \(x(P(t))=(1+\sqrt{1+4t^4})/(2t^2)\). For \(g\) rational and regular around the base point \(Q\), let
\[
 \begin{split}
 A_{0}g(Q;t)&=\tfrac14\sum_{\epsilon\in\mu_4}g(Q+[\epsilon]P(t))-g(Q),\\
 A_{3}g(Q;t)&=\tfrac14\sum_{\epsilon\in\mu_4}\epsilon^{-3}g(Q+[\epsilon]P(t)).
 \end{split}
\]
Write \(Ih(t)=\int_0^t h(v)Z'(v)\,dv\), with integration in characteristic-zero formal power series. Define
\[
 \begin{split}
 H(t)&=Z'(t)\bigl(x(P(t))-Z(t)^{-2}\bigr),\\
 \mathfrak T g(Q;t)&=H(t) I^2 A_0g(Q;t),\\
 \mathfrak S g(Q;t)&=H(t) I^3 A_3g(Q;t),\\
 \mathfrak V_r g(Q;t)&=Z(t)^{r-1}Z'(t)g(Q+P(t))\qquad (r=2,3).
 \end{split}                                                        \tag{1}
\]
In particular \(H\) is regular, of order at least two. Only the regular unit \(t/Z(t)\) needs inversion to form it. Each of these operations also acts coefficientwise on a power series in other, independent bookkeeping variables.

Set \(N=p-1=4n\), \(\alpha=\bar\pi\bmod\pi\), and use the operators \(\mathscr T=L(D^4)\), \(\mathscr T_-=\sum_{j>0}[X^j]L\,D^{4j-1}\) of R25. At good ordinary primes the following coefficients are integral and reduce as indicated:
\[
 \begin{split}
 [t^N]\mathfrak T g&=\mathscr T g,&[t^N]\mathfrak S g&=\mathscr T_- g,\\
 [t^N]\mathfrak V_2 g&=D^{p-2}g,&
                 -\tfrac12[t^N]\mathfrak V_3 g&= D^{p-3}g \pmod\pi .
 \end{split}                                                        \tag{2}
\]
Here the inputs can be any lifts integral on the base disk with integral invariant derivatives. One can equally take an open on the good model and work in its function field at the generic point of the special fiber.

For \(m=4,8,\ldots,p-5\), put \(r=p-3-m\). By the original \(\wp\)-expansion, \([X^{m/4}]L=-r![z^r]x(P_{\rm an}(z))\), where \(z=Z(t)\) in this verification. Wilson's theorem gives \(-r!\equiv1/(m+2)!\). Changing the characteristic-zero residue to \(t\) gives
\[
 [z^r]x(P_{\rm an}(z))
   \equiv [t^{p-1}]x(P(t))Z'(t)Z(t)^{m+2}\pmod\pi.                \tag{3}
\]
Indeed the exact coefficient on the right before reduction has the extra factor \((t/Z(t))^p\). After the minimal exponent \(m\) in the other factors, this unit is used only through degree \(p-1-m<p-1\). Through that degree \(Z(t)/t\) is integral and its \(p\)-th power equals one modulo \(p\). This argument excludes its first logarithmic denominator at degree \(p-1\).

In the invariant parameter, \(I^2 A_0g\) has terms \(D^m g\,z^{m+2}/(m+2)!\) for positive \(4\mid m\). For \(I^3 A_3g\) replace \(D^m\) by \(D^{m-1}\) with the same exponents and denominators. Provided \(4\le m\le p-5\), the term removed on replacing \(x(P(t))\) by \(x(P(t))-Z(t)^{-2}\) is zero after reduction because
\[
 [t^{p-1}] Z'(t)Z(t)^m
       =\frac p{m+1}[t^p]Z(t)^{m+1}\equiv0\pmod p .
\]
The last coefficient uses \(Z\) only through degree \(p-m<p\). For \(m=p-1\), the two polar contributions to the coefficient before reduction cancel exactly since \(x(P(t))\) and \(Z(t)^{-2}\) have the same leading term \(t^{-2}\). Avoid reading either of these two top contributions by itself modulo \(p\). Terms \(m>p-1\) have greater order. Combining this cancellation with (3) proves the first line of (2). For the remaining line, change residues in \((p-r)![z^{p-r}]g(Q+P_{\rm an}(z))\) for \(r=2,3\). The extra factor is the same \((t/Z)^p\), used through degree at most \(p-r\), and \((p-r)!\equiv(-1)^r/(r-1)!\). This proves (2).


The integrality here concerns the indicated coefficients of the products. It does not assert that \(H\) is an integral power series at an ordinary prime. In fact put \(a_p=[t^{p-1}]Z'(t)\), an integer reducing to the unit \(\alpha\). In \(Z(t)/t\) the first possible \(p\)-denominator is \(a_p/p\) at degree \(p-1\). Since \(Z'/Z^2=-d(1/Z)/dt\), expansion of the reciprocal gives
\[
 [t^{p-3}]H=2a_p/p+\text{an element of }\mathbb Z_{(p)}.
\]
Its valuation is \(-1\). The two integrated sector inputs both start in degree six; the coefficient in (2) therefore uses \(H\) only through degree \(p-7\). The exact cancellation in the proof accounts for the same fact in the invariant parameter.

## The four slots and the original marks

For a \(k\)-variable series \(F\), put \(\Delta_{N}^{k}F=[t_1^N\cdots t_k^N]F\). Products in distinct slots are written \(\boxtimes\): each factor keeps its own variables, and both are evaluated at the same base point \(Q\). The maps in (1) add one fresh variable, translate **only** \(Q\), and act coefficientwise in all older slots. Slot ordering in the following formula is immaterial to \(\Delta_N^4\). Use the fixed one-variable series
\[
 {\bf a}(t)=Z'(t),\quad {\bf b}(t)=\frac1{1-t},\quad
 {\bf w}(Q;t)=-\tfrac12\mathfrak V_2(q^2)(Q;t),\quad
 {\bf e}(Q;c;t)={\bf a}(t)q(Q)-c\,{\bf b}(t),
\]
where \(q=y/x,\ u=Dq=x+1/x\). The parameters \(c,h\) below are external scalars, held fixed when any operator translates \(Q\). Define the following three-slot series (powers of bold factors are external powers):
\[
\begin{split}
 {\bf M}={}&{\bf a}\boxtimes{\bf w}\boxtimes{\bf e}
                  +\tfrac12u\,{\bf a}^{\boxtimes3},\\
 {\bf C}={}&-\tfrac32{\bf w}^{\boxtimes2}\boxtimes{\bf e}
             -\tfrac18{\bf e}^{\boxtimes3}
             -\tfrac32 u\,{\bf a}^{\boxtimes2}\boxtimes{\bf w}
             +\tfrac34 q^2{\bf a}^{\boxtimes2}\boxtimes{\bf e}
             -\tfrac12(Du){\bf a}^{\boxtimes3}\\
           &\quad+\tfrac92h\,{\bf w}\boxtimes{\bf b}^{\boxtimes2}
                        -\tfrac94c^2\,{\bf e}\boxtimes{\bf b}^{\boxtimes2}.
\end{split}
\]
Finally let the four-variable series be
\[
 {\bf U}(Q;c,h)
   =-\tfrac12\,{\bf a}^{\boxtimes2}\boxtimes
                          \mathfrak T\bigl(\mathfrak T(q)\bigr)
            +\mathfrak S({\bf M})-\tfrac1{12}\mathfrak V_3({\bf C}).   \tag{4}
\]
This definition contains no prime index, truncation or moving division group. Its finite list of operations uses algebraic coordinates and additions on the fixed curve, integration with respect to \(\omega\), and the normalized reciprocal in \(H\).

At a good old mark \(Q\), let \(\sigma\) be the actual action of arithmetic Frobenius on the finite old field and put \(c=q(\sigma Q), h=u(\sigma Q)\). We claim that
\[
              \Delta_{p-1}^{4}{\bf U}(Q;c,h)=\alpha^2 K_p^-(Q)
                          \pmod\pi.                                   \tag{5}
\]
All rational functions at the old marks are regular. To verify nested extractions, extract the older slots first in characteristic zero. For one slot (2) gives an integral rational function of the base point with the stated reduction. At each stage the coefficients of the resulting rational functions have good local integral expansions on the open around the marks: the proof of (2) uses finite integral combinations of invariant derivatives of the input there, including the exact removal of the one potential top pole. The new slot therefore permits (2) again. Products of disjoint slots give the ordinary product of their extracted values. This also proves integrality of the final coefficient without assigning integral meaning to individually divergent pieces of a top term.

Indeed \([t^{p-1}]{\bf a}=\alpha\) by R25's Hasse normalization, while \([t^{p-1}]{\bf b}=1\). R19 gives \(w=(v+\tau v)/2=-D^{p-2}(q^2)/(2\alpha)\), hence \([t^{p-1}]{\bf w}=\alpha w\). At the evaluation point the reductions of \(c,h\) are \(q(Q)^p,u(Q)^p\). For every Lie derivative at \(Q\) they can replace the functions \(q^p,u^p\) because all positive invariant derivatives of \(p\)-th powers vanish. In particular \([t^{p-1}]{\bf e}=\alpha q-c\) supplies \(\alpha e\) with the correct value and all required Lie derivatives at \(Q\).

It follows that the three-slot extractions of \({\bf M},{\bf C}\) are respectively \(\alpha^3(we+u/2)\) and \(\alpha^3 B\), at \(Q\) and with all needed derivatives, where \(B\) is the complete endpoint in R19 (4). In particular \(h\) comes from \(u^p\) and \(c^2\) from \(q^{2p}\). They occur in different terms. The first summand of (4) gives \(-\alpha^2\mathscr T^2q/2\), and \(-[t^{p-1}]\mathfrak V_3/12=D^{p-3}/6\). Substitution of the full R19 identity proves (5).

With the actual original signed orbit, set
\[
 {\bf D}_{d,\sigma}=\sum_{Q=P_b}\gamma_b\,{\bf U}\bigl(Q;q(\sigma Q),u(\sigma Q)\bigr).
\]
There are only finitely many such fixed series for the two curves. If \(\mathcal C_{d,p}\) denotes the complete first CLS digit of R25 (2) and \(A_2=(p-1)^2/2\), the original comparison is
\[
        \alpha\,\mathcal C_{d,p}
              = A_2 (p/d)\,\Delta_{p-1}^4{\bf D}_{d,\sigma}\pmod\pi.    \tag{6}
\]
This uses the same \([\pi]^{-1}\) reindexing as R19 (8), already accounted for by \((p/d)\). In particular the old-split branch uses the two fixed series with \(\sigma=1\). Equation (6) tests simultaneous vanishing of two prime-index coefficients of fixed analytic germs. The regular unit \(t/Z(t)\) is the reciprocal of a normalized elliptic logarithm, and the integration operates on the elliptic curve. An identification with fixed algebraic diagonals, a mixed Tate realization, or a horizontal nonvanishing theorem would require further input.

## The multiplicative finite logarithm and the same complete operators

The following representation of both \(\mathfrak T,\mathfrak S\) removes the normalized elliptic logarithm's reciprocal from their prime-index coefficients. It uses the full set of integer multiplication maps \([a]\), \(1\le a<p\), instead. Let
\[
 \operatorname{li}_{1,p}(a)=\sum_{h=1}^{p-1}\frac{a^h}{h}\in\mathbf F_p,\qquad
 W_{r,p}(a)=\frac{(1-a)^{r-1}}{(r-1)!}\operatorname{li}_{1,p}(a),
                  \qquad  r=2,3 .
\]
For every \(0\le k\le p-r-1\) one has the exact complete Fourier moment
\[
                    \sum_{a\in\mathbf F_p^\times} W_{r,p}(a)a^k
                          =\frac1{(k+1)\cdots(k+r)}.                 \tag{7}
\]
Indeed after expanding \((1-a)^{r-1}\) the sole surviving index in the \(i\)th term is \(h=p-1-k-i\), belonging to \(1,\ldots,p-1\). The factor \(\sum_a a^{p-1}=-1\) cancels the sign in \(h^{-1}=-(k+i+1)^{-1}\). The remaining alternating binomial sum divided by \((r-1)!\) is the partial fraction of the displayed reciprocal. In particular no endpoint polynomial remains to be paired with the elliptic functions.

Write \(\chi_2=0,\ \chi_3=3\) for the sectors in (1). For each requested prime-index coefficient in (2), one can replace the kernel \(H(t)I^r A_{\chi_r}g\) by
\[
 Z'(t) Z(t)^{r-2}\bigl(x(P(t))Z(t)^2-1\bigr)
       \sum_{a\in\mathbf F_p^\times} W_{r,p}(a)
                          A_{\chi_r}g\bigl(Q;t([a]P(t))\bigr).       \tag{8}
\]
Here \(t([a]P(t))\) is the formal parameter of the indicated integral multiplication map. The prefactor has order at least \(r+2\) in \(t\), so only degrees \(k\le p-r-3\) in the last factor matter to \([t^{p-1}]\). In these degrees the invariant parameter and all Taylor factorials used are integral at \(p\). In this parameter \([a]\) acts by multiplication by \(a\). Formula (7) gives exactly the ratio \(k!/(k+r)!\) relating the tagged Taylor term of \(A_{\chi_r}g\) to that of \(Z^{-r}I^rA_{\chi_r}g\). When \(r=2\) the zero term is removed by the central subtraction defining \(A_0\). This proves (8) at the required coefficient. In a composition one first extracts old slots, then uses (8) on the new integral input as in the proof of (5). The two occurrences of \(\mathfrak T\) and the occurrence of \(\mathfrak S\) in (4) can all be replaced in this way. The complete test now involves at most two finite logarithm weights in each summand, on the original elliptic multiplication translates. Knowledge of a single nonzero value such as \(\operatorname{li}_{1,p}(2)\) does not evaluate the sum.

There is also an exact characteristic-zero description of the weights in (7). Let \(\delta_t g(Q)=g(Q+P(t))-g(Q)\), a difference of order \(t\). As a power series in \(Y\), set
\[
\begin{split}
 G_r(Y)&=\frac{(1+Y)-\sum_{h=0}^{r-1}\log(1+Y)^h/h!}
                      {\log(1+Y)^r}
       =\sum_{k\ge0} c_{r,k}Y^k,\\
 c_{r,k}&=\int_0^1 {v\choose k}\frac{(1-v)^{r-1}}{(r-1)!}\,dv.
\end{split}                                                         \tag{9}
\]
To check this, integrate the formal series \((1+Y)^v\) coefficient by coefficient. In the invariant parameter \(z=Z(t)\), translation is \(\exp(zD)\), whence
\[
 G_r(\delta_t)g
       =\sum_{k\ge0}\frac{D^k g}{(k+r)!}\,Z(t)^k .
\]
Taking its same fourth-root sector gives \(Z^{-r}I^r A_{\chi_r}g\), with the extra central subtraction \(g/r!\) for \(r=2\). The formal difference series converges \(t\)-adically because \(\delta_t^k\) is divisible by \(t^k\). For \(k\le p-r-1\), (7) applied to the rational polynomial \({v\choose k}\) shows that \(c_{r,k}\equiv\sum_a W_{r,p}(a){a\choose k}\). Formulas (8)–(9) keep the finite logarithm, the full elliptic input, and the resonant cutoff in the same equality. The formal operator in (9) has unbounded order. The fixed four-slot construction of (4) and the finite elliptic average (8) provide different arithmetic implementations of the equal coefficients.

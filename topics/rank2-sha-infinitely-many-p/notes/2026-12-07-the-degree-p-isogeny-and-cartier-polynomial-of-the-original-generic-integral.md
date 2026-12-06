# A degree-\(p\) isogeny and the Cartier polynomial of the original generic integral on \(E_{17}\)

Date: 2026-12-07 (Asia/Taipei). Theorem: for each indicated study prime, the reduction of the full generic integral from the [six-factor note](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md) is the leading coefficient of a polynomial of degree at most seven on the original curve. The construction includes both first Mellin moments, using one étale CM isogeny of degree \(p\). Cross-prime nonvanishing of the leading coefficient remains open.

## 1. Sources, field and normalization

Use \(E:y^2=x^3+17\), \(\omega=dx/(2y)\), \(t=-x/y\), \(\partial=d/\omega\), \(p>7\) split in \(K=\mathbf Q(\sqrt{-3})\), \(p\ne13,17\). Use the sufficient condition of §3 of the six-factor note, \(\pi,\bar\pi\equiv1\bmod68\), where \(\pi=\psi(\mathfrak p)\), \(v_p(\pi)=1\). It holds on the fixed positive-density ray there, as well as in the separate \(13873\) example. Set \(b=\bar\pi,\ d=p-1,\ A=a_p=\pi+b\in\mathbf Z,\ a=A\bmod p=b\bmod p\ne0\). Take all reductions at the indicated embedding. For the sigma derivative write \(Z=\partial\sigma/\sigma\), with sigma interpreted in \(t\) through the formal logarithm.

In §1 of the six-factor note \(S=-UV/84\), where \(U,V\) are the actual two degree-\(N=17\) sections of type 3, each with order 3 at \(O\). For their integral Amice measures use the same \(\Omega_p\) and write \(h_i(F)=(\partial^iF)(0)\). Full moments equal \(\Omega_p^i h_i(F)\). On the residue field \(\Omega_p^d=a^{-1}\): compare the \(T^p\) coefficients of \(\beta([p]_{\mathbf G_m}T)=[p]_E\beta(T)\) for the formal isomorphism \(\beta(T)=\Omega_p T+\cdots\). The reduction of \([\pi]\) is Frobenius and \([p]=[b][\pi]\). Keep \(\ell(x)=\log_p(x)/\log_p(1+p)\) for units and denote their Teichmüller representatives by \([x]\).

## 2. The finite logarithm and its two genuine input moments

We give the coefficient calculation to fix signs and account for every input. With \(x,y\) units, let \(r=x/y\bmod p\notin\mu_6\), \(s=r^3\). For the finite logarithm \(L(X)=\sum_{i=1}^{p-1}X^i/i\) in \(\mathbf F_p[X]\), the integrand \(\ell((1+(x/y)^3)/(1-(x/y)^3))\) reduces to
\[
 a_0(s)+a_1(s)(\ell(x)-\ell(y)),\qquad
 a_0(s)=\frac{L(-s)}{1+s}-\frac{L(s)}{1-s},\qquad
 a_1(s)=\frac{6s}{1-s^2}.                                      \tag{1}
\]
Indeed \(\ell(1+[s])\equiv L(-s)/(1+s)\) follows by expanding \((1+[s])^p\) modulo \(p^2\) and using \(\binom pi/p\equiv(-1)^{i-1}/i\). Replacing \([s]\) by \((x/y)^3=[s](1+3p(\ell(x)-\ell(y)))\bmod p^2\) gives (1).

Expand the indicator \(x/y\equiv r\) over \(\mathbf F_p^\times\). Its inverse group order is \(-1\bmod p\), which cancels the minus in the generic integral's normalization \(-1/504\). Only indices \(j\equiv3\bmod6\) contribute by the two actual type-3 symmetries, and \(k=d-j\). Thus \(3\le j,k\le p-4\). The multipliers are
\[
 \sum_{r\notin\mu_6}r^{-j}a_0(r^3)=6H_j+C_p,\qquad
 \sum_{r\notin\mu_6}r^{-j}a_1(r^3)=-3(1+2j),                  \tag{2}
\]
where \(H_j=\sum_{i=1}^ji^{-1}\) and \(C_p\) is independent of \(j\); sums over \(r\) are in \(\mathbf F_p^\times\). Here is a verification. Put \(m=d/3,\ h=d/6,\ q=j/3\) (odd). Since \(L(1)=0\), \(L(s)/(1-s)=\sum_{n=1}^{p-2}H_ns^n\) is polynomial. Summing it over \(s\in\mu_m\) against \(s^{-q}\) gives \(m(H_q+H_{q+m}+H_{q+2m})\). Removing \(s=\pm1\) subtracts a constant independent of odd \(q\). Substituting \(s\mapsto-s\) into the other term of \(a_0\), and using the three cube preimages, multiplies this expression by \(-6\). The successive differences of \(H_q+H_{q+m}+H_{q+2m}\) equal \(3(H_{3q}-H_{3q-3})\), since \(3m=-1\bmod p\). This proves the first formula. For \(a_1\), square \(s\) and put \(e=(q-1)/2\) to obtain \(36\sum_{v\in\mu_h\setminus\{1\}}v^{-e}/(1-v)\). At \(e=0\) the sum is \((h-1)/2\) by pairing inverses (the fixed \(-1\), if present, contributes \(1/2\)). Successive differences up to \(e=h-1\) are \(-1\). This gives \(18(h-q)=-3(1+2j)\).

The constant term in (2) multiplies \(\sum_j h_j(U)h_k(V)=0\bmod p\). Indeed \(h_d(S)=0\bmod p\) since its unit mass is zero, and the binomial coefficients in \(\partial^d(UV)\) reduce to \((-1)^j=-1\) on these indices.

For the log-moment difference, on the unit square replace \([x]^j[y]^k\) by \(x^j y^k\bmod p\) and \(\ell(x)-\ell(y)\) by \((x^d-y^d)/(pd)\bmod p\). After multiplication by \(x^j y^k\) the full moments may be used, since the removed part is zero modulo \(p^2\) before division. Consequently, with all following sums over those \(j,k\),
\[
\begin{split}
 \Delta_j&=h_{d+j}(U)h_k(V)-h_j(U)h_{d+k}(V)\in p\mathbf Z_p,\\
 504 I_{\rm gen}
  &=\sum_j\left\{\frac{6H_j}{a}h_j(U)h_k(V)
       +\frac{3(1+2j)}{a^2}\frac{\Delta_j}{p}\right\}\pmod p .       \tag{3}
\end{split}
\]
The second plus sign uses \(d=-1\bmod p\). In particular (3) has retained both inputs at the shifted positive weight.

## 3. One étale isogeny pays the divided derivatives

Let \(F\) denote \(U\) or \(V\), and set
\[
 f_F=r_b^N(F/\sigma^N)\circ[b],\qquad r_b=\sigma(bz)/\sigma(z)^p,
 \qquad T=\sigma(z)^{Np}.
\]
The division-function equality and frame of R300 §2 give \(F(bz)=T f_F\). The displayed product means \(r_b^N\) times the pullback of \(F/\sigma^N\). Its divisor is \([b]^*\operatorname{div}(F)-Np(O)\), where \(\operatorname{div}(F)\) is the effective section divisor. Thus \(f_F\) is a rational function with its only pole at \(O\), of order exactly \(Np-3\). It is integral in the good Weierstrass model: \(F([b]t)\) has integral series, \(\sigma(t)/t\) is a unit, and hence the Laurent coefficients of \(f_F\) are integral. Eliminating the principal part in the basis \(1,x^i,x^i y\) of \(L((Np-3)O)\), whose leading orders are distinct and coefficients units, proves integrality of the rational-function coordinates. In particular all derivatives used below are integral Laurent functions.

For \(j\ge1\), define **before reduction**
\[
 L_j(f)=\frac{\partial^{d+j}f-A\partial^jf}{p}
       =\partial^{j-1}\frac{\partial^pf-A\partial f}{p}.        \tag{4}
\]
Use the integer \(A=a_p\) here. In characteristic \(p\), \(\partial^p=a\partial\) on the function field and the completed Laurent field at \(O\). Indeed in the ordinary formal multiplicative coordinate \(\partial=\Omega_p^{-1}(1+T_0)d/dT_0\), and the \(p\)-th power of \((1+T_0)d/dT_0\) equals itself as a continuous derivation. Alternatively this is the restricted invariant derivation with Hasse coefficient \(a\). It follows that the numerator of (4) reduces to zero in the special-fiber function field. In the above integral rational-function basis every coefficient is divisible by \(p\), so (4) is integral. The derivatives and division preserve the assertion that the only possible pole is \(O\). In characteristic zero its pole order is at most \(Np-3+d+j\).

For every \(n\), Leibniz's rule and \(\partial T/T=pNZ\) give, modulo \(p^2\) in the integral Laurent field,
\[
 T^{-1}\partial^n(Tf)
 =\partial^nf+pN\sum_{i=1}^n\binom ni(\partial^{i-1}Z)\partial^{n-i}f . \tag{5}
\]
Indeed \(T^{-1}\partial^i T\equiv pN\partial^{i-1}Z\bmod p^2\) for \(i\ge1\) by induction. The Laurent-integral \(Z\) satisfies
\[
                 \partial^{p-1}Z-aZ=-Z^p\pmod p .                \tag{6}
\]
To see this, expand \(\partial^p\sigma/\sigma\) from \(\partial\sigma=Z\sigma\). Of the integer Bell-polynomial coefficients in degree \(p\), only the two partitions \(p\) and \(1+\cdots+1\) survive modulo \(p\), giving \(\partial^{p-1}Z+Z^p\). The formal derivation identity gives \(aZ\) for the same expression. One can also check the geometric lift from the exact identity \(Z(bz)=\pi Z(z)+b^{-1}\partial\log r_b\).

Subtract \(A\) times (5) for \(n=j\) from (5) for \(n=p-1+j\) and divide by \(p\). The correction to \(L_j(f)\), modulo \(p\), is
\[
                           -N Z^p\partial^{j-1}f .              \tag{7}
\]
In detail write \(p-1+j=p+(j-1)\). By Lucas the nonzero binomials in its sum have \(i=u\) or \(p+u\), \(0\le u\le j-1\), with coefficient \(\binom{j-1}u\). The first group has \(u\ge1\), and \(\partial^{p-1+j-u}f=a\partial^{j-u}f\). In the second group, for \(u\ge1\) we have \(\partial^{p-1+u}Z=a\partial^u Z\). Pascal's identity combines these terms into the subtracted sum with coefficients \(a\binom ji\), except for its \(aZ\partial^{j-1}f\) part at \(i=1\). The remaining \(u=0\) term in the second group is \((\partial^{p-1}Z)\partial^{j-1}f\). Equation (6) proves (7).

Write \(f=f_U,\ g=f_V\) and put, on the special fiber,
\[
 R_j=L_j(f)\partial^kg-\partial^jf L_k(g),\qquad
 W_j=\partial^{j-1}f\partial^kg-\partial^jf\partial^{k-1}g.
\]
In the difference of the two derivative products at \(bz\), the chain rule gives the same \(b^{2d}\) on both sides. Adding and subtracting \(A\partial^j(Tf)\partial^k(Tg)\) before dividing by \(p\), then using (5)–(7), gives \(T^2(R_j-NZ^p W_j)\) modulo \(p\). Its constant Laurent coefficient at \(O\) is \(b^{2d}\Delta_j/p\bmod p=\Delta_j/p\bmod p\). The same argument without division gives the constant term of \(T^2\partial^jf\partial^kg\) for \(h_j(U)h_k(V)\), since \(b^d=1\bmod p\).

Here are the pole checks needed for taking these coefficients. Only \(O\) occurs. For \(R_j,W_j,\partial^jf\partial^kg\) the respective upper bounds are \(36p-8,\ 35p-8,\ 35p-7\), using \(j+k=p-1\) and that an invariant derivative raises pole order at most one. By the actual sixfold symmetry, \(\sigma=t(1+O(t^6))\) and \(Z=t^{-1}(1+O(t^6))\). Thus on reduction
\[
             T^2=t^{34p}(1+O(t^{6p})),\qquad
             T^2 Z^p=t^{33p}(1+O(t^{6p})).
\]
The next possible corrections would require poles of orders at least \(40p\) or \(39p\), respectively. None contributes. In particular the full divided term equals
\[
            \Delta_j/p=[t^{-34p}]R_j-17[t^{-33p}]W_j\bmod p.    \tag{8}
\]

## 4. The fixed eight-dimensional space and its leading coefficient

Take the actual rational parameter \(t=-x/y\), \(\tau=dt/t\), and the following rational function on \(E_{\mathbf F_p}\):
\[
 Q=\sum_j\left\{\frac{6H_j}{a}\partial^jf\partial^kg
        +\frac{3(1+2j)}{a^2}\big(R_j-17t^{-p}W_j\big)\right\}.
\]
By (3) and (8), \(504 I_{\rm gen}=[t^{-34p}]Q\). Put \(\eta=C(Q\tau)\), with \(C\) the Cartier operator. In the local expansion using \(dt/t\), Cartier takes the \(p\)-th roots of the coefficients whose exponents are multiples of \(p\). All rational-function reductions here are over \(\mathbf F_p\). Hence \(504 I_{\rm gen}=[t^{-34}](\eta/\tau)\).

The poles of \(Q\) are bounded by \(36p-8\) at \(O\), and by \(p\) at each of the two \(x=0\) points, because of \(t^{-p}\). The function \(t\) has simple zeros at those two points and \(O\), and simple poles at the three nonzero two-torsion points \(y=0\). Consequently \(\tau\) has only simple poles there. On a differential of pole order \(M\ge1\), Cartier gives order at most \(1+\lfloor(M-1)/p\rfloor\), by the same local expansion. Thus \(\eta\) has pole order at most 36 at \(O\), 2 at the two \(x=0\) points and 1 at the three \(y=0\) points. Zeros of \(\tau\) produce no new poles of \(\eta\); the division by \(\tau\) above was only for its Laurent coefficient at \(O\).

For the automorphism \(z\mapsto\zeta z\), \(f,g\) both have type \(3-17p=4\bmod6\), since \(F(bz)=T f_F\). Each derivative lowers type by one, \(d=0\bmod6\), and \(t\) has type 1. Therefore \(Q\) has type 2. Cartier preserves that type since \(p=1\bmod6\) and \(\tau\) has type zero. Now \(x^2y\,\eta/\omega\) has no finite poles and is invariant: the weights of \(x,y,\omega\) are \(-2,-3,1\). In the affine coordinate ring \(\mathbf F_p[x]\oplus y\mathbf F_p[x]\), only the powers \(x^{3i}\) are invariant. The bound at \(O\) gives \(6i\le36+7=43\). Consequently
\[
     \boxed{\quad \eta=\frac{P_p(x^3)}{x^2y}\,\omega,\qquad
            \deg P_p\le7,\qquad 504 I_{\rm gen}=-[X^7]P_p(X).\quad}
\]
Indeed \(x\sim t^{-2}, y\sim-t^{-3},\omega\sim dt\); the top monomial is the sole contributor to the \(t^{-34}\) coefficient of \(\eta/\tau\). The formula computes the full original generic integral modulo \(p\) in a fixed space on \(E_{17}\). The isogeny \(b\), divided derivatives and coefficients in its input still vary with \(p\).

## 5. Regularity at the two- and three-torsion points and the original six-dimensional theta block

The local construction of \(Q\) gives more than the divisor bound in §4. We use the actual symmetries of \(f,g\) and the **integral** operators \(L_j\), before and after reduction. At each nonzero two-torsion point \(T_2\), the involution \([-1]\) fixes the point. The functions \(f,g\) are even. Both \(j\) and \(k\) are odd and \(d\) is even, so \(\partial^jf,\partial^kg,L_j(f),L_k(g)\) are odd and all vanish at \(T_2\). In particular \(R_j\) and the harmonic product vanish to order at least two. The factor \(t^{-p}\) itself vanishes to order \(p\) there; \(W_j\) is regular. Thus \(Q\tau\), and hence its Cartier image \(\eta\), is regular at all three points. This proves \(P_p(-17)=0\) in the formula of §4, since \(y\) has simple zeros there and \(\omega\) is nowhere zero.

Both \(x=0\) points \(T_3\) are fixed by the order-three CM automorphism. In a local parameter with type one at such a point (for example \(x\), whose weight is \(-2=1\bmod3\)), the nonzero orders of an eigenfunction are congruent to its type modulo three. Here \(f,g\) have type one modulo three and \(j=k=0\bmod3\). Thus \(\partial^jf,\partial^kg,L_j(f),L_k(g)\) vanish to order at least one at \(T_3\), while \(\partial^{j-1}f,\partial^{k-1}g\) vanish to order at least two. Consequently \(W_j\) vanishes to order at least three. Since \(t\) has a simple zero at \(T_3\), \(Q\tau\) has pole order at most \(p-2\) at that point. Cartier therefore gives at most a simple pole. The residue at a fixed point is invariant under the stabilizer, whereas \(\eta\) transforms by the nontrivial character of type two on \(\mu_3\). Its residue is zero, so \(\eta\) is regular at both points. This proves \(P_p(0)=0\). These arguments can be made over the algebraic closure of the residue field and then descended.

Write \(P_p(X)=X(X+17)R_p(X)\), with \(R_p=\sum_{i=0}^5 r_iX^i\). Using \(y^2=x^3+17\) gives the actual exact differential and its polynomial primitive with zero constant term:
\[
 \eta=\tfrac12 xR_p(x^3)\,dx=dB_p(x),\qquad
 B_p(x)=\sum_{i=0}^{5}\frac{r_i}{2(3i+2)}x^{3i+2}.
\]
The denominators \(2(3i+2)\) are units at the study primes. This is the unique primitive in the indicated span (its exponents are positive and prime to \(p\)); no uniqueness among unrestricted characteristic-\(p\) functions is asserted. In the integral ordinary formal frame, \(\sigma^{34}B_p(x)\) is in the reduction of the exact original six-dimensional R297/R300 block with basis \(\sigma^{34}x^{2+3i}\), \(0\le i\le5\). Its value at \(O\) is \(r_5/34\), since only the \(x^{17}\) basis vector has nonzero value there. The signs in §4 now read
\[
         504 I_{\rm gen}=-r_5=-34\,(\sigma^{34}B_p)(O).
\]
This block identification retains the degree-\(p\) isogeny and divided derivatives in the actual coefficients \(r_i\). It supplies no identity asserting that this vector is the reduction of one fixed characteristic-zero theta vector for all \(p\).

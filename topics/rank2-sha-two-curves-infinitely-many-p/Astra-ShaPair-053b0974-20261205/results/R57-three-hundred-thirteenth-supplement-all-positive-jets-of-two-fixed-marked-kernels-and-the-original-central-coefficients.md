# All positive jets of two fixed marked kernels and the original central coefficients

**R57 Supplement 313. Proved fixed-kernel comparison and central extraction. Both infinitude goals remain open.** This continues [R312](R57-three-hundred-twelfth-supplement-the-first-high-coefficient-and-twice-the-ground-mixed-digit.md). Use the original \(E_d\), \(d=137,219\), the full \(f=8d\) marking and all the conventions of R303, R305, R309 and R312. All primes \(p\equiv3\bmod4\) below are sufficiently large outside their fixed exclusions; put \(q=p^2,\ N=q-1,\ M=N/4\). The two packets used **on the same curve** are
\[
 a_Q=\bar\varepsilon_d(c)/(4f),\qquad
 a_Q^\star=\bar\varepsilon_1(c)/(4f),\qquad Q=c\Omega_d/f,\quad (c,f)=1 .
\]
Both retain all the unit classes of that modulus. The second is exactly R312's calibration packet. Write \(s=w^4,\ w=x^{-1/2},\ F=z/w,\ \Delta=1-d^2s\) as in R305. A star means that only the packet is changed.

Here are fixed two-variable germs independent of the study prime. For \(j\ge1\), define \(f_j\) by the \(j\)-th marked jet in R312, using the formal Laurent primitive \(\zeta\) for the completed first Eisenstein value in the second variable. Explicitly set
\[
 f_j(P)=\sum_Q a_Q\phi_Q(P)\,\mathcal B_j(L_{Q,1},\ldots,L_{Q,j}),\qquad
 J_j(s)=\frac{w^j f_j(P)}{\sqrt\Delta F}.
\]
Here \(\mathcal B_j\) is the complete exponential Bell polynomial, given by
\(\sum_{j\ge0}\mathcal B_j T^j/j!=\exp(\sum_{r\ge1}L_{Q,r}T^r/r!)\) for each mark. Its coefficients are integers by the partition formula. The logarithmic derivatives are
\[
 L_{Q,1}=\zeta(P)+s_Q(P),\qquad
 L_{Q,r}=\wp^{(r-2)}(Q)-\wp^{(r-2)}(Q+P)\quad(r\ge2).
\]
These are the derivatives of the logarithm in the first slot of the translated kernel, with the first one completed as in R312. At a first-division point the formal primitive gives exactly the required completed value by R309. The first Laurent poles in \(L_{Q,1}\) cancel; \(\phi_Q\) has just a simple pole at zero. Thus \(w^j f_j\) is regular. The simultaneous rotation \(P,Q\mapsto iP,iQ\) gives factors \(i,\ i^{-1},\ i^{-r}\) on \(a_Q,\phi_Q,L_{Q,r}\) respectively, and \(i\) on \(w\). Hence \(J_j\) is a series in \(s\) over a fixed number field. The two fixed kernels are \(\sum_{j\ge1}J_j(s)T^j/j!\) and its starred version. In particular \(J_1=J,\ J_2=H_*\); at \(j=2\) we use the full raw jet before the separate half-index correction in \(S_n\).

## Statement

Let \(\mathcal S,\mathcal S^\star\) be R312 (A1) on the full smoothed Robert inputs of the two packets, using the same smoother \(c_0\equiv1\bmod f\), the same Honda frame and the same division point. Use \(v=v_p\), with \(v(p)=1\). The starred series is an analytic unit. Put
\[
 R(x)=\frac{\mathcal S(x/N)}{\mathcal S^\star(x/N)},\quad
 n_h=\frac{p^{2h+1}+1}4,\quad m_h=p(1+q+\cdots+q^{h-1}).
\]
For **every** \(j,h\ge1\), define
\[
 D_{j,h}=p^{j(m_h+1)} [s^{j n_h}]J_j(s),\qquad
 r_{j,h}=D_{j,h}/D_{j,h}^\star .
\]
Then \(D_{j,h}\) is integral, \(D^\star_{j,h}\) is a unit and
\[
 \boxed{\quad r_{j,h}\equiv R(j)\pmod {p^{\,2h+1+v(j)}}.\quad}                  \tag{1}
\]
This includes \(N\mid j\), where the angular character is trivial. The congruence uses the actual coefficient ratio, without a surviving Gaussian period, a Gauss sum or a choice of a local unit. The two coefficients are from fixed germs. The passage to the center will use varying **jet order**, not variation of \(h\) at a fixed \(j\).

Write \(c_k=[x^k]R(x)\); then \(c_0=c_1=0\). If the original usual \(\Sha[p^\infty]\) is infinite, \(c_2=c_3=0\), by R312's full corank comparison. In particular
\[
 \begin{split}
 c_2&\equiv 3r_{1,2}-3r_{2,2}/4+r_{3,2}/9,\\
 c_3&\equiv -5r_{1,2}/2+r_{2,2}-r_{3,2}/6\pmod {p^5}.
 \end{split}                                                            \tag{2}
\]
Failure of either right-hand side to vanish proves whole primary finiteness. Below we obtain each of the two Taylor coefficients to every precision using only a number of jet orders linear in the precision, and also by explicit limits with only two jet orders at each depth. The earlier integral-depth group bounds retain the priorities in R312. This comparison does not prove that the two central coefficients fail to vanish simultaneously for an infinity of study primes.

## The common local input

For each packet take the logarithmic derivative of the smoothed product over \(\ker\varepsilon\bmod f\), as in R312 (3), where \(\varepsilon=\varepsilon_d\) or \(\varepsilon_1\) respectively. For the starred product, the preimage of the dyadic kernel is intersected with the unit classes modulo \(f\); the removed Euler factors at the additional primes are therefore retained in the marked value. The factors are normalized as in R312, dividing logarithms by 12 if necessary. These products are units at the origin at all the good primes under consideration. Their logarithmic differentials are integral there and satisfy the differentiated distribution under \([\pi]\), \(\pi=-p\). Indeed \(\varepsilon(-p)=1\) in either packet, so this endomorphism permutes the corresponding old orbit. For a single factor, distribution up to a constant follows by comparing divisors as in R309, since \(p\) is prime to the smoothing integer. The constant disappears on differentiation. All old coefficients can be taken in a fixed unramified extension locally. For the starred logarithmic differential the old kernel is Galois-stable under the local \(q\)-Frobenius, which acts as \([-p]\) on the prime-to-\(p\) torsion. Only the differentiated distribution and integrality are needed for this reference; no Selmer bound for it is used.

In R312 (A1) the reduction is constant, namely \(C_1\bmod p\): \(R_0/p=p,\ R_1=1\) and the bounds there eliminate all other terms. Double Cartier for the logarithmic differential, or the sum of its marked logarithmic terms before division by 12, gives \(C_1=C_0^q\bmod p\). Here \(C_0\) for the star is a unit by the rank-zero value in R312, multiplied by the study units \(fb(c_0^2-c_0)\) in the strict coordinate \(z=b\ell\). Thus \(\mathcal S^\star\) is invertible in the integral restricted power series ring.

## Comparing the true angular sums, including the trivial one

Retain \(t_1,t_0,\tau,G_j,g_j,F_j,\nu_j,\Lambda_{j+1}\) of R312 at **all** positive \(j\). In particular \(t_0=\omega(-f)t_1,\ t_1^N=p\tau\), and
\[
 \begin{aligned}
 F_j&=N^{-1}t_0^{-jp}\sum_{a\in\mathbf F_q^\times}
          \omega(a)^{-jp} f_j([a]P_0),&
 g_j&=t_1^{-j(p+1)}\sum_{b'\ne0}\omega(b')^{-j}
                      \exp(2\pi i\,\operatorname{Im}(b')/p),\\
 \nu_j&=N^{-1}t_1^{j-N}\sum_{a\ne0}\omega(a)^j(D_z^j B_a)([a]P_\star),&
 \Lambda_{j+1}&=f b^{j+1}M_j \nu_j,\qquad
 M_j=c_0^2-c_0^{j+1}\omega(c_0)^{-j}.
 \end{aligned}
\]
Here \(B_a\) denotes the complete marked function (its subscript denotes the packet, not the summation variable). The last equality follows verbatim by differentiating the quartic projection of the first logarithmic row \(j\) times as in R312 (3); \(M_j\equiv c_0^2-c_0\bmod p\). Only the character exponent of \(\omega\), not the exponent of \(t_1\), is reduced modulo \(N\).

Let \(k=j+1,\ W=j/N,\ (W)_j=\prod_{r=0}^{j-1}(W+r)\). If \(N\nmid j\), we have
\[
 F_j=-\tau g_j\,\nu_j/p^j,\qquad
 \Lambda_{j+1}=-\frac{(W)_j}{N\tau}\mathcal S(W).                   \tag{3}
\]
For the first identity the two expansions in R312 (2) now give, before the powers of \(t_0,t_1\) and the averages, the factors
\[
 (-1)^j j!f^j G_j/\Omega_d^{k},\qquad
 (-1)^j j!f^j p^k\bar\varepsilon(p)^{-1}\omega(-f)^{-j}/\Omega_d^k
\]
times \(L_{fp}(\bar\psi^{\,k}(\omega^j\circ\psi),k)\), using \(\psi((x))=\varepsilon(x)x\) in each packet. Indeed the \(j\)-th kernel derivative gives the factorial and power \(k\) by the same Bannai–Kobayashi formula. The additive sum when \(p\nmid\gamma\) gives \(G_j\omega(\gamma)^j\), and when \(p\mid\gamma\) it vanishes by the nontrivial multiplicative character. On the opposite side \(pc-fa+fp l=\gamma\) parametrizes precisely the unit classes with \(p\nmid\gamma\). The four associates give the exact ideal factor since \(\bar\varepsilon^k\varepsilon^j=\bar\varepsilon\). This is absolutely convergent for \(j>1\), and \(j=1\) is already covered in R312. Now \(\bar\varepsilon(p)=-1,\ t_0/t_1=\omega(-f)\) give (3).

For the second identity in (3), \(qW=W+j\) and \(W\) is not an integer. Hence
\[
 R_n(W)=\prod_{r=1}^j(n-r-W)/\big((-1)^j(W)_j\big)
\]
for **every** \(n\ge0\), with value \(q\) at zero. In the local residue calculation of R312 at \(\tau\), the order \(j+1\) pole now gives the factor \(-\tau^{-W}(W)_j/j!\) against the series \(\mathcal S(W)\). More explicitly use \(p^{-1}t^{-W-1}U(t)^{-k}\sum_m C_m(pt)^m\,dt\) and extract the degree \(j\) Taylor term of \(t^{n-W-1}\) at \(\tau\). The local substitution \(t=Z^N/p\) with \(t^W=\tau^W(Z/t_1)^j\), followed by rotation averaging as in R309 (8), gives \(N\tau^{1-W}\Lambda_{j+1}/j!\). The series converge after clearing the finite pole order, so the residue argument works for arbitrary \(j\).

If \(j=Nn\), \(n\ge1\), both equalities need a correction. In the first, \(G_j=-1\), and the additive sum on \(p\mid\gamma\) is \(N\), not zero. Put \(\pi=-p\). The Euler term from multiples of the Gaussian prime \((p)\) is \(\pi^{-k}\) times the sum before deleting this prime: \(\psi((p))=\pi\) in both packets. Consequently the first equality in (3) acquires the factor
\[
 \frac{-1+q\pi^{-k}}{-(1-\pi^{-k})}
        =\frac{\pi^k-q}{\pi^k-1}.
\]
On the other hand, the angular sum for \(\Lambda_{j+1}\) is the differentiated norm with the origin removed:
\[
 \Lambda_{j+1}=(p\tau)^{n-1}(\pi^k-1)\,D_H^k\log G(0)/N.
\]
R312 (A2), using \((n)_j=(qn-1)!/(n-1)!\), gives
\[
 \Lambda_{j+1}=\frac{(n)_j}{N\tau}
             \frac{\pi^k-1}{1-\pi^k/q}\,\mathcal S(n)
\]
as a product identity. This argument retains the terms beyond \(qn\) of (A1), where substituting an integer into the nonintegral telescoping formula would be invalid. Combining these corrections, and writing \(e_j=1\) for \(N\nmid j\), \(e_j=q\) otherwise, yields the same formula for both packets:
\[
 p^j F_j=\frac{e_j g_j(W)_j}{N f b^{j+1} M_j}\,\mathcal S(W).          \tag{4}
\]

## Cancellation of all the digit costs

Write \(j_0\in[1,N]\) for the representative of \(j\bmod N\), and \(s_p\) for the sum of the base-\(p\) digits. For every \(j\ge1\),
\[
 v((W)_j)=\frac{j-s_p(j_0)}{p-1},\qquad v(e_j g_j(W)_j)=0.           \tag{5}
\]
In fact let \(\alpha=j/(1-q)\), and \(A_L\) the representative of \(\alpha\bmod p^L\) between zero and \(p^L-1\). Its digits are eventually the repeating two digits of \(j_0\) since \(\alpha=j_0/(1-q)-(j-j_0)/N\). Subtraction of the finite integer affects only finitely many positions, the repeating block being nonzero. This includes the repeating digits \(p-1,p-1\). For large \(L\), \(A_L\ge j\), and \(A_L-j=q A_{L-2}\) by \(\alpha-j=q\alpha\). Legendre's formula for \(A_L!/(A_L-j)!\) gives
\((j-s_p(A_L)+s_p(A_{L-2}))/(p-1)\), precisely the first expression in (5). The falling factorials converge to \((-1)^j(W)_j\ne0\).

For \(j_0<N\), write \(j_0=A+pB\) and \(m=A+B\). Then \(v(G_j)=m/(p-1)\). To see this for \(m\le p-1\), expand the additive phase with \(\zeta_p-1\), using the representative of \(\operatorname{Tr}(\beta x)\) in \([0,p-1]\), \(\beta\ne0\). The constant coefficient is exactly zero. Below degree \(m\), summation against \(x^{-j_0}\) vanishes modulo \(p\), because a power from \((\beta x+\beta^p x^p)^l\), \(l<m\), cannot have exponent \(j_0\bmod N\). Indeed all exponents are positive and at most \(p(p-1)<N\) for \(l>0\), and their two digits sum to \(l\). At degree \(m\) the surviving coefficient modulo \(p\) is \(N\beta^A(\beta^p)^B/(A!B!)\). Lower positive degrees with a factor of \(p\) cannot interfere even at \(m=p-1\). If \(m>p-1\), use \(G_jG_{N-j_0}=\omega(-1)^j q\), by the usual substitution of the quotient of the two summation variables and additive orthogonality. The complementary digit sum is \(2(p-1)-m\). Finally \(G_j=-1\) if \(j_0=N\), and \(v(e_j)=2=s_p(N)/(p-1)\) in exactly this case. Subtracting \(j/(p-1)\) for \(t_1^{j(p+1)}\) proves the unit statement.

## Uniform coefficient extraction

We work on the same first-division disc \(v(s)\ge1/(2M)\) as R309. On the boundary \(v(w)=1/(2N)\), \(v(\zeta)\ge-1-1/(2N)\), \(v(s_Q)\ge-1/(2N)\), \(v(\phi_Q)\ge-1/(2N)\) in Gauss valuation. For \(r\ge2\) all \(L_{Q,r}\) are integral on this disc. There is no increasing exceptional set: invariant differentiation preserves regular functions locally at the marked good sections, or one can use the integral identities \(D_z x=2y,\ D_z y=3x^2-d^2\) at \(Q+P,Q\). Since the Bell polynomial is integral, the boundary Gauss valuation of \(w^jf_j\) is at least \(-j-1/(2N)\) for every \(j\). At each primitive point \(P_a\) we have \(v(w_a)=1/N,\ v(\zeta(P_a))=-1+p/N\). Hence
\[
 v(w_a^jf_j(P_a))\ge -j+j/(p-1)-1/N .
\]
The only possible poles of \(J_j\) on the disc are the \(M\) simple zeros \(s_a\) of \(F\). Their coefficients in front of \(1/(1-s/s_a)\) are \(-4w_a^j f_j(P_a)\) by R309 (2). Subtracting these terms gives an analytic function with boundary valuation at least \(-j-1/(2N)\) by the preceding bounds and \(v_{\rm Gauss}(F^{-1})=1/2\). At the index \(j n_h\), after multiplication by \(s_0^{j n_h}\), its error has valuation at least
\[
 j n_h/(2M)-j-1/(2N).
\]
For \(a_0=v_p(j)\) and sufficiently large \(p\), this exceeds
\(-j+j/(p-1)+2h+a_0+(4p-1)/N\) uniformly in \(j,h\ge1\), by \(n_h/M>p^{2h-1}\) and \(a_0\le j-1\).

In the sum of principal parts, replace \((w_0/w_a)^{j(p^{2h+1}+1)}\) by \((w_0/w_a)^j\omega(a)^{-jp}\). The error in that factor has valuation at least \(2h+a_0+4p/N\): in R309's estimate for \(\xi_a^{p^{2h+1}}\) raising to \(j\) gains at least \(a_0\), since the first \(p\)-th power was already in the logarithm range. Thus
\[
 v(s_0^{j n_h}[s^{j n_h}]J_j+Nw_0^j t_0^{jp}F_j)
 \ge -j+j/(p-1)+2h+a_0+(4p-1)/N .
\]
This uses the full orbit with its fourfold multiplicity. The inequality is uniform also for the starred packet.

Use \(n_h/M=m_h+1/(p-1)\), and multiply through by \(p^{j(m_h+1)}s_0^{-j n_h}\). By (4)–(5) this gives
\[
 D_{j,h}=\mathcal U_{j,h}\mathcal S(j/N)+
                 O_{\!v>2h+a_0},\qquad
 \mathcal U_{j,h}
 =-\frac{p^{jm_h}w_0^jt_0^{jp}}{s_0^{j n_h}}\,
       \frac{e_jg_j(W)_j}{f b^{j+1}M_j} ,
\]
where the error notation means strictly greater valuation than the indicated integer. This displayed multiplier is a unit, exactly the same for the two packets. It need not be individually replaced by its residue. Division by the starred equality is therefore legitimate. The quotient of coefficients is in the fixed unramified field, and the two analytic evaluations belong to the same unramified coefficient extension. Rounding proves (1).

## Recovering the two central coefficients

The original usual Selmer corank is at most the order of \(R\) at zero: the denominator is an analytic unit, \(N\) is a unit, and R312 (A2) retained all depths. The Mordell–Weil rank is two and the usual primary corank is even by the parity argument used there. For \(p\ge11\), (A1) in that proof gives for either packet a polynomial through degree four modulo \(p^5\) with the coefficient of degree \(i\le4\) divisible by \(p^i\). This property is preserved under taking a reciprocal with unit constant term and under multiplication. Consequently \(R(x)\equiv c_2 x^2+c_3 x^3+c_4 x^4\bmod p^5\). Interpolate \(R(x)/x^2\) at \(1,2,3\), using (1) with \(h=2\); this gives (2). In particular both low terms vanish to this precision exactly when \(r_{2,2}\equiv16r_{1,2}\) and \(r_{3,2}\equiv81r_{1,2}\bmod p^5\). The first equality alone could also hold for a polynomial with an additional \(x^2(x-1)(x-2)\) term. This last observation concerns interpolation, not an assertion that a particular global class realizes such a polynomial.

At any desired precision \(H\ge1\) one finite interpolation uses \(L=H+3\) and
\[
 2h+1\ge L+1+v_p(L!).
\]
At the nodes \(i=0,\ldots,L\) take zero for \(i=0\) and \(r_{pi,h}\) otherwise, and form the Lagrange interpolating polynomial \(P_H(X)\) of degree at most \(L\). Then
\[
 c_k\equiv p^{-k}[X^k]P_H(X)\pmod {p^H},\qquad k=2,3.                \tag{6}
\]
Indeed each Lagrange basis denominator divides \(L!\). Thus (1) allows replacement of the input values by \(R(pi)\) modulo \(p^{L+1}\) in the interpolated coefficients. Interpolation of exact values of \(R(pX)\) agrees with that series modulo \(p^{L+1}\) in degrees through \(L\): for each monomial of higher degree its interpolating polynomial is the remainder on division by the monic \(\prod_{i=0}^L(X-i)\), hence integral, while its coefficient has valuation at least its degree. This proves (6) after the final division. The linear count concerns jet orders, not the much larger spatial indices.

Alternatively for \(a\ge1\) set \(x=p^a\), \(h=2a\) and write \(U_a=r_{p^a,2a},\ V_a=r_{2p^a,2a}\). Then
\[
 c_2=\lim_{a\to\infty}\frac{U_a}{x^2},\qquad
 c_3=\lim_{a\to\infty}\frac{V_a-4U_a}{4x^3}.                       \tag{7}
\]
Both errors have valuation at least \(a\): (1) supplies \(5a+1\) digits before division, and the respective Taylor tails start in degrees three and four. In particular either a failed finite congruence from (6) or a violation of the corresponding divisibility in (7) proves whole primary finiteness. This does not prove a converse if both Taylor coefficients are exactly zero. The missing horizontal assertion is to force an actual failure at infinitely many distinct study primes on one of the two original packets. Complex nonvanishing at the moving positive weights alone does not give that assertion.

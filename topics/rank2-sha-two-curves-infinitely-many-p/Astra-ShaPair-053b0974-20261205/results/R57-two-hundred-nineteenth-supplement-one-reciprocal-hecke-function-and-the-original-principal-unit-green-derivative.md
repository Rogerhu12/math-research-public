# A single reciprocal Hecke function and the principal-unit pairing at both original divisors

Use the algebra \(\mathcal D=(-1,-3)\), its order \(\mathcal O\), the Gaussian field \(K\), old primes \(S\), finite group \(G\), its free projective unit subgroup \(\Gamma\), the fixed proper \(K\)-curve \(Z=(G\times\mathbf P^1)/\Gamma\), and the two projections of R217. We write \(T_n=(p_1)_*(p_2)^*\) on divisors and \(\mathcal N_n=\operatorname{Nm}_{p_1}p_2^*\) on functions. Both projections are symmetric under the reduced conjugate \(x\mapsto x^\#\) of an integral ideal generator of norm \(n\). In particular \(T_n\) is self-adjoint for the multiplicative evaluation of a function on a zero-cycle: \((\mathcal N_n h)(D)=h(T_nD)\) whenever these evaluations are defined. Finite pushforward of points here includes their field degrees. All indices are positive and prime to \(S\) except where a further coprimality condition is stated.

Take the same integral old vector \(v\) of R199 (4), which belongs to \(E':y^2=x^3+3x\), and \(a_n=a_n(E')\). On *each* old component \(g\) one has
\[
       \sum_{x\mathcal O:\,Nx=n}v(x^{-1}g)=a_n v(g).                    \tag{1}
\]
Indeed, the operator on the left is the usual spherical Hecke operator on the quaternionic vector evaluated at the adele \((g,1^S)\). Moving each local ideal by its global generator \(x^{-1}\) leaves its prescribed old argument and units at good places. This uses the entire spherical index-\(n\) packet of ideals, with its imprimitive terms just as in R217 (4).

Set
\[
 q_B(Z_1,Z_2)=Z_1^2+3Z_2^2,\qquad
 B=\sum_{g\in\Gamma\backslash G} v(g)\big([g,\sqrt{-3}]+[g,-\sqrt{-3}]\big).
\]
Here \(B=\mathcal V\) is R217's fixed cycle. Its two geometric points per component are defined over \(L=K(\sqrt{-3})\). Put \(D_\lambda=\operatorname{div}f_\lambda\), where \(f_\lambda\) is R217 (2). Its prescribed old formula is
\[
 D_\lambda=\sum_{b\in H}\operatorname{Im}(\lambda\theta)(b)
                        \big([b,0]-[b,\infty]\big),\qquad
 \lambda=\chi_{137}\circ N,\ \chi_{73}\circ N .
\]
In particular it has degree zero on each component. Let \(\mathfrak m\) be the fixed reduced union of the supports of these two divisors. It consists entirely of \(K\)-rational points. In the component charts at nonzero old torus labels these are just \(0,\infty\), up to the fixed chart change in R217 §1.

There is one function \(H_n\in K(Z)^\times\) for both rows. It satisfies
\[
 \operatorname{div}H_n=T_n B-a_n B,\quad
 H_n(D_\lambda)=f_\lambda(T_nB-a_nB)=U_\lambda(n) .                    \tag{2}
\]
Thus the original ordinary and supersingular principal units can both be read on a fixed pair of divisors of componentwise degree zero. No change of the vector at \(2,3,73,137\) or of the source at a study prime is involved.

**1. The normalized quadratic form.** With \(A(x)\) as in R217, direct substitution gives
\(q_B(A(\omega)Z)=q_B(Z)\) and \(q_B(A(i)Z)=-q_B(Z)\). Both signs are unchanged on multiplying the lift by \(-1\), and \(\omega,i\) generate the unit group. Thus \(q_B(A(\gamma)Z)=\epsilon_B(\gamma)q_B(Z)\) for a character \(\epsilon_B:\Gamma\to\{\pm1\}\). The action on \(G\) is free. Fix \(c(g)\in\{\pm1\}\) by choosing its value once on each component representative, then putting \(c(\gamma g)=\epsilon_B(\gamma)c(g)\). The homogeneous quadratic \(s(g,Z)=c(g)q_B(Z)\) satisfies \(s(\gamma g,A(\gamma)Z)=s(g,Z)\) including its scalar. For each norm \(n\) put
\[
 H_n([g,Z])=
 \frac{\displaystyle\prod_{x\mathcal O:\,Nx=n}
                  \left({c(x^{-1}g)\,q_B(A(x^\#)Z)\over n}\right)^{v(x^{-1}g)}}
      {\displaystyle\big(c(g)q_B(Z)\big)^{a_n v(g)}}.                 \tag{3}
\]
The source variable is homogeneous and \(x^{-1}g\) is the projective old argument. For the change \(x\mapsto x\gamma\), \(A((x\gamma)^\#)=A(\gamma^{-1})A(x^\#)\); hence each factor, including its coefficient and exponent, is unchanged. Under changing the source by \(\gamma\) reindex by \(x\mapsto\gamma x\). Equation (1) makes the numerator and denominator have the same homogeneous degree on this very component. Thus (3) is a rational function on \(Z\), with fixed signs, \(H_1=1\), and no choice of a square root of \(n\). The factor \(1/n\) gives the normalized action on quadratics: a central generator \(d\) contributes \(q_B(dZ)/d^2=q_B(Z)\). For \(xy=du\) the same normalization gives \(q_B(A((xy)^\#)Z)/(Nx\,Ny)=q_B(A(u^\#)Z)/Nu\). This identity works for negative integer exponents \(v\) as well.

Taking divisors gives the first identity of (2); it also follows directly by listing the two zeros of each transformed quadratic and the two of the denominator. These zeros belong to \(\mathbf P^1(L)\setminus\mathbf P^1(K)\) in each chart, since their transforms are fractional linear over \(K\). Thus their supports, after possible internal cancellations, are disjoint from both \(D_\lambda\). For \(e_2=(0,1),e_1=(1,0)\) the actual two evaluations are
\[
 q_B(A(x^\#)e_2)=9Y^2+3X^2=3Q(x),\qquad
 q_B(A(x^\#)e_1)=\bar X^2+3\bar Y^2=\overline{Q(x)} .
\]
The signs \(c\) and the \(n\)'s cancel in each quotient; the \(3\)'s cancel by (1) at every \(b\), since \(q_B(e_2)/q_B(e_1)=3\). Using the prescribed \(\operatorname{Im}(\lambda\theta)(b)\) now gives the original \(U_\lambda(n)\), with every ideal once. Independently, Weil reciprocity on each projective line gives \(H_n(\operatorname{div}f_\lambda)=f_\lambda(\operatorname{div}H_n)\). The right side is \(f_\lambda(T_nB)f_\lambda(B)^{-a_n}\); R217 or the norm-one shell at 1 gives \(f_\lambda(B)=U_\lambda(1)=1\). Either calculation proves (2). Changing the initial chart signs \(c\) only multiplies \(H_n\) by a componentwise constant and has no effect on these evaluations. One fixed choice is used in all the following function identities.

**2. The cocycle and its finite modulus.** The exact identity of rational functions is
\[
       (\mathcal N_m H_n) H_m^{a_n}
                     =\prod_{d\mid(m,n)} H_{mn/d^2}^{d}.               \tag{4}
\]
To verify it, let \(s_v(g,Z)=s(g,Z)^{v(g)}\). Its normalized homogeneous norm uses \(A(x^\#)\) and the divisor \(Nx\) once for each quadratic. The spherical lattice multiplication proof in R217 (4) applies to these norms: the extra factors through a central integer are exactly those dealt with after (3). The normalized norm of a homogeneous power has its prescribed degrees on each component by (1), and the norm of a ratio of equal homogeneous degrees is the usual rational-function norm. Thus (3) is the ratio of the normalized norm of \(s_v\) to \(s_v^{a_n}\). Composing the two homogeneous norms and cancelling gives (4) with \(a_ma_n=\sum_{d\mid(m,n)} d a_{mn/d^2}\). In particular \((\mathcal N_m H_n)/H_n^{a_m}=(\mathcal N_n H_m)/H_m^{a_n}\), and all the exponents are the rational integer eigenvalues of the same \(E'\). Evaluation in (4) yields
\[
 H_n(T_mD_\lambda)
   =\frac{\prod_{d\mid(m,n)}U_\lambda(mn/d^2)^d}{U_\lambda(m)^{a_n}}. \tag{5}
\]
This is a relation at the actual translated test divisor.

The divisor \(T_n B-a_n B\) is componentwise degree zero and is disjoint from \(\mathfrak m\). Its class lies in the fixed split generalized Jacobian \(J_{\mathfrak m}(K)\) of these projective lines with reduced marked points. For completeness this generalized Jacobian is a product over components with \(r\ge2\) marked points of \(\mathbf G_m^{\,r}/\mathbf G_m\); a component with fewer marks contributes a trivial factor. On \(\mathbf P^1\) every degree-zero divisor prime to the marks has a rational function giving it, unique up to a scalar; its nonzero values at the marks modulo that scalar give the displayed coordinates. A divisor of a function equal to one at every mark has trivial coordinates. The multiplicities of \(D_\lambda\) sum to zero on each component, so multiplying the coordinates with these exponents defines a character of \(J_\mathfrak m\). Its value at the indicated class is exactly (2) for our two rows. This fixed target for *specialized cycles* is compatible with the genuinely growing horizontal residues of R217. A split torus over \(K\) has rational points with arbitrarily many distinct denominator primes.

The transported modulus entering (5) can be written without an abstract action: \(T_mD_\lambda\) is the sum with the same \(\operatorname{Im}e(b)\) of the two points \([x^{-1}b,A(x^{-1})0]\), \([x^{-1}b,A(x^{-1})\infty]\), with signs \(+,-\) and all right ideals of norm \(m\). This uses the symmetry of the two finite projections. It is a degree-zero divisor on each component; its support lies in the transported boundary and all its points are \(K\)-rational. Therefore it is disjoint from \(\operatorname{div}H_n\), so (5) is valid even when a particular local value is a nonunit. At a primitive inert norm this support contains the new horizontal points of R217 (7). One cannot replace (5) by the same character on the fixed \(J_\mathfrak m\) acted on by a supposed Hecke endomorphism preserving \(\mathfrak m\).

For example, take the good auxiliary prime \(\ell\equiv5\bmod12\) and \((n,\ell S)=1\). The full open- and closed-row calculation R212 (2),(3) at \(r=1\) gives \(U_\lambda(\ell n)\equiv U_\lambda(\ell)^{a_n}\pmod{\mathfrak l}\), at a fixed Gaussian prime over \(\ell\); \(b_{\lambda,\ell}=0\). The participating global products are units there by R212. As \(U_\lambda(\ell)\) reduces to the original auxiliary square, (5) gives the transferred boundary contribution
\[
 J_\ell\big(H_\ell(T_nD_\lambda)\big)=
       2a_n J_\ell(B_{\lambda,\mathfrak l})-a_\ell J_\ell(U_\lambda(n)).
                                                                         \tag{6}
\]
Here \(J_\ell\) is any fixed odd-order additive quotient log of \(\mathbf F_\ell^\times\). This includes the full horizontal correction identified in the R215 comparison. For a vanishing original finite log only the second term remains; a fixed probe log of \(U_\lambda(n)\) cannot then be assigned to the untranslated divisor \(D_\lambda\). This is an exact consequence of the coprime Hecke relation and the two original closed legs.

**3. An exact principal-unit formula and its boundary at a study prime.** Fix a good study completion with the usual Iwasawa logarithm, \(\log_p(p)=0\). All Gaussian arguments to (2) are nonzero and may be logged, including when individual values at an old mark are nonunits. Equation (2) yields
\[
 \log_{\mathfrak p} U_\lambda(n)=
 \sum_{b\in H}\operatorname{Im}e(b)
       \big(\log_{\mathfrak p} H_n([b,0])-\log_{\mathfrak p} H_n([b,\infty])\big).
\]
Equivalently the two entries are the endpoints of the exact logarithmic primitive of \(dH_n/H_n\) on that component. This prescription fixes the answer independently of a primitive constant, without assigning a local logarithm to a zero or pole. Applying the same formula to the linear combination of divisors/functions with the coefficients of \(\mathscr P_p\) in R213 gives its complete logged principal-unit test when combined with the known tame residue. There is also an elementary all-place expression. Choose one Gaussian generator \(\varpi_\ell\) of one selected prime \(\mathfrak l\) over each \(\ell\equiv1\bmod12\). Put \(I_{\lambda,\ell}(n)=v_{\mathfrak l}U_\lambda(n)\), with the actual intersection sum R217 (6). Unique factorization and the support result of R212, with \(U\bar U=1\), give
\[
 \log_{\mathfrak p} U_\lambda(n)=
 \sum_{\ell\equiv1\ (12)} I_{\lambda,\ell}(n)
                 \log_{\mathfrak p}(\varpi_\ell/\bar\varpi_\ell).        \tag{7}
\]
This is finite at each \(n\). The remaining global Gaussian unit is killed by \(\log_{\mathfrak p}\). When \(\ell=p\) is split and \(\varpi_\ell\) generates the study prime, its logarithm in (7) is \(-2\log_{\mathfrak p}\bar\varpi_\ell\) because \(\varpi_\ell\bar\varpi_\ell=p\). For the combined evaluation in R213 (8) the full coefficient of this possible own-prime term is zero unconditionally, by R217 §5. The other coefficients are the same Frobenius combinations of the actual intersection numbers. A principal-unit congruence bounds their full logarithmic sum; it does not bound an individual off-diagonal intersection. At an inert place the logarithm in (7) retains its Gaussian component. Taking its field trace would kill the norm-one logarithm.

There is a more precise horizontal boundary calculation at \(p\equiv11\bmod12,\ p\nmid nS\). For \(r\ge1\) let \(\mathcal N_{p^r}^{\rm prim}\) take the product over the actual primitive ideals. At \(r\ge2\) it is \(\mathcal N_{p^r}/\mathcal N_{p^{r-2}}\) in multiplicative notation; at \(r=1\) it is the full \(\mathcal N_p\). For a primitive \(Nx=p^r\), \(X,Y\) are units at \(p\), since \(NX+3NY\equiv0\bmod p\) and membership in \(p\mathcal O_p\) would contradict primitivity. From the two ordered Gaussian marks,
\[
 z_0=A(x^\#)0=3Y/X,\quad z_\infty=A(x^\#)\infty=-\bar X/\bar Y,
 \qquad z_0-z_\infty={p^r\over X\bar Y}.                              \tag{8}
\]
They reduce to the same point \(z_x\) on \(z\bar z=-3\) in \(\mathbf F_{p^2}\). The zeros and poles of \(H_n\) reduce outside this circle. Indeed \(\beta=\pm\sqrt{-3}\) has local Gaussian norm \(+3\) at such a prime. The group \(A(\mathcal O_p^\times)\) preserves the residual isotropic points for the Hermitian form \(\mathfrak h(Z)=Z_1\bar Z_1+3Z_2\bar Z_2\), because \(\mathfrak h(A(y)Z)=Ny\,\mathfrak h(Z)\). All \(y\) of norm \(n\) in (3) are units at \(p\). The expression (3) is therefore integral and invertible in the local analytic rings at these residual \(z_x\)'s. Taylor expansion of the finite rational function at the two arguments of (8) gives the first digit retained by the translated test:
\[
 {1\over p^r}\log_{\mathfrak p}\big((\mathcal N_{p^r}^{\rm prim}H_n)(D_\lambda)\big)
   \equiv\sum_{b\in H}\operatorname{Im}e(b)
     \sum_{\substack{x\mathcal O:\,Nx=p^r\\x\ {\rm primitive}}}
       {(\partial_z H_n/H_n)([x^{-1}b,z_x])\over X\bar Y}\pmod p .      \tag{9}
\]
The summand comes from the exact ordered quotient with \(z_0\) in the numerator. The derivative uses the displayed component coordinate before any representative change. The pullback ratio on the left makes the total independent of generator choices, and the same is true term-by-term in its Taylor transformation. The first-order expansion is valid for \(r=1\) as well: the square of the displacement and higher logarithm terms have valuation at least \(r+1\). In particular the evaluated product is \(1\bmod p^r\), unconditionally. From (5), at \(r\ge2\) this is the entire quotient \(C_r(n)/C_r(1)^{a_n}\) in R212; for \(r=1\) take the same initial convention. The leading signed derivative lies on the complementary \(a_n\)-line, not on this error term. This accounts for the modulus transport in the full away-Hecke response.

**4. Recovering the original signed derivative from a convergent radial Green series of degree-zero divisors.** Continue at \(p\equiv11\bmod12\). Using the correspondence *at the study prime itself* preserves the original first derivative. Define \(u_k=U_\lambda(p^{2k})\), \(u_0=1\), and let
\[
 b_0=\log_{\mathfrak p}H_{p^2}(D_\lambda),\qquad
 b_k=\log_{\mathfrak p}\big((\mathcal N_{p^{2k}}^{\rm prim}H_{p^2})(D_\lambda)\big)\quad(k\ge1),
 \qquad \mathcal G_{\lambda,p}(T)=\sum_{k\ge0} b_k T^k .
\]
Each coefficient is a full cross-ratio pairing: the test \(D_\lambda\) and the divisor of \(H_{p^2}\) both have degree zero on each component, so a function factor can be decomposed over \(L\) into its finite zeros and poles in pairs. No individual old summand is chosen in defining \(b_k\). The power series converges for \(|T|_p<p^2\) and satisfies
\[
 \mathcal G_{\lambda,p}(-1/p)=0,\qquad
 \mathcal G_{\lambda,p}'(-1/p)
    =-{4\epsilon_{\rm loc}\,p\log_{\mathfrak p}g_p\over i}
                         (\Theta^-_{\lambda\theta})'(0),\qquad
       g_p=(1+ip)/(1-ip),\quad\epsilon_{\rm loc}=-1.                   \tag{10}
\]
Thus nonvanishing of this *specified* derivative of the series detects the same original usual primary via R210. The factor multiplying it is nonzero even when the first digit of the original signed derivative vanishes.

To see convergence directly from the curve, consider a zero or pole \(w=A(y)\beta_\pm\) of a quadratic in (3) with \(Ny=p^2\), or \(w=\beta_\pm\) from the denominator. In the first case the vector \(A(y)(\beta_\pm,1)\) has integral coordinates and Hermitian norm \(6p^2\). After primitive scaling its norm has valuation either \(0\) or \(2\), since multiplying both coordinates by a uniformizer changes the norm valuation by two. In the second case its norm is \(6\). If \(w\) is affine integral, taking its affine coordinates with denominator one still leaves this valuation at most two. On the other hand
\[
      z_0\bar z_0+3=3p^{2k}/NX,\qquad
      z_\infty\bar z_\infty+3=p^{2k}/NY
\]
for (8) at \(r=2k\). For \(2k>2\) the distance from either \(z_0,z_\infty\) to \(w\) in integral affine coordinates has valuation at most two: otherwise their Hermitian norms would agree modulo \(p^3\). For \(w\) of negative affine valuation there is no loss at all. Thus \((z_0-w)/(z_\infty-w)\in1+p^{2k-2}\) for each \(w\), by (8). The projective poles are not \(\infty\) in characteristic zero, since they lie outside \(\mathbf P^1(K)\). Ratios of complete \(H_{p^2}\) evaluations have the same bound, as do their integer powers and products. In particular \(v_p(b_k)\ge2k-2\) for \(k\ge2\). This proves convergence at both \(T=1\) and \(T=-1/p\), including coefficientwise differentiation there.

Let \(s_k=\log_{\mathfrak p}(u_k/u_{k-1})\) for \(k\ge1\), \(s_0=0\). The non-coprime Hecke identity (4) gives for \(k\ge1\)
\[
  (\mathcal N_{p^{2k}}H_{p^2})(D_\lambda)
                = u_{k+1}\,u_k^{\,2p}\,u_{k-1}^{\,p^2}.               \tag{11}
\]
Here the three indices come from \(d=1,p,p^2\), and the middle exponent is \(p-a_{p^2}=2p\), since \(a_p(E')=0,\ a_{p^2}=-p\). At \(k=0\) the value is \(u_1\). Dividing adjacent (11)'s proves \(b_k=s_{k+1}+2p\,s_k+p^2s_{k-1}\) for \(k\ge1\), including \(k=1\) with \(s_0=0\), and \(b_0=s_1\). Consequently
\[
         \mathcal G_{\lambda,p}(T)
                   =(1+pT)^2\sum_{k\ge0} s_{k+1}T^k                  \tag{12}
\]
as a formal identity.

For the analytic continuation across the potential pole in (12), R212 (7) and R210 (4) give, at each \(j\ge1\),
\[
 \epsilon_{\rm loc}\,s_j\equiv4\log_{\mathfrak p}(g_p)\,S_{\lambda,2j}
                                      \pmod{p^{2j}},\qquad
 iS_{\lambda,2j}\equiv(-1)^j p^{j-1}(\Theta^-_{\lambda\theta})'(0)
                                      \pmod{p^{2j-1}}.
\]
The first congruence concerns the complete quotient \(u_j/u_{j-1}\); the tame part is one on this inert even shell. Since \(v_p(\log g_p)=1\),
\[
        s_j=C_p(-p)^j(\Theta^-_{\lambda\theta})'(0)+O(p^{2j}),
        \qquad C_p={4\epsilon_{\rm loc}\log_{\mathfrak p}g_p\over ip}.
\]
Therefore \(\sum_{k\ge0}s_{k+1}T^k=-p C_p(\Theta^-_{\lambda\theta})'(0)/(1+pT)+E(T)\), where \(E\) converges for \(|T|_p<p^2\). Substitution in (12) and differentiation give (10), without using a nonzero signed derivative as a hypothesis. In particular, if the usual primary is infinite then this actual radial series has a double zero at \(-1/p\). Uniformity here means the same test, prime-power construction, stated precision and multiplier at all sufficiently large primes \(11\bmod12\); the coefficients \(H_{p^2}\), the evaluation place and the spectral argument vary with \(p\).

There is an elementary interpretation of the undeformed value. The projective norm-one group \(\mathcal O[1/p]^1/\{\pm1\}\) is the disjoint union, modulo its projective integral units on the right, of the above even primitive spheres: remove the smallest necessary power of \(p\) from an integral representative. Conversely \(x\mapsto p^{-k}x\) takes a primitive norm \(p^{2k}\) generator to a norm-one element. The latter group acts on \(G\) since \(p\notin S\). For each \(b\) and generator \(x\), the quotient \(H_{p^2}([x^{-1}b,A(x^\#)0])/H_{p^2}([x^{-1}b,A(x^\#)\infty])\) depends only on the projective map and is \(1\bmod p^{2k-2}\) at depth \(2k>2\). Thus its product over these group cosets and the full \(D_\lambda\) converges without an ordering ambiguity, and the logarithm of the complete product is \(\mathcal G_{\lambda,p}(1)\). Equations (11) and the signed estimates also show
\[
      \mathcal G_{\lambda,p}(1)=(p+1)^2
                    \lim_{k\to\infty}\log_{\mathfrak p}u_k .
\]
Indeed \(s_j\to0\), so this limit exists, and one can telescope the primitive products. Even on this same genuine norm-one orbit the required quantity is the slope at \(-1/p\) in (10); a nonzero value of the product at \(T=1\) would not by itself supply that slope.

The order-one obstruction has therefore been written as a derivative of convergent complete cross-ratio sums with the unaltered \(+3x\) old vector, including the same-prime imprimitive terms. We do not at present have a lower bound on the multiplicity-one frequency at \(-1/p\) as \(p\) varies. The off-diagonal reciprocity (5)–(6), the fixed generalized Jacobian, and the convergence/continuation in (10)–(12) do not by themselves establish infinitely many finite usual primary groups.


## Root review and the precise remaining input

The root read the complete actual 21,183-byte source blob
db439be4e50ea142ee61b89892500e362c0c426a. The componentwise homogeneity in
(2) uses the full old-vector eigenidentity, not merely its toric average.
The signs \(c(g)\), the norm denominator, the imprimitive central ideals,
and the constant 3 at the two original endpoints are all retained before
their respective cancellations. This is why the single reciprocal
function reads exactly \(U_\lambda(n)\), once per right ideal, rather than
a chosen root of a generator product.

The fixed generalized Jacobian in §3 is a source for the individual
degree-zero cycles. Its \(K\)-points are not asserted to be finitely
generated. Nor is an arbitrary Hecke correspondence asserted to preserve
its marked modulus: the transported divisor in (5)–(6) is part of the
statement. This is compatible with R217's unbounded moving function
boundary. The directly checked primary hypotheses of
Jordan–Ribet–Scholl, Bertolini–Darmon, and Burungale–Skinner–Wan are recorded
in [the source note](../notes/the-marked-modulus-and-the-primary-period-realization-hypotheses-20261209.md).

For the radial construction the convergence bound \(v_p(b_k)\ge 2k-2\)
is a bound on every actual cross-ratio term after its two endpoints are
paired; it does not come from cancellation of an increasing number of
uncontrolled summands. The roots of the original \(H_{p^2}\) have
Hermitian norm valuation 0 or 2, while those endpoints have valuation
\(2k\). Thus the derivative evaluation at \(-1/p\) lies strictly inside
the stated convergence disk. The complete Hecke multiplication produces
the double factor \((1+pT)^2\); the simple pole of the original signed
first-moment series leaves precisely the simple zero measured in (10).
No assertion of nonzero slope is inserted into that calculation.

Consequently, a nonzero \(\mathcal G'_{\lambda,p}(-1/p)\), including one of
positive \(p\)-adic valuation, supplies the same original signed
derivative and the whole usual primary conclusion of R210. This does not
yet prove that such a nonzero slope occurs at infinitely many distinct
study primes. Nonzero values at \(T=1\), infinitely many global Kummer
classes from R216, and off-diagonal reciprocity are different assertions
and are not substituted for this missing slope.

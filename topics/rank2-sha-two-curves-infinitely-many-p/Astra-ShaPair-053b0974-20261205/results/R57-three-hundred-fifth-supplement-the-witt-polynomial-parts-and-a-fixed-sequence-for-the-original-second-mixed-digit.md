# The Witt polynomial parts and a fixed sequence for the original second mixed digit

Retain the notation and the hypotheses of the two-point-residue calculation. Write \(p=4m+3,\ X=x^2,\ L=L_T=y/x\). All equations below are in the chosen perfect residue field. The variable \(X\) is the coordinate on \(E/\mu_4\); \(X\) has order \(4\) at \(T\) and order \(-4\) at \(O\). In particular \(dX=4xy\omega\).

## The normalized primitive without an undetermined \(p\)-th power

There is a single \(H\) of quartic type \(i^{-1}\) having only a pole at \(T\), with the prescribed differential and exact translation of the preceding construction. A difference of two such functions is \(T\)-invariant. With poles allowed only at \(T\) this forces it to be constant, and its quartic type forces zero. Its full polynomial can be extracted directly. One has
\[
 r(T+P)=yR_m(X),\quad R_m(X)=\sum_{n=0}^m c_n X^n,\quad
 c_0=-1/D,\qquad c_n=\frac{4n-1}{D(4n+1)}c_{n-1}.
\]
Indeed the displayed function has only a pole at \(O\) of order \(p\), of the required quartic type. More directly \(r(T+P)\) belongs to this polynomial space by its pole and type, and \(dr=\omega\) yields \(4X(X-D)R'_m+(3X-D)R_m=1\). The terminal relation is \(4m+3=p\), and each denominator used in the recurrence is a unit. The half-period formulas give
\[
 x(T+P)=-D/x,\qquad y(T+P)=D y/X,\qquad
 r(P)=D yR_m(D^2/X)/X .
\]
Likewise \(H(T+P)=xy S(X)\) for a polynomial \(S\). Its translation law now says
\[
 \mathcal V(X):=-1-u W_p(r,-L^p/u)/L
        = X S(X)+(D^2/X)S(D^2/X).
\]
The right side has disjoint strictly positive and strictly negative Laurent supports. On the left their Laurent-polynomial nature can also be seen directly: both arguments of the homogeneous integral Witt polynomial are \(y\) times Laurent polynomials in \(x\), division by \(L\) leaves only poles over \(0,\infty\), and the quotient is invariant under \([i]\). It follows that the common coefficient used below is exactly the Laurent polynomial
\[
              P(X)=\Psi/L=-1-[\mathcal V(X)]_{<0}.                  \tag{1}
\]
The input \(W_p(a,b)=((a+b)^p-a^p-b^p)/p\) is formed integrally before reduction; an ordinary characteristic-\(p\) numerator gives no substitute.

## The three actual polynomial parts

Recall \(Q'=[p^{-1}\bmod f]Q\) and \(s_Q=(y-y_Q)/(x-x_Q)\). Form on the fixed covering the three sums
\[
 (J_0,J_1,J_2)=\sum_Qa_Q\phi_Q(\phi_{-Q'}'')^p (1,s_Q,x_Q).
\]
The deck characters in each summand multiply to one. The possible simple poles of \(s_Q\) over \(-Q\) are canceled by \(\phi_Q\). Thus these are functions on \(E\) having only a possible pole at \(O\). Since \(a_{iQ}=i a_Q\), \(\phi_{iQ}(iY)=i^{-1}\phi_Q(Y)\), and \(s_{iQ}(iY)=i^{-1}s_Q(Y)\), their quartic types in this order are \(-i,-1,i\). The affine coordinate ring of \(E-\{O\}\) therefore gives
\[
                J_0=xy A(X),\qquad J_1=x B(X),\qquad J_2=y C(X)
\]
with actual polynomials \(A,B,C\).

For a Laurent series with exponents bounded above at \(X=\infty\), let \([\ ]_{\ge0}\) keep its nonnegative powers. Define the three fixed algebraic germs in \(X^{-1}\) at the selected lift of \(O\) by
\[
 A_*=\sum_Q a_Q\phi_Q,\qquad
 B_*=y\sum_Qa_Q s_Q\phi_Q,\qquad
 C_*=x\sum_Qa_Q x_Q\phi_Q .
\]
They are invariant under \([i]\); Laurent expansions therefore have integral exponents in \(X\). Prime-to-\(p\) good reduction of the old meromorphic functions suffices. Put
\(\mathcal U_p(X)=X^m(X-D)^{2m+1}=y^{p-1}/x\) and \(k_Q=(e_Q^3-3x_Q e_Q-2y_Q)/3=\phi_Q''(Y)|_{\mathrm{constant\ at}\ O}\). Then
\[
 \begin{split}
 A&=-2[\mathcal U_p A_*]_{\ge0},\\
 B&=-2[\mathcal U_p B_*]_{\ge0}-\sum_Qa_Q k_{-Q'}^p,\\
 C&=-2[\mathcal U_p C_*]_{\ge0}.                                  \tag{2}
 \end{split}
\]
In fact \(\phi_{-Q'}''+2y\) is regular at \(O\), of constant \(k_{-Q'}\), since \(y=-r^{-3}+O(r)\). Raising to \(p\) gives \((\phi_{-Q'}'')^p=-2y^p+k_{-Q'}^p+O(r^p)\). The only terms that survive from this constant after division by \(xy,x,y\) and polynomial-part extraction occur for \(J_1\), since \(s_Q\phi_Q=-r^{-2}+O(r^{-1})\) and \(x=r^{-2}+O(r^2)\). This explains its sign and gives (2) without truncating a pole of the exact residue.

The coefficient (1) and these three polynomials give the full projected answer
\[
 4K_{2p,3}=-[X^{-1}]
 \frac{r^{p-1}}{x}\left(
       ((X-D)P^2+X)A+2PB+2C\right).                              \tag{3}
\]
In (3), \(r^{p-1}/x=D^{p-1}X^{-3m-2}(X-D)^{2m+1}R_m(D^2/X)^{p-1}\) is a Laurent polynomial. To verify the normalizer, raise the complete two-point residue to the \(p\)-th power, using \(\operatorname{Res}(C(\eta))^p=\operatorname{Res}(\eta)\), and move the \(p\)-power dual factor inside Cartier. This gives \(4K_{2p,3}=-\operatorname{Res}_T(r^{p-1}((\Psi^2+x)J_0+2\Psi J_1+2J_2)\omega)\). Substitution of the forms above gives the Laurent differential on \(\mathbf P^1\) equal to the expression in (3) times \(dX/4\). Pullback at \(T\) multiplies its residue by four. No principal-logarithm coordinate appears in this last coefficient.

## The fixed cubic term has zero contribution

A monomial \(X^j\) in \(A\) gives an elliptic differential having no poles outside \(O,T\), and order at least \(p-8-4j\) at \(O\). For a monomial in \(B\) or \(C\) the analogous lower bound is \(p-4-4j\). Here \(r\) has a simple zero and \(\Psi\) a simple pole at \(O\). The residue theorem now proves that all terms in \(A\) with \(j\le m-2\) and all terms in \(B,C\) with \(j\le m-1\) contribute exactly zero in (3). In particular the entire fixed cubic term \(-\sum a_Q k_{-Q'}^p\) is annihilated. Its single elliptic residue factor is proportional to \(\operatorname{Res}_T(x r^{p-1}\Psi\omega)\), which has order \(p-4\ge0\) at its only other possible pole \(O\).


There are explicit upper endpoints as well. The rank-two central identity gives \(A_*(0)=\sum a_Qe_Q=0\) at the lift of \(O\), and its possible pole vanishes by \(\sum a_Q=0\). Thus \(A_*=O(X^{-1})\). In \(B_*=y(A_*'-\sum a_Qe_Q\phi_Q)\) the sum in the parentheses has type \(-i\), potential simple pole of residue \(-\sum a_Qe_Q=0\), and order at least three. Similarly \(\sum a_Qx_Q\phi_Q\) has quartic type \(-1\), so it is regular of order at least two and \(C_*=O(1)\). It follows from (2) that \(\deg A\le3m,\ \deg B,\deg C\le3m+1\). Exactly the bands left by the residue bounds are \(m-1\le j\le3m\) for \(A\), \(m\le j\le3m+1\) for \(B,C\), allowing zero coefficients. Thus the three fixed old germs are needed to indices at most \(2m+2,2m+1,2m+1\) respectively in \(s=X^{-1}\). The leading-power test above is sharp for the Laurent functional itself: at \(O\), \(r^{p-1}/x=s^{m+1}(1+O(s))\), \(P=-1+O(s)\); a monomial at the lower endpoint contributes \(2,-2,2\), respectively, before the common minus sign in (3).

## The covariant differential operator

Write \(\delta=d/\omega\), so that \(\delta r=1\) and \(\delta^p=0\) on the function field: \(r\) is a separating \(p\)-basis over the subfield of \(p\)-th powers. From \(C(x_T\omega)=-u\omega\) and translation by \(T\) one gets \(C(x\omega)=-u\omega\). Since \(\delta^{p-1}v=-(C(v\omega)/\omega)^p\), it follows that \(\delta^{p-1}x=u\). Moreover \(\delta^{p-2}x=u r(T+P)\). To see this, both sides have only a pole at \(O\) of order at most \(p\), their derivatives are the same, and their leading terms are equal: the derivative of order \(p-2\) of \(r^{-2}\) is \(r^{-p}\), while \(u r(T+P)=u r-L_T^p\) has the same leading term. The difference is a \(p\)-th power with a possible pole of order strictly less than \(p\), hence constant. Its quartic character is nontrivial. Consequently \(\delta^{p-1}\Psi=-\delta^{p-2}x+u r=L_T^p\), since \(\delta\Psi=-x-ur^{p-1}\). The characteristic-\(p\) differential operator identity \((\delta+v)^p=\delta^p+\delta^{p-1}v+v^p\) now yields
\[
 (\delta+\Psi-e_Q)^p=(H-e_Q)^p\,\mathrm{Id},\qquad
 f_Q=\big((\delta+\Psi-e_Q)^2+x_Q+ur^{p-1}\big)\phi_Q.
\]
For the second identity use \((\delta-e_Q)^2\phi_Q=(2x+x_Q)\phi_Q\) and \((\delta-e_Q)\phi_Q=s_Q\phi_Q\). This is a statement about the full original covariant jet, including the contribution from differentiating \(\Psi\).

The fixed cubic contribution isolated above can itself be nonzero before applying the Laurent functional. For example on the inert positive-density ray with old Frobenius complex conjugation and \(p=-1\bmod f\) one has \(Q'=-Q\). The real-period normalization gives \(k_Q^p=k_{\bar Q}\) and \(a_{\bar Q}=\bar a_Q\). Thus this term is the negative of the genuine sum \(\sum\bar a_Q k_Q\) certified for both curves in 26f4ad91, R1. Its cancellation in (3) holds for every sufficiently large inert prime without selecting this ray. The surviving indices of the three polynomial parts grow with \(p\); their combined Laurent coefficient in (3) is still needed for the original nonvanishing problem.


## A single fixed sequence for the full changing study-prime coefficient

Use the characteristic-zero parameter \(w=x^{-1/2}\), with \(w=z+O(z^5)\), \(s=w^4=X^{-1}\), and \(\Delta=1-Ds\). All old labels, roots and algebraic germs below are fixed at the characteristic-zero lift of \(O\) used in R303. Write
\[
 F(s)=z/w=\sum_{k\ge0}\frac{\binom{2k}{k}D^k}{4^k(4k+1)}s^k,\qquad
 Z(s)=w\zeta(z)=-\sum_{k\ge0}\frac{\binom{2k}{k}D^k}{4^k(4k-1)}s^k .
\]
Indeed \(x=w^{-2},y=-w^{-3}\sqrt{\Delta},dz=dw/\sqrt{\Delta}\) and \(\zeta'=-x\). With the preceding fixed old germs define three sequences by coefficient extraction in
\[
 \begin{aligned}
 J&=(A_*Z-sB_*/\sqrt{\Delta})/(\sqrt{\Delta}F)=\sum j_i s^i,\\
 H_*&=\{A_*(Z^2+1)-2sZB_*/\sqrt{\Delta}+2sC_*\}/(\sqrt{\Delta}F)
       =\sum h_i s^i,\qquad J\log F=\sum l_i s^i .
 \end{aligned}
\]
The logarithm has constant term zero. Put \(Z_i=[s^i]Z\) and define for every \(n\ge1\)
\[
                 S_n=h_{2n}-2Z_n\big(j_n+(4n-1)l_n\big).
\]
For every sufficiently large inert \(p=4n-1\), at the actual study embedding one has
\[
            S_n\in\mathcal O,\qquad 2K_{2p,3}=S_n \pmod p.             \tag{4}
\]
The data in this sequence are independent of \(p\). The ground coefficient detects exactly the complete residue from R303 at this precision. The four simple-pole rows for the forward low Kronecker columns and their Cartier expressions have already been identified in GPT62-ShaPair-c8fa5d21, R2, mathematical commit 53c559a5419df0f91b9e48a2892d701db231f56c. Here the three old germs come from the reversed second jet on the finite cover and include the second derivative of its dual section in (2).

For the normalizer of (4), the full reverse jet in R303 gives \(2K_{2,2p+1}\) as the degree \(2p\) coefficient in \(\sum a_Q\phi_Q(\zeta_c^2+x+2\zeta_c s_Q+2x_Q)\), where \(\zeta_c=\zeta-u_\sigma z^p/p\). Let \(\mathcal Z=w\zeta_c=Z-(u_\sigma/p)s^n F^p\). For a fixed germ \(U\) and any nonnegative \(k\), formal change of variables reads
\([z^k]U(z)=[w^k]U(z(w))/(\sqrt\Delta F^{k+1})\).
The factors \(w^{-2}\) and \(w^{-1}\) in the second and first jets change the target \(w\)-indices respectively to \(2p+2\) and \(p+1\). In particular
\[
 2K_{2,2p+1}=[s^{2n}]
 \frac{A_*(\mathcal Z^2+1)-2s\mathcal Z B_*/\sqrt{\Delta}+2sC_*}
      {\sqrt{\Delta}F^{2p+1}},\qquad
 K_{1,p+1}=[s^n] F^{-p}J .
\]
In the latter expression the correction at \(s^n\) vanishes by \(A_*(0)=0\). The R303 phase exchange gives \(K_{2p,3}\equiv K_{2,2p+1}\) and \(K_{1,p+1}\equiv0\).

Through degree \(2n<p\), \(F,F^{-1}\) are integral: the first \(k\ge0\) satisfying \(p\mid4k+1\) is \(3m+2>2n\) for sufficiently large \(p=4m+3\). The only possibly nonintegral coefficient of \(Z\) is \(Z_n=-\binom{2n}{n}D^n/(4^n p)\). In the original convention \(u_\sigma=-(-1)^n\binom{2n}{n}D^n/(2(p+1))\). Euler's criterion gives \(4^n=2^{(p+1)/2}\equiv2(-1)^n\), so \(b=Z_n-u_\sigma/p\) is integral. Define \(Z^\circ=Z-Z_n s^n\), and use a circle likewise for \(J,H_*\) after this substitution. Since \(A_*(0)=0\), \(J=J^\circ\) through degree \(n\), so \(j_n\equiv K_{1,p+1}=0\pmod p\). Up to degree \(2n\),
\[
 \mathcal Z=Z^\circ+s^n\{b-u_\sigma(F^p-1)/p\}.
\]
This is an integral expression before reduction. The series \((F^p-1)/p\) agrees with \(\log F\bmod p\) through these degrees, by the binomial formula, since all powers of \(F-1\) with exponent at least \(p\) are out of range. Thus the complete second jet reduces to
\[
 [s^{2n}]H_*^\circ+2b j_n-2u_\sigma l_n .
\]
The square of the added correction has zero coefficient by \(A_*(0)=0\). The integral numerator permits the factor \(F^{-2p}\) to be suppressed modulo \(p\) in this window. Finally \([s^{2n}]H_*^\circ=h_{2n}-2Z_nj_n\) exactly, again by \(A_*(0)=0\). In particular \(h_{2n}\) is integral since \(p\mid j_n\). Using \(p Z_n\equiv u_\sigma\) proves (4), including the sign of its logarithmic correction. Formula (4) reduces the original question about this mixed digit to a concrete fixed sequence. An independent nonzero value modulo \(4n-1\) for an infinite set of such prime indices is still needed.

## Original usual-Selmer interface, sources and review

The complete starting residue and its exact phase exchange are [R303](R57-three-hundred-third-supplement-the-second-original-mixed-reading-as-a-global-two-point-residue.md), mathematical/main commit f1e48fd75a79d6d7c450b8f892213fb329a0c8cd. The original coordinate comparison and whole residual consequence are [R302](R57-three-hundred-second-supplement-the-second-original-honda-coefficient-and-its-kronecker-coordinate.md). In particular, a nonzero reduction of \(S_{(p+1)/4}\) implies that the actual second Honda coefficient is a unit; the full original usual \(\Sha(E_d/\mathbf Q)[p^\infty]\) is then zero. This consequence does not supply such primes.

The previously proved fixed cubic scalar used solely to identify the term annihilated in (3) is [26f4ad91 R1](../../GPT62-ShaPair-26f4ad91-20261210/results/R1-fixed-low-sideband-via-torsion-cartier.md), blob 5f88f7c64f2562e9c6c0afd550b6edc48decaf10 at the Source93 public cut. It is the outer cubic Euler value, distinct from the central cubic constant in R294. The four fixed forward rows and the complete first three leading-digit convolutions are [c8fa5d21 R2](../../GPT62-ShaPair-c8fa5d21-20261210/results/R2-three-original-mixed-digits-from-four-simple-pole-rows.md), mathematical commit 53c559a5419df0f91b9e48a2892d701db231f56c. Their statements and full proofs were read; neither is claimed anew.

Root read the complete 12,925-byte draft (SHA256 58de4c69084fad0460fcc5c609b647b1df582d28c7b157f7f40fd1e0ea9e9f58) and checked the Laurent normalizer, three exact bands, covariant operator, unique nonintegral zeta coefficient, and reduction only after integrality. global_review independently checked the entire draft. The normalized characteristic-zero sequence is fixed once the curve and old labels are fixed, including the logarithmic correction. A later characteristic-zero nonzero-value assertion, if established, would still leave the required prime-index reduction nonvanishing unproved.

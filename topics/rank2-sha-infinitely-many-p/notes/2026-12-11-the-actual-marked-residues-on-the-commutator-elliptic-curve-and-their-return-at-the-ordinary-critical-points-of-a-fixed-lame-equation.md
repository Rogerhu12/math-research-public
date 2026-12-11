# The actual marked residues on the commutator elliptic curve and their return at the ordinary critical points of a fixed Lamé equation

Use the notation \(p=12m+5+6\epsilon,\ a=2m+\epsilon,\ b=m+\epsilon,\ L=1728,\ E_1:v^2=1-u^3,\ \omega=du/v\) of [the fixed beta quadrature](2026-12-11-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md). Write \(Q=E_4,\ R=E_6\) for modular forms, \(A\) for the Hasse invariant and \(C=E_{p+1}\bmod p\). Use \(S\) for the set of supersingular \(j\)-invariants and \(\pi:E_1\longrightarrow\mathbf P^1\) for \(X=j=L u^3\). Work away from the fixed old level and coefficient denominators, retaining the complete old trace. The symbols \(y,K_b,R_y\) refer to the genuine original marked column, its dual Hankel row and the polynomial in the linked note.

## The local meaning of every interpolated value

Set \(z=1/j,\ I=R Q^{-1/2},\ I_p=R Q^{(p-1)/2}\). Use the complete modular identity of the marked Hankel construction,
\[
 \frac{F}{A I_p}=P_F(z)+W_{\rm rat}(z) B_F(z),
 \qquad \deg P_F\le a,\quad \deg B_F\le b.
\]
Here \(F=d^{-1}\operatorname{Tr}(M_c\phi^p)\) with its original weight-\(p+3\) marked harmonic form \(M_c\), including its division by \(p\), and the original weight-two input \(\phi\). The exact rational function on the left will be denoted \(\mathcal R_F(z)\). It gives the original \(y_i\) because its expansion through the required window agrees with \(F/I\); the omitted factor in the full \(q\)-expansion is \(Q^{p/2}\), equal to one through that window. No assertion of equality of those two entire expansions is used.

For \(s\ne0\) use \(v_s/(1-sz)\) for the simple pole of \(W_{\rm rat}\); the polynomial part has exact degree \(m+1\) and top coefficient \(d_0\). Put \(B_F^*(X)=X^bB_F(1/X)\). Then \(Y_y(\ell_s)=d_s B_F^*(s)\) at every node, since \(y=H\,\mathrm{coeff}(B_F^*)\). Equivalently,
\[
 \Xi_F=X^a\mathcal R_F(1/X)\,dX,\qquad
 R_y(s)= e_s\,\mathrm{Res}_{X=s}\Xi_F .
\]
For \(s\ne0\) this residue is \(s^{a+1}v_s B_F(1/s)\). At zero it is \(d_0[z^b]B_F\), coming from the exact top degree \(m+1+b=a+1\). The ramification index of \(\pi\) over \(s\) is \(e_s\), so each actual value \(R_y(s)\) is the residue of \(\pi^*\Xi_F\) at every point over \(s\).

On the commutator modular curve the functions can be taken to be
\[
 u=\frac{Q}{12\eta^8},\qquad v=\frac{R}{24\delta\eta^{12}},\qquad
 \delta^2=-3,\qquad \omega=-\frac{2\delta}{3}\eta^4\frac{dq}{q}.
\]
The last formula follows by differentiating \(Q/\eta^8\). Since \(dj=-j(R/Q)dq/q\) and \(3(a+1)=(p+1)/2\), the entire pulled-back differential is
\[
 \pi^*\Xi_F=-\frac{F}{A\eta^{4(p+1)}}\frac{dq}{q}
   =-\frac1d\operatorname{Tr}\left[
      \left(\frac{\phi}{\eta^4}\right)^p
      \frac{M_c}{A\eta^4}\frac{dq}{q}\right].                         \tag{1}
\]
The trace can be taken on the fixed cover with both the old level and the commutator marking, with the same normalized trace under base change. In particular the Cartier operator takes the \(p\)-th power of the weight-zero function \(\phi/\eta^4\) out as its first power, commutes with finite separable differential trace, and acts on the actual remaining marked differential. The degree \(d\) is a unit at the primes in question.

## Exact square weights from a fixed rank-two system

For the invariant derivation \(\partial=v\,d/du\), put
\[
 \alpha=A/\eta^{2(p-1)},\qquad \gamma=C/\eta^{2(p+1)}.
\]
These are functions on \(E_1\). They satisfy
\[
 \partial\alpha=-\gamma/(8\delta),\qquad
 \partial\gamma=3u\alpha/(2\delta),\qquad
 \partial^2\alpha=(u/16)\alpha.                                      \tag{2}
\]
In \(q\)-expansions \(A=1,\ C=E_2\) modulo \(p\), \(\partial=-3\eta^{-4}(q\,d/dq)/(2\delta)\), and \(q\,dE_2/dq=(E_2^2-Q)/12\). These identities prove (2) as rational functions by the expansion principle. If \(P(X)\) is the monic interior supersingular polynomial, then
\[
 \alpha=12(24\delta)^\epsilon u v^\epsilon P(Lu^3).
\]
It has simple zeros exactly over \(S\), and one pole at the cusp of order \((p-1)/2\). The characteristic-zero Jacobi lift of this function satisfies the equation with coefficient \((1-p^2)u/16\). Indeed if \(x=u^3\), applying \(\partial^2\) to \(u v^\epsilon P_m(x)\) gives the Jacobi expression
\[
 9u^2 v^\epsilon
 \{x(1-x)P_m''+[4/3-(11/6+\epsilon)x]P_m'\}
 -(3/2+6\epsilon)u^2 v^\epsilon P_m .
\]
The bracket is \(-m(m+5/6+\epsilon)P_m\), as claimed. In characteristic zero the equation with coefficient \(u/16\) itself has the two local solutions \(\eta^2,\tau\eta^2\), by Ramanujan and \(d\tau/\omega\) proportional to \(\eta^{-4}\).

At every \(T\in\pi^{-1}(S)\), including the points over \(0,1728\) when prescribed,
\[
 K_b(\pi T)(\partial\alpha(T))^2=-1/192,\qquad
 K_b(\pi T)=1/\gamma(T)^2.                                          \tag{3}
\]
For an interior zero \(s\) the derivative is \(36(24\delta)^\epsilon s v^{\epsilon+1}P'(s)\); substitute \(v^2=1-s/L,\ (24\delta)^2=-L\) in the weight formula. At \(s=0\) it is \(12(24\delta)^\epsilon v^{\epsilon+1}P(0)\). In the case \(\epsilon=1,\ s=L\), it is \(-18(24\delta)P(L)\), since \(\partial(uv)=1-5u^3/2\). The factors \(e_0^2=9,\ e_L^2=4\) give the same \(-9/L=-1/192\) at these points. Squaring (2) gives the second equality in (3).

## The marked return at ordinary points

The value of the complete original dual row on \(y\) is
\[
 e_b^tH^{-1}y
 =-\frac16\sum_{\alpha(T)=0}
   \mathrm{Res}_T\!\left(\frac{F}{A C^2}\frac{dq}{q}\right)
 = \frac16\sum_{\gamma(T)=0}
   \mathrm{Res}_T\!\left(\frac{F}{A C^2}\frac{dq}{q}\right).         \tag{4}
\]
In fact (3) multiplies (1) by \(1/\gamma^2\) at its simple poles, and summing residues over a complete fiber multiplies the base residue by six. The modular differential in (4) has no residue at the cusp because \(F\) is cuspidal and \(A,C\) have unit constant terms. Its only other possible poles are the zeros of \(C\), giving the second equality by the residue theorem. All these zeros are ordinary and simple: \(\alpha,\gamma\) have no common zero by the simple supersingular divisor and (2), while \(u=0\) is supersingular. The function \(\gamma\) has a single pole of order \((p+1)/2\), hence there are exactly that many ordinary critical points on \(E_1\) over an algebraic closure.

Explicitly let \(k_0=3/(2\delta)\), \(f=F/\eta^{6(p+1)}\). At each \(\gamma(T)=0\), the residue of \((F/(A C^2))dq/q\) is
\[
  -\frac{k_0}{\alpha(T)\,(\partial\gamma(T))^2}
  \left(\partial f-\frac vu f\right)(T).
\]
Indeed \(F\,dq/(A C^2 q)=-k_0 f\,\omega/(\alpha\gamma^2)\), and the double-pole residue of \(g\,\omega/\gamma^2\) is
\((\partial g-g\,\partial^2\gamma/\partial\gamma)/(\partial\gamma)^2\). Here \(\partial\alpha=0\) and \(\partial^2\gamma/\partial\gamma=v/u\). In \(f=d^{-1}\operatorname{Tr}((\phi/\eta^4)^p\,M_c/\eta^{2(p+3)})\), the derivation kills the indicated \(p\)-th power and acts on the complete old harmonic input. Thus (4) reads its first derivative on a complementary divisor, with every sector of the old trace still present.

The denominator system in (2) is fixed as a mod-\(p\) differential equation. The numerator in (1) retains the original varying angular weight and its integral harmonic division. A fixed connection realizing its Frobenius variation, or nonvanishing of the complete sum in (4) for infinitely many study primes, would require an additional argument.
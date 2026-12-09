# The two ordinary angular traces on a sextic quotient using the canonical Frobenius lift modulo p squared

Continue to use the complete conductor-$90$ functions $F_s$, $0\le s\le3$, for $E:y^2=x^3+225$ and the scheme-trace test for the actual trivial Teichmüller component $C_p$. We give an explicit two-digit computation on a quotient of degree $(p-1)/6$. The only division functions needed to evaluate its inputs are those of multiplication by the integer $a_p$ on one fixed model, where $|a_p|\le2\sqrt p$. The two-digit Frobenius has an explicit finite binomial-sum expression. The Fermat quotient in its integration constant cancels on the model used below.

We use the characteristic-zero functions, full trace and normalization of [the quadratic and cubic scheme traces](2026-12-09-two-full-scheme-traces-on-the-ordinary-etale-kernel-for-the-second-and-third-teichmuller-coefficients.md) and [the CM isogeny and its Frobenius identity](2026-12-09-a-cm-isogeny-of-degree-linear-in-p-for-the-full-ordinary-scheme-traces.md). All primes are sufficiently large, good and split in the CM field at the fixed marking. Take a completed unramified integer ring $I$ containing the fixed algebraic data. All integral algebra formulas below can be base changed to this ring.

## Carrying the original test to the model with constant one quarter

Let $E_0:Y^2=X^3+c$ with $c=1/4$, and choose the fixed positive algebraic $r$ with $r^6=900$. The map $i_r:(X,Y)\mapsto(r^2X,r^3Y)$ identifies $E_0$ with $E$. Set
$$
                    F_s^0=r^{-(s+1)} i_r^*F_s .
$$
These are fixed functions with the complete transferred marking of $E$. Write $\pi_0,\bar\pi_0$ for the Frobenius and its conjugate on $E_0$, with $\pi_0$ a uniformizer, and $a=\pi_0+\bar\pi_0$. The Frobenius elements of the two sextic twists differ by a sixth root of unity: under $i_r$ the Galois action picks up the automorphism determined by the ratio of two Galois conjugates of $r$. More explicitly, if $\sigma$ is the unramified arithmetic Frobenius of the coefficient field and $u=\sigma(r)/r\in\mu_6$, then $\sigma(i_r)=i_r\circ[u^{-1}]$ in the identification $[v](X,Y)=(v^{-2}X,v^{-3}Y)$. Thus $\pi_E=u^{-1}\pi_0$ and $\bar\pi_E=u\bar\pi_0$. In particular the marked étale kernels agree, and $u\equiv r^{p-1}\bmod p$. This accounts for the possibly nontrivial Frobenius on the scaling factor. The differential pulls back by $r^{-1}$ and the reduced zeta value on the original curve pulls back by the factor $r$. The latter follows from scaling its CM lattice and the definition $\zeta(z)-\bar z/A_\Lambda$. Thus the unit $H=-pZ$ on the primitive étale kernel pulls back to $r H_0$ with $H_0=-pZ_0$ in the new normalization.

Let $a_E=a_p(E)$. Both $H_0^{p-1}/a$ and $H^{p-1}/a_E$ are one modulo $p$ by the ordinary scheme calculation; the proof there that the nonzero $p$-torsion gives a nonzero additive character for $-pZ$ uses only the isogeny and the differential, hence applies to the normalized model as well. In particular $r^{p-1}a/a_E\equiv1\bmod p$. Changing the model changes the first digit $(H^{p-1}/a_E-1)/p$ by an additive constant modulo $p$, while all the quotients $F_s/H^s$ acquire the same factor $r$. Since the zeroth and first traces vanish, the quadratic trace is multiplied by $r$. When it vanishes, the cubic trace is multiplied by $r$ as well. The simultaneous criterion with these transferred functions therefore reads the original curve. It uses no rank assertion or substituted toric character for $E_0$.

In the rest of the proof put $b=(p-1)/6$, and let $D$ denote differentiation against $dX/(2Y)$. Work on the primitive étale kernel of $[\bar\pi_0]$. There $[\pi_0]P=[a]P$ in characteristic zero. Write $J_m=d\log\psi_m/(dX/(2Y))$ for the integral multiplication division logarithm, with $J_{-m}=J_m$. Substituting $Z_0([a]P)=a Z_0(P)+J_a(P)/a$ into the CM division logarithm proves exactly
$$
         H_0(P)=-\bar\pi_0^{,2}\Phi(P)
                          +\frac{\bar\pi_0}{a}J_a(P),\qquad
                       \Phi=J_{\pi_0}/p .                            \tag{1}
$$
Here $a$ is a nonzero integer prime to $p$. At this precision $\bar\pi_0\equiv a-p/a\bmod p^2$. We next compute both $\Phi\bmod p^2$ and the kernel on which to apply (1).

## Both digits of the second-kind primitive

The rational function $\Phi$ is integral on the completion of $E_0\setminus\{O\}$ along its special fiber. In fact the zeros of the primitive division function $\psi_{\pi_0}$ specialize to $O$, and after scalar normalization its reduction on the complement is a regular unit, hence constant. Logarithmic differentiation gives the factor $p$. On this open formal curve one has
$$
                D\Phi=X-(\pi_0/\bar\pi_0)X\circ[\pi_0].
$$
Take the following specified $p$-integral lift of its reduction:
$$
 R=\sum_{i=0}^{b-1} d_i X^{3i+2}Y,\quad d_0=(4c)^{-1},\quad
 d_{i+1}=-\frac{(6i+7)d_i}{(6i+10)c}\quad (0\le i<b-1).
$$
The coefficients in this formula are rational. The reduction assertion follows either from the previous Frobenius calculation or directly from $DR=X+p d_{b-1}X^{(p+1)/2}$ and the fixed pole bound $p[O]$ of $\Phi$ after reduction. An odd primitive with this bound is unique, since two primitives differ by a $p$th power and $L([O])$ consists of constants.

The integral function $(\Phi-R)/p$ reduces to an odd rational function $V$ whose only pole is $O$ of order at most $2p-1$. To verify the bound before any differential is integrated, take the relative divisor $p[O]+([\pi_0]^*[O]-[O])$. In characteristic zero it bounds all poles: $R$ has pole order $p$ at $O$ and $\Phi$ has at most one simple pole at each of the other $p-1$ connected-kernel points. The function divided by $p$ has no vertical pole because it is integral at the generic point of the special fiber. On the smooth model, the horizontal divisor bound therefore extends; the whole bounding divisor specializes to $(2p-1)[O]$. Reduction of its differential gives
$$
                     DV=-d_{b-1}X^{(p+1)/2}-a^{-2}X^p.             \tag{2}
$$
The right side uses $X\circ[\pi_0]\equiv X^p$ and $\pi_0/\bar\pi_0=p/\bar\pi_0^2$. Again any ambiguity has to be in $k(E_0)^p\cap L((2p-1)[O])=k$, and oddness excludes it. Explicitly $V=\sum_{i=b}^{2b-1}e_i X^{3i+2}Y$, with coefficients in the residue field. One starts at $e_b=-d_{b-1}/((6b+4)c)$ and follows the same recurrence as for $d_i$ through $i=2b-1$. To see this, the $\mu_6$ character is $-1$ and the odd polynomials with this pole bound are spanned by $X^{3i+2}Y$, $0\le i<2b$. Differentiating and matching successively the coefficients of $X^{3i+1}$ gives the stated recurrence and zero entries below $b$. None of the denominators $6i+4$ in this range vanishes modulo $p$. Existence proved above gives the last coefficient of (2). Thus on the affine completion
$$
                        \Phi\equiv R+pV\pmod {p^2},                  \tag{3}
$$
where any lifts of the coefficients of $V$ give the same result.

## The Frobenius coordinate and its exact integration constant

Write $\varphi=[\pi_0]$. The first coordinate of this canonical lift of Frobenius is even. Hence its expansion on the open formal curve takes the form
$$
                     X\circ\varphi=X^p+p M(X)\pmod{p^2}.
$$
The reduction $M$ is a polynomial in $X$ of degree at most $2p-1$. Indeed the numerator of the difference has possible poles of order $2p$ at $O$ and at most two at each of the other $p-1$ points of $\ker[\pi_0]$. Division by $p$ is integral away from that cluster by the Frobenius congruence. The relative divisor specializes to $(4p-2)[O]$, and an even rational function with this bound and no other poles is a polynomial of the stated degree. Since $D(X\circ\varphi)=2\pi_0(Y\circ\varphi)$, ordinary polynomial differentiation gives
$$
               M'(X)=a^{-1}(X^3+c)^{(p-1)/2}-X^{p-1}.               \tag{4}
$$
Put $h=(p-1)/2$ and $d=(p-1)/3$. The coefficient of $X^{p-1}$ on the right of (4) must be zero; equivalently $a\equiv{h\choose d}c^{h-d}\bmod p$. This gives the usual Hasse coefficient in the same convention as the Frobenius endomorphism. The $\mu_3$ character excludes a constant term in $M$. Its only undetermined term after integrating (4) is a multiple of $X^p$. Define
$$
 P(X)=a^{-1}\sum_{0\le i\le h,\ i\ne d}
                       {h\choose i}c^{h-i}\frac{X^{3i+1}}{3i+1}.
$$

To evaluate this last coefficient, the same calculation works for any fixed nonzero rational $c$ of good reduction. Take a nonzero point of order two with coordinate $X_B^3=-c$. Frobenius permutes the three such coordinates, so $X(\varphi B)/X_B$ is a third root of unity. Its reduction equals the reduction of $X_B^{p-1}$. The unit $X(\varphi B)/X_B^p$ is therefore one modulo $p$, and its cube is $(-c)^{1-p}$. It follows that
$$
     M(X_B)/X_B^p=-q_p(c)/3\pmod p,\qquad
                      q_p(c)=(c^{p-1}-1)/p\bmod p .
$$
The binomial coefficient in (4) and $X_B^3=-c$ give
$$
          P(X_B)/X_B^p=(H_d-H_{h-d})/3\pmod p ,
$$
where $H_i=\sum_{l=1}^i l^{-1}$. Indeed expanding
$\sum_{i=0}^h(-1)^i{h\choose i}/(z+i)=h!/(z(z+1)\cdots(z+h))$
at $z=-d$ gives its finite constant term $(-1)^d{h\choose d}(H_d-H_{h-d})$. This proves that $[X^p]M=-(q_p(c)+H_d-H_{h-d})/3$.

For clarity $H_d-H_{h-d}=2q_p(2)$ here. In fact it equals $\sum_{i=1}^{2b}(-1)^{i-1}/i$. Filtering the multiples of three in $\sum_{i=1}^{p-1}(-1)^i/i$ expresses the latter alternating partial sum as $-L_p(-1)-L_p(-\omega)-L_p(-\omega^2)$, where $L_p(z)=\sum_{i=1}^{p-1}z^i/i$ and $\omega^2+\omega+1=0$. The integral binomial formula $L_p(z)\equiv(1-z^p-(1-z)^p)/p$ gives zero for the last two values because $1+\omega=-\omega^2$ and $p=1\bmod6$. It gives $-L_p(-1)=2q_p(2)$. Thus $c=1/4$ cancels the coefficient in question exactly. In this model the true two-digit first coordinate is
$$
                        X\circ\varphi=X^p+pP(X)\pmod{p^2}.          \tag{5}
$$
On the locus $Y\ne0$ modulo $p$ the second coordinate follows uniquely by solving the curve equation with reduction $Y^p$:
$$
 Y\circ\varphi=Y^p+p\,
 \frac{3X^{2p}P(X)+(X^{3p}+c-(X^3+c)^p)/p}{2Y^p}\pmod{p^2}.       \tag{6}
$$
The displayed divided polynomial has $p$-integral coefficients. Its constant term uses the same rational $c$ at numerator and denominator; all mixed binomial coefficients are divisible by $p$.

## A trace of degree (p minus one) divided by six

The required primitive scheme over $I/p^2$ is given on the complement of $O$ by $[a]P=\varphi P$. In characteristic zero this equality is $[\bar\pi_0]P=O$. Its kernel extends as a finite étale group of rank $p$ over $I$ since this isogeny has unit differential. The equations with (5) and (6) therefore give its exact reduction modulo $p^2$. One works on the open set where the second coordinate and the denominators of $[a]$ are units; this includes every nonzero point of the étale kernel since $p$ is odd and $a$ is a $p$-unit. No missing points on the complementary locus can belong to the primitive scheme. In particular the equation involving $Y$ preserves the sign of the Frobenius eigenvalue. The coordinates of $[a]$ can be obtained by ordinary integral multiplication on this fixed curve; $a$ is also the unique Hasse-congruent integer in $[-2\sqrt p,2\sqrt p]$ for $p>16$.

In this algebra define $H_0$ by (1) and (3) through precision $p^2$, and let $W_0=(H_0^{p-1}/a-1)/p$ through precision $p$. Both reductions are well defined by the unit and divisibility assertions above. The $\mu_6$ action on the primitive scheme is free: a fixed point of a nonidentity sixth root would have order supported above $2$ or $3$. Its quotient is finite étale of rank $b=(p-1)/6$. The coordinate $S=X^3$ separates the orbits also on the special fiber; the quotient map $E_0\to E_0/\mu_6$ is unramified there and its branch points have orders prime to $p$. Consequently the algebra of the quotient over $I/p^2$ is generated by $S$, for instance by applying Nakayama to its powers through degree $b-1$ using the distinct special-fiber values. These claims refer to the primitive étale factor of the equalizer above.

Both $W_0$ and $F_s^0/H_0^s$ are invariant under the six rotations. It follows that each full trace on the normalized model is exactly **six times** the trace on the $S$-algebra of rank $b$ of the same expression
$$
          \sum_{s=0}^j{j\choose s}(-W_0)^{j-s}F_s^0/H_0^s
                              \pmod p,\qquad j=2,3.
$$
Explicitly, let $D_b(S)$ be the monic defining polynomial of the quotient and $f_j(S)$ the representative of the displayed invariant in its reduction modulo $p$. The full trace is $6[S^{b-1}]\big(f_j(S)D_b'(S)\bmod D_b(S)\big)$ in the residue field: interpolation at the distinct roots shows that the leading coefficient of the remainder of $f_j D_b'$ is the sum of the $f_j$-values. The exact original criterion is simultaneous vanishing for these two indices, using the two unconditional lower zeros as in the linked proof. This reduces both Witt digits to finite arithmetic with the fixed old functions, $p$, $a$ and the normalized model. It removes the moving complex-multiplication division functions from the computation while keeping the complete elliptic addition by the integer $a$ and the entire finite-scheme trace. A proof of nonvanishing across infinitely many ordinary primes is still required.

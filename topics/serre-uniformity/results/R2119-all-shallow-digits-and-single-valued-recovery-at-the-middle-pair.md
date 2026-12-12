# All cusp digits and a unique local parameter at the middle pair

Use [the integral transport theorem](R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets.md) with its fields, actual and CM components, matching involution $w$, and Tate chart. We use $x=\varpi_0^e\delta$, $\delta\in W^\times$. We assume neither nonvanishing of the CM distribution nor a class number bound. For every $1\le a\le(p-1)/2$ put
$$
 d_a\equiv ae\bmod p,\qquad 1\le d_a<p,\qquad
 K_a=e-1-2\lfloor ae/p\rfloor .
$$
The integer $K_a$ is nonnegative. In particular it is positive for **every** such $a$ if $e$ is even.

**Theorem (proved).** For every $\lambda$ trivial on $T[b]$ with $\lambda(s)=\alpha^{d_a}$ and every integral differential $\omega$ in its pullback space on $\mathcal B$, one has
$$
              \Lambda_{p-d_a}(w T_a\omega)\in q^{K_a}W.              \tag{1}
$$
More precisely define
$$
 A_a(\omega)=\frac{u_{+,a}}a\Lambda_{p-d_a}(wT_a\omega),\qquad
 B_a(\omega)=\frac{u_{-,p-a}}{p-a}\Lambda_{d_a}(T_{p-a}\omega),
$$
using the common normalization of the finite type at these two progressions as below. Then
$$
        A_a(\omega)\equiv q^{K_a}\delta^{p-2a}B_a(\omega)
                        \pmod{q^{K_a+H_a}},\qquad
 H_a=\min\{e-K_a,\ e-\mathbf1_{q=2p-1,\ a=1}\}.                      \tag{2}
$$
If $v_q(B_a(\omega))<H_a$ for one such vector, the fixed data admit at most $p-2a$ possibilities for the **entire unit** $\delta$. At $a=(p-1)/2$ this gives at most one, and hence at most one local Tate parameter, even at $e=1$ under the residual nonvanishing condition. This is a local uniqueness assertion for fixed CM packet, chart, involution, character identification and $e$, not a uniform count over changing fields.

## 1. The full lattice identity

The calculation of the integral transport theorem applies before division by the positive series. More explicitly, in the inducing line take the vector with additive coefficient one at $a$ in the split-diagonal basis. Its coefficients $u_{+,m}$ on the progression $a$ and the coefficients $u_{-,m}$ of its $w$-translate on the progression $p-a$ are roots of unity independent of the Hecke eigenform. This follows by the same transitive action of the congruence diagonal on the digits and monomial action of the stabilizer. The progression is indeed $a$ since multiplication of the parameter by $\alpha^e$ acts on it by $\alpha^{ae}$. For $r_+=a,\ r_-=p-a$ set
$$
       F_\pm(Z)=\sum_{i\ge0}
           \frac{u_{\pm,r_\pm+pi}}{r_\pm+pi}
                    q^{ei} Z^{pi} T_{r_\pm+pi}.
$$
These are restricted power series with coefficients in integral endomorphisms of the $\lambda$-lattice. For $i\ge2$ one has $r_\pm+pi<q^i$ and therefore $ei-v_q(r_\pm+pi)\ge e$. For $i=1$ only $r_-=p-1,\ q=2p-1$ can cause a denominator. The valuations tend to infinity. In particular the nonconstant terms are divisible coefficientwise by $q^e$ on the positive side and $q^{e-\mathbf1_{q=2p-1,\ a=1}}$ on the negative side.

Apply (5) of the transport theorem on a joint eigenline. This identity includes zero projections. The two actual logarithms on the normalized vectors are $b x^a$ and $b x^{p-a}$ times the corresponding eigenvalues of $F_+(\delta)$ and $F_-(\delta)$. Restoring the CM factors $\varpi_0^{d_a}$ and $\varpi_0^{p-d_a}$ and using
$$
               (p-2a)e+2d_a-p=p K_a
$$
gives
$$
 \Lambda_{p-d_a}\big(wF_+(\delta)\omega\big)
       =q^{K_a}\delta^{p-2a}
                       \Lambda_{d_a}\big(F_-(\delta)\omega\big).      \tag{3}
$$
Since the operators act on the whole lattice, equality on the characteristic-zero eigenbasis proves (3) on every integral vector. Neither $T_a$ nor any coefficient of a newform has been inverted. Since $K_a\le e-1$, the coefficient estimates give (1) and (2). To check the lower bound on $K_a$, use $ae/p<e/2$. When $e$ is odd the number of $a$ with $K_a=0$ is exactly the number of integers in
$$
                 [\,p(e-1)/(2e),\ (p-1)/2\,].
$$
It is zero also for odd $e>p$.

## 2. Exact recovery

Fix an integral vector as in the theorem with $v=v_q(B_a(\omega))<H_a$. Take the difference of the two sides of (3), with $Z$ replacing $\delta$. All terms other than the two leading ones have coefficients in $q^{K_a+H_a}W$. For an actual solution one must have $v_q(A_a(\omega))=K_a+v$. If this fails there is no solution. Otherwise divide the series by $q^{K_a+v}$. Its reduction has the form
$$
                             A'-B' Z^{p-2a}
$$
with both constants nonzero. All roots are simple since $0<p-2a<q$. Each lifts uniquely by Hensel's lemma in the complete ring $W$. This proves the claimed bound. An actual lift must in addition have $x^{p^2}$ rational over $\mathbf Q_q$ as the local Tate parameter. Inverting the Tate expansion recovers $j$ there.

For instance at the middle pair $a=(p-1)/2$ and $e=1$, $H_a=1$, $K_a=0$. If $\Lambda_{(p-1)/2}(T_{(p+1)/2}\omega)$ is a unit, the first digit of $\delta$ is $A_a(\omega)/B_a(\omega)$ modulo $q$ and the higher digits are determined with no choice of roots. At two different pairs with unit $B$ and positive $H$, the nonzero ratios $R_a=q^{-K_a}A_a/B_a$ necessarily obey
$$
                         R_a^{p-2a'}=R_{a'}^{p-2a}
                             \pmod{q^{\min(H_a,H_{a'})}} .
$$
They refer to the same chosen Tate chart. Two consecutive successful pairs have coprime odd exponents, so already give at most one common lift by the residue test and simple-root uniqueness.

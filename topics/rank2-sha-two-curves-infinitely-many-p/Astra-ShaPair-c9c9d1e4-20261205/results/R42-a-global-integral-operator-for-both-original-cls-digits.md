# R42. A global integral divided-derivative test preserving both original CLS digits

**Proved intermediate result.** The test below is equivalent to the original two-digit ordinary criterion. It does not prove that the test succeeds for infinitely many primes. [R38](R38-transport-of-both-cls-digits-at-the-missing-resonant-coefficient.md) already preserves both digits by a different completed-coordinate calculation. [R41](R41-a-hasse-translation-square-for-the-complete-original-ordinary-test.md) gives the full Miller/Hasse square and an integral divided derivative for the first digit. Here a four-moment combination uses that same integral operator to preserve both digits, on the whole good open before evaluation at the original point.

Let $p>7$ be a sufficiently large good ordinary prime for both original curves, $m=p-1$, and
\[
 a=a_p(E_1)=p+1-\#E_1(\mathbf F_p),\quad
 D=d/(dx/(2y)),\quad U_p=\frac{D^p-aD}{p!}.
\]
All functions and derivatives refer to the unchanged $E_1:y^2=x^3-x$. Keep the actual original $f_d=D\log R_d$, $d=137,219$. Define
\[
 {\cal V}_{d,p}
 =\left[U_p^2\bigl(8aD^{m-2}-5D^{2m-2}\bigr)f_d\right](O)
 =\frac{\bigl(-5D^{4m}+18aD^{3m}-21a^2D^{2m}
                                    +8a^3D^m\bigr)f_d(O)}{(p!)^2}.       \tag{1}
\]
Then $\mathcal V_{d,p}$ is integral at the chosen ordinary place. More precisely, in a common unramified coefficient extension there is a unit $u_p$ independent of $d$ such that
\[
 {\cal V}_{d,p}\equiv u_p\,\frac{D^m f_d(O)}{p^2}\pmod{p^2},
 \qquad u_p\equiv6a^3\pmod p.                                           \tag{2}
\]
In particular
\[
 {\cal V}_{d,p}\in p^2\mathcal O
       \quad\Longleftrightarrow\quad
                 D^m f_d(O)\in p^4\mathcal O
       \quad\Longleftrightarrow\quad v_p(c_p(d))\ge4.                    \tag{3}
\]
Here $c_p(d)$ is the original primitive highest critical value, with the same positive real period as [053b R6 (1)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). Therefore $\mathcal V_{d,p}\notin p^2\mathcal O$ gives finiteness of that original curve's usual $p$-primary Sha by the already registered ordinary comparison.

## Integrality is global on the good open

The invariant derivative $D$ is a regular vector field on the good integral model. Its reduction satisfies $D^p=\alpha D$, with $\alpha=\bar\pi\bmod\pi=a\bmod p$; the normalization is proved in [93e R25](../../Astra-ShaPair-93e06dda-20261205/results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md). On a smooth open where a function is integral, $D$ preserves the integral ring. The numerator $D^p-aD$ sends that ring into $p$ times itself. Since $p!/p$ is a unit, $U_p$ preserves the ring as well and may be iterated. Choose such opens away from the fixed old poles and vertical denominators; they contain $O$ for all the primes considered here. This proves integrality in (1) before evaluation or any signed summation. Expansion of the commuting polynomial operators gives the second equality in (1).

## The exact common measure and the four moments

Use the common ordinary period $\Omega$ and integral measure $\mu_d$ of 053b R6. Set
\[
 r=\Omega^{-m},\qquad t=a/r,\qquad
 M_j=\int_{\mathbf Z_p^\times}x^{jm}\,d\mu_d(x).
\]
The same actual period gives $r\equiv a\pmod p$, so $r$ is a unit and $t\in1+p\mathcal O$. This is the normalization $\Omega^{-m}\equiv\alpha$ in [R36](R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md). The nonunit part of the measure has $j m$-th moment divisible by $p^{jm}$. Consequently, for $1\le j\le4$,
\[
              D^{jm}f_d(O)=r^jM_j+O(p^{jm}).                            \tag{4}
\]
Every error in (4) is in $p^4$ for the present primes.

The exact original zero mass and zero first logarithmic moment give
\[
 I_0=I_1=0,\qquad
 I_h=\int_{\mathbf Z_p^\times}(\log_p x)^h\,d\mu_d(x)\in p^h\mathcal O .
\]
These are the original identities, not a new vanishing hypothesis. On units, $x^m=\langle x\rangle^m$. The convergent exponential and the integral measure therefore give
\[
 M_j\equiv\frac{j^2m^2}{2}I_2+\frac{j^3m^3}{6}I_3\pmod{p^4}.             \tag{5}
\]
The omitted terms are integral in $p^4$: for $h\ge4$ and $p>7$ one has $h-v_p(h!)\ge4$. In particular $M_1$ and $D^mf_d(O)$ are divisible by $p^2$.

Substitute (4) into the numerator of (1). Up to $p^4$ the result is $r^4$ times
\[
 P(t)=-5M_4+18tM_3-21t^2M_2+8t^3M_1 .
\]
The coefficients multiplying the quadratic and cubic terms of (5) are respectively
\[
 A_2(t)=-80+162t-84t^2+8t^3,\qquad
 A_3(t)=-320+486t-168t^2+8t^3 .
\]
Here
\[
 A_2(1)=A_3(1)=6,\qquad A_3(t)-A_2(t)\in(t-1)\mathbf Z[t].
\]
Since $t-1\in p\mathcal O$ and $I_3\in p^3\mathcal O$, equation (5) gives the full precision statement
\[
                 P(t)\equiv A_2(t)M_1\pmod{p^4}.                       \tag{6}
\]
The unit $A_2(t)$ is common to both curves. Dividing by $(p!)^2$ in (4),(6), and then using $D^mf_d(O)=rM_1+O(p^m)$ with $m\ge8$, proves (2) with
\[
                 u_p=\frac{r^3 A_2(t)}{((p-1)!)^2}.
\]
Wilson's theorem gives the stated reduction $u_p\equiv6a^3$. All errors after division belong to $p^2$.

## Original normalization and scope

The critical-value formula for $n=p$ in 053b R6 identifies $D^mf_d(O)$ with
\[
             -4\,\bar\lambda^{\,p}\,d^{p/2}\,(p-1)!\,c_p(d),
             \qquad \lambda=(1+i)^3 .
\]
All displayed prefactors are units at these primes. This proves the last equivalence of (3) and keeps the usual Kummer local conditions through the cited original comparison.

The integral operator in (1) has coefficients using only $p$ and the actual integer $a_p(E_1)$, and acts on the complete original $f_d$. The period occurs only in the proof that the two tests differ by a unit. No conclusion about infinitely many primes follows from integrality, from replacing the test by (1), or from the same unit being available for both curves. In particular, the high derivative values in (1) have not been eliminated in favor of a bounded-complexity polynomial in $a_p(E_1)$.

# The integral modular-symbol measure and two Hessian entries on the original ordinary row

Let $E:y^2=x^3+225$ with differential $dx/(2y)$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, $D=24300$, and let $p$ be a sufficiently large good split prime. Keep the primitive CM character $\psi$, $\pi=\psi(\mathfrak p)$, $\rho=\psi(\bar{\mathfrak p})$ and the CM normalization
$$
 C_d=(2\pi_{\mathbf R}/i)^{d+1}/(\delta(u_0\Omega)^{d+1})
$$
of [the original modular-symbol row](2026-12-09-a-modular-symbol-polynomial-for-all-the-norm-twists-on-one-ordinary-weight-row.md). For every $d\ge0$ divisible by $p-1$ put $f_d=\operatorname{AI}(\bar\psi^{d+1})$. The subscript in this note denotes the degree of the coefficient polynomial. Thus $f_0$ is the fixed weight-two form of $E$. Set $\alpha_d=\rho^{d+1}$ and $\beta_d=\pi^{d+1}$, and use
$$
              f_d^\alpha(z)=f_d(z)-\beta_d f_d(pz).
$$
The eigenvalue of $U_p$ is $\alpha_d$. We will obtain the integral measure on the path from zero to infinity in the specified CM normalization, simultaneously at all finite characters, and use it to evaluate all potential failures of fourth-power divisibility on the first row. Two comparisons keep the fixed weight-two curve visible. One of the resulting low sums reduces to weight-two symbols at rational cusps of denominator $p^2$. A linear combination with the other low sum reads the original anticyclotomic quadratic coefficient modulo $p$.

## The full measure on the path

Define its mass on the unit ball $t+p^n\mathbf Z_p$ by
$$
 \mu_d(t+p^n\mathbf Z_p)
      =C_d\,\alpha_d^{-n}\int_{t/p^n}^{i\infty}f_d^\alpha(z)\,dz
                \qquad(n\ge1,\ p\nmid t).                           \tag{1}
$$
These finite-level formulas are additive under subdivision by the $U_p$ eigenrelation. Let $\beta$ be the full Katz measure on the original old character in the two division coordinates, restricted to units in both slots, with the inverse ideal convention in the second slot as in [the original finite grid](2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md). Its moment notation $\int x^d\eta(y/x)d\beta$ is well-defined on the quotient by the six global units for every finite Dirichlet character $\eta$: the ideal character from its finite part is $\bar\eta\circ N_{K/\mathbf Q}$ and $6\mid d$. Equivalently, use the Katz ray-class measure directly and the fixed old finite idempotent on these test functions. Coherent changes of the two unit bases multiply their coordinates by fixed units. For some fixed $g\in\mathbf Z_p^\times$ independent of $d$ and units $v_d\in W^\times$,
$$
             \mu_d=v_d\,(g y/x)_*(x^d\,\beta).                      \tag{2}
$$
Here $W$ is the completed unramified integer ring. In particular (1) is integral at every depth and all the $\mu_d$ are obtained on the same axis of the same two-variable measure. For $d=(p-1)p^m$,
$$
             \mu_d\equiv (v_d/v_0)\mu_0\pmod {p^{m+1}}              \tag{3}
$$
as measures on the whole unit group.

We prove (2) before making any assumption on the integral comparison of modular-symbol and CM periods. For primitive $\eta$ of conductor $P=p^n$ and positive additive Gauss sum $\tau(\eta)$, (1) evaluates as
$$
 C_d\,\alpha_d^{-n}\frac{i}{2\pi_{\mathbf R}}\,
                 \tau(\eta)L(f_d\otimes\bar\eta,1).
$$
In the removed term $f_d(pz)$ the cusp only depends on $t\bmod p^{n-1}$ and the primitive character sum along each fibre is zero. For $n=1$, the removed cusp is integral, giving the same conclusion. The conductor of the twist is $DP^2$ and its sign is $\bar\eta(D)\tau(\bar\eta)^2/P$, since $\epsilon(f_d)=1$. The completed Fricke equation and $\tau(\bar\eta)\tau(\eta)=\eta(-1)P$ therefore give the expression
$$
   \bar\eta(-D)\,
   \frac{C_d\,iD^{d/2}d!}{(2\pi_{\mathbf R})^{d+1}}\,
   \frac{\pi^{(d+1)n}}{p^n}\tau(\bar\eta)
                           L(f_d\otimes\eta,d+1).                    \tag{4}
$$
The equality $P^d/\alpha_d^n=\pi^{(d+1)n}/P$ pays both the varying weight and conductor. In Katz's interpolation of $x^d\eta(y/x)$ the connected Gauss sum is $\tau(\bar\eta)$ up to the character at a fixed unit determined by the additive root, and stripping $\bar\eta\circ N$ leaves $\pi^{d+1}$ at $\mathfrak p$. The complex coefficient is $d!(M/\Omega)^{d+1}$, with the corresponding fixed Igusa period to the exponent $d+1$. Comparing with (4) leaves a unit depending only on $d,p$ and the marked old frame, and a character value at one fixed unit. Indeed $i^{-d}D^{d/2}/M^{d+1}=\delta^d/M$; the further factors are $\delta^{-1}u_0^{-(d+1)}$, ordinary periods and unit changes of the coherent division coordinates. The quotient of additive roots in all conductors is one fixed element of $\mathbf Z_p^\times$. Thus the character factor, including $\bar\eta(-D)$, is $\eta(g)$ with the same $g$ for all $d$. The finite Fourier calculation on the original marked grid is valid for these tame as well as wild norm characters: summing the six generators of an ideal uses their product character, which is trivial on the six units. It does not require that $\eta$ itself be trivial there. The local marking and old unit permutability away from the full ray were checked in the preceding modular-symbol source. For the general interpolation and the weight-two elliptic modular-symbol comparison see [Bannai–Kobayashi, Theorem 3.11 and Proposition 3.12](https://arxiv.org/pdf/math/0610163).

At $\eta=1$, take the sum over the $p-1$ classes in (1). The exact amount after normalization by $C_d i L(f_d,1)/(2\pi_{\mathbf R})$ is
$$
          (1-\alpha_d^{-1})(1-\beta_d/p).
$$
Indeed for the unstabilized form the numerator before division by $\alpha_d$ is $\alpha_d+\beta_d-1-p^d$, and stabilizing subtracts $(p-1)\beta_d/p$. After reflection to $d+1$ this multiplier agrees with both unramified Katz Euler factors, including when $d=0$ and $L(f_0,1)=0$. This gives (2) for every character of each finite quotient, hence for its individual masses by Fourier inversion in characteristic zero. Integrality then follows from the right side. Finally $x^{(p-1)p^m}\equiv1\bmod p^{m+1}$ on all units, proving (3).

For a polynomial $F$ of degree at most $d$ one has the exact moment formula
$$
 \int_{t+p^n\mathbf Z_p} F(u)\,d\mu_d(u)=
 C_d\,\alpha_d^{-n}\int_{t/p^n}^{i\infty}
                     f_d^\alpha(z)F(t-p^nz)\,dz.                    \tag{5}
$$
One justification is the usual ordinary modular-symbol construction. For the right side, subdivision with $U_p$ sends the local polynomial to its actual substitute $z\mapsto pz-b$ at the child $t+bp^n$, as required by the kernel $F(t-p^nz)$. At a deeper level $l$ replacing $F(t'-p^lz)$ by $F(t')$ introduces a multiple of $p^l$ in its polynomial coefficients. At each fixed $d,p$ all the symbol values on integral polynomials and arbitrary cusp divisors have a common denominator in each sign, after their usual algebraic Shimura period normalization. This follows from the finite Manin presentation and the action of $\mathrm{SL}_2(\mathbf Z)$ on integral polynomials, or from the ordinary construction of the measure. The same holds up to a fixed scalar in our frame. For $d\ge p-1$ the critical values in (4) at $d+1$ are nonzero by the absolutely converging Euler product, for either sign of $\eta$. Choosing one primitive $\eta$ of either parity compares the corresponding Shimura period to the CM period up to a nonzero algebraic number by (4) and algebraicity of its Katz value. At $d=0$ the two Néron periods are algebraic multiples of $\Omega$ by CM and the modular parametrization. Thus the error tends to zero after summing over all children; no bound for the denominator uniform in $d$ or $p$ is invoked. This proves (5) by Riemann sums. The gain of integrality uniform in the exact normalization came from (2).

## All even sums and the modulus on the first row

Now take $d=p-1$, $c=\sqrt{\langle D\rangle}\in1+p\mathbf Z_p$ with $\omega$ fixed, and let $W_j$ be the sums following (7) of the preceding source, $0\le j\le d$. Write $W_j^\alpha$ for the same integrals with $f_d^\alpha$. The $U^jV^{d-j}$ coefficient is $\binom dj p^j W_j$. In (5) take $n=1$ and sum the complete tame classes. This gives
$$
 W_j^\alpha=\alpha_d\int
       \left(\frac{c^{-1}-\langle u\rangle}{p}\right)^j
       (c^{-1}+\langle u\rangle)^{d-j}\,d\mu_d(u).                  \tag{6}
$$
Thus all $W_j^\alpha$ are integral. The sign in the numerator follows from $u=t-pz$ in (5).

To undo stabilization consider the original polynomial before changing to $U,V$. Subtracting the stabilized polynomial only leaves its pure $X^d$ and $Y^d$ coefficients. At the other degrees the character $\omega^{-a}$ sums to zero at the integral cusp obtained from $f_d(pz)$. The two endpoint differences are respectively
$$
 (p-1)(\beta_d/p)\,C_d\int_0^{i\infty} f_d(z)z^d dz,\qquad
 (p-1)(\beta_d/p)\,C_d\int_0^{i\infty} f_d(z)dz .
$$
The two integrals with $C_d$ are $p$-integral. For the upper one this follows from untwisted Katz interpolation with its two Euler factors, both units for $d=p-1$ at this $E$ as proved in the preceding source. Fricke symmetry gives the same conclusion for the lower one since $D$ is prime to $p$. Applying $X=U-V,\ Y=(U+V)/c$ to these endpoint powers and cancelling the common $\binom dj$ proves
$$
                         W_j-W_j^\alpha\in p^{d-j}W.                \tag{7}
$$
The comparisons are in the marked $p$-adic algebraic closure when necessary. Hence every original $W_j$ is integral. Every odd $W_j$ vanishes exactly by the Fricke symmetry of the unstabilized polynomial. It follows that **the whole first-row polynomial is zero modulo $p^4$ if and only if**
$$
                       W_0\equiv0\bmod p^4,\qquad
                       W_2\equiv0\bmod p^2.                          \tag{8}
$$
Indeed $\binom{p-1}j$ is a unit, the change of variables is invertible over the integral ring, and all even coefficients with $j\ge4$ automatically satisfy this bound. Infinite usual $\Sha[p^\infty]$ implies (8). This gives an exact reduction of the row criterion to two entries, including its formerly uncontrolled high coefficients.

## Which Hessian the two low sums measure

Write $X=\langle x\rangle$, $Y=\langle y\rangle$, $\gamma=1+p$, $L=\log_p\gamma$, $A=\log_pX/L$ and $B=\log_pY/L$. Define actual native Hessian readings
$$
 H_+=\int(A+B)^2\,d\beta,\qquad H_-=\int(A-B)^2\,d\beta. 
$$
The first is anticyclotomic in the original ideal convention and the second cyclotomic. Since the principal branch is in the square of its augmentation ideal, its mass and both first moments vanish identically. Put $U_p=\alpha_d v_d\in W^\times$ in the following two formulas; it is a scalar, not a Hecke operator. Substitution from (2) into (6), using $x^d=X^d$, gives the exact integral
$$
 \frac{W_j^\alpha}{U_p}=\int
     \left(\frac{c^{-1}X-\langle g\rangle Y}{p}\right)^j
     (c^{-1}X+\langle g\rangle Y)^{d-j}\,d\beta .                  \tag{9}
$$
Thus the same nonzero scalar normalizes both entries. The factors $c^{-1},\langle g\rangle$ shift $A,B$ only by constants in $\mathbf Z_p$. Those constants do not affect an integral of a homogeneous quadratic in the shifted variables, since all lower moments are zero. Expanding the $j=0$ integrand to order two gives
$$
 \frac{W_0}{2^d U_p p^2}\equiv
       \frac{(L/p)^2}{8}\bigl(d^2H_++dH_-\bigr)\pmod p,\qquad
 \frac{W_2}{2^{d-2}U_p}\equiv (L/p)^2H_-\pmod p .                 \tag{10}
$$
For example, with the shifted exponents denoted temporarily by $a,b$,
$(e^{La}+e^{Lb})^d/2^d=e^{dL(a+b)/2}\cosh(L(a-b)/2)^d$.
The expansion is uniform for all integral $a,b$ and $p>5$. In the second formula each divided difference in (9) reduces to $(L/p)(a-b)$. The small endpoint errors in (7) make no change to these residues. In particular the combination
$$
       \frac{W_0}{p^2}-\frac d2 W_2
           \equiv 2^d U_p\,\frac{d^2}{8}(L/p)^2\,H_+\pmod p          \tag{11}
$$
extracts the original anticyclotomic coefficient in a common unit frame. It is essential to keep the $dH_-$ contribution to the first expression. Nonzero reduction in (11), or in the second formula of (10), forces usual primary finiteness by the full two-variable Selmer bound. Conversely (11) is only the reduction of the anticyclotomic coefficient; a finite group can have a nonunit leading coefficient.

## A reduction to cusps of the fixed weight-two curve

For $r\in(\mathbf Z/p^2)^\times$ set $q_p(r)=(r^{p-1}-1)/p\bmod p$. Define the weight-two modular symbol
$$
        m_E(a/s)=C_0\int_{a/s}^{i\infty} f_0(z)\,dz .
$$
For all sufficiently large $p$ its two signs have integral values on all cusp divisors by the fixed Néron periods and the finite Manin presentation for the fixed level $D$. Its arguments in the sums below are periodic modulo one. The leading cyclotomic reading has the entirely fixed-curve formula, up to a specified unit in the chosen frames,
$$
 W_2\equiv
   2^{d-2}\alpha_d(v_d/v_0)\rho^{-2}
          \sum_{r\in(\mathbf Z/p^2)^\times}
             \big(q_p(r)+q_p(D)/2\big)^2\,m_E(r/p^2)
                                                   \pmod p .         \tag{12}
$$
Indeed $\omega(t)\equiv t^p\bmod p^2$ so
$(c^{-1}-\langle r\rangle)/p\equiv q_p(r)+q_p(D)/2\bmod p$.
Use (3) inside (6) and use (1) for the actual $\mu_0$ mass at depth two. Before simplifying, that mass is
$\rho^{-2}\big(m_E(r/p^2)-\rho^{-1}m_E(r/p)\big)$. For fixed $r\bmod p$, $q_p(r+hp)=q_p(r)-h/r\bmod p$ ranges through $\mathbf F_p$. The sum of the squares of all elements in this field is zero for $p>3$, so the lower cusp term cancels. This proves (12). The constant shift can also be omitted from the full sum, since the pushforward $\mu_0$ has zero mass and first principal logarithmic moment. Formula (12) is a fixed-weight reading of $H_-$; replacing $H_+$ in (11) by the same one-variable cusp sum would discard one of the two physical division directions. The arithmetic of (11) across infinitely many split primes remains to be determined.

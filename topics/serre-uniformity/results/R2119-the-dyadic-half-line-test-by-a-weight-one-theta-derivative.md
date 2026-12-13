# Computing the dyadic test by a single weight-one derivative

Keep the notation of [the half-line theorem](R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md) and [the four-block theorem](R2119-a-second-dyadic-test-from-four-blocks-of-p-lines.md), with $p\equiv7\bmod8$, $\chi(\mathfrak p_2)\ne1$, and $\gamma$ one of the two ordinary branches. No strict-class vanishing is required here. Work on the framed deformation
$$
 E_a:\quad y^2+axy+y=x^3,\qquad
 \eta_a=\frac{dx}{2y+ax+1}.
$$
Let $E_*$ be the special curve at $a=0$, let $\Pi$ be its 2-Frobenius, and let $L$ be a geometric $p$-line there. Every such line is defined over $\mathbf F_4$ since $\Pi^2=[-2]$. Write
$$
 h_\chi(E_a,L,\eta_a)=h_0(L)+a h_1(L)+O(a^2)
$$
in characteristic two, lifting the $p$-line uniquely. The coefficients are evaluated with the form's own scalars. $\Pi$ only changes the line and does not act on those scalars.

**Proposition (proved).** Take any $a$ in twice the integers of an unramified dyadic extension of degree a power of two, enlarged to contain $\mathbf F_4$ on reduction. For the projected formal-coordinate test of the point $(E_a,L)-\infty$ one has
$$
 b_\gamma(E_a,L)=
            \gamma^{-1}\big(h_1(\Pi L)+\overline{a/2}\,h_0(\Pi L)\big).
                                                               \tag{1}
$$
In particular at an actual deep source with $a\in4\mathbf Z_2$ only $h_1$ is needed. For any union of the line blocks one sums the right side over that union. The odd cuspidal multiplier does not change the formula. Thus the residual test on the deep disk can be performed purely on characteristic-two weight-one forms on first-order deformations. It uses neither a Jacobian formal logarithm algorithm nor a projection on its Mordell–Weil group.

**Proof.** Recall that $b_\gamma$ means the projected depth-one formal coordinate divided by two and paired on reduction with
$$
                f_\gamma=A h_\chi+\gamma^{-1} Vh_\chi .
$$
Here $V$ preserves $q$-coefficients. On sections it is the square of the form with inverse-Frobenius-transformed coefficients. In our frame this gives
$$
 Vh_\chi(E_a,L,\eta_a)=h_0(\Pi L)+a^2h_1(\Pi L)+O(a^4).
$$
Indeed the whole family, parameter and differential are defined over $\mathbf F_2$, and squaring after this coefficient change just applies geometric Frobenius to the input and squares the deformation parameter. The Hasse invariant evaluates to $a$. The Kodaira–Spencer identification sends $\eta_a^2$ to $c(a)\,da$, where $c(0)=1$ and $c(a)=1+O(a^3)$ modulo two. It is a unit by the nonzero deformation tangent, and the constant belongs to $\mathbf F_2$. For the higher-order assertion apply the isomorphism $(x,y)\mapsto(\zeta x,y)$ from $E_a$ to $E_{\zeta^{-1}a}$ with $\zeta^3=1$, under which $\eta$ acquires the factor $\zeta$. The scaling factors for the differential square and for $da$ agree. Consequently the constant and quadratic coefficients in the differential $f_\gamma$ on this disk are
$$
          \gamma^{-1} h_0(\Pi L),\qquad
                       h_1(L)+\gamma^{-1}h_1(\Pi L).             \tag{2}
$$
These are formulas on the framed disk also at a tame elliptic branch.

Put $b(L)=b_\gamma(E_0,L)$ in characteristic zero at $a=0$. Consider the $T_2$ correspondence there. All three quotient curves have invariant 54000. Over the algebraic closure the source is $y^2=x^3+1$, and the three kernels are conjugate under the cubic automorphism. Shifting the root $-1$ to zero gives coefficients $-3,3$ of the quadratic and linear terms. The quotient by $(0,0)$ has coefficients $6,-3$ by the elementary two-isogeny formula, hence invariant $256(36+9)^3/(9\cdot48)=54000$. Identify each special quotient with $E_*$ by requiring the quotient map on the special fiber to be $\Pi$. Thus the target line on every special quotient is $\Pi L$. In the framed deformation their parameters are
$$
                              t,\quad \zeta t,\quad \zeta^2t .
$$
The source order-three automorphism permutes the three two-kernels transitively and induces on the special targets its Frobenius conjugate, which acts by this cubic scaling on the deformation parameter. This argument concerns the target curves. The line on each is the étale lift of $\Pi L$ by the chosen special identification, independently of how the source automorphism acts on $L$. The invariant formula
$$
                       j(E_t)=t^3(t^3-24)^3/(t^3-27)
$$
gives $v_2(t)=1/3$ since $v_2(54000)=4$. Furthermore $t^3$ belongs to the base unramified quadratic field. Inertia permutes the three parameters and the special identifications are specified by $\Pi$. Its quotient by 2 reduces to 1. For example put $t^3=2z$. Division of the invariant formula by 16 gives $z^4=1$ on reduction.

We justify explicitly the formal trace at this fractional depth. In integral formal coordinates on the good Jacobian let $Z(a)$ be the Abel–Jacobi difference of the lift at $(a,\Pi L)$ and that at $(0,\Pi L)$. Under the formal group law
$$
                          Z(a)+Z(\zeta a)+Z(\zeta^2a)
$$
is an integral series in $a^3$ with zero constant term. Its coefficient vector at $a^3$ is three times the coefficient of degree three of the characteristic-zero formal logarithm of $Z(a)$. Indeed the logarithm linearizes the law, and the series of the sum has no terms below degree three. Pairing with any integral invariant differential identifies this vector with the quadratic coefficient of the pulled-back differential, by formal differentiation. This is a power-series identity at the origin. It does not replace a depth-one logarithm by its linear term. Evaluating the integral series at $t$, dividing coordinates by 2 and reducing leaves exactly this coefficient, since $t^3/2$ reduces to 1 and higher terms are multiples of 4. One may lift the testing differential arbitrarily to an integral invariant differential for the coefficient calculation.

Now apply $T_2$ to $(E_0,L)-\infty$. Its three terms have common center $(E_0,\Pi L)-\infty$ with odd multiplicity, and their differences give the preceding trace. The residual evaluation is Hecke-equivariant. Using (2) at $\Pi L$ gives
$$
          \gamma b(L)=b(\Pi L)+h_1(\Pi L)+\gamma^{-1}h_1(L).
$$
The two simultaneous equations for $L$ and $\Pi L$ have nonzero determinant $\gamma^2-1$, and their solution is $b(L)=\gamma^{-1}h_1(\Pi L)$. For $a\in2\mathcal O$ the change from the center is obtained by the first derivative of the Abel–Jacobi map, multiplied by the residue of $a/2$. The constant coefficient in (2) gives precisely the second term of (1).

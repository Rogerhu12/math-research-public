# Twice the induction precision for split Frobenius traces and the dyadic Tate period

Take a split Steinberg fundamental type as in [the dyadic quadratic refinement calculation](R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md), §1. The Eisenstein condition at the coefficient prime above $p$ is unnecessary here. Let $0<s\le1$ be the depth there of preservation of the quadratic form $XY$ in the $p$-inertia basis, and assume the permutation field is $K=\mathbf Q(\Pi)$, $\Pi=\sqrt{-2}$. Thus $p$ is inert there. Write $\Theta$ for the characteristic-zero ray character given by the primitive type, ordered to reduce to the first character on $G_K$ modulo depth $s$. It is trivial on rational residues. Its value at $(\Pi)$ is $-1$.

Write $v(2)=1$ and $\equiv_b$ for congruence to valuation at least $b$. Write $q$ for the local extension parameter in the pro-two completion of $\mathbf Q_2^\times$ tensored with the local coefficient ring, in compatible primitive bases of the torus and period lines. The quotient of the two linear functionals below does not depend on the allowed unit rescaling of $q$.

**Theorem.** One has
$$
              \frac{\log_2 q}{4\,\operatorname{ord}_2 q}
                                    \equiv_{2s} 2,                    \tag{1}
$$
where the logarithm kills two. In particular when $s=1$ the ratio with denominator $8\operatorname{ord}_2 q$ is integral and congruent to one modulo two. For every good prime $\ell\equiv1\bmod8$ choose a prime $(\alpha)$ above it in $K$. Then
$$
       a_\ell(f)\ \equiv_{2s}\
       \left(\frac{\Pi}{(\alpha)}\right)
               \left(\Theta(\alpha)+\Theta(\alpha)^{-1}\right).       \tag{2}
$$
For instance $a_{17}\equiv_{2s}-g_{17}$, where $g_{17}$ is the indicated ray sum, since $\alpha=3+2\Pi$ gives residue $7$ for $\Pi$, a nonsquare modulo $17$. A single parameter in (4) below simultaneously controls all good primes $\ell\equiv3\bmod8$.

## 1. The diagonal variation

Enlarge the valuation ring $S$ as necessary and write $I_b=\{x\in S:v(x)\ge b\}$. In the integral $p$-inertia basis, normalized so the toric vector is $z=(1,1)^t$, the representation on $G_K$ reduces to $\operatorname{diag}(\Theta,\Theta^{-1})$ modulo $I_s$ by §1 of the cited argument. In particular the two off-diagonal entries are in $I_s$. Define
$$
                    a(x)=\rho_{11}(x)/\Theta(x)-1
                              \quad\text{in }I_s/I_{2s}
                 \qquad (x\in G_K).
$$
This is an additive character, by matrix multiplication. The coefficient module is killed by two because $s\le1$. It is unramified away from two: at $p$ the diagonal character on inertia is exactly $\Theta$, and elsewhere outside two this follows by good reduction. A Frobenius at $p$ is anti-diagonal, so the other diagonal variation equals the conjugate $a^\sigma$. The determinant gives
$$
                      a+a^\sigma=2[-1],
$$
where $[r]$ denotes the quadratic character of a squareclass and $2$ on the right denotes its image in $I_s/I_{2s}$. Indeed $\chi_{\rm cyc}-1$ is $2[-1]$ modulo four. As $K$ has class number one, the allowed squareclasses have basis $-1,\Pi$. Conjugation sends $\Pi$ to $-\Pi$. Hence
$$
                          a=2[\Pi]+A[-1],\qquad A\in I_s/I_{2s}.     \tag{3}
$$
With $H=\Theta(\alpha)$ and $x$ a Frobenius of $(\alpha)$ above a good split prime, this yields
$$
 a_\ell(f)\equiv_{2s}
 (H+H^{-1})(1+2[\Pi](x)+A[-1](x))+2H^{-1}[-1](x).                    \tag{4}
$$
This proves (2), since $1+2$ and $-1$ agree modulo four and $[-1](x)=0$ in (2).

## 2. Reading the period

Write the split Steinberg matrices in the basis $(z,e_2)$ as
$$
          \begin{pmatrix}\chi_{\rm cyc}&k\\0&1\end{pmatrix}.
$$
Thus in the original inertia basis $\rho_{11}=\chi_{\rm cyc}-k$. On the dyadic subgroup of $G_K$, $\Theta$ is unramified with Frobenius value $-1$, so $\Theta-1\equiv_{2s}2[5]$ since $5$ represents the unramified quadratic character there. Equations (3) and the diagonal identity give, on this subgroup,
$$
             k\equiv_{2s}2[\Pi]+(2+A)[-1]+2[5].                     \tag{5}
$$
Retaining the unramified term here is essential.

Over the full dyadic group $k$ reduces modulo $I_s$ to $[-2]$: the diagonal subgroup acts trivially and the other coset exchanges the two lines while fixing $z$. By Kummer theory the class $q$ of $k$ therefore has the expression, in additive notation for the completed multiplicative group,
$$
           q=c_0(-2)+c_1(-1)+c_5(5),\qquad
                 c_0\equiv_s1,\quad c_1,c_5\equiv_s0.
$$
In fact $-2,5$ generate the two free directions and $-1$ generates the order-two direction. The congruences read off these three squareclasses after tensoring with $S/I_s$. This computation can be made after the basis normalization in $S$ since changes of the two primitive line generators only multiply the extension parameter by a unit. A representative for $c_1$ is understood modulo two.

Restrict the Kummer cocycles to $K_2$. For $-2$ choose compatible roots beginning with $\Pi$, so the restricted cocycle is twice the Kummer cocycle of $\Pi$. The other terms with coefficients in $I_s$ need only their squareclass values since $s+1\ge2s$. A change between the resulting cocycle and $k$ contributes a coboundary, hence a multiple of $2[-1]$ modulo $I_{2s}$. Consequently
$$
              k\equiv_{2s}2[\Pi]+c_5[5]+c'[-1].
$$
Here $2c_0\equiv_{2s}2$. The restrictions of $[-1],[5]$ are independent since the kernel on rational squareclasses is generated by $-2$. Comparing with (5) gives $c_5\equiv_{2s}2$. Since $\operatorname{ord}_2 q=c_0$ is a unit and $\log_2(5)/4\equiv1\bmod 2$, this proves (1).

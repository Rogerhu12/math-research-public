# An explicit crystalline correction on the dual Gross lattice

Keep all assumptions and notation of [the simultaneous theta vanishing theorem](R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings.md), including $p>37$. Section and formula references up to (12) are to that proof. We compute its unique class for any $f\in S_{p-1}$. For a form in the inert first-lift kernel the dual series evaluated with the formula below therefore vanishes.

**Proposition (proved).** Here are coordinates in which the Hecke projection in the simultaneous theta theorem can be omitted. For $f$ let $g_f\in S_{p+3}$ at level one be the unique form satisfying
$$
                     g_f(x^\varphi)=\beta_x^2 f(x)                 \tag{13}
$$
at every framed supersingular curve, where $\varphi$ acts on the curve and frame only. The scaling characters agree since $p(p+3)\equiv2(p+1)+(p-1)\bmod p^2-1$. Existence and uniqueness follow from the interpolation for $S_{p+3}$ in [the complementary bracket theorem, §1](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md). At supersingular elliptic classes both sides vanish by weight.

Take crystalline cohomology over $W(\mathbf F_{p^2})$ for the scalar-Frobenius model, with its semilinear Frobenius $\mathcal F$. Thus $\mathcal F^2=\sigma p$ for a sign $\sigma$. Its reduction has image the line of $\omega$. Indeed the determinant has valuation one, the Hodge line is killed on reduction by relative Frobenius and the square vanishes there. Choose a lift $\widetilde\eta$ of $\eta$ and set $\widetilde\omega=\mathcal F\widetilde\eta/\lambda$ for a unit $\lambda$ making the reduction equal to $\omega$. In this basis put
$$
                 \widetilde\kappa_x=\frac{\sigma}{\lambda\lambda^\varphi},
                      \qquad \kappa_x=\overline{\widetilde\kappa_x}.
$$
Commuting with $\mathcal F$ and using trace zero gives the exact pullback matrix
$$
        \begin{pmatrix}
             \tilde t&\tilde b\\
             p\widetilde\kappa_x\tilde b^\varphi&-\tilde t
        \end{pmatrix},\qquad \tilde t^\varphi=-\tilde t .          \tag{14}
$$
The linear forms $\tilde t,\tilde b,\tilde b^\varphi$ are an integral basis of the linear coordinates after unramified extension by §1. Thus $N=-\tilde t^2-p\widetilde\kappa_x\tilde b\tilde b^\varphi$, and on the dual lattice we use the same matrix with $\tilde b$ replaced throughout by $\tilde b/p$. In formulas for dual elements, $t,b$ refer to the reductions of the integral coordinates $\tilde t,\tilde b$ in this latter convention.

In these coordinates the dual series in the theorem has coefficient polynomial modulo $p$
$$
    \boxed{\quad
     -\frac{f(x)}{2\beta_x}tb
     -\frac{\kappa_x\partial f(x)}{2\beta_x}bb^\varphi
     -\frac{\kappa_x(\partial g_f)(x^\varphi)}{6\beta_x^3}b^2 .
          \quad}                                                    \tag{15}
$$
Thus one may insert (15) in the second sum of (2), in place of $pQ_x(v)$.

For verification, write
$$
    A_x=\partial f(x)/\beta_x,\qquad F_x=-f(x)/(2\beta_x),\qquad
    P_x=-\kappa_x(\partial g_f)(x^\varphi)/(6\beta_x^3).
$$
An integral lift realizing (3) and (15) is obtained from the polynomial
$$
     \widetilde A_x(\tilde t^2-p\widetilde\kappa_x\tilde b\tilde b^\varphi/2)
       +\widetilde F_x\tilde t\tilde b+p\widetilde P_x\tilde b^2
$$
on the original lattice, with arbitrary integral coefficient lifts. It is harmonic by the displayed norm formula. One can average over automorphisms since both residual formulas are invariant. Indeed under short-frame scaling by $u$, $b$ has weight two and $\kappa_x$ has weight $-2(p+1)$, by taking compatible diagonal lifts of the basis change. The coefficient $P_x$ then has weight $-4$ modulo $p^2-1$. Changing the chosen crystalline lifts of the same basis has no effect. The change matrix is the identity modulo $p$ and its lower left entry is divisible by $p^2$, since $\mathcal F$ maps the entire crystal into the Hodge line modulo $p$ and the first basis vector is obtained from the second by $\mathcal F$ up to a unit. This proves invariance even for the diagonal coordinate of a dual element. Ordinary and dual coefficient polynomials together determine the class modulo $pI$: if the first is zero then $Q=pQ'$ for $Q'\in\mathcal H$, and zero of the second says precisely that $Q'$ vanishes on the plane modulo $p$.

For a normalized quotient $\phi:x\to y$ of degree $\ell$ put $u=b_C$. Its crystalline pullback has first row $(1,-u)$ and second row $(0,\ell)$ modulo $p$, with lower left entry $p d$ integrally. Transport of (14) for ordinary arguments gives (5). Comparing the lower left entries divided by $p$ gives
$$
    \kappa_y(\ell b^\varphi+2u^\varphi t)
                       =(\kappa_x b^\varphi-2dt)/\ell .
$$
Thus $\kappa_y=\kappa_x/\ell^2$ and $d\equiv-\kappa_x u^\varphi/\ell$ modulo $p$. Transport of a dual argument therefore gives
$$
            b_y=\ell b,\qquad
            t_y=t+\kappa_x(u b^\varphi-u^\varphi b)/\ell .          \tag{16}
$$
Indeed in conjugation by the inverse pullback matrix the upper right entry $\tilde b/p$ contributes $d b$ to the new diagonal.

Let $f'=\ell T_\ell f$. Equation (13) gives the modular identity
$$
                    \sum_C (g_f)_{C^\varphi}=\ell^2 g_{f'}
$$
on the conjugate source, by evaluation and interpolation, since $\beta_y=\ell\beta_x$. Its differentiated quotient formula yields
$$
   \sum_C (\partial g_f)(y^\varphi)
       =\ell^3 (\partial g_{f'})(x^\varphi)
                      +3\ell^2\beta_x^2\sum_C u^\varphi f(y).
$$
Consequently
$$
   A_x(f')=\sum_C(A_y-2uF_y),\qquad
   F_x(f')=\ell\sum_C F_y,\qquad
   P_x(f')=\ell^2\sum_C P_y-\kappa_x\sum_C u^\varphi F_y .
$$
These are exactly the three transformation rules in (15) upon using (16). The two residual polynomials thus give a Hecke-equivariant family with action $\ell T_\ell$. By the uniqueness proved in §2 this is the prescribed class, establishing (15).

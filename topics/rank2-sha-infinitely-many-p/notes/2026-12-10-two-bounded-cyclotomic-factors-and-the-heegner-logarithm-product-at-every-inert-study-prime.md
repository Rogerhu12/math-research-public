# Two bounded cyclotomic factors and the Heegner logarithm product at every inert study prime

Use the original $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and the fixed $\pi,\xi,\eta,G$ of [the ordinary cyclotomic comparison](2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md). Thus $\xi$ has order $89^b$, $\eta^2=\xi$, $\pi=\mathrm{AI}(\psi\eta)$ and $G$ has order $89^j$ with $1\le j<b$. For $\chi\in\widehat G$ the two weight-two constituents of the primitive product are
$$
                   f=f_{\xi\chi},\qquad g=f_{\chi^{-1}},
       \qquad f_\theta=\mathrm{AI}_{K/\mathbf Q}(\psi\theta).
$$
Take any good inert study prime $p>5$ outside the fixed conductors and $89$. Both forms have $a_p=0$, trivial nebentypus and roots $\alpha,-\alpha$ with $\alpha^2=-p$. Their Hecke fields are unramified at $p$, including when $p$ splits into several primes in the Hecke field. Fix one coefficient embedding, a modular-symbol normalization and a topological generator $\gamma$ of the cyclotomic $\mathbf Z_p$-extension, identified with its cyclotomic value in $1+p\mathbf Z_p$. Set $1+T=\gamma^{s-1}$. A prime on a function of $s$ denotes the $s$ derivative, and $[T^n]$ uses the indicated group coordinate.

Use Pollack's weight-two bounded functions $L_h^+(T),L_h^-(T)$ attached to any one of these forms $h$, always on the trivial Teichmüller component. Define the **same bounded combination for both constituents**
$$
            J_h(T)=2L_h^+(T)+(1-p)L_h^-(T),\qquad U_h(T)=J_h(T)/T .
                                                                    \tag{1}
$$
Then $U_h$ is bounded, including for the rank-zero reference. For every $\chi\ne1$ both $U_f(0)$ and $U_g(0)$ are nonzero. Their product has an exact Heegner logarithm formula
$$
 U_f(0)U_g(0)=
 \frac{(p+1)^4}{(\log_p\gamma)^2}
 \prod_{h\in\{f,g\}}
 \frac{c_{P_h}\,\lambda_h(P_h)^2}{[\omega_h,\varphi\omega_h]}
 \ne 0.                                                            \tag{2}
$$
Here $\lambda_h$ is the actual logarithm belonging to the $h$-differential, $\varphi$ is the crystalline Frobenius in the normalization of the formula below, and $P_h,c_{P_h}$ use the corresponding Gross–Zagier normalization. The right side is in the unramified coefficient field, without adjoining $\sqrt{-p}$. The expression has one factor for each occurrence of a constituent.

For $\chi=1$ write $V_\xi=L(f_\xi,1)/\Omega_{f_\xi}^+$ in the same central interpolation normalization. Then
$$
             U_{f_\xi}(0)=\frac{(p-1)^2}{p+1}V_\xi\ne0,
                    \qquad U_E(0)=0.                               \tag{3}
$$
Thus the group-ring element with Fourier values $U_f(0)U_g(0)$ has kernel precisely the trivial line and has rank $|G|-1$. More generally the **whole** trivial-character series $U_{f_\xi}(T)U_E(T)$ is a unit times $U_E(T)$ in the local analytic ring at $T=0$. This precise unit is supplied by the rank-zero original factor; the formulas do not assert an integral unit at primes dividing $V_\xi$.

## The two refinements and the universal zero

Write $L_{h,a}=L_{p,a}(h,s)$ for the cyclotomic function of the individual refinement $a\in\{\alpha,-\alpha\}$. In the normalization of [Pollack, Lemma 4.1, Corollary 4.3 and Theorem 5.1](https://math.bu.edu/people/rpollack/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf),
$$
      L_{h,a}=l_+L_h^+ + a l_- L_h^-,
    \quad l_\pm(0)=1/p,\quad
      l_+(T)l_-(T)=\frac{\log_p(1+T)}{p^2 T}.                       \tag{4}
$$
The plus product uses the even positive indices of the normalized cyclotomic polynomials $\Phi_{p^n}(1+T)/p$ and the minus product uses the odd indices. Each starts with an extra $1/p$. The bounded functions have coefficients in the completed Hecke field after clearing the period normalization. The nontrivial automorphism of the ramified quadratic coefficient extension sends $L_{h,\alpha}$ to $L_{h,-\alpha}$, while fixing both bounded functions.

Put $u_a=(1-a^{-1})^{-2}$ and form
$$
  D_h(s)=\frac{u_\alpha L_{h,\alpha}-u_{-\alpha}L_{h,-\alpha}}{-2\alpha}
    =\frac{p}{(p+1)^2}
           \big(2l_+L_h^+ +(1-p)l_-L_h^-\big).                     \tag{5}
$$
The second equality follows from $\alpha^2=-p$. At the central character $u_aL_{h,a}(1)=V_h=L(h,1)/\Omega_h^+$ for both choices of $a$. These equalities imply
$$
          D_h(1)=0,\qquad L_h^+(0)=(p-1)V_h,\qquad L_h^-(0)=2V_h .
                                                                    \tag{6}
$$
In particular $J_h(0)=0$, proving boundedness of the quotient in (1). At every central zero of $h$, the two signed constant terms in (6) vanish separately, and
$$
                 [T]J_h=\frac{(p+1)^2}{\log_p\gamma}D_h'(1).
                                                                    \tag{7}
$$

For a positive sign form $h$ on the even component the functional equation of each finite-slope cyclotomic function is $L_{h,a}(1+s)=v(s)L_{h,a}(1-s)$, where $v(0)=1$ and the conductor character factor $v$ is the same for the two refinements. This is the usual modular-symbol functional equation (see Pollack, loc. cit., §5.3 for its use); it also follows by comparing both sides at characters of positive conductor using the complex functional equation and Gauss sums, then using uniqueness in growth $1/2<1$. Hence $D_h'(1)=0$ by $D_h(1)=0$. Taking the derivative in (5) must include the two half-logarithms if $V_h\ne0$. In the $T$ coordinate their logarithmic derivatives at zero are
$$
 \frac{l_+'(0)}{l_+(0)}=
 \frac{p-1}{2}\sum_{k\ge1}p^{2k-1}=-\frac{p}{2(p+1)},
 \qquad
 \frac{l_-'(0)}{l_-(0)}=
 \frac{p-1}{2}\sum_{k\ge1}p^{2k-2}=-\frac{1}{2(p+1)} .
$$
Indeed the first derivative of each normalized cyclotomic polynomial is $(p-1)p^{n-1}/2$, and the products converge on closed subdiscs. Substituting (6) into $[T]D_h=0$ now gives $[T]J_h=(p-1)^2V_h/(p+1)$, including zero when $V_h=0$. The positive signs of $f_\xi$ and $E$, their respective central nonvanishing and vanishing, give (3).

## The nontrivial angular characters

For $\chi\ne1$ the [fixed three-conductor theorem, (1) and (8)](2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md) gives exact analytic rank one for both $f,g$. For each $h$ the [nonordinary $p$-adic Gross–Zagier formula of Burungale–Kobayashi–Ota, Appendix A, Theorem A.6 and Corollaries A.3–A.4](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34) states in these normalizations
$$
       D'_h(1)=c_{P_h}\,\frac{\lambda_h(P_h)^2}
                                     {[\omega_h,\varphi\omega_h]}.
                                                                    \tag{8}
$$
Here $c_{P_h}\ne0$, and $P_h$ is a nontorsion Heegner point in the modular abelian variety's rational $h$-component. The de Rham denominator is nonzero by the supersingular calculation in their Corollary A.4. The logarithm component is nonzero for every embedding. One may also see this directly for a rational Heegner generator: in the rational modular variety $A_h$ its Galois-invariant cyclic subgroup has Zariski closure with connected component defined over $\mathbf Q$. By $\mathbf Q$-simplicity that closure is $A_h$. The algebraic-point analytic subgroup theorem over $\mathbf C_p$ excludes any nonzero algebraic differential annihilating the logarithm of this point; the subgroup it supplies would contain a positive multiple and hence the Zariski closure. An algebraic $h$-eigenprojection on the rank-one Hecke line multiplies the corresponding logarithm by a nonzero coefficient. This also follows by identifying the factor with the exact-order orbit in the restriction of scalars as in the ordinary comparison. Equations (7) and (8) give (2).

For clarity, every individual half-slope derivative $L_{p,\alpha}'(h,1)$ and $L_{p,-\alpha}'(h,1)$ is nonzero here. If either were zero, the ramified coefficient conjugation would give zero for the other, contradicting (8). Consequently all four products $L_{f,a}L_{g,b}$ with $a,b=\pm\alpha$ have exact order two. The four Euler-normalized second derivatives satisfy
$$
 \frac{1}{2(-2\alpha)^2}
   \sum_{\epsilon,\epsilon'=\pm1}\epsilon\epsilon'\,
    u_{\epsilon\alpha}u_{\epsilon'\alpha}
      (L_{f,\epsilon\alpha}L_{g,\epsilon'\alpha})''(1)
       =D'_f(1)D'_g(1).
                                                                    \tag{9}
$$
The cyclic convolution on $G$ defined by the Fourier coefficients (2)–(3) is therefore invertible on the augmentation ideal and zero on the trivial line. Its product over coefficient conjugates descends to $\mathbf Q_p[G]$ with the same kernel, as all conjugates permute nontrivial characters. Equations (1)–(3) describe the actual series before this coefficient descent as well.

There is a distinction about finite-character interpolation at this prime. The unnormalized same-root products $L_{f,\alpha}L_{g,\alpha}$ and $L_{f,-\alpha}L_{g,-\alpha}$ agree at **every nontrivial finite cyclotomic character**, since their two unit-normalization denominators there are $\alpha^{2n}=(-\alpha)^{2n}$ for conductor $p^n$. In the open disc their precise difference, by (4), is
$$
  2\alpha\,\frac{\log_p(1+T)}{p^2T}
     \big(L_f^+L_g^-+L_f^-L_g^+\big).                               \tag{10}
$$
The product growth is critical for weight two. Thus the four Hessians in (9) use the canonically specified individual finite-slope modular-symbol functions. Identifying two order-one distributions from agreement of their finite nontrivial values would discard the term (10). The signed functions and logarithms in this proof are cyclotomic. To infer nonvanishing of the original supersingular anticyclotomic Rubin coefficient, or finiteness of the original usual $p$-primary group for infinitely many primes, requires a further comparison in the trivial character.

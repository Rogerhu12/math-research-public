# Integral recovery of both cyclotomic signs and the formal reductions of the fixed Heegner points

Take $E:y^2=x^3+225$ and the [fixed Rankin product](2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md). Write $G$ for its fixed group of order $89^j$ and $h=f_{\xi\chi}, f_{\chi^{-1}}$ for its actual weight-two constituents as $\chi$ varies in $\widehat G$. Throughout $p>5$ is inert in $\mathbf Q(\sqrt{-3})$, prime to all fixed levels and to $89$. Write $L$ for the unramified $p$-adic coefficient field in which the indicated Hecke and angular embeddings live, $\Lambda=\mathcal O_L[[T]]$, $1+T=\gamma^{s-1}$ for a topological generator $\gamma\in1+p\mathbf Z_p$. Enlarge $L$ by an unramified extension as necessary. We work on the trivial cyclotomic Teichmüller branch. Use the actual signed functions of each constituent with one common modular-symbol normalization. The [inert comparison](2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md), (1)–(8), gives
$$
 L_{h,\alpha}=l_+L_h^+ +\alpha l_-L_h^-,\qquad
 \alpha^2=-p,\quad l_\pm(0)=p^{-1},\qquad
 U_h=\frac{2L_h^++(1-p)L_h^-}{T}.
$$
In particular $U_h$ is bounded. We give integral operators recovering both signed functions from this one series. We then compute the loss at every nontrivial angular character in terms of the first formal neighborhoods of fixed rational Heegner points.

## Inverting the reflected pair over the Iwasawa algebra

Let $\iota T=(1+T)^{-1}-1$. Use the central modular-symbol functional equation in the form $L_{h,\alpha}(\iota T)=v_h(T)L_{h,\alpha}(T)$, for each of $\alpha,-\alpha$. Here $v_h(0)=\epsilon_h$ is the complex sign. The conductor factor is a power of $1+T$ with exponent in $\mathbf Z_p$, times the fixed sign, so $v_h\in\Lambda^\times$ and $v_h(\iota T)v_h(T)=1$. This is the individual cyclotomic functional equation recalled in the inert comparison, with the orientation fixing $v_h$ by this identity. It follows either from the Fricke action on the modular symbol or from the primitive-character functional equation and uniqueness at distribution order $1/2<1$.

In [Pollack's normalization, §§4–5](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf), the even and odd positive factors in the two products $l_\pm$ satisfy
$$
 \frac{l_\pm(\iota T)}{l_\pm(T)}=(1+T)^{s_\pm},\qquad
 s_+=\frac p{p+1},\qquad s_-=\frac1{p+1}.
$$
Indeed $\Phi_{p^n}(X^{-1})=X^{-\varphi(p^n)}\Phi_{p^n}(X)$ and the sums of $-\varphi(p^n)$ over the positive even and odd indices, respectively, converge to these exponents in $\mathbf Z_p$. Comparing the two refinements now gives $L_h^\pm(\iota T)=v_h(T) r_\pm(T)L_h^\pm(T)$, with $r_\pm=(1+T)^{-s_\pm}$. Put
$$
 d(T)=\frac{r_-(T)-r_+(T)}T,\qquad
 B_h(T)=v_h(T)^{-1}\frac{\iota T}T\,U_h(\iota T).
$$
The constant $d(0)=(p-1)/(p+1)$ is a unit. The original combination and its reflection form a two by two system. Cancelling their common factor $T$ gives
$$
 L_h^+=\frac{r_-U_h-B_h}{2d(T)},\qquad
 L_h^-=\frac{B_h-r_+U_h}{(1-p)d(T)}.                               \tag{1}
$$
All operators on the right preserve $\Lambda$. In particular they preserve the same scalar multiple of $\Lambda$ if the chosen periods require denominators. The coefficient of degree $n$ in each signed function uses only the coefficients of degrees at most $n$ of $U_h$. In reverse, computing $U_h$ through degree $n$ from both signed functions uses their coefficients through degree $n+1$. On integral representatives the equality of ideals is
$$
        (L_h^+,L_h^-)=(T U_h,\ r_- U_h-B_h).                         \tag{2}
$$
The difference of the two numerators in (1), with their indicated signs, adds to $Td(T)U_h$. This proves (2), including its integrality.

Write $m_h=\operatorname{ord}_T U_h$, and $r_h=\operatorname{ord}_T L_{h,\alpha}$. For these forms the zeros have finite order, by nonvanishing of sufficiently highly ramified complex cyclotomic twists and the finite-character interpolation formula (also see Pollack, §§3–5, above). Alternatively the following order calculation applies to any nonzero individual function in the indicated class. The two conjugate nonzero refinements have the same order. This order equals $\min(\operatorname{ord}_T L_h^+,\operatorname{ord}_T L_h^-)$: at the lower order the two leading terms belong to $L$ and $\alpha L$, respectively, since $l_\pm(0)=p^{-1}$ and $\alpha\notin L$. Hence (1) and the definition of $U_h$ give
$$
        m_h\le r_h\le m_h+1,\qquad (-1)^{r_h}=\epsilon_h.             \tag{3}
$$
The parity follows by taking the leading coefficient in the individual functional equation. Thus the pair of signed data is recovered even in the case where the linear combination in the definition of $U_h$ cancels its leading terms.

## The unramified coefficient of a fixed rational Heegner point

For a rank-one constituent $h$ let $A_h/\mathbf Q$ be its fixed modular abelian variety, $M$ the coefficient field and $Z$ a rational point generating its Mordell–Weil space over $M$. Let $Z_h$ denote its projection to the marked $h$-line in $A_h(\mathbf Q)\otimes_{\mathbf Z}\overline{\mathbf Q}$. All choices here are made in characteristic zero, with fixed coefficients. Write $\omega_h$ for the fixed eigen-differential, $\lambda_h$ for its abelian logarithm and $[\ ,\ ]$ for the alternating pairing of the de Rham realization $M_h$ used in [Burungale–Kobayashi–Ota, Appendix A](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34). Here the crystalline $\varphi$ has characteristic polynomial $X^2+p$. This uses $M_h$ directly, before the Tate twist in their Appendix B.

By Theorem A.6 of that paper and (7) of the inert comparison,
$$
 U_h(0)=\frac{ c_{Z_h}\lambda_h([p+1] Z_h)^2}
                  {(\log_p\gamma)[\omega_h,\varphi\omega_h]}.         \tag{4}
$$
To justify the fixed point as $p$ varies, choose once and for all an algebraic period normalization of the modular symbols and the differential. The rank-one eigenspace is generated by $Z_h$, so an auxiliary projected Heegner point $P$ in that theorem equals $b Z_h$ for some nonzero algebraic Hecke scalar. Its algebraic constant has the prescription $c_P=L'(h,1)/(\Omega_h\langle P,P\rangle_\infty)$. The Néron–Tate pairing on this eigenspace is its bilinear scalar extension. Consequently $c_P\lambda_h(P)^2=c_{Z_h}\lambda_h(Z_h)^2$ with $c_{Z_h}=c_P b^2$ fixed, algebraic and nonzero. This argument uses the fixed eigenspace even when the auxiliary quadratic field producing $P$ varies. Equation (4) absorbs the factor $(p+1)^2$ using linearity of the logarithm.

Remove the finitely many primes dividing the levels, isogenies, discriminants of coefficient orders, denominators of the projectors and the fixed polarizations, differentials or constants. In the integral rank-two de Rham summand, choose a basis $\omega_h,\eta$ with $[\omega_h,\eta]$ a unit. Such a basis exists after the fixed exclusions: the de Rham lattice and pairing come from the fixed abelian variety with its polarization, the Hecke idempotent splits at every unramified localization and $\omega_h$ spans the filtration as a primitive vector there. The good reduction strongly divisible lattice has $\varphi\omega_h\in pD$. This is the lattice used in the proof of Corollary A.4 of Burungale–Kobayashi–Ota. Relative to the indicated basis, trace zero and determinant $p$ give
$$
 \varphi=\begin{pmatrix}pa&c\\pb&-pa\end{pmatrix},\qquad
                   -pa^2-bc=1.
$$
Here crystalline Frobenius is linear on the coefficient factor because the base variety is over $\mathbf Q_p$. It follows that $b$ is a unit and $[\omega_h,\varphi\omega_h]/p=b[\omega_h,\eta]$ is a unit.

On the reduction of $A_h$ the square of arithmetic Frobenius is $[-p]$. Indeed each Hecke summand of a prime-to-$p$ Tate module satisfies $X^2+p$, and together they exhaust that Tate module. Faithfulness of its endomorphism representation gives the claimed identity. Thus $[p+1]Z$ reduces to zero, and its integral formal logarithm belongs to $p\operatorname{Lie}A_h(\mathbf Z_p)$ for the above good primes. Applying the integral eigenprojection and differential gives
$$
  e_{h,p}=\frac{\lambda_h([p+1]Z_h)}p\in\mathcal O_L,\qquad
  U_h(0)=u_{h,p} e_{h,p}^2,\qquad
  u_{h,p}=c_{Z_h}\left(\frac{\log_p\gamma}{p}\right)^{-1}
                   \left(\frac{[\omega_h,\varphi\omega_h]}p\right)^{-1}
                   \in\mathcal O_L^\times .                         \tag{5}
$$
The element $e_{h,p}$ is nonzero. For example the nonvanishing of its marked logarithm follows from the algebraic-point analytic subgroup theorem and the Zariski density of a rational generator in the $\mathbf Q$-simple factor, as in the inert comparison. Reduction of $e_{h,p}$ modulo $p$ is the corresponding tangent coordinate of $[p+1]Z$ in the first formal quotient modulo $p^2$. Formula (5) permits a positive valuation for that coordinate and gives its whole valuation loss exactly.

## The primitive group determinant and the usual Selmer group

In one common splitting coefficient field let
$$
 \mathscr D(T)=\prod_{\chi\in\widehat G}
                  U_{f_{\xi\chi}}(T) U_{f_{\chi^{-1}}}(T).
$$
This is the determinant of the corresponding Fourier-diagonal multiplication operator on the regular representation of the fixed angular group. The trivial product contributes $U_{f_\xi}U_E$. The positive rank-zero reference satisfies $U_{f_\xi}(0)=(p-1)^2 V_\xi/(p+1)$ with fixed algebraic $V_\xi\ne0$ in the chosen period units. The other factors have constants given by (4), all nonzero. Hence $\mathscr D/U_E$ is an analytic unit at zero and, outside a fixed finite set of inert primes,
$$
 v_p\big((\mathscr D/U_E)(0)\big)
    =2\sum_{\chi\ne1}
         \big(v_p(e_{f_{\xi\chi},p})+v_p(e_{f_{\chi^{-1}},p})\big).   \tag{6}
$$
Each factor and angular embedding is counted with its actual multiplicity. This computes the whole constant multiplier of the trivial line in valuation for the split-coefficient determinant. A further field norm would sum these valuations over the coefficient embeddings.

Since the complex sign of $E$ is positive and $U_E(0)=0$, (3) gives
$$
 \operatorname{ord}_{s=1}L_{p,\alpha}(E,s)=2
  \quad\Longleftrightarrow\quad
         ([T]\mathscr D,[T^2]\mathscr D)\ne(0,0).                     \tag{7}
$$
The left side implies that the usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. In fact [Pollack–Rubin, Theorem 7.3 and Lemma 8.3](https://arxiv.org/pdf/math/0509604) identify the characteristic ideals of the two signed cyclotomic Selmer duals with $(L_E^\pm)$ and identify the bottom invariants with the actual usual Selmer group. Localization at $(T)$ gives for either sign
$$
 \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
                    \le \operatorname{ord}_T L_E^\pm.
$$
This is the inequality between the dimension of a module's residue space and its length over the discrete valuation ring at $(T)$. Taking the smaller of the two orders and using (7) and the two independent rational points proves the assertion by the Kummer exact sequence. Equations (1) and (6) keep the complete signed functions and their arithmetic multipliers. They do not prove that the two target coefficients in (7) are nonzero for infinitely many study primes.

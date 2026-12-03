# R21 — One residue of the two original Robert functions for every mod-p coefficient of their local Iwasawa–Tate pairing through degree six

**已证明的中间结论。** 本文给出原配对低阶系数的精确公式；无穷研究素数上的非消失仍未证明。

Use the physical units, original characters, sign and notation of [R20, the joint local Tate pairing](R20-joint-local-tate-pairing-of-the-two-original-robert-units.md), commit ae5d6d4883df351b9574925e21040c19eab80a2d. Here $q=p^2$, $k=\mathbf F_q$, $E:y^2=x^3-x$, $Y=-\bar\lambda x/y$, $T_0=(0,0)$. The map $Y:E\to\mathbf P^1$ is the quotient by $P\mapsto T_0-P$. Each original $R_d$ is a rational function of $Y$, with $R_d(O)=1$, $R_d(-P)=R_d(P)^{-1}$, and $R_d(P+T_0)=R_d(P)^{-1}$. We exclude finitely many primes affecting the fixed markings, integral models and rank comparisons. The marked $Y$-coordinates of both divisors are units, pairwise disjoint between the two divisors. Torsion of order prime to $p$ lies in finite unramified extensions of $\Phi$. On such torsion the arithmetic unramified Frobenius $\sigma$ over $\Phi$ is $[-p]$, by injectivity of reduction and the exact $q$-Frobenius on the supersingular special fiber.

Choose the integral strict Lubin–Tate parameter $w$ on $E$ with $[-p]w=-pw+w^q$; take $w_1=w(P_1)$, so $w_1^{q-1}=p$, and keep the same $\zeta_p$ as in the finite pairing. Then $w_1^{p+1}$ is a uniformizer of $\Phi(\mu_p)$ as the kernel of the norm character on $\Delta$ is $\mu_{p+1}$. Define
$
 \kappa_p=\overline{w_1^{p+1}/(\zeta_p-1)}\in k^\times,\qquad
 B(Y)=\kappa_p(p+1)[w^{p+1}]\log(1-Y(w)/Y)\pmod p,                            \tag{1}
$
where $Y(w)$ is the $Y$-coordinate on the formal disk and the independent capital $Y$ in the denominator denotes the rational variable on the quotient line. This is a polynomial in $1/Y$ of degree at most $p+1$. Indeed it is the coefficient divided by $p+1$ of the integral product over $\mu_{p+1}$ as shown below, with the factor $\kappa_p$ retained. Equivalently $Y(w)$ is odd and the only potentially nonintegral denominator $p$ in degree $p+1$ gives zero. The polynomial is even by the same oddness. Define a rational function of the special fiber
$
 K(P)=\overline{\frac{R_a([-p]P)/R_a(P)^q-1}{p}},\qquad H(P)=K(P)B(Y(P))^{q^2}. \tag{2}
$
The quotient is integral at the generic point of the special fiber because $[-p]$ there equals $q$-Frobenius and the coefficients reduce to $k$. Its only possible poles are in the fixed support $S_a=\mathrm{supp}(\operatorname{div}R_a)$, and each pole has order $\le Cq$ with fixed $C$. Locally clear the numerator and denominator of $R_a$ by relatively prime integral equations of the horizontal zero and pole divisors on the smooth model; their disjoint reductions remain reduced at distinct markings up to their fixed multiplicities. In the ratio in (2) the denominator can be taken to be the pulled-back pole equation times the $q$th power of the zero equation, with a local unit. Its reduction has order at most $q$ times the relevant fixed multiplicity at its support because $[-p]$ reduces to Frobenius. The cleared numerator of the difference is zero mod $p$ and may be divided by $p$ in the integral local ring. This proves the bound, including after extending unramified to separate the markings. One also has $dK=-f_a^q\omega$, $f_a=d\log R_a/\omega$, by differentiating the integral expression before reduction. Under $T_0$-translation, $K$ changes sign.

Let $M$ be an even common multiple of the two marking orders. Choose two elements $\alpha_1,\alpha_2\in\mathbf Z[i]$ congruent to one modulo $M$, representing mod $p^2$ the chosen principal generators $\gamma_1,\gamma_2$ of $\Gamma$. For $\delta\in\Delta$ choose $\alpha_\delta\equiv1\bmod M$ and $\alpha_\delta\equiv\delta\bmod p^2$. All exist by CRT. For $I=(i_1,i_2)$ with $i_1+i_2\le6$ define, on rational differentials of the special fiber,
$
 A_{I,\delta}\eta=
 \sum_{j_1,j_2=0}^{p-1}\binom{j_1}{i_1}\binom{j_2}{i_2}
 [\alpha_\delta\alpha_1^{j_1}\alpha_2^{j_2}]^*\eta.                           \tag{3}
$
In this statement $I$ labels a **multi-index**, while the augmentation ideal in the preceding result was denoted by the same letter. Put $\eta_b=d\log R_b$ in good reduction. Then the coefficient of $([\gamma_1]-1)^{i_1}([\gamma_2]-1)^{i_2}$ in the actual pairing, reduced modulo $p$, is
$
 \boxed{\quad
 -|\Delta|^{-2}\sum_{\delta\in\Delta}\bar\delta^{-p}
       \operatorname{Tr}_{k/\mathbf F_p}
       \operatorname{Res}_{O}\big(H\, A_{I,\delta}\eta_b\big).\quad}            \tag{4}
$
Here $\bar\delta$ denotes reduction, not complex conjugation. The $\bar\delta^{-p}$ weights are **outside** the $\mathbf F_p$ trace. Formula (4) uses only finite germs of the original two rational functions at $O$ and fixed formal endomorphisms. In particular it involves no division-point evaluations and no growing tame support in the final answer. Independence of CRT representatives follows from the construction below. If the opposite local reciprocity sign was chosen in defining the original pairing, both (4) and the finite pairing change sign.

**1. Elementary reciprocity on the quotient line.** For any two distinct nonzero coordinates $\xi,\eta$ and $\ell_\xi(W)=1-W/\xi$, the Steinberg relation in Milnor $K_2$ gives exactly
$
 \{\ell_\xi,\ell_\eta\}=\{\ell_\xi,\ell_\eta(\xi)\}
                             +\{\ell_\xi(\eta),\ell_\eta\}.                     \tag{5}
$
Indeed $c=1-\eta/\xi$, $b=1-\xi/\eta$ satisfy $1-\ell_\xi/c=\ell_\eta/b$. Expand $\{\ell_\xi/c,\ell_\eta/b\}=0$ and use $\{c,b\}=0$ since $c=-b/(1-b)$. All factors have unit value at $W=0$. Fix $\alpha=\alpha_\delta\alpha_1^{j_1}\alpha_2^{j_2}$. It fixes the tame markings and $T_0$. Thus $R_b([\alpha]P)$ is a rational function of $W=Y(P)$ with value one at zero. Its quotient-line divisor is disjoint from that of $R_a$, and supported at nonzero finite unramified unit coordinates, by good reduction and prime-to-$p$ torsion. Write their respective multiplicities as $n_\xi,m_\eta$. Apply (5) to the actual Hilbert symbol at $P_2$. For nonrational factors one takes Frobenius orbits, with no division by any orbit size: first write each original orbit product as a field norm of $\ell_\xi$ or $\ell_\eta$. The norm projection formula, first for the $\xi$-orbit, then after decomposing the $\eta$-orbit over its unramified field, produces one symbol for each orbit of ordered pairs. Apply (5) in that field and use the same norm projection formula in reverse. The result is a sum of the symbols
$
 n_\xi(\ell_\xi(Y(P_2)), R_b(\xi))_p,\qquad
 m_\eta(R_a(\eta),\ell_\eta(Y(P_2)))_p                                        \tag{6}
$
over the respective single orbits, each in the original wild field times the unramified field of that orbit. We write $R_b(\xi)$ because $\alpha$ is the identity on every mark of $a$. The whole first sum is independent of $\delta,j_1,j_2$. It disappears in (4) by the nontrivial $\Delta$ character. Different orbits' Hilbert exponents are compared using the same $\zeta_p$.

**2. Calculation of the symbol with one tame constant.** Put $U/\Phi$ finite unramified. For a tame marking $C$ with $\eta=Y(C)\in U$ and $c\in\mathcal O_U^\times$, write $l(c)=\overline{p^{-1}\log c}$ (the Teichmüller factor has zero logarithm). With the arithmetic Artin sign the exponent of $(c,\ell_\eta(Y(P_2)))_{U\Phi_2,p}$ is
$
   \operatorname{Tr}_{k_U/\mathbf F_p}\big(l(c)\, B(Y(\sigma C))\big).          \tag{7}
$
One can work over the field of $\eta$ alone: $[-p]$ descends to the quotient line and $Y(\sigma C)=\sigma\eta$. The norm over $U\Phi_2/U\Phi_1$ of the second input is a constant times $\ell_{\sigma\eta}(Y(P_1))$. Indeed its conjugates run over $P_2+E[p]$, and the isogeny norm of $\ell_\eta$ has zeros $[-p]C,T_0-[-p]C$ and the same two poles on $E$ at $Y=\infty$. This constant is an unramified unit: equivalently evaluate the ratio of the two rational functions at $O$ where all factors are units by good reduction. Any pair of unramified constants has trivial $p$-Hilbert symbol over $U\Phi_1$ since the tame group fixes the constants and acts nontrivially on $\mu_p$.

The remaining norm to $U(\mu_p)$ is the product over the kernel $\mu_{p+1}$. In the strict variable it is $\prod_{\delta'\in\mu_{p+1}}(1-Y(\delta'w)/\sigma\eta)$, an integral series in $w^{p+1}$ with constant one. Its $w^{p+1}$ coefficient is $(p+1)[w^{p+1}]\log(1-Y(w)/\sigma\eta)$ by formal logarithmic expansion of the product. At $w=w_1$ its first coefficient in $\pi=\zeta_p-1$ is therefore $B(\sigma\eta)$, modulo $\pi^2$.

For completeness the sign and normalization of the remaining local formula follow directly from the identity
$\{1+A,1+D\}=\{-A(1+D),1+AD/(1+A)\}$, obtained by expanding the Steinberg relation for $-A(1+D)$. Remove the prime-to-$p$ root of unity in $c$ and take $A=c-1,\ D=\pi B_0+O(\pi^2)$. If $l(c)\ne0$, $v_\pi(A)=p-1$, and $\overline{AD/\pi^p}=-l(c)\overline{B_0}$ because $p/\pi^{p-1}\equiv-1$. For $w'=1+\pi^p e$, its $p$th root is $1+\pi z$ with reduced equation $z^p-z=\bar e$, by the binomial theorem and Hensel lifting over the maximal unramified extension. Thus arithmetic Frobenius sends this root to itself times $\zeta_p^{\operatorname{Tr}(\bar e)}$. The first slot $-A(1+D)$ has valuation $p-1\equiv-1\bmod p$. This yields the plus sign in (7). If $l(c)=0$ or $\overline{B_0}=0$, the depth-$p$ residue is zero and the same computation gives zero. This proves (7) with no transversality or measure assumption.

**3. Moving points to a single residue.** At every tame $\eta$ occurring in the second sum, $\sigma R_a(\eta)=R_a([-p]\eta)$ in quotient-line notation. Taking the logarithm of their quotient in (2) shows
$K(\eta)=l(R_a(\eta))^q$. Also $B(\sigma\eta)=B(\eta)^q$. The absolute residue-field trace is invariant under the $q$-power map. Therefore the second expression in (6) sums to
$
 \operatorname{Tr}_{k/\mathbf F_p}\sum_{\eta}m_\eta H(\eta),                    \tag{8}
$
now over *all* geometric quotient-line marks, since summing a Frobenius orbit implements its matrix trace on the residue field. No denominator from an unramified extension has been introduced.

Pull the quotient line back to $E$, of degree two. The support contains no branch point (a branch point has bounded dyadic order). Every geometric $Y$-mark yields the two proper points with the same weight. Hence twice the interior sum in (8) is the sum of the residues of $H[\alpha]^*\eta_b$ at $\mathrm{div}(R_b\circ[\alpha])$. Its other possible residues are at $S_a,O,T_0$, all disjoint from that divisor. Weight this identity with the $\mathbf F_p$ binomial factors in (3) and sum at fixed $\delta$.

To remove $S_a$, note that on each germ there $\alpha_1,\alpha_2$ fix the center and act through a formal translation parameter $t$. For $\ell=1,2$ one has $[\alpha_\ell]t=t+O(t^q)$ in good reduction: write $\alpha_\ell=1+p d_\ell$ and use the height-two $[p]$-series. Thus each $[\alpha_\ell]^*-1$ increases the order of any regular differential by at least $q-1$. In $k[X]$,
$
 \sum_{j=0}^{p-1}\binom ji X^j=\binom{p-1}{i}X^i(X-1)^{p-1-i},
$
by formal differentiation of $(X-1)^{p-1}$. The germ of $A_{I,\delta}\eta_b$ therefore vanishes at $S_a$ to order at least $(2p-2-i_1-i_2)(q-1)$. Here the remaining unit-slope endomorphisms fix the center and preserve orders; $\eta_b$ is regular there. This exceeds $Cq$ for all large $p$. Consequently all $S_a$ residues vanish. Since $\alpha$ fixes $T_0$, $\eta_b$ and its pullbacks are negated under $T_0$-translation, and so is $K$. Evenness of $B$ then makes the residues of $H A_{I,\delta}\eta_b$ equal at $O,T_0$. The minus sign from the residue theorem and the degree-two factor yield the single negative residue in (4). Multiplication by the character weights after taking the trace gives exactly the preceding result's finite group-ring formula.

**Reducing the kernel exponent.** For the absolute Cartier operator $\mathscr C$, one has $\mathscr C^4(B^{p^4}\omega')=B\,\mathscr C^4\omega'$ and $\operatorname{Res}\mathscr C^4\omega'=(\operatorname{Res}\omega')^{1/p^4}$. The residue is in $k$, on which the $p^4$-power is the identity. Thus (4) may be computed with $B\,\mathscr C^4(K A_{I,\delta}\eta_b)$ in place of $H A_{I,\delta}\eta_b$. Only coefficients through order $p$ in the resulting differential germ can contribute from the pole of $B$. This is an equality for all the designated coefficients. Nonvanishing of an individual input, or of the separate fixed cross-divisor unit, has not been identified with their final weighted residue.

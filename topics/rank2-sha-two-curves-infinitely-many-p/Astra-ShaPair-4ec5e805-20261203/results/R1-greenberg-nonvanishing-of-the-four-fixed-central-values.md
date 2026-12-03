# R1 — Four prescribed central values are nonzero at all sufficiently large inert primes

**已证明：已发表定理在本题固定对象上的应用。** This removes exact characteristic-zero vanishing of the four values below. It gives no bound at the moving prime and does not complete the main problem.

## Statement

Let $I=\mathbf Q(i)$ and let $\psi_d$ be the primitive algebraic Hecke character of infinity type $(1,0)$ attached to $E_d:y^2=x^3-d^2x$, in the normalization $L(E_d,s)=L_I(\psi_d,s)$. For every sufficiently large prime $p\equiv3\pmod4$, all four numbers
$$L_I(\overline\psi_d^{\,2j+1},j+1),\qquad d\in\{137,219\},\quad j\in\{p+1,2p+2\},\tag{1}$$
are nonzero. The original central coefficients in the mother topic's [two-resonance formula, (3)–(5)](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md) have these values as their fixed-period normalization. Instantiating its integral comparison with E219 is a separate responsibility; it is not silently assumed in (1).

## Published input

Ralph Greenberg, *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. **79** (1985), 79–94, Theorem 1, pp.79–80: with a fixed bound for $|D_K|N\mathfrak f_\eta$, only finitely many critical values of algebraic Hecke characters of imaginary quadratic fields, of infinity type $(n,0)$ with $n>0$, vanish, apart from central zeros forced by a self-dual functional equation of sign $-1$.

Original sources: [DOI](https://doi.org/10.1007/BF01388657), [journal archive](https://geodesic.mathdoc.fr/item/IM_1985__79_143186/), [readable original article](https://www.academia.edu/56005951/On_the_critical_values_of_Hecke_L_functions_for_imaginary_quadratic_fields). This is an already published theorem, not a new unproved nonvanishing assumption.

## Check the conductors and signs

For fixed $d$, the conductor of $\psi_d^{2j+1}$ divides the fixed conductor of $\psi_d$. The characters are distinct as $j$ increases, by their infinity types $(2j+1,0)$, and $j+1$ is critical. The conductor bound therefore does not depend on $j$.

Consider $4\mid j$ and put $\phi_j=\operatorname{AI}_I^{\mathbf Q}(\psi_1^{2j+1})$. This CM representation has weight $2j+2$, trivial central character and finite ramification only at 2. At the Gaussian place above 2 the finite primary character on units is fourth-root valued, and its unitary value on the uniformizer $1+i$ is eighth-root valued. Since $2j+1\equiv1\pmod8$, its full unitary local character agrees with the one at $j=0$, including on a uniformizer. Its local induction, and then its twist by any fixed quadratic character, also agree.

The curve $E_d$ corresponds to the quadratic twist by the norm pullback of $\chi_d$, the character of $\mathbf Q(\sqrt d)/\mathbf Q$. Odd powers preserve that twist. Thus the local epsilon factor at 2 is unchanged. At an odd prime dividing $d$, the untwisted unitary local representation of $\phi_j$ is an unramified pair $(\mu,\mu^{-1})$. In the product of the epsilon factors of $\mu\chi_d$ and $\mu^{-1}\chi_d$, the uniformizer powers from the two unramified characters cancel. The remaining factors depend only on $\chi_d$, not on $j$. All other finite places are unramified. At infinity the epsilon factor is $i^{2j+2}=-1$, as at $j=0$. Consequently
$$w(\phi_j\otimes\chi_d)=w(E_d)\qquad(4\mid j).$$
The root number formula for odd squarefree congruent-number twists is positive for $d\equiv1,3\pmod8$. Here $137\equiv1$ and $219\equiv3\pmod8$. See Ye Tian, *Congruent numbers with many prime factors*, PNAS **109** (2012), 21256–21258, introduction, [published article](https://doi.org/10.1073/pnas.1216991109). The same signs also follow from the mother's rank-two and trivial 2-primary certificates and the 2-parity theorem. Therefore these are not forced negative-sign central zeros.

## Conclude

Greenberg's theorem gives only finitely many exceptional $j\equiv0\pmod4$ for each of the two fixed conductors. Conjugating ideals identifies the series of $\psi_d^{2j+1}$ and $\overline\psi_d^{\,2j+1}$. For inert $p$, the indices $p+1$ and $2p+2$ are divisible by four and tend to infinity. Their inverse images of the finite exceptional sets are finite, proving (1).

## What remains

Nonzero algebraic values may have high valuation at the moving prime. In particular (1) gives neither $v_p(A^{(d)}_{p^{B-1}})<4B$ at infinitely many $p$, nor nonvanishing of a fixed-$p$ second Mellin derivative. Those are different specializations. This result removes exact zeros at the four specified weights while leaving the infinite-prime target open.

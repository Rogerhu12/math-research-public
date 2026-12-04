# R23. A single horizontal anticyclotomic central value and the original first residue

**Status. Proved intermediate result.** The original first-residue test becomes the exact valuation test (2) for one explicitly normalized algebraic number. The required minimal valuation for infinitely many study primes is not proved.

Use the verified local factors and the integral old-packet comparisons in [R20](R20-the-original-eisenstein-period-on-a-fixed-real-quadratic-torus.md), applied to [R18](R18-three-cyclic-axes-and-a-single-hilbert-eisenstein-period.md). Keep $\nu(2)=1$, $p$ outside the fixed finite exceptions there, and the two regular residual roots $r,s\ne\pm1$. Put $f=F_\theta$ and $f^\#(z)=\sum\overline{a_n(f)}q^n$, and write $\pi$ for the unitary representation of $f^\#$. Set
$$
       g=f\otimes\nu^{-1}=f^\#\otimes\nu
        =\operatorname{AI}_{K/\mathbf Q}\big(\lambda\,\theta/\theta^c\big),
         \quad K=\mathbf Q(i),\qquad \kappa=\chi_{-219}.
$$
These equalities hold for primitive newforms with all Fourier coefficients: both Gaussian primes above $Q$ are ramified in $\theta/\theta^c$, so both rational twists give the $Q$-depleted series at that prime. The trivial central character of $g$ gives real coefficients. The primitive character $\kappa$ is odd of conductor 219; it agrees on $K$ with the character of the real quadratic field $F$. The single explicitly normalized ratio in this calculation is
$$
                      R_{\nu,Q}=\frac{L(g\otimes\kappa,1)}{L(f^\#,1)}.       \tag{1}
$$
It is algebraic, with nonzero denominator, and the claim is
$$
             \operatorname{ind}_Q(\mathcal B_Q)\ne0
                \quad\Longleftrightarrow\quad v_\varpi(R_{\nu,Q})=2,         \tag{2}
$$
where $v_\varpi(\zeta_p-1)=1$. The inequality $v_\varpi(R_{\nu,Q})\ge2$ holds throughout this ray. A zero central value has infinite valuation.

**Waldspurger factors with the actual vectors.** In the toric square formula use the local normalized matrix-coefficient average
$$
 I_l=\frac{L_l(1,\chi_F)L_l(1,\operatorname{Ad}\pi)}
             {\zeta_l(2)L_l(1/2,\pi_F\otimes\Omega)}
 \int_{F_l^\times/\mathbf Q_l^\times}
       \frac{(\pi_l(t)v_l,v_l)}{(v_l,v_l)}\,\Omega_l(t)\,dt ,
 \qquad\Omega=(\chi_{-4}\nu)\circ N.
$$
The global toric square is the adelic cusp norm times $L(1/2,\pi_F\otimes\Omega)/L(1,\operatorname{Ad}\pi)$ times the product of the normalized local factors and fixed global field constants. Use the general quadratic-extension Waldspurger formula in Cai–Shu–Tian, §2, equation (2-1), and the normalized local toric integrals of §3A. Their notation in the first two sections allows an arbitrary quadratic extension; the later CM-specialized examples are not used here. The central-character compatibility is $\omega_\pi\Omega|_{\mathbf A^\times}=1$, and the required local models are the nonzero ones calculated in R20. Here the global central tensor factors as $L(g,1)L(g\otimes\kappa,1)$ by quadratic base change, the relation $f^\#\otimes\nu=g$, and $g\otimes\chi_{-4}=g$. [Yuan–Zhang–Zhang](https://press.princeton.edu/books/hardcover/9780691155913/the-gross-zagier-formula-on-shimura-curves) · [Cai–Shu–Tian](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)

At $q=Q$ the newvector is the single residue cell of $K_0(q)$ in the compact induced model. Torus translates are orthogonal unless the direction is unchanged; precisely a $1/(q+1)$-measure subgroup does so. Its scalar cancels the character $\Omega(t)$. The raw integral is $1/(q+1)$. Base change at this inert place followed by $\Omega$ makes both local characters ramified, so its central factor is 1. The adjoint has one trivial summand with unramified Euler factor $\zeta_q(1)$; the two root characters are ramified. Since $L_q(1,\chi_F)=(1+q^{-1})^{-1}$, the two numerator factors cancel $\zeta_q(2)$ exactly. Therefore
$$
                                I_Q=1/(Q+1).
$$
At the ramified odd primes $q=3,73$ take the original spherical newvectors. With $V=(\chi_{-4}\nu)(q)$, $x=V\rho(q)/\sqrt q$, $y=V\beta(q)/\sqrt q$, one has $xy=1/q$. The torus has two equal-mass cosets, represented by 1 and a uniformizer whose spherical matrix coefficient is $(\rho(q)+\beta(q))/(\sqrt q(1+q^{-1}))$. Thus its raw twisted average is $(1+x)(1+y)/(2(1+q^{-1}))$. The central local Euler factor is $1/((1-x)(1-y))$; the adjoint factor is $1/((1-q^{-1})(1-x^2)(1-y^2))$, and $L_q(1,\chi_F)=1$. Cancellation gives
$$
                                  I_3=I_{73}=1/2 .
$$
All remaining good unramified factors are 1 with the usual unit-mass normalization. The archimedean and dyadic reference vectors in the real-torus calculation are fixed, with nonzero matrix-coefficient integral, as follows from their nonzero toric functional (at the compact dyadic torus it is a nonzero orthogonal projection). No variable local datum remains there.

The dependence of the adjoint norm is exact up to a fixed nonzero complex constant. For the classical unnormalized Petersson norm at level $32Q$ use the Rankin–Selberg residue of $\sum |a_n(f)|^2 n^{1-k-s}$, $k=2$. At $Q$, $|a_{Q^n}|^2=Q^n$, so its Euler factor is $(1-Q^{-s})^{-1}$, whereas $\zeta_Q(s)L_Q(s,\operatorname{Ad}\pi)/\zeta_Q(2s)$ gives $(1+Q^{-s})/(1-Q^{-s})$. The correction is $(1+Q^{-1})^{-1}$ at the residue. The index of the congruence group contributes $Q+1$. All other ramified correction factors are fixed by $\nu(2)=1$. Hence the classical norm is a fixed constant times $Q L(1,\operatorname{Ad}\pi)$, and the *adelic* norm with maximal compact mass one is a fixed constant times $Q L(1,\operatorname{Ad}\pi)/(Q+1)$. Waldspurger and the auxiliary factor just computed show that the squared global torus period with the specified reference vector is exactly a fixed nonzero constant times
$$
               \frac{Q}{(Q+1)^2} L(g,1)L(g\otimes\kappa,1).
$$
The fixed constant includes both archimedean conventions and the normalization of the translated dyadic reference vector. The unitary translation of the newvector does not change its norm.

**The other horizontal factor is a unit.** Use the saturated signed parabolic Betti generators in the preceding note. Each of $L(f,1)/\Omega_f^+$ and $L(f^\#,1)/\Omega_{f^\#}^+$ is a unit by the old-symbol reduction, with multipliers $1-s/Q$ and $1-r/Q$, respectively. We claim in addition that
$$
                                L(g,1)/\Omega_f^+
$$
is an algebraic $p$-unit. Use the elementary character-twist identity on relative modular symbols from the cusps $a/Q$ to $\infty$. The order-$p$ twist is even and gives the plus sign. Its Gauss sum is a $p$-unit, since its product with the opposite Gauss sum is $Q$. Modulo $\varpi$ all the nonzero character weights are 1, and the saturated symbol reduces up to a unit to that of the old stabilization $f_r=f_{E_1}-s V_Q f_{E_1}$. The sum over *all* $a\bmod Q$ of the paths gives the central value of $U_Q f_r$ by the $Q$ Fourier translates (equivalently the $U_Q$ double coset), and deleting $a=0$ subtracts $L(f_r,1)$. Its normalized reduction is $(r-1)L(f_r,1)/\Omega_{\rm old}^+$, a unit by regularity and the fixed nonzero $E_1$-symbol. This proves the claim. The same twist identity with the primitive character $\nu\kappa$ shows that $L(g\otimes\kappa,1)/\Omega_{f^\#}^-$ is algebraic, with no $p$-denominator: the Gauss sum and conductor $219Q$ are $p$-units. Because $z\mapsto z+1/4$ interchanges the two primitive signs in the CM packet, $\Omega_{f^\#}^-/\Omega_{f^\#}^+$ is algebraic and a $p$-unit, and can be taken equal to $i$ with paired bases. This proves the algebraicity and nonzero-denominator assertion for (1).

**Comparison at split study primes.** Write $C_\nu$ for R18's complex numerator-divided-by-norm coefficient with the original choice of test $f$. Multiplying the real-torus unfolding by its usual complex conjugate gives $C_\nu\overline{C_\nu}$ proportional to
$$
 Q\,U_\nu\overline{U_\nu}\,
  \frac{L(f^\#,1)L(f,1)L(g,1)L(g\otimes\kappa,1)}
       {\langle f,f\rangle_{\Gamma_0(32Q)}^2},
$$
where $U_\nu$ is exactly the product of the unit ramified corrections to the *complete* $L$-function in the unfolding (at $Q$ it is $J_\nu A/(QW(1))$). Both $U_\nu$ and its complex conjugate are $p$-units by the same elementary Gauss and Jacobi computations. The factor of $(Q+1)^2$ in the squared Petersson coefficient cancels the displayed Waldspurger and adelic norm denominators. The ratio of the Petersson norm to $\Omega_f^-\Omega_{f^\#}^+$ is a fixed archimedean factor times a $p$-unit crossed cup product. The four numerator periods can be taken as $\Omega_{f^\#}^+,\Omega_f^+,\Omega_f^+,\Omega_{f^\#}^-$, respectively; the fixed CM sign operator makes their product differ from $(\Omega_f^-\Omega_{f^\#}^+)^2$ by a unit. After these choices the single remaining archimedean and field normalization constant is a fixed nonzero algebraic number, as follows by evaluating at the verified $Q=1321,p=11$ R18 sample, where the coefficient and all the needed denominators are nonzero. For this calibration the path, Gauss, cusp normalizer and compact-measure ratios are the same; each normalized modular symbol is algebraic. This reasoning gives, outside fixed finitely many study primes,
$$
                  v_\varpi(C_\nu\,\overline{C_\nu})=v_\varpi(R_{\nu,Q}).
$$
Complex conjugation need not preserve the chosen place at a split study prime. Instead apply R18 to both factors as modular projections. The Fourier- and coefficient-conjugate of $e_\nu$ is $e_{\nu^{-1}}$, and $f^\#$ is its CM test at the opposite one-sided Gaussian place, since $\operatorname{AI}(\lambda^c\theta^{-2})=\operatorname{AI}(\lambda(\theta^c)^{-2})$. Algebraicity and rationality of the Petersson spectral projector give the corresponding conjugate coefficient. Each of $C_\nu$ and $\overline{C_\nu}$ is divisible by $\varpi$ in the chosen embedding; its first residue is a unit times the *same* original index (with the opposite sign for the inverse character). They both have valuation one exactly when that index is nonzero, which proves (2). The argument does not assume either valuation is fixed by conjugation. Proving the minimal valuation in (2) for infinitely many study primes still requires a nonvanishing argument.

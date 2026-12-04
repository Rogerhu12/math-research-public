# Incremental literature check: derived Hecke and the current strong auxiliary family

**Status: checked scope and an elementary exclusion of one proposed input.** This note does not prove the main problem. It records the exact distinction between the published weight-one derived-Hecke theorem and the original two-row period under investigation.

## The published theorem

Henri Darmon, Michael Harris, Victor Rotger and Akshay Venkatesh, *The Derived Hecke Algebra for Dihedral Weight One Forms*, Michigan Math. J. 72 (2022), 145–207, [published author copy](https://www.math.mcgill.ca/darmon/pub/Articles/Research/79.DHRV/michigan.pdf), concerns the Shimura coherent class of $X_1(Q)\to X_0(Q)$ at $p^M\mid Q-1$. Its input is the trace of $g(z)g^*(Qz)$, and its value is the discrete logarithm of a unit in the adjoint Artin representation of the weight-one form $g$. These definitions are in §§1.1–1.2.

Theorem 1.2 in the imaginary quadratic case assumes odd prime discriminant and an unramified inducing character. In the real quadratic case it assumes odd discriminant and conductor dividing the different. The concrete theta identity and higher Eisenstein calculation, rather than a general nonvanishing assertion for arbitrary toric jets, prove that theorem. In the imaginary quadratic case its nontrivial auxiliary branch is $Q$ inert in the CM field; the split case has the vanishing described in §1.3. Theorem 2.2 is an equality after pairing with the Shimura class, with its stated ramification conditions; it is not an equality against every weight-two eigenform.

Our Gaussian CM field is $I=\mathbf Q(i)$, with discriminant $-4$. Our original comparison uses the weight-two $f_A$, the finite characters defining $\theta_{r_0},\theta_{s_0}$, and the actual ordinary series $f_A D^{-1}\theta_{s_0}^{[p]}$. The two weight-one inputs are not mutually dual: with R28's conventions their discrepancy retains $\theta_5\chi_a$. Thus neither the input nor the unramified hypotheses can be silently replaced by the DHRV input. The original conductor-800 and dyadic marks stay present.

## An elementary obstruction to importing the Stark-unit nonzero value

In the strong R16 family, the sole real quadratic self-twist field of the central dominant form is
$$
 F=\mathbf Q(\sqrt{5\cdot137\cdot219})=\mathbf Q(\sqrt{150015}).
$$
The auxiliary rational prime $Q$ is inert in $F$, and $p^M\mid Q-1$, with $p$ odd. If $\epsilon$ is a unit of $F$, then
$N_{F/\mathbf Q}\epsilon=\pm1$. Reducing at the inert prime gives
$$
 \bar\epsilon^{\,Q+1}=\pm1,\qquad
 \bar\epsilon^{\,2(Q+1)}=1
$$
in $\mathbf F_{Q^2}^{\times}$. Since
$\gcd(p,2(Q+1))=1$, every homomorphism
$\mathbf F_{Q^2}^{\times}\to\mathbf Z/p^M\mathbf Z$ kills $\bar\epsilon$.

The adjoint Stark-unit component of the biquadratic central weight-one form is supplied by this real quadratic unit line. Its reduction therefore cannot give a nonzero $p$-power discrete logarithm on the strong family, even if one independently extends the ramification hypotheses of DHRV. This says nothing about the ordinary $p$-adic logarithm of the same unit at the coefficient prime $p$; the nonzero logarithm used in R28's primitive Katz norm is a different operation.

DHRV's integral theta calculations remain a possible method for comparing actual traces. Their Stark-unit nonvanishing is not an already-paid replacement for the original fourth coefficient.

## Other texts checked in this increment

Robin Zhang, *The Harris–Venkatesh conjecture for derived Hecke operators I: imaginary dihedral forms*, [arXiv:2301.00570v3](https://arxiv.org/pdf/2301.00570), dated August 2026, gives an adelic treatment and a broader ramification statement. Its §§6–8 describe optimal forms and recover the theta trace identity. No new assertion from that preprint has been adopted as a black box in this session; the present note only uses the published DHRV scope and the explicit finite-field calculation above.

Masataka Chida and Satoshi Wakatsuki, *Non-vanishing theorems for prime twists of some modular L-functions*, Research in Number Theory 12, article 62 (published 16 June 2026), [journal text](https://link.springer.com/article/10.1007/s40993-026-00752-z), Theorems 1.2 and 1.3, treats the specified weight-eight level-two and weight-four level-six forms and varying quadratic fields of prime discriminant. These are different forms and a different varying parameter from the two fixed rank-two curves and their usual primary groups. The nonvanishing in those theorems does not provide the missing original low jet here.

These are source-specific scope checks, not a claim to have exhausted all literature.

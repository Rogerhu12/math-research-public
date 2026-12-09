# Greenberg's bounded-conductor theorem and the two actual Hamilton rows

## Exact source and statement used

R. Greenberg, *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. **79** (1985), 79–94, Theorem 1 on p. 79, proves that with bounded absolute discriminant times conductor norm there are only finitely many vanishing critical values of primitive algebraic Hecke characters, after excluding the central zero forced by a self-dual odd-weight character of root number minus one.

Root read the original-paper OCR, including its theorem and definitions, at the [original-paper mirror](https://www.academia.edu/56005951/On_the_critical_values_of_Hecke_L_functions_for_imaginary_quadratic_fields), and checked the [publisher metadata](https://link.springer.com/article/10.1007/BF01388657). The publisher's full scanned paper was not accessible; no claim of having read its page images is made. Theorem 1 is an established published theorem. Its direct bounded-conductor conclusion is the input here.

For a separately checked comparison, Bertolini–Darmon–Prasanna, *p-adic Rankin L-series and rational points on CM elliptic curves*, Pacific J. Math. **260** (2012), 261–303, [Lemma 3.29, pp. 291–292](https://msp.org/pjm/2012/260-2/pjm-v260-n2-p.pdf), applies Greenberg to a fixed sign-plus character and then Katz interpolation to obtain nonzero finite-order anticyclotomic twists. This is a theorem about varying characters at a fixed split prime. It does not by itself prove nonvanishing of the original second derivative while the study prime varies.

## Application to the two actual bounded-conductor families

Keep the literal R57.176 characters
\[
 K=\mathbb Q(i),\qquad
 m_A=\chi_{137}\circ N_{K/\mathbb Q},\qquad
 m_B=\chi_{-219}\circ N_{K/\mathbb Q}.
\]
Let \(\psi_1\) be the algebraic Hecke character of the original \(E_1\), of infinity type \((1,0)\). For \(d=A,B\) and positive \(4\mid t\), let \(\Psi_{d,t}\) be the primitive character inducing
\[
                     m_d\psi_1^{\,2t+1}.
\]
Then, outside one finite set of positive integers \(t\), simultaneously for both \(d\),
\[
                 L^S(\Psi_{d,t},t+1)\ne0,
                 \qquad S=\{3,73,137\}.                         \tag{1}
\]
The finite exceptional set here does not depend on a study prime. In particular one may subsequently restrict to \(p-1\mid t\).

Here are the conductor and sign checks, so that (1) does not silently assume a nonvanishing hypothesis.

All finite conductors divide the fixed product of the conductors of \(m_A,m_B,\psi_1\). Changing to the primitive inducing character can only decrease the conductor. Thus the discriminant-conductor bound required by Greenberg is one fixed integer.

Normalize the change of weight by
\[
                \nu_t=\psi_1^{\,2t}N_{K/\mathbb Q}^{-t}.
\]
For \(4\mid t\) the finite unit-valued part of \(\psi_1^{2t}\) is trivial. As a character on ideals, \(\nu_t\) is unramified at every finite place, and for a principal ideal
\[
                   \nu_t((z))=(z/\bar z)^t .
\]
This is independent of the Gaussian unit used to choose \(z\). The local epsilon-factor rule for an unramified twist changes the total finite root number by evaluation of \(\nu_t\) on the conductor times the different, or its inverse according to the reciprocity convention. This ideal is invariant under conjugation. On a conjugate pair of split prime powers the two values cancel; on a rational generator at an inert prime the value is one. At the dyadic generator \(1+i\), its value is \(i^t=1\). The archimedean change is \(i^{2t}=1\). Thus the sign remains the sign of the corresponding original congruent-number curve. Both signs are plus: the literal two finite characters give the original \(137\) and \(219\) twists, with squarefree parameters congruent to \(1\) and \(3\) modulo \(8\), respectively. These are the same actual characters and signs fixed in R57.176.

Each \(\Psi_{d,t}\) is self-dual with positive sign and has odd infinity type \(2t+1\). Its central integer \(t+1\) is therefore not a forced trivial critical zero. Distinct \(t\) give distinct infinity types. Greenberg's single finite set of exceptional characters proves simultaneous nonvanishing for the two families.

Finally, each Euler factor deleted to form \(L^S\) is nonzero at the center: an unramified normalized degree-one factor has reciprocal root of absolute value \(N\mathfrak l^{-1/2}<1\); a primitive ramified factor is absent. The finitely many deletions cannot create a zero. This proves (1).

## What the theorem has not yet computed

R57.176 has the actual Hamilton projections \(A_{d,t}=Z_{d,t,1}\) and \(B_{d,t,c}=Z_{d,t,\bar c}\), all the old finite projectors, and the identity
\[
                         \sum_c B_{B,t,c}=0.
\]
Its literal two-row determinants consequently satisfy
\[
 \sum_c\Delta_{t,c}
     =-Y_t^2 A_{B,t}\sum_c B_{A,t,c}.                             \tag{2}
\]
R57.179 proves that \(Y_t\) is a study unit on every sufficiently large split weight ray. Neither (1) nor that unit statement has yet identified the right side of (2) with a single nonzero Hecke product.

In a CM triple-factor comparison, two weight-\(t\) inducing axes paired against the weight-\((2t+1)\) target produce infinity frequencies
\[
                         4t+1,\quad 2t+1,\quad 2t+1,\quad 1.
\]
This is just the multiplication of the two choices of each inducing axis. The finite characters on the left and right class axes need not agree. The middle frequencies may be the two families in (1), whereas the fixed weight-one factor and the high-weight factor require their own actual character and sign checks. A finite weighted packet of such products may also cancel even when every factor is nonzero. No factorization of the particular sum in (2) is asserted by this bookkeeping.

The remaining task is to carry the original finite weights, old dyadic vectors, imprimitive Euler factors, and all class marks through the exact projection formula, and then prove the resulting value nonzero. A nonzero complex value would still require the relevant common-object and valuation argument to reach the original usual Tate–Shafarevich groups. This note supplies an unconditional input for that task, not its conclusion.

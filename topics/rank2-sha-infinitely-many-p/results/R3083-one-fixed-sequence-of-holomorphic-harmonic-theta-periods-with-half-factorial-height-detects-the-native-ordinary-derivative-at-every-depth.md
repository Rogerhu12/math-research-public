# R3083 — One fixed sequence of holomorphic harmonic theta periods with half-factorial height detects the native ordinary derivative at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-sequence-of-holomorphic-harmonic-theta-periods-with-half-factorial-height-detects-the-native-ordinary-derivative-at-every-depth.md)。以下保留全部证明正文。

# One fixed sequence of holomorphic harmonic theta periods with half-factorial height detects the native ordinary derivative at every depth

Use $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, and the cubic $\Omega$ with $\mu_B\Omega=\mu_A$ and $\mu_B\Omega^{-1}=\mu_C$. Here $\mu_W=\psi_W/\sqrt{\mathrm N}$ is unitary. Choose the common fixed marked CM elliptic curve $P$ with one algebraic differential, and the finite Artin test $\sum_r c_r A_r$ of [the ordinary CM tangent formula](../notes/2026-12-13-the-genuine-ordinary-derivative-is-the-fixed-old-cm-period-of-the-difference-of-the-two-irregular-cm-hida-tangents.md). Each $A_r$ is the old isogeny operation of degree $d_r$ using the transported differential. Choose a fixed even exponent $E$ divisible by six and by twice all finite character exponents in that construction. For positive $s$ divisible by $E$ define the algebraic number
$$
          V_s=\sum_r c_r d_r^{-s/2}
                (A_r \theta(\Omega\psi_B^s))(P).                         \tag{1}
$$
Here the theta series is the primitive holomorphic ideal theta series, of weight $1+s$. Its finite character on coprime ideals uses the generator power $\alpha^s$. Primes outside the conductor of $\Omega$ are retained, including any prime where the finite part of $\psi_B$ disappears upon taking this power. The sequence, number field and differential in (1) are independent of both primes in the angular construction.

Let $p=\pi\bar\pi$ be a sufficiently large split prime on the strong old ray with $\pi$ at the connected prime, and $D_p$ the genuine logarithmic moment of the original fixed Artin row in an integral Igusa frame. Write $v_p(p)=1$. At every positive $s$ divisible by $2E(p-1)$ put $a=v_p(s)$. Then
$$
 \begin{split}
 v_p(V_s)&=a+v_p(D_p) &&\text{if }v_p(D_p)<a+2,\\
 v_p(V_s)&\ge 2a+2    &&\text{if }v_p(D_p)\ge a+2 .                  \tag{2}
 \end{split}
$$
The second line includes $D_p=0$. Consequently $v_p(V_s)<2a+2$ at even one allowed weight proves finiteness of the whole usual $\Sha(A/\mathbf Q)[p^\infty]$. Conversely, finiteness forces this strict inequality for every allowed $s$ with $a$ sufficiently large. The sequence in (1) has the absolute logarithmic height bound
$$
                    h(V_s)\le \tfrac12s\log(s+1)+O(s+1).               \tag{3}
$$
Its complex toric period has one moving central factor, attached to $\mu_A\mu_B^{2s}$, and the other is the fixed nonzero $L(\psi_C,1)$. Neither a varying prime-level modular form nor an iterated differential occurs in (1).

## High-precision comparison with the real old period

Let $H_+(s)$ be the depleted positive CM branch of the cited tangent formula. Its constant term is zero and $H_+'(0)=D_p$, since the entire other branch has zero period. In its expansion on the ordinary Igusa tower, the coefficient of $s^j$ in the depleted theta family is integral with valuation at least $j-v_p(j!)$. Indeed for each $p$-unit ideal its coefficient is its finite cubic value times $\log_p(\langle\alpha\rangle)^j/j!$, and the logarithm lies in $p\mathbf Z_p$ since $p$ is split. At a fixed Fourier index these contributions form a finite sum. The ordinary integral expansion principle gives the same bound for the Igusa function. The prime-to-$p$ old pullbacks on trivialized ordinary curves are integral. Multiplication by $\langle d_r\rangle^{-s/2}$ preserves the coefficient bounds by the binomial formula for divided powers. The fixed $c_r$ are integral outside the old exclusions. Evaluation at the actual marked integral Igusa point thus preserves all the bounds. It follows for $a=v_p(s)\ge0$ that
$$
                   v_p\bigl(H_+(s)-sD_p\bigr)\ge 2a+2.                 \tag{4}
$$
For $j\ge2$ one has $j(1+a)-v_p(j!)\ge2(1+a)$ for odd $p$.

At each indicated classical weight the two Hecke roots of the primitive newform at $p$ are $\pi^s,\bar\pi^s$. The exact $p$-deletion on it is $(1-\pi^sV_p)(1-\bar\pi^s V_p)$. The canonical quotient at the marked source acts by the scalar $\bar\pi^{-(1+s)}$ on the value of a weight $1+s$ form. The same holds on all old summands since the old character and the old marking are fixed by the horizontal isogeny. Therefore
$$
           H_+(s)=(1-1/\bar\pi)(1-\pi^s/\bar\pi^{1+s})\,u^{1+s}V_s,    \tag{5}
$$
where $u$ is the differential conversion unit from the fixed algebraic frame to the Igusa frame. Both factors are units. For the first this is the non-anomalous unit on the strong old ray; the second is one modulo $\pi$ since $s>0$. The coefficients $d_r^{-s/2}$ in (1) are exactly the analytic calibration at the indicated weights. This proves (2) by (4). For example along $s=2E(p-1)p^a$ the difference $v_p(V_s)-a$ stabilizes at $v_p(D_p)$ if $D_p\ne0$ and tends to infinity if $D_p=0$. The usual-primary equivalence is [the original ordinary wild comparison](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md).

At positive $s$ the finite toric coefficients for $\mu_B^{1+s}$ are the original ones and the factors $d_r^{-s/2}$ give the same normalized old translates. Base change of the inducing character supplies $\Omega\mu_B^s$ and $\Omega^{-1}\mu_B^{-s}$. The toric twist gives $\mu_A\mu_B^{2s}$ and $\mu_C$, as asserted. This statement about the factors does not require either of the moving periods to be nonzero.

## The field and the height

All the forms in (1) are defined over one number field and have fixed tame level. The class number is one, so the ideal theta series is a finite linear combination of harmonic theta series of cosets of one fixed lattice with polynomial $\alpha^s$. Indeed the old cubic character of a principal ideal is determined by its generator modulo the old conductor. The factor $1/6$ for the unit orbit is fixed and $6\mid s$. At each complex embedding of the fixed data, isogeny transport and changing a fixed differential contribute at most a fixed number to the power $1+s$. The complex argument of the theta series is in a fixed finite list of upper half-plane points. At any such argument its absolute value is at most a constant times
$$
              \sum_{\alpha\in\mathcal O_K}|\alpha|^s e^{-b|\alpha|^2}
                  \le C^{s+1}\Gamma(s/2+2)
$$
for some fixed $b>0,C>1$. For instance absorb half the Gaussian into the supremum of $t^s e^{-bt^2/2}$, then sum the remaining convergent Gaussian. The same estimate holds for the conjugate polynomial. Thus each positive archimedean height contribution is bounded by the right side of (3).

We spell out the finite-place bound since integrality away from the old level alone does not bound its height. After multiplying by $M^{s+1}$ for a fixed positive integer $M$, the determinant-one slash transforms of the primitive theta series have algebraic-integer Fourier coefficients at all cusps of a fixed full level. To see this, use the characteristic functions of cosets in the discriminant module of a common even integral sublattice of the old quadratic lattice. Translation of the modular argument by one multiplies each coset by a fixed root of unity. Under inversion, Poisson summation interchanges the cosets by the finite Fourier matrix on that discriminant module. The Fourier transform of the Gaussian times $\alpha^s$ is the transformed Gaussian times the same harmonic monomial in the dual variable, up to the weight factor and a fixed scalar to the power $s$. This follows by differentiating the Gaussian in an isotropic complex coordinate, for which contractions of the linear functional with itself vanish. The dual lattice has a fixed denominator. There are finitely many cosets and a fixed finite list of matrices for the full-level quotient. All entries of the matrix products and the resulting lattice-polynomial coefficients therefore have the asserted common bound on their denominators. Increasing $M$ also takes care of the original $1/6$ and the coefficient field.

For completeness, let $f=M^{s+1}\theta(\Omega\psi_B^s)$ and take the monic orbit polynomial $\prod_\gamma(X-f|_{1+s}\gamma)$ over the full-level cosets of $\mathrm{SL}_2(\mathbf Z)$. Each coefficient of index $i$ is a level-one modular form of weight $i(1+s)$ with integral Fourier expansion. Such a form is an integral-coefficient linear combination of $E_4^aE_6^b\Delta^j$ with $4a+6b+12j=i(1+s)$. Indeed choose $b=0$ or $1$ and the admissible $j$ in increasing order. The corresponding monomials have distinct integral leading powers with leading coefficient one and form the usual triangular basis over characteristic zero; odd-weight nonconstant coefficients are zero. Evaluation in any of the fixed algebraic differentials on the finitely many old target curves makes the valuations of these invariant monomials bounded below by $-i(1+s)v(D)$ for a fixed positive integer $D$ at every finite place. Here $D$ clears the finitely many denominators of the evaluations of $E_4,E_6,\Delta$. The monic equation now gives $v(f(P_r))\ge-(1+s)v(D)$ at every old target $P_r$. Finally the transported differentials, $d_r^{-s/2}$ and $c_r$ require only fixed denominators to the power $O(s+1)$. This bounds the total finite part of the height by $O(s+1)$, proving (3).

The strict inequality in (2) still has to be established at infinitely many different primes. Formula (3) gives a global cost for the single holomorphic test value at every allowed weight.

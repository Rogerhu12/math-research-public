# R1957 — Three complete unramified central values with one period scale for the ordinary curve of conductor 389

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-three-complete-unramified-central-values-with-one-period-scale-for-the-ordinary-curve-of-conductor-389.md)。以下保留全部证明正文。

# Three complete unramified central values with one period scale for the ordinary curve of conductor 389

Keep $E=389\mathrm a1$, the ramified ordinary study primes, $F=\mathbf Q(\delta)$, $\delta^2=-p$, $d=p-1=2m$, and the single ordinary weight-$p+1$ newform $g=g_p$ of level $389$ in [the unramified torus-period comparison](../notes/2026-12-11-three-unramified-torus-periods-on-one-ordinary-form-of-weight-p-plus-one-detecting-the-ramified-quadratic-moment.md). Write $\pi$ for its unitary transfer to the definite quaternion algebra of discriminant $389$. The conductor-one Hecke character $\eta$ in that note is trivial on rational ideles; use its unitary complex realization. Write
$$
 L_j=L_{\mathrm{fin}}(1/2,\pi_F\otimes\eta^j),\qquad -m\le j\le m .
$$
Here $\pi_F$ denotes base change from the classical Jacquet–Langlands representation on $\mathrm{GL}_2$. Include every finite Euler factor in $L_j$. We will specify one common nonzero period multiplier $\mathcal C_p$, using only the Petersson pairing, the old lattice normalization, Haar measures and local zeta factors. No central value is used as a denominator.

Let $t_0=T_0/p\in\mathbf Z_p$, where $T_0$ is the scalar normalized in that note. Let $A=\alpha[Y^2]\Theta$, for the same ordinary stabilization and generator as in [the original ramified quadratic moment](../notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md). With $\mathscr L_j=\mathcal C_p L_j$ regarded algebraically at the marked $p$-adic place, we prove
$$
 \mathscr L_j\in p^2\mathbf Z_p,\qquad
 \mathscr L_j/p^2\equiv\binom{2m}{m}\big(t_0-4j^2 A\big)^2\pmod p .  \tag{1}
$$
In particular three values with no wild finite character satisfy
$$
 \frac{\mathscr L_2-4\mathscr L_1+3\mathscr L_0}
      {12p^2\binom{2m}{m}}\equiv 16 A^2\pmod p .                     \tag{2}
$$
Nonvanishing of (2) implies finiteness of the whole usual $\Sha(E/\mathbf Q)[p^\infty]$. If that primary group is infinite, $\mathscr L_j\equiv\mathscr L_0\pmod {p^3}$ for *every* angle in the window. The integral scaling and the mod-$p^3$ assertion refer to these precise algebraic central values.

## Equal local factors for every angle

Use the original Waldspurger formula as stated in [Cai, Shu and Tian, Section 2, equation (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=23). It divides the product of the two torus periods by the Petersson *bilinear* pairing, and has on the right
$$
 \frac{L(1/2,\pi_F\otimes\eta^j)L(2,1_\mathbf Q)}
      {2L(1,\pi,\operatorname{Ad})}\prod_v\beta_{v,j}.
$$
These $L$-functions include their infinite factors. For a given pair of test vectors the normalized local factor $\beta_{v,j}$ is the integral $I_{v,j}$ of its normalized local matrix coefficient against the character, multiplied by
$$
 \frac{L_v(1,\epsilon_F)L_v(1,\pi,\operatorname{Ad})}
      {L_v(2,1_{\mathbf Q})L_v(1/2,\pi_F\otimes\eta^j)}.
$$
Use the same local Haar measures for all $j$ and the same maximal-order finite test vector. At good places where the extension and character are unramified the normalized spherical formula is independent of $j$, including at split places where the two Satake twists of $\eta^j$ vary. At $389$ the quadratic field is inert, $\eta((389))=1$, and the local representation on the division algebra is a character unramified on units and trivial on the center. Its restriction to $F_{389}^\times$ is trivial. Thus the local factor there is the same nonzero number for all $j$.

At the prime $p$ the character is unramified on $F_\mathfrak p^\times$ with uniformizer value $s=(-1)^j$. Put $b=a_p(g)/(p^m(p+1))$. The torus modulo the center is a union of two equal-volume subsets represented by units and by $\delta$ times units. The spherical matrix coefficient equals one on the first and $b$ on the second: the latter value is the eigenvalue of the unscaled spherical Hecke operator divided by $p+1$. With torus volume one the integral is $I_{p,j}=(1+s b)/2$. The residue degree is one and $N_{F_\mathfrak p/\mathbf Q_p}\delta=p$; hence the actual Euler factor of the base change is
$$
 L_p(1/2,\pi_F\otimes\eta^j)=\frac{p}{(p+1)(1-s b)} .
$$
In particular the ratio $I_{p,j}/L_p$ is $(p+1)(1-b^2)/(2p)$, independent even of the parity of $j$. Any other fixed torus volume multiplies every entry by the same number. This factor is nonzero: for example ordinarity gives $v_p(b)=-m<0$. This computation uses the spherical vector of $g$, while the original distribution $\Theta$ uses the ordinary *edge* of $E$ as in the preceding note.

At infinity use the compact torus weight $j$ vector and the complementary weight $-j$ vector. The normalized toric integral is exactly the fixed torus volume because the chosen character cancels the rotation weight. Thus $L_\infty(1/2,\pi_F\otimes\eta^j)\beta_{\infty,j}$ is constant in $j$. There is no leftover varying archimedean Gamma factor when one compares the *finite* central values with the bilinearly paired period vectors. These nonzero local period integrals give the local distinction condition at every place by the Tunnell–Saito criterion, and $\eta$ and the central character are trivial on the rational center. This verifies the hypotheses of the cited period formula.

## The bilinear coefficient and the common multiplier

One can make all transitions to the complex formula algebraic. The presentation $B=(F,-389)$ is available: its two ramified places are infinity and $389$; at $p$ the number $-389$ is a square, all other odd places outside $389p$ are unramified, and reciprocity settles $2$. In particular over $D=\mathbf Q(\sqrt{-389})$ take the matrices
$$
  \rho(\delta)=\begin{pmatrix}0&1\\-p&0\end{pmatrix},\qquad
  \rho(J)=\sqrt{-389}\begin{pmatrix}-1&0\\0&1\end{pmatrix}
  \quad(J^2=-389,\ Jz=\bar zJ).
$$
Since $D$ has a marked embedding in $\mathbf Q_p$, this realizes the ordered ramified frame used in the preceding note at both embeddings. A maximal adelic order containing $O_F$ may be chosen in this model with local lattice $O_{F,\mathfrak p}$ and that frame. It represents a conjugate of the same maximal level on the fixed Brandt set. The ramified quadratic-moment theorem allows this choice of optimal embedding and initial ray throughout. The definite-space coordinates and Hecke matrices can be taken algebraic: choose the finite Brandt representatives with $p$-component one by weak approximation in $B^\times$, and then all comparison matrices at $p$ come from rational quaternion elements, hence from the displayed algebraic representation. The same holds for the torus representatives whose $p$-components are one. The one-dimensional eigenline therefore has algebraic generators at the chosen embedding. Scaling one of them to be integral and primitive only uses a rational power of $p$ with integer exponent, since the eigensystem is defined over $\mathbf Q_p$ there. One further rational unit gives the exact prescribed reduction. Fix this choice of $Q$ and use its complex embedding in the period formula. Changing $Q$ with the same reduction changes the final congruence by a square in $1+p\mathbf Z_p$.

For $W=\operatorname{Sym}^{2m}\det^{-m}$ use the invariant bilinear pairing determined on pure powers by the $2m$th power of their determinant, in the displayed basis. Let $w_j=e_+^{m+j}e_-^{m-j}$ be the normalized symmetric tensor, with the determinant basis understood and $e_\pm=(1,\pm\delta)$. Pairing two decomposable symmetric tensors means averaging all permutations in the $d$ slots. Only pairings between opposite eigenlines survive. There are $(m+j)!(m-j)!$ such permutations, with the sign from the $m-j$ reversed determinants. Thus the pairing is
$$
 B(w_j,w_{-j})=
 \frac{(-1)^{m-j}(-2\delta)^{2m}}{\binom{2m}{m+j}}
 =\frac{(-1)^j(4p)^m}{\binom{2m}{m+j}}.                              \tag{3}
$$
This is an algebraic bilinear computation. It works for the two individual periods before taking any absolute value.

For clarity write $f_j$ for the scalar definite automorphic vector obtained by evaluating the algebraic vector $Q$ on $w_j$, with the corresponding archimedean group action. At the representatives with $p$-component one, its finite class evaluation is the same normalized polarization as in the definition of $T_j$. The integral $P_{\eta^j}(f_j)$ equals $T_j/\lambda$ for the single scalar $\lambda=h/\mathrm{vol}(F^\times\mathbb A_\mathbf Q^\times\backslash\mathbb A_F^\times)$: the finite ideal classes each give one equal-volume coset and the infinite character cancels its weight. The inverse character and $f_{-j}$ give $T_{-j}/\lambda$. Choose any one common choice of the measures in the period formula. By invariance and irreducibility of the archimedean coefficient representation there is a scalar $D_Q$ with
$\langle f_j,f_{-j}\rangle_{\mathrm{Pet}}=D_Q B(w_j,w_{-j})$
for all $j$. It is nonzero. In characteristic zero the representation with trivial central character is self-dual; at the finite places the maximal-level new line in it and its dual pair nontrivially (the spherical invariant pairing, and the one-dimensional division representation at $389$). At infinity the invariant pairing is nondegenerate. Equivalently the finite eigenline has a real form and its Petersson pairing is nonzero on any generator, up to the single square of its scale. These arguments concern the pairing on the representation, regardless of vanishing of individual torus periods.

Define $K_p$ from the right hand side of the period formula by removing $L_j$:
$$
 K_p=\frac{L(2,1_\mathbf Q)}{2L(1,\pi,\operatorname{Ad})}
       \big[L_\infty(1/2,\pi_F)\beta_{\infty,0}\big]
       \prod_{v<\infty}\beta_{v,0}.
$$
The earlier local calculations show that the same number is obtained with any $j$. This is a nonzero scalar. In particular the reference at $j=0$ here consists solely of local factors, with no global value $L_0$ in the definition. Put
$$
             \mathcal C_p=\lambda^2 D_Q(4p)^m K_p .
$$
By the global formula and (3), for every $j$ we have the exact algebraic identification
$$
       \mathcal C_p L_j=(-1)^j\binom{2m}{m+j}T_j T_{-j}.             \tag{4}
$$
The right hand side specifies the embedding of this normalized value into $\mathbf Q_p$, since $T_j,T_{-j}$ are exchanged by its local ramified conjugation. There is no assumption that the period multiplier itself is rational or that a $p$-adic embedding of a transcendental period has been chosen.

## The first three normalized values

The sum of the ideal-class values $\sum_a\phi(x_a)$ is zero by the degree-zero edge identity in the preceding note. Reducing $T_0$ modulo $\delta$ therefore gives zero by (2) there, and $T_0\in\mathbf Q_p\cap\delta O_{F,\mathfrak p}=p\mathbf Z_p$. The odd difference $T_j-T_{-j}$ lies in $\delta^3O_{F,\mathfrak p}$. Indeed its linear coefficient modulo $\delta$ after division by $\delta$ is $4j\sum_a(k_aP_{a,0}-P_{a,1})=0$ by the original linear moment. The difference is anti-invariant under $\delta\mapsto-\delta$; once its order exceeds one it has order at least three. The even difference from (1) of that note gives
$$
        \frac{T_j+T_{-j}}{2p}\equiv t_0-4j^2 A\pmod p .
$$
The product $T_j T_{-j}$ is the square of the half sum less the square of the half difference; the latter lies in $p^3\mathbf Z_p$. Finally $(-1)^j\binom{p-1}{m+j}\equiv\binom{p-1}{m}\pmod p$. Substitution in (4) proves (1). Applying the weights $3,-4,1$ at $j=0,1,2$ cancels the constant and $j^2$ terms, leaving $12(4A)^2$. This proves (2).

The exact combination uses three finite-conductor-one twists of the same newform at each study prime. It leaves open whether (2) is nonzero for infinitely many $p$, and whether a higher-precision version can establish the weaker characteristic-zero nonvanishing sufficient for whole-primary finiteness.
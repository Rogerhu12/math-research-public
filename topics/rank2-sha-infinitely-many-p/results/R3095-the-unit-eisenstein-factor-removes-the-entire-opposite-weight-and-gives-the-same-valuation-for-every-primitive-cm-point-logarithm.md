# R3095 — The unit Eisenstein factor removes the entire opposite weight and gives the same valuation for every primitive CM point logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md)。以下保留全部证明正文。

# The unit Eisenstein factor removes the entire opposite weight and gives the same valuation for every primitive CM point logarithm

Work on the ordinary strong ray of $A=E_{225}$, $B=E_{2025}$ and $C=E_{25}$, with the same source, old width and Igusa differential for the two original rows. Let $J_B(X,Y)$ be [the two-weight old Artin period](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md). Define $J_C(X,Y)$ by the **original Eisenstein toric test** from the same source on $e=\theta(1)$, with the same two principal-unit weights $\langle\alpha\rangle^x\langle\bar\alpha\rangle^y$ on each $p$-unit ideal. Use $\langle d_r\rangle^{-(x+y)/2}$ on its own original isogeny of degree $d_r$. Write $X=(1+p)^x-1$, $Y=(1+p)^y-1$. After deleting nonunits the constant Fourier term of $e$ is zero. As for the Artin row, the two-variable reference defines a bounded series over the integral ordinary coefficient ring.

There are exact identities
$$
 \begin{aligned}
 J_C(X,Y)J_C(0,0)&=J_C(X,0)J_C(0,Y),\\
 J_B(X,Y)J_C(0,0)&=J_B(X,0)J_C(0,Y),\\
 J_C(X,0)&=J_C(0,X).                                                    \tag{1}
 \end{aligned}
$$
Moreover $J_C(0,0)$ is a unit. In particular $J_C$ is a unit in the full bounded two-variable power series ring and
$$
           \frac{J_B(X,Y)}{J_C(X,Y)}
                       =\frac{J_B(X,0)}{J_C(X,0)}.                       \tag{2}
$$
The right side is the original wild point quotient up to exactly the same constant and reciprocity convention already present on its diagonal in [the ordinary point comparison](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md). Thus removing the opposite ideal weight preserves the full characteristic-zero reading and its integral quotient by the fixed reference.

## Mixed four-corner comparison before specialization

Choose strictly ordered classical indices $x>y\ge0$, divisible by $2E(p-1)$ as in the two-weight construction. For the reference the undepleted modular input is now $\delta^y\theta(\psi_C^{x-y})$ with toric character $\mu_C^{1+x+y}$. At strict inequality this is the derivative of a **cuspidal** classical CM theta series. The test on it is obtained by the original finite geometric isogenies from the Eisenstein row; the old determinant normalizations are kept constant by their half-degree calibrations. The extra ideal weights have no finite-character ambiguity on this progression. Its unitary central factors are
$$
                  L(1/2,\mu_C^{1+2x})\quad\text{and}\quad
                  L(1/2,\mu_C^{1+2y}).
$$
The Artin row has instead $L(1/2,\mu_A\mu_B^{2x})$ and $L(1/2,\mu_C\mu_B^{2y})$. The second factors are equal on the progression because $\mu_B/\mu_C$ is the finite cubic $\Omega$. The fixed old local contributions in each row are constant in both variables: $2,3,5$ are nonsplit and the character powers on the progression are trivial at those places before applying the unchanged finite characters. At the other finite primes use spherical tests. This argument uses the cuspidal formula for the reference only at strict inequalities; its initial Eisenstein point is obtained by analytic specialization.

In both rows the archimedean Whittaker norm of the raised vector with $a_1=1$ is $x!y!/(4\pi)^{1+x+y}$. The common source contributes the same complex differential conversion to the power $1+x+y$. The local $p$-deletion and the Igusa change in both rows are
$$
           u^{1+x+y}(1-\pi^x/\bar\pi^{1+x})(1-\pi^y/\bar\pi^{1+y})
$$
on the strong ray. These are the calculations of the two-weight period theorem. The real-involution phase for the old finite test may be different in the two rows, but within each row the ratio for the conjugate old vector is a constant independent of both weights by local toric multiplicity one. The possible power of a phase from the archimedean frame is common because the source and differential are the same. Thus after squaring, both rows have **one and the same entire second factor** on the ordered classical lattice, up to constants independent of $y$.

For $U,V\in\{B,C\}$ this gives
$$
  \big[J_U(X_1,Y_1)J_V(X_2,Y_2)\big]^2
                =\big[J_U(X_1,Y_2)J_V(X_2,Y_1)\big]^2
$$
whenever both $x_i$ exceed both $y_j$ in the progression. All four classical labels can be approximated independently in a neighborhood of zero subject to the strict inequalities, so analytic uniqueness extends the identity to the four-variable bounded series. The ordinary coefficient ring is a domain. Specializing $Y_1=Y_2$ selects the positive sign as long as neither row is identically zero. For $B$ this follows from the genuine diagonal theorem. For $C$, its diagonal is, up to the same old width unit, the Mellin transform of the fixed old Eisenstein form. In particular its constant term is the nonzero unit from the cited ordinary comparison, namely the old empty evaluation times $(1-1/\bar\pi)^2$ in the Igusa frame. The diagonal assertion follows on the ordinary tower from the rational-index unit twist and the identity $\theta^n A_r=d_r^{-n}A_r\theta^n$; it does not require applying a cuspidal formula to an Eisenstein series. This proves the first two identities of (1) by specializing $X_2=Y_2=0$. The last identity follows from swapping each ideal with its conjugate in the reference input. Both the original old operation and its degree calibration respect that symmetry.

## Constant valuation and the first digit of the integral slope

For every pair of weights or characters in the open unit disks, (1) gives the exact equality
$$
                v_p(J_B(X,Y))=v_p(J_B(X,0)).
$$
Indeed the ratio from the reference is a bounded integral unit together with its bounded integral inverse. This includes every primitive character in the second variable, without any small-depth exceptions. For $X_*=(1+p)^{-1}-1$, the [actual logarithms on the weight-two CM quotients](../notes/2026-12-13-one-negative-ideal-weight-gives-actual-cm-point-logarithms-on-primitive-weight-two-quotients-and-a-depth-independent-two-digit-test.md) therefore all have the same valuation despite their different levels, CM characters and abelian quotients.

More precisely write $b_p=[X]J_B(X,0)$ and $U_C(Y)=J_C(0,Y)/J_C(0,0)$. Then
$$
    \frac{J_B(X_*,Y)}{X_*}
                   \equiv b_p U_C(Y)\pmod{p\mathcal O[[Y]]}.            \tag{3}
$$
This follows by expanding the integral one-variable $J_B(X,0)$ with zero constant term, since $v_p(X_*)=1$. Outside the fixed old bad primes the coefficient ring before inserting wild character values is unramified. Hence the common valuation of the actual logarithm sums is one exactly if $b_p$ is a unit. Otherwise all have valuation at least two. In the unit case the usual $p$-primary of $A$ is finite. A nonzero but nonunit $b_p$ is still sufficient for finiteness by the characteristic-zero derivative criterion, while (3) tests its unit condition. The opposite weight changes the unit in (3) but cannot alter this two-digit alternative.

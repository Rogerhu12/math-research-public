# R1517 — 所有惯辅助素数的三核抵消与原旧标的两种行列式类

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-three-kernels-at-every-inert-auxiliary-prime-and-the-genus-of-the-original-level-ninety-section.md)。以下保留全部证明正文。

# Three kernels at every inert auxiliary prime and the genus of the original level-ninety section

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the full old orbit $\mathcal A$ of its purely imaginary period divided by $90$. All markings, logarithmic derivatives and the rational smoothing by $91$ are those of [the complete ring-class comparison](../notes/2026-12-09-the-vanishing-odd-angular-component-and-the-complete-ring-class-projections-of-the-original-marked-curve.md). Its source differential is $dx/(2y)$. Fix a sufficiently large $p\equiv-1\bmod90$ and put $r=p+1$. Let $\ell$ be any inert rational prime prime to $90\cdot91p$. Here $\ell$ may depend on $p$. On the native deformation disk $P_r$ selects the coefficients with degree divisible by $r$.

For a cyclic line $C\subset E[\ell]$, let $G_C$ be the weight-one modular function obtained by summing the normalized rationally smoothed logarithmic derivative over every $A+T$, $A\in\mathcal A,T\in C$, with the same source differential. Transport all these prime-to-$p$ torsion sections through the deformation. Write $\omega=(-1+\sqrt{-3})/2$. Then
$$
                     P_r(G_C+G_{\omega C}+G_{\omega^2 C})=0              \tag{1}
$$
as an entire integral series. All three lines are distinct: at an inert prime their stabilizer in $\mathbf F_{\ell^2}^\times$ is $\mathbf F_\ell^\times$. In particular (1) does not merely average over one initial value of the level tower.

Indeed $H_\ell=\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times$ acts simply transitively on the lines. Characters of its quotient by the image of the global units are exactly the characters of $\operatorname{Pic}(\mathbf Z+\ell\mathcal O_K)$, since $h_K=1$. On the kernel sums the trivial character gives zero by the inert prime factor in the complete comparison, (8). Each nontrivial character $\xi$ of this quotient has conductor $(\ell)$ and is anticyclotomic. We check its sign without imposing any bound on its order. At infinity there is no change. The unramified changes at the old finite places and at the different multiply to $\xi((90)\sqrt{-3})=\xi(\sqrt{-3})$ (or its reciprocal); this is a sign since $(\sqrt{-3})^2$ is rational. At $\ell$ the normalized unramified character of $E$ takes the value $-1$ on the uniformizer. For the new conductor-one character and the trace additive character, the Gauss sum is $\ell\,\xi(\sqrt{-3})$. In fact every rational line other than the trace-zero line has additive sum $-1$, and their character values sum to minus the value on the trace-zero line. The trace-zero line itself contributes $(\ell-1)\xi(\sqrt{-3})$. Thus the relative global root number is $-\xi(\sqrt{-3})^2=-1$. The original sign was positive.

The complete calculation of (11) of the cited comparison now uses $\ell$ in place of $17$. A nontrivial $\xi$ removes the zero point in the cyclic sums. The two extra multipliers for the prime-to-$p$ marking and the division labels are rational, so the primitive Fourier transform is
$$
     -\ell(-p)^m(90/\Omega_E)L^{(90\ell p)}(\bar\psi_E\xi\chi,1).
$$
The rational smoothing scalar is already divided out; the displayed identity is up to the single root of unity attached to the origin of the line labels. Primitive even-$p$-conductor characters still have negative sign, and the value before introducing $p$ is zero. The complete parent trace and even-level bounded-series argument of the cited comparison give $\sum_C\xi(C)P_rG_C=0$ at all orders. Inverting the finite Fourier transform on $H_\ell/\operatorname{im}\mu_3$ proves (1). One can invert over characteristic zero even if $p$ divides the class number. The resulting zero is an equality of the original integral functions.

## The two determinant classes of the old section

There is a corresponding exact condition on the full level-$90$ marking, independent of $\ell$. At a marked point on the modular curve let $F_{\mathcal B}$ denote the normalized weight-one section for a set $\mathcal B$ of its old labels. Identify these labels at the original curve with $\mathcal O_K/90$ using its period. Fix the geometric connected component of full level that contains that mark, so its Weil pairing is fixed. For $g\in\mathrm{GL}_2(\mathbf Z/90)$ put
$$
                 W(g)=\sum_{\eta\in\mu_3}\eta^{-1}
                                      F_{g\eta^{-1}\mathcal A}.          \tag{2}
$$
This is a section on that component; the matrices and the phase attached to each summand remain part of its definition. It is identically zero there if and only if $\det(g)\equiv-1\bmod3$.

To prove this, use the actual horizontal coefficients of $F_{\mathcal A}$ with rational smoothing, given by the [central-value expansion](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md), (1) and (8). They vanish in *every* degree $n\equiv2\bmod3$. Here is the root-number computation for this whole class. Let $\theta=\bar\psi_E/N^{1/2}$ in unitary normalization. For $n=3j+2$, $2n+1=6j+5$ and
$$
                    \theta^{6j+5}=\theta^{-1}(\theta^6)^{j+1}.
$$
The character $\theta^6$ is unramified at every finite place: for $(a)$ it is $(\bar a/|a|)^6$, independent of the choice of generator. The conductor of $\theta^{-1}$ is $(90)$, with different $(\sqrt{-3})$. The product of the finite changes in epsilon factors under the unramified twist is $(-1)^{j+1}$ since $\theta^6((90)\sqrt{-3})=-1$. Its reciprocal is the same sign in the opposite reciprocity convention. At the complex place the exponents have absolute values $6j+5$ and $1$; the quotient of their complex epsilon factors is $i^{6j+4}=(-1)^j$, unchanged if one uses $-i$. Thus the global root sign is the negative of that of $\theta^{-1}$. The $L$-function of $\theta^{-1}$ equals that of $\theta$ by conjugating ideals; it has positive sign. This proves the asserted vanishing of the primitive central value and hence of the actual horizontal coefficient. The finite-power inverse at these degrees still has the full original conductor.

Let $c$ be complex conjugation on the marked points: in period coordinates $c(a)=-\bar a$. Its determinant is $-1$ and $c\mathcal A=-\mathcal A$. Formula (3) of the complete comparison gives
$$
 W(c)(w)=-\sum_{\eta\in\mu_3}\eta^{-2}
                         F_{\mathcal A}^{\rm hor}(\eta^{-2}w).
$$
Only $n\equiv2\bmod3$ survive this sum. Therefore $W(c)$ is identically zero in a neighborhood of the original marked CM point and hence identically zero as an algebraic weight-one section on its connected component. In contrast $W(1)$ retains exactly three times the coefficients $n\equiv0\bmod3$. In degree six this is nonzero: the original degree-ninety theta section has first term $35z^6$, and its sixth derivative gives the true nonzero absolute Yang square for this central value, as checked in [the original first-return comparison](../notes/2026-12-09-the-first-return-of-a-supersingular-isogeny-preserving-the-original-conductor-and-its-quadratic-angular-coefficient.md).

Finally the assignment (2) is algebraic over $K$, since all prime-to-level labels are fixed in the abstract level structure, the division function is rational over $\mathbf Q$, and the phases belong to $K$. A change of basis with determinant one preserves the connected component. A general change of determinant $d$ changes its Weil pairing by $d$ or by $d^{-1}$ according to the action convention. If $d=1\bmod3$, the corresponding automorphism of the cyclotomic field of the pairing fixes $K$. Hence all components so obtained are conjugate over the field of definition of (2). Identical vanishing, or failure of identical vanishing, is the same on all of them. Apply this to the left changes $gc^{-1}$ from $W(c)$ if $\det g=-1\bmod3$ and $g$ from $W(1)$ otherwise. This proves the precise determinant criterion.

For instance a prime-to-$p$ returning isogeny at an inert auxiliary prime cannot have old matrix of determinant one modulo three. A reflection of its full old torsion labels really changes the component in (2). The three-kernel relation (1) does not assign its value separately to an individual mixed isogeny. The native quadratic read for the original positive-sign curve remains uncontrolled by this cancellation.

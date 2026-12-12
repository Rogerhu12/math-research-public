# Level-two markings recover every ordinary CM trace from operator traces

Let $p>37$, $f\in S_{p-1}$ of level one over $K=\overline{\mathbf F}_p$, and $R=f/H$ for the Hasse invariant $H$. Assume $R(0)=R(1728)=0$ and use the ordinary traces $t_D(R)$ of [the split trace theorem](R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md). At level two mark a basis $\alpha:\mathbf F_2^2\to E[2]$. Equivalently order the three nonzero two-torsion points. For every even $k=d+2\ge4$ let $S_k(2)=S_k(\Gamma(2);K)$. For $n\ge1$ prime to $p$ and $\epsilon\in\mathbf F_2$ use the operator
$$
 (B_{n,\epsilon}g)(x,\alpha)=\frac1n
       \sum_{\substack{|C|=n,\ \beta:\mathbf F_2^2\simeq x_C[2]\\
             \operatorname{tr}(\beta^{-1}\phi_C\alpha)=\epsilon}}
                                  g(x_C,\beta) .                     \tag{1}
$$
Here $\phi_C$ is the quotient, the target differential is normalized by pullback, and all kernels and all target bases satisfying the constraint are used. This definition includes even $n$ with possibly singular two-torsion map. It gives a cusp form since the correspondence is finite étale on marked deformations off the cusps, and at the cusps both parameters have positive orders and the differential normalizations differ by units. More explicitly one sums on a tame cover on which all the kernels and bases are labeled. The sum descends by invariance and each summand vanishes at every cusp.

**Theorem (proved).** For $Q=p^a$, $a\ge1$, let $\mathcal U_{Q,f}$ take $g$ to $U_Q(fg)$ using the local expansion of width two, without conjugating the coefficients. This is an operator on $S_k(2)$. One has
$$
 \operatorname{Tr}_{S_k(2)}(\mathcal U_{Q,f} B_{n,\epsilon})
      =-3\sum_{\substack{s^2<4nQ,\ p\nmid s\\ s\equiv\epsilon\bmod2}}
                       s^d t_{4nQ-s^2}(R).                           \tag{2}
$$
All split CM traces of $R$ vanish **if and only if** the left sides vanish for both $\epsilon$, $n,Q$ as above and
$$
                         d=2,4,\ldots,p-1 .
$$
In particular the full collection of these operator identities is necessary under the inert first-lift vanishing hypothesis for sufficiently large $p$, by [the all-discriminant theorem](R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis.md).

## 1. The marked line and the extracting operator

On the short equation let $e_1,e_2,e_3$ be the three ordered roots of the cubic. Use
$$
                L=e_2-e_1,\qquad X=(e_3-e_1)/L .
$$
The marked line is the projective $X$-line with cusps $0,1,\infty$. Indeed the translation is fixed by the sum of the roots being zero, and scale is the only remaining parameter. The even-weight line of weight two is $\mathcal O(1)$, with $L$ having a simple zero at infinity. To see the cusp assertions, the differences $L,LX,L(X-1)$ are holomorphic and on the Tate curve one pair of roots coincides to order one in the width-two parameter, with both remaining differences units. This follows also from $\Delta$ being a unit times the square of the product of the differences, with order two in that parameter, and the nodal cubic having just two roots coincident. Relabel to obtain the three cusps. The effective stabilizers on this marked line are trivial: an automorphism fixing all three roots is a sign.

Put $l=k/2-2$, $G=L^{k/2}X(X-1)$. Thus $G$ has orders $1,1,l$ at the three cusps. A cusp form divided by $G$ is a polynomial of degree $<l$, so the basis is $GX^b$ for $0\le b<l$.

Write $d\tau$ for the Kodaira–Spencer notation in which weight two corresponds to a differential, with $d\tau=2\,dz/z$ at the Tate frame of width-two parameter $z$. For $m=(Q-1)/(p-1)$ consider the rational differential
$$
               fH^{dm-1}g\,L^{-dQ/2}d\tau .
$$
Apply the linear Cartier coefficient rule for $Q$: in a parameter $z$ defined over $\mathbf F_p$, a series $\sum b_j z^j dz/z$ is replaced by $\sum b_{Qj} z^j dz/z$. This rule on rational differentials on the line can be defined in $X$ and extended linearly on coefficients. For clarity, on $\mathbf F_p$-rational functions any differential can be expressed as $\sum_{i=0}^{p-1} a_i(X)^p X^i dX$ by the basis over $\mathbf F_p(X^p)$. The one-step rule kills exact differentials, pulls out $p$th powers and fixes logarithmic derivatives in every parameter over $\mathbf F_p$ by the product-expansion proof in the ordinary moment theorem, including the term from a monomial. This gives the same rule in any such expansion, and one iterates. Regularity away from poles is preserved also at geometric points, since on the finite line a polynomial differential stays polynomial, and here the only possible pole is infinity.

Multiply the output by $L^{d/2}$ to obtain a weight-$k$ cusp form under Kodaira–Spencer. Indeed at infinity the input has order at least $-dQ/2$ since $g$ is cuspidal, so the extracted differential has order at least $-d/2$. At both other cusps it stays regular. At the standard Tate frame the marked root expansions are defined over $\mathbf F_p$, since the two-torsion parameters are $-1$ and $\pm z$. Pulling out $L^{-dQ/2}$ and using $H=1$ on expansions proves that the resulting form has precisely the expansion $U_Q(fg)$ in width two. We use the cusp $X=\infty$ for this expansion.

## 2. Residues

Set $W=(dX/d\tau)/G$. For each source with its marking and each kernel and target marking in (1), write $Y$ for the target coordinate. Use
$$
          \Omega=f(x) H(x)^{dm-1} W(x)^Q G(y)\frac{d\tau_x}{X^Q-Y}.
$$
The coefficient of $GX^b$ in a cusp form $h$ is minus the residue at infinity of $h W X^{-b-1}d\tau$. Exactly as in [the mixed trace formula, §1](R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace.md), moving $U_Q$ to the testing series and summing the geometric progression shows that $n$ times the trace in (2) is minus the sum of the residues above infinity of $\Omega(1-(Y/X^Q)^l)$. One may compute upstairs on the kernel and marking correspondences, since each sum is a differential trace. There are no automorphism weights upstairs on the effective marked open curve.

Over $X=\infty$, $W(x)$ has pole order $l+1$ on the base. The term with $(Y/X^Q)^l$ has zero residue: $G(y)Y^l$ is regular, the pole left by $W(x)^Q X^{-Ql}$ has order $QM$ if the source parameter has order $M$, and the inverse denominator has a zero of order at least $QM$. As in the mixed trace formula this uses the fact that if $Y=\infty$ its pole order $M'$ cannot equal $QM$, since the ratio of widths is given by a ratio of factors of $n$ prime to $p$. The source cusp factor cancels the simple logarithmic pole.

Over either other source cusp, $W(x)$ is regular. If $Y$ tends to that same cusp, the denominator has order $\min(QM,M')$, but $G(y)$ vanishes to order at least $M'$ there. In every other case the reciprocal denominator is regular. The source cusp factor again suffices. Therefore $n$ times the desired trace equals the sum of all noncuspidal residues of $\Omega$.

At $Y=X^Q$ the zero of the denominator is simple, since the target marking coordinate is étale. Supersingular and elliptic residues vanish by the hypotheses and $dm-1\ge1$. Otherwise the normalized quotient followed by the chosen identification with the $Q$th Frobenius transform gives $\phi:x\to x^{(Q)}$. As in §§2–3 of the mixed trace formula, the residue is $-n R(J(x))s^d$, where $s$ is the trace of the endomorphism $V_Q\phi$ with $V_Q$ the Verschiebung. The computation uses $dY=(dY/d\tau_y)d\tau_x/n$ and $W$ of weight $-d$, just as there.

On two-torsion $V_Q$ is the inverse to relative Frobenius. Since the target marking is the Frobenius transform of the source marking under the chosen identification, (1) says precisely $s\equiv\epsilon\bmod2$. For each underlying nonelliptic pair of curve and endomorphism there are six choices of source basis and the target basis is then forced. Passing from endomorphisms to kernels with their target markings divides the count by two for the two identifications, since opposite signs act identically on the marking. The CM count with its imprimitive terms is otherwise exactly that of §3 of the mixed formula. This proves (2).

## 3. Inverting the moments

Suppose all the indicated traces vanish. For fixed $n,Q,\epsilon$ the powers $s^d$ for $d=2,4,\ldots,p-1$ separate the nonzero values of $s^2$ modulo $p$ by the Vandermonde determinant. Thus the sum of $t_{4nQ-s^2}(R)$ in each such residue and parity class vanishes.

For a given split $D$ take the unique $1\le s_0<p$ of the required parity $D\bmod2$ with $s_0^2\equiv-D\bmod p$. There are two opposite nonzero roots with representatives of opposite parity. Then $(D+s_0^2)/4$ is a positive multiple of $p$. Write it as $nQ$ with $p\nmid n$. In the residue and parity class of $s_0$, the two integers $\pm s_0$ give the two copies of $t_D(R)$. All other integers in the class have greater absolute value: within $(-p,p)$ the opposite-parity pair is excluded. Hence every other term has smaller discriminant index and vanishes by induction on $D$. This proves the converse since two is invertible. The forward implication is immediate from (2).

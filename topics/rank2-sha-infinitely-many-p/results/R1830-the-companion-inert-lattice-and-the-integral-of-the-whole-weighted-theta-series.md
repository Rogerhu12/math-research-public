# R1830 — The companion inert lattice and the integral of the whole weighted theta series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md)。以下保留全部证明正文。

# The companion inert lattice and the integral of the whole weighted theta series

Use $E,N,p,q$ and all the congruence and marking choices of [the inert logarithm theta series](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md). In particular $q\equiv-1\bmod p$ and $q$ is inert in $\mathbf Q(\sqrt{-3})$. There are two ternary lattices at every marked supersingular point $x$:
$$
  \begin{aligned}
       L&=(\mathbf Z+2\mathcal R_x)^0
                     \cap\operatorname{rad}(\mathcal R_x\otimes\mathbf Z_p),
           & Q&=\operatorname{Nrd}/p ,\\
       L_0&=(\mathbf Z+2\mathcal R_x)^0,
           & Q_0&=\operatorname{Nrd}.
  \end{aligned}                                                       \tag{1}
$$
Here $0$ denotes trace zero. On $L$ use the harmonic quadratic $P_x$ of [the even logarithm calculation](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md). On $L_0$ use
$$
                              P_x^0(w)=p P_x(w) .                     \tag{2}
$$
This is a restriction of the same rational-space polynomial up to scaling. It is integral at $p$ on the larger lattice.

For compatible integral lifts let $\Theta,\Theta^0$ be the two families of weight-$7/2$ harmonic theta sums with the same $q$-logarithm rule applied to the actual matrix argument modulo $q$. We specify their congruences below. With the indicated relabeling of congruences and logarithm functions they satisfy
$$
                          U_p\Theta=p\Theta^0,\qquad
                          U_p\Theta^0=p\Theta .                     \tag{3}
$$
Here $U_p$ takes coefficients at multiples of $p$. We prove
$$
 \boxed{\quad
        d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3
         \quad\Longrightarrow\quad
            a_n\in p^{1+v_p(n)}\mathcal O\quad(n\ge1)
       \quad}                                                       \tag{4}
$$
for every lifted series of either family with coefficients $a_n$ in the valuation ring $\mathcal O$. Equivalently the termwise integral $\sum_{n\ge1}(a_n/n)X^n$ is in $p\mathcal O[[X]]$. The extra condition on coefficients at multiples of $p$ comes from true CM points at which the study prime is inert.

## 1. The second local calculation

Use the same crystalline basis $e_1,e_2$ and unramified base lift as in the even logarithm calculation, with $e_1$ on its Hodge line. For $w\in L_0$ write
$$
                 w^*=\begin{pmatrix}a&D\\pC&-a\end{pmatrix}.
$$
This shape follows from preservation of the Hodge line modulo $p$. Write $p c_0+h_1 z+h_2 z^2$ for the local logarithm through the precision of that calculation, in the Hodge parameter $e_1+z e_2$. Formula (8) there gives
$$
                P_x^0(w)=c_0(2a^2-pDC)+h_1 a C-p h_2 C^2 .         \tag{5}
$$
This proves integrality. It also shows that $P_x^0$ vanishes modulo $p$ when $p\mid Q_0(w)$, since then $a=0\bmod p$.

Suppose $B=Q_0(w)$ is a unit at $p$. Then $-B$ is a nonsquare modulo $p$. Indeed the reduction of $w$ modulo the radical lies in the quadratic residue field of the division order and has trace zero there. A nonzero trace-zero element has square a nonsquare in $\mathbf F_p$. The two diagonal entries on de Rham cohomology are the two residue embeddings, and the unique root $\lambda$ of $-B$ congruent to $a$ modulo $p$ determines the CM type on the Hodge line. For the lift with that action the second coordinate of the eigenvector relation gives
$$
                   z=pC/(\lambda+a)\bmod p^2 .
$$
The comparison used here is the crystalline evaluation on the unramified thickening modulo $p^2$, equivalently the horizontal de Rham frame through first order. The logarithm relative to the prime-to-$p$ torsion lift of the residual image is divisible by $p$ and
$$
                 \frac{\log_E\phi}{p}\equiv c_0+h_1 C/(2a)\bmod p .
$$
The logarithm notation includes the subtraction of that torsion lift. Consequently
$$
                  \overline{P_x^0}(w)
                      = -2B\ \overline{\log_E\phi/p}.               \tag{6}
$$
If $w$ is transported through a prime-to-$p$ isogeny, the same formula applies at its marked target with the transported endomorphism. It is enough for the endomorphism to be integral at $p$ and rational on the lifted CM curve. One can clear a denominator by an integer prime to $p$ and use homogeneity.

## 2. Inert CM types on the larger lattice

For $L_0$ keep $B=Q_0(w)$ in the chosen unit residue classes modulo $4N$ for which $-B$ is split at $2,3,5$. Keep the marking scalar $\rho$ of $(1+w)/2$ at $N$ with $\rho^2-\rho+(1+B)/4=0\bmod N$. The $q$-weight requires $-B$ nonsquare modulo $q$. For each retained $B$ prime to $p$ write $-B=\Delta_F m^2$ with $\Delta_F$ fundamental. Both $p$ and $q$ are inert in $F$. In particular the orders under consideration are prime to $pNq$.

Every pair $(x,w)$ has a unique CM lift preserving the specified endomorphism. The endomorphism $\gamma=(1+w)/2$ has degree prime to $p$ because $-B$ is nonsquare there. In the horizontal parameter its deformation map has linear coefficient $(1+a)/(1-a)$ or the inverse according to the map convention, and this is different from one. The fixed equation thus has one unramified lift by Hensel's lemma, using the prime-to-$p$ kernel and the lifted target marking as in the smaller lattice construction. Its CM type must have eigenvalue congruent to $a$ as in Section 1. Conversely reducing a marked CM point with this chosen element and type recovers its unique lift. Hence the shell consists of the two types, each with a whole orbit at each order of conductor $c\mid m$. At each level prime the given root fixes a cyclic factor, and the order generated by $\gamma$ agrees there with the full endomorphism order. The marked automorphisms are scalar.

For each of the two types the local $q$-weight is the logarithm on the nonsplit torus of the transported $w$ at $q$. The full $q$-line sum is independent of the origin, by $a_q=0$ on these actual CM points and (6). It uses the same conductor functional throughout each class orbit. The two types add when both are included. In fact apply the Fricke isogeny to the marking and negate the transported element to keep the root $\rho$. The Fricke isogeny exchanges the two cyclic factors at the level primes, and negation of $w$ exchanges the two types. The logarithm of the image under $\phi$ changes sign by the negative Fricke eigenvalue, up to torsion. The nonsplit line logarithm also changes sign, up to the irrelevant choice of origin, by conjugation of the quadratic residue field. Thus the products agree.

## 3. Why the untwisted Selmer hypothesis applies here

For the inert fields in Section 2 we need the first moment of [the two-moment argument](../notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md) only at conductors prime to $p$. We give the checks for this change of field. The prime of $F$ over $p$ is generated by the rational integer $p$. Thus it splits in every ring class field of these conductors. The local restriction step at $p$ is consequently immediate. At the fixed bad places the field is still split. The residual elliptic representation over $F$ still contains Cartan squares and an interchange, since $F\ne\mathbf Q(\sqrt{-3})$ and the restriction is quadratic at most. The selection of auxiliary inert primes and the extra power-residue conditions for arbitrary class group therefore apply by the same argument of the wild cubic test. In particular the complex conjugation prescription is inert in both fields and the large scalar weights still separate translations and radicals.

The empty Hilbert trace is torsion by the same split Heegner hypothesis and order-two vanishing of $L(E,s)$. Hence the first auxiliary row vanishes through support two when $d\ge3$. At a tame ramification the finite correction in Sections 2 and 3 of the two-moment argument still applies. The fresh-prime test therefore kills the first fixed derivative, and the compensating acyclic prime supplies the relative logarithm even with a class group obstruction. Higher old conductor powers are handled by the same Hecke traces. Equivalently one can apply Section 1 of the smaller lattice construction with these splitting checks at $p$. Since $p$ splits over $F$ in the point fields, all the local logarithms land in $p$ times unramified integers. The map $\log_E/p\bmod p$ kills $p$-multiples. Formula (6) and the complete orbit description now show that every coefficient of $\Theta^0$ is zero modulo $p$ under $d\ge3$. The same result for $\Theta$ is (1) of the smaller lattice construction.

## 4. Exact coefficient exchanges

For clarity use an algebraic harmonic lift $P_x$ at each $x$ approximating the crystalline polynomial closely enough to preserve both residues on $L$ and on $L_0$ after (2). This is possible by approximation in the rational harmonic subspace, since there are only two fixed lattices and finitely many vertices. The $q$-isogenies transport both lattices isomorphically at $p$. Choose integral lifts of the line weights on all allowed $q$-residue classes, with zero on the omitted classes. We allow the assignment $A\mapsto w_{pA}$ instead of $A\mapsto w_A$, and similarly for any scalar power of $p$. This merely changes the labeling of the square roots in the logarithm rule and the choices of origins. In particular the mod-$p$ proof holds for every such lift. With fixed residue choices the sums are finite combinations of weight-$7/2$ harmonic theta components as before.

For $v\in L$ one has $p\mid Q(v)$ exactly when $v=pw$ with $w\in L_0$. Locally this follows from the square of the division radical being $p$ times the maximal order, and away from $p$ the two lattices are identical. Thus
$$
             Q(pw)=pQ_0(w),\qquad P_x(pw)=pP_x^0(w).
$$
For the first relation of (3), a residue $Q(v)\equiv B_0\bmod4N$ becomes $Q_0(w)\equiv p^{-1} B_0\bmod4N$. The old marking scalar equals $(1-p)/2+p\rho'$ for the new scalar $\rho'$. The weight at the matrix $A$ of $w$ is the old one at $pA$. All these changes preserve the allowed families.

Conversely $w\in L_0$ has $p\mid Q_0(w)$ exactly when $w\in L$. Then $Q_0(w)=pQ(w)$ and $P_x^0(w)=pP_x(w)$. The marking and matrix are unchanged and the norm residue again divides by $p$ modulo $4N$. This is the second relation of (3). These are coefficient equalities in characteristic zero, including the line polynomials after conjugation. They do not require integrality of a change-of-cusp operator at $p$.

Iterate the appropriate relation $v_p(n)$ times and apply the mod-$p$ vanishing at the final unit index. This proves (4). The criterion retains both types of study-prime behavior in one integrated series. Nonvanishing of its reduction on infinitely many study primes is still open.
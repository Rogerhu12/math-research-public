# The exact local span of one high layer, including ramified directions and anomalous residue

Keep $r=17$ or $19$, $A=X_0(r)$ and the notation of [the high-level nondivision result](R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md). Use a fixed embedding at the original exceptional $p$, and let $F$ denote the completion of the projective $r^u$-division field there. Put $K_0=\mathbf Q_{p^2}$, $\mathcal O_0=W(k)$, $k=\mathbf F_{p^2}$. Write $d=v_p\Delta_{\min}$. The local field is the same at every $u\ge1$:
$$
 F=K_0(p^{1/e}),\qquad
 \begin{array}{c|c|c}
 d&e&\delta\quad(e>1)\\ \hline
 0,6&1&\\
 3,9&2&v_p(J-1728)/2\\
 2,4,8,10&3&v_p(J)/3 .
 \end{array}                                                       \tag{1}
$$
For $e>1$, $\delta>1$ with denominator $e$ in lowest terms. Let $\mathcal G_u$ denote the closed $\mathbf Z_p$-span of **all sibling differences on the single level $u$** in $A(F)^{\wedge p}$. Equivalently use all the original centered $B_H$ there, since each is a sum of sibling differences and the difference of two siblings' centered points is $r$ times their difference.

**Theorem.** For every sufficiently high $u$, with threshold depending only on $p,r$,
$$
 \boxed{\displaystyle\mathcal G_u=
       A(K_0)^{\wedge p}\ \oplus\
              \bigoplus_{i=1}^{e-1}p^{i\delta}\mathcal O_0 .}       \tag{2}
$$
The first summand uses the inertia average, and the second is written in the formal logarithm coordinates of the kernel of that average, using any unramified invariant differential basis. Use powers of the fixed $p^{1/e}$ in (2). Thus the index in $A(F)^{\wedge p}$ is exactly
$$
                            p^{\,2\sum_{i=1}^{e-1}\lfloor i\delta\rfloor}.
                                                                    \tag{3}
$$
This identifies the module of [single-layer generation](R2119-any-one-sufficiently-high-sibling-layer-supplies-the-entire-local-input-for-all-the-other-high-layers.md) and gives a uniform threshold in the original curve at fixed $p,r$. The same right side in (2) contains the local classes of every sibling difference on **every** level. In particular the unramified part is full even when $A(k)[p]$ is nonzero. For ramified projective inertia the index is dictated by the actual depth of the original invariant.

## 1. Parameters and the upper bound

As in the high-level proof, rescale a minimal short equation by $p^{d/12}$, obtaining a good lift with special curve $C_0/\mathbf F_p$, supersingular with $k$-Frobenius $-p$. For $p>3$ and integral $J$, integrality of the two scaled coefficients and minimality give $d<12$ and at least one of $2\mid d$, $3\mid d$. The descent inertia acts through the special automorphism given by the scalar $\zeta_{12}^d$ or its inverse, of projective order $e=6/\gcd(6,d)$. The noncentral automorphisms at $0,1728$ are not scalar on $r$-torsion: for the order-three or order-four generator its eigenvalues are distinct for $r>3$, by its quadratic polynomial and determinant. A Frobenius fixing the scaling root acts by the trace-zero $p$-Frobenius of $C_0$, of projective order two. For $e=2$ this element cannot coincide projectively with the inertia generator, since it anticommutes on $r$-torsion with the order-four automorphism ($p\equiv3\bmod4$ by supersingularity at $1728$). For $e=1,3$ independence is immediate. This proves (1) already on $r$-torsion, and all higher projective levels lie in this same field by the scalar $k$-Frobenius and the same descent. The valuations in (1) have denominator $e$ since $v_pJ=3v_p(c_4)-d$ and $v_p(J-1728)=2v_p(c_6)-d$. The strict inequality $\delta>1$ follows from [sharp Gaussian contact](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md) and [sharp cubic contact, (2)](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md) at the first attained depth.

Choose a parameter $w$ on the deformation disc $\mathcal O_0[[w]]$ of the special curve with the special identification, adding a projective three-marking as in the high-level proof. For $e=2$ normalize the unit coefficient of $x$ in the short equation to its Teichmüller lift by a fourth root congruent to one, and let $w$ be the constant coefficient. For $e=3$ normalize the constant coefficient by a sixth root and take $w$ to be the coefficient of $x$. These are deformation parameters by the short Weierstrass presentation, since the roots congruent to one are unique. In the actual scaled equation the normalized unit coefficient before taking the root belongs to $\mathbf Z_p^\times$. Hence the actual parameter $z$ satisfies
$$
                 z=p^\delta\cdot u_0\quad (u_0\in\mathcal O_0^\times),
              \qquad z^e\in p^2\mathcal O_0
$$
in the ramified cases. When $e=1$ choose the parameter centered at the actual unramified good lift so $z=0$.

All the chains and their label maps lift on this disc, since the prime-to-$p$ projective structures are defined over $k$ and lift uniquely. A sibling difference is a map $D(w)$ to $A$ over the disc. The formal logarithm of $D(w)-D(0)$ has the form $\sum_{i\ge1}a_i w^i/i$ with $a_i\in\mathcal O_0$ by integration of the invariant differential. For $e>1$ the actual $z$ is an inertia eigenvector for a primitive character of order $e$. After removing the inertia average, the sum at $z$ lies in $\bigoplus_{i=1}^{e-1}z^i\mathcal O_0$: group terms by the exponent modulo $e$, using $\delta>1$ to absorb denominators. Modulo $p$ in this displayed lattice the first and, for $e=3$, second components are exactly $a_1$ and $a_2/2$ in the respective bases. The terms with indices larger by multiples of $e$ have an additional factor $p$.

Inertia acts trivially on the residue points. Since $e$ is a unit, the nontrivial part of $A(F)^{\wedge p}$ is formal, identified by logarithm with $\bigoplus_{i=1}^{e-1}p^{i/e}\mathcal O_0$; the invariant part is $A(K_0)^{\wedge p}$ by averaging. This follows also from the reduction exact sequence and exactness of the prime-to-$p$ average. Each $\mathcal G_u$ is stable under this average by the permutation action on labels. This proves the upper inclusion of (2), and the claimed index will follow from equality since the fractional parts of $i\delta$ permute the nonzero fractions with denominator $e$.

## 2. Varying two jets on one line level

Use the finite graph construction and the norm-one approximation of §§2–3 of the high-level proof with the finite base ring replaced by
$$
                   R=\mathcal O_0[[w]]/(p^2,pw,w^3).
$$
Start at the truncation of the universal deformation. We record jets of the maps on that disc; substitution of the actual parameter into the full maps is done afterwards. This ring has maximal ideal $(p,w)$ with cube zero and the divided powers of degrees two and higher given by $x^2/2$ and zero thereafter, compatible with the canonical ones on $p$. The same deformation and lifting arguments therefore apply. In particular the graph is finite, regular with reverse edges, and all specified terminal incoming edges are attained by nonbacktracking paths of all large lengths in the allowed parity. Every such path lifts to the universal disc by unique lifting of the lines, so its outputs over $R$ determine the constant modulo $p^2$ and the first two derivatives modulo $p$ of the corresponding actual map. Identifications respect the special marking, so a prescribed last pair of lines at the endpoint can be pulled back to the actual choices unambiguously.

As before work at the initial vertex or one neighbor to handle the two parities. At that chosen special target take its Hodge-line coordinate $X$ in the crystal basis of the high-level proof. For the reached deformation
$$
                  X=x_0p+x_1w+x_2w^2\in R,\qquad x_1\in k^\times .
$$
Indeed the tangent map of a prime-to-$p$ isogeny on the identified deformation spaces is invertible by the dual isogeny. The Hodge coordinate is also invertible on tangents by Grothendieck–Messing. Choose two outgoing lines with difference map of unit derivative as in §4 there. Write $D_0(w)$ for their output at this deformation.

Every norm-one transform of the displayed $X$ with the special three-marking fixed is accessible by even walks, using the same strong approximation with congruence modulo $p^2$ and modulo three. First take $b=0$ and $a$ any Teichmüller unit of norm one in matrix (4) there. On the tangent this replaces $x_1$ by $a^2x_1$. Therefore the linear coefficients of the difference outputs range over a nonzero multiple of $\mu_{p+1}^2\subset k^\times$ and span $k$ over $\mathbf F_p$. In fact the subgroup has size $(p+1)/2$ and its intersection with $\mathbf F_p^\times$ has size at most two, so it cannot lie on one $\mathbf F_p$-line.

Next, for any $b\in k$ lift it to $\mathcal O_0$ and choose $a=\sqrt{1+pbb^\sigma}\equiv1\bmod p$, where $\sigma$ is the nontrivial automorphism of $K_0$. The transformed Hodge coordinate in $R$ is exactly
$$
                  X_b=X+p b^\sigma-b x_1^2w^2 .
$$
It is obtained from the original $X$ by the base substitution
$$
                w\longmapsto w+p x_1^{-1} b^\sigma-x_1 b w^2 .
$$
This is an endomorphism of $R$ preserving its divided powers. By functoriality and uniqueness of the lift with that filtration, the new output is the same substitution into $D_0(w)$. Thus modulo $p$ it has unchanged linear term and its quadratic logarithm coefficient varies by a nonzero scalar times $b$. Moreover the constant term differs from $D_0(0)$ by a formal displacement of depth at least one with logarithm modulo $p^2$ equal to $p$ times a nonzero scalar times $b^\sigma$. Here and in these expressions any lift of a coefficient of $k$ can be used in a term killed by $p$.

For each of these finitely many vertices prescribe a terminal incoming edge whose reverse is outside the chosen pair of outgoing lines. By the graph fact all the comparisons are available on the **same** level for each sufficiently large length of the required parity. The two parities have their own choices as above. The first and second coefficient statements together now span the full reduction modulo $p$ of the nontrivial lattice in (2). Nakayama and the upper inclusion give equality on that lattice. The constant-term displacements, projected by the inertia average at the actual $z$, span the formal kernel $p\mathcal O_0$ in the unramified summand modulo $p^2\mathcal O_0$. Indeed the averaged higher terms of the logarithm start in degree $e$ in the ramified cases and so vanish modulo $p^2$, while $z=0$ in the unramified case. These differences are formal because their special fibers agree. A second application of Nakayama gives the entire unramified formal kernel.

## 3. The residue group even at an anomalous prime

It remains to generate $A(k)^{\wedge p}$. If nonzero this group has order $p$: the Hasse bound gives $|A(k)|\le(p+1)^2<2p^2$ and the formula $|A(k)|=(p+1)^2-a_p(A)^2$ gives $a_p(A)=\pm1$ if $p$ divides it, for large $p$. Hence $|A(k)|=p(p+2)$ and $|pA(k)|=p+2$.

Every geometric supersingular elliptic curve can be reached from the initial one by a walk of either parity in the underlying $r$-isogeny graph. We recall a justification. Use Deuring's correspondence for the maximal quaternion order, [Voight, *Quaternion Algebras*, Chapters 28 and 42](https://jvoight.github.io/quat-book.pdf). Each ideal class has an integral representative of $r$-power norm by strong approximation away from $r,\infty$. More explicitly, for an ideal of norm $m$ first take a rational multiplier of norm $1/m$ by the reduced norm theorem. At every finite prime other than $r$ one can choose a local multiplier of that same norm taking the ideal to the unit ideal, by local principality and surjectivity of the norm on maximal-order units. Approximate the quotients of the local multipliers by the rational one using norm-one strong approximation, then clear denominators at $r$ by a scalar $r$-power. This gives the required representative. One can instead prescribe the norm $r/m$ at that step, giving the other parity after the same denominator clearing. The resulting isogenies factor into $r$-steps. Every such walk starting at the scalar-Frobenius special curve transports that scalar, so all the required line choices are defined over $k$. The walks lift to the finite marked graph in §2, with no requirement on the final three-marking.

If all outgoing pair differences at every special curve were in $pA(k)$, all outgoing values there would have the same class in $A(k)/p$. Their sum is the fixed cuspidal torsion constant, so this class would be zero since $p\nmid r+1$. Thus every supersingular point on $X_0(r)$ would be in $pA(k)$. But by the Deuring mass formula the number of distinct such points is at least
$$
       \sum_{[C_0]}\frac{r+1}{|\operatorname{Aut}(C_0)/\{\pm1\}|}
                    =\frac{(r+1)(p-1)}{12}>p+2.
$$
Here we counted the orbits of the outgoing lines and used [the Eichler mass formula and supersingular correspondence, Voight, Chapters 25–26 and 42](https://jvoight.github.io/quat-book.pdf). All these points lie in $A(k)$ by the scalar-Frobenius realizations. The contradiction supplies a special vertex with a pair difference generating the residue quotient. Reach it in each parity and again prescribe an incoming edge avoiding the chosen pair in reverse. The finite graph argument gives that residue generator at every sufficiently high level. Averaging over inertia preserves it. Together with the full formal kernel already obtained, this completes (2) and (3).

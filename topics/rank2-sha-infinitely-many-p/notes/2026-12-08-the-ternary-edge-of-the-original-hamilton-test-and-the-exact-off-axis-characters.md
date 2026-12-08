# The ternary edge of the original Hamilton test and the characters on each of the other three edges

We keep the full toric vector of the [Hamilton comparison](2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md). At the study prime its four axes are permuted by the Hurwitz units. At the fixed old prime $3$, the four vectors sit on four distinct edges of a different tree. We determine exactly which ternary conductors a nondiagonal pairing can use.

Put $F=\mathbf Q_3$, $E=F(\delta)$ with $\delta^2=-3$, $G=\mathrm{PGL}_2(F)$, and $T=E^\times/F^\times$. The representations and test in question are
$$
 \pi=(\mathrm{AI}_{E/F}\theta_{300,3}),\qquad
 \Omega=\theta_{225,3}/\theta_{300,3}.
$$
The central character of $\pi$ is trivial. Each of $\theta_{300,3}$ and $\Omega$ has $E$-conductor exponent four, as proved by the valuation of the Kummer radicand in the Hamilton comparison. The conductor-discriminant formula therefore gives conductor exponent five over $F$ for $\pi$. This is its twist-minimal conductor. Indeed if a character of $F^\times$ has conductor $d\ge2$, pullback by the norm in a tamely ramified quadratic extension has conductor $2d-1$ (its positive upper break is multiplied by two). Tame and unramified twists have conductor at most one after pullback. None can cancel the conductor-four restriction of the inducing character. These arguments are invariant under switching the two characters of the induced parameter.

Let $e_0$ be the edge whose midpoint is fixed by $T$, with the lattice chain corresponding to the ideals of $\mathcal O_E$. Choose the basis in which
$$
 \delta=\begin{pmatrix}0&1\\-3&0\end{pmatrix}.
$$
The oriented edge group $I$ is the image of the Iwahori subgroup with lower-left entry divisible by three. Its full stabilizer is $J=I\cup\delta I$. The description of minimal odd-conductor supercuspidals gives
$$
 \pi=\mathrm{c\text{-}Ind}_J^G W
$$
for a very cuspidal type $W$ of level two. Its dimension is $3^2-3=6$. It is trivial on $J(2)$, the matrices with diagonal entries $1\bmod9$, upper-right entry $0\bmod9$ and lower-left entry $0\bmod27$. It has no nonzero vector fixed by the upper unipotents with upper entry in $3\mathbf Z_3$. Conjugating by $\delta$ gives the same assertion for the lower unipotents with lower entry in $9\mathbf Z_3$. We use these two precise levels below. [D. Prasad, *Trilinear forms for representations of GL(2) and local epsilon-factors*, §6, definition of very cuspidal, Theorem 6.1 and Lemma 6.3](https://www.math.iitb.ac.in/~dprasad/1990.pdf).

In the compact induction, the orthogonal fibers indexed by $G/J$ are attached to the unoriented edges. Fix the apartment through $e_0$ in the displayed basis and let $e_n=g_ne_0$, $g_n=\operatorname{diag}(3^{-n},1)$, $n\ge1$. Its edge-to-edge graph distance from $e_0$ is $n$. The unit subgroup of $T$ consists of the classes $1+a\delta$, $a\in\mathbf Z_3$. One has
$$
 g_n^{-1}(1+a\delta)g_n
 =\begin{pmatrix}1&3^na\\-3^{1-n}a&1\end{pmatrix}.
 \tag{1}
$$
Its determinant is a unit, and (1) stabilizes $e_0$ exactly when $a\in3^n\mathbf Z_3$. An element from the other coset $\delta\mathcal O_E^\times/F^\times$ exchanges the two components obtained by cutting at the midpoint of $e_0$, and therefore cannot stabilize $e_n$. The stabilizer inside $T$ is consequently $H_n=\{[1+3^na\delta]:a\in\mathbf Z_3\}$. It has index $2\cdot3^n$. Indeed the unit parameters are equivalent modulo $H_n$ precisely when they are equal modulo $3^n$. This is also the number of edges at distance $n$ from $e_0$ in the four-regular tree. Thus each positive-distance set is one $T$-orbit.

For any $n\ge1$, take $a=3^{n+1}u$ in (1). The resulting operator on $W$ is the lower unipotent with entry $-9u$. To see this in the group, multiply (1) on the right by the inverse lower unipotent. Its upper entry is $3^{2n+1}u$, its lower entry zero and its diagonal correction is divisible by nine, so the resulting matrix belongs to $J(2)$. The character $\Omega$ is trivial on these $1+3^{n+1}u\delta$ since their difference from one has $E$-valuation at least five. An $\Omega^{-1}$-eigenvector in the fibers at distance $n$ would accordingly have value in $W$ fixed by all lower unipotents of entry $9\mathbf Z_3$. Very cuspidality forces this value to be zero. Transitivity gives zero on that entire distance. This works as well for *every* toric character of conductor exponent at most four. On using the confirmed split Tunnell–Saito test for the physical $\Omega$ we obtain a line supported entirely on $e_0$.

The four Hurwitz axes give, at 3, exactly the four edges incident to the common maximal-order vertex. Every $\delta_r=h_r\delta h_r^{-1}$ ($h_r=1,i,j,k$) is integral, has trace zero, determinant three and square $-3$. Modulo three it has rank one and is nilpotent. Its kernel equals its image and gives the unique adjacent line whose edge is flipped. The stabilizer of the original edge in the tetrahedral group contains the three-cycle from $\mu_6$. The reduction of the tetrahedral group at this prime acts as $\mathrm{PSL}_2(\mathbf F_3)$: its kernel is a normal 3-subgroup (the principal projective congruence group is pro-3), while $A_4$ has no nonidentity normal 3-subgroup. The reduced norm-one matrices belong to $\mathrm{PSL}_2(\mathbf F_3)$, which also has order 12. Its action on the four lines is transitive. Thus the four integral representatives indeed carry $e_0$ to four distinct edges. In particular the four ternary factors of the global vectors are themselves mutually orthogonal in the unitary compact induction. This uses no averaging over a group generated simultaneously by $J$ and the tetrahedral group.

Fix one axis $s$ and a different one $r$. Relative to the $s$-torus, the $r$-vector lies on one distance-one edge. On the complete distance-one orbit the action is $\operatorname{Ind}_{H_1}^T(W|_{H_1})$, with the action in the fiber interpreted through (1). Here $a=3u$ and this fiber action is exactly the lower unipotent with entry $-3u$, since the upper entry $9u$ and the diagonal correction disappear in $J(2)$. It factors through the additive group $\mathbf Z/9\mathbf Z$. In the coordinates $[1+3u\delta]$, the group law modulo nine is addition, since the denominator of the exact sum is $1-27uv$. No character trivial on $3\mathbf Z/9\mathbf Z$ occurs by the lower-unipotent test. Diagonal matrices $\operatorname{diag}(d,1)\in I$ act transitively by conjugation on the six primitive characters of this lower-unipotent quotient, so all occur equally often. The dimension six gives multiplicity one for each. With $[T:H_1]=6$, abelian finite induction gives precisely six extensions of every one of these characters. This is the entire list of 36 characters of the distance-one orbit; a particular rotated vector can use a subset. All possible characters $\tau$ satisfy
$$
 \tau\big|_{\{[1+27u\delta]\}}=1,\qquad
 \tau\big|_{\{[1+9u\delta]\}}\ne1,\qquad
 9\mid\operatorname{ord}(\tau).
 \tag{2}
$$
The exponent statement here concerns restriction to the compact torus (indeed to $H_1$). Since the central units are trivial, $1+\delta^6\mathcal O_E$ acts trivially by the first equation while $1+\delta^5\mathcal O_E$ does not by the second. The exact local conductor is $\delta^6$.

Consequently the nondiagonal scalar $B$ of the Hamilton four-axis matrix uses only characters of exact ternary conductor $\delta^6$ after decomposition on its own torus. Projecting any such off-axis vector back onto the physical complete ternary line gives zero. The tame prime-to-$3$ factors can impose additional constraints on the 36 choices. No rational sextic twist $E_d$ of the indicated CM elliptic curve can be either factor of this nondiagonal toric decomposition: each of $\theta_d/\theta_{300}$ and its conjugate has order dividing six, whereas the ternary character of either prospective factor in $\vartheta\tau,\ \vartheta/\tau$ has order divisible by nine relative to $\vartheta$. Equality of induced CM newforms also permits conjugation, but at the fixed weight-two infinity type the conjugate inducing infinity type cannot be identified by a finite character, so this creates no exception. In particular the second scalar is not supplied by any of the fixed rational rank-one neighboring pairs. This does not evaluate the diagonal scalar $A$, which in the Hamilton comparison remains the full original signed derivative of $E_{225}$ up to a nonzero factor.

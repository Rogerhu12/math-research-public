# R1322 — 导子三的原 Heegner 归位与完整第一壳

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-conductor-three-heegner-return-and-the-full-nonmaximal-first-shell.md)。以下保留全部证明正文。

# The conductor-three Heegner return and the full nonmaximal first shell

Put $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $B=E_{-8}$, $E=E_{-648}$ and $A=E_{-72}$. Use the two physical Heegner systems and their complete tame torus lines from [R1290](R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md). The characters on the two lines are $\eta$ and $\chi=\eta^{-1}$, where $\eta$ cuts out $K(\sqrt[3]3)/K$. We work at sufficiently large study primes, outside the denominators of finitely many fixed maps and local parameters. The three-adic data in the following argument are independent of the study prime.

## The descending neighbor on both old lines

Use the basis $(1,\delta)$ of $\mathcal O_{K,3}$. Let $a$ denote the horizontal neighbor of the maximal vertex $v$, represented by the direction of $\delta$ in the reduction of its lattice modulo three. The following matrices specify a descending neighbor $b$:
$$
 D=\begin{pmatrix}0&-3\\1&0\end{pmatrix},\qquad
 h=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 g=hD=\begin{pmatrix}-1&0\\0&-3\end{pmatrix}.
$$
The element $D$ is toric and exchanges $v,a$. The element $h$ fixes $v$ and sends $a$ to $b$, whose lattice is $\langle1,3\delta\rangle$. Its multiplier order has conductor three. The ring class number formula gives $h(-27)=1$ since the index on unit groups is three. Its $j$-invariant is $j_c=-12288000$. On the marked modular curve all other local data stay as in R1290.

Write $T=K_3^\times/\mathbf Q_3^\times$ and $P_\rho=\int_T\rho^{-1}(t)\pi(t)\,dt$ with Haar mass one. On normalized toric vectors $f_B,f_E$, the first two local coefficients are
$$
             P_\eta\pi_B(g)f_B=\tfrac13 f_B,\qquad
             P_\chi\pi_E(g)f_E=0.                                      \tag{1}
$$
Here and below the second formula concerns the untranslated reference vector.

For the first computation $B$ is locally the square twist of $y^2=x^3+1$ by $-2$. Its conductor-two irreducible tame Weil parameter is induced from the unramified quadratic extension. Equivalently the split representation is the compact induction from the stabilizer of $v$ modulo the center of the inflated two-dimensional cuspidal representation $\sigma$ of $\mathrm{GL}_2(\mathbf F_3)$ with its central character extended trivially. The irreducibility and depth-zero parameter are calculated in [the two packets](../notes/2026-12-07-the-two-toric-packets-and-the-first-wild-character-on-one-fixed-quaternion-lattice.md). In this model different tree vertices have orthogonal fibers. On a unipotent subgroup of order three, $\sigma$ is the sum of its two distinct nontrivial characters. Cuspidality excludes the trivial character, and diagonal conjugation exchanges the other two.

The $T$-orbits of vertices are the shells about the midpoint of the edge $[v,a]$. On each of its two sides there are $3^k$ vertices at distance $k$ from the nearest endpoint. Indeed the stabilizer of the vertex with lattice $\langle1,3^k\delta\rangle$ is $T_k=(\mathbf Z_3+3^k\mathcal O_{K,3})^\times/\mathbf Z_3^\times$, of index $3^k$ in the unit torus, and the uniformizer exchanges sides. The image of this stabilizer at the fiber is the full residual unipotent group, with kernel $T_{k+1}$. Explicitly multiplication by $1+3^k z\delta$ in the displayed basis has lower-left entry $z$ and upper-right entry $-3^{2k+1}z$. The conductor exponent of $\eta$ in $K_3$ is four, by the discriminant of $X^3-3$ and the induction conductor formula. It is nontrivial on $T_1$, trivial on $T_2$. Thus the torus eigenspace vanishes at $k=0$, is a line at $k=1$ on the chosen representative fiber, and vanishes at $k\ge2$. The complete vector is supported on six vertices with equal squared norm $1/6$.

The six vertices for the original edge and those for its $h$-translate have just two vertices in common. On the $v$ side these correspond to $\langle(1,r),3(0,1)\rangle$ for $r=1,-1$. Put $u_r=1+r\delta$. Multiplication by $u_r$ sends the lattice of $b$ to the indicated vertex. The matrix $h$ interchanges these two vertices. One finds
$$
        u_{-1}^{-1}h u_1=\begin{pmatrix}-1&2\\0&-1\end{pmatrix}.
$$
In the basis $(1,3\delta)$ its upper right entry becomes $6$, so its residue is central and acts trivially. Moreover $(1+\delta)/(1-\delta)=(-1+\delta)/2$ is a global unit. Its $\eta_3$-value is one by the product formula, as all other local components of $\eta$ are unramified. Hence the phase transporting the two toric fibers is the same. The reverse transport also contributes positively because $h^2=-1$. The sum of the two inner products is $1/3$. Finally $\eta_3(D)=1$ since $D^2$ is central and the character has order three. This proves the first identity.

For the second, write the local Weil parameter as the ramified induction of $\varphi_E=\varphi_B\eta$ and choose its conjugate if necessary so that its character on principal units is $\chi$. The conductor exponent of the inducing character is four. Its level-three parameter is minimal: the leading character has odd level over the ramified quadratic extension, so cannot be canceled by a norm pullback from $\mathbf Q_3$. In detail, on $1+z\delta^3$ modulo $1+\delta^4\mathcal O_{K,3}$ conjugation negates $z$, whereas a norm pullback is invariant. In the odd-level ramified simple-stratum description the representation is compactly induced by a character $\lambda$ of $J=K_3^\times U_{\mathfrak A}^2$, where $\mathfrak A$ is the hereditary order of the ramified edge; see [File–Martin–Pitale, §5, p. 282](https://msp.org/ant/2017/11-2/ant-v11-n2-p01-p.pdf). The inducing character restricts to the chosen admissible-pair character on $K_3^\times$. The local-Langlands rectifier is tame, so this restriction equals $\chi$ on principal units; see [Bushnell–Henniart, essentially tame correspondence II](https://doi.org/10.1112/S0010437X05001363). Since the center acts trivially, it equals $\chi$ on all units. Its remaining value on $D$ leaves two possibilities, $\chi$ and $\chi\nu$, where $\nu(D)=-1$ is the unramified quadratic character trivial on the center. The former is admissible on the split algebra by R1290 and the latter is inadmissible: the two constituents of $\mathrm{BC}(\pi_E)\chi$ have conductors one and four, so replacing $\chi$ by $\chi\nu$ multiplies its epsilon factor by $(-1)^{1+4}$. The Rankin induction and central character constants in the toric dichotomy are the same for these two tests. The vector supported on $J$ is itself a torus eigenvector for $\lambda|_T$. The dichotomy and multiplicity one therefore identify it with the old $\chi$-line. Every element of $J$ preserves the unordered central edge. As $g$ takes it to a different edge, the supports of this vector and its $g$-translate are disjoint. This gives (1).

Use the original $B$ map at the descending neighbor. For the reference use the pullback of the original $E$ map by the fixed reverse degree-three correspondence, namely $f_E^c=\pi_E(g^{-1})f_E$ on a common sufficiently fine level. Both actual projectors there are for $T_c=g^{-1}Tg$, with characters transported by conjugation. In particular
$$
 P^{c}_\eta f_B=\tfrac13\pi_B(g^{-1})f_B,\qquad
 P^{c}_\chi f_E^c=\pi_E(g^{-1})f_E.
$$
This follows from $P^c_\rho=\pi(g^{-1})P_\rho\pi(g)$. Evaluating a vector at CM coordinates $[z,tg]$ applies $\pi(g)$ before evaluation at $[z,t]$. This formula for the entire torus, valid on the common fine modular tower, commutes with the separate right actions at the study prime, the physical CM projectors and the transports to $A$. Cusp normalizations can only introduce torsion, removed upon taking the group logarithm or after a fixed clearing. Thus the two projected point systems at every study-prime layer are the original ones multiplied respectively by $1/3$ and $1$, including their stabilization factors. In particular $F_c=F/3$ and the signed derivative criterion for the whole usual primary group is preserved. This argument gives a nonzero numerator return before testing its derivative. It also explains the necessity of the indicated return map on the reference.

## Coarse coordinates and first-shell precision

At every sufficiently large inert $p$, put $d=p+1$ and let $Y=j-j_c$. Both the source and the target characteristic-zero centers have coarse value $j_c$ (the class number is one); use the actual conjugate return mark at the target. Away from finitely many $p$, these coordinates are étale integral parameters on the two fine disks: $j_c$ reduces to neither $0$ nor $1728$ and the old level is prime to $p$. A degree-three isogeny prime to $p$ identifies the two relevant $p$-divisible deformation spaces with the corresponding maximal-order ones. The two horizontal eigendirections are transported by this isogeny. The centered projected logarithm $L(Y)$ is the one for $B$ with the first coefficient of (1) and all cusp and old character conventions just given. In particular $L(0)=0$, $L'$ is integral outside a fixed finite set by smoothness and the invariant differential, and $\sum_H L(y_H)=0$ by the true complete $T_p$ relation.

Write
$$
 \Psi(X,Y)=\Phi_p(j_c+X,j_c+Y),\quad H(Y)=\Psi(0,Y),\quad
 U(Y)=(Y^d-H(Y))/p .
$$
There are $d$ distinct quotient $j$-invariants since the base order has units $\{\pm1\}$, the prime is inert, and local orders away from $p$ stay unchanged. Indeed extension of ideals to the order of conductor three maps the conductor-$3p$ classes onto the unique base class, with kernel of order $p+1$. Thus $H(Y)=H_{-27p^2}(j_c+Y)$. Every root $y_H$ has valuation $1/d$ by transport of the fine disk in [R1308](R1308-the-algebraic-hecke-boundary-of-the-complete-first-shell-integral.md), using the unit derivative of the coarse parameter. The polynomial is Eisenstein at $p$. In particular $U$ is integral, $U(0)$ is a unit and $y_H^d=pU(y_H)$. An independent comparison with the maximal-order polynomial is the exact resultant
$$
 H_{-27p^2}(Z)H_{-3p^2}(Z)=
       \operatorname {Res}_X(H_{-3p^2}(X),\Phi_3(X,Z)).
$$
At conductor $p$ each class has a single horizontal neighbor at the ramified prime three and three descending neighbors. The horizontal ideal permutes the classes. Each class at conductor $3p$ has one inward neighbor, proving all multiplicities.

Put $A_1=\partial_X\Psi(0,Y)$, $A_2=[X^2]\Psi$, $A_3=[X^3]\Psi$. The Kronecker congruence implies $A_1\equiv-Y\bmod p$, since $j_c$ is rational integral. Thus $v(A_1(y))=1/d$, and the boundary term in (5) of R1308 is literally $\sum_y L(y)\log_p(A_1(y)/y^d)$ in the source and target $j-j_c$ coordinates. There is no assumption that $A_1(0)$ is divisible by $p^3$.

Let $\tau_t(Y)$ denote the horizontal period ratio on the target and let $S(X)=X/\tau_s(X)=s_0+s_1X+s_2X^2+\cdots$ in the predecessor algebraic CM frame. These first coefficients come from the same fixed algebraic de Rham connection and its CM eigenbases; Taylor recursion to this fixed order introduces at most finitely many bad primes. Put $D_0(Y)=\tau_t(Y)H(Y)/Y$. The zeros and poles through the first shell imply that $D_0,D_0^{-1}$ are analytic for $|Y|<p^{-1/(dp)}$. Indeed the prime-to-three-change of study-prime deformation parameter has integral inverse and preserves all valuations in the open disk; the next quasi-canonical shell has valuation $1/(dp)$. On every strictly smaller closed disk the normalized unit $D_0/D_0(0)$ has Gauss norm one, since it and its inverse are analytic and it has no zeros. The Gross–Hopkins shared projective change on the complete marked correspondence gives $\tau_t(Y)\tau_s(X)=c$ on every inverse branch about a root $y$. The same $c\ne0$ occurs for all $d$ branches; transport by the fixed degree-three isogeny commutes with all cyclic $p$-quotients. 

Here is a polynomial prescription using characteristic-zero arithmetic. In the finite jet algebra $K_p[Y]/(H^3)$ invert $Y$ and $A_1$, which are nonzero at every geometric root of $H$. Take the polynomial representative $P$ of degree $<3d$ of
$$
 Y^{-1}\left[s_0 A_1-(s_1+s_0 A_2/A_1)H+
  (s_2/A_1+s_0A_3/A_1^2-s_0A_2^2/A_1^3)H^2\right].             \tag{2}
$$
Here the finite algebra has nilpotents; its reduced quotient by $H$ is étale. At every root the local inverse has
$X=-H/A_1-A_2 H^2/A_1^3+O(H^3)$.
The equality $H/X=-A_1-A_2X-A_3X^2+O(X^3)$ and multiplication by $S(X)$ give (2) up to the common factor $-c$. In particular the $s_1 A_2$ contributions in the quadratic coefficient cancel.

For precision let $R$ be the analytic division remainder of $D_0/D_0(0)$ by $H^3$ and $Q$ its quotient. The jets give $R/R(0)=P/P(0)$ and in particular $P(0)\ne0$. To check the last fact and the useful integral bounds, take norm on disks of radii between $p^{-1/d}$ and $p^{-1/(dp)}$. Division by the distinguished monic polynomial gives $v([Y^i]R)\ge-i/(dp)$, $v([Y^i]Q)\ge-(i+3d)/(dp)$ upon passage to the upper radius. Over the fixed good unramified base all degrees $i<3d$ in $R$ are integral, and $R(0)=1+O(p^3)$, since $Q(0)$ is integral. On the scaled unit disk $Y=\pi z$, $\pi^d=p$, $H^3Q/R$ belongs to $p^3\mathcal O\langle z\rangle$ by these bounds. On $|Y|\le p^{-1/(2d)}$ the logarithm of $1+H^3Q/R$ exists and has norm at most one. In the integral of this logarithm against $L'$ the coefficient of $z^{m-1}$ has valuation at least $\max(3,(m-1)/(2d))$. Integration contributes $\pi/m$. For $m<p^2$, the valuation is strictly larger than two; for $m\ge p^2$ the growing linear bound also gives a value strictly larger than two for $p$ sufficiently large. The full unramified trace therefore changes by a multiple of $p^3$ if $\log(D_0/D_0(0))$ is replaced by $\log(P/P(0))$ in the integrated expression. The constant from the normalizations contributes zero by $\sum_yL(y)=0$.

Write $T_m=\sum_{H(y)=0} y^m$ and $L=\sum_{m\ge1}l_m Y^m$. For $G(Y)$ analytic on the shell set $\mathcal T(G)=\sum_y G(y)$. The complete three-digit formula is
$$
\begin{split}
 C_{p,c}\equiv{}&
   -p\sum_{m\ge1} l_mT_m/m
   -\sum_{i,j\ge1} l_{i+j}T_iT_j/j\\
 &-\mathcal T\!\left(\int_0^Y \log(P/P(0))\,dL\right)
   +\frac p d\,\mathcal T\!\left(L\log(U/U(0))\right)
                         \pmod {p^3}.                                  \tag{3}
\end{split}
$$
Here $C_{p,c}$ includes the same old reference and the coefficient $F_c'(0)$. To see the formula, R1308 gives the regular differential $dG=L\,d\log\tau_t+\sum_y L(y)d\log(1-Y/y)$. Substitute $\tau_t=YD_0/H$. The divided difference $(L(y)-L(Y))/(Y-y)$, integrated monomial by monomial at all roots, contributes $-d\sum_m l_m T_m/m$ and the displayed double sum. The $L/Y$ term contributes one more $\sum_m l_m T_m/m$. The shared period equality at the roots identifies the boundary logarithm with $\log D_0(y)-p\log y$ up to a constant. Integration by parts gives (3) with $D_0$ in place of its polynomial replacement, using $y^d=pU(y)$ and the vanishing unweighted sum. The preceding estimates give the congruence for $P$.

All four terms in (3) can be computed through total degree $8d$ with no resulting loss modulo $p^3$. In fact $v(T_m)\ge\lceil m/d\rceil$, $v(l_m)\ge-v_p(m)$, and both $P/P(0)$ and $U/U(0)$ are integral units on the open disk with integral logarithmic derivatives. A degree-$m$ term of either integrated logarithmic expression or product has valuation after trace at least $\lceil m/d\rceil-2\lfloor\log_p m\rfloor$, including both a possible logarithm and a possible integration or elliptic logarithm denominator. The double sum obeys the same bound with $m=i+j$ since $\lceil i/d\rceil+\lceil j/d\rceil\ge\lceil m/d\rceil$. The bound is at least three for $m>8d$ for all sufficiently large $p$: up to $p^2$ use the bound $9-2$, and on $[p^a,p^{a+1})$, $a\ge2$, use $p^a/(p+1)-2a$. Thus (3) retains, in particular, the terms at $p,2p$ and the further multiples of $p$ in this range. The input $L$ includes the original full old projector, and the reference return above ensures that the left side is the original derivative scaled by $1/3$. The formula supplies a finite test at every sufficiently large inert prime. Nonvanishing at infinitely many primes remains open.

## Newton traces at the indices divisible by the study prime

Let $\mathcal D=Y\partial_Y$, $R_*=P/P(0)$, $V=U/U(0)$. The reciprocal polynomial of the complete $d=p+1$ shell is $1-pZ^d U(1/Z)$. Taking its formal negative logarithm gives the exact identity
$$
 \frac{T_m}{m}=\sum_{k\ge1}\frac{p^k}{k}[Y^{kd-m}]U(Y)^k .
$$
For fixed $m$ only $k\le m$ contribute since $\deg U<d$. Therefore (3) also has the following shorter exact-precision reading:
$$
\begin{split}
 C_{p,c}\equiv{}&
 -p^2[Y^d]U L-p^2[Y^{2d}]L U(dU-\mathcal D U)\\
 &-\sum_{k=1}^{3}\frac{p^k}{k}[Y^{kd}]U^k(\mathcal D L)\log R_*\\
 &+\sum_{k=1}^{2}\frac{p^{k+1}}{kd}[Y^{kd}]U^k\mathcal D(L\log V)
                                      \pmod{p^3}.                           \tag{4}
\end{split}
$$
In the first sum of (3) retain only $k=1$. In its double sum substitute the identity for both $T_i/i$ and $T_j/j$. Only the two $k=1$ choices survive, and the factor $i$ in $T_i$ produces $dU-\mathcal D U$. In the integrated expression $m$ cancels upon applying $\mathcal D$ to the primitive. In the last term the same $m$ differentiates the full product. For these omissions one can first use the established $8d$ cutoff before any interchange. For degrees $m\le8d<p^2$ the coefficients of $L$ are integral by the height-two formal group argument from R1312: all coefficients of $[p](../notes/z)$ below degree $p^2$ are divisible by $p$, and inductive use of $\log_A[p]=p\log_A$ gives integral logarithm coefficients in this range. All coefficients of $\log R_*,\log V$ here have valuation at least $-1$. The factor $p^k/k$ with $k\ge4$ has valuation at least four for all sufficiently large $p$, including $k$ divisible by $p$. This proves the displayed cutoffs in both logarithms, with the additional external $p$ in the last term. The remaining coefficients with $k\le3$ cannot see degrees above $3d$.

In particular the apparent divisions by $p$ and $2p$ in integrating the original $8d$-term polynomial need no arbitrary choice of a lift: they are exactly contained in the Newton trace. Logarithmic coefficients at exponents divisible by $p$ still need the precision prescribed by (4). If a centered differential has the global-unit symmetry of the original maximal-order marking, its primitive has no terms in degrees one and two there: multiplication by a cubic unit acts on the deformation tangent through a primitive cubic root, and the old characters together have value one on the global unit. Its order of vanishing is preserved under the true reverse three-isogeny between the fine deformation disks. Consequently the coefficient with exponent $p$ in either logarithm cannot enter $[Y^d](\mathcal D L)\log R_*$ or $[Y^d]U\mathcal D(L\log V)$ through a term of $L$ of positive degree less than three. The terms at multiples of $p$ in the remaining rows of (4) have not been discarded.

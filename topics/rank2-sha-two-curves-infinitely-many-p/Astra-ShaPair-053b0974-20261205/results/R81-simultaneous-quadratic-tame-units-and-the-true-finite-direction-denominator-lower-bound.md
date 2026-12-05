# A simultaneous quadratic tame unit and a denominator lower bound for every finite set of compact Hecke directions

Use the compact weight-one section $f$ of R65, the true ordinary Igusa coordinate of its Schwarz supplement, the two signed Jacobi functions $P_d$ of R43, and $T_\gamma$ and the fixed good smooth parameter/frame of R77. Write $P_{d,n}$ for the $n$th derivative at zero. The statements below about the compact target and finite sets are unconditional. The last application concerns the compatible sources supplied by R77 under its usual-Sha hypothesis.

**Theorem.** For any finite list of the R77 directions $\gamma_i=\alpha_i/\bar\alpha_i$, whose distinct prime norms $\ell_i$ avoid $2,3,73,137$, there is a Chebotarev set of rational primes of density $\delta=2^{-6-m}$, with $m$ the size of the list. For all its sufficiently large primes $p$,
$$
  p\equiv1\bmod8,\qquad (\ell_i/p)=1,\qquad
  P_{137,(p-1)/2}P_{219,(p-1)/2}\in\mathbf Z_p^\times.                    \tag{1}
$$
These primes need only the Gaussian ordinary condition and omission of a fixed bad set; complete splitting in the larger fixed field of R78 is not imposed or used here. In the entire quadratic tame character at this same study prime, each of the two actual old-marked Amice measures has unit mass. In particular they have simultaneous unit moments at the explicitly specified degree.

Suppose that at each degree bound $H$ there are source jets $Y_i^{[H]}$, in the fixed smooth algebraic frame over a number field, with
$$
    f=\sum_{i=1}^m (T_{\gamma_i}-1)^{r_i}Y_i^{[H]}\pmod {z^{H+1}},
       \qquad r_i\ge1.                                                        \tag{2}
$$
These jets can vary arbitrarily with $H$. If $d_H$ is any positive rational integer making every coefficient through $H$ integral at the good places, then
$$
  v_p(d_H)\ \ge\ (H+1)/(p-1)-1/2
  \quad(p\text{ as in the theorem}),\qquad
  \liminf_{H\longrightarrow\infty}\frac{\log d_H}{H\log H}\ \ge\ \delta.
                                                                            \tag{3}
$$
Thus one exponential-size denominator in R77 forces infinitely many of its compatible inputs to be nonzero. At one fixed complex embedding the resulting series of output terms fails to converge locally uniformly on any common disk about zero.

## The actual tame character

Put $K=\mathbf Q(i)$, $p=\pi\bar\pi$ with $(\pi)$ selected, $\chi(x)=(x/p)$ on $\mathbf F_p^\times$, extended by zero on $p\mathbf Z_p$. Put $m_d(a)=\mu_d(a+p\mathbf Z_p)$ in the unramified integer ring $W$, and $A_d=\sum_{a\ne0}\chi(a)m_d(a)$. R43's [complete primitive-ray identity, (5)](R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md) before projecting to the principal group gives
$$
  e_d\,\bar\pi\, A_d^2=\sum_{u\ne0}\chi(u)V_d(x_1(u))=2\Theta_{d,p}(\chi).   \tag{4}
$$
Indeed the parent is $V_d(x_0)=0$. Multiplication by $\chi(u)$ and summation of $m_d(tu)m_d(t)$ gives $A_d^2$ since $\chi^{-1}=\chi$. The old sign is $e_{137}=1,e_{219}=-1$. The integer $\Theta_{d,p}(\chi)$ is the full old class sum [R36 (3)](R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md) evaluated on the indicated tame character before the principal quotient. The global Gaussian unit quotient has order two, preserved here since $\chi(-1)=1$. The extra dyadic uniformizer ratio is $i$, on which $\chi=1$ since $p\equiv1\bmod8$.

In the class-number-one unit presentation the split ratio $u=t_+/t_-$ has $\chi(u)=\chi(t_+t_-)$, so globally the extra ring class character is $\chi_p\circ N_K$, with $\chi_p$ the rational quadratic Dirichlet character of discriminant $p$. This equality can be checked on all the unit representatives: its only nontrivial unit factor is the pair at $p$, and it is trivial on rational ideles. At 2 its value on $1+i$ is $(2/p)=1$. At the inert old place 3 the extra unramified character is trivial since the norm of the uniformizer is $3^2$. At the split old places 73 or 137 the prescribed character is ramified on the units, so every nonzero-valuation shell in the fixed neighbor integral vanishes separately, irrespective of the new unramified value. The archimedean type and dyadic line are unchanged.

At the split place $p$ the nontrivial character of conductor $p$ gives the same normalized integral $p/(p-1)^2$ as in [R16 (4)–(6)](R16-fixed-definite-integer-square-and-full-angular-energy.md). Its proof uses only the vanishing of the sum of a nontrivial character on the units, the distance-two matrix coefficient at units outside $1+p\mathbf Z_p$, and constant distance on each nonunit shell. The order of the character is immaterial. For $d=137$ R36 gives the identical calculation with its one marked neighbor at 137; for $219$ the two marked neighbors are still at 3 and 73. Thus the published Waldspurger normalization gives $|\Theta_{d,p}(\chi)|^2=c_d p\,L(E_{dp},1)^2$ with $c_d>0$ fixed (with the fixed periods absorbed). Indeed the two conjugate factors are equal for the quadratic norm character, and each is the rational twist of the original $E_d$. The sign of the rational functional equation is $+1$ in both cases by the congruent-number root-number formula: $137p\equiv1$ and $219p\equiv3\bmod8$.

Each old signed class value is an integer from a fixed alphabet. The class group has $A_d(p-1)/2$ elements with $A_{137}=136,A_{219}=288$. Thus $|\Theta_{d,p}(\chi)|\le C_dp$. Moreover (4) forces its $p$-valuation, when finite, to be even: $\bar\pi,2$ are units and $A_d$ belongs to the integer ring of a discretely valued unramified coefficient field. Therefore nonvanishing of $L(E_{dp},1)$ implies that $\Theta_{d,p}(\chi)$ and $A_d$ are units for all sufficiently large $p$. Euler's criterion, including zero on nonunits, now gives
$$ A_d\equiv\int x^{(p-1)/2}\,d\mu_d(x)
      =\Omega^{(p-1)/2}P_{d,(p-1)/2}\pmod p .                              \tag{5}$$
The ordinary formal-group period $\Omega$ is a unit.

## A simultaneous supply of prime twists

Let $F=\mathbf Q(\zeta_8)$ and impose splitting in $F$. Impose the three quadratic signs
$$
       (137/p)=(73/p)=(-3/p)=-1,\qquad
       \left(\frac{1+i}{p}\right)=-1,
       \qquad (\ell_i/p)=1\quad(1\le i\le m).                                \tag{6}
$$
For $137$ the square root $i=37$ modulo 137 gives $(1+i\,/137)=(38/137)=1$. For primes $1\bmod8$ the sign of $1+i$ is independent of the choice of $i$, since the ratio under conjugation is $-i$, a square. The class of $1+i$ is nonsquare in $F=\mathbf Q(i)(\sqrt2)$: neither $1+i$ nor $(1+i)/2$ is a square in $\mathbf Q(i)$ by the odd valuations $1,-1$ at $1+i$. All odd-prime classes $137,73,-3,\ell_i$ are independent of this dyadic class and of each other by their valuations at the separate odd primes of $F$. Hence adjoining their square roots and $\sqrt{1+i}$ to $F$ gives degree $2^{m+4}$ over $F$. Its extension over $\mathbf Q$ is normal: conjugation sends $1+i$ to $-i(1+i)$ and $-i$ is a square in $F$. Each squareclass in the indicated basis is invariant under $\operatorname{Gal}(F/\mathbf Q)$, so the element in the relative group prescribing all signs is central in the full Galois group. Its Chebotarev set has density $1/(4\cdot2^{m+4})$.

For $n=137p$, the two primes are $1\bmod8$. Their graph has precisely one edge since $(137/p)=-1$. The product of their two $(1+i/\cdot)$ symbols is $-1$. Ouyang–Zhang, Corollary 1.3, gives rank zero and usual $2$-primary Tate–Shafarevich group $(\mathbf Z/2)^2$. Thus the $2^\infty$-Selmer corank is zero and the rank-zero CM converse of Burungale–Tian, Theorem 1.1, applied at **2**, gives $L(E_{137p},1)\ne0$.

For $n=219p$, the discriminant of $\mathbf Q(\sqrt{-n})$ is the product of the three prime discriminants $-3,73,p$. The two off-diagonal symbols for the pair $(-3,73)$ are $+1$ since $73\equiv1\bmod12$. The two remaining pairs both have symbols $-1$ in either orientation by (6) and reciprocity. With the diagonal chosen for zero row sums the Rédei matrix is
$$\begin{pmatrix}1&0&1\\0&1&1\\1&1&0\end{pmatrix};$$
its rank two gives zero $4$-rank. In particular $g(219p)=\#2\operatorname{Cl}(\mathbf Q(\sqrt{-219p}))$ is odd. To apply the analytic statement directly, all nontrivial decompositions in Tian–Yuan–Zhang, Theorem 1.1, have a factor $d_i>1,\ i>0$, congruent to $1\bmod8$. Such a factor has only primes $1\bmod8$, since the remaining prime is 3, and its $g(d_i)$ is even by their proof of Corollary 1.6. Their normalized analytic square root is therefore odd; in the positive-sign class $3\bmod8$ this gives $L(E_{219p},1)\ne0$. This proves (1) by (4) and (5). The two rank-zero twists here vary with $p$.

## One genuine common denominator in all places

At an ordinary prime (6) the R65 Igusa expansion of the compact section in $x=q-1$ is the bounded Amice transform of $\Omega$ times the multiplicative convolution of the two $\mu_d$. Its integral against $\chi$, extended by zero on nonunits, is $\Omega A_{137}A_{219}$, a unit. The normalized true direction $T_{\gamma_i}$ in this frame sends $x$ to $(1+x)^{\gamma_i}-1$, hence on measures it acts by pushforward by multiplication by $\gamma_i$. At either split embedding $\chi(\gamma_i)=(\ell_i/p)=1$. It follows that $\chi$ annihilates every positive difference $(T_{\gamma_i}-1)^{r_i}$ of any bounded measure, also after division by a constant integer.

For a fixed $H$ take the polynomial representatives in the fixed good smooth frame of the jets in (2). In the true integral ST parameter and frame their products by $d_H$ are bounded on the full open disk. This uses only the integral smooth-to-Igusa change of frame and parameter with invertible constant and tangent from R65/R77. Let $R_H(x)$ be $f$ minus the finite sum of differences of these polynomial representatives, all in the Igusa frame. Then $d_H R_H(x)\in x^{H+1}W'[[x]]$ for integral coefficients $W'$ (a fixed finite local coefficient extension of $W$ is harmless). The normalized quadratic additive Fourier functional is
$$
   \mathcal L_\chi(B)=\frac1{\tau(\chi)}
       \sum_{a\in\mathbf F_p^\times}\chi(a)B(\zeta_p^a-1),\qquad
     \tau(\chi)=\sum_{a\ne0}\chi(a)\zeta_p^a.
$$
It equals the integral against $\chi$ by character orthogonality, and $v_p(\tau(\chi))=1/2$ since $\tau(\chi)^2=p$. All the bounded differences contribute zero, so $\mathcal L_\chi(R_H)$ is the same unit. Each evaluation of $d_H R_H$ has valuation at least $(H+1)/(p-1)$, proving the local bound in (3) for this very $d_H$. Summing over the specified primes $p\le H$ proves (3) by Chebotarev and partial summation:
$\sum_{p\le H}\log p/(p-1)=(\delta+o(1))\log H$ on this fixed set, and $\sum_{p\le H}\log p=O(H)$. This works independently of the principal Selmer-conditional cubic divisibility.

## Leading size of the actual compatible sources

Under the R77 hypothesis its compatible solution has one integer $d_H\le e^{C_SH}$ clearing all raw and physical jets in the fixed good smooth algebraic frame (including the fixed exceptional denominator cost as in R77). If it had finite support, (3) would contradict this bound. Hence infinitely many raw $w_i$ are nonzero. For such an index let $n_i=\operatorname{ord}w_i$ and $a_i=[z^{n_i}]w_i$. As $d_{n_i}a_i$ is a nonzero algebraic integer, some complex embedding satisfies $|\sigma(a_i)|\ge e^{-C_S n_i}$. Passing to a subsequence allows one fixed embedding. The diagonal of $U_i$ in the R77 physical smooth frame is the positive integer
$$ D_{i,n}=\ell_i^{(r+1)n+r(1+v_{\ell_i}n)},\qquad r=3. $$
Every complex conjugate of $\gamma_i$ has $|\gamma_i^n-1|\ge\ell_i^{-n/2}$ since the numerator $\alpha_i^n-\bar\alpha_i^n$ is a nonzero Gaussian integer. The coefficient of degree $n_i$ in its output $B_i=(T_{\gamma_i}-1)^r U_iw_i$ is exactly $(\gamma_i^{n_i}-1)^rD_{i,n_i}a_i$. At the chosen fixed embedding this yields
$$
   |[z^{n_i}] B_i|^{1/n_i}\ge e^{-C_S}\ell_i^{1+r/2}.
$$
The corresponding lower bound for $U_i w_i$ alone is $e^{-C_S}\ell_i^{r+1}$. If the output sum converged locally uniformly on a common disk there, its terms would be uniformly bounded on a fixed smaller circle. Cauchy's coefficient estimate contradicts the displayed bound. Every individual source in R77 still gives a complex analytic germ. The compact target itself is an algebraic Hodge section, and the formal, locally finite identity in R77 remains compatible with these estimates. The quadratic tame unit in (1) does not compute the principal derivative $M'_d(0)$ that detects finiteness for the original curves.

Sources: Cai–Shu–Tian, [§2, (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). Ouyang–Zhang, *On non-congruent numbers with 1 modulo 4 prime factors*, Sci. China Math. 57 (2014), [Corollary 1.3](https://arxiv.org/pdf/1208.2149). Burungale–Tian, *A rank zero p-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, [Annals of Mathematics 203 (2026), Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01). Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), [Theorem 1.1 and proof of Corollary 1.6](https://web.math.princeton.edu/~shouwu/publications/cn.pdf).

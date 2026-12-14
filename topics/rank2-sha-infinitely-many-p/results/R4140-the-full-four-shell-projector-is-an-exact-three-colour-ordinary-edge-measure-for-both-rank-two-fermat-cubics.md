# R4140 — The full four-shell projector is an exact three-colour ordinary edge measure for both rank-two Fermat cubics

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-full-four-shell-projector-is-an-exact-three-colour-ordinary-edge-measure-for-both-rank-two-fermat-cubics.md)。以下保留全部证明正文。

# The full four-shell projector is an exact three-colour ordinary edge measure for both rank-two Fermat cubics

Use the native branch for $F_{19},F_{37}$, the normalized raw regulator $\widetilde L_n$ and the retained ordinary primes of [the four-coefficient projector](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md). In [the common quaternion shell](../notes/2026-12-14-two-fixed-logarithmic-differentials-with-disjoint-poles-on-the-same-norm-shells-for-the-rank-two-fermat-cubics.md) the old classes run through $H=\{c\in\mathcal R/3\mathcal R:Nc=1\}$, $\mathcal R=\mathbf Z[\omega]+\mathbf Z[\omega]j$. Let $U$ be the image of its global units in $H$, and put $\mathcal C=U\backslash H$. Write $a_d=a_{p^d}(f)$ for $f=\eta(3z)^2\eta(9z)^2$, and $\alpha,\beta$ for its ordinary and nonordinary roots. Put $s=b+1$, $b\ge1$.

For $L\in\mathbf P^1(\mathbf Z/p^s)$ let $t_L$ generate the left ideal of quaternions with both rows in $L\bmod p^s$, so $Nt_L=p^s$. Write $L^-$ for reduction one level lower, with generator $1$ at level zero. Set
$$
 v_C(L)={\bf1}_{U(t_L\bmod3)=C}-\tfrac13,\qquad
 m_C(L)=\alpha^{-s}\big(\alpha v_C(L)-v_C(L^-)\big).                    \tag{1}
$$
These give bounded compatible measures on the projective line, indexed by the three elements of $\mathcal C$.

For $t=d+ej$, $Nt=n$, put $R_t(z)=(dz-\bar e)/(3(ez+\bar d))$ on the first row $L=(z:1)$, using projective coordinates also at infinity. Let $w_n(t)$ be the cubic character of its row at $n$, zero on the axes. Let $[\ell_p(x)]$ denote the basis element of the group ring of $C_{p^b}$ indexed by $\ell_p(x)=\log_p(x)/\log_p(1+p)\bmod p^b$. For $C=Uh$ put
$$
 K_{n,C,b}(L)=\sum_{\substack{Nt=n,\ ht\bmod3\in U\\
                   R_t(L)\in(\mathbf Z/p^s)^\times}}
                      w_n(t)[\ell_p(R_t(L))].                            \tag{2}
$$
Then the complete finite regulator satisfies
$$
 \widetilde L_n\bmod((1+T)^{p^b}-1)=
 \frac{9\,\xi_n(3)^{-1}}{72}\frac{\alpha-1}{(\alpha+1)(\alpha-\beta)}
       \sum_{C\in\mathcal C}\ \sum_{L\in\mathbf P^1(\mathbf Z/p^s)}
                                    m_C(L)K_{n,C,b}(L).                  \tag{3}
$$
The coordinate group generator corresponds to $1+T$. In particular (3) recovers the original first derivative modulo $p^b$ by replacing each basis element by its exponent. The original normalization restores $\eta_{f,p}v_n(0)$ at that derivative.

## Exact old counts

Modulo $3$ an Eisenstein integer has norm $0$ or $1$. A norm-one quaternion has one unit coordinate, with the other a multiple of $1-\omega$. This gives $36$ classes. The twelve with one coordinate zero are exactly $U$, since the six Eisenstein units have distinct residues. Left and right global units act transitively on the other twenty-four classes. Swapping coordinates and multiplying by a unit reduces them to $1\pm(1-\omega)j$, and conjugation by $j$ interchanges those two modulo $3$. Denote by $A_d,B_d$ the representation counts of $p^d$ at a single class in $U$ or outside $U$. The left ideal count gives $A_d+2B_d=\sigma_1(p^d)$.

Write $\vartheta(z)=\sum_{a\in\mathbf Z[\omega]}q^{N(a)}$. At indices $p^d$ the coefficient of $\vartheta(z)\vartheta(9z)$ is $6A_d$. The second quaternion coordinate is zero modulo $3$ and the first is a unit. The theta product belongs to $M_2(\Gamma_0(27))$ with trivial character. Its cusp space is spanned by $f$. At primes $p\equiv1\bmod3$ every Eisenstein series at this level has $p^d$ coefficient a fixed constant times $\sigma_1(p^d)$, including $d=0$. The primitive pair has both characters trivial or both quadratic of conductor $3$. Old shifts divisible by $3$ give zero here, and the usual weight-two difference for the trivial character has the same good coefficients. The [coset cusp bound](../notes/2026-12-14-two-summands-of-the-same-actual-norm-shell-realize-every-pair-of-fermat-derivative-values-with-uniform-multiplicity.md) gives $A_1=(p+1)/3+O(\sqrt p)$. Letting $p$ grow fixes the Eisenstein coefficient of the product at $2$. At index one the coefficient is $6$, so the cusp coefficient is $4$. Thus
$$
 \#\{Ny=p^d,\ y\bmod3=c\}=
    \frac{\sigma_1(p^d)}3+a_d\big({\bf1}_{c\in U}-\tfrac13\big).        \tag{4}
$$

For fixed $L$ let $T_d(c,L)$ count primitive $y$ of norm $p^{s+d}$ and old class $c$ with rows in $L\bmod p^s$. For $d\ge1$ the count of all $y=y't_L$ comes from (4). The imprimitive elements are exactly $p z$ with rows of $z$ in $L^-\bmod p^{s-1}$ and norm $p^{s+d-2}$. Since $p\equiv1\bmod3$, subtraction gives
$$
      T_d=\frac{p^d}3+a_d v_{Uc}(L)-a_{d-1}v_{Uc}(L^-).                \tag{5}
$$
At $d=0$ the count is $\mathbf1_{Uc=U t_L}$, consistent with $a_{-1}=0$.

## The two terminal directions

Write $p=\pi\bar\pi$ with $\pi$ of valuation one in the marked embedding. In the split matrix model left multiplication by $\pi$ multiplies the first row by a uniformizer and the second by a unit. Let $X_d$ count the primitive elements above with first row zero modulo $p$, and $Y_d$ those with second row zero. These sets are disjoint. For $d\ge1$,
$$
 X_d(c)=T_{d-1}(\pi^{-1}c)-Y_{d-1}(\pi^{-1}c),\qquad
 Y_d(c)=T_{d-1}(\bar\pi^{-1}c)-X_{d-1}(\bar\pi^{-1}c).
$$
All arguments use the same $L$. For the first identity write $y=\pi y'$; the second row of $y'$ must be nonzero modulo $p$ and generates $L$ modulo $p^s$. Since $Ny'=p^{s+d-1}$ the determinant condition places its first row on $L$ too. The division is integral globally, as its sole possible denominator is at the marked prime of $K$ in the first row of the matrix model. The converse follows by multiplication. Both $\pi,\bar\pi$ reduce into $U$, and their product is $1\bmod3$. Thus $T_{d-1}$ is unchanged by either old translation and their composition on $c$ is the identity.

Now $N_d=T_d-X_d-Y_d$ counts the physical quaternions with both rows nonzero. Eliminating the terminal terms gives $N_d-N_{d-2}=T_d-2T_{d-1}+T_{d-2}$ for $d\ge2$. Since $a_i-\beta a_{i-1}=\alpha^i$, the actual projector gives the following identity of counts:
$$
 N_6-\beta N_5-N_4+\beta N_3
 =\frac{(p-\beta)p^3(p-1)^2}{3}
    +(\alpha-1)^2\alpha^3\big(\alpha v_{Uc}(L)-v_{Uc}(L^-)\big).        \tag{6}
$$
It eliminates the dependence on the terminal direction before any global sum.

## The common mass and the complete group ring

At finite wild level the quaternion trace assigns $[\ell_p(R_t(L))]$ whenever the translated line is a unit. For fixed $L,t,c$ this is constant on the fiber of (6). The common mass in (6) contributes zero in the full group ring. For each $t$ exactly six $c\in H$ satisfy $3\mid U_t(c)$, because $ct$ runs through $H$. Also $R_t$ is a projective automorphism over $\mathbf Z_p$. Hence summing over its allowed $L$ gives the same element $(p-1)\sum_{g\in C_{p^b}}[g]$ for every $t$. Finally $\sum_{Nt=n}w_n(t)=0$, since there are twelve generators per row line at $n$.

On the coset $C=Uh$ the number of $c$ with $3\mid U_t(c)$ is six if $ht\in U$ and zero otherwise. A unit on the left exchanges the two coordinates precisely in six of the twelve cases. These counts in (6), the trace constant $9\xi_n(3)^{-1}/(36\cdot12)$, and the projector denominator $\alpha^{s+3}(\alpha^2-1)(\alpha-\beta)$ give (3).

For compatibility consider the lattice tree at $p$. All neighbors of a vertex represented by $t$ are represented by $rt$ for $Nr=p$, up to left units and homothety. The latter does not change the old class, since rescaling by $p$ is trivial modulo $3$. Formula (4) at $d=1$ shows that the neighbor sum of $v_C$ is $a_p(f)v_C$ at that vertex. Summing (1) over the $p$ children of a positive-level vertex and using $\alpha^2-a_p(f)\alpha+p=0$ gives its own measure. Boundedness follows from $\alpha$ being a unit. Finiteness of the original usual primary at infinitely many study primes still requires a nonzero first moment for one of the two rows.

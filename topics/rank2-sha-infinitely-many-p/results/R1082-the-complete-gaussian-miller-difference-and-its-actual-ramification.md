# The Gaussian difference of the two translated Miller evaluations

Use the complete divisors and principal normalization from [the original rational Miller value](R1082-the-original-rational-miller-value-of-the-two-cm-packets.md). All additional level components are kept below.

Let $p$ be a sufficiently large study prime on the original ray and put $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{137})$. There are infinitely many auxiliary primes $q$ for which a Gaussian norm-one Miller value formed from the two entire marked CM divisors on $X=X_0(32)$ is a $q$-unit and is a non-$p$th power in $\mathbf F_{q^2}^\times$. Its Kummer class gives a nonzero class on the explicit line $\mu_p\chi_{-4}$ in $\operatorname{Ad}^0E_{137}[p](1)$. We describe its additional ramification and its image in the $p$-quotient of the Gaussian ring class group of conductor $q$.

Choose
$$
q\equiv67\pmod{168},\qquad (137/q)=-1,\qquad q\equiv-1\pmod p .
$$
Further require splitting in $\mathbf Q(\sqrt{-53}),\mathbf Q(\sqrt{-154}),\mathbf Q(\sqrt{-146})$. The subscript $q$ on the following divisors refers to their discriminants, while their auxiliary signs and levels remain fixed. For $l=1,137$, use the full oriented divisor $\mathcal D_l$ of discriminant $-5lq$. Use $s_{137}=\sqrt{137}\,s_1$ with $s_1^2=-5q$ in the compositum of the two local ramified CM fields. Both structural branches, both horizontal $2$-orientations, the two choices of sign of $Y$, all proper classes and the complete type-I function and idele character at $137$ remain in the divisors. The new nonsquare at $q$ enlarges the unramified part of the common local field. Its absolute ramification index is still two. Both local Hilbert class field extensions of the ramified fields are unramified. The Gross–Zagier vanishing of the genus height for $\mathcal D_{137}$ uses $L(E_{137},1)=L'(E_{137},1)=0$ and the Heegner condition at $2$. It continues to hold here. As in the rational Miller calculation, torsion of its Abel–Jacobi image, its zero specialization at $q$, and injectivity of the formal logarithm give $\mathcal D_{137}=\operatorname{div}F$ with the unique normalization $F(\infty)=1$. Both divisors have Galois character $\chi_{-5q}$. On the first CM field the signed genus character is the restriction of $\chi_{137}$, which equals the restriction of $\chi_{-5q}$; inertia at $q$ distinguishes the two global extensions and is negative. The other divisor has the trivial CM character and the same negative inertia.

## The two genuine maps and their component character

Write $J$ for $z\mapsto z+1/4$ on $X$. This is multiplication by $i$ on the elliptic curve $(X,\infty)$ and its conjugate is $J^{-1}$. See [Tian, Congruent numbers and Heegner points, §2, in particular the calculation preceding Proposition 2.2](https://intlpress.com/site/pub/files/_fulltext/journals/cjm/2014/0002/0001/CJM-2014-0002-0001-a004.pdf). Define
$$
        A_q^-=\frac{F(J_*\mathcal D_1)}{F(J^{-1}_*\mathcal D_1)} .
$$
The two evaluations have disjoint supports from $\operatorname{div}F$ in characteristic zero, since $J^{\pm1}$ act by isogenies of $2$-power degree on the underlying modular elliptic curves and the two CM fields differ. The common Galois character of the divisors cancels in each evaluation. Hence $A_q^-\in I^\times$ and $\bar A_q^-=1/A_q^-$.

The adelic action includes a component sign. Let $K_0^+$ be the subgroup of $K_0(32)$ whose determinant at $2$ is $1\bmod4$, and $U_\epsilon=\left(\begin{smallmatrix}1&\epsilon/4\\0&1\end{smallmatrix}\right)$. Conjugation by $U_\epsilon$ preserves $K_0^+$, since in $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ we have $32\mid c$ and $a-d\equiv0\bmod4$. The deck representative $\mathrm{diag}(-1,1)$ interchanges $U_+$ and $U_-$. The determinant quotient of the modular curve of level $K_0^+$ has two geometric components. Restriction to the component with the chosen fourth root of unity recovers $J$, up to interchanging the names of the two signs. On the supersingular uniformization an idele carrying one marked object to another changes this choice by the quadratic character $\chi_{-4}(\operatorname{nrd}x)$. This follows also by transporting the Weil pairing of the full $4$-marking by the isogeny: a degree $d$ prime to $2$ raises the pairing to $d$, and the local determinant gives its change under change of frame. Thus the test for the difference is the difference of the two conjugated $2$-tests times the full idele character $\chi_{-4}(\operatorname{nrd}x)$. With this factor it is independent of all frames, including a change by a negative determinant modulo four. The norm factor $\chi^{137}(\operatorname{nrd}x)$ of the first divisor is still present.

## The local cross ratio and all allowed traces

At $q$, the two divisor branches through each marked reduction have displacements $\pm s_l/\bar E$ to first order in a common Hodge parameter, with $E\bar E=-5l\bmod q$. This is the structural lifting formula used for the rational Miller value. After transport by $J^\epsilon$ one transports the endomorphism and the parameter by the same prime-to-$q$ isogeny. With $Y,Y'$ the two resulting endomorphisms in the common rational quaternion algebra, set $Z=YY'/q$ and $\operatorname{Trd}Z=2j$. The ratio of the positive displacements is $r=-E\bar E'/(5\sqrt{137})$. The two eigenvalues of $Z$ are $E\bar E'$ and $\bar E E'$, so $r+r^{-1}=-2j/(5\sqrt{137})$. In this new ray $r^q=-r^{-1}$. In particular $r\ne\pm1$. The four signed differences have identical valuation $1/2$ and contribute
$$
       \left(\frac{r-1}{r+1}\right)^2
        =U_j,\qquad U_j=\frac{j+5\sqrt{137}}{j-5\sqrt{137}}
$$
to the residue. This formula has no dependence on which eigenvalue of $Z$ was chosen. Local units in the factorization of $F$ give residue one in a difference of two sections with the same specialization.

At every odd prime $Z$ belongs to a maximal order admitting both markings. At $2$ the two marked length-five segments share their last three edges since $U_\epsilon$ fixes $\mathbf Z_2 e_1+2^s\mathbf Z_2e_2$ for $s\ge2$. Thus $j$ is integral. In a basis adapted to the common length-three segment, each pure marking has odd diagonal, even upper-right entry and lower-left entry divisible by $16$. Squaring and taking the product shows $j^2\equiv3425\bmod32$. Definite norm bounds give $|j|<59$. Its possible absolute values and the relevant squarefree information are
$$
\begin{array}{c|rrrrrrr}
|j|&1&15&17&31&33&47&49\\ \hline
3425-j^2&64\cdot53&128\cdot25&64\cdot49&32\cdot77&
32\cdot73&64\cdot19&1024 .
\end{array}
$$
The quadratic algebra generated by $Z$ is $\mathbf Q(\sqrt{j^2-3425})$. Our splitting conditions exclude $1,31,33$ from the division algebra at $q$, and $q\equiv3\bmod8$ excludes $15$ in the same way.

## Signed positions at two, seven and the ramified prime

Diagonalize $Y$ at $2$ as $\mathrm{diag}(a,-a)$ where $a^2=-685q$. In this eigenbasis write $Y'=\left(\begin{smallmatrix}b&u\\v&-b\end{smallmatrix}\right)$, $b=qj/a$, $uv=-q(3425-j^2)/685$. The $Y$-stable vertices are exactly $\Lambda_s=\mathbf Z_2e_1+2^s\mathbf Z_2e_2$, since the integral quadratic order is maximal split. In the forward basis at $\Lambda_s$, write $u_s=2^su$ and $v_s=2^{-s}v$. For the second marking, the conjugated matrix in the reference order is
$$
       \begin{pmatrix}b-\epsilon v_s/4&
               u_s+\epsilon b/2-v_s/16\\
               v_s& -b+\epsilon v_s/4\end{pmatrix}.
$$
We require $v_s\in64\mathbf Z_2$ and that the upper-right entry be even. All the candidate traces have $v_2(uv)\ge5$. The unique possible choice is $s=-1-v_2(u)$; it indeed gives $v_2(v_s)\ge6$. Its unique sign is
$$
                  \epsilon=-\chi_{-4}(b\,\operatorname{odd}(u)),\qquad
                  \operatorname{odd}(u)=2^{-v_2(u)}u .
$$
The two dyadic type-II factors are $\chi_{-4}(a)$ and $\chi_{-4}(b)$, since $v_s/4$ is divisible by $16$. In the reverse eigenbasis the corresponding two diagonals are $-a,-b$ and the upper-right entry before rescaling is $v$. Their type-II product is unchanged. The determinant of the swap is $-1$, whereas $\chi_{-4,2}(2)=1$ since $2=N(1+i)$. Consequently the contribution of the forward and reverse placements, apart from a common sign, is
$$
           -\chi_{-4}(b)
           \{\chi_{-4}(\operatorname{odd}(u))+
             \chi_{-4}(\operatorname{odd}(v))\}.
$$
The common sign includes the determinant of the initially chosen eigenbasis. This expression vanishes for $|j|=47$ since $\operatorname{odd}(uv)\equiv19\bmod4$. It has absolute value two for $|j|=17,49$. There are no further dyadic marks.

For each of these last $j$ there is one rational orbit. In $B=I+IJ$, $J^2=-q$, one may take $Y'=\beta J$, $N\beta=5$, $Z=17+56i$ or $49+32i$, $Y=-ZY'/5$. Negative $j$ is obtained by negating $Y$. The relations on the pair generate $B$ and its stabilizer is the center. Unfolding modulo local scalars and all units has multiplicity one since the rational class number is one and the stabilizers at level $32$ are trivial modulo the center. At every odd $\ell\ne q$ not dividing $3425-j^2$ the order spanned by the pair is maximal, its reduced discriminant being an $\ell$-unit. This gives a single position, also at $137$ where the first marking is nonzero nilpotent. At $7$ for $j=17$, both markings are split regular with distinct residual eigenvalues, because $-5q$ and $-685q$ are nonzero squares modulo $7$. In a $Y$-eigenbasis the second matrix has $v_7(uv)=2$. There are exactly three common integral vertices, one for each integer $-v_7(u)\le s\le v_7(v)$. Their determinant characters alternate as $\chi_{-4}(7)\chi_{137}(7)=-1$. Hence the complete signed contribution here has absolute value one. At $q$ both division orientations are counted and give the same sign because $\chi_{-4}(q)\chi_{137}(q)=+1$. On replacing $Y$ by $-Y$, its type-II sign changes, its type-I sign at $137$ stays fixed, and $U_{-j}=U_j^{-1}$. Putting these factors together, including both orientations of every CM structural lift, proves that for signs $e,f\in\{\pm1\}$,
$$
                A_q^-\bmod q = U_{17}^{8e} U_{49}^{8f}
                     \quad\hbox{in }\mathbf F_{q^2}^{\times}.
$$

## Simultaneous nonpower and the ramification of the adjoint class

The element $U_{17}$ has valuations $2,-2$ at the two primes of $K$ above $7$: the product of its numerator and denominator is $-3136=-64\cdot7^2$ and their sum is $34$. The element $U_{49}$ is a $7$-unit with valuations $8,-8$ above $2$. They give independent Kummer directions over
$$
     L=K(\mu_{168p},\sqrt{-53},\sqrt{-154},\sqrt{-146})
$$
for $p$ sufficiently large, since the ramification indices at $2,7$ are prime to $p$. The Frobenius prescription on $L$ is consistent: the three displayed quadratic fields have independent new primes $53,11,73$ and $K$ has conductor $137$. The action on $\mu_{168}$ is by $67$, on $\mu_p$ by inversion, on $K$ by conjugation, and on the three additional quadratic fields it is trivial. Its order $d$ divides six and is prime to $p$. It acts trivially on the Galois group of $L(\sqrt[p]{U_{17}},\sqrt[p]{U_{49}})/L$ since it inverts both $U_j$ and $\mu_p$. Choosing a lift whose $d$th power is nontrivial on the first root and trivial on the second, Chebotarev yields infinitely many $q$. In $\mathbf F_{q^d}$ one of $U_{17},U_{49}$ is a nonpower and the other is a power. The same holds in $\mathbf F_{q^2}$, since $p\nmid d$ and the residue degrees differ by a $p$-unit. This proves the claimed nonpower independently of the two orbital signs.

Conjugation acts on $A_q^-$ by inversion. The Kummer class on $I$ therefore descends uniquely to $H^1(\mathbf Q,\mu_p\chi_{-4})$ by restriction and corestriction. The map sending a generator of the Gaussian sign representation to the endomorphism $[i]$ includes this coefficient line in $\operatorname{Ad}^0E_{137}[p](1)$. The inclusion splits by the trace pairing since $\operatorname{tr}([i]^2)=-2$ is a unit. The resulting adjoint class remains nonzero.

At every finite place of $I$ fixed by conjugation the valuation of $A_q^-$ is zero. In particular this covers $2,7,q$ and the study prime. At both primes above $137$, the $-5q$ CM field splits, while $-685q$ ramifies. The ordinary and supersingular CM reductions are disjoint, and the $2$-power correspondences preserve their reduction type. Hence both valuations are zero. At $5$ both fields ramify and $137$ is a nonsquare in $\mathbf F_5$. Inertia at $5$ negates both complete divisors. At any branch through a fixed marking it exchanges the two structural ramified lifts, since the prime-to-$5$ oriented level is fixed and the inertia acts trivially on the special fiber. Regrouping the entire divisors into these pairs, their displacement ratios have norm $-1$ in $\mathbf F_{25}$ by the same Hodge calculation (now with $q$ in place of $5$ in the residual norm factors). None of the four differences has extra valuation. Thus $v_5(A_q^-)=0$ as well. At any other good split place with nonzero valuation there must be a simultaneous supersingular reduction: ordinary reduction would place the two distinct CM fields in the same commutative ordinary endomorphism algebra. Therefore every such $\ell$ splits in $I$ and $K$ and is inert in $\mathbf Q(\sqrt{-5q})$. The finite set of actual exponents is determined by intersections of the complete horizontal divisors, with their signs.

Since $\mathbf Z[i]$ is principal, choose one $\mathfrak l=(\pi_\ell)$ at each such split prime and write $n_{\ell,q}=v_\mathfrak l(A_q^-)$. Then
$$
       A_q^-=\epsilon\prod_\ell(\pi_\ell/\bar\pi_\ell)^{n_{\ell,q}},
       \qquad\epsilon\in\mu_4 .
$$
At least one such additional exponent is prime to $p$. The factor $\epsilon$ is a $p$th power. In the $p$-part of the ring class group of $\mathbf Z+q\mathbf Z[i]$ the Artin image of $(A_q^-)$ is nontrivial: the residue presentation is the $p$-part of $\mathbf F_{q^2}^\times/\mathbf F_q^\times$, and on norm-one elements passage to the ratio with their conjugate squares the element. Each $\pi_\ell/\bar\pi_\ell$ agrees up to $\mu_4$ with the ratio of the two true CM Hecke values of $E_{137}$ on $\mathfrak l,\bar{\mathfrak l}$. Equivalently, for an order-$p$ character $\nu$ of this ring class quotient and a generator $\zeta$ of $\mu_p$, evaluation of the deformation $\psi_{E_{137}}\nu/\psi_{E_{137}}$ on the full signed ideal divisor of $A_q^-$ gives $\nu((A_q^-))$ with $(\nu((A_q^-))-1)/(\zeta-1)$ nonzero modulo $\zeta-1$. All of the additional split primes in the product participate in this identity.

This realizes the full Miller difference on the Gaussian trace-zero line and in the auxiliary ring class group, with genuine extra split ramification. A comparison to the original $h_1$ projection at the study prime or to its prescribed Selmer conditions remains to be proved.

# A rational two-term dilation of the original source has a unit normal derivative with the same old poles at almost every ordinary prime

Let $G=R(s)$ be the original conductor-ninety function on $E:y^2=x^3+225$, where $s=x^{-3}$, $t=-x/y$, $s=t^6+O(t^{12})$ and $G(O)=0$. Write $\partial=d/dz$ for the invariant derivative. There is a fixed $c\in K=\mathbf Q(\sqrt{-3})$ such that the rational function
$$
                         h=(x^3+c)G
$$
is regular at $O$, has only the original simple poles, and furnishes a unit on the entire trivial tame branch at all sufficiently large ordinary marked primes of norm at most $X$ with $O(\sqrt X)$ exceptions. There is a fixed rational two-term dilation $K_n$ with $K_1=G$ for which the whole first normal derivative at $1$ is given by $h$. With $M_H(\ell)=\int_{\mathbf Z_p^\times}\langle x\rangle^\ell\,d\mu_H(x)$ in the ordinary multiplicative coordinate, the exact formulas for $F(n,\ell)=M_{K_n}(\ell)$ are
$$
 \partial_nF(1,\ell)=\ell M_h(\ell),\qquad
 F(n,1)=M_G(1)+(n-1)M_h(1),\qquad F(n,0)=0.                           \tag{1}
$$
Here $n\in1+p\mathbf Z_p$ and $\ell\in\mathbf Z_p$. Every positive integral $n$ in this disc gives an actual rational source on the original curve. In particular, if $v_p(M_G(1))>j\ge1$, then $v_p(M_{K_{1+p^j}}(1))=j$ outside the stated exception set. There the perturbation has a unique zero at weight one in the disc if $v_p(M_G(1))\ge1$, and its distance from the unmodified source satisfies
$$
                  v_p(n_*-1)=v_p(M_G(1)).                               \tag{2}
$$
The mixed derivative $\partial_n\partial_\ell F(1,0)$ is an algebraic $p$-unit with an explicit old formula. The exponent in (2) can still be large.

## A fixed nonzero old value

Use the original translation labels $P$ with $G(z)=\sum_P r_P E_1^*(z+P)$, so $r_P$ is the residue at $-P$, $r_{uP}=ur_P$ for $u\in\mu_6$ and all $|r_P|$ are equal. The two old constants we need are
$$
             R'(0)\ne0,\qquad S=\sum_P r_P x(P)^3 E_1^*(P)\ne0.        \tag{3}
$$
For the first, differentiate the zeta expansion six times. After removing fixed scales, the six unit labels in the complete conductor-ninety lattice sum of inverse seventh powers give six terms with the same phase and magnitude one. All remaining labels have norm at least seven. Over the Eisenstein integers the total of their inverse seventh absolute powers is at most $6\sum_{j\ge7}d(j)j^{-7/2}\le12\sum_{j\ge7}j^{-3}\le1/6$, by ideal factorization. Since $s=z^6+O(z^{12})$, this proves the first assertion.

For the second assertion work on the dimensionless hexagonal lattice of shortest length one, removing the common old residue and period scales. Represent a centered old label by $z=b/90$ with $r=|z|\le1/\sqrt3$. The [old lattice estimates](2026-12-13-a-transcendental-mixed-mellin-derivative-at-the-unmodified-ordinary-source-and-the-exact-simple-zero-of-its-radial-logarithmic-limit.md) give $|E_1^*(z)|\le r^{-1}+10r^5/(1-r^6)$, and
$$
           |\wp(z)-z^{-2}|\le10r^{-2}\sum_{k\ge1}(6k-1)r^{6k}.
$$
Indeed the second follows by differentiation of the zeta expansion using the same absolute lattice-sum bound. For $r\le1/5$ these estimates give $|\wp^3 E_1^*|\le 1.1r^{-7}$. The small nonunit labels together therefore cost at most $(1.1/6)90^7$. For $r\ge1/5$ the same bounds give $|\wp|<40$, $|E_1^*|<6$, so the entire remaining cost is at most $90^2\cdot40^3\cdot6<90^7/10$. At $z=1/90$ the principal terms give $|\wp^3 E_1^*|>0.9\cdot90^7$ (the antiholomorphic linear correction is $r\pi/\operatorname{area}$). The six rotations have the same phase after multiplication by $r_P$. This proves (3).

## An exact algebraic unit mass and its exceptional lines

Let $a$ denote the actual ordinary connected Frobenius, $a\bar a=p$. Set
$$
                 S_a=\sum_P r_P x(P)^3 E_1^*(aP).
$$
These numbers belong to $K$ and give a finite list indexed by $a\bmod90$. To see the field assertion, the rationality of $G$ makes the residue row equivariant over $K$. The torsion values $E_1^*(P)$ are equivariant too. For any fixed odd integer $d>1$ congruent to $1\bmod90$, they equal $(d(1-d))^{-1}\partial\log\Psi_d(P)$, using the standard [division-polynomial identity](2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md). The same reasoning applies to $S$.

The function $x^3G$ has no extra pole, since $G$ vanishes to order six at $O$. Its residues at $-P$ are $r_Px(P)^3$ and sum to zero. Subtracting the corresponding completed-zeta combination therefore leaves a constant. The projection of a transform onto unit support has total mass equal to its value at $O$ minus its average on $E[a]$. The six-unit lattice distribution gives $\sum_{T\in E[a]}E_1^*(T+P)=aE_1^*(aP)$, by the zeta distribution or by comparing its quasi-periodic terms and oddness. The constant cancels. The original function $G$ has unit-supported mass zero by its own distribution and $G(O)=0$. Thus, independently of $c$,
$$
                       M_h(0)=S-\frac{S_a}{\bar a}.                    \tag{4}
$$
Clear the fixed denominators in $S,S_a$ by one nonzero integer. Write $b,d$ for the resulting integers of $K$ and omit the finitely many study primes dividing $b$ or the common denominator. If $d=0$, (4) is a unit. Otherwise a marked nonunit forces
$$
               p\mid N(\bar a b-d)=pN(b)-\operatorname{Tr}(\bar a b\bar d)+N(d).
$$
As the last two terms have size $O(\sqrt p)$, large $p$ force the integer equality $\operatorname{Tr}(\bar a b\bar d)=N(d)$. This restricts $a$ to one of finitely many fixed real lines. Their lattice points in $|a|\le\sqrt X$ number $O(\sqrt X)$. On the complement $M_h(\ell)\equiv M_h(0)\bmod p$ for every $\ell\in\mathbf Z_p$, since $h$ has an integral germ outside finitely many places and $\langle x\rangle\in1+p\mathbf Z_p$ on unit support.

## The two rational product pullbacks

Primes on $R,h$ in this paragraph denote $s$-derivatives. Since $t^6=s/(1+225s)^3$, set
$$
 B(s)=h'(s)-R(s)\left(\frac1{6s}-\frac{225}{2(1+225s)}\right),
 \qquad
               c=\frac16-\frac{R''(0)}{2R'(0)} .
$$
This makes $B(0)=0$. For $X_n=[n]X$, $s_n=s(X_n)$, $t_n=t(X_n)$ put
$$
           K_n(X)=\frac{t_n}{t(X)}
                       \{R(s)+(s_n-s)B(s)\}.                           \tag{5}
$$
The function $K_1$ is exactly $G$. Formula (5) splits into the products of $(R-sB)/t$ with $t_n$ and of $B/t$ with $(ts)(X_n)$. All four fixed germs are integral outside finitely many places, including the two divided by $t$ because their numerators vanish at $s=0$. This yields bounded measures at every sufficiently large ordinary place, independently of the field of the zeros of $R$.

For each product $A(X)C([n]X)$ its Amice measure is the convolution of $\mu_A$ and the pushforward of $\mu_C$ by multiplication by $n$. For $n\equiv1\bmod p$ the unit condition on $x+ny$ is the condition on $x+y$. The test value is
$$
 \langle x+y\rangle^\ell
        \left(1+\frac{(n-1)y}{x+y}\right)^\ell .
$$
This proves joint local analyticity, independence of $n$ at weight zero, and exact affine dependence at weight one. The first derivative at $n=1$ integrates $\ell\langle x+y\rangle^\ell y/(x+y)$. The transforms of the resulting numerator measures, summed over the two products, give $\sum A\mathscr D C$ with $\mathscr D=(1+u)d/du=\Omega_p\partial$. Formula (5) makes this exactly
$$
              \Omega_p(G\partial\log t+B\partial s)=\mathscr D h .
$$
In measure coordinates differentiation multiplies by $x+y$, so division on unit support gives precisely $\mu_h$ restricted to the units. This proves (1), including all scalar normalizations. Equations (2) and (4) follow without choosing a reference period. The original scalar still occurs as the intercept $M_G(1)$ of the actual line.

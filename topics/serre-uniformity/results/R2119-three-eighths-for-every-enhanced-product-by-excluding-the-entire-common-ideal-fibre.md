# Three eighths for every enhanced product by excluding the entire common ideal fibre

**Theorem (proved).** For a non-CM elliptic curve over $\mathbf Q$ and any actual nonsplit Cartan field $K$ of class number $>1$, take an arbitrary nonempty set of exceptional primes $p>37$ of this same field and any attained normalizer depths $h_p$. Let $D=|\operatorname{disc}K|$ and $N$ be the gcd of all true pole orders, taken as zero for integral $j$, with $v_p(0)=\infty$. Then uniformly
$$
      P=\prod_p p^{\min(2h_p,v_p(N))}
                       \ll_\epsilon D^{3/8+\epsilon}.              \tag{1}
$$
In particular for $P_0=\prod p^{h_p}$ one has
$$
       P_0^2\mid N \quad\Longrightarrow\quad
                         P_0\ll_\epsilon D^{3/16+\epsilon}.         \tag{2}
$$
The constants are ineffective. The ordinary field is allowed to vary, as are the pole set and all the depths. For a single attained level these give discriminant lower exponents $8/3-o(1)$ and $16/3-o(1)$ respectively with respect to that level. No absolute upper bound for the exceptional prime is inferred.

## 1. The obstruction to a common reading

Suppose $P=D^{\theta+o(1)}$, $3/8<\theta<1/2$, with prime factors inert and greater than 37. Let $\Phi$ be any multiplicative map on fractional ideals prime to $P$ to the units of $\mathcal O_K/P$, satisfying $\Phi((z))=z^{12}$ for $P$-units, with values in twelfth powers. Put $G=\operatorname{Cl}(K)$, $h=|G|=D^{1/2+o(1)}$ by the class number formula and Siegel.

We claim that one cannot have $D^{1/2-o(1)}$ classes $x\in S$ with representatives $I_x$ integral of norm at most $D^{1+o(1)}$ satisfying the following condition. There is a single residue $R\in\mathcal O_K/P$ such that
$$
           I_x=(z_x)\mathfrak b_x,\qquad
           z_x\equiv R\lambda_x\bmod P,\qquad
           \lambda_x^{12}=\Phi(\mathfrak b_x)^{-1},
$$
where $\mathfrak b_x$ is prime to $P$ and $\lambda_x$ is a residue unit. This permits $R$ to be a nonunit.

Fix $1/4<\beta<2\theta-1/2$. Take all primitive integral ideals $b$ of norm at most $D^\beta$. There are $D^{\beta-o(1)}$ of them by [the short ideal count, §1](R2119-nonproportional-rows-and-bounded-rank-for-the-translated-dual-ideals.md), which uses only Burgess and Siegel for this count. All are prime to $P$. For each $c\in G$ take a minimal integral representative $a_c$ of $c^{-1}$, also prime to $P$. Keep those classes with $Na_c\ge |S|/\log^3(2D)$, discarding $o(|S|)$ by the elementary ideal count. The graph of pairs $(c,b)$ with $x=c/[b]\in S$ and $c$ retained has density $D^{-o(1)}$. Let $\alpha_{cb}$ generate $a_c b I_x$. In a reduced integral basis of $a_c$ the two coordinates have size
$$
                    \le D^{1/4+\beta/2+o(1)} .                     \tag{3}
$$
Indeed the shortest length of $a_c$ is at least $Na_c$ by minimality in the inverse class and equality of inverse minima, and $|\alpha_{cb}|^2\le Na_c\, D^{1+\beta+o(1)}$. The basis angle is bounded away from zero and $\pi$.

Choose twelfth roots $A_c,B_b$ of $\Phi(a_c),\Phi(b)$. A generator of the principal ideal $a_c b\mathfrak b_x$ gives, after multiplication by $z_x$,
$$
                      \alpha_{cb}\equiv R A_c B_b\xi_{cb}\pmod P,
                     \qquad \xi_{cb}^{12}=1 .
$$
The root comparison is made before multiplication by $R$. For the complex ideal homomorphism $\lambda$ of [the full table theorem](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md) one also has
$$
                   \alpha_{cb}=\pm\lambda(a_c)\lambda(b)f(c/[b]),
                        \qquad f(x)=\lambda(I_x).
$$
Keep a single sign and a single residue root across the entire graph. There are at most $2\cdot12^{\omega(P)}=D^{o(1)}$ choices, by simple lifting at every inert prime. Density remains $D^{-o(1)}$.

Choose $\eta>0$ with $1/4+\beta/2+\eta<\theta$, and a fixed integer $l$ with $l\eta>2\theta$. In any complete rectangle with $l$ columns, the $l$ residues $B_b$ have a nonzero integral relation modulo $P$ with all coefficients of absolute value at most $D^\eta$, by pigeonholing linear combinations into $P^2$ residues. In **every** row the same combination of the $\alpha_{cb}$ belongs to $P a_c$ because $a_c$ is prime to $P$. Its coordinates by (3) have magnitude $<P$, so the relation holds exactly. After the nonzero row and column scalings this bounds the rank of every complete rectangle of values of $f$ by $l-1$. This contradicts [the short columns theorem](R2119-from-short-ideal-columns-to-the-full-class-multiplication-table.md). The claim is proved without a restriction on the rank other than its being bounded along the sequence.

## 2. Reaching the obstruction with the original enhanced characters

Suppose (1) fails by a fixed exponent along a sequence. The earlier [simultaneous estimates](R2119-the-different-in-the-intersection-of-the-translated-row-space-and-its-conjugate.md) allow passage to $D\to\infty$, $P=D^{\theta+o(1)}$ with $3/8<\theta<1/2$. Use the CRT enhanced twelfth-power character of [the common value theorem](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md). It has the required principal law. Its value on every prime ideal away from $P$ is a twelfth power by the diagonal Frobenius lift at each coefficient prime, so the same holds on fractional ideals.

We detail the change in the lower threshold $D^{2/5}$ of that theorem. Choose a fixed $\kappa>0$ so small that $3/4+4\kappa<2\theta$. In its §1 replace the three cutoffs by
$$
            Y=D^{1/2+\kappa},\qquad
            X_1=D^{3/4+3\kappa},\qquad X_2=D^{3/4+4\kappa}.
$$
The ideal counting asymptotic with a power saving holds for $t\ge X_1/Y=D^{1/4+2\kappa}$ by exactly the same hyperbola argument: split the character variable at $D^{1/4+\kappa}$ and take the Burgess parameter sufficiently large in terms of $\kappa$. The logarithmic subtraction has main term $\kappa L(1,\chi_K)\log D$. Thus the split prime supply still gives $TD^{-o(1)}$ primes at some $Y\le T\le X_2$. The possible split poles cost $O(1+T/P_0)$, negligible since $P_0\ge\sqrt P$. The per-class supply after orientation and phase selection is $(T/\sqrt D)D^{-o(1)}$ in $D^{1/2-o(1)}$ classes. This grows by a power since $T\ge Y$. If the points have rank three, the same packing gives $P\le\sqrt T D^{o(1)}\le D^{3/8+2\kappa+o(1)}$, excluded by choice of $\kappa$. These are all uses of the numerical threshold in that proof.

The trace graphs and the construction in §3 of the common value theorem therefore apply, giving precisely the excluded representatives of §1 with $R=r\sqrt{-D}$, including the full congruence before taking twelfth powers. This contradiction proves (1). For (2) use $P=P_0^2$.

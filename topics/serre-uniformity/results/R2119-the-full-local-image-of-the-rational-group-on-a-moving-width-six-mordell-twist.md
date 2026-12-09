# The full local image of the rational group on a moving width-six Mordell twist

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and let $p>37$ be an actual nonsplit-normalizer prime with rotation field $M=\mathbf Q(\sqrt{-3})$. Write $h_p\ge1$ for its attained Cartan depth. Use one of the following rows, imposing the specified **global** cube class on the original invariant:

$$
\begin{array}{c|c|c}
p\bmod9&s& b,\quad [J]_3=[b]_3=[s^2]_3\\\hline
2&2p^2&4p\\
5&2p&4p^2\\
8&p^2&p\\
8&p&p^2 .
\end{array}

$$
Set $j=v_p b\in\{1,2\}$. Let $d$ be the signed squarefree representative of $-3(J-1728)$. The moving target and its elementary rational equation are

$$
 C_{d,b}: y^2=x^3+d^3b^2,\qquad dV^2=U^3+b^2,\qquad (x,y)=(dU,d^2V).                 \tag{1}

$$
The squareclass $d$ is fixed by the original $E$. The powers of $p$ in this table label the cube class of $J$; the result tests the isolated first layer also in the rows with exponent two.

**Exact image.** Suppose $\mathrm{rank}\,C_{d,b}(\mathbf Q)\le1$. At all sufficiently large $p$, uniformly in $E,d,b$ in these rows, put $k=\lfloor v_pJ/3\rfloor$. For all rational solutions of (1) with $U\ne0$ set $w=v_p U$ and define

$$
 \ell_j(w)=
 \begin{cases}
   -w/2 & w<0,\\
   0 & w=0\ \text{or }w=j,\\
   w-j & w>j .
 \end{cases}                                                                    \tag{2}

$$
There are no other values of $w$. Then

$$
          \min_{(1),\,U\ne0}\ell_j(v_pU)=k\ \ge h_p.                            \tag{3}

$$
In particular every rational solution with $v_pU=0$ or $j$ excludes the original first layer. Two convenient tests are a solution of (1) with $U$ a $p$-unit, or a rational pair $r,s_0$ with

$$
                      d s_0^2=1+b r^3,\qquad v_p r=0.                          \tag{4}

$$
The latter gives $U=b r,V=b s_0$. These tests use no further exceptional prime and no lower bound on the denominator of $J$. They hold at an individual $p>37$ whenever the index of the original point in the rational free group is prime to $p$. A rank bound can be certified separately on this specified curve. Section 2 gives a criterion using one quadratic class number in the last two rows.

## 1. Descent of the local group calculation

Write $J=a x_0^3,\ J-1728=D y_0^2$, where $D$ is squarefree and $a=s^2$. Take $u,v\in\mathbf Q^\times$ with $-3D=d u^2,\ a=b v^3$. The rational change of scale $2uv$ identifies the established target of coefficient $-1728a^2D^3$ with (1), since

$$
                    -1728a^2D^3=(2uv)^6 d^3b^2 .

$$
The invariant point $(aD x_0,aD^2 y_0)$ on that target maps to a rational point $R$ with $U_R=-b v x_0/12$ and $J=-1728U_R^3/b^2$. Its exact valuation is $v_p U_R=j+k$. Here $v_pJ=3k+j>0$ and $k\ge h_p$ by the [sharp original cubic contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md). In particular $d$ is a $p$-adic unit square because $-3(J-1728)\equiv72^2\bmod p$.

The [rank-one comparison, (1), (3), (10)](R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md) gives $R=nG+T_1$ for a rational free generator $G$ and rational torsion $T_1$, with $0<|n|\le(1/2+o(1))p$. The comparison before its specialized equation (11) applies to every $d$ here. In particular $p\nmid n$ for sufficiently large $p$. We use this for the same point; a rank estimate or an arbitrary global division point alone would not control this index.

Choose $\sqrt d\in\mathbf Q_p$. Then $(U,\sqrt d V)$ is a point on $A_b:y^2=x^3+b^2$ over $\mathbf Q_p$. The minimal discriminant of this displayed model has valuation $4j<12$; its reduction is cuspidal. Write $A_0$ for the nonsingular-reduction subgroup and $A_i$ for the depth-$i$ formal subgroup for $i\ge1$. One has $A_0/A_1=\mathbf F_p^+$, $A_i\simeq p^i\mathbf Z_p$ by the formal logarithm. There is no local $p$-torsion, since over the extension obtained by adjoining a cube root of $b$, the curve has good supersingular reduction and ramification degree at most three. A rational $p$-point there would have to be formal, and the formal logarithm is injective at all its positive integral depths for $p>37$. It follows that $A_0\simeq\mathbf Z_p$ and $p^iA_0=A_i$.

The two points $T=(0,b)$, $-T$ have order three. Every local point has a unique translate by $\langle T\rangle$ in $A_0$. Here is the explicit calculation. A point with negative abscissa valuation is formal of depth $-w/2$; one with unit abscissa has nonzero smooth reduction. If $w>0$, the case $0<w<j$ would require $j=2,w=1$, giving odd valuation three for $U^3+b^2$. For the remaining finite $w\ge j$, write the ordinate as $y_*$; $y_*/b\equiv e\bmod p$ for $e=1$ or $-1$. The slope upon subtracting $eT$ is $(y_*+eb)/U$, of valuation $j-w$. Its square minus $U$ is a unit for $w=j$, and has valuation $-2(w-j)$ for $w>j$. The two nonzero torsion points reduce to the singular point. This both proves uniqueness and identifies (2) with the exact filtration depth of the projection $\rho:A_b(\mathbf Q_p)\longrightarrow A_0$. The zero projection occurs only on $\langle T\rangle$.

Rational torsion projects to zero, since $A_0$ is torsion free. Thus all the rational points used in (2) are nontorsion. One need not suppose that either nontrivial local three-point descends to $\mathbf Q$ on the twist. Projection of $R=nG+T_1$ has exact depth $k$, so $\rho(G)$ has exact depth $k$. Every rational point projects into $A_k$ and $R$ itself attains equality. More precisely, the closure of the projected rational group in $A_0$ is exactly $A_k$: integer multiples of the nonzero $\rho(G)$ are dense in the corresponding rank-one $\mathbf Z_p$-submodule. Reversing the chosen local square root negates the projection, preserving its depth. This proves (3) and (4). Equivalently $[3]$ of every rational point lies in $A_k$ in the chosen model, and $[3]R$ lies outside $A_{k+1}$.

## 2. A rank certificate for both $p^j$ coefficients on negative even twists

In the last two rows let $p\nmid d,\ d<0,\ 2\mid d,\ 3\nmid d$, and suppose that $d$ is a square in $\mathbf Q_p$ and

$$
                              3\nmid h(\mathbf Q(\sqrt d)).

$$
For this paragraph $d$ and $p\equiv8\bmod9$ may first be specified independently. Then for **each** $P=p,p^2$ one has

$$
                        \dim_{\mathbf F_3}\mathrm{Sel}_3(C_{d,P}/\mathbf Q)=1.         \tag{5}

$$
For an original input in the matching row, (5) establishes the rank bound needed in (3). A point (4) has nonzero smooth reduction after translation, and its class excludes the first original layer for all sufficiently large $p$, conditional only on the displayed conditions on the original data. No uniform nonvanishing or vanishing assertion for a class group of a moving division field is used.

Here are the details of the rank certificate. For $a=d^3P^2$, the two three-isogeny descents on $C_a:y^2=x^3+a$ and its partner $C_{-27a}$ lie respectively in the norm-cube subgroups of $F^\times/F^{\times3}$ and $F'^\times/F'^{\times3}$ for

$$
                  F=\mathbf Q(\sqrt d),\qquad F'=\mathbf Q(\sqrt{-3d}).

$$
For the fields in this statement both kernels have no nonzero rational point. In particular the usual pair-of-isogenies exact sequence bounds the full finite Selmer dimension by the sum of the two isogeny dimensions. We recall the valuation argument to allow primes dividing the coefficients, including the rational prime $3$; see also the [three-isogeny descent on the actual targets](R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md) and [Cohen–Pazuki, §§1–2](https://arxiv.org/abs/0903.4963). Locally the Kummer element is represented by $y+\sqrt{a}$ on the indicated model, of norm $x^3$. A ramified or inert prime contributes zero valuation modulo three, since its residue degree is one or two and its norm valuation is divisible by three. At a split place where $2\sqrt{a}$ is a unit, both valuations are multiples of three: for a negative abscissa valuation they equal $3v(x)/2$, while for integral points at most one factor $y\pm\sqrt a$ can vanish on reduction. The rational local kernel points follow by continuity of the Kummer map. The same proof uses $a'=-27a$ on the other curve.

All primes dividing $2d$ ramify in both fields. At 3 the second field ramifies and the first has unit $2\sqrt a$ when it splits. At $p$ only $F$ splits, since $p\equiv2\bmod3$; the norm condition allows at most one dimension of valuations there. All remaining places give zero valuations modulo three. With all valuations zero the class is represented by a unit modulo cubes up to ordinary 3-class group. [Scholz reflection](https://www.digizeitschriften.de/download/pdf/243919689_0166/log20.pdf), *J. Reine Angew. Math.* **166** (1932), 201–203, for the positive quadratic field $F'$ and its imaginary mirror $F$ gives $\mathrm{rk}_3\mathrm{Cl}(F')\le\mathrm{rk}_3\mathrm{Cl}(F)=0$. Indeed $\mathbf Q(\sqrt{-3}\sqrt{-3d})=F$; the field formulation includes the factor $4$ in these fundamental discriminants. The imaginary unit group contributes zero and the real unit group at most one. Thus the two isogeny dimensions sum to at most two.

For completeness the global sign is $-1$ in both rows. At $q\ge5$ dividing $d$, the sign is $(-1/q)$ for valuation three of $a$, and at $p$ it is $(-3/p)=-1$ for valuation two or four. At 2 write $d=2d_0$; the sign for $v_2a=3$ is $-1$ precisely when $a/8=d_0^3P^2\equiv3\bmod4$. Thus the factor at 2 is the real character of conductor four evaluated on the signed integer $d_0$, whereas the product over $q\mid |d_0|$ is its value at $|d_0|$. Their product is $-1$. At 3 the unit $a\equiv1,-1\bmod9$ gives $+1$. Together with the real place this gives the claimed sign. [Várilly-Alvarado, §4A, Lemma 4.1 and Proposition 4.3](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-p.pdf#page=11).

The odd-prime parity theorem for elliptic curves over $\mathbf Q$ identifies this sign with the parity of the $3^\infty$-Selmer corank. Its parity agrees here with the finite 3-Selmer dimension: there is no rational 3-torsion (the two kernels are nonsplit), and the finite quotient of the 3-primary Tate–Shafarevich group by its divisible subgroup has alternating perfect Cassels–Tate pairing. No finiteness conjecture is required. This proves (5); the nontorsion original $R$, when present, forces rational rank exactly one. [Dokchitser–Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf).

The criterion (5) concerns the indicated twists and the displayed class-number condition. To use it for an original $E$, the same $d$ must have squareclass $-3(J-1728)$ and the same $b$ must give the global cube class of $J$, with every original local condition still in force. No assertion of existence of an exceptional curve with any prescribed $(p,d)$ enters this test.

## 3. Relation to the earlier specified-target results

When $d=1$ and $b=p$ or $p^2$, (3) recovers the exact local minimum already encoded by [the two diagonal-cubic equations](R2119-the-exact-coefficient-prime-denominators-of-two-diagonal-cubics.md). Those cases are not counted anew. The present statement retains the moving squareclass $d=[-3(J-1728)]_2$, the two $4p^j$ rows, and a local torsion projection that need not descend rationally. The negative even class-number criterion gives the rank bound on its specified curve; the original nontorsion point then gives rank one. It does not, on its own, prove that there is an independent solution of (4) with $p$-unit $r$. A full first-layer exclusion uses that actual additional rational solution. In particular a class-number calculation for an arbitrary pair $(p,d)$, or compatibility of separately chosen local equations, is not asserted to produce an original exceptional curve or to satisfy the additional point test. Higher-rank twists and twists on which the whole rational group has positive local depth remain to be treated.

# The forced ternary orientation on the odd pure cubic unit line when three exactly divides the level increment

Let an integral actual B2 point with sufficiently large $p>37$ satisfy
$$
  3\parallel p+1,\qquad m=(p+1)/3,\qquad
  J=6912c^3(1-c^3),\qquad c\in\mathbf Z\ \text{odd}.
$$
This includes the odd parameters of the second index-three row of [the large-height unit theorem](R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md). We do not assume a fundamental-unit condition. Use
$$
 D=1-c^3,\qquad Y=2c^3-1,\qquad d=4c^3D,\qquad
 M=\mathbf Q(\omega),\qquad A:y^2=x^3+1,\qquad P=(0,1).
$$
The source is non-CM, so $c\ne0,1$. Write cube classes additively and set $A_2=[2],\ P_p=[p]$. Then $U=[(Y-1)/(Y+1)]=[D]$ and $[d]=[D]-A_2$. In the notation of [the ordered binary lift](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md), choose the cube root giving $\bar R\in A(\mathbf F_p)$ for $R=(-\sqrt[3]d,Y)$ and write $kP=-m\bar R$. Signs indexing the two thirds are read in $\mathbf F_3^\times$.

Use the source
$$
       B:y^2=x^3+3cD x +D(1-2c^3),\qquad
                  \Delta_B=-432D^2,\qquad j(B)=J.
$$
There is a rational comparison $B[p]\simeq A_C[p]$, $A_C:y^2=x^3+C$, by [the three-trace theorem, part 1](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md), since $J-1728=-1728Y^2$. Our change to $B$ has only applied a quadratic twist to the original source. Orient $V=[\kappa_p]$ by transporting the CM character $(\lambda_C^{1-p})^m$ on $G_M$ with $[\omega](x,y)=(\omega x,y)$, as in [the complete local character](R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md), §§1–2. Thus a rotation whose character has value $\omega^a$ takes block $j$ to $j-a$. This fixes the indices of [the exact rational thirds](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md). Define
$$
       L=\prod_{\substack{q\nmid 6p,\ 3\nmid v_qD\\
                          v_q C\equiv-v_q D\bmod3}}q^{v_qD}.
$$

**Theorem.** The source and the actual formal thirds satisfy
$$
       k=-m,\qquad p\nmid c,\qquad
       c_m=0,\qquad c_{-m}=-P_p+m A_2-m[L].                      \tag{1}
$$
Moreover $L$ is a cube in $\mathbf Q_3$, and $2$ is a cube in $\mathbf Q_q$ for every $q\mid L$. The conclusion about $k$ uses the displayed sign of $Y$.

## 1. The comparison away from three

We can choose the companion with
$$
                            C=-D/L^2 .                            \tag{2}
$$
First consider a prime $q\nmid6p$ and put $h=v_qD$, $h'=v_q C$. Dividing coordinates by the square and cube of $q^{h/6},q^{h'/6}$ respectively gives good reduction on the two curves. For $h>0$ the scaled linear coefficient on $B$ has positive valuation. For $h=0$ the original equation is good. The inertia eigenvalues on $p$-torsion are given by the two powers $\pm h$ and $\pm h'$ of a primitive sixth root on a tame generator. Indeed these are the scalings on the reductions and a nonidentity automorphism of the indicated order acts faithfully on $p$-torsion, with determinant one. This gives $h'\equiv\pm h\bmod6$. In particular the negative option can affect the class modulo sixth powers only at primes in $L$.

At $p$ the congruence is $h'\equiv h\bmod6$, now with $p$-adic valuations. This is also the minimal-discriminant comparison used in [the signed fourth-level theorem](R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md), §1. Here is a direct verification. The companion has irreducible inertia on $p$-torsion by the good supersingular reference calculation in §1 of the complete local character theorem and the sixth-root twist in §2 there. In detail, if $\vartheta$ denotes the character given by the action on $\varpi=p^{1/(p^2-1)}$, the two exponents are $1-h'(p^2-1)/6$ and its $p$-multiple. They are distinct modulo $p^2-1$, since $6(p-1)$ is strictly between zero and $p^2-1$. Hence the source has irreducible inertia too. The scaled source reduction must be supersingular, since in the ordinary case the kernel of reduction gives an inertia-stable line. On its formal group all nonzero $p$-torsion parameters have the same valuation, by the inertia-stable valuation filtration. This valuation is $1/(p^2-1)$ by the Weierstrass polynomial of the formal multiplication law divided by its parameter, of degree $p^2-1$ and constant coefficient of valuation one. Dividing the parameter by $\varpi$ and reducing gives an injective $\mathbf F_p$-linear coordinate. The parameter on the scaled source is $p^{h/6}$ times the rational-model parameter, so inertia acts on this coordinate by $\vartheta^{1-h(p^2-1)/6}$. Comparison cannot reverse the exponents, again since $p^2-1$ does not divide $6(p-1)$. This proves the assertion at $p$, including $h=0$.

At two, [the sextic trace theorem](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md), (4), gives $v_2D=3a+1$ with $a\ge2$. Write $D_2$ for the odd part and choose $\tau=\pm1$ congruent to $-D_2\bmod4$. Twist both curves by $2^{a+1}\tau$ and divide coordinates by the square and cube of $2^a$. The resulting source has linear coefficient divisible by $16$ and constant coefficient $16w$ with $w\equiv1\bmod4$. Its discriminant has valuation twelve. Substitution $x=4X,\ y=8Z+4$ gives an integral good model. The companion must also be good by the $p$-congruence and finite inertia, since the principal congruence kernel at $p$ is torsion-free. For a constant $C'$ the curve $y^2=x^3+C'$ is good at two exactly when $C'/16$ is a sixth power over the maximal unramified extension. Indeed the reference with constant $16$ is good and the sixth-root automorphisms act faithfully on its $p$-torsion. A rational unit is a square over this unramified field exactly when it is $1\bmod4$, and is always a cube in $\mathbf Q_2$. Applying the test to the scaled companion gives
$$
           v_2 C\equiv v_2 D\bmod6,\qquad C_2\equiv-D_2\bmod4
$$
for the odd part $C_2$. Together the comparisons so far give, up to rational sixth powers,
$$
                     C= -(-3)^b D/L^2,\qquad b=v_3C-v_3D .        \tag{3}
$$
Indeed $-3\equiv1\bmod4$ and $L$ is odd.

## 2. The sign at three, including trivial local binary action

Take $t^3=D$ and $(t')^3=-C$. The roots on $B$ and $A_C$ are
$$
             e_i=c\omega^i t-\omega^{2i}t^2,\qquad
             f_i=\omega^i t',\qquad i\in\mathbf Z/3 .
$$
Over $M_3=\mathbf Q_3(\omega)$ the binary cubic extensions agree. To see this, the wild inertia at three acts on each potentially good reduction through a group of order dividing three. Its nontrivial part acts faithfully both on the binary marks and on $p$-torsion, by the automorphisms of $y^2=x^3-x$ in characteristic three, as in [the Cardano comparison](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md), §1. Hence the two binary characters have the same wild kernel. After matching up to inversion, their quotient is unramified since tame inertia has no quotient of order three. An unramified cubic character over $M_3$ from a rational radical is trivial, by the local argument in §1 of the complete local character theorem. Thus there is $s=\pm1$ with $[C]_3=s[D]_3$, and we set $s=1$ when both vanish.

Use the charts centered at $e_0,f_0$ with abscissa scales
$$
      \delta_B=e_1-e_0=(\omega-1)t(c+\omega^2t),\qquad
      \delta_C=f_s-f_0=(\omega^s-1)t',
$$
and ordinate scales $\delta_B^{3/2},\delta_C^{3/2}$. Here $c+\omega^2t$ reduces to one since $t^3=1-c^3$. Both special curves are $y^2=x^3-x$ with the given first two roots at $0,1$ and the third at $-1$. Put $\gamma_0:(x,y)\mapsto(x+1,y)$ on this curve. The common field $K=M_3(t)=M_3(t')$ is totally ramified over $\mathbf Q_3$, by the same unramified-character argument. A Frobenius lift fixing $K$ acts on the two charts by signs times the same degree-three Frobenius $\Pi$. If $[D]_3\ne0$, wild inertia sending $t$ to $\omega t$ sends $t'$ to $\omega^s t'$ and acts by $\gamma_0$ on both charts. The sign on the ordinate is positive since this is wild inertia. The given intertwiner then commutes with $\gamma_0$, and therefore with $\Pi$, since $\Pi$ commutes with $\gamma_0$ and the centralizer of $\gamma_0$ on $p$-torsion is the commutative field $\mathbf F_{p^2}$. It follows that the two Frobenius signs coincide.

The cube of the ratio of abscissa scales is
$$
             (\delta_C/\delta_B)^3
                  =\frac{s(-3)^b}{L^2(c+\omega^2t)^3}.
$$
Thus the ratio is a square in $K$ if $s=1$, and represents the unramified nonsquare class if $s=-1$. In the latter case the two Frobenius signs would be opposite. This proves $s=1$ in the wild case. In the trivial case the same identity with $s=1$ proves equality of Frobenius signs directly. In particular $3\mid b$ and $[L]_3=0$ by (3). If necessary twist the companion by $-3$, a self-twist on $p$-torsion by the rational three-isogeny $A_C\to A_{-27C}$, and divide by a sixth power. This proves (2).

In both cases the chosen intertwiner carries the action of $\gamma_0$ on the source to that of $[\omega]$ on the companion. Indeed in the trivial case it commutes with $\Pi$, and the centralizer of $\Pi$ is commutative since $\Pi^2=-3$ and $-3$ is a nonsquare modulo $p$. The action of $[\omega]$ in the companion chart is $\gamma_0$ on the reduction. This argument works also after the indicated self-twist, by applying the charts to the new comparison.

Now (7) of the complete local character theorem gives
$$
                       V=-P_p-m([D]+[L]-A_2).                    \tag{4}
$$
Since $P_p=m A_2$ locally at three by $p=3m-1\bmod9$, the ordered-lift sign is $\eta=-m$ if $[D]_3\ne0$. If $[D]_3=0$, use the sign definition in §3 of the ordered binary lift. The special automorphism $\gamma_0$ has character exponent $m(1-p)=-m\bmod3$ by its identification with $[\omega]$. It therefore moves the blocks by $+m$. Its cyclic reordering $e_i\mapsto e_{i+1}$ multiplies the ordered cube root of $(Y-1)/(Y+1)=-D/c^3$ by $\omega$, since the cube root is $-t/c$ up to a constant cube root of unity. This permutation rule can be read over the generic parameter $c$, where $t\mapsto\omega t$ induces exactly the indicated reordering, and then specialized. Thus the inverse of the special automorphism moving the blocks by $+1$ has binary exponent $-m$, giving $\eta=-m$ in this case too.

## 3. A class with prescribed residues at all defects

For every $q\nmid6p$ with $3\nmid v_qD$ we have $\epsilon_q=1$ and, by (4), $s_q=-m$ off $L$, $s_q=m$ on $L$. The full local formula (2) of the complete local character theorem yields
$$
       [L]_q=
        \begin{cases}
             0 & q\nmid L,\\
             [D]_q-A_2+m P_p & q\mid L .
        \end{cases}                                               \tag{5}
$$
Here and below rational classes on the right are restricted to the indicated field. Extension to $M$ detects the same classes by the quadratic norm.

Suppose $k\ne-m$. Then $p\nmid D$, since $p\mid D$ would give $\bar R=P$. The ordered binary lift, (1)–(2), gives zero valuations for $c_m$ at every odd prime except possibly $p$. At $p$ we have $v_p\xi_m=-m\bmod3$, giving $v_p c_m=1+mk\bmod3$. Both actual projected classes are trivial at three, where $A_2\ne0$. Consequently
$$
                      c_m=(1+mk)(P_p-m A_2).
$$
For $q\nmid L$ among the defects under consideration, §4 of the ordered binary lift gives $\bar Q_m=O$, since its coefficient at $P$ is $m+m^2\eta=0$. Thus $(c_m)_q=0$ by the definition of the projected class and Hensel's lemma. Since $1+mk\ne0$, (5) shows that
$$
      X=P_p-m A_2-m[L],\qquad
      X_q=
       \begin{cases}
             0 & q\nmid L,\\
             -m[D]_q & q\mid L
       \end{cases}
       \qquad(q\nmid6p,\ 3\nmid v_qD).                            \tag{6}
$$
We also have $X_3=0$ and $v_p X=1\bmod3$.

## 4. Reciprocity and the forced orientation

Use the explicit source division of [the deep pure cubic unit line](R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line.md). With $a^3=4D$, $\theta=1+2\omega$, $\pi=1-\omega$ it is
$$
       T=\left(\frac{\omega a}{c-1},\frac{\theta(c+1)}{c-1}\right),
       \qquad \pi T=R-P,\qquad
       \gamma=\frac{y(T)-1}{y(T)+1}=\frac{c-\omega}{1-\omega c}
             =-\omega^2\frac{c-\omega}{c-\omega^2}.
$$
At every place of $M$ above $q\mid D$, $q\nmid6$, the class of $\gamma$ is in the span of $[D]$. For $c\equiv1$ it is zero, and for $c\equiv\omega$ the quotient
$$
                   \gamma/D=\frac{\omega^2}{(c-1)(c-\omega^2)^2}
$$
reduces to $(\omega-1)^{-3}$. Conjugation treats the last possibility. At two $\gamma$ is a cube since $c$ is odd and $\gamma$ reduces to one.

Apply cubic Hilbert reciprocity in $M$ to $(\gamma,X)$. At the defects in (6) the pairing vanishes by alternation. At primes $q\mid D$ outside $6p$ with $3\mid v_qD$ both valuations vanish modulo three, as they do away from $6pD$. At two and three one entry is trivial. There is just one prime over $p$, so the Hilbert symbol is trivial there too. Since $\gamma$ is a unit there and $v_p X=1\bmod3$, this says $\gamma$ is a cube in $\mathbf F_{p^2}$.

Take $a$ reducing to the unique cube root in $\mathbf F_p$. Since $p\nmid D$, the formulas for $T$ specialize with $x(T)\ne0$. The ordered lift $h(W)=(y(W)+\theta)/(y(W)-\theta)$ on $\pi W=T$ satisfies $h(W)^3=\gamma$ and $h(W+P)=\omega h(W)$. Thus $\bar T$ is divisible by $\pi$ in $A(\mathbf F_{p^2})$, whence $\bar R-P$ is divisible by $\pi^2$ and therefore by three. The trace at $p$ is zero by the cube permutation, so $p+1$ annihilates $A(\mathbf F_{p^2})$. This gives $m(\bar R-P)=O$, contradicting $k\ne-m$.

## 5. The two actual classes

We have proved $k=-m$, so $p\nmid c$ since otherwise $\bar R=-P$. At $p$ the factor $-k+m^2\eta$ is zero even if $p\mid D$. All other odd valuations of $c_m$ still vanish, so local triviality at three gives $c_m=0$. The ordered-lift product formula now gives $c_{-m}=mU+V$, which proves (1).

Finally at $q\mid L$ the ordered-lift reduction gives $\bar Q_{-m}=-mP$. For a point reducing to $\pm P$ the projected local cube class is $\pm[2\xi]$, by $Z^2-1=\xi(x(Q)/\xi)^3$ and Hensel's lemma. Here $[\xi_{-m}]_q=[d]_q-m P_p$ by the complete local character theorem. Hence $(c_{-m})_q=P_p-m[D]_q$. But (1) and (5) give $(c_{-m})_q=P_p-m[D]_q-m A_2$. This forces $[2]_q=0$ as claimed.

One can now apply [the separate support bounds](R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison.md) with $N=1$. The simultaneous twist from $B$ to the source model there is $12c$, so the companion coefficient becomes $C'=(12c)^3 C$. Its ratio to $J$ is $-1/(4L^2)$ and $\sigma=-1$. The selected radical $C'/((Y-1)/(Y+1))=(12c^2)^3/L^2$ is a noncube exactly when $L>1$. Therefore either $L=1$ or
$
                          \prod_{q\mid L}q\gg p^{4+\delta}
$
for some absolute effective $\delta>0$, with every prime in this product satisfying the local cube test for two. This does not exclude either remaining size range.

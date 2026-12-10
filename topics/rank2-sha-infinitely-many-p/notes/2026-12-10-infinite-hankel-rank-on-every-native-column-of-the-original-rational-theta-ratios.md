# Infinite Hankel rank on every native column of the original rational theta ratios

Use the fixed functions on $E_1:y^2=x^3+1$ from [the original matrix of binomial returns](2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md). Write $\Lambda=\Omega\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, $V=\operatorname{area}(\mathbf C/\Lambda)$, and use the additive uniformization $dx/(2y)=dz$. For $w=x^{-1/2}=z+O(z^7)$ and $L=\sigma(z)/w$, these functions are
$$
 C(z)=-27P(w^6)L^{90}/64,\qquad B(z)=L^{90}=(x\sigma^2)^{45}.
$$
Here $P$ is the fixed polynomial of the marked $225$ section in the linked calculation. Both functions are holomorphic sections of the same symmetric line of degree $d=90$ with its fixed sigma trivialization. Both are invariant under $\mu_6$. We use $B(0)=1$, $C(0)=0$, and the nonzero degree-six coefficient of $C$. Put $R_0=0$, $R_n=C^{(n)}(0)/B^{(n)}(0)$ whenever the denominator is nonzero.

Fix a native inert prime $p$ for which the full comparison holds, and a positive $a$ divisible by $p+1$. The true normalized integral graph coordinate $F_p=D_C/D_B\in\mathcal O_{K,p}[[Y]]$ has $F_p(0)=0$ and
$$
                     R_{ai}=F_p(g^{ai}-1)\qquad(i\ge0).                 \tag{1}
$$
The denominators on this progression are all nonzero. Here $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$, and $D_C,D_B$ are actual sums over the tame units. The link above proves (1) with the original $2,3,5,7$ data. In particular the assertion applies for every multiple of $90$ by [the separate comparison at $89$](2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md).

We prove that the ordinary generating function $\sum_{i\ge0}R_{ai}X^i$ is **nonrational** over $\mathbf C$. Its Hankel matrix has infinite rank over $\mathbf Q$, even after deleting any finite initial interval. The measure of the original normalized graph coordinate has infinite support. We also give a finite-layer support bound using minors of this same rational Hankel matrix.

## A rational recurrence would be a finite exponential measure

Let $\mu$ be the bounded $\mathcal O_{K,p}$-valued measure on $\mathbf Z_p$ whose Amice transform is $F_p$, and let $y(x)=g^{ax}$. Then $R_{ai}=\int y(x)^i\,d\mu(x)$. A rational generating function would give a nonzero polynomial $P_0\in\mathbf Q[T]$ with
$$
          \int P_0(y)y^i\,d\mu=0\qquad(i\ge i_0)
$$
for some $i_0$. Indeed finite rank over $\mathbf C$ and over $\mathbf Q$ agree on a rational matrix, and a recurrence valid on a tail suffices.

Polynomials in $y$ over $K_p$ are uniformly dense in the $K_p$-valued continuous functions on $\mathbf Z_p$. The function $x=\log y/(a\log g)$ is a uniform limit of such polynomials since $|y-1|_p\le|g^a-1|_p<1$. Approximate the Mahler polynomials in $x$ by these polynomials and then use Mahler approximation. Hence $P_0(y)y^{i_0}\mu=0$. The map $y$ is injective and takes values in units. On a compact open set disjoint from the zero locus of $P_0(y)$ we can divide a continuous function by $P_0(y)y^{i_0}$. Thus $\mu$ is supported on finitely many points. In fact it is a sum of point masses: a continuous function vanishing at each of the finitely many points is uniformly arbitrarily small on sufficiently small neighborhoods there.

Consequently $R_{ai}=\sum_j c_j\lambda_j^i$ for all $i\ge0$, with distinct nonzero algebraic numbers $\lambda_j$ since $P_0(\lambda_j)=0$. The coefficients $c_j$ are algebraic by the square Vandermonde system on the first moments. Embed the resulting number field in $\mathbf C$ and choose $\beta_j$ with $\beta_j^a=\lambda_j$. Termwise Taylor comparison gives an identity of entire functions
$$
 \sum_{\zeta^a=1} C(\zeta z)
       =\sum_j c_j\sum_{\zeta^a=1}B(\zeta\beta_j z).                  \tag{2}
$$
The term of degree zero agrees by (1). This identity keeps the entire sections and all their rotated arguments.

## Separating the scales and the commensurability classes

For either of the two sections $S$, and for $\Gamma=\beta^{-1}\Lambda$, the function
$$
              e^{-\pi d|\beta|^2|z|^2/(2V)}S(\beta z)
$$
is bounded and its absolute value is $\Gamma$-periodic. The zero weight-two correction on the hexagonal lattice gives the quasi-period $\pi\bar\lambda/V$ for $\lambda\in\Lambda$. The sign multiplier of sigma disappears in its ninetieth power. The normalized function is therefore fixed under magnetic translations $T_h$ for $h\in\Gamma$ at curvature $d|\beta|^2/V$. Explicitly, at fixed $s=|\beta|$ one can take
$$
 (T_h f)(z)=\exp\{-i\pi d s^2\operatorname{Im}(\bar h z)/V\}f(z+h).
$$
The alternating commutator is the exponential of $2\pi i d s^2\operatorname{Im}(\bar h k)/V$ up to inversion. Only its kernel will matter.

Use a common translation-invariant positive mean on these bounded functions, for example an ultralimit of the disc averages. Its mean-square seminorm makes the magnetic translations unitary after quotient and completion. If $\Gamma'$ is another lattice of the same covolume, incommensurate with $\Gamma$, its elements $h$ induce infinitely many distinct commutator characters on $\Gamma$. Otherwise a finite-index subgroup of $\Gamma'$ lies in the symplectic dual of $\Gamma$, which is $(1/d)\Gamma$ at this curvature. If $v$ is fixed by $\Gamma$, then $T_hv$ for representatives of those characters belong to mutually orthogonal eigenspaces. If $w$ is fixed by $\Gamma'$, all $|\langle T_hv,w\rangle|$ are equal. Bessel's inequality gives $\langle v,w\rangle=0$.

Multiply (2), after moving both sides to the left, by the Gaussian at its largest scale. All smaller-scale terms tend to zero at infinity. Thus the mean-square sum of all largest-scale terms is zero. The preceding orthogonality separates their commensurability classes. Within a class take a common finite-index sublattice. The absolute value squared of its sum is periodic there, so its mean equals the normalized integral over a period parallelogram. Zero norm forces its entire sum to vanish identically. Discard these identically vanishing terms and repeat for each scale. At scale one use the class of $\Lambda$. A complex scalar $\alpha$ satisfies $\alpha^{-1}\Lambda\sim\Lambda$ (commensurability) precisely when $\alpha\in K^\times$. The $a$-th roots of unity in $K$ are exactly $\mu_6$, since $6\mid p+1\mid a$. The left side in this class is $6C(z)$. We have obtained an identity
$$
             6 C(z)=\sum_{\alpha} b_\alpha B(\alpha z),
                  \qquad \alpha\in K^\times,\quad N\alpha=1.          \tag{3}
$$
Combine the terms in each $\mu_6$-orbit. The remaining set of arguments is finite.

## The split-prime translation lines for an actual norm-one rotation

Only split rational primes can occur in the divisor of $(\alpha)$ for $N\alpha=1$. Each such prime $\ell$ is prime to $90$. Choose $N$ supported on these primes so that $N\Lambda$ lies in every lattice $\alpha^{-1}\Lambda$ and in $\Lambda$. View all the terms of (3) on the common curve with lattice $N\Lambda$, in the degree-$dN^2$ theta line. Their Gaussian curvature is the same, and all use the trivial lattice semicharacter. The finite translations act on its sections via the theta group. We describe explicitly the portion at each $\ell\mid N$.

Write $\ell=\mathfrak l\bar{\mathfrak l}$ and $m=v_\ell N$. At this prime, the translation module of the common theta line is the symplectic group of coordinates
$$
        (\ell^{-m}\Lambda_\ell)/(\ell^m\Lambda_\ell)
                  \simeq(\mathbf Z/\ell^{2m})^2,
$$
with the two axes from the split decomposition $\Lambda_\ell\simeq\mathbf Z_\ell^2$. The symplectic pairing between the axes has a unit coefficient in these integral coordinates. Put $k=v_{\mathfrak l}\alpha$, so $v_{\bar{\mathfrak l}}\alpha=-k$ and $|k|\le m$. The image of $\alpha^{-1}\Lambda_\ell$ has coordinate subgroups $\ell^{m-k}\mathbf Z/\ell^{2m}$ and $\ell^{m+k}\mathbf Z/\ell^{2m}$. This is an isotropic subgroup of order $\ell^{2m}$.

The translation lifts on this subgroup are the symmetric lifts. Indeed on the actual lattice $\alpha^{-1}\Lambda$ the section $B(\alpha z)$ is fixed by the magnetic translations above. Their product has no sign there since the degree is even; lifts from $N\Lambda$ act trivially, so this gives a splitting of the subgroup in the common theta group. The involution $z\mapsto-z$ takes $T_h$ to $T_{-h}$ and preserves this splitting. Two symmetric splittings of an odd-order isotropic subgroup coincide: their quotient character has equal values at $h,-h$, and hence has order dividing two. This identifies the lifts on the $\ell$-primary subgroup with the usual symmetric Weyl lifts in the common finite translation representation. The same argument applies to $C$ with $\alpha=1$.

For completeness, in the representation with the given faithful central character one coordinate translates functions on $\mathbf Z/\ell^{2m}$ and the other multiplies by its additive characters. This model with an arbitrary multiplicity space follows by diagonalizing the modulation subgroup: all its character spaces are translates of the zero character space by the translation subgroup, simply and transitively. The two isotropic subgroups just displayed force support in $\ell^{m-k}\mathbf Z/\ell^{2m}$ and invariance under all translations within it. Hence the local line of invariants is generated, in this common frame, by
$$
                      {\bf1}_{\ell^{m-k}\mathbf Z/\ell^{2m}}.         \tag{4}
$$
The indicators for different $k$ are linearly independent by evaluating on successive valuation shells. Distinct primary translation groups commute, so their tensor products for different tuples of $k$ are also linearly independent, with arbitrary vectors in the multiplicity space at the remaining primes. The section $C$ belongs to the tuple $k=0$ at every $\ell\mid N$. Projecting (3) onto that summand leaves only rotations with divisor zero on $K$. Such a rotation is a global unit, hence belongs to $\mu_6$ and gives back $B$ itself. If $N=1$, this conclusion holds directly. Thus (3) would make $C$ a scalar multiple of $B$, contradicting their known values and the nonvanishing of $C$.

This excludes the initial rational recurrence. It also excludes a finite support for $\mu$, since finite support would give finite Hankel rank over $K_p$, and the matrix has rational entries.

## A bound for the number of nonzero masses at a finite level

For a given $m\ge1$ choose any nonzero rational $(m+1)$-rowed minor $D$ of the matrix $(R_{a(i+j)})_{i,j\ge0}$. Such a minor always exists by the proof. All its entries are $p$-integral by (1). Write $v_p(p)=1$. At level $p^t$ take the actual masses $\mu(c+p^t\mathbf Z_p)$ of the normalized graph coordinate and the least nonnegative representatives $c$. For every $n\ge0$,
$$
 R_{an}\equiv\sum_{c\bmod p^t}\mu(c+p^t\mathbf Z_p)\,g^{acn}
                      \pmod {p^{\,t+1+v_p(a)}}.
$$
Indeed $v_p(g^{an(x-c)}-1)\ge t+1+v_p(a)$ on each class, and $\mu$ is bounded integrally. If $t+1+v_p(a)>v_p(D)$, the approximating minor is nonzero modulo $p^{v_p(D)+1}$. Its full matrix is a sum of rank-one matrices with exactly the displayed masses as their weights. Thus more than $m$ distinct classes have mass nonzero modulo $p^{v_p(D)+1}$. This is a lower bound on support at each sufficiently deep level of this particular coordinate. The order of its derivative at the trivial character requires information on the signed first moment of these classes, in addition to their number.
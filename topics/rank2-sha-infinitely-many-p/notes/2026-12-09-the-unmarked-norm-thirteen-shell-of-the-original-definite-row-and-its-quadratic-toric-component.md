# The unmarked norm-thirteen shell of the original definite row and its quadratic toric component

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O_K=\mathbf Z[\omega]$, $\delta=1+2\omega$. Use the rational weight-two vector $f$ in the definite representation $\Pi=\mathrm{JL}(\mathrm{AI}_K\bar\psi_E)$ with the trivial full toric line at $2,3,5$ and the spherical vector elsewhere, as in [the definite CM comparison](2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md). The quaternion algebra $B=K+jK$, $j^2=-1$, $jz=\bar z j$, has the norm-Euclidean order $\mathcal O=\mathcal O_K+j\mathcal O_K$. Keep all twelve generators of each right ideal. As in [the fixed horizontal shells](2026-12-09-three-fixed-horizontal-shells-and-a-two-coefficient-holomorphic-reading-of-the-original-definite-sphere.md), for $q=a+jb$ of norm prime to $30$ write $W(a,b)=f(q_{\rm old}^{-1})$. In particular $W(a,b)$ is unchanged by independent $\mu_6$ rotations, interchange or simultaneous conjugation of the coordinates. The original mass is $f(o)=0$.

There is an actual nonzero rational number
$$
 w=W(1,2\delta)=-W(2,3)
$$
in this original vector. At every split prime $p>13$ of $K$ the complete shell of norm thirteen therefore has the exact logarithmic reading
$$
 \sum_{\substack{Na+Nb=13\\ ab\ne0}}
       W(a,b)\log_p(a/b)^2
             =54w\log_p(3)\log_p(16/3)\ne0.                         \tag{1}
$$
Both embeddings and $\log_p(p)=0$ give this identity. Only the terms at which a slope does not exist are omitted, and their original weights are zero. There is no angular projector, auxiliary level, coordinate polynomial, or selected flag in (1).

## A finite compact model for the original table

Normalize the rational compact vector to primitive integral values. At two the original compact type on $\mathrm{GL}_2(\mathbf Z_2)$ is its sign character modulo two. For a unit $a+jb$ this sign is $+1$ if $Na$ is odd and $-1$ if $Na$ is even. Indeed the residue torus $\mathbf F_4^\times$ consists of the even permutations; in the other case reduction belongs to $j\mathbf F_4^\times$ and $j$ is Frobenius on the residue torus. The two cases exhaust the units since the norm is $Na+Nb$.

At three the original discrete-series conductor is five. The conductor-level formula for the division algebra gives trivial action of $1+\mathfrak P_D^4=1+9\mathcal O_{B,3}$; see Prasad, *Trilinear forms for representations of GL(2) and local epsilon-factors*, section 6 for the division-algebra level convention. At five the local representation is the depth-zero supercuspidal of conductor exponent two, with the original compact vector fixed by the principal congruence kernel modulo five. These compact descriptions are also those of the definite comparison. Write $\mathcal O_m=\mathcal O_K/m$. Modulo $m=9,5$ the right action of $\mathcal O_K^\times$ locally multiplies the two coordinates simultaneously. Thus after taking the indicated local unit invariants the compact arguments can be represented by the lines $[a:b]$ over $\mathcal O_m$ with norm-unit condition $Na+Nb\in(\mathbf Z/m)^\times$. This means all primitive lines at three (the norm of a unit residue is $1\bmod3$), and the twenty nonisotropic lines of $\mathbf P^1(\mathbf F_{25})$ at five. There are $81+27=108$ lines at three. This compact function space is allowed to contain other representations.

The global class set is represented by the maximal compact modulo the twelve left units of $\mathcal O$. Left $\omega$ on the two projective parameters has sign $+$ and left $j$ has sign $-$ after the dyadic sign has been stripped. Right translation at three by the original torus uniformizer $\delta$ is trivial. Restoring the compact representative by rational left $\delta^{-1}$ gives the simultaneous flip $[a:b]\mapsto[a:-b]$ at three and five with sign $+$; its dyadic unit has reduction one. Within these invariants the true nonzero global vector remains nonzero: the class number is one and the whole compact quotient is being used. After imposing the two unit actions and this flip there are 182 independent signed orbit variables.

For a good prime $\ell$, choose all generators $q$ of norm $\ell$ modulo right units, giving $\ell+1$ representatives. At a compact argument the Hecke matrix is the sum of left translations by $q^{-1}$ on the two projective parameters, with the dyadic sign retained. This follows by writing each good neighbor as $q$ times an integral lattice and reducing by $q^{-1}$ on the left. On the remaining old arguments rational central rescaling replaces $q^{-1}$ by $\bar a-jb$. Coordinate multiplication on a compact line by $a+jb$ is
$$
     [u:v]\ \longmapsto\
       [au-\bar b v:\;bu+\bar a v].
$$
The eigenvalue to impose is the ordinary integer $a_\ell(E)=-\sum_{x\bmod\ell}(\frac{x^3+225}{\ell})$. All the matrices, orbit identifications and these eigenvalue computations are given in [the exact certificate script](../scripts/verify_original_225_definite_small_shells.py).

The [Actions certificate and its job log](https://github.com/Rogerhu12/math-research-public/actions/runs/48420090384/job/148718657375) ran the script from commit $\,\mathtt{c753c151282e9e3f6552f7d157f5252d3f08cbb3}$ with trigger $\mathtt{465a5f1aa2b290c4cc02ea3c7ad5eb3ace9d93df}$. Its check field has order 1009. The successive integral Hecke matrices give the following dimensions of the simultaneous solution space over that field.

| $\ell$ | $a_\ell(E)$ | Remaining dimension |
| --- | ---: | ---: |
| 7 | $-4$ | 6 |
| 11 | $0$ | 6 |
| 13 | $-7$ | 2 |
| 17 | $0$ | 2 |
| 19 | $-7$ | 1 |

On the resulting normalized line the computed values of $W(1,2\delta),W(2,3)$ are $1008,1$. A primitive integral representative of the actual rational automorphic line reduces nontrivially in the entire compact table and satisfies every imposed Hecke equation. It must therefore lie on this very line modulo 1009. In particular each value is nonzero in characteristic zero. The calculation uses no choice of the study prime and does not identify the exact rational normalization of the two values from the modular residues.

## The exact two values and the original logarithms

Only the unordered coordinate-norm partitions $(1,12)$ and $(4,9)$ occur off the axes. This follows from the norms in $\mathbf Z[\omega]$ up to thirteen. For $(1,12)$ representatives up to units are $(1,2\delta)$, and for $(4,9)$ they are $(2,3)$. In each case the full two orders and independent unit rotations give exactly 72 generators. For the axes the old value is $f(o)$ since the generator lies in $K^\times$ or $jK^\times$, the old toric character is trivial, and $j$ is in the normalizer of its one-dimensional line. The spherical equation at the original root is
$$
       0=12\,a_{13}f(o)=72W(1,2\delta)+72W(2,3).
$$
This proves the exact asserted opposite signs, independently of the reduction field. Since $2\log_p\delta=\log_p3$ and units of $\mu_6$ have logarithm zero, the difference of the two squared logarithms is
$$
 (\log_p2+\tfrac12\log_p3)^2-(\log_p2-\log_p3)^2
       =\tfrac34\log_p3\cdot\log_p(16/3).
$$
Both rational arguments are $p$-units and neither is a root of unity. Multiplication by $72w$ proves (1). For the holomorphic weight $4p-2$ source $F_{p,0}$ of the fixed-shell comparison this also gives, at all sufficiently large split primes,
$$
       [Q^{13}]F_{p,0}\ \equiv\
              54w\,q_p(3)\,q_p(16/3)\pmod p ,                        \tag{2}
$$
where $q_p(t)=(t^{p-1}-1)/p\bmod p$ for a unit. Indeed $q_p$ is additive under multiplication and $p^{-2}a^{p-1}b^{p-1}(a^{p-1}-b^{p-1})^2$ reduces to $q_p(a/b)^2$ on this shell. Formula (1) is an exact nonvanishing statement, whereas (2) can vanish at a particular prime.

## The two angular rows at thirteen

In the fixed split model $q$ acts by the matrix with columns $(a,b)$ and $(-\bar b,\bar a)$. A generator of norm thirteen determines the image line of its right ideal. At $\lambda\mid13$ one has $\delta\equiv\pm6\bmod\lambda$. The representative $1+2j\delta$ has slope $\pm1$, a quadratic residue in $\mathbf F_{13}^\times$, and $2+3j$ has slope $2/3=5$, a nonresidue. Rational $\mu_6$ rotations act projectively on these slopes by $\mu_3$, and rational $\delta$ adds $-1$ with exactly the old sign already included. Thus the six residue slopes all have value $w$ and the six nonresidue slopes have value $-w$. The real adelic norm character $\Omega=\epsilon_{13}\circ N_{K/\mathbf Q}$ supplies exactly this quadratic character of the unit ratio at thirteen. Indeed on the split units its value is the product of the two quadratic characters, equivalently the character of their ratio. It has trivial central character, trivial compact units away from thirteen and trivial real-infinity component. Its value on the old ramified uniformizer is $\epsilon_{13}(3)=1$.

For an explicit test vector, take at thirteen the translate of the spherical vector by a matrix carrying the root lattice to the neighbor of slope one. Its toric integral against $\Omega$ is computed by letting the local integral torus units range over the twelve unit slopes. In the full adelic integral the torus class number of $K$ is one, so finite integral units and the compact archimedean factor generate the quotient modulo rational points and the center. The other integral components act on the prescribed old lines trivially. The global units cause no incompatibility since $\Omega$ is a genuine global character. With probability Haar on the twelve unit slopes this period is $w$; changing the common adelic Haar normalization multiplies by a nonzero scalar. Waldspurger's toric formula therefore gives
$$
                  L(E\otimes\epsilon_{13},1)\ne0 .
$$
Indeed the two CM factors of $L(\Pi_K\otimes\Omega,1/2)$ are the two conjugate Hecke characters of this same elliptic twist, whose Hecke $L$-functions agree by conjugation of ideals. Thus the rational curve $y^2=x^3+494325$ has analytic and algebraic rank zero and finite usual Tate–Shafarevich group, by the rank-zero theorem for modular elliptic curves over $\mathbf Q$.

There is a related measure identity, keeping the distinction between the two angular rows. At a sufficiently large ordinary study prime $p\ne13$ write $\nu_+,\nu_-$ for the pure wild measures of one translated thirteen-neighbor of each of the two unit-slope classes. On a fixed class all six measures agree: the rational rotations used above rotate the study-prime argument by an element of $\mu_6$, which has trivial principal part, and carry both the terminal and parent vertices to the corresponding vertices. The two axial translates act by $[\tau^{\pm1}]$ for $\tau=\langle u/\bar u\rangle$ with $u$ a generator above thirteen. The full Hecke equation gives
$$
    6(\nu_++\nu_-)=\bigl(a_{13}-[\tau]-[\tau^{-1}]\bigr)\Theta_f.    \tag{3}
$$
The $\epsilon_{13}$-weighted difference has nonzero spherical toric mass. The difference of the two underlying spherical values at the unmodified study-prime root is $2w$. Axial translations at the study prime act on this quadratic line with scalar $\epsilon_{13}(p)$: reduction of a principal $\pi$ at thirteen has quadratic ratio character $(\frac{\pi/\bar\pi}{13})=(\frac{p}{13})$. Subtracting the two axial contributions in the original ordinary stabilization therefore gives
$$
      (\nu_+-\nu_-)(1)=2w\,(1-\epsilon_{13}(p)/\alpha)^2 ,           \tag{4}
$$
where $(1)$ denotes total mass and $\alpha$ is the original unit root. Here the unit average defining the quadratic projection can be applied before computing the axial values; the two torus rotations have precisely its quadratic eigencharacters. The factor is nonzero, since a Frobenius eigenvalue of a good elliptic curve cannot be $1$ or $-1$ at a rational prime greater than one.

The original study-prime quadratic coefficient belongs to the sum row (3). The fixed unmarked shell (1) and the nonzero mass (4) retain the difference of the two norm-thirteen classes. Passing from these readings to a nonzero quadratic coefficient of the unmarked $p^2$-sphere still needs a relation between the two rows.
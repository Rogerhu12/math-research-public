# Gaussian reflections of the original first wild rows and an integral comparison at the split prime thirteen

Let $K=\mathbf Q(\omega)$, $\delta=1+2\omega$, and let $j^2=-1$, $ja=\bar a j$ in the definite algebra $K+jK$ of discriminant three. We use the rational weight-two quaternionic function $f$ for $E:y^2=x^3+225$ with trivial central and old torus characters, spherical outside $2,3,5$. Its compact table is scaled to be primitive over $\mathbf Z$. We retain the original identities $f(1)=0$ and $R(j)_{\rm old}f=f$. At three the whole of $K_3^\times/\mathbf Q_3^\times$, including its uniformizer, fixes the old line. The [rotary symmetry proof](2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md) determines the sign using a nonzero positive-weight period. The [norm-thirteen compact table](2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md) gives the fixed level, maximal order and projective conventions. Write $W(x,y)=f((x+jy)_{\rm old}^{-1})$ when the reduced norm is prime to $30$.

## Exact integral certificate

[Workflow run 48449928448](https://github.com/Rogerhu12/math-research-public/actions/runs/48449928448) at head <code>6f4cd4e80e554625794cad065e61e74b0cf43b58</code> evaluated the [primitive-table script](../scripts/verify_original_225_gaussian_axis_parity.py). The compact right-torus indices at three and five are $[\bar x:-y]$ modulo $9$ and $5$. Rational units and the ramified uniformizer give 182 compatible signed orbits. At two the sign is $+1$ or $-1$ according as $N x$ is odd or even. For the five Hecke equations at $7,11,13,17,19$ the successive remaining kernel dimensions modulo $1009$ were $6,6,2,2,1$. A minor of rank 181 modulo $1009$ therefore has nonzero determinant over $\mathbf Q$. The script used fraction-free elimination on this minor, cleared denominators, divided by the common gcd, and checked every original Hecke equation over the integers. In the chosen orientation the resulting 182 coordinates have the following multiplicities.

| Value | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| Number | 9 | 18 | 128 | 18 | 9 |

In particular $W(2,3)=W(2,-3)=W(3,2)=2$. For the 4608 ordered residue pairs $(a,b)\bmod180$ satisfying $a^2+b^2\equiv5\bmod12$ and $\gcd(a^2+b^2,30)=1$, **every** $W(a^2-b^2,2ab)$ was zero. For $s=(a+bj)^2$ and the two auxiliary Gaussian rays $t=c+dj,\bar t=c-dj$, the number of signatures with $W(st)+W(s\bar t)$ odd was zero, both for $t=2+3j$ alone and for all the enumerated norm-$1\bmod3$ auxiliary unit ray signatures. Here $W(x+jy)$ abbreviates $W(x,y)$. The first Gaussian residue in the enumeration had $(a,b)=(1,4)$ and norm 17.

## The reflection and the actual first layer

For a sufficiently large prime $p\equiv5\bmod12$, choose a Gaussian generator $\pi=a+bj$ of norm $p$. The norm-$p^2$ primitive vertex represented by $s=\pi^2$ is fixed by $j$. The group
$$
 U=(\mathcal O_K/p^2)^\times/(\mathbf Z/p^2)^\times
   =D\times G,\qquad |D|=p+1,\quad G\simeq\mathbf Z/p
$$
acts simply transitively on the cyclic radius-two sphere. For example, in the unramified quadratic lattice a generator of a primitive line is a unit and two generators of the line differ by a rational unit modulo $p^2$. Use $s$ as the base vertex and an additive coordinate $k$ on $G$. For fixed $k$ sum $f$ on the corresponding $D$-orbit and divide by six, calling the result $H(k)$. The division is integral: rational $\omega,\delta$ act at $p$ as a cyclic group of order six. They fix the value, by rational left translation, the genuine old toric conditions, the trivial infinity type and sphericality elsewhere. The action on the sphere is free.

These are the actual tame sums. Indeed $h_K=1$ expresses the global torus quotient by local unit representatives. The fixed projective unit orbit at $p$ has uniform Haar weights and all other torus factors act trivially on the old or spherical tests. Passing from the global unit quotient to the division by six changes only a nonzero common factor. A nonconstant $H$ has a nonzero primitive Fourier coefficient and hence a nonzero toric period for an actual order-$p$ character of conductor $p^2$. Waldspurger then gives nonvanishing of the original central Hecke factor at that character, with its Galois conjugates. See the [original wild comparison](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md) and the [complete integral comparison](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md).

The adjacencies of the tree give $\sum_k H(k)=(a_p^2-p-1)f(1)/6=0$. Conjugation by $j$ inverts $U$, preserves the base vertex and has old sign $+1$. Consequently
$$
 H(k)=H(-k),\qquad H(0)=-2\sum_{\{k,-k\},\, k\ne0}H(k).             \tag{1}
$$
In particular $H(0)$ is always even. This remains true in any translated coordinate at the unique center of the translated reflection. In the enumeration above the unique fixed point of inversion on the odd group $D/\langle\omega,\delta\rangle$ has the stronger exact weight $W(s)=0$. The other points come in reflection pairs of equal weight.

## A noncentral row and its two actual incidence counts

Take $p\ne13$. At 13 the torus from $K$ is split. Its unit orbit on the first sphere has twelve off-axis vertices; the other two vertices are its eigenlines. The Gaussian quaternions $t=2+3j$ and $\bar t$ generate distinct off-axis vertices fixed by $j$. In fact they are the two Gaussian eigenlines modulo 13; $j$ exchanges the two $K$-eigenlines. Let $B(k)$ be the old function summed on the product of the radius-two tame orbit at $p$ with these twelve off-axis vertices, again divided by the diagonal six. This division is integral by the same rational translations. At 13 the Hecke sum over all fourteen vertices is $a_{13}=-7$ times the original value. The two omitted axes have rational $K$-generators $y=4+\omega$ and $\bar y$ of norm 13. Rational translation preserving the old vectors sends their $p$-marks to the two opposite translates by the wild class $b$ of $y_p$ in $G$; the tame shifts merely permute $D$. Thus, independently of the choice of Artin orientation,
$$
 B(k)=-7H(k)-H(k+b)-H(k-b),\qquad
             H(b)=\frac{-7H(0)-B(0)}2 .                            \tag{2}
$$
Here $b$ need not be nonzero for each individual $p$.

At $k=0$ the product parameter group is $(D\times\mathbf F_{13}^{\times})/\langle\omega,\delta\rangle_{\rm diag}$. Its 2-primary subgroup is cyclic of order four, since the unique involution of $D$ is identified with the order-two element in $\mathbf F_{13}^{\times}$. Thus inversion fixes exactly two quotient classes, represented by $(s,t),(s,\bar t)$. The primitive ideals at distinct places multiply, and the two indicated Gaussian factors commute; their quaternionic evaluations are exactly $W(st)$ and $W(s\bar t)$. All other classes occur in pairs. This proves again that $B(0)$ is even, by (1) applied after the auxiliary orbit sum or by (2). Evenness of its fixed-point contribution is therefore compulsory.

On the particular positive-density Gaussian ray $\pi\equiv1+4j\bmod180$, the two fixed values have absolute values zero and two. To check this without a new varying-prime computation, $st$ has coordinates $(-54,-29)$ and $s\bar t$ has $(-6,61)$ modulo the old modulus. The first is projectively $j$ at three. At that place $j$ normalizes the unique trivial toric line and acts on it by a sign. With the original vector at three, the value at the identity as a functional on the entire compact five-type is invariant under the residual torus at five: rational $\omega,\delta$ generate this torus modulo rational and principal units, the principal subgroup acts trivially at the marked compact level, and all other factors are preserved. Averaging therefore lands on the unique trivial local toric line. Its root value is $f(1)=0$. This proves vanishing also when the three-component is $j$. For $s\bar t$, multiplication by $j$ sends $(-6,61)$ to $(-61,-6)\equiv(2,3)\bmod9$, and $(-6,61)\equiv2(2,3)\bmod5$. Its absolute value is consequently $|W(2,3)|=2$. The ray contains a positive-density set of rational primes: use prime ideals in the indicated Gaussian ray class and discard residue degree two, which have zero prime-ideal density.

Let $e_p$ and $e_{p,13}$ be the numbers, modulo two, of nonfixed reflection pairs whose common table value is odd, on the actual normalized single and double tame orbits at zero. Equations (1)–(2) then yield
$$
                    H(b)\equiv1+e_p+e_{p,13}\pmod2 .               \tag{3}
$$
The integer one comes from half the two fixed values in the double orbit. The single fixed value is zero. Thus if $e_p=e_{p,13}$ for infinitely many primes of this ray, their actual first wild layers are nonzero. Neither equality of these two incidence parities at infinitely many primes nor the nonzero original central derivative follows from the compact table. In particular (1) rules out the proposed center-odd test even before the integral computation.
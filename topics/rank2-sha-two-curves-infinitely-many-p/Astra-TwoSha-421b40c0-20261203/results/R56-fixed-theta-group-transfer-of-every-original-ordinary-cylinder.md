# R56. Fixed Gaussian theta-group transfer for every original ordinary cylinder

Fix one original pair of R23. Use R54 with its fixed flat tame list, nonzero positive theta section $s=\Psi$, square CM elliptic curve $A=\mathbf C/\Lambda$, $\Lambda=\Omega D\mathbf Z[i]$, differential $dZ$, even positive degree $m=d_0D^2$, and the actual bounded measure $\nu=\widehat\nu_p$ of R54(9). In particular $s(0)=0$. Write $s(Z)$ for its entire representative in the reduced frame, and $\widehat s(Q)=\Psi(\log_{A,dZ}Q)$ for the *formal series* in an algebraic coordinate. Take $p$ sufficiently large and split in the full Gaussian ray of R50/R54, and $p\nmid m$. The connected factor is $[\pi]$, $p=\pi\bar\pi$, and $\bar\pi$ denotes the $p$-unit in our differential embedding. The ordinary Igusa coordinate $q:\widehat A\cong\widehat{\mathbf G}_m$ has $d\log q=c_0dZ$. In an identity on the entire open formal disc, $\widehat s$ below denotes the bounded analytic continuation supplied by that measure; near the origin it is the displayed fixed formal Taylor series. Thus, with this interpretation,
$$
           \widehat s(Q)=\int_{\mathbf Z_p}q(Q)^y\,d\nu(y).       \tag{1}
$$
The equality comes from boundedness in R54. Substitution of the value of a torsion logarithm into the outer complex Taylor series is not the interpretation of (1).

## Gaussian divisibility and algebraic coordinates

There is a second Euler distribution in addition to the removed $x$-coordinate factor of R54. Put $N=p^n$, $n\ge1$, $r_n=(\pi/\bar\pi)^n$. Then
$$
             \nu|_{p^n\mathbf Z_p}=\bar\pi^{-n}[r_n]_*\nu .       \tag{2}
$$
Use the original binary lattice theta measure in R54: for $y(z)\in p^n\mathbf Z_p$ substitute $z=\beta'^n z'$ with $y(\beta')=\pi$, $\vartheta(\beta')=1$. At $y^j$ this gives $\pi^{nj}V_p^n$ applied to the full $j$-th theta form. The actual modular CM canonical quotient with its Igusa differential and original full-ray labels multiplies its value by $\bar\pi^{-n(1+j)}$, as in R54. For $4\nmid j$ both moments are zero. Thus the moments give (2) for every $j\ge0$. Polynomial density concludes, retaining the very same $c_0$ on both sides. The measure $\nu$ on units has total mass zero, since its total mass is $s(0)=0$ and (2) also gives zero mass to $p\mathbf Z_p$.

In the reduced frame the line $L$ of $s$ has automorphy factor
$$
 j_\lambda(Z)=\exp\left(\frac{\pi m}{\operatorname{area}(\Lambda)}
                   (\bar\lambda Z+|\lambda|^2/2)\right).
$$
For either $\gamma=\pi^n,\bar\pi^n$, $j_{\gamma\lambda}(\gamma Z)=j_\lambda(Z)^N$ **identically**, including its constant. Consequently the two pullbacks are rigidified-isomorphic to $L_N=L^{\otimes N}$ by the same reduced frame. Put $A_n=[\bar\pi^n]^*s$, $B_n=[\pi^n]^*s$ and
$$
                f_n(Z)=\frac{A_n(Z)}{B_n(Z)}
                       =\frac{\Psi(\bar\pi^n Z)}{\Psi(\pi^n Z)}. \tag{3}
$$
This is a meromorphic doubly periodic function.

Here is a fixed algebraic rational model. Let $\sigma_\Lambda$ be the usual Weierstrass sigma function normalized by $\sigma_\Lambda'(0)=1$. Its quasi-period map is $\eta_\lambda=\pi\bar\lambda/\operatorname{area}(\Lambda)$: rotation by $i$ gives $\eta_{i\lambda}=-i\eta_\lambda$, and Legendre's relation on the positively oriented square basis gives the indicated constant. In $\sigma_\Lambda^m$ the sign semicharacter disappears since $m$ is even. Hence
$$
                       s(Z)=\sigma_\Lambda(Z)^m R(Q),\qquad
            R\in\overline{\mathbf Q}(A),\quad (R)_\infty\le m[O]. \tag{4}
$$
Indeed the quotient is periodic and holomorphic off $O$. The Weierstrass expansion of $\wp=-\partial_Z^2\log\sigma$ has coefficients in the number field of the differential Weierstrass model, by its differential equation and its leading coefficient. The two constants in recovering the sigma series are fixed by oddness and $\sigma'(0)=1$. Together with R54 this gives algebraic Laurent coefficients of $R$ in a fixed algebraic local parameter. A complex rational function on $A$ with bounded pole order at $O$ and such coefficients is algebraic over the field of definition: expand it in an algebraic Riemann–Roch basis and solve an invertible finite set of coefficient equations. In particular the fixed zero divisor $D_s=m[O]+\operatorname{div}R$ is algebraic.

For an odd-degree Gaussian isogeny $\gamma$ above with $N(\gamma)=N$, define
$$
                d_\gamma(Q)=\frac{\sigma_\Lambda(\gamma Z)}
                                      {\gamma\,\sigma_\Lambda(Z)^N}.
$$
It is rational: the exponential factors cancel and the sigma sign semicharacter is preserved by multiplication by a Gaussian integer of odd norm on $\Lambda/2\Lambda$ (it preserves zero and the three nonzero classes, whose signs are respectively $+1$ and $-1$). Its divisor is $[\gamma]^*[O]-N[O]$, with leading term $Z^{1-N}$ at $O$, so it is algebraic. Thus
$$
             f_n(Q)=(\bar\pi^n/\pi^n)^m
                  \left(\frac{d_{\bar\pi^n}(Q)}{d_{\pi^n}(Q)}\right)^m
                  \frac{R([\bar\pi^n]Q)}{R([\pi^n]Q)}.           \tag{5}
$$
This model also gives $L\simeq\mathcal O(m[O])$ over a fixed number field and identifies $s$ and its rigidification in that algebraic line. The quotient in (3) agrees with the meromorphic ratio of actual bounded formal-group functions $\widehat s([\bar\pi^n]Q)/\widehat s([\pi^n]Q)$ by their Laurent expansions.

## The full finite theta group

Let $G=A[\pi^n]$ and $H=A[\bar\pi^n]$, geometric cyclic groups of order $N$. Give $L_N$ the $G$-linearization by descent from $[\pi^n]^*L$ and the $H$-linearization by descent from $[\bar\pi^n]^*L$, both under the exact identifications above. Denote their translation operators by $T_v,T_h$ respectively, using pullback by $Q\mapsto Q+v$ for the former. Then $T_v B_n=B_n$ and $T_h A_n=A_n$. No invariance of $s$ itself under a new torsion subgroup is used.

All points of $G$ are in the ordinary formal disc. Set $\zeta(v)=q([\bar\pi^n]v)$; this is a group isomorphism $G\to\mu_N$, since $[\bar\pi]$ is a formal automorphism. For $a\in\mathbf Z/N$, put $\chi_a(v)=\zeta(v)^a$ and
$$
      S_a=\frac1N\sum_{v\in G}\chi_a(v)^{-1}T_v A_n
          =B_n\,\frac1N\sum_{v\in G}\chi_a(v)^{-1} f_n(Q+v).    \tag{6}
$$
The result is an algebraic holomorphic section of $L_N$: the poles in each ratio translate lie in the fixed $[\pi^n]^*D_s$ with multiplicities, since $[\pi^n](Q+v)=[\pi^n]Q$. These sections decompose $A_n$ by the *actual* full additive Fourier idempotents. On the formal disc, the ratio in each term of (6) is exactly
$$
 \widehat s([\bar\pi^n]Q+[\bar\pi^n]v)/\widehat s([\pi^n]Q).
$$
To justify evaluation across a torsion translate, numerator and denominator are bounded analytic there, the rational quotient agrees with their ratio first as meromorphic functions near $O$, and hence on the open disc by the analytic identity theorem. The formal group law then gives the displayed translation; any removable values are taken after multiplication. From (1) and character orthogonality, the reduced local representative satisfies
$$
           S_a(Q)=\int_{a+p^n\mathbf Z_p}q(Q)^{\bar\pi^n y}\,d\nu(y),
       \qquad S_a(O)=\nu(a+p^n\mathbf Z_p).                      \tag{7}
$$
In particular no Igusa factor or extra $N$ occurs. At $a=0$ formula (2) gives $S_0(Q)=\bar\pi^{-n}\widehat s([\pi^n]Q)$ as a formal representative. The two sides are global sections of the same line, so
$$
                         S_0=\bar\pi^{-n} B_n.                   \tag{8}
$$

For clarity we give the commutator calculation rather than assuming transitivity. In the reduced frame a lift of the translation by a torsion $u$ in $A[mN]$ acts up to scalar as $F(Z)\mapsto\exp(-\pi mN\bar u Z/\operatorname{area}(\Lambda))F(Z+u)$. This is an automorphism because $mN u\in\Lambda$ kills the resulting alternating automorphy character; the precise scalar is fixed by the indicated descent, and cancels from commutators. On $A[N]$ the commutator is therefore the usual perfect oriented Weil pairing at $N$, or its inverse according to convention, raised to $m$: in coordinates of an oriented basis with $v=(v_1,v_2)/N$, $h=(h_1,h_2)/N$, it is $\exp(\pm2\pi i m(v_1h_2-v_2h_1)/N)$. The cyclic groups $G,H$ are complementary direct summands of $A[N]$ by Gaussian factorization; the pairing $G\times H$ is perfect since $p\nmid m$. Hence for each $a$ there is a unique $h_a\in H$ such that translating by $h_a$ carries the $G$-trivial eigenspace to the $\chi_a$-eigenspace. In particular $h_0=0$ and $\operatorname{ord}(h_a)=N/\gcd(a,N)$. Conjugation carries the corresponding Fourier projectors into one another. Using $T_{h_a} A_n=A_n$ and (8) proves the exact section identity
$$
                  S_a=T_{h_a}S_0=\bar\pi^{-n}T_{h_a}B_n.         \tag{9}
$$
The translation scalar in (9) is fixed by $[\bar\pi^n]$-descent; it may not be dropped when computing an actual value in the fiber.

In particular each mass (7) is algebraic and it vanishes precisely when $[\pi^n]h_a\in D_s$. Algebraicity at $O$ follows even without a globally chosen algebraic trivialization of the line: use the Laurent coefficient in (6), where $f_n$ is algebraic, $v,\chi_a(v)$ are algebraic, and the known algebraic leading Taylor term of $B_n$ fixes the fiber scalar. The order of $[\pi^n]h_a$ equals that of $h_a$. The finite fixed divisor $D_s$ contains only finitely many nonzero torsion points. Omitting the finitely many rational primes dividing their orders gives simultaneously at every remaining full-ray $p$
$$
       \nu(a+p^n\mathbf Z_p)\ \ne 0\qquad(n\ge1,\ a\not\equiv0\bmod p^n).
                                                                    \tag{10}
$$
The omitted zero residue itself has mass zero by (8). Thus every unit cylinder, however deep, has nonzero mass even under a putative high-order vanishing of the central Mellin series.

With the canonical complex metric in this reduced frame,
$\|s(Z)\|=|\Psi(Z)|\exp(-\pi m|Z|^2/(2\operatorname{area}(\Lambda)))$.
The two descent linearizations in (9) are isometries since the pullback metrics from the two isogenies both equal that of $L^N$ identically. Under the fixed complex embedding one consequently has the exact archimedean identity
$$
      |\nu(a+p^n\mathbf Z_p)|_\infty
          =N^{-1/2}\,\|s([\pi^n]h_a)\| .                          \tag{11}
$$
In particular this supplies the uniform upper bound $C_s/\sqrt N$, and the actual archimedean values sample a fixed positive theta norm at dual division points.

## Nonvanishing at every finite logarithmic test and its precision

Use the least positive integral representatives and put
$$
  L_n=\sum_{\substack{1\le a<N\\p\nmid a}}\nu(a+N\mathbf Z_p)\log_p a.
$$
For each sufficiently large full-ray $p$ and every $n\ge1$, $L_n\ne0$. To see this, expand the integer logarithms in logarithms of the primes different from $p$ and less than $N$. They are linearly independent over $\mathbf Q$, since a $p$-adic unit rational number of logarithm zero is a root of unity and the products in question are positive. Baker–Brumer makes those logarithms independent over $\overline{\mathbf Q}$ (raise the underlying units to a common sufficiently high power if using the small-log formulation). By Bertrand's postulate there is a prime $b$ with $N/2<b<N$. For $n=1$ it is less than $p$ and for $n\ge2$ it is greater than $p$; it occurs in these positive unit representatives just once, namely $a=b$. Its coefficient is the algebraic nonzero number in (10). This proves the assertion for the stated representatives.

In the $p$-adic limit,
$$
 K_\theta'(0)=\frac{1-\bar\pi^{-1}}{\log_p(1+p)}\lim_{n\to\infty}L_n. \tag{12}
$$
If the full-ray measure is integral (or is scaled by a fixed nonzero scalar into the valuation ring), boundedness gives an elementary error estimate $v_p(L_n-\int_{\mathbf Z_p^\times}\log_p y\,d\nu)\ge n$ in that integral normalization: $\log_p y-\log_p a\in p^n\mathbf Z_p$ on each of the stated cylinders. Thus vanishing of the true logarithmic moment would force $v_p(L_n)\ge n$ for **all** $n$, though every $L_n$ is nonzero. This accuracy alone gives no contradiction.

There is a separate finite **algebraic** test for the first digit of the original derivative. Write $a\mapsto[a]$ for the Teichmüller lift on $\mathbf F_p^\times$, let primes on local representatives in (7) mean $d/dZ$ at $O$ in the original elliptic differential, and put
$$
               E_{p,1}=\sum_{a\in\mathbf F_p^\times}
                                       [a]^{-1}S_a'(O)\quad(n=1).
$$
This number is algebraic by the same algebraic Laurent-expansion proof for (6). The exact identity and the congruence, in integral normalization, are
$$
 E_{p,1}=\bar\pi c_0\int_{\mathbf Z_p^\times}y/[y]\,d\nu(y),\qquad
 \frac{\log_p(1+p)}{1-\bar\pi^{-1}}K_\theta'(0)
        \equiv \frac{E_{p,1}}{\bar\pi c_0}\pmod {p^2}.
                                                                    \tag{13}
$$
In fact the mean on units is zero and $\log_p y=\log_p(y/[y])\equiv y/[y]-1$ modulo $p^2$ for $p\ge3$. Equation (7) gives the derivative factor $\bar\pi c_0$ in the fixed $dZ$ frame. Consequently, for an integral actual measure and unit normalization constants as in R54, $v_p(E_{p,1})=1$ is equivalent to $v_p(K_\theta'(0))=0$. A zero derivative forces $p^2\mid E_{p,1}$. This one digit concerns the actual primitive weight derivative on the ordinary torus, and (6),(9) represent all its terms in one and the same algebraic theta line. Individual terms in (13) are point derivatives of **translated** sections, with the fixed descent scalars. It would change the sum to replace them by unnormalized translates of the complex logarithmic derivative of $\Psi$.

For example their complex size is controlled by the Chern connection of the fixed theta metric: the reduced frame has connection form zero at $O$, so by (9) and the isometry of the two pullback metrics,
$|S_a'(O)|_\infty=|\bar\pi|^{-n}|\pi|^n\,\|(\nabla^{1,0}_{d/dZ}s)([\pi^n]h_a)\|$.
This is uniformly bounded for the chosen embedding. It bounds $|E_{p,1}|_\infty$ by $O_s(p)$; the number is in a varying torsion and character field, so the single complex estimate gives no horizontal restriction on its valuation at the selected prime.

Thus both the full unbounded-depth family of finite nonzero logarithmic tests and a fixed-depth point-derivative test with its first-digit precision are available. Neither proves that the limit in (12) is nonzero for infinitely many $p$.


Complete original comparisons: [R54](R54-fixed-positive-gaussian-theta-section-and-original-ordinary-derivative.md), [R52](R52-original-ordinary-logarithmic-slope-as-one-holomorphic-cm-tangent.md), [R49](R49-ordinary-serre-tate-measure-and-the-original-signed-square.md). The nonvanishing in (10) and the finite-test nonvanishing are intermediate statements; the limit in (12) remains unproved.

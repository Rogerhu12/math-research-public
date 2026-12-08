# The six translates on the Hamilton apartment and the complete even and odd angular tests

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $B=K+bK$, $b^2=-2$ and $ba=\bar a b$ for $a\in K$. Use the [Hamilton transfer](2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md) of $E_{300}$, its vector $f$ on the complete old $\Omega^{-1}$ line for $\Omega=\eta_{3/4}$, and the original pair $E_{225},E_{400}$. The [ternary edge calculation](2026-12-08-the-ternary-edge-of-the-original-hamilton-test-and-the-exact-off-axis-characters.md) and the [operator on this edge](2026-12-08-the-ternary-operator-between-the-two-ramified-uniformizer-signs-of-the-hamilton-test.md) supply respectively the support and the two actual eigenlines at $3$. We use that operator on its original central edge. All central characters are trivial, and $R(g)$ denotes right translation. All vectors below have the same spherical vector at the study prime.

Choose the positive-density ray of the ternary operator. Write $h=b\pi=a+yb$ for its rational quaternion, where $N\pi=p$, $\pi\equiv3-b$ at the prescribed old levels, and $p\equiv11\bmod24$. Put $h_0=2+3b$. The level of the ray can be increased once to act identically to $h_0$ in the entire finite old compact representations used below. At $2$ one takes their common open normal stabilizer on the units, stable under the uniformizer. Define
$$
 f_d=R((h^{-d})^{(p)})f,\qquad d\in\mathbf Z.
$$
At $2,3,5$ this gives exactly the fixed vectors defined by the same powers of $h_0$. Outside $2,3,5,p$ it preserves the original spherical vectors. At $p$ rational left invariance gives $f_d(g_p)=f(h_p^d g_p)$. Put $\alpha^2=-p$, $\mathcal C=\{t\in K_p:Nt=-1/2\}$ and $\ell(t)=\log_p(t/\bar t)$. Write $\mu_d$ for the original stabilized boundary distribution of $f_d$ at the root $o$ and $M_d=\int_{\mathcal C}\ell\,d\mu_d$. Then $M_0=A$ is the original even moment of the rank-two curve. The [rank-one comparison and its two analytic-rank certificates](2026-12-08-a-single-rank-one-pair-in-the-complete-logarithmic-moment-at-a-hamilton-neighbour.md) prove $M_1\ne0$ on this ray for all sufficiently large $p$.

## The six old vectors and all compatible characters

At $2$ the nonscalar part of the type on units factors through $\mathbf F_4^\times$. The quadratic twist depends on reduced norm. An odd power of $h_0$ interchanges the two nontrivial cubic lines. The square acts trivially: writing $h_0=bu$ with $u$ a unit, $h_0^2/(-2)$ has residue $\bar u^3=1$ in $\mathbf F_4^\times$ (here $\bar u$ denotes the residue), and has reduced norm a rational square. The removed central $-2$ acts trivially. This accounts also for the possible scalar twist at $2$.

At $3$, $h_0$ acts on the unit-character space projectively as $D$ or $D^{-1}$ with $D=\operatorname{diag}(4,1)$ in the actual finite type. On this space $D^3=1$, its two eigenvalues are $\omega,\omega^2$, and the ramified uniformizer $\delta$ interchanges them. The two full torus lines on the unit-character space have opposite $\delta$-signs. Consequently for $3\nmid d$, the original-line component of $R(h_0^{-d})f_3^{\rm old}$ is $-f_3^{\rm old}/2$, and the component on the opposite-sign line is nonzero. Here $f_3^{\rm old}$ is the local factor at $3$ of the initial vector $f$. For $3\mid d$ the entire ternary factor is the original vector.

At $5$ use the sign twist of the standard representation of $S_5$ with $T$ generated before the twist by $(123)(45)$ and $v=e_4-e_5$. The element $b$ normalizes $T$, interchanges each nontrivial cubic character with its inverse, has order two projectively, and has odd sign (its determinant $2$ is nonsquare modulo $5$). It is a transposition within $\{1,2,3\}$. Indeed a permutation inverting the ternary cycle must use a transposition there, and multiplying it by $(45)$ would have even sign. In the quaternion algebra modulo $5$ one has $h_0^2=1+2b$ and $h_0^3=2b$. The element $h_0$ is outside the normalizer of $T$, since its two components in $K+bK$ are nonzero. It is a sixth root of unity projectively, of order six since $h_0^3=b$ and $h_0$ is outside the normalizer. Up to naming the ternary labels it is $(ij)(k45)^{\pm1}$, $\{i,j,k\}=\{1,2,3\}$. Its cube sends $v$ to $-v$ in the sign-twisted representation. For $d=\pm1,\pm2$, one coordinate of the translated difference is in $\{1,2,3\}$ and one in $\{4,5\}$. The two primitive sixth Fourier projections are nonzero; so are the two projections of order at most two. For the latter assertion the original trivial line is spanned by $v$, and the quadratic line is spanned by the vector constant on each of the blocks of sizes three and two with zero total sum. Both have nonzero pairing with the translated difference. In particular for $d=\pm2$ the trivial component is $-v/2$, as the even three-cycle carries $(4,5)$ to either $(5,k)$ or $(k,4)$.

It follows as an identity of full adelic vectors that $f_{d+6}=f_d$. For the comparison with global torus sums let $\langle w\rangle$ denote pairing the complete old vector $w$ with **any** of the principal-unit tests at the original root, invariant under tame rotations. This notation includes the locally analytic logarithm, the principal finite character tests, and evaluation at the root. The rational elements $\omega$ and $\delta$ act at $p$ by tame rotations, fix every other good spherical vector, and can be moved from right to left in the complete sum. Integration thus kills every component with product of old eigenvalues different from one on either element. The same assertion holds for average on each complete tame orbit before taking any limit. Let $P_\Theta$ be the product of the three full old projectors, with eigencharacter $\Theta^{-1}$. Set
$$
 \Omega_*=\eta_{60},\qquad \Omega^\#=\Omega(\chi_5\circ N_{K/\mathbf Q}),\qquad
 u_*=P_{\Omega_*}f_1,\quad u_\#=P_{\Omega^\#} f_2 ,
$$
where $\chi_5$ is the quadratic character of conductor $5$. For all the indicated functionals the entire six columns are
$$
\begin{array}{c|cccccc}
 d\bmod6&0&1&2&3&4&5\\ \hline
 \langle f_d\rangle&
 \langle f\rangle&\langle u_*\rangle&
 \frac14\langle f\rangle+\langle u_\#\rangle&
 0&\frac14\langle f\rangle+\langle u_\#\rangle&
 \langle u_*\rangle .
\end{array}                                                     \tag{1}
$$

Indeed, at $d=1,5$ the dyadic cubic is switched and the ternary unit character is fixed. The rational $\omega$ requires the unique primitive sixth character at $5$ with the prescribed nontrivial cubic value. Then $\delta$ selects exactly one of the two signs at $3$. The global $\Omega_*$ has these characters: at $2$, $60/(4/3)=45$ is a sixth power in $K_2$; at $3$ the ratio $80$ is a cube and its square root gives the unramified quadratic extension; at $5$ its primitive tame component has order six. Both projections occur with nonzero coefficients. At $d=3$ the $3$ and $5$ vectors are on the original lines and the dyadic character has switched. Its $\omega$ eigenvalue immediately kills the entire principal branch.

At $d=2,4$ the dyadic and ternary unit characters are original. The $\omega$ condition at $5$ requires one of the two characters of order at most two. The $\delta$ condition now couples the trivial quintic-place character with the original ternary sign and the quadratic character with its opposite. In fact $\chi_5\circ N$ is trivial on $K_2^\times$ (units and the norm of $2$), is unramified quadratic at $3$ with value $\chi_5(3)=-1$ on $\delta$, and supplies the quadratic character of the nonsplit torus at $5$. Both complete old components are nonzero. On the original component the two factors of $-1/2$ multiply to $1/4$ with unchanged dyadic scalar. The two CM factors of the other component are the quadratic twists by $5$ of $E_{225},E_{400}$, namely $E_{28125},E_{50000}$; their central values are separate arithmetic inputs. Finally $R(\delta^{(p)}) f_d=f_{-d}$ since $\delta h\delta^{-1}=2p/h$ and the product of the initial old eigenvalues on this rational element is one. This also proves $P_\Theta f_d=P_\Theta f_{-d}$ for each compatible $\Theta$, because it has trivial product on $\delta$. These arguments keep the full old uniformizer at $3$ and the actual scalar of the sign twist at $5$.

## The six central annuli and both ends of the apartment

Choose $w^2=-2$ in $\mathbf Q_p$ so that $q=(a-wy)/(a+wy)$ has valuation one; changing the sign interchanges the two ends. Put $s=1/w$ and
$$
 z=\frac{t-s}{t+s}=\delta x,\qquad
 t=s\frac{1+z}{1-z},\qquad L(z)=2\log_p\frac{1+z}{1-z}.
$$
The equation $Nt=-1/2=s^2$ gives $\bar z=-z$, and $x$ runs over $\mathbf P^1(\mathbf Q_p)$. The two eigensummands of $b$ are integral and transverse on reduction ($2w$ is a unit); the displayed change of coordinate and its inverse identify the integral conic at $o$ with that projective line. Left $h$ sends $t$ to $(y+at)/(a-2yt)$, hence $z$ to $qz$. Indeed the numerator and denominator of the transformed $z$ factor respectively by $a-wy$ and $a+wy$. The endpoint values of $\ell$ are zero, and on the apartment $\ell=L(\delta x)$, $L(1/z)=L(z)$.

Let $\nu_d$ denote the restriction of $\mu_d$ to $x\in\mathbf Z_p^\times$, with unit variable $u$. Set
$$
 C_d=\int L(\delta u)\,d\nu_d(u),\quad
 A_{d,n}=\int(\delta u)^n\,d\nu_d(u),\quad W_n=\frac{q^n}{\alpha}\quad(n\ge1).
$$
All subscripts $d$ on these quantities are taken in $\mathbf Z/6$. The complete six logarithmic equations are
$$
 M_d=C_d+4\sum_{\substack{n\ge1\\ n\ {\rm odd}}}
 \frac{\displaystyle\sum_{j=1}^6 W_n^j\big(A_{d+j,n}+A_{j-d,n}\big)}
 {n(1-W_n^6)},\qquad d=0,\ldots,5.                               \tag{2}
$$
Thus $C_{-d}=C_d$. For $d=0,3$ the two terms inside the parentheses are equal. For $d=1,2$ the two indices in general differ. In particular the exact equation at $3$ expresses $C_3$ as minus its two endpoint tails. It does not set $C_3$ or either endpoint tail separately to zero.

Here is also the full principal-character system. For any locally analytic principal test $\Phi$ on the image of $\ell$ (including a finite principal character through the angular coordinate), put $\phi(z)=\Phi(L(z))-\Phi(0)$. Let $B_d(\Phi)=\int\Phi(\ell)\,d\mu_d$. Then
$$
 \begin{split}
 B_d(\Phi)={}&\frac{p+1}{p}f_d(o)\Phi(0)
     +\int\phi(\delta u)\,d\nu_d\\
     &+\sum_{k\ge1}\alpha^{-k}
          \left(\int\phi(\delta q^k u)\,d\nu_{d+k}
                 +\int\phi(\delta q^k u)\,d\nu_{k-d}\right).
 \end{split}                                                       \tag{3}
$$
The second equality in the following argument, using inversion, is needed even if the reference has nonzero mass. A depth $r\ge2$ unit cylinder in the coordinate $u$ has depth $r+|k|$ on the annulus $x=q^ku$. Rational left invariance of $h^k$ identifies its value and its predecessor with those for $f_{d+k}$ on the unit cylinder. Comparing the actual stabilized masses $\alpha^{-r}(f_d(v)-\alpha^{-1} f_d(\widehat v))$ gives the exact multiplier $\alpha^{-|k|}$. On the negative annulus use $L(1/z)=L(z)$. The exact $\delta$ relation above acts by $t\mapsto-t$, hence by $u\mapsto\delta^{-2}/u$ on the unit annulus; thus $\nu_{-d}$ is the pushforward of $\nu_d$ by this involution. This gives the second integral in the sum. Summing the first-sphere masses and using $T_pf_d=0$ gives the displayed total mass. With the constant term first removed, both caps of depth $b$ have integrals $O_p(p^{-b/2})$: the analytic test vanishes at each endpoint to order at least one, its increments at depth $r$ are $O_p(p^{-r})$ and the masses are $O_p(p^{r/2})$. In the finite-character case it vanishes entirely on sufficiently small caps, so (3) is a finite sum.

For $\Phi(\ell)=\ell$ one has $L(z)=4\sum_{n\ge1,\ n \ {\rm odd}}z^n/n$ when $|z|_p<1$. Powers $u^n$ have integral Lipschitz bounds uniformly in $n$ on units, so refinement against any of the six distributions gives $v_p(A_{d,n})\ge-C_p$ uniformly. Since $v_p(W_n)=n-1/2$, both summations can be interchanged and rational geometric summation along each of the six progressions gives (2). Formula (3), together with (1), applies to every test $\Phi$ before extracting a logarithm. For example,
$$
 B_2(\Phi)-\tfrac14 B_0(\Phi)=B_{u_\#}(\Phi),\qquad
 B_3(\Phi)=0,\qquad B_1(\ell)=B_{u_*}(\ell)\ne0.                 \tag{4}
$$
At $\Phi=1$ the root value of $f$ is zero by its full toric rank-two central factor, whereas $f_2(o)=u_\#(o)$. A nonzero central product on the $\Omega^\#$ line would certify a nonzero value of the original fixed class table at the individual depth-two vertex $h_p^2o$. It would not evaluate $B_{u_\#}(\ell)$.

## All the comparisons on a single distribution with pure cubic character

For any integers $d,r$ let $j=v_p(x)$ off the two endpoints. Translating **from the state $d+r$** gives
$$
 M_d=\int K_r(x)\,d\mu_{d+r}(x),\qquad
 K_r(x)=\alpha^{\,|j|-|j+r|}L(\delta q^rx).                      \tag{5}
$$
The two caps can be treated by limits as in (3). To prove (5), $h_p^r$ maps $x=q^ju$ to $q^{j+r}u$ and the depth changes by $|j+r|-|j|$. Use the stabilized values on cylinders and their images. In particular $M_0=\int K_1\,d\mu_1$, while the nonvanishing input is $\int K_0\,d\mu_1$. An unconditional refinement puts the three different angular comparisons on a single distribution:
$$
 M_0=\int K_3\,d\mu_3,\qquad M_1=\int K_2\,d\mu_3,\qquad
 M_2=\int K_1\,d\mu_3,\qquad M_3=\int K_0\,d\mu_3=0.              \tag{6}
$$
Here $\mu_3$ transforms under $U=\mu_6$ by a single **nontrivial cubic character**, since the original quintic and ternary factors have returned to their lines, the dyadic cubic has switched, and $\delta$ fixes $f_3$. Indeed $\delta$ interchanges $d$ and $-d$, with $3=-3$ in the actual six-cycle. Define $\tau$ by $\int H(\lambda t)d\mu_3=\tau(\lambda)\int H(t)d\mu_3$ for $\lambda\in U$, using torus multiplication on $t$. Then all three integrals in (6) can use the explicit projector
$$
 \mathcal P K_r(t)=\frac16\sum_{\lambda\in U}\tau(\lambda)^{-1}
               K_r\bigl(x(\lambda t)\bigr).                        \tag{7}
$$
This is a nontrivial projection of the **test**. Pulling a measure translated by $h_p$ back through the same formula is generally different from first discarding all its nontrivial tame projections. At $r=0$ the sum is zero identically, and the same is true for every principal-unit test of $\ell$, giving the entire third-column vanishing in (4).

One can check directly that the three remaining projected tests in (7) are linearly independent modulo locally constant functions, including with the full Busemann factors. Restrict to any common open disk away from the finitely many endpoints and shadow boundaries so every such factor is a fixed nonzero scalar. In the variable $t$ the derivative of each rotated logarithm is $2\,dR/R$ for the corresponding fractional linear coordinate $R$. Its pair of simple poles, after extending scalars to $K_p$, is the rotated inverse image of $\{0,\infty\}$ under $h_p^r$. This Galois pair on the split conic is the pair of eigenlines of a conjugate of the original unramified torus. The torus fixes a unique tree vertex: its root lattice is stable, and its reduction acts transitively on the $p+1$ adjacent edges. Conversely the conjugate pair determines that torus, hence its root. For a given $r>0$ the roots of the six rotated pairs have six distinct first edges, because the reduction of $U$ acts freely on the sphere at the original root. The roots for different $r=1,2,3$ have different distances from $o$. Therefore all eighteen pole pairs are distinct and disjoint (one common eigenline would give its Galois mate too). Within each projected differential the coefficient at every one of its own simple poles is nonzero. Any proposed linear dependence modulo locally constant functions on the disk would give a rational differential identity; the residues force all three coefficients to vanish.

It follows that the full third-column vanishing and the first-column donor cannot identify $K_3$ as a scalar multiple of the detected $K_2$ after the actual tame projection, even allowing a multiple of $K_1$ and arbitrary principal tests at column three. More precisely, as equations on the values of a tame-invariant functional at the original root, (1) maps the three complete old torus lines to independent columns: the $\Omega$ coefficient is zero on both $f_1$ and $f_3$, and it is $1/4$ on $f_2$. The arithmetically sufficient remaining assertion is that $\int\mathcal P K_3\,d\mu_3$ is nonzero for infinitely many primes on the ray. Equivalently the full $M_2$ must differ from the $\Omega^\#$ logarithmic moment there. The known nonzero integral of $\mathcal P K_2$ is at a different distance on the same actual distribution. Neither (1) nor the pole calculation asserts independence of these three *values* for the particular automorphic measure.

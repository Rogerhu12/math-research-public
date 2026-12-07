# The primitive character traces for the two original ordinary projections

Use the study ray, old tensors and Petersson normalization of [R192](R192-the-two-original-first-derivatives-on-one-fixed-ordinary-weight-two-form.md) and [its finite-precision supplement](R192-supplement-the-finite-precision-tail-of-the-fixed-ordinary-weight-two-projections.md). Thus $F_i=\breve h_iD,\ i=A,B$, and $\mathcal C_i=L_0e_{\rm ord}F_i$ detects the first Mellin derivative of $E_{137}$ and $E_{219}$, respectively. Fix $p$ on that ray outside finitely many fixed exceptions. The $p$-component of each $\breve h_i$ is spherical. Write $f=f_0^*$, write $\breve f$ for the prescribed tame test, and take the actual ordinary root $\alpha$ and the other root $\beta$ of $f$. Here $\alpha+\beta=a_p(f)$ and $\alpha\beta=p$, since the full ray has $\epsilon_f(p)=1$. Use a fixed number field $L$ containing $K=\mathbf Q(i)$, all tame fields of definition of the tensors and the fixed finite Petersson row. It contains $\alpha,\beta$ on the whole ray, since these are the two Gaussian prime generators in the fixed CM frame. Enlarge the fixed exceptional set so $L$ is unramified at $p$. Then $L\cap\mathbf Q(\mu_{p^\infty})=\mathbf Q$, since every nontrivial subextension of the latter finite layers is ramified at $p$. The chosen embedding of $L$ defines the valuation and the Gaussian axis used below.

## An integral measure with the two given first moments

For a $p$-unit $y$ put $j(y)=\log_p(y)/(2\log_p(1+p))\in\mathbf Z_p$. For $b\ge0$ and $u\in\mathbf Z/p^b$ form the weight-one theta series
$$
 G_{b,u}(q)=\sum_{\substack{(\mathfrak a,p\,{\rm cond}\eta)=1\\
 j(\bar z/z)\equiv u\ (p^b)}} \eta(\mathfrak a)q^{N\mathfrak a},
 \qquad (z)=\mathfrak a .
$$
The index is independent of associates. For $b=0$ this is $G^{[p]}$. In every case it is classical of $p$-level at most $p^{e_b}$, $e_b=2(b+1)$, has unchanged tame data and trivial $p$-central type. This follows by characteristic-zero Fourier inversion of the indicator: each character on the additive quotient supplies an anticyclotomic Hecke character through $z\mapsto j(\bar z/z)$, ramified equally at the two split places; the trivial summand uses the usual $p$-depletion. The old nontrivial conjugation ratio at 137 gives cuspidality. Integral Fourier coefficients on every required ordinary determinant-component chart follow directly from the indicator, as for the integer weights in the finite-precision supplement.

If $Y$ is a classical weight-two form at the common tame level and $K_0(p^e)$, $e\ge1$, with the prescribed central character, set
$$
 \mathscr L_e(Y)=\alpha^{-(e-1)}\,\ell R_p(U)U^{e-1}Y,\qquad
 R_p(U)=\frac{(U-\beta)(U^2-1)}{(\alpha-\beta)(\alpha^2-1)}.                 \tag{1}
$$
Here $\ell$ is exactly the low-coefficient row for the tame Petersson ratio $(\breve f,H)/(f,f)$ on all tame cusp forms. The preceding supplement proves $U^{e-1}Y$ is at level $K_0(p)$ and, there, $\ell R_p(U)U^n=\alpha^n\ell R_p(U)$ for all $n\ge0$. Therefore $\mathscr L_{e'}(Y)=\mathscr L_e(Y)$ whenever $e'\ge e$ (with the old inclusion). This compatibility includes the scalar $\alpha^{-(e-1)}$. All operations in (1) are integral on the required component charts for large $p$.

Define $\mu_{i,b}(u)=\mathscr L_{e_b}(\breve h_iG_{b,u})\in L$. These algebraic numbers are $p$-integral and satisfy the exact identities
$$
 \sum_{u'\mapsto u}\mu_{i,b+1}(u')=\mu_{i,b}(u),\qquad\mu_{i,0}(0)=0.        \tag{2}
$$
The first follows by disjointly partitioning the same ideal sum and applying (1). The second is the zero central trilinear with the actual undeformed $G^{[p]}$ in each column of R192. Thus they define bounded $L_p$-valued measures on $\mathbf Z_p$. Set $S_{i,0}=0$ and $S_{i,b}=\sum_{u=0}^{p^b-1}u\mu_{i,b}(u)$. The classical scalar-weight approximant in the finite-precision proof was exactly $\sum_u uG_{b,u}$. Consequently
$$
 S_{i,b}\equiv\mathcal C_i\pmod {p^b},\qquad \int_{\mathbf Z_p}x\,d\mu_i(x)
       =\mathcal C_i .                                                         \tag{3}
$$
The congruence uses the true $L_0$-normalization of R192, Lemma 2.19, (2.52) of Darmon–Rotger. The unknown unit of a comparison of orders with the original Mellin *function* is not inserted into (1)–(3).

Choose coherent primitive roots $\zeta_b$ of unity of order $p^b$, $b\ge1$. Write
$$
 \chi_b((z))=\zeta_b^{\,j(\bar z/z)},\quad H_b=\theta(\eta\chi_b),\quad
 \Xi_{i,b}=\mathscr L_{e_b}(\breve h_iH_b)
          =\sum_u\zeta_b^u\mu_{i,b}(u)\in L(\zeta_b).
$$
The exact $p$-conductor exponent of each of the two local Hecke characters is $b+1$: the logarithm on $1+p\mathbf Z_p$ divided by $\log_p(1+p)$ has kernel $1+p^{b+1}\mathbf Z_p$ after reduction modulo $p^b$. The factor $2$ is a unit. At $p$, $H_b$ is the normalized newvector of the split principal series of conductor exponent $e_b$. In particular both missing Euler axes are now automatic.

The following is one field trace of the specified primitive period, for each increment of the original first moment:
$$
 \boxed{\quad S_{i,b}-S_{i,b-1}
  ={\rm Tr}_{L(\zeta_b)/L}\frac{\Xi_{i,b}}{\zeta_b^{-1}-1}
  =p^{b-1}\sum_{u=0}^{p^b-1}\left\lfloor\frac{u}{p^{b-1}}\right\rfloor
                                \mu_{i,b}(u).\quad}                              \tag{4}
$$
Indeed on $C_m$, $m=p^b$, the finite Fourier coefficients of the representatives $u=0,\ldots,m-1$ are the average $(m-1)/2$ and $1/(\zeta_b^{-v}-1)$ in frequency $v\ne0$. Differentiate the finite geometric series, obtaining $m^{-1}\sum_{u=0}^{m-1}u x^u=(x-1)^{-1}$ for $x\ne1,\ x^m=1$. The constant disappears by (2), the lower-order frequencies reproduce $S_{i,b-1}$ by compatibility and the vanishing constant there, and each primitive frequency occurs once in the indicated trace by disjointness of fields. The last equality is the difference of the two ordinary representatives in a residue class. In contrast the unweighted field trace is
$$
 {\rm Tr}_{L(\zeta_b)/L}\Xi_{i,b}
       =p^{b-1}\big(p\mu_{i,b}(0)-\mu_{i,b-1}(0)\big).
$$
This follows by summing the primitive additive characters. Equations (3),(4) express each true row as a convergent sum of primitive, weighted field traces.

## The Petersson integral for a primitive term

Use invariant probability-covolume normalization on each level by realizing Petersson pairings as a single adelic pairing. Keep the tame vectors and the original determinant-component sum. At $p$ write $v_0$ for the unramified spherical vector of $f$, $v_j=p^jV_{p^j}v_0$ for its unitary translate in weight two. Globally $\breve v_j$ uses that local vector and the original $\breve f$ at the other places. Normalize the local spherical pairing to one. The inner product of $v_0$ and $v_1$ is $c=(\alpha+\beta)/(p+1)$: the $p+1$ spherical neighbours have equal matrix coefficient and their sum acts by $a_p(f)$ in weight-two normalization. On the two degeneracies the normalized $\alpha$-row is the functional which sends $s_\alpha=v_0-v_1/\alpha$ to one and $s_\beta=v_0-v_1/\beta$ to zero. In the two dual spherical translates it is
$$
 A\,v_0^\vee+B\,v_1^\vee,\qquad
 A=-\frac{\alpha(p+1)}{(\alpha-\beta)(\alpha^2-1)},\quad
 B=-\alpha A .                                                                 \tag{5}
$$
For example, its values on $v_0,v_1$ are $\alpha/(\alpha-\beta),p/(\alpha-\beta)$, respectively. Solving $A+cB=\alpha/(\alpha-\beta)$, $cA+B=p/(\alpha-\beta)$ gives (5). Both displayed coefficients are $p$-units on the chosen ray. They act on the linear functional, outside the Petersson pairings. On another tame system both spherical functionals vanish by orthogonality, and the $p$-new part has no spherical projection. Therefore (5), with the normalized tame pairing of R192, represents exactly $\ell R_p(U)$ at level $K_0(p)$.

In full adelic Haar pairing the adjoint of one $U$-step against $v_j$ replaces it by $p v_{j+1}$, even when the other input has higher level. Indeed the $p$ weight-two slash representatives are $b_r=\left(\begin{smallmatrix}1&r\\0&p\end{smallmatrix}\right)$, and $b_r^{-1}$ is projectively $n(-r){\rm diag}(p,1)$. The spherical translate $v_j$ is invariant under these integral translations, since conjugating them to its spherical frame gives $n(-p^jr)$. Every summand on the dual side has the stipulated normalization. At other places use the identity, or choose fixed representatives preserving the tame frame. This gives, for the actual primitive input, the single integral
$$
 \boxed{\quad \Xi_{i,b}
  =B\,\beta^{e_b-1}\,
        {(\breve v_{e_b},\,\breve h_i H_b)_{\rm av}\over (f,f)_{\rm av}} .\quad} \tag{6}
$$
To see this, move all $e_b-1$ steps in (1) to (5), obtaining $(p/\alpha)^{e_b-1}$ times the two adjacent translates at distances $e_b-1,e_b$. The former is zero: at $p$, the two test vectors $v_{e_b-1}$ and $h_i$ are both $K_0(p^{e_b-1})$-fixed, whereas averaging the newvector $H_b$ over that group gives zero by its exact conductor. This leaves precisely (6), since $p/\alpha=\beta$. If using unaveraged classical Petersson integrals upstairs and downstairs in (6), include the reciprocal of $[{\rm GL}_2(\mathbf Z_p):K_0(p^{e_b})]=(p+1)p^{e_b-1}$. In particular (6) encodes an actual specified old translate of the dominant form, without replacing a primitive trace by an arbitrary local test. The unramified–unramified–conductor-$e_b$ local test theorem also certifies this last translate is a nonzero local test ([Dimitrov–Nyssen, Theorem 5](https://arxiv.org/pdf/0810.1807)).

## The unchanged tame tests at primitive characters

For the paired local Ichino readings of (6), relative to the primitive-centre data of R192 at the fixed tame places, the normalized nonzero factors stay $p$-units for all $b$ once finitely many study primes are excluded. This statement is about the tame factors; it does not remove $\beta^{e_b-1}$ in (6). Here are details of the uniformity.

At a nonsplit old place the unramified $p$-power-order character $\chi_b$ is trivial, since its local prime ideal is fixed by conjugation and $\chi_b^c=\chi_b^{-1}$. At a split old prime $v$ only the unramified parameter $X=\chi_b(\mathfrak v)$ on the $g$-leg varies, with inverse at the other place. In the compact model the inducing characters on the maximal compact subgroup do not change. Its normalized paired local factor is a rational function of $X,X^{-1}$ over a fixed algebraic coefficient field, regular and nonzero at $X=1$. Nonvanishing at 1 is the old original choice of trilinear test in R192, including the $(0,1,1)$ tensor at 2473. The spherical normalized factor is one at all the other unmarked places.

For a direct check of rationality, take a principal compact subgroup $J$ contained in the stabilizers of all fixed local vectors, normal in the maximal compact. In the normalized induced compact model its finite-dimensional $J$-fixed space and chosen compact vectors are independent of $X$. Changing the scalar of the vector does not affect the normalized paired integral. For $a={\rm diag}(v,1)$ let $C(X)$ be the averaging operator on the probability double coset $JaJ$. Its entries are Laurent polynomials in $X$ with fixed algebraic coefficients, by finite coset summation and induction. Probability convolution on $Ja^nJ$ equals the $n$-th power of that average: the upper-unipotent, diagonal, lower-unipotent decomposition of $J$ gives $JaJ a^nJ=Ja^{n+1}J$ and bi-invariance gives the probability measure there. For the two fixed factors use the corresponding fixed matrices. Cartan decomposition and the finitely many choices of exterior compact cosets express the tail of the triple matrix-coefficient integral as finite sums of matrix entries of the geometric resolvent of $v C_f\otimes C_h\otimes C(X)$. At $X=1$ it converges and has no pole: for a unitary principal series every such matrix coefficient along $a^n$ is bounded by a fixed multiple of $(n+1)v^{-n/2}$, by the compact induction formula and the spherical majorant. Supercuspidal coefficients have compact support modulo centre. These cover the fixed CM local factors. The local adjoint and triple Euler factors in the normalization are rational as well, with nonzero finite values at the unitary parameters in question. This proves the claimed regular, nonzero rational function at the centre; any removable factors in one variable can be cancelled over the fixed coefficient field. Write it as $P(X)/Q(X)$ with $P(1)Q(1)\ne0$. For sufficiently large study $p$, its fixed coefficients are $p$-integral and $P(1)Q(1)$ is a unit. Every $p$-power root of unity is congruent to 1 in the residue field. Thus its value at $X=\chi_b(\mathfrak v)$ is a unit uniformly in the layer. The old epsilon signs, translations and markings are exactly those in the chosen initial local pairings.

The remaining nonvanishing required on this ray is that for at least one of the two prescribed columns the sum in (4) through some depth $b$ is nonzero modulo $p^b$, for infinitely many study $p$. By (3) this is exactly the first-moment detection problem for the normalized projections. A nonzero local outer translate or even nonzero individual primitive periods does not evaluate this weighted field trace.

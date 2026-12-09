# The two elliptic resolvent matrices on the fixed division fiber and the integral period of the Artin quotient

We retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $R=(-6,3)$, $q=p^2$, and the two permutation sets in [the affine Artin quotient](2026-12-09-the-affine-artin-quotient-of-the-fixed-division-point-and-its-two-rational-critical-values.md). Throughout, $p$ is a sufficiently large inert prime. We calculate the integral determinant in that period argument and give two matrices on the original elliptic curve. The first gives the analytic denominator, with its old and study Euler factors omitted. The second has the affine division fiber as its row set. There is a uniform upper bound for the valuation of every nontrivial additive eigenvalue of the second matrix. Its Fourier components also give explicit Kummer generators for the actual Hecke characters in the numerator.

## Integral determinant periods

For a finite $G_{\mathbf Q}$-set $S$, let $B(S)=\operatorname{Map}_{G_{\mathbf Q}}(S,\overline{\mathbf Q})$ denote its étale algebra. Write $B_A,B_B$ for the algebras of $[p^n]^{-1}R$ and $E[p^n]$. Their signatures agree. At $p$ the conductor exponent of their virtual permutation difference is $2c_m$, where $m=\max(0,n-e_p(R))$ and $c_m=(q^m-1)/(q-1)$. Indeed passage from $\mathbf Q_p$ to $K_p$ is unramified, so does not change the inertia filtration. At $2,3,5$ the two local Galois sets are isomorphic since there is a local $p^n$-division point of $R$ over $\mathbf Q_\ell$ for all sufficiently large $p$. Elsewhere both are unramified. Hence their signed discriminants satisfy
$$
                        \frac{\operatorname{disc}B_A}
                             {\operatorname{disc}B_B}=p^{2c_m}.       \tag{1}
$$
For either étale algebra use an integral basis of its ring of integers and the Betti characteristic functions of the individual embeddings. The determinant of the de Rham to Betti evaluation matrix squares to the signed discriminant. The Deligne comparison uses the inverse matrix. To pass to Betti plus/minus bases of the form $e_i+e_{\bar i}, e_i-e_{\bar i}$ costs exactly the same power of $2$ for $B_A$ and $B_B$. The periods of the common rank-two induced motive cancel with exactly the same multiplicities as in the linked proof. Thus the absolute value of the virtual determinant period, with these bases and the same bases of the rank-two factor, is $p^{-c_m}$ at either critical integer. This gives a specific normalized rational value $p^{c_m}A_n(2)$.

## The degree-one CM denominator as an index

Take the complex uniformization $\mathbf C/(\Omega\mathcal O_K)$ of $E$ for $dx/(2y)$, so $x(z)=\wp(z;\Omega\mathcal O_K)$. Let $\mathcal A=\{a\Omega/90:a\in\Delta_{90}\}$ be the marked orbit used in the original CM marking at level $90$, where $\Delta_{90}$ is the subgroup of $(\mathcal O_K/90)^\times$ consisting of the canonical CM generators. Equivalently, among the six generators of each ideal prime to $90$, the generator $\phi(\mathfrak a)$ is the unique one whose reduction belongs to $\Delta_{90}$. This subgroup has $648$ elements, is Galois stable as a set of points, and the six units act freely on its translates. Define
$$
 \mathcal A_j=[d_j]\mathcal A\subset E[90],\quad
 d_jp^j\equiv1\pmod {90},\qquad
 F_j(P)=\sum_{A\in\mathcal A_j}x(P+A).
$$
Each orbit $\mathcal A_j$ consists of exactly $648$ points of $E[90]$. These are rational functions over $K$ of degree $1296$ since their double poles are distinct. There are only finitely many of them as $p,j$ vary. Put $V_n=K(E[p^n])$, $G_n=(\mathcal O_K/p^n)^\times$. Mark the primitive $T_n$ by the parameter $(90^{-1}\bmod p^n)\Omega/p^n$. A bar over an Euler product below does not indicate depletion. We use a superscript $(90p)$ for omission of all primes dividing $90p$.

For every character $\eta$ of $G_n$ Fourier evaluation gives
$$
 L_K^{(90p)}\big(\bar\phi^2\cdot\eta(\phi\bmod p^n),2\big)
       =\frac{\Omega^2}{(90p^n)^2}
                     \sum_{v\in G_n}\eta(v)\,F_n([v]T_n).           \tag{2}
$$
Indeed each ideal has its single marked generator $x_0$, and $\bar\phi(\mathfrak a)^2/(N\mathfrak a)^2=x_0^{-2}$. Separate the generator sum into its residue classes modulo $90p^n$, initially inserting $|x_0|^{-2t}$ for $t>0$ and then continuing to $t=0$. In each class the regularized sum is the Weierstrass function at the corresponding division parameter, times $\Omega^2/(90p^n)^2$. The weight-two constant of the hexagonal lattice vanishes by the action of its sixth roots of unity. More explicitly, subtraction of the series in the zero class gives the usual absolutely convergent Weierstrass difference at $t=0$; the term caused by differentiating the radial factor tends to zero in the difference since the tail has exponent at least three. The zero-class regularization vanishes by rotation for all $t>0$. The Chinese remainder decomposition gives exactly $A+[v]T_n$. This proof includes imprimitive $\eta$ with the stated depletion.

The nonvanishing at the right edge follows by the $3+4\cos\theta+\cos2\theta$ argument of the linked proof for each unitary Hecke character obtained here. All omitted Euler polynomials are nonzero at $2$ by their absolute values. Thus $F_n(T_n)$ is a normal basis generator for $V_n/K$. In fact the determinant of the group matrix with entries $F_n([uv^{-1}]T_n)$, $u,v\in G_n$, is exactly
$$
       \left(\frac{(90p^n)^2}{\Omega^2}\right)^{|G_n|}
                       L_{V_n}^{(90p)}(\bar\phi^2\circ N,2).        \tag{3}
$$
The finite Fourier product gives the determinant and induction gives the $L$-value. At the unique prime of $V_n$ over $p$ the element and all its conjugates are integral since their arguments specialize to nonzero points of order prime to $p$. Write $\Lambda_n$ for the $\mathcal O_{K_p}$-span of those conjugates and $\mathscr O_n$ for the ring of integers of $K_p(E[p^n])$. Comparing the group matrix, up to a permutation of columns, with the embedding matrix of the conjugate basis of $\Lambda_n$ gives
$$
 v_p\!\left(\det(F_n([uv^{-1}]T_n))\right)
       =\tfrac12\big(n|G_n|-q^{n-1}\big)
                    +\operatorname{length}_{\mathcal O_{K_p}}
                                     (\mathscr O_n/\Lambda_n).      \tag{4}
$$
The first summand is half the local different exponent computed in the linked note. This formula specifies the remaining denominator lattice index inside a single abelian torsion field.

## All additive characters on the marked affine fiber

Choose one positive integer $u$ such that $R^*=[u]R$ avoids the zeros of $F_0$ and both $R^*$ and $-R^*$ avoid the poles and critical points of each of the finitely many functions $F_j$. Such a choice exists by the infinite order of $R$ and separability of the functions in characteristic zero. For every $p\nmid u$ multiplication by $u$ identifies the two division fibers of $R$ and $R^*$ equivariantly and gives the same fields. We use this fixed choice below. On fibers $[p^n]P=R^*$ and $T\in E[p^n]$ take the matrix
$$
                            C_{P,T}=F_n(P-T).                       \tag{5}
$$
Every entry is $p$-integral for all sufficiently large inert $p$, uniformly in $n$. In fact on the special fiber $[p]=-\operatorname{Fr}_{q}$, all reductions of $P$ coincide with $(-1)^n\bar R^*$, and the finite conditions in the choice of $u$ persist outside a fixed finite set of primes.

Identify the rows by choosing $P_n$ in the affine fiber. For an additive character $\lambda$ on $E[p^n]$ put $S_n(\lambda)=\sum_T\lambda(T)F_n(P_n+T)$. Changing the origin multiplies this quantity by a root of unity. The determinant of (5) is, up to ordering, the product of all the $S_n(\lambda)$. The determinant belongs to $K$ since row and column permutations for $G_K$ have the same sign.

For $j\le n$, tracing over the kernel of $[p^{n-j}]$ relates each order-$p^j$ eigenvalue at layer $n$ to $q^{n-j}$ times the corresponding eigenvalue at layer $j$. Indeed
$$
 \sum_{T\in E[h]}x(Z+T)=h^2 x([h]Z)\qquad(h=p^{n-j}),
$$
by the equal polar parts and the rotation symmetry of the lattice. Multiplication by $h$ transports the sets $\mathcal A_n$ bijectively to $\mathcal A_j$. In particular the trivial eigenvalue at layer $n$ is $q^n F_0(R^*)$.

For a fixed local embedding at $p$, every order-$p^n$ character has the same resolvent valuation. The local CM character surjects onto $S_n^\times$. An element with linear part $a$ carries $P_n$ to $P_n+b$ for some $b$, whose effect on the resolvent is a root of unity. The action on $\mu_{p^n}$ has exponent $N(a)$ by the Weil pairing. Thus the parameter of the additive character under the trace pairing is multiplied by $N(a)/a=\bar a$. These multipliers are transitive on all primitive parameters. Fullness of the local translations is unnecessary here.

For $0\ne T_0\in E[p]$, the difference $F_n(P_n+T_0)-F_n(P_n)$ has valuation exactly $1/(q-1)$. Indeed a translation by $T_0$ in the formal group has parameter of that valuation, and the differential of $F_n$ at the common reduction is a unit. The expansion has integral coefficients since the point of reduction avoids all poles. In the finite Fourier inversion of this difference, characters of order dividing $p^{n-1}$ disappear. All surviving factors $\lambda(T_0)-1$ have valuation $1/(p-1)$. We obtain the uniform bound
$$
             v_p S_n(\lambda)\le 2n-\frac{p}{q-1}
                    \qquad(\operatorname{ord}\lambda=p^n).          \tag{6}
$$
Indeed Fourier inversion multiplies the original difference by $q^n$. The minimum valuation of its surviving terms is the common primitive valuation plus $1/(p-1)$, and it cannot exceed $2n+1/(q-1)$. In particular every primitive resolvent is nonzero. By the trace identity and the nonzero trivial eigenvalue, (5) is invertible in every layer. For each nontrivial character the valuation of $q^{-n}S_n(\lambda)$ is strictly negative. For the trivial character it is zero for all sufficiently large $p$.

## A sharper bound and the exact first determinant

For all primitive characters and all $n\ge1$ one has
$$
             v_p(q^{-n}S_n(\lambda))\le-\frac{p}{p+1}.
                                                                    \tag{7}
$$
At $n=1$ equality holds for every nontrivial character, and
$$
                         v_p(\det C)=p^2+p.                         \tag{8}
$$

Here are the details including the integral reduction before evaluation at the possibly ramified point $P_n$. Over the unramified local CM coefficient ring take a formal parameter $T$ with tangent one for the chosen differential and with $T([u]Z)=uT(Z)$ for $u\in\mu_{q-1}$. Averaging any integral parameter of tangent one against these tame units produces such a parameter. Its formal logarithm has derivative $1+O(T^{q-1})$ with integral coefficients by equivariance and integrality of the invariant differential. On the translated open set where all the special-fiber poles have been removed write
$$
                F_n(P+Z)=\sum_{k\ge0} A_k(P)T(Z)^k.
$$
These are integral functions on the formal completion along that open set. Write $D$ for the invariant derivation dual to $dx/(2y)$. Modulo $p$, $D^{p-1}x$ is the nonzero constant $(p-1)!a_p$, where
$$
                  a_p=\binom{(p-1)/2}{(p-2)/3}225^{(p+1)/6}.
$$
For example Cartier applied to $x\,dx/(2y)$ gives $a_p\,dx/(2y)$ by extracting $x^{p-1}$ in $x(x^3+225)^{(p-1)/2}$. In the translated parameter the invariant differential is $dT$ through degree $p-1$. Cartier extracts exactly the coefficient of degree $p-1$ at each point. This proves the assertion about $D^{p-1}$ as an identity of functions. Summing the $648$ translates, differentiating the Taylor expansion $p-1$ times and comparing through degree $q-p$ now shows
$$
       A_{p-1}\equiv648a_p,\qquad
       A_{jp+p-1}\equiv0\pmod p\quad(1\le j\le p-1).              \tag{9}
$$
Indeed the expansion of the translated constant has no positive powers and $(jp+p-1)\cdots(jp+1)\equiv(p-1)!\pmod p$. Replacing $D$ by $d/dT$ in this comparison is valid to the indicated order: in a composite of $p-1$ derivatives any error from the factor $1+O(T^{q-1})$ has degree at least $q-1-(p-2)>q-p$. The congruences in (9) are in the integral open-set ring, so evaluation at $P_n$ retains the entire factor $p$.

Fix $0\ne T_0\in E[p]$ and set $\pi=T(T_0)$, of valuation $1/(q-1)$. Apply the Fourier inversion used in (6) to the linear combination
$$
       \sum_{u\in\mu_{q-1}}u^{-(p-1)}F_n(P_n+[u]T_0).
$$
Its valuation is exactly $(p-1)/(q-1)$ by (9) and the tame power sums. In Fourier inversion all nonprimitive characters disappear. For each primitive one its new multiplier is a Gauss sum on $\mathbf F_q$ for the character $u^{-(p-1)}$ and a nontrivial additive character. Its valuation is $1$ by the base-$p$ digit sum formula. This proves (7). The precise Gauss valuation used here is also the valuation part of [Gross–Koblitz, Theorem 1.7](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf).

For $n=1$ expand the original additive Fourier sum in powers of $\pi$, including $T=0$. The constant term cancels. Group positive powers by their residue $r$ modulo $q-1$, using $1\le r\le q-1$. Put $r=a+pb$ with $0\le a,b<p$. For every $r$ the valuation of the normalized Gauss multiplier times $\pi^r$ equals
$$
                     -\frac{pa+b}{q-1}.
$$
For $r<q-1$ this follows from the digit sum of $q-1-r$; for $r=q-1$ the sum on the nonzero elements is $-1$. The remaining coefficient in that residue class is $A_r(P_1)$ plus terms divisible by $p$ since $v_p(\pi^{q-1})=1$. The only $r$ with $pa+b>p(p-1)$ have $a=p-1,\ b>0$, exactly the vanishing coefficients in (9). Equality $pa+b=p(p-1)$ occurs only at $r=p-1$, where the coefficient is a unit. This proves equality in (7) without any cancellation assumption. The trivial eigenvalue has valuation two, and each of the other $q-1$ has valuation $2-p/(p+1)$. Their product proves (8).

## The actual Hecke numerator read from the same affine matrix

Put $N=p^j$, $X_j=K(E[N],P_j)$, and choose a primitive point $Q\in E[N]$. Let $e_N$ denote the Weil pairing and take the additive character $\lambda_Q(T)=e_N(T,Q)$. Identify the target roots of unity with those in the fixed complex embedding for the Hecke $L$-function. Define a number using the matrix in (5) by
$$
 D_{j,Q}=\big(q^{-j}S_j(\lambda_Q)\big)^{-N}\in V_j^\times .
                                                                    \tag{10}
$$
It is defined for every $j$ by (7), and is independent of the origin used in the affine fiber. Indeed write $P_j=P_j^*$ for a division point of $R^*$ and $b(g)=gP_j^*-P_j^*$. Each $g\in G_{V_j}$ fixes $\mu_N$ and $E[N]$ and sends $S_j(\lambda_Q)$ to $\lambda_Q(-b(g))S_j(\lambda_Q)$. Thus the inverse resolvent is an explicit $N$th root of (10), and its Kummer character on $G_{V_j}$ is precisely $e_N(b(g),Q)$. To use the original division point of $R$ choose $P_j^*=[u]P_j^{R}$ and replace $Q$ by $[u^{-1}\bmod N]Q$. Perfectness of the Weil pairing identifies the trace character specifying $\chi_j$ in the linked Artin factorization with a unique such $Q$. In particular the field $V_j(D_{j,[u^{-1}]Q}^{1/N})$ is exactly the cyclic degree-$N$ subfield of $X_j/V_j$ cut out by $\chi_j$.

For an unramified prime $\mathfrak v\nmid90p$ of $V_j$, let $(D/\mathfrak v)_N$ be its arithmetic-Frobenius power residue. As the Kummer extension is unramified there, $v_\mathfrak v(D)$ is divisible by $N$. Dividing $D$ by an $N$th power locally makes it a unit. Its residue raised to $(N\mathfrak v-1)/N$ gives $(D/\mathfrak v)_N$ independently of the choice. Consequently the actual primitive numerator at this layer, with the indicated primes omitted, is exactly
$$
 L_{V_j}^{(90p)}(\bar\phi^2\circ N_{V_j/K}\cdot\chi_j,s)
 =
 \prod_{\mathfrak v\nmid90p}
 \left(1-
 \frac{\bar\phi(N_{V_j/K}\mathfrak v)^2
               (D_{j,[u^{-1}]Q}/\mathfrak v)_N}
      {(N\mathfrak v)^s}\right)^{-1}.                              \tag{11}
$$
This holds first for $\Re s>2$ and then by continuation. The equality of the two global finite-order characters, proved by their identical Galois action, also identifies all the local factors when the primitive factors are restored. At $p$ the conductor is the one in the linked affine Artin formula, including the locally split case $j\le e_p(R)$. Equation (11) specifies how each prime uses the original matrix to compute the numerator. Its specialization still requires the value of the resulting Hecke $L$-function. In particular (8) alone does not give a bound on $v_p A_n(2)$ or on the strict Selmer image.

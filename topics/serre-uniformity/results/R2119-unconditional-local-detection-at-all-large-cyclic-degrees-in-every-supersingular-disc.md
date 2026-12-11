# Unconditional local detection at all large cyclic prime-power degrees in every supersingular disc

**Proved.** For every sufficiently large $p$, let $E/\mathbf Q_p$ have potentially good supersingular reduction. For **every** prime $r\ne p$ and every integer $n\ge1$ with
$$
                              N=r^n\ge p^8,
$$
there are cyclic subgroups $C,C'\subset E[N]$ of order $N$ such that
$$
       v_p\left(\frac{u_N(E,C')}{u_N(E,C)}-1\right)=1,\qquad
                u_N(z)=N^{12}\frac{\Delta(Nz)}{\Delta(z)} .       \tag{1}
$$
The ratio is a nontrivial class modulo $p$-th powers in the projective division field at $p$, and remains so in its unramified extensions. There is no Wieferich or image hypothesis, nor any condition on the depth of the invariant in its residue disc.

In particular every actual exceptional point, integral or nonintegral, has nonzero global cyclic ratio classes for all these degrees. Indeed the local nonsplit-normalizer condition at $p$ forces potentially good supersingular reduction. In the potentially multiplicative case the two inertia characters up to twist are $1,\overline\chi_p$, incompatible with that normalizer. In the potentially ordinary case the same two characters occur after passing to good reduction of ramification index at most six, still giving a split element of projective order greater than two for large $p$. For potentially good reduction at $p>3$, a good model over an extension of ramification index at most six follows by scaling a short equation over the maximal unramified extension.

The exponent eight here concerns the auxiliary degree. It does not bound the exceptional prime. The proof is independent of the behavior of all true poles.

## 1. A graph with a projective marking modulo the characteristic squared

Let $X$ be the geometric supersingular special fibre and $\mathcal O=\operatorname{End}(X)$. We use the usual Deuring correspondence, in particular that $\mathcal O$ is maximal in the quaternion algebra ramified at $p,\infty$ and that $\operatorname{Hom}(X,Y)$ is locally free of rank one over $\mathcal O$ for supersingular $Y$. At $p$, write $\mathcal P$ for the radical of $\mathcal O_p$, so
$$
          \mathcal P^2=p\mathcal O_p,\qquad
          \mathcal O_p/\mathcal P=\mathbf F_{p^2}.
$$
The differential on $X$ gives one of the two embeddings of this residual field: a homomorphism is separable exactly when its degree is prime to $p$ for these supersingular curves, and the nonunits of the local order are the radical.

For $b=1,2$ mark a supersingular $Y$ by a class
$$
    f\in\operatorname{Hom}(X,Y)/p^b\operatorname{Hom}(X,Y),
                  \qquad p\nmid\deg(f),
$$
modulo multiplication by $(\mathbf Z/p^b)^\times$. An isogeny of degree prime to $p$ acts by postcomposition. A marking is an isomorphism locally modulo $p^b$, with inverse given by the dual divided by the degree. The stabilizer in $\operatorname{Aut}(Y)$ is exactly $\{\pm1\}$. Indeed a stabilizer is scalar modulo $p^b$, hence its projective class lies in the pro-$p$ congruence kernel, and its order is prime to $p$. An automorphism scalar in the local quaternion algebra is rational scalar.

The vertex set consists of the isomorphism classes of these marked curves. Its cardinality $V_b$ satisfies
$$
                                V_b\ll p^{3b+1} .                \tag{2}
$$
There are $O(p)$ supersingular invariants, also immediate from the degree of the Legendre Hasse polynomial, and at most $p^{4b}/\varphi(p^b)$ markings per curve. The square class of $\deg(f)$ modulo $p$ gives two equal parts, interchanged by precomposition by a local unit of nonsquare norm. Such units exist since the residue norm from $\mathbf F_{p^2}$ is onto.

We use A. Page and B. Wesolowski,
[The supersingular Endomorphism Ring and One Endomorphism problems are equivalent](https://arxiv.org/pdf/2309.10432),
Theorem 3.10 and Proposition 3.11, pp. 13–15, with their Definition 3.28 and Remark 3.29 for isogenies up to target isomorphism. The modulus in that theorem can be divisible by the characteristic. Here it is $p^b$, and the allowed primes are all primes other than $p$. The marking functor just defined satisfies their congruence property by composition in Hom modulo $p^b$. At $X$ the action of $(\mathcal O/p^b\mathcal O)^\times$ is transitive, with stabilizer the scalar units. The degree group of this stabilizer consists exactly of the squares. Thus the degree subspace of their theorem is the space of functions constant on the two parts above. The adjacency operator $T_r$ on the orthogonal complement has norm at most $2\sqrt r$.

Each vertex has $r+1$ outgoing edges counted by kernels. The dual reverses the edge since scalar multiplication by $r$ preserves projective markings. With all stabilizer sizes equal the adjacency matrix is symmetric in counting measure. This also specifies how loops and multiple edges are counted.

## 2. A uniform occupancy bound for cyclic paths

Write $T^{(n)}$ for the matrix counting walks of length $n$ with no immediate reversal. The initial matrices are $I,T_r,T_r^2-(r+1)I$, and thereafter the recurrence is
$$
                       T^{(j)}=T_rT^{(j-1)}-rT^{(j-2)} .
$$
The walks are precisely the cyclic isogenies of degree $r^n$ with their intermediate quotients. Indeed a backtrack gives a full $r$-torsion subgroup in the composite kernel, and a cyclic subgroup has a unique filtration. Inductively among the $r+1$ extensions of a cyclic chain just one fails to remain cyclic, the dual direction.

On the degree subspace $T^{(n)}$ sends a point mass, after projection to that subspace, to the constant $2d_n/V_b$ on the part of compatible square class, zero on the other part, where
$$
              d_0=1,\qquad d_n=(r+1)r^{n-1}\quad(n\ge1).
$$
On the orthogonal complement its norm is at most $2(n+1)r^{n/2}$: the recurrence gives $r^{n/2}U_n(T_r/(2\sqrt r))-r^{(n-2)/2}U_{n-2}(T_r/(2\sqrt r))$, with $U_{-1}=0$ and $|U_j|\le j+1$ on $[-1,1]$.

Start at the identity marking on $X$. Apply the norm estimate to its point mass. If a compatible vertex is missed, it contributes $(2d_n/V_b)^2$ to the squared error. Consequently the fraction of compatible vertices missed by the cyclic paths is
$$
                              \ll (n+1)^2 V_b/r^n .             \tag{3}
$$
For $b=2$ and $r^n\ge p^8$ this tends uniformly to zero as $p\to\infty$, because $n\le\log_2(r^n)$ and $(1+\log x)^2/x$ is decreasing for large $x$. This use of the squared norm needs coverage of most markings, with no prescribed target.

## 3. Two close markings with different infinitesimal multipliers

Choose $\beta\in\mathcal O$ whose residue modulo $\mathcal P$ is nonzero of trace zero in $\mathbf F_{p^2}$. The element
$$
                            h=1+p\beta\bmod p^2\mathcal O
$$
has reduced norm one modulo $p^2$ and nontrivial projective class. Precomposition by $h$ permutes the marked vertices within each degree part. By (3) there is a vertex $(Y,[f])$ such that both it and $(Y,[fh])$ are reached from the start. Choose target identifications to obtain actual isogenies $f,f':X\to Y$ of degree $N$ representing these endpoints. There is a scalar $c$ modulo $p^2$ with $f'\equiv c f h\bmod p^2$. Taking degrees gives $c^2=1\bmod p^2$, since the degrees agree, $N$ is prime to $p$ and the degree is the integral norm form. Negating the target identification if necessary,
$$
                    f'=f+p a,\qquad
                    a\equiv f\beta\bmod p\operatorname{Hom}(X,Y).
                                                                    \tag{4}
$$
Thus the ratio $da/df$ of special-fibre differential multipliers is nonzero. The kernels are distinct since an automorphism relating two isogenies with the same kernel and with projectively equal markings modulo $p$ would be $\pm1$, whereas $h$ is nonscalar modulo $p^2$.

## 4. A lifting lemma over the ramified base

Take a good model $\mathcal X$ over a complete discrete valuation ring $R$ of absolute ramification index $e\le6$, with a sufficiently large finite residue extension to define the data and the prime-to-$p$ kernels. Write $\varpi$ for a uniformizer,
$$
                   S=R/(\varpi^{e+1}),\qquad I=\varpi S .
$$
Here $p\ne0$ in $S$, $pI=0$, and $I^p=0$. Lift $f$ by its étale kernel to $\widetilde f:\mathcal X\to\mathcal Y$. We claim there is a homomorphism over $S$ from $\mathcal X_S$ to $\mathcal Y_S$ with special fibre $pa$ and differential $p$ times any lift of $da$.

Indeed lift $a$ locally as a morphism of schemes on affine opens by smoothness of the target. The differences on overlaps are sections in the kernel of reduction modulo $I$. Multiplication by $p$ kills that kernel: in a formal parameter its coefficients of degrees below $p$ are divisible by $p$ since in characteristic $p$ multiplication factors through relative Frobenius. The terms of degree at least $p$ vanish on $I$. Thus postcomposition with $[p]$ glues the local maps. The origin and the defect of additivity reduce to zero before applying $[p]$, so the glued map is a homomorphism. Its differential is as claimed, directly from multiplication by $p$ on the invariant differential. This argument only uses nilpotence and also works when the original deformation modulo $p$ is nonconstant.

Add this map to $\widetilde f$ over $S$. By (4) the special fibre is $f'$, so the sum is an étale isogeny with the unique lift of its kernel. Its target is the same $\mathcal Y_S$. In chosen generating differentials the two multipliers are $D$ and $D+pA$, with $D$ a unit and $A\bmod\varpi=da$ in the chosen bases.

The discriminant ratio defining $u_N$ equals the twelfth power of the differential multiplier times the target discriminant divided by the source discriminant. This follows by comparison with the differential whose pullback equals the source differential, or by the canonical kernel formula on the analytic uniformization. Both discriminants cancel in the quotient over $S$. It follows that
$$
                u_N(E,C')/u_N(E,C)=1+12pA/D\quad\text{in }S .
$$
The final term is nonzero since $p>3$ and $da\ne0$. This is (1). Any $p$-th root in the good-model field or an unramified extension would reduce to one and its $p$-th power would be congruent to one modulo $\varpi^{e+1}$, a contradiction. The projective division field is contained in such a field because the prime-to-$p$ torsion is étale on a good model. This proves the theorem.

The argument at a prime power compares two full paths. A separate calculation is needed to force two different last edges above a common initial path.

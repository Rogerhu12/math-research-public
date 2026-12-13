# R3213 — The actual zero curve through the unmodified ordinary source is transcendental and meets each algebraic curve on a zero-density set of integral weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-actual-zero-curve-through-the-unmodified-ordinary-source-is-transcendental-and-meets-each-algebraic-curve-on-a-zero-density-set-of-integral-weights.md)。以下保留全部证明正文。

# The actual zero curve through the unmodified ordinary source is transcendental and meets each algebraic curve on a zero-density set of integral weights

Let $A:y^2=x^3+225$, $t=-x/y$, and $G$ the original primitive source of conductor $90$. Put $B=G/t$. Fix a sufficiently large ordinary $p$, $e=p-1$, and the connected generator $\pi$ of norm $p$. Keep the [mixed Mellin derivative theorem](../notes/2026-12-13-a-transcendental-mixed-mellin-derivative-at-the-unmodified-ordinary-source-and-the-exact-simple-zero-of-its-radial-logarithmic-limit.md), including the choice of the differential period $\Omega_p$. Its function
$$
         F(n,s)=M_{B(X)t([n]X)}(s),\qquad n\in1+p\mathbf Z_p,
$$
uses the unit restriction and trivial tame character. We use only a small disk around $(1,0)$ and write $D=\operatorname{ord}_{s=0}F(1,s)$. This is the actual finite order of the original trivial tame series, since changing the multiplicative Mellin coordinate has nonzero linear term. In particular
$$
                 \infty>D\ge2+\operatorname{corank}_{\mathbf Z_p}
                                      \Sha(A/\mathbf Q)[p^\infty].
$$
See the [ordinary derivative comparison](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md).

There is a unique local analytic germ $N(s)$ with $N(0)=1$ such that, up to a nonvanishing analytic factor, the equation $F(n,s)=0$ is
$$
                   s(n-N(s))=0,\qquad \operatorname{ord}_0(N-1)=D-1.   \tag{1}
$$
This germ is transcendental over $\mathbf C_p(s)$. More precisely, take $b$ sufficiently large depending on $p$ and the germ. For **every** positive integer $k$ divisible by $e p^b$, $N(k)$ is algebraic over $\mathbf Q$. For each nonzero polynomial $P\in\mathbf C_p[S,X]$, the set
$$
                \{j\ge1:P(e p^b j,N(e p^b j))=0\}                     \tag{2}
$$
has upper natural density zero. Thus even interpolation on any subset of positive upper density by a fixed algebraic correspondence is impossible.

The contact $D-1$ in (1) is important here. Contact at most two implies finiteness of the entire usual primary. The algebraic noninterpolation result will be unconditional on which finite contact occurs.

## Exact algebraic polynomials at integral weights

The mixed derivative theorem gives $F(n,0)=0$ and $\partial_n\partial_s F(1,0)\ne0$, so the implicit function theorem applied to $F/s$ proves (1). Shrink to a closed $s$-disk $p^b\mathbf Z_p$ within a disk of convergence where $\partial_n(F/s)(N(s),s)$ is nonzero and $N(s)$ stays in the indicated scale disk. In particular $N$ is nonconstant.

For $k>0$, $e\mid k$, define a polynomial of degree at most $k$ by the additive Taylor coefficient
$$
 W_k(n)=[z^k]\sum_{T\in A[\pi]} c_T B(T+z)t(T+nz),\qquad
                     c_T=\mathbf1_{T=O}-1/p .                          \tag{3}
$$
The notation $T+z$ uses the complex or formal exponential in the invariant parameter. The coefficients are algebraic, since translation, invariant differentiation and the functions at these torsion points are algebraic. Both functions are regular at these points. The moment identity is
$$
                        F(n,k)=k!\,\Omega_p^k W_k(n).                   \tag{4}
$$
For positive integers $n\equiv1\bmod p$, remove the contribution of $p\mathbf Z_p$ by subtracting the average over the connected $p$-torsion in the formal torus. Then $[n]T=T$ and the invariant Taylor derivatives give exactly (4), since $\langle x\rangle^k=x^k$ on units. The polynomial formula in the mixed derivative theorem, or continuity in $n$, gives it on the full disk. Hence $W_k(N(k))=0$ and $W'_k(N(k))\ne0$ for $k=e p^b j$. This proves the algebraicity claim. Every fixed value of $N$ occurs at only finitely many of these weights by analytic uniqueness on a closed disk inside the convergence disk.

## Two different nearest distances in the complex plane

Choose a complex embedding, $\Lambda=\Omega\mathcal O_K$ for $K=\mathbf Q(\sqrt{-3})$, and put
$$
                     z_0=\frac{\Omega}{90\pi},\qquad
                     w_0=\frac{\Omega}{2\pi}=45z_0 ,
$$
where $\pi$ in these two expressions is the CM generator. There are exactly six nearest poles among all $B(T+z)$, at $u z_0$ for $u\in\mu_6$, each for a unique $T$. Likewise for $t(T+w)$ they are $u w_0$. All are simple, and the next distances in both families are at least $\sqrt3$ times the first.

Indeed $B$ has just the full primitive old pole set, because the zeros of $t$ are at the origin and the two nonzero $\sqrt{-3}$-division points, where $G$ vanishes by the old distribution relation as in the mixed derivative theorem. At the old primitive poles the extra factor $1/t$ is finite and nonzero. Subtracting a connected label from an old pole in the uniformizing plane gives exactly
$$
            \frac{\Omega}{90\pi}d,\qquad d\in\mathcal O_K,\ (d,90)=1 ,
$$
with unique label modulo the lattice for each such $d$ by CRT. For $t$ the poles are the nonzero two-torsion points, and the same calculation uses $2$ in place of $90$. The six units are the shortest nonzero lattice vectors and every other vector has norm at least three.

Let $T_B,T_t$ be the labels giving $z_0,w_0$, respectively. They are nonzero. With $\operatorname{res}$ taken in the additive variable put
$$
 \begin{split}
 L(n)&=-6 c_{T_B}\frac{\operatorname{res}_{z_0}B(T_B+z)}{z_0}
                                     t(T_B+n z_0),\\
 R(n)&=-6 c_{T_t}\frac{\operatorname{res}_{w_0}t(T_t+w)}{w_0}
                                     B(T_t+w_0/n).
 \end{split}                                                         \tag{5}
$$
These are nonzero meromorphic functions on $\mathbf C^\times$, with $L$ meromorphic also at zero and $R$ at infinity. In summing the coefficient contributions of the six rotations, there is no cancellation: $B$ and $t$ have opposite weights under the six units and $6\mid k$.

Now let $n=n(k)$ be a nonconstant complex algebraic branch near positive real infinity. It has a convergent Puiseux expansion in $1/k$ with at most a finite principal part, and a limit $n_0$ in the sphere. If $|n_0|<45$, then, for some $0<\theta<1$,
$$
                      z_0^k W_k(n(k))=L(n(k))+O(\theta^k).             \tag{6}
$$
To see this use a fixed circle of radius strictly between $|z_0|$ and the next possible distance from either family for all large $k$, taking only the first six $B$ poles inside. The integrand on that circle is uniformly bounded. If $|n_0|>45$ apply the same argument in $w=nz$ to obtain
$$
                   (w_0/n(k))^k W_k(n(k))=R(n(k))+O(\theta^k).          \tag{7}
$$
The main terms in both cases have at worst finite-order zeros or poles in a local Puiseux parameter. They cannot vanish identically since the branch is nonconstant. Thus only finitely many of the large integral weights can be roots in these cases.

## When both pole families contribute

Suppose $|n_0|=45$. Choose a fixed circle of radius strictly between $|z_0|$ and $\sqrt3|z_0|$. For $k$ large this encloses both sets of six nearest poles, and no others. Their locations are distinct for all sufficiently large $k$ on our branch, because coincidences would imply $n(k)\in45\mu_6$. The bounds on the circle remain uniform even if a pair of poles tends to a collision inside it. The residue formula yields
$$
            z_0^k W_k(n(k))=L(n(k))+(n(k)/45)^k R(n(k))+O(\theta^k).
                                                                         \tag{8}
$$
Define $Q(n)=-L(n)/R(n)$, a single-valued meromorphic function on $\mathbf C^\times$. At every sufficiently large integral solution on this branch we have
$$
                (n(k)/45)^k=Q(n(k))(1+O(\theta_1^k)),\qquad
                            \theta<\theta_1<1 .                         \tag{9}
$$
Only powers of $k$ were lost because $L(n(k))$ is a nonzero meromorphic Puiseux germ.

In fact for each fixed positive integer $h$, only finitely many pairs $k,k+h$ can both be solutions on the same nonconstant branch. Suppose otherwise. Put $\rho_0=n_0/45$ and $u(k)=\log(n(k)/n_0)$ with the branch tending to zero. Dividing (9) at the two indices gives
$$
  \rho_0^h\exp\big((k+h)u(k+h)-ku(k)\big)
                   \frac{Q(n(k))}{Q(n(k+h))}=1+O(\theta_1^k)
$$
on this unbounded set. The left side is a convergent Puiseux germ with finite limit $\rho_0^h$. Indeed the difference in the exponential tends to zero termwise in the convergent Puiseux expansion, and the quotient has limit one. A nonzero Puiseux germ cannot be exponentially small along an unbounded positive sequence. The left side is identically one and $\rho_0^h=1$.

Set $J(k)=\exp(k u(k))/Q(n(k))$. We have $J(k+h)=J(k)$ for all sufficiently large real $k$. Its logarithmic derivative
$$
                 u(k)+k u'(k)-\frac{d}{dk}\log Q(n(k))
$$
is periodic there and tends to zero, so vanishes identically. It follows that for a nonzero constant $c$
$$
                      Q(n(k))=c\exp(k\log(n(k)/n_0)).
$$
A nonconstant algebraic branch admits a local nonconstant algebraic inverse $k=f(n)$ at generic points. Continue the resulting equality for $Q(n)$ around zero in $\mathbf C^\times$, avoiding the discrete zeros and poles and the finitely many branch and pole values of the algebraic inverse. A loop of winding number one based at a regular point can be taken by joining to a small circle avoiding those sets. After some positive number $a$ of turns the algebraic branch returns to its original germ. The logarithm increases by $2\pi i a$ (here $\pi$ is the real circular constant). Single-valuedness would imply $\exp(2\pi i a f(n))=1$ as a germ. This forces $f$ constant, a contradiction.

## Descent and density

All points in (2) have algebraic coordinates in the chosen $p$-adic embedding. A polynomial of prescribed finite support over $\mathbf C_p$ vanishing on a given subset implies a nonzero polynomial with algebraic coefficients vanishing on that subset: take the kernel of the evaluation matrix, whose rank is detected by finite minors. Transport it and all these coordinates to the complex numbers in a common embedding. Outside finitely many weights the possible roots belong to finitely many Puiseux branches of this fixed polynomial near infinity. Constant branches contribute only finitely many indices by analytic uniqueness on the original $p$-adic disk. For each nonconstant branch, (6)–(9) show that for every fixed gap only finitely many pairs of solutions have that gap. Thus for any bound $M$ all sufficiently late indices in that branch are more than $M$ apart. Each branch contributes upper density zero, and the same holds for the finite union. This proves (2) and the transcendence assertion. The unresolved issue is to force contact at most two at infinitely many distinct primes.

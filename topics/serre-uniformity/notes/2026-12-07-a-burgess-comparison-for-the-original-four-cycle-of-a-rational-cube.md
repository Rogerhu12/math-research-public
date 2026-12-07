# A Burgess comparison for the original four-cycle of a rational cube

Let $E/\mathbf Q$ be non-CM with $J=j(E)=t^3$, $t\in\mathbf Q$. Let $K$ be an actual nonsplit-Cartan sign field for an exceptional prime greater than $37$. Let $L$ be the actual nonsplit-Cartan sign field at $3$, and $M=\mathbf Q(\sqrt{-3})$. Thus, writing $B=t^2+12t+144$, the projective image on the original four three-division lines is $D_8$, $L=\mathbf Q(\sqrt{-3B})\ne M$, and all three fields are imaginary. Suppose $K\ne L,M$. Put
$$
 H=\prod_{\substack{q\ge5\\q\mid D_KD_L}}q,\qquad
 \Pi_K=\prod_{\ell>37:\,K_\ell=K}\ell^{b_\ell},
$$
where $D_F=|\operatorname{disc}F|$ and $b_\ell$ is the true highest integral nonsplit-normalizer depth for this same $E$. For every $\epsilon>0$ there is a prime $q\nmid 6D_KD_L$ and an actual potentially-good Frobenius trace $a$ over residue field $\mathbf F_q$ with
$$
   (\chi_K(q),\chi_L(q),\chi_M(q))=(-1,+1,-1),\quad
   q\ll_\epsilon (2H)^{1/2+\epsilon},\quad 3\nmid a,\quad
   \Pi_K\mid a,\quad \Pi_K^2\le4q.                                 \tag{1}
$$
In particular, if at least one of the primes for this $K$ is $1\bmod4$, then
$$
                         D_K\gg_\epsilon \Pi_K^{\,4-\epsilon}.       \tag{2}
$$
There is no condition on the denominator, the class number, the sign of $J-1728$, or the valuation of $J$ at three. The implicit constant is ineffective because a real quadratic $L(1)$ enters the proof. Without a prime $1\bmod4$ the bound in (1) still uses the indicated union $H$.

## The eight quadratic characters

Write $e=\chi_K,\ z=\chi_L,\ h=\chi_M$. They are linearly independent over $\mathbf F_2$. Each is nontrivial, distinct imaginary quadratic fields give distinct characters, and the product of any two is even at infinity whereas the third is odd. On an element not ramified in the three quadratic fields use
$$
 (1-e)(1+z)(1-h).
$$
It is $8$ for the signs in (1) and zero otherwise. Expanding it as a virtual trace gives two degree-four representations
$$
       V_+=1\oplus z\oplus eh\oplus ezh,\qquad
       V_-=e\oplus ez\oplus h\oplus zh .
$$
Only $V_+$ contains the trivial character, with multiplicity one. At $q\ge5$ the character $h$ is unramified. If at least one of $e,z$ ramifies, restricting either group of four characters to inertia gives each of the two signs twice: modulo an unramified factor the list is $1,z,e,ez$. A ramified quadratic character at such $q$ has conductor exponent one. At $2,3$ every possible quadratic conductor divides a fixed power of $6$. Hence on **each** side the product of the four primitive character conductors $Q_i$ is $\ll (2H)^2$, and every individual $Q_i\ll 2H$.

Delete the Euler factors at primes dividing $P=6H$ from both products. At any remaining prime, the traces at all even powers agree, since both dimensions are four. At every odd power the trace difference is the original trace difference. Therefore, if no desired prime occurs through $X$, all local factors through $X$ on the two sides coincide. Their two multiplicative Dirichlet coefficients are then identical for every integer $n\le X$. This statement compares products; division by a possibly vanishing auxiliary analytic function plays no role.

## Short boxes in the two Dirichlet convolutions

Fix $0<\epsilon<1$, put $H_1=2H$ and $X=H_1^{1/2+\epsilon}$. Larger exponents follow by weakening. Take $0<\delta<\epsilon/12$. For each of the seven nonprincipal primitive characters that occur, use its own cutoff $Y_i=H_1^\delta Q_i^{1/4}$. Write $f_i(n)=\chi_i(n)\mathbf1_{(n,P)=1}$. For some $c_\delta>0$, uniformly for $y\ge Y_i$,
$$
 \left|\sum_{n\le y}f_i(n)\right|\ll_\delta y H_1^{-c_\delta},
 \qquad
 \left|\sum_{n>Y_i}\frac{f_i(n)}n\right|\ll_\delta H_1^{-c_\delta}. \tag{3}
$$
For clarity the absolute convergence in the second bound is that of the integral of partial sums after summation by parts; the character series itself converges conditionally. Choose a fixed integer $r>2/\delta$. The Burgess bound with a freely small $\xi>0$, before imposing $y\ge Y_i$, gives
$$
 \left|\sum_{n\le y}f_i(n)\right|
  \ll_{\xi,r}\tau(P) Q_i^{(r+1)/(4r^2)+\xi} y^{1-1/r}.             \tag{4}
$$
Indeed inclusion-exclusion over $d\mid P$ costs at most $\sum_{d\mid P}d^{-(1-1/r)}\le\tau(P)$, applying (4)'s primitive-character bound at the actual lengths $y/d$. It has no lower threshold on those lengths. The odd part of a quadratic fundamental conductor is squarefree. In the possible $8$-part case, separate the boundedly many classes modulo $8$; on each, the primitive odd character is a unit factor times a translate of the same character. If the odd part is one, use the bounded partial sums of the fixed character instead. For lengths exceeding the primitive modulus one can drop whole periods, so the estimate continues to hold. In (4) the relative saving at $Y_i$ is $H_1^{-\delta/r}Q_i^{1/(4r^2)+\xi}\tau(P)$. Using $Q_i\ll H_1$ and $\tau(P)=H_1^{o(1)}$ gives (3), including its tail by integration of the full power $y^{1-1/r}$. [Burgess, *On character sums and L-series II*](https://doi.org/10.1112/plms/s3-13.1.524). [Hasanalizade, Lin, Luna Martínez, Martin and Treviño, *Explicit Burgess inequalities for cubefree moduli*, introduction and Theorem 1.1](https://personal.math.ubc.ca/~gerg/papers/downloads/EBICM.pdf).

Sum the negative Euler product coefficients through $X$ by writing $n=n_1n_2n_3n_4$. The contribution with $n_i\le Y_i$ for all four is $O(\prod_iY_i)=O(H_1^{1/2+4\delta})$, using the conductor product bound. In the rest, partition according to the first $i$ with $n_i>Y_i$. Once the other three coordinates are fixed with product $m$, sum over $Y_i<n_i\le X/m$. If nonempty, (3) bounds the entire sum by $O_\delta((X/m)H_1^{-c_\delta})$. The three harmonic sums cost $O(\log^3(2X))$. This yields
$$
      \sum_{n\le X}a_-(n)=O_\epsilon(XH_1^{-c_1})
$$
for some $c_1>0$.

On the positive side truncate the three nontrivial variables at their respective $Y_i$ by the identical first-large-coordinate argument, this time permitting one of the other three variables to carry the deleted trivial character. For each remaining triple with product $m$ sum the principal variable exactly up to a bounded arithmetic error:
$$
 \sum_{n\le X/m}\mathbf1_{(n,P)=1}
       =\frac{\varphi(P)}P\,\frac Xm+O(\tau(P)).
$$
For sufficiently large $H_1$ the product of the three cutoffs is $O(H_1^{1/2+3\delta})<X$, so there is no lost boundary in the product of the three harmonic sums. The total counting error is $O(\tau(P)H_1^{1/2+3\delta})$. Restore each nontrivial full $L^{(P)}(1,\chi_i)$ using (3); the other truncated factors are $O(\log X)$ and the restored factors obey the same bound. Consequently
$$
 \sum_{n\le X}a_+(n)
 =X\,\frac{\varphi(P)}P
      L^{(P)}(1,z)L^{(P)}(1,eh)L^{(P)}(1,ezh)
      +O_\epsilon(XH_1^{-c_2})
$$
for some $c_2>0$. Each displayed primitive $L(1)$ is positive and satisfies Siegel's lower bound $\gg_\lambda Q_i^{-\lambda}$ for arbitrary $\lambda>0$. Removing the Euler factors loses at most the positive multiplicative factor $\prod_{q\mid P}(1-1/q)=H_1^{-o(1)}$ per factor. Hence the leading coefficient exceeds both power-saving errors for large enough $H_1$. Increasing the implicit constant handles bounded $H_1$, since finitely many triples of fields then occur and their desired quadratic character class contains primes by Dirichlet's theorem. The equality of the two coefficient sums forced in the absence of a desired prime is impossible. This proves the prime-size estimate in (1).

## The original trace and all its same-field depths

At the prime obtained, $h(q)=-1$ gives $q\equiv2\bmod3$. In $\mathrm{PGL}_2(\mathbf F_3)$ the determinant square class agrees with the permutation sign on the four lines. Any chosen Frobenius lift maps inside the nonsplit Cartan by $z(q)=+1$. This Cartan is cyclic of order four projectively; its odd permutations are precisely its generators. Thus the lift is a genuine four-cycle. A trace-zero invertible $2\times2$ matrix in characteristic three has scalar square by Cayley–Hamilton and cannot give this projective order. Potential multiplicative reduction at $q$ is impossible: its Tate semisimplification up to a quadratic twist has two distinct mod-three eigenvalues $1,q$, so its projective Frobenius has order two. These conclusions hold on each chosen lift even when the entire three-division field ramifies at $q$, since only the quadratic characters were used to select $q$.

At the resulting potentially good prime choose a finite totally ramified good-reduction extension preserving the chosen Frobenius lift. Explicitly, modulo the kernel of inertia on a Tate module of residue characteristic different from $q$, the lift generates a closed section of the residue Galois group. Its preimage cuts out a finite totally ramified extension, unramified on that Tate module, where good reduction follows by Néron–Ogg–Shafarevich. The special fiber over $\mathbf F_q$ has a single integral trace $a\not\equiv0\bmod3$. This $q$ cannot be any exceptional prime $\ell>37$ of $E$, since the original potentially supersingular elliptic curve there has trace zero on its good special fiber over the prime field. In particular the exceptional primes were never added to $P$. At each highest normalizer level $\ell^{b_\ell}$ with original sign $K$, the signed Frobenius, having $e(q)=-1$, lies in the semilinear outside coset and has trace zero modulo $\ell^{b_\ell}$. This follows over the integral unramified quadratic Cartan from the matrix of multiplication composed with conjugation. Thus $\Pi_K\mid a$. Hasse now gives (1). [Original four-cycle, same-residue-field good model and the two different Cartan signs](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [Same-field integral depths](../results/R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

Finally, for any exceptional $p\equiv1\bmod4$ with this sign $K$, put $t=a_0/b$ in lowest terms. R1927 identifies $K=\mathbf Q(\sqrt{-|a_0-12b|(a_0^2+12a_0b+144b^2)})$. Every $q\ge5$ ramified in $L$ has odd valuation in $a_0^2+12a_0b+144b^2$ and does not divide $a_0-12b$: the common factors divide $432$, since $b$ is coprime to both. This $q$ ramifies in $K$. Hence $H\le D_K$, proving (2) by shrinking the exponent in (1). All exceptional primes $1\bmod4$ of the same curve have this same field by the numerator formula, although (2) also includes any other same-field depths. The case $K=L$ cannot be inserted in the sign test, which requests opposite values on these characters. The unrestricted growth of $H$ and the isolated exceptional prime remain open. [R1927](../results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md). [Prior four-cycle bound $p^2<44d_K$](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [Two- and four-division comparison using the different field $k(E[2])$](../results/R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md).

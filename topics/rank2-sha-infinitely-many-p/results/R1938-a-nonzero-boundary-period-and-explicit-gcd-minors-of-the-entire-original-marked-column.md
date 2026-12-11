# R1938 — A nonzero boundary period and explicit gcd minors of the entire original marked column

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-nonzero-boundary-period-and-explicit-gcd-minors-of-the-entire-original-marked-column.md)。以下保留全部证明正文。

# A nonzero boundary period and explicit gcd minors of the entire original marked column

Let $K=\mathbf Q(\omega)$, $\mathcal O=\mathbf Z[\omega]$, $E:y^2=x^3+225$, and $\Lambda=\Omega\mathcal O$ in the original additive uniformization. Write $Z$ for its reduced zeta function and $G$ for the six-rotation projection of the original $648$ conductor-$90$ translates. We choose a single auxiliary reference on $E[11]$ and evaluate the original correlation on the diagonal, and then on all fixed quotients of CM integers. Its leading coefficient is a nonzero Hecke value on the line $\Re(s)=1$. It gives fixed nonzero minors for every large split auxiliary prime and a quantitative rank bound on reduction at the ordinary study primes. We keep the distinction between the full auxiliary group algebra and its primary quotient.

## The fixed characters and the boundary value

Label the primitive old points by $D_d=\Omega d/90$ for $d\in(\mathcal O/90)^\times$, up to the single allowed change of base generator. We write
$$
 G(P)=\sum_d c_d Z(P+D_d),\qquad c_d=c_0\,\eta(d).
$$
Here $\eta$ is the primitive conductor-$90$ coefficient character, with $\eta(u)=u$ for $u\in\mu_6$. Indeed its kernel gives the $648$ original marks. The coefficient of a rotation $uD$ in the full sixfold average is $u$ times the coefficient of $D$ because $Z(uz)=u^{-1}Z(z)$. This verifies the convention without replacing the primitive old character by a quadratic character. The nonzero $c_0$ absorbs the one fixed normalization. In particular $\sum c_d=0$ and $G(O)=0$ by the central zero.

The rational prime $11$ is inert. For $a\in(\mathcal O/11)^\times$ put $A_a=\Omega a/11$. There is a character $\theta:(\mathcal O/11)^\times\to\mathbf C^\times$, with $\theta(u)=u$ on the six units, such that $B_0=\sum_a\theta(a)Z(A_a)\ne0$. To see this, the vector of all $Z(A_a)$ cannot be zero since $Z(2A)-2Z(A)=3x(A)^2/(2y(A))$ is nonzero at a point of order $11$. Its Fourier expansion on the finite multiplicative group has an active character, and the transformation under $\mu_6$ forces precisely the indicated restriction for the weights in this sum. Every such character is primitive modulo $11$. Fix one with $B_0\ne0$ and set
$$
 B(P)=\sum_a b_a Z(P+A_a),\qquad b_a=B_0^{-1}\theta(a).
$$
This is an algebraic elliptic function over a fixed number field, with $\sum b_a=0$, $B(O)=1$. Algebraicity of its coefficients follows by the zeta addition formula and algebraicity of the reduced zeta values at torsion. For example, at a nonzero point $T$ of order $m$, the expansion of $\sigma(mz)/\sigma(z)^{m^2}$ at $T$ gives $Z(T)=-\psi_m''(T)/(2m^2\psi_m'(T))$ in the additive differential, so the torsion values here are algebraic. At a residue characteristic prime to $6m$ of good reduction they are integral, since the zero of the normalized division function remains simple. All fixed normalizations are absorbed in a single exceptional finite set.

For nonzero torsion $T$ put $\mathcal E(T)=(\wp(T)-Z(T)^2)/2$. Sczech proves the following two formulas, with the alternating additive character of the self-dual period lattice. For $x+y+z=0$ with all three points nonzero,
$$
 Z(x)Z(y)+Z(y)Z(z)+Z(z)Z(x)=\mathcal E(x)+\mathcal E(y)+\mathcal E(z).
$$
The Fourier expansion of $\mathcal E(T)$ is the continuation to $s=0$ of $\sum_{w\in\Lambda\setminus0} e(w,T)w^{-2}|w|^{-2s}$. The adjoint of $[m]$ in this pairing is $[\bar m]$.
[Sczech, *Dedekindsummen mit elliptischen Funktionen*, §2, equations (5), (8) and (9)](https://archive.mpim-bonn.mpg.de/id/eprint/2241/1/preprint_1984_1.pdf)

Define the fixed algebraic number
$$
                  L_*=\sum_{a,d}b_a c_d\,\mathcal E(D_d-A_a).       \tag{1}
$$
It is nonzero. Indeed the inner sums against $e(\Omega m,D_d)$ and $e(-\Omega m,A_a)$ are primitive Gauss sums, respectively at $90$ and at $11$. Each is zero for a nonunit relative to its own modulus, and otherwise is its nonzero value at $m=1$ times $\eta(\bar m)^{-1}$ and $\theta(\bar m)^{-1}$, respectively. For clarity, $e(\Omega m,\Omega d/N)=e(\Omega,\Omega\bar m d/N)$, and the standard perfect pairing on $\mathcal O/N$ and primitivity of the multiplicative character give the asserted support even at prime powers. Thus (1) equals a nonzero fixed scalar times $6\Omega^{-2}L(1,\Upsilon)$, where the ideal character prime to $990$ is
$$
        \Upsilon((m))=(\eta\theta)(\bar m)^{-1}\bar m/m.
$$
This is well-defined on ideals since the two finite characters both have unit restriction $u\mapsto u$, and $\mathcal O$ has class number one. The equality follows first with a positive convergence parameter, then by continuation to the endpoint; all Gauss factors are finite. The character is unitary of nonzero infinity type and so is its square. Hecke continuation is regular at $1$ for both. Nonvanishing of the first at $1$ also follows directly from the Euler products: on the real half-line $s>1$, $\zeta_K^{(990)}(s)^3 |L(s,\Upsilon)|^4 |L(s,\Upsilon^2)|\ge1$ by $3+4\cos t+\cos 2t\ge0$ termwise in the logarithm. A zero at $1$ contradicts the simple pole of $\zeta_K$ and regularity of the square's function. This proves $L_*\ne0$ without any nonvanishing hypothesis for $E$ at its central point.

## The exact diagonal and the full fixed cohomology class

Take an oriented split prime $(\pi)$ of norm $\ell$ coprime to $990$. In the notation of [the integral convolution and translated cocycle](../notes/2026-12-11-an-integral-convolution-unit-and-the-translated-bianchi-cocycle-for-the-entire-marked-central-column.md), set $C_\pi(v)=\frac16\sum_{P\in E[\pi]} B(P)G([v]P)$. At $v=1$ apply the displayed addition identity to $P+A,-P-D,D-A$ and sum over the two full weighted markings. The terms $\mathcal E(P+A)$ and $\mathcal E(P+D)$ vanish by the zero masses. Applying the kernel distribution for $Z$ next gives the exact formula
$$
 6 C_\pi(1)=\pi\sum_{a,d}b_ac_d Z(D_d-A_a)
                      \{Z(\pi A_a)-Z(\pi D_d)\}-\ell L_* .          \tag{2}
$$
The bracketed term depends only on $\pi\bmod990$. When $\pi\equiv1\bmod990$ the same addition identity at $P=O$, together with $B(O)G(O)=0$, identifies the entire sum multiplying $\pi$ with $L_*$. In particular $6C_\pi(1)=(\pi-\ell)L_*$, a nonzero value for every such prime. In every other ray class (2) is still nonzero at all sufficiently large $\ell$, since $|\pi|=\sqrt\ell$ and its coefficient belongs to a fixed finite set.

This number is an actual parabolic period of the fixed translated cocycle. Pair Sczech's $\Phi$ with the weights $b_ac_d$ on the fixed states $(A_a,D_d-A_a)$, and restrict to $\Gamma(990)$ fixing all states. The resulting map is an additive homomorphism. Its value on $\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)$, $t\in990\mathcal O$, is $\bar t L_*$. Indeed conjugate the translation by $-t$ with $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$; the two outside cocycle values cancel since the translation fixes the states. The first transformed coordinate is $D_d-A_a\ne0$, so the zero-supported term of the upper translation vanishes, and Sczech's formula (17) gives $\bar t\mathcal E(D_d-A_a)$ term by term. In particular the decorated fixed cohomology class is nonzero both in characteristic zero and modulo all but finitely many residue characteristics after integral normalization.

## Values at quotients of arbitrary fixed multipliers

Let $a,b\in\mathcal O$ be nonzero and prime to $990$, with $\pi\nmid ab$. Choose a gcd $t$ of $a,b$, and write $a'=a/t$, $b'=b/t$. Since $[t]$ permutes the auxiliary kernel, and the value only depends on $a/b\bmod\pi$, in (1) of the preceding note one can use the pair $B([b']P),G([a']P)$. The first has the zeta expansion on $[b']^{-1}A$, with weight $b_A/b'$ at each inverse image, and the second on $[a']^{-1} D$, with weight $c_D/a'$. The two new sets are disjoint: if both equations held at one point then $a'A=b'D$, with the two sides of orders $11$ and $90$. None of these marks is met by $P\in E[\pi]$.

Now repeat (2). Denote by $D_{a,b}(c)$ the finite sum multiplying $\pi$, formed with these new weights and marks and the endomorphism $[c]$ inside the braces in (2). This quantity depends only on $c\bmod 990a'b'$. The coefficient of $-\ell$ is exactly $L_*M_{a,b}$, where
$$
 M_{a,b}=\frac{\theta(a')^{-1}\eta(b')^{-1}}
                    {\bar a'\bar b'}.
$$
To verify this value, the two sums of $e(w,-T)$ and $e(w,T')$ on the inverse images vanish unless $w\in\bar b'\Lambda\cap\bar a'\Lambda=\bar a'\bar b'\Lambda$. Substitution $w=\bar a'\bar b' w_0$ gives kernel cardinalities divided by $a'b'$, namely $\bar a'\bar b'$. The denominator $w^2$ then leaves $(\bar a'\bar b')^{-1}$. The two original marking characters contribute $\theta(a')^{-1}$ and $\eta(b')^{-1}$. The convergence variable gives a factor tending to one. Replacement of the chosen gcd by a unit multiple does not affect this formula. We have proved on every good auxiliary prime
$$
       6 C_\pi(a/b)=\pi D_{a,b}(\pi)-\ell L_* M_{a,b}.              \tag{3}
$$
If $\pi$ fixes the two inverse-image markings pointwise, the coefficient $D_{a,b}$ equals $L_*M_{a,b}$ by the previous argument at $O$.

## Gcd minors and simultaneous ordinary reduction

Fix a nonunit $\lambda\in\mathcal O$, $\lambda\equiv1\bmod990$. Use $a_i=\lambda^i$, $b_j=\lambda^j$ for $0\le i,j<k$. Then $M_{ij}=\bar\lambda^{-|i-j|}$ and
$$
              \det M=(1-\bar\lambda^{-2})^{k-1}.
$$
This follows by subtracting $\bar\lambda^{-1}$ times the preceding row, in descending order. For every fixed $k$ the entries $D_{ij}$ in (3) range over a finite set, and
$$
    \det\big(6C_\pi(\lambda^{i-j})\big)
       =(-\ell L_*)^k(1-\bar\lambda^{-2})^{k-1}
                                 +O_{k,\lambda}(\ell^{k-1/2}).
$$
Thus each indicated full marked minor is nonzero for all sufficiently large split $\ell$. The requirement that the residues $\lambda^i$ be distinct up to the six units likewise fails at only finitely many such primes.

There is one exceptional finite set of study primes independent of $k$: include $2,3,5,11$, divisors of $N(\lambda(\lambda^2-1))$, and the primes where $L_*$ or the fixed normalizations fail to be units. For split $q$ outside this set fix a place over $q$ and compatible embeddings of the algebraic torsion values. All the $D_{ij}$ are integral there for every $k$. In fact every torsion order used for the inverse-image arguments and their nonzero differences is supported on $990N(\lambda)$; all stay nonzero in good reduction. Their zeta values are integral as verified above. The denominators $a'b'$ in the two sets of weights are also units.

Among oriented split primes with $\ell\equiv1\bmod q$, in any fixed old generator class modulo $990\lambda^{k-1}$ the differential residue $A$ of $\pi$ is uniform in $\mathbf F_q^\times$, with the conjugate coordinate $A^{-1}$. To specify generators unambiguously one may require the usual primary old marking (or fix any one old ray representative that removes the six-unit ambiguity). This assertion follows by the prime ideal theorem in ray classes and the Chinese remainder theorem, for each fixed $k,q$. At the chosen residue-field embedding the matrix is exactly $A\bar D-L_*\bar M$ in that class. As a polynomial in a variable $A$ its determinant has degree at most $k$ and a nonzero constant term. At each root its multiplicity is at least the nullity of the specialized matrix, by elementary row and column reduction at that point. Consequently
$$
     \sum_{A\in\mathbf F_q^\times}
          \operatorname{nullity}(A\bar D-\bar L_*\bar M)\le k.       \tag{4}
$$
Thus the mean rank of this actual full minor is at least $k(1-1/(q-1))$; for $k<q-1$ it is invertible on a proportion at least $1-k/(q-1)$. In particular one may take $k$ proportional to the study prime, interpreting the auxiliary-prime density separately for each $q$. Equidistribution is unaffected by imposing finitely many independent study places with separate norm-one conditions. When using the reference to read primitive $q$-power character values one additionally retains the classes where its augmentation is a $q$-unit. On the simplifying ray $\pi\equiv1\bmod990$ this deletes at most the single residue $A=1$. For other classes its augmentation is $(\pi\theta(\pi)^{-1}-1)/6$ and the same unit test is explicit.

All these minors belong to the convolution with the original conductor-$90$ function. Pushing its full group algebra to the $q$-primary quotient sums coefficients across the prime-to-$q$ fibres. The estimates (2)–(4) control the full group before these sums, and do not yet imply that the particular quadratic augmentation coefficient survives this last projection.

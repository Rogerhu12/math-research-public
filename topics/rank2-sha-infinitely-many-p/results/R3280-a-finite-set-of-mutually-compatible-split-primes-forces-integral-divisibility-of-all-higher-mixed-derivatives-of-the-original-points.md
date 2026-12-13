# R3280 — A finite set of mutually compatible split primes forces integral divisibility of all higher mixed derivatives of the original points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-finite-set-of-mutually-compatible-split-primes-forces-integral-divisibility-of-all-higher-mixed-derivatives-of-the-original-points.md)。以下保留全部证明正文。

# A finite set of mutually compatible split primes forces integral divisibility of all higher mixed derivatives of the original points

Fix $A=E_{225}$, a sufficiently large strong ordinary $p$, and the actual balanced inverse-weight point $Y_b$ of study depth $b$, over the old-marked projective field $H$. Put $N=p^b$. Take the fixed old data conjugation-stable and retain sufficiently fine marks; the old extensions have fixed degree prime to the large study primes. There is a finite set $B$ of split rational primes with
$$
                  |B|\le \dim_{\mathbf F_p}\operatorname{Sel}_N(A/H)[p]
$$
having the following property. At each prime both prescribed rational-point Kummer rows can be required to form an invertible matrix modulo $N$. Each prime splits in $H$, has $v_p(\ell-1)=2b$, and its two CM eigenvalues satisfy
$$
         v_p(\alpha_\ell-1)=v_p(\alpha'_\ell-1)=b .
$$
Their degree-$N^2$ anticyclotomic auxiliary subfields split at one another's primes. There are infinitely many compatible ways to extend this finite set by any fixed number of further primes of the same type.

For any such finite $S\supseteq B$, take one actual point of mixed conductor $\prod_{i\in S}\ell_i$ with the original study weights. Trace in all the auxiliary angular factors of order prime to $p$ and call the resulting integral point $Z_S\in A(H_S)$, where $H_S/H$ is the direct product of the degree-$N^2$ auxiliary cyclic extensions. For a generator $\sigma_i$ of the $i$-th factor put $D_i=\sum_{j=0}^{N^2-1}j\sigma_i^j$. Then
$$
                      \boxed{\ \prod_{i\in S}D_i Z_S\in N A(H_S).\ }          \tag{1}
$$
This is divisibility of an actual elliptic point in its own finite point field at every such squarefree conductor. The primes can be chosen using the Selmer group of the single fixed field $H$. No finiteness assumption on the original usual primary is needed.

## Full transverse localization

First record a strengthening of the [single-prime calculation](../notes/2026-12-13-twice-the-study-precision-is-exactly-enough-for-a-single-split-kolyvagin-derivative-to-return-the-full-original-point-in-both-inertia-groups.md). Its local class of precision $M=p^{b+j}$ is already zero over the totally ramified auxiliary local field. Indeed all the descending points reduce there to the same point as the old horizontal étale quotient; their derivative reduces to $m(m-1)\overline Y_b/2$, with $m=\ell-1$ divisible by $M$. This point is $M$-divisible over the residue field, and multiplication by $M$ is invertible in the formal group at $\ell$. The local class therefore belongs to the inflation of $H^1(G,A[N])=\operatorname{Hom}(G,A[N])$ for the cyclic auxiliary group, since a totally ramified extension does not change the unramified $M$-torsion and $A(\mathbf F_\ell)[p^\infty]=A[N]$. Its inertia value gives the whole local class. At $M=N$ it is strictly zero.

For the several-prime version let $d_i=N^2$ and $e_i=(\ell_i-1)/d_i$. Only the $p$-primary directions have to split mutually. The $p$-primary auxiliary field is totally ramified at both $K$-places over its own prime and unramified at the other auxiliary primes. The fields are linearly disjoint over $H$, by their disjoint ramification and full inertia. The prime-to-$p$ traces defining $Z_S$ are ordinary sums of genuine points with old and study markings. The fixed unit stabilizers can be eliminated by the retained old mark. Equivalently one can take the full local-unit sum with multiplicities, which gives the same identities. Both horizontal arrows at $\ell_i$ fix the old and study marks and act trivially on every other auxiliary $p$-part. Their actions on the other prime-to-$p$ labels disappear under the indicated sums. Thus the exact integral norm relations are
$$
             \operatorname{Tr}_i Z_S=t_i Z_{S-i},
                \qquad t_i=a_{\ell_i}(A)-2,\qquad Z_\varnothing=Y_b.          \tag{2}
$$
Here $S-i$ means deleting $i$. The total-zero choice of the study weights removes the constant term of the original parametrization.

Let $P_S=(\prod_{i\in S}D_i)Z_S$, $P_\varnothing=Y_b$, and $D_{S-i}=\prod_{j\ne i}D_j$. For any $M=p^{b+j}$, $0\le j\le b$, define
$$
                   B_i=(d_i/M)D_{S-i}Z_S-(t_i/M)P_{S-i}.
$$
The integers $d_i,t_i$ are divisible by $N^2$. One has $(\sigma_i-1)P_S=MB_i$ and $\operatorname{Tr}_i B_i=0$. The commutation condition $(\sigma_j-1)B_i=(\sigma_i-1)B_j$ holds exactly, even in the presence of point torsion: expansion using (2) gives four terms with coefficients $d_id_j/M,-d_it_j/M,-t_id_j/M,t_it_j/M$ on the common remaining derivatives of $Z_S,Z_{S-j},Z_{S-i},Z_{S-i-j}$, respectively. The $B_i$ therefore define a $1$-cocycle $\mathcal B$ on the full product. Choose $MW=P_S$ and set $k_{S,M}(g)=gW-W-\mathcal B(g|_{H_S})$. This defines a class in $H^1(H,A[M])$ restricting over $H_S$ to the Kummer class of $P_S$. Away from $S$ the auxiliary extension is unramified and the class is usual by the local norm argument in the single-prime calculation.

At a place $w$ of $H$ over $\ell_i$, the other $p$-primary factors split. On reducing, each of the $e_i$ prime-to-$p$ conjugates in the $i$-th sum specializes to the relevant horizontal étale quotient; the other prime-to-$p$ traces have already identified its remaining horizontal transport with the identity. Consequently $\overline{D_{S-i}Z_S}=e_i\overline{P_{S-i}}$, and the local reduction of $P_S$ is $d_i(d_i-1)e_i\overline{P_{S-i}}/2$. It is $M$-divisible over the residue field. The local restriction to $H_S$ is zero, so the localized class is entirely transverse. Its value on the inertia element inducing $\sigma_i$ is
$$
      -\overline B_i
            =-\frac{\#A(\mathbf F_{\ell_i})}{M}\ \overline{P_{S-i}}.          \tag{3}
$$
The other factor ordering changes the inertia sign. Since $\#A(\mathbf F_{\ell_i})$ has valuation $2b$ and the residual $p$-subgroup has exponent $N$, (3) vanishes at $M=N$. Thus $k_{S,N}$ is in the same fixed $\operatorname{Sel}_N(A/H)$ and is strictly zero at every place over every member of $S$. This conclusion applies to arbitrary compatible $S$, whether or not $B\subseteq S$.

## Selecting compatible detecting primes

The following argument chooses actual primes detecting the socle of the Selmer group while retaining the mutual-splitting conditions. For a previously selected prime let $\beta_i$ be an old-normalized generator of its marked $K$-prime and $a_i=\beta_i/\bar\beta_i$. At a new rational prime split in $K$, the old $\ell_i$ has trivial projective Frobenius in the new degree-$N^2$ auxiliary extension whenever $a_i\bmod\ell$ is an $N^2$-th power. Require splitting in
$$
                 W=K(\mu_{N^2},a_i^{1/N^2}: i\text{ previously selected}).
$$
Over $K(\mu_{N^2})$ its group is a subgroup of a product of copies of $\mu_{N^2}$. Conjugation by any lift of a cyclotomic scalar $c$ acts on that subgroup by $c$ since the radicands lie in $K$. There is such a scalar with $c-1$ a unit. Hence the maximal abelian subfield of $W/K$ is contained in $K(\mu_{N^2})$. This verifies compatibility of the splitting requirement with any old abelian Frobenius condition trivial on $\mu_{N^2}$.

In the abelian ray field prescribe the new generator at the split $p$ by the pair
$$
          \left(1+N,\,(1+N)^{-1}(1+N^2)\right)\pmod {p^{2b+1}}.
$$
This yields the stated two valuations, product $1$ modulo $N^2$, and $v_p(\ell-1)=2b$. Use the identity at the old level and at all previously selected primes. The new prime therefore splits in the earlier auxiliary fields; the splitting in $W$ supplies the reverse condition. Both conditions still allow Frobenius variation on the absolute group of $K^{\rm ab} W$.

For clarity, every nonzero element $s$ of $\operatorname{Sel}_N(A/H)[p]$ restricts nontrivially to this last group. First restrict to the absolute group of $K^{\rm ab}$. The abelian quotient over $H$ contains a scalar acting by $-1$ on $A[N]$; it kills the first cohomology of the quotient by the central-element identity. Such a scalar fixes the projective study field and the fixed old markings by CM reciprocity at all sufficiently large split $p$. It can be taken to act by $(-1,-1)$ on both CM factors through $p^{2b}$, hence it fixes $\mu_{N^2}$. Restriction there is a homomorphism with values in $A[N]$. If it died after adjoining $W$, it would factor through $\operatorname{Gal}(K^{\rm ab}W/K^{\rm ab})$. On this latter group a lift of the same scalar acts trivially by the Kummer description of $W$. Equivariance of the homomorphism, on whose target it acts by $-1$, would force the homomorphism to vanish. This proves the assertion.

On a Frobenius fiber satisfying the abelian and radical specifications the value of $s$ therefore vanishes on at most a fraction $1/p$: it is an affine translate of a nonzero subgroup of $A[N]$. Frobenius acts identically on $A[N]$ for this test, so a nonzero value is a nonzero local unramified class. We may also enforce invertibility of the two rational Kummer rows. Their joint residual matrix is uniform on all $2$ by $2$ matrices after the same base change: before $W$ this is the joint CM Kummer theorem for the two points, and after $W$ the radical translations have trivial scalar action while each quotient of the rational Kummer translation module has scalar $-1$. The two normal extensions are disjoint on their translation quotients by this scalar argument. Singular matrices have proportion $1-(1-p^{-1})(1-p^{-2})$. Adding the preceding $1/p$ bound leaves a positive proportion of the common finite Frobenius fiber, without assuming independence of the row data and $s$. Chebotarev over $H$ supplies degree-one primes with these conditions; the marking selects a representative. All Frobenius conditions here are imposed in finite quotients; restriction to the indicated infinite abelian field was used to prove independence.

As long as the kernel of the current localizations on the socle is nonzero, choose one of its nonzero elements and select such a prime. Its localization lowers this kernel's dimension by at least one. The resulting $B$ detects the whole socle and thus the entire finite $p$-group $\operatorname{Sel}_N(A/H)$, as every nonzero subgroup contains an element of order $p$. The same compatible-prime construction without a selected socle element extends $B$ arbitrarily often. For $S\supseteq B$, the class $k_{S,N}$ is in this Selmer group and vanishes at the detecting places, so is zero. Its restriction to $H_S$ and injectivity of the Kummer map now prove (1).

The screening operates at precision $N$. At its shallow primes the rational residual group has exponent $N$, so an $N$-multiple of a usual $N^2$-class is invisible to localizations there. The construction does not assert joint injectivity on $\operatorname{Sel}_{N^2}$. The unrestricted original angular numerator is the empty-set point; the restriction to products containing $B$ in (1) is essential.

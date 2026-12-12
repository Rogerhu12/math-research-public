# Absence of the degree system on full normalizer cohomology by counting two coefficient factors

Let $p>37$, $K=\overline{\mathbf F}_p$, $h=(p-1)/2$, $G=\mathrm{GL}_2(\mathbf F_p)$, and let $N$ be the normalizer of a nonsplit Cartan. Keep the Hecke action on the full cohomology in [the disjointness theorem for the full normalizer target](R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre.md). Thus $M=K[N\backslash G]$ is the Shapiro coefficient module for $\Gamma=\mathrm{SL}_2(\mathbf Z)$.

**Theorem (proved).** On $H^1(\Gamma,M)=H^1(\Gamma_N,K)$ there is no composition factor with good Hecke system $\ell+1$, even with any finite set of good primes omitted. Thus the full cohomology is disjoint in Hecke support from the supersingular point module. This includes ordinary cohomology before the restriction to parabolic classes.

More precisely the coefficient factors of $M$ may be listed as
$$
 A_j=\operatorname{Sym}^{p-1-2j}K^2\otimes\det^j,\qquad
 B_j=\operatorname{Sym}^{2j}K^2\otimes\det^{-j},\qquad 0\le j\le h.
$$
Their multiplicities are
$$
\begin{array}{c|cc}
 j & [M:A_j] & [M:B_j]\\ \hline
 0&0&2\\
 1\le j<h&1&1+(-1)^j\\
 h&\mathbf 1_{h\ {\rm odd}}&\mathbf 1_{h\ {\rm even}}.
\end{array}                                                        \tag{1}
$$
In particular only $A_1$ can give the systems of $\ell T_\ell$ on $S_{p-1}$, and it occurs once.

## 1. The two tori

The list of possible factors follows from the central action and the classification recalled in §1 of the full-target disjointness theorem. The multiplicities below are computed as integer dimensions. Use the split and nonsplit projective tori of orders $p-1$ and $p+1$ respectively, identified by the eigenvalue ratio $t$ of a representing matrix. The torus orders are prime to $p$ so each character multiplicity is additive in the coefficient module.

On the split torus the exponents for $A_j$ are the integers from $j$ through $p-1-j$, and on the nonsplit torus they run from $j+1$ through $p-j$. Indeed for eigenvalues $\alpha,\beta$ the $A_j$ weights are $(\alpha\beta)^h(\alpha/\beta)^i$ with $-h+j\le i\le h-j$. The prefactor on the split torus equals $t^h$ and on the nonsplit torus equals $t^{h+1}$. The exponents of $B_j$ run from $-j$ to $j$ on each torus.

The permutation set is the set of unordered pairs of conjugate nonrational points of $\mathbf P^1(\mathbf F_{p^2})$, of size $ph$. For the split torus only its involution can fix such a pair apart from the identity. It fixes $h$ pairs by the trace-zero description in split coordinates. For the nonsplit torus its two eigenlines make one pair fixed by the entire torus. The involution fixes $h+1$ further pairs. Indeed it can be written $z\mapsto \nu/z$ for a nonsquare $\nu\in\mathbf F_p^\times$. The $p+1$ points with norm $\nu$ are nonrational and are interchanged with their conjugates. These account for all further fixed pairs since the square of any element interchanging a pair fixes both of its members.

Consequently the multiplicities $s_i,u_i$ of $t^i$ on the two tori are
$$
       s_i=h+\mathbf 1_{i\ {\rm even}},\qquad
       u_i=h-1+\mathbf 1_{i\ {\rm even}}+\mathbf 1_{i\equiv0\bmod p+1}.
$$
For example these follow by counting free orbits and orbits with stabilizer of order two after the single nonsplit fixed pair is removed.

The untwisted Steinberg $A_0$ has multiplicity zero by projectivity and transitivity as in §1 of that theorem. For $1\le i<h$ the difference $s_i-u_i$ now counts exactly $A_i$. And $s_0-s_1$ counts $B_0$ minus $A_1$, giving the two copies of $B_0$. For $1\le i<h$ the difference $u_i-u_{i+1}$ counts $B_i$ minus $A_i$. Finally $u_{h+1}$ counts all $A_j$ once and no $B_j$, and $s_h-u_h$ counts $A_h$ and $B_h$ once each. This proves (1).

## 2. The possible degree contributions before taking extensions

For each summand of positive symmetric degree $a$ and determinant exponent $b$ chosen in $0\le b\le p-2$, the systems in its first cohomology are those in weight $k=a+2$ with twist $\ell^b$, including the boundary system $\ell^b(1+\ell^{k-1})$. This description, integral reduction and restoration of omitted primes are as in §1 of the full-target disjointness theorem. In characteristic zero the boundary is one-dimensional, from the single cusp. It contributes at most one composition factor after reduction.

A degree system in this list is impossible except for the boundary of $A_1$. Indeed repeat §2 of that theorem with the normalized Eisenstein series $G_{p+1}$ in the place of the weight $p+1$ form. That argument uses at this weight only its nondivisibility by the Hasse invariant, automatic since there is no form of weight two. Explicitly if $g$ is a normalized cusp form of weight $k$ or a first-coefficient-one Eisenstein series of weight $k\ne p-1$, the expansion comparison at all positive indices prime to $p$ is
$$
                  a_m(G_{p+1})=m^b a_m(g).
$$
The untwisted case of positive symmetric degree would be $A_0$, already absent. If $a+2b=p-1$, compare $(\Theta^{\rm mod})^b g$ with $H^b G_{p+1}$. There is no Hasse drop in the iterate, and the difference in weight $p+1+b(p-1)$ is killed by theta. This contradicts the supersingular test for $b\ne1$, and for $b=1$ the difference would be a $p$th power of a weight-two form. If $a+2b=2(p-1)$, compare $(\Theta^{\rm mod})^{p-1-b}G_{p+1}$ in the reverse direction as there. For the Eisenstein case of weight $p-1$ the twist exponent is either $1$, giving the claimed boundary of $A_1$, or $(p+1)/2$, giving the quadratic twist of degree. The latter is excluded by the reverse comparison with $g=G_{p+1}$ and $b=h$.

The two possible factors of symmetric degree zero give no first cohomology, since $\Gamma$ has abelianization of order prime to $p$. In total there is at most one degree factor in the sum of first cohomologies of all coefficient factors.

## 3. Cancellation in degree zero

For each coefficient exact sequence the long exact sequence through $H^1$ is Hecke equivariant, and $H^2$ vanishes since modulo its central sign $\Gamma$ is the free product of cyclic groups of orders two and three. Thus the formal difference $[H^1]-[H^0]$ is additive for composition multiplicities of Hecke systems. Use the group-cohomology normalization of Hecke in degree zero as well. On the trivial representation the sum of the $\ell+1$ coset actions gives degree. Every positive symmetric degree in (1) has no $\Gamma$-invariants by translation and inversion. Of the factors of degree zero only $B_0$ has degree on $H^0$. For $A_h$ that action is $\ell^h(\ell+1)$, different even after omitting finitely many primes by taking nonsquares other than $-1$ modulo $p$.

Thus the coefficient factors together give degree multiplicity two in $H^0$. On $M$ itself there is just one, since $\Gamma$ acts transitively on the permutation set and constants have the degree system. Additivity gives
$$
       [H^1(\Gamma,M):{\rm degree}]\le 1-2+1=0 .
$$
Together with the disjointness theorem for the full normalizer target this gives the first assertion.

## 4. The first lift systems

For clarity one can isolate the first lift systems among all the remaining factors. Let $f\in S_{p-1}$ be a normalized eigenform. The system $\ell\,a_\ell(f)$ is different from degree by the weight comparison in [the disjoint Hecke support theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md) at weight $2p$, applied against $G_{p+1}$. Suppose it also occurs on another positive symmetric degree in (1).

For $A_j$ with $j>1$ compare $f$ at the indices prime to $p$ with $\Theta^{j-1}g$, where $g$ has weight $p+1-2j$. The modular iterate has weight $j(p-1)$, prime to $p$, and no input weight is divisible by $p$. Subtraction of $H^{j-1}f$ gives the same impossible theta vanishing as above.

For $B_e$, $1\le e\le h$, compare $g$ of weight $2e+2$ with $\Theta^{e+1} f$. Here $\Theta^2 f$ is represented by a cusp form $g_2$ of weight $p+3$, indivisible by $H$. Indeed with $\partial$ the Serre derivative, $T_0=E_2/12$ and $\Theta T_0=T_0^2-E_4/144$ the identity on expansions is
$$
                      \Theta^2f=\partial^2 f+E_4 f/144 .
$$
The right side is cuspidal and nonzero by the first coefficient. Dividing by $H$ would give a cusp form of weight four. Now $(\Theta^{\rm mod})^{e-1}g_2$ has weight $e(p+1)+2$ and no drop. The final weight is prime to $p$. Subtraction of $H^e g$ leads again to a contradiction. For the exceptional boundary of weight $p-1$ in this list use its alternative description as the quadratic twist of $G_{p+1}$, already covered by $e=h$.

Thus only the cuspidal part of $A_1$ contributes the indicated systems. Counting both cohomological signs, each such system occurs in the full target with twice its composition multiplicity on $S_{p-1}$. Indeed this is its multiplicity in the cuspidal cohomology of $A_1$ by characteristic-zero Eichler–Shimura and integral reduction. No $H^0$ term has such a system. To see the last point for the quadratic twist of degree use again $B_h$ with $g=G_{p+1}$ in the preceding comparison, regardless of whether $B_h$ occurs in (1).

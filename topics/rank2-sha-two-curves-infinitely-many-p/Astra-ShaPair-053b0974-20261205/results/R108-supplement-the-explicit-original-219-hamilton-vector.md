# R108 supplement. The explicit original 219 Hamilton vector and its two coordinates

**Proved intermediate result.** The finite table and phase are exact. No asymptotic order lower bound is established.

Use the full $Q\equiv1\bmod8$ range of R107, omitting $73$, and $G_Q=\mathbf F_Q^\times/\mu_4$. This note computes a single fixed integral normalization of the form $\Phi$ of [R18](R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md) on the Hamilton algebra. With this normalization the two coordinates of $\mathcal B(Q)$ cannot be the reductions of a pair of fixed Gaussian numbers on the entire range. The assertion concerns the ordered pair, including the character rays on which each coordinate has trivial odd part. It leaves open the order growth in R107 and a fixed-unit explanation restricted to one active ray.

## The two old types

Write $B=\mathbf Q+\mathbf Qi+\mathbf Qj+\mathbf Qk$, $k=ij$, $\lambda=3+8i$ above $73$. Untwist $\Pi$ by $\chi_{-3}\circ\det$ to obtain $\Pi'=\operatorname{AI}(\rho\eta^c)$. Its component at $3$ is spherical. At $2$ the level-32 representation is modified by an unramified norm character, trivial on maximal-order units. Keep the *same vector* under the twist. With $i$ the CM axis, its vector in the level-32 six-dimensional model of Tian–Yuan–Zhang, Theorems 2.4 and 2.6, is $v=(f_0-f_1)/2$. In order, use twice the six indices

$$

 d_0=j+k,\ d_1=j-k,\ d_2=i+k,\ d_3=i-k,\ d_4=i+j,\ d_5=i-j .

$$

For $g/n\in\mathcal H_2^\times$ with $n$ odd and rational Hurwitz numerator $g$, choose $h\in\mathcal H^\times$ such that $g/n=h(1+2u)$. The six-dimensional action sends $f_d$ to $(-1)^{\operatorname{Tr}(du/2)} f_{h d h^{-1}}$, with indices taken up to total sign. Here and below $f_d$ in this shorthand uses TYZ index $d/2$. In particular if $Y=2(h^{-1}g-n)$ then the sign exponent for the purely imaginary $d$ is $-(d\cdot Y)/(4n)$ in $\mathbf Z_2$. One finds $h$ by checking that the coordinates of $Y$ are all $0\bmod4$ or all $2\bmod4$.

At $73$ represent $i$ by $\operatorname{diag}(-27,27)$ and $j$ by $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. This puts the ramified branch of $\eta$ second. On maximal-order units the span of the newvector is the finite principal series induced from the Borel character $\chi_{73}(d)$. Indeed the newvector has this stabilizer and character, induction gives a nonzero quotient, and the finite principal series for the distinct characters $1,\chi_{73}$ is irreducible. Its basis consists of $74$ lines, represented by $v_x=(x,1)$ and $v_\infty=(1,0)$. Choose a determinant-one matrix taking $(1,0)$ to each representative. If $g v_x=t v_{x'}$, its action is $e_x\mapsto(\det(g)/t\mid73)e_{x'}$, from the lower-right entry after the two determinant-one changes of basis. The original newvector is $e_\infty$.

The Hurwitz order has right and left class number one by norm-Euclidean division: nearest integral rounding of a real quaternion has norm error at most one, and equality in all four coordinates is removed by half-integral Hurwitz rounding, giving error strictly less than one. At spherical places the old factors are invariant under the local maximal compact subgroup. Therefore forms of these local unit types are given by covectors on the $6\cdot74$ basis states invariant under the $24$ diagonal Hurwitz units. Equivalently assign to each basis state its value, extending by the two signs under the units. Tensor multiplicities of other representations in this finite space are allowed. A possible fixed norm-two unramified scalar outside the dyadic compact subgroup does not enter the table: the class-number-one representatives have unit components at every finite place.

## Exact eigenspace certificate

Number states by $74d+x$ with $0\le d<6$ and $x=\infty$ numbered $73$. The least representative in each orbit is, successively, $0,1,\ldots,36,73$. There is no sign obstruction on the stabilizers. In this order the integral values of the covector are

$$

\begin{split}
 &(2,-2,-2i,1+2i,-1,-1,2i,1-2i,1+2i,1+2i,0,-1,2i,0,0,3,\\
 &\quad 2i,-1+2i,-1,-2i,1,-1+2i,0,-2i,1+2i,-1,0,-2,0,1,\\
 &\quad 1-2i,-3,2i,3,-3,-1,-2i,2).
\end{split}

$$

All $74$ pairs in each of the three coordinate planes have the same value modulo two on the two signs of the index. Thus $v$ and all its compact translates, including the independent compact translates at $73$, have Gaussian integral values. Denote this fixed covector by $\Lambda$.

For $\ell=3,5$, enumerate one left-unit representative $\beta$ of each integral norm-$\ell$ quaternion. The Hecke matrix on a covector $A$, evaluated at a representative $s$, is $\sum_\beta A((\beta/\ell)_2(\beta/\ell)_{73}s)$. In fact $\bar\beta$ has as lattice the neighbor with residual line $\ker\beta$; left multiplication by $\bar\beta^{-1}=\beta/\ell$ removes it. The proof uses sphericality of the *untwisted* test at $3$. At $3$ its arithmetic eigenvalue is zero. At $5$ the primary generator is $-1+2i$, its sign under $\eta^c$ is $+1$ and the conjugate prime has sign $-1$. Thus its arithmetic eigenvalue is $4i$. Exact integer arithmetic gives $T_3\Lambda=0$ and $T_5\Lambda=4i\Lambda$. Reducing the stacked matrix $(T_3,T_5-4i)$ modulo $1009$, with $i=469$, gives rank $37$. Hence the common kernel over $\mathbf Q(i)$ has dimension one. The original form is in it by its Hecke eigenvalues and the fixed local choices, so $\Lambda$ computes the required normalization. This finite test only selects the line after specifying its vector types.

## The original full sums

For $\beta=x+yi+(z+wi)j$ run over the norm-$Q$ integral representatives with $x\equiv1\bmod4$ and the other entries even. Remove $z=w=0$. In the split chart chosen by a square root $i_Q$ of $-1$, its slope is $u=-(z+i_Q w)/(x+i_Q y)$. To handle the $3$-neighbor in [R18's four-square supplement](R18-supplement-the-same-first-residue-as-a-four-square-product.md), fix the line $(1,0)$ there and take

$$

 i=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 j=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\quad\bmod3 .

$$

There is a unique norm-three left-unit representative $\beta_3$ such that $\beta_3\beta$ kills that line, since $\beta$ is invertible at $3$. Let $g=\beta_3\beta/(3Q)$. The generator of the resulting index-$3Q$ lattice can be removed at both places at once, giving exactly the old compact components $g_2,g_{73}$. Twisting back by $\chi_{-3}(\det)$ on the *original* adele contributes $(Q\bmod 3\mid 3)$: pick the $3$-neighbor with determinant $3$, where $\chi_{-3,3}(3)=1$, and $g_Q$ with determinant $Q$, where the character is unramified. The unit torus representatives at $Q$ have trivial twist. R18's four-square supplement already summed the four old torus translates with the global-unit quotient, so its multiplicity two is retained. In particular the contribution of $\beta$ to $[u]$ is

$$

 (Q\mid3)\,\Lambda\big((g_2,g_{73})((f_0-f_1)\otimes e_\infty)\big).

$$

Taking the least positive $i_Q$, the least positive primitive root as angle generator, and the first residue in $\mathbf Z[i]/((Q-1)/4)$ gives

| $Q$ | generator | first residue | order of the pair |
|---:|---:|---:|---:|
| 17 | 3 | 0 | 1 |
| 41 | 6 | $6i$ | 5 |
| 89 | 3 | $8i$ | 11 |
| 113 | 3 | $4$ | 7 |
| 137 | 3 | $26i$ | 17 |
| 193 | 5 | $32$ | 3 |
| 313 | 10 | $54$ | 13 |
| 1321 | 13 | $36$ | 55 |

All sums have exact zero augmentation. For $Q=17$, the four coefficients in angle order are $8+8i,4-8i,-4-8i,-8+8i$. In the reflection equation of R18 there is a unique shift and scalar taking this table to its reversed conjugate: $h\mapsto h+3$ and scalar $-1$. Since $(17\mid73)=-1$, [the complete dyadic phase calculation](R108-supplement-the-original-219-dyadic-projector-and-phase.md) $\epsilon_Q=b\chi_{73}(Q)$ gives $b=1$ in this normalization on every ray.

The lift in R18's four-square supplement also admits a direct check. Put $w_\beta=2\Re(z_0\Phi(x(\beta)))$, where $z_0=1$ for $\chi_{73}(Q)=-1$ and $z_0=i$ for $\chi_{73}(Q)=1$. For $V_Q=\prod(-b/a)^{w_\beta}$ write $V_Q/\bar V_Q=Z/\bar Z$ with $Z=X+iY$, $\gcd(X,Y)=1$. For $Q=17$ one obtains $(X,Y)=(-3455641,-3369960)$ with $X^2+Y^2=13^{12}$. For $Q=41$ one obtains $(454396446706753,53702507875296)$ with $X^2+Y^2=5^{24}37^8$. Thus the literal Gaussian lifts have genuine prime divisors outside $2,3,73$, even after taking their norm-one ratios. The calculation of $Z$ needs only multiplication by $(-b)\bar a$ or its conjugate and cancellation of a rational integer gcd.

## Fixed coordinate pairs

For every allowed $Q$ and every odd quotient of $G_Q$, the reflection equation gives $-\bar m=\chi_{73}(Q)m$. On each of the two fixed character rays, one coordinate therefore has order a power of two. If $\alpha\in K^\times$ is fixed and nontorsion, this cannot hold for its reduction throughout either ray. To see this, choose an odd prime $\ell>73$ for which $\alpha$ is not an $\ell$-th power in $K$. Such primes exist since the only Gaussian units are roots of unity and some finite valuation of $\alpha$ is nonzero. Take $L=K(\zeta_8,\sqrt{73},\zeta_\ell)$, abelian over $\mathbf Q$. Its degree over $K$ is prime to $\ell$, so $\alpha$ remains a nonpower by the norm. In $L$ choose a Frobenius class fixing $\zeta_8,\zeta_\ell$ and having the specified character at $\sqrt{73}$. It exists since $73$ ramifies in $K(\sqrt{73})/K$ and is unramified in $K(\zeta_8,\zeta_\ell)$. In the cyclic Kummer extension $L(\alpha^{1/\ell})/L$, choose a lift acting nontrivially on $\alpha^{1/\ell}$. Chebotarev over $K$ supplies degree-one primes with this Frobenius class: the primes of higher residue degree have Dirichlet density zero. They lie over $Q\equiv1\bmod8$, $Q\equiv1\bmod\ell$ on the required ray. The reduction of $\alpha$ is not an $\ell$-th power, so its order in $G_Q$ is divisible by $\ell$. To cover a convention selecting just one of the two places above $Q$, one can work in the normal closure with $\bar\alpha^{1/\ell}$ adjoined as well. In the Kummer translation group both coordinate projections onto $\mathbf F_\ell$ are surjective. The two forbidden affine hyperplanes cannot cover the group. Choose a lift avoiding both. Thus the reduction at either place has order divisible by $\ell$.

It follows separately that each member of a putative fixed Gaussian pair must be a root of unity. Such roots reduce to the identity in $G_Q$, contrary to either nonzero row of the table (both coordinates occur). More generally the same ray argument forces any fixed pair that agrees after a bounded torsion ambiguity or fixed powers to consist of roots of unity, although exclusion of all bounded actual orders is a further question. No step here extracts the active coordinate as a fixed Gaussian number on a single regular ray.

The companion standalone JavaScript certificate uses integer arithmetic, signed compact-type permutations and elimination modulo $1009$. It verifies the eigenspace, the table, and the Gaussian lifts.


## Reproduction and exact scope

The [dependency-free certificate](../scripts/brandt219-certificate.mjs) reconstructs the compact-type actions, checks the two exact Hecke equations, verifies rank 37 modulo 1009, and computes the eight auxiliary tables and both Gaussian lifts. Run `node scripts/brandt219-certificate.mjs` from this session directory. The author, global reviewer and root each executed this exact JavaScript in V8 and obtained the displayed values. No unavailable terminal or Actions execution is claimed. The input script blob is `a42410864d83c691a4354a0593ac900ee0a352cd`; large matrices and reproducible intermediate arrays are not stored.

The fixed-pair argument forces each proposed fixed Gaussian number to be torsion even if one assumes the ray identities only for all sufficiently large primes. The finite nonzero sample rows then contradict an identity asserted at **every** allowed auxiliary. Those samples by themselves do not exclude that the actual pair could become trivial for every sufficiently large auxiliary. Nor do they exclude a different fixed number on each active character ray, or a geometric local-height interpretation. The original horizontal order lower bound remains open.

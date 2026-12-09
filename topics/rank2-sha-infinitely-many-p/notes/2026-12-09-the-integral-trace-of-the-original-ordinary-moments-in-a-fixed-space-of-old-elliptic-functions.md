# The integral trace of the original ordinary moments in a fixed space of old elliptic functions

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and $G=\sum_B r_B Z(P+B)$, where $B=b\Omega/M$ is primitive and $r_B=\chi(b)/6$. There are 3888 nonzero residues; the poles are at $-B$. The curve, function and Néron differential have the normalization of [the ordinary two-coefficient test](2026-12-09-two-ordinary-characteristic-p-coefficients-of-the-original-marked-rational-function-and-the-primitive-inverse.md). In particular $G(O)=0$. Take a good ordinary prime $p>7$ and write $p=\pi\rho$, with $\rho=\bar\pi$ and $\pi$ the connected marking. In the statements on the full fixed old ray choose $\pi,\rho\equiv1\bmod M^2\mathcal O_K$; expansion of the fixed ray to include the old coefficient fields used below is permitted. This specifies a positive-density family of split primes by the ray class theorem. The differential scalars are the indicated CM elements themselves.

Let $n\ge2$, $N=p^n$, $H=E[\rho^n]=\langle Q\rangle$. At $\pi$ this is the étale direction. Fix $D\in E[M]$ nonzero and nonprimitive, for instance a nonzero two-division point. Its coset is disjoint from all the primitive poles of $G$. For any integral data $s(a)$ on $\mathbf Z/N$ there is a unique rational function $K_s^D$ with at most simple poles in $-D+H$ and
$$
                          K_s^D([a]Q)=s(a).
 \tag{1}
$$
The ordinary full trace to the quotient, identified by $[\rho^n]$ with $E$, is
$$
                     T_s(V)=\operatorname{Tr}_{[\rho^n]}(G K_s^D)(V).
 \tag{2}
$$
Every $T_s$ belongs to one space of dimension 3889, independent of $n,p$, with at most simple poles at the 3888 primitive old points and at $-D$. It has the exact value $T_s(O)=\sum_a s(a)G([a]Q)$.

For its arithmetic meaning choose the generator obtained from the original elliptic Fourier pairing, including the division by $M$ in the point of the opposite group. At every nonzero finite index $a$, the additive Fourier coefficient of $G$ at level $\pi^n$ is exactly $c\chi(\pi^n)^{-1}\rho^{-n}G([a]Q)$, with $c=\pm1$ from the full old Gauss sum; see [the native Fourier transposition](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (3) and the preceding distribution. Thus (2) reads the original unit measures for functions supported on the units. In particular at $n=2$, $s_j(a)=\mathbf 1_{p\nmid a}\binom{t_n(a)}j$, $0\le j\le3$, with $t_n(a)$ the exponent of the principal component in base $1+p$ modulo $p^{n-1}$, gives the first four coefficients of the mod-$p$ trivial-tame branch of $G$, up to that common unit. Multiplication of the measure by $x$ transfers it to the branch of $DG$ at the inverse character; its wild change of variable reduces to the identity. These are the same native zero tests as in the cited two-coefficient calculation.

## The two-pole kernel and integral elliptic interpolation

The following construction works at $\pi$ before imposing the full old ray. The function
$$
       L_Q(P)=Z(P+D+Q)-Z(P+D)-Z(Q)
$$
is the algebraic chord expression $(y_E(P+D)-y_E(Q))/(x(P+D)-x(Q))$. Its poles at $-D-Q$ and $-D$ have residues $+1,-1$, respectively. In the following group sum the $Q$-translates telescope, giving a constant $C=\sum_{a\bmod N}L_Q(P+[a]Q)$; over the complex lattice it is $-NZ(Q)$. The constant is an algebraic integer locally at $\pi$ by evaluating away from the two pole orbits in good reduction. In fact it is a unit.

Here is a proof of the last assertion which also applies to every depth. The $N$ points of $H$ remain distinct in the special fiber at $\pi$. If the reduction of $C$ were zero, additive Hilbert 90 for the cyclic separable function-field extension defined by the translations would give $\bar L_Q=B(P+Q)-B(P)$ for a rational function $B$ there. Use residues with respect to the invariant differential. Off the orbit of $-D$, the residues of $B$ must be constant along each orbit. On the orbit of $-D$ the two neighboring differences $+1,-1$ force a common residue at $N-1$ points and a residue differing by a unit at the remaining point. Since $N=0$ in the residue field, the sum of all residues of $B\,dz$ is then $+1$ or $-1$, violating the residue theorem. This argument allows higher poles of $B$ and shows directly that the normalized weight is integral.

The $N$-tuple $C^{-1}L_Q([a]Q)$ is integral and has augmentation one. In the group ring of the cyclic $p$-group over the local integers at $\pi$ it is invertible, since the augmentation ideal is nilpotent after reduction. Thus there are unique integral $c_b$ such that
$$
   K_s^D(P)=C^{-1}\sum_b c_b L_Q(P+[b]Q)
$$
interpolates (1); the harmless reversal of the argument in the group convolution preserves invertibility. Riemann--Roch gives the same uniqueness globally. The degree-$N$ pole divisor minus the degree-$N$ interpolation divisor has class $-ND\ne O$. On the elliptic curve its space of sections is zero. All assertions descend with their marked torsion data.

For explicit formulas use the completed Kronecker function
$$
 \Psi_A(P)=\exp(-P\bar A/A_\Lambda)
                 \frac{\sigma(P+A)}{\sigma(P)\sigma(A)}.
$$
For the cardinal data $s=\mathbf 1_{\{0\}}$ the interpolation function is
$$
      K_{0,n}^{D}(P)=\rho^{-n}
       \frac{\Psi_{[N]D}(P)}
            {\Psi_{[\rho^n]D}([\rho^n]P)} .                          \tag{3}
$$
The flat characters of numerator and denominator agree: pulling the latter character back by $\rho^n$ multiplies its parameter by $\bar\rho^n$, giving $ND$. Its divisor is
$$
 H-[O]+[-ND]-[-D+H],
$$
where $H$ and its translate here denote sums over their points. Its value at $O$ is one by the two simple pole residues. This proves (3), including any cancellation of entries of the divisor, with no period in the rational function. In general
$$
                    K_s^D(P)=\sum_b s(b)K_{0,n}^{D}(P-[b]Q).
 \tag{4}
$$
On the full ray the numerator and denominator of (3) use the same flat parameter $D$. In particular the cardinal functions multiply in the tower:
$K_{0,n+m}^{D}(P)=K_{0,n}^{D}(P)K_{0,m}^{D}([\rho^n]P)$. This is an equality of rational functions with their specified value at the origin.

The two families of poles in (2) can be read directly. At the image of $-B$ the residue is $\rho^n r_B K_s^D(-B)$, the factor $\rho^n$ coming from the invariant differential under the quotient. At the image of $-D$ the residue is
$$
          \rho^n C^{-1}\sum_{a\bmod N}
                         (c_{a-1}-c_a)G(-D-[a]Q).
 \tag{5}
$$
Indeed the parenthesis is $C$ times the residue of $K_s^D$ there. No pole from $G$ coincides with this orbit. The full residue sum is zero. Formula (5) includes the possible cancellation of this whole extra pole.

## All the coefficients, the bottom old line, and Galois

On the full old ray there is an explicit formula stronger than the two pole bounds. For the datum supported at $b$, write $T_b=T_{\mathbf1_{\{b\}}}$. At a fixed nonzero $b$ choose a lift of $Q$ whose $\rho^n$ multiple lies in $M\Lambda$; this is possible because $M$ is invertible on $H$. Then
$$
 T_b(V)= G([b]Q)+
      \sum_B r_B\,\Psi_D(-B-[b]Q)
                        \frac{\Psi_D(V+B)}{\Psi_D(V)} .              \tag{6}
$$
The same formula holds at $b=0$. To check it, multiply by $\Psi_D(V)$. By (3) the numerator on the left is $\rho^{-n}$ times the trace of $G(P)\Psi_D(P-[b]Q)$ as a meromorphic section of the corresponding flat line. At $V=-B$ it has residue $r_B\Psi_D(-B-[b]Q)$; the old arguments differ by periods in $M\Lambda$ on this ray. At $V=O$ the other residue is $G([b]Q)$. The sum on the right times $\Psi_D(V)$ has these same principal parts. There is no nonzero holomorphic section of the nontrivial degree-zero line with parameter $D$. This proves equality. Equivalently the residues can be compared after trivializing the line on multiplication by $M$. The functions of the moving point which supply the coefficients in (6) are genuine algebraic functions of $Z$ on writing $[b]Q=[M]Z$. In particular $\Psi_D(-B-MZ)$ is single valued in $Z$, is smooth at $O$, and is integral there away from a fixed finite old set. The displayed normalization of its flat frame at the old point may be taken in the chosen fixed algebraic old field: equivalently use its ratio to $\Psi_D(-B)$, and absorb this nonzero constant in the fixed meromorphic section. The ratio has fixed torsion divisor and value one at $O$. This gives good integral marked bases after excluding finitely many old primes. Here $B$ is primitive and $D$ is not, so the denominator is nonzero.

If $s_0=\mathbf1_{p\nmid a}$, the whole section in (2) satisfies the characteristic-zero equality
$$
                         T_{s_0}=(\rho^n-\rho^{n-1})G .              \tag{7}
$$
For the complementary indicator $p\mid a$, (1) is constant on translates of $E[\rho^{n-1}]$. Its interpolation function is the pullback under $[\rho^{n-1}]$ of the single zero-cardinal function of degree $p$ with old pole parameter $[\rho^{n-1}]D$. Its value at every primitive $-B$ is $\rho^{-1}$ by (3): the two Kronecker values have identical old arguments and the periods discarded in moving the arguments lie in $M\Lambda$. Consequently $K_{s_0}^D(-B)=1-\rho^{-1}$. The residues at $-B$ in (7) agree; their sum is zero so the extra simple pole in (5) is absent. The remaining constant is zero since the unweighted sums of $G$ on both full division groups are zero at the origin by the original $G$ distribution and $G(O)=0$. The factor in (7) is a unit at $\pi$. Indeed a nonunit $\rho-1$ there would give $a_p\equiv1\bmod p$, so $a_p=1$ for large $p$ by Hasse. But the nonzero rational three-division point $(0,15)$ survives in $E(\mathbf F_p)$, whereas $a_p=1$ would give this group order $p$. Thus every one of the 3888 native residues in the bottom row is a unit.

For an automorphism fixing the old data and sending $Q$ to $[r]Q$, uniqueness in (1) transports $s(a)$ to $s(r^{-1}a)$. With the standard representatives $0\le t_n<p^{n-1}$, for $j<p$ this sends $T_{s_j}$ modulo $p^{n-1}$ in the integral interpolation model at $\pi$ to
$$
                   \sum_{i=0}^{j}\binom{-t_n(r)}{j-i}T_{s_i}.        \tag{8}
$$
This uses the binomial identity and the fact that $j!$ is a unit: changing an exponent by $p^{n-1}$ does not change this congruence. At $O$, if the lower coefficients vanish in the residue field, the next one is fixed by this Galois action. Equation (7) shows why that inference does not apply to the complete section in (8): its bottom term is the nonzero old function $G$.

## The connected place on the other side and the boundary of a lifted logarithm

At the conjugate marking $\rho$ the same $Q$ is connected. We give an estimate for all coefficients of (6), including its constant term. For each fixed $j\le3$ there is a constant $c_p$ independent of $n$ such that, in a fixed integral old frame,
$$
                    v_\rho(T_{s_j})\ge n-1-c_p.                     \tag{9}
$$
Here this notation means coefficientwise divisibility by the indicated power, with valuations normalized by $v_\rho(p)=1$. This estimate does not assume any vanishing of the associated primary group.

It suffices by (6) to sum $s_j(a)F([a]Q')$ for finitely many genuine fixed old germs $F$ integral in a connected ordinary coordinate, with $Q'=Q$ or its inverse image under $M$ in the same division group. Each such germ is an integral additive Amice transform, so it suffices to bound the scalar sums with $F([a]Q')$ replaced by $\zeta^{ax}$, $\zeta$ of order $p^n$, uniformly in $x\in\mathbf Z_p$. One may use the analytic weight $\binom{\log_p\langle a\rangle/\log_p(1+p)}{j}$; for integral representatives of $a$ it differs from the chosen finite weight by a multiple of $p^{n-1}$. Write $a=a_0+pt$ on each unit residue class modulo $p$, $0\le t<p^{n-1}$. The analytic weight as a function of $t$ has ordinary power-series coefficients of valuation at least $k-O_j(1+\log_p(k+1))$ in degree $k$. Indeed its logarithm part is a constant in $\mathbf Z_p$ plus the series of $\log(1+pt/a_0)/\log(1+p)$. Taking at most $j$ products gives the bound from $v_p(r)\le\log_p r$ for the positive indices $r$ in each product. The same bound, with an enlarged constant, holds for its coefficients in $\binom{t}{k}$, by expressing each $t^r$ as an integral linear combination of the falling factorials of order at most $r$.

For $L=p^{n-1}$ and $X^L=1$, the transform of $\binom{t}{k}$ over $0\le t<L$ is the coefficient of $z^k$ in
$$
               \frac{1-(X(1+z))^L}{1-X(1+z)}.
$$
At $X=1$ the coefficient is $\binom{L}{k+1}$. Otherwise $v_p(1-X)\le1/(p-1)$ and the nonconstant binomial coefficients of the numerator have valuation at least $n-1-v_p(i)$ in degree $i$. The resulting lower bound is $n-1-\lfloor\log_p(k+1)\rfloor-(k+1)/(p-1)$. Coefficients with $k\ge L$ of the original transform are zero. The decay of the analytic coefficients just proved absorbs these losses, uniformly in $x,n$. Integrating against the bounded Amice measures proves (9). In particular $\rho^{1-n}T_{s_j}$ is bounded at the connected place on the other side, while the bottom of its Galois filtration is $(\rho-1)G$.

There is a precise boundary contribution at this scale. Choose an inertia automorphism at $\rho$ acting by $1+p$ on the connected group and fixing the old field, which is possible away from the fixed old set by ordinary CM reciprocity. Write $s_1=\mathbf1_U t_n$ and let $s_{\rm bd}$ be the indicator of the $p-1$ Teichmüller representatives in $(\mathbf Z/p^n)^\times$. The standard representatives of the discrete logarithm give the exact identity
$$
       (\sigma-1)\bigl(\rho^{1-n}T_{s_1}\bigr)
               =-(\rho-1)G+\pi^{n-1}T_{s_{\rm bd}} .                \tag{10}
$$
Indeed subtracting one from the exponent wraps to $p^{n-1}-1$ exactly at exponent zero. At $\rho$, every one of the $p-1$ points $[a]Q$ in this boundary reduces to $O$. Formula (6), with its integral fixed flat frames, therefore reduces each $T_a$ there to $T_0$ for the cardinal datum at zero. As a whole function this cardinal $T_0$ equals $G$ on the old ray: (3) gives $K_{0,n}^D(-B)=\rho^{-n}$, so its old residues agree with those of $G$ and its value at $O$ is $G(O)$. Thus the right side of (10), which is integral, has reduction
$$
                               (1-\bar\pi_{\rm red}^{\,n-1})\bar G,  \tag{11}
$$
where $\bar\pi_{\rm red}$ denotes the image of the **unit $\pi$ at $\rho$**. In particular whenever this coefficient is nonzero the normalized section on the left before applying $\sigma-1$ cannot be integral: inertia acts trivially on the residue field of any integral coefficient. This illustrates the difference between boundedness (9) and integral descent. Even when (11) vanishes, the finite expression in (10) remains the correct boundary term. A logarithm cocycle in a characteristic-zero limit would require control of this term beyond the displayed reduction.

The evaluation at the origin in (2) is a specified linear functional on the fixed old space. Its vanishing in the native moment test can coexist with the nonzero bottom section in (7), since $G(O)=0$. Neither the unit bottom residues nor the unconditioned connected bound alone give a nonzero value of that functional at infinitely many primes.

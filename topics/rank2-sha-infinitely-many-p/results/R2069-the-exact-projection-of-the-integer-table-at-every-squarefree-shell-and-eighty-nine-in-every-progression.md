# R2069 — The exact projection of the integer table at every squarefree shell and eighty-nine in every progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-projection-of-the-integer-table-at-every-squarefree-shell-and-eighty-nine-in-every-progression.md)。以下保留全部证明正文。

# The exact projection of the integer table at every squarefree shell and eighty-nine in every progression

Let $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, $\mathcal O=\mathcal O_K$. Use the CM curves $A,B,C$ with coefficients $225,2025,25$ and all data of [the single integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). Write $n=\prod_{s\mid n}s>1$ squarefree, with every prime factor split and prime to $30$. At each factor choose $\mathfrak s=(\pi_s)$ with $\pi_s\equiv1\bmod 3$, and put
$$
    \pi_n=\prod_{s\mid n}\pi_s,\qquad
    \alpha_{D,n}=\psi_D((\pi_n)),\quad
    \delta_n=\prod_{s\mid n}\delta_s,\quad
    \alpha_{A,n}=\delta_n\alpha_{C,n},\quad
    \alpha_{B,n}=\delta_n\alpha_{A,n}.
$$
We use the two ordinary integers
$$
    L_s=a_s(B)-\delta_s-\bar\delta_s,\qquad
    M_n'={\rm Tr}_{K/\mathbf Q}(\alpha_{A,n})-\delta_n-\bar\delta_n .
$$
In particular the trace in $M_n'$ is taken after multiplying the chosen CM generators.

Extend the integer table to these shells by the **same** rule with modulus $720\mathcal O$, allowing one common enlargement of the clearing factor $d_0$. We prove that this is possible in Section 1. Denote the enlarged factor by $d_1$, a fixed positive multiple of $d_0$. For its weights $w_n(j)$ on $j\in(\mathbf Z/n)^\times$ define
$$
          Z_n=\prod_{j\in(\mathbf Z/n)^\times} j^{w_n(j)},
                 \qquad Z_n^*=Z_n^{M_n'}\pmod n .
$$
At prime arguments in this note the two products of the single integer table are therefore raised to $d_1/d_0$. For every divisor $t>1$ of $n$ we have the exact formula
$$
         \boxed{\displaystyle
           Z_n\bmod t=Z_t^{\prod_{s\mid n/t} L_s}.}               \tag{1}
$$
In particular the equality takes place in the full unit group, including at two and three.

For every $a\bmod M$ with $3\mid M$, $a\equiv1\bmod3$ and $(a,M)=1$, there is a **fixed** split prime $s\equiv a\bmod M$ with the following property. For every integer $b>0$ there is a positive-density set of split primes $t\equiv1\bmod M$ for which
$$
        st\equiv a\bmod M,\qquad
                 89^b\mid {\rm ord}_{(\mathbf Z/st)^\times} Z_{st}^* .
                                                                    \tag{2}
$$
The projection providing this order is the one at $t$. In particular (2) includes precisely the progressions where a putative finite prime support would force $Z_s^*=1$ at all large **prime** arguments.

## 1. Extension of the table

Put $\Lambda=\Omega\mathcal O$ for the period lattice of $E_1$, $S=S_A\boxtimes S_C$ for the two fixed degree-$360$ sections of the single table. For $a_1,b_1\in\mathcal O$ put
$$
   B(a_1,b_1)=\begin{pmatrix}a_1&-\bar b_1\\ b_1&\bar a_1\end{pmatrix},
       \qquad N(a_1)+N(b_1)=n,\qquad U=B(a_1,b_1)/\pi_n .
$$
At each $\mathfrak s\mid(\pi_n)$ the matrix $B$ has rank one on reduction. On the shells used for $Z_n$ impose the image line $(1,j_s)$ at every such prime, with $j_s\ne0$ and $j_s=j\bmod s$. The right ideal defined by these image constraints has index $n^2$ in the order of matrices $B$, by the local matrix identifications and the Chinese remainder theorem. Euclidean division as in the single table makes it principal, with generators of norm $n$ unique up to the twelve right units. This description uses the image line, so it also works when the first column vanishes at a factor. In that case the second column gives the required slope.

Use the operator
$$
  (\mathcal W(U)S)(z)=
     \pi_n^{-1}\!
       \sum_{v\in(U\Lambda^2+\Lambda^2)/\Lambda^2}
                          (\mathcal T_v S)(Uz),                   \tag{3}
$$
with lifts in $U\Lambda^2$, just as at a single prime. For coprime split products and the indicated denominators the matrices can be composed and the operators compose in reverse order. In fact for $U_1,U_2$ with norms of denominators $n_1,n_2$, use lifts $v_1\in U_1 n_2\Lambda^2,\ v_2\in U_2 n_1\Lambda^2$. Multiplication by the opposite integer is bijective on each quotient. Then $v_1$ and $U_1v_2$ both lie in $U_1U_2\Lambda^2$, since $n_2\Lambda^2\subset U_2\Lambda^2$. Their alternating phase is trivial by the integral lattice pairing and even degree. The first gives the $n_1$-part of the new quotient, the second gives its $n_2$-part because $U_1$ is invertible integral there. This proves the formula by the reduced translation rule. The matrix $B$ decomposes into prime-norm matrices by generating its prescribed image ideal at one prime on the left and dividing, then continuing at the remaining primes.

Consequently (3) intertwines the old Heisenberg operators according to $U\bmod720$, by the prime case. These products form a subset of a finite group of operators. Indeed the prime operators form a finite list and each has finite order by Section 1 of the single integer table. Their generated group has finite projective image by the finite Heisenberg action and irreducibility. The determinants belong to a finite group by the preceding finite list, so the scalar kernel is finite as well. Two products agreeing modulo $720$ on the old action therefore differ by a scalar root of unity. Evaluating on $D_*=(-y\sigma^3)^{120}\boxtimes(-y\sigma^3)^{120}$ at zero as in that section, each evaluation lies in $1+3\overline{\mathbf Z}_3$. Indeed the nonzero displacement orbits under the simultaneous six units are free since $n$ is prime to six. Their values are three-integral by the same prime-to-three division identity, the central term is one before division by $\pi_n$, and $\pi_n\equiv1\bmod3$. Thus the scalar is one. The additional sixth root $\pi_n/\alpha_{B,n}$ likewise depends only on the old residue by the conductor of $B$.

For the line $j$ put
$$
      V_n(j)=(\mathcal W(U)S)(0),\qquad
      R_n(j)=\frac{\pi_n}{\alpha_{B,n}} V_n(j),\qquad
      w_n(j)=d_1{\rm Tr}_{K/\mathbf Q}(\lambda R_n(j)).
$$
In (3) the displacement subgroup is the graph of $j$ on $E_1[\pi_n]$. At each prime choose a generator of its primary ray and use it in both slots. We can take its lift divisible by the other factors, since those are units on that ray. This gives the simultaneous reduced values $f_{D,n}(x)$ of the two rows on $x=(x_s)_{s\mid n}$, including zero in each factor. Equivalently the lifts can be taken in $(\bar\pi_n/\pi_n)\Lambda$, by multiplying representatives in $U\Lambda^2$ by $\bar\pi_n$ and reindexing. Independence of the lifts follows from the same integral alternating phases. Then
$$
           R_n(j)=\alpha_{B,n}^{-1}
                  \sum_{x\bmod n} f_{A,n}(x) f_{C,n}(jx).         \tag{4}
$$
In particular there is no restriction on which of the $x_s$ vanish. To check the field of values directly, let $z=(\bar\pi_n/\pi_n)w$ for $w\in\Lambda$. Write $f_D(z)$ for the rigidified value, including the reduced Gaussian as in the single table. For each nonzero $\gamma=1+\pi_n\beta$, $\beta\in\mathcal O$, this value is unchanged at $\gamma z$. Indeed the period shift is $\bar\pi_n\beta w$, its alternating pairing with $z$ is integral by $\bar\pi_n\beta w\,\bar z=\pi_n\beta |w|^2$, and the degree is even. Thus at nonzero section values
$$
        f_D(z)^{N\gamma-1}=S_D(z)^{N\gamma}/S_D(\gamma z).
$$
The right side is an elliptic function defined over $K$. Its period factors cancel, its divisor is defined over $K$ by the two old sigma-frame functions, and its first nonzero Laurent coefficient at zero belongs to $K$ by the same frame and $\sigma'(0)=1$. The exponents $N\gamma-1$ have greatest common divisor one. At a prime $l\nmid n$ take $\gamma\equiv0\bmod l$, and at $l\mid n$ use $N\gamma-1\equiv{\rm Tr}(\pi_n\beta)\bmod l$ and the nonzero split component of $\pi_n$. Hence the rigidified values on these lifts are Galois equivariant over $K$, also at zeros by their divisor. The scalar CM action permutes the graph, giving $V_n(j),R_n(j)\in K$. This proves independence of the generator of the right ideal and, by finiteness of the old action, the assertion about a single clearing factor $d_1$.

## 2. One forgotten prime

Write $n=st$, $s$ prime, $t>1$. With $x_s=0$ the row in (4) is the corresponding $t$-row. For an invertible residue $\rho$ modulo $t$, common to both $D=A,C$, the complete sum is
$$
        \sum_{x_s\in\mathbf F_s} f_{D,n}(x_s,x)
                         =\alpha_{D,s} f_{D,t}(\rho x).          \tag{5}
$$
Here $x$ ranges over all residues modulo $t$. We recall why one may retain all these labels. The split model of [the split theta logarithm, Section 1 and (5)](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md) has at $s$ the translates $\phi_i(y)=\mathbf1_{\mathbf Z_s}(y+i/s)$. Their full sum is $\mathbf1_{s^{-1}\mathbf Z_s}$, the torus translate of the vacuum times its fixed scalar. Moving this torus action by the rational norm-one element $\pi_s/\bar\pi_s$ gives exactly $\alpha_{D,s}$ at the original vectors. A retained translate at a prime $l\mid t$ gains the same scalar on the vacuum as before. Its Weyl label is conjugated by an integral torus element and is therefore rescaled by a unit independent of $D$, with no central factor on that axis. The label zero remains zero. The simultaneous displacements have trivial cross phases by the opposite divisibilities in Section 1. This proves (5) before any character specialization. A common choice of lifts and generators is used when a label is zero.

Sum (4) over $j_s\ne0$ with $j\bmod t$ fixed. For $x_s\ne0$, $x_s$ and $j_sx_s$ now range independently over the nonzero residues. Thus each row summed on this part gives (5) minus its zero label. The term $x_s=0$ instead gives $s-1$ copies of the old product. Reindexing the $t$-sum gives
$$
 \begin{split}
   \sum_{j_s\ne0} R_n(j_s,j)
      &=
       \frac{s+\alpha_{A,s}\alpha_{C,s}}{\alpha_{B,s}}R_t(j)
       -\frac{\alpha_{A,s}}{\alpha_{B,s}}R_t(\rho^{-1}j)
       -\frac{\alpha_{C,s}}{\alpha_{B,s}}R_t(\rho j)\\
      &= a_s(B)R_t(j)-\bar\delta_s R_t(\rho^{-1}j)
                                    -\delta_s R_t(\rho j).       \tag{6}
 \end{split}
$$
Indeed $\alpha_{A,s}\alpha_{C,s}=\alpha_{B,s}^2$. The term $s-1$ is essential for the rational integer coefficient. At a single prime the full mass of $R_t$ is zero by (4), since $f_A(0)=0$ and $\sum_{x\ne0} f_A(x)=0$. Equation (6) then gives
$$
                        \sum_{j\bmod t,\ (j,t)=1}R_t(j)=0
$$
for all these $t$.

For any cyclic component of $(\mathbf Z/t)^\times$ of order $d$ use an additive index $I(j)\in\mathbf Z/d$. We may increase $d_1$ once in Section 1 to clear the traces $d_1{\rm Tr}(\lambda\varepsilon R_t(j))$ also for all six units $\varepsilon$, since this still uses a finite set. Apply the trace and multiply by $I(j)$, then sum. Reindexing the two shifted terms adds only multiples of the zero mass. The resulting index is $L_s$ times the original one for $Z_t$, modulo $d$. All cyclic components together give (1) for forgetting $s$, and iteration proves the general formula.

## 3. Polynomial transfer before multiplicative evaluation

There is a transfer of the whole signed polynomial quotient, which also makes clear which prime arguments are tested. For $\varepsilon\in\mu_6$ define
$$
  F_n^\varepsilon(X)=\prod_{j\in(\mathbf Z/n)^\times}
      (1-jX)^{d_1{\rm Tr}_{K/\mathbf Q}(\lambda\varepsilon R_n(j))}.
$$
Work with signed exponents, in the product of rational function fields at the primes dividing $n$. All factors have constant coefficient one. Since every total exponent is zero, the value of $F_n^1$ at infinity is $Z_n$. In the same notation for $n=st$, (6) gives exactly
$$
        F_{st}^\varepsilon(X)\bmod t=
        \frac{F_t^\varepsilon(X)^{a_s(B)}}
        {F_t^{\varepsilon\bar\delta_s}(\rho X)
                          F_t^{\varepsilon\delta_s}(\rho^{-1}X)}. \tag{7}
$$
Indeed the factors with the same residual argument are combined by adding their exponents. Even when $\rho\ne1$ the value at infinity gives (1) by taking $\varepsilon=1$.

In particular if $\pi_s\equiv\bar\pi_s\bmod t$, then $\rho=1$ from the rational torus action in (5), and
$$
          F_{st}^\varepsilon(X)\bmod t
                         =F_t^\varepsilon(X)^{L_s}.              \tag{8}
$$
A unit change coming from the six global rotations would have the same effect since the $t$-row is invariant under simultaneous rotations. Equation (8) holds for every polynomial factor after cancellation of common factors. It need not go in the other direction modulo $s$, which uses the other prime's torus action.

## 4. Insertion of the known $89$-part

Take $p=89$. We first choose a fixed prime $s\equiv a\bmod M$ so that
$$
   a_s(B)-\delta_s-\bar\delta_s\ne0,\qquad
         -a_s(A)-\delta_s-\bar\delta_s\ne0\pmod p .              \tag{9}
$$
Here both inequalities are modulo $p$. Indeed the cyclotomic prescription on $K(\mu_M)$ is realizable since $a\equiv1\bmod3$. Fix an extension of this prescription over $K$, hence also its cubic value. The image of inertia at the inert prime $p$ on the CM group contains every norm-one $p$-adic unit by CM reciprocity. Such elements fix all cyclotomic data and the old cubic field, since their determinant is one, and the cubic field is unramified there. Their reductions give all $p+1=90$ norm-one elements. Thus $\alpha_{A,s}$ modulo $p$ can be varied over 90 values of fixed norm without changing the prescriptions. Each excluded trace in (9) eliminates at most two values by the quadratic equation with that norm, using $\alpha_{B,s}=\delta_s\alpha_{A,s}$. Chebotarev over $K$ now gives a positive-density set of degree-one primes yielding (9). Fix any one, outside the old exclusions.

Next we apply [the deep commutator calculation, Sections 4–5](../notes/2026-12-11-an-integral-square-at-eighty-nine-and-unbounded-orders-modulo-every-fixed-finitely-generated-group.md) with $t$ as the varying prime. We may include any fixed finitely generated multiplicative group $\Gamma$ with all conjugates, and require at the same time
$$
    t\equiv1\bmod M,\qquad \pi_t\equiv1\bmod s,\qquad
    \delta_t=1,\qquad \alpha_{A,t}\equiv-1\bmod p^h .           \tag{10}
$$
Here $h$ may be arbitrarily large. To check all conditions together, in Section 4 of that calculation enlarge the fixed field $L$ by the ray class field of modulus $3s$ over $K$ and $\mu_M$, taking the normal closure. Take the lift there called $\tau$ initially from inertia at $p$ with image $-1$ on the $p$-adic CM module. Its determinant one fixes the full cyclotomic data. It fixes the cubic field and the ray class field since both are unramified at $p$. The odd $p$-power used to obtain order prime to $p$ in the finite extension preserves these properties. The commutator belongs to the group over $L(A[p^h])$ and thus preserves the added data as well. Splitting in the ray class field gives the stated primary congruence. This proves (10) for the resulting Frobenius prescription.

More explicitly, for $c=v_p([L:K])$ the commutator gives a compact torus coordinate of valuation $2c$ for $h>2c$, and the multiplicative group has reduction $\Gamma_t\subset(\mathbf F_t^\times)^{p^h}$. The deep commutator calculation gives order $p^{h-e-2c}$ for the original prime product modulo these $p^h$-th powers, once $h>2e+4c$, with its fixed loss $e$. The extra common multiplier $d_1/d_0$ here costs at most its fixed $p$-valuation. Choose $h$ large enough to leave order divisible by $p^b$. The primes $t$ satisfying the prescription have positive density, and we may exclude $s$ and all fixed supports.

By (9) and (10), both $L_s$ and $M'_{st}\equiv-a_s(A)-\delta_s-\bar\delta_s\bmod p$ are units. Formula (1) therefore proves (2), even for the order of the projection to $\mathbf F_t^\times/\Gamma_t$. At the other prime (10) gives the polynomial identity
$$
       F_{st}^\varepsilon(X)\bmod s = F_s^\varepsilon(X)^{L_t} .
$$
In particular if $Z_s=1$, the $s$-component remains one while the order in (2) is arbitrarily large.

One may instead first choose $t$ satisfying (10) without its condition at $s$, then choose $s$ by (9) with the additional requirement $\pi_s\equiv1\bmod t$. Indeed $(t,3M)=1$ may be imposed, and the new ray condition at $t$ is disjoint from the old cyclotomic condition once $t$ avoids the fixed ramification set. To see this over $K$, the ray group of modulus $3t$ identifies with $(\mathcal O/t)^\times$ by primary generators, since the six units exhaust $(\mathcal O/3)^\times$ and $K$ has class number one. It is generated by the inertia groups at the two primes over $t$. The norm-one variation at $89$ is unchanged. This gives (8) at the factor carrying the unbounded orders, with the raising exponent a unit at $89$.

The two projections in (7) and (8) concern separate characteristics. If a progression excludes $s\equiv1\bmod89$ at its prime arguments, the $89$-part of (2) is entirely on the other prime, even when an entire polynomial quotient has transferred. Thus the squarefree extension of the table has a nontrivial symbol in every invertible split class, while transferring this conclusion to prime arguments still requires an additional argument.

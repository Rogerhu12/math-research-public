# R1831 — A weight-five contraction with an index bound independent of the inert conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-weight-five-contraction-with-an-index-bound-independent-of-the-inert-conductor.md)。以下保留全部证明正文。

# A weight-five contraction with an index bound independent of the inert conductor

Use $E:y^2=x^3+225$, $N=24300$, the [inert logarithm theta sums](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md) and their [finite Weil weights](../notes/2026-12-11-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md). Fix sufficiently large $p\equiv71\bmod120$ and use any prime
$$
                      q\equiv-1\bmod p,\qquad
                      q\equiv1\bmod4,\qquad q\equiv2\bmod3,
                      \qquad q\nmid N .
$$
These conditions give $(p/q)=-1$ by reciprocity. In particular $\sqrt p$ can serve as the nonsplit parameter at $q$.

Here is a scalar sum of weight five. Its **first nonzero reduced coefficient**, if there is one, occurs at an index at most
$$
                            \boxed{16N(p+1)}                         \tag{1}
$$
for every such $q$. Any such coefficient proves $\Sha(E/\mathbf Q)[p^\infty]=0$. In the proof the transformations at $q$ give a congruence under a group of level independent of $q$. We use a multiplicative norm to prove the bound, so no division by $q+1$ in characteristic $p$ is needed.

## The integral sum

Write $\Lambda_x,Q$ for the ternary lattice with form $\operatorname{Nrd}/p$ at the marked supersingular vertex $x$. Let $\nu(v)\in\mathbf Z/60$ be the scalar action of $v$ on the cyclic subgroup of order $60$ of the marking, and fix any odd multiplicative character $\eta$ modulo $60$, extended by zero on nonunits. For each line $L$ on the $q$-torsion let
$$
                       H_{x,L}(v)=P_{y_L}(g_L v g_L^{-1})
$$
be the lifted harmonic polynomial of the inert logarithm construction. These can be taken algebraic and integral at $p$ on the indicated lattices.

For $A\in V=\mathfrak{sl}_2(\mathbf F_q)$ write $A^2=d(A)I$. For $s\in\mathbf F_q$ define the local vector
$$
       \Psi(A,s)=
           \begin{cases}
              W_{s\sqrt p}(A), &s\ne0,\ d(A)=p s^2,\\
              0,&\text{otherwise},
           \end{cases}                                                \tag{2}
$$
using the nonsplit logarithm vector of the finite Weil calculation. Its values are in the quotient $W$ of the sum-zero permutation space by the constants. Simultaneous scaling of $A,s$ by the same nonzero scalar leaves this vector unchanged. Choose integral lifts to ordinary functions of the lines, constant under this simultaneous scaling. For instance use the matrix $A/s$ on the support, choose one logarithmic origin there, then lift its residues to integers. Write the lifts as $\widetilde\Psi_L$.

Put $\mathbf e(z)=\exp(2\pi i z)$ and form
$$
       G_\eta(\tau)=
          \sum_x\ \sum_{v\in\Lambda_x,\ n\in\mathbf Z}
           \eta(\nu(v))\, n
             \sum_L\widetilde\Psi_L(v\bmod q,n\bmod q)\,H_{x,L}(v)
                    \ \mathbf e\left(\frac{Q(v)+n^2}{q}\tau\right).   \tag{3}
$$
Use zero lifts off the support. All exponents are integral since $d(v)=-pQ(v)\bmod q$. The factor $n$ comes from the odd unary theta variable. The polynomial $nH_{x,L}(v)$ is harmonic of degree three on the orthogonal sum with the square line. The Fourier series is integral at the chosen prime above $p$.

If the original $p$-Selmer dimension is at least three, (3) reduces to zero coefficientwise. To check this fix $n$ and $B=Q(v)$ in the sum. For $\eta(\nu(v))\ne0$, the discriminant $-pB$ is a square unit at all the level primes. Indeed at odd level primes it is the square of the nonzero diagonal entry modulo that prime. At $2$ the formula $-pQ=u^2+4Nvw$ in local lattice coordinates gives $1\bmod8$ when $u$ is odd. For each chosen root at the level, $\eta(\nu(v))$ is constant since $v$ acts by $2\rho-1$ in the marking notation of the inert logarithm calculation. On the support of (2) the assigned square root of $-pB\bmod q$ is $n\sqrt p$. Thus the entire contraction at these fixed $n,B$ is a sum of the coefficients in that calculation with constant scalars. Terms at $p\mid B$ vanish individually. This proves the ordinary-primary implication.

## The fixed part of the level

Set $\Lambda_x^\flat=\ker\nu$ and let $\mathcal L=\Lambda_x^\flat\oplus\mathbf Z$ with form $Q(v)+n^2$. This is an even lattice in the Gram convention. Its level divides $M=16Np$. Indeed at $3,5$ the local ternary form is $-(u^2+Nvw)/p$, with $u$ now divisible by $3,5$ respectively. The level exponents there are unchanged since both exponents in $N$ are at least two. At $2$ the local form is $-(u^2+4Nvw)/p$ and $4\mid u$, giving level exponent at most six. At $p$ the level exponent is one by the radical calculation. The index of the new ternary lattice is $60$ by the local diagonal coordinates. The determinant of $\mathcal L$ is $64N^2p\cdot60^2$, hence is a nonsquare at $q$.

For the exponent in (3) use $q\mathcal L$ with the form divided by $q$. Its dual is $\mathcal L^\vee$. The finite discriminant module splits as the orthogonal sum of
$$
         \mathcal L/q\mathcal L,\qquad
                   q\mathcal L^\vee/q\mathcal L .
$$
The first part is the four-dimensional space over $\mathbf F_q$ with form $-d(A)/p+s^2$ in the additive character of denominator $q$. The second is the old discriminant module with form multiplied by $q$. The classes used on the second part come from $\Lambda_x/\Lambda_x^\flat$ in the ternary component and zero on the square line, with the inverse scaling by $q$ modulo this finite group. They are isotropic. Their support is stable under unit scalars and their weight $\eta$ changes by a character.

The vector of harmonic theta components has weight $4/2+3=5$ by Poisson summation. For the finite transformation law use [Scheithauer, *The Weil representation of* $\mathrm{SL}_2(\mathbf Z)$, Propositions 4.3–4.5](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf#page=13), with the dual convention if the signs of the Fourier exponent are reversed. In particular the representation factors through the level and on upper triangular matrices each isotropic class is permuted by a scalar with the common discriminant character. The preceding second part therefore transforms by a character under $\Gamma_0(M)$. This character is the same at every vertex. The discriminant character in even signature is given by the determinant square class and signature, common here, and the scalar action on $\eta$ is the same. At $q$, upper triangular action preserves (2) and its chosen lifts since the support is isotropic and the weights invariant under scaling. These facts give a characteristic-zero modular form (3) on $\Gamma_0(Mq)$ with finite character.

## The complete finite change at q

In this paragraph it suffices to work after reduction in characteristic $p$. The contraction with the line polynomial vector is well defined on $W$, by equation (5) of the inert logarithm note. If a weight at each fixed $s$ is a combination of the split shell vectors $E_t$, its global contraction is identically zero. Indeed one may group by $n$ and $Q(v)$ before using the split cancellation in Section 4 of the finite Weil calculation. This remains true at fractional exponents $(Q(v)+n^2)/q$. The space of such weight errors is preserved by the local Weil operations, since the split subspace is invariant in the ternary factor and the fourth variable transforms separately.

Take a nontrivial additive character $\psi$ of $\mathbf F_q$ with values in the residue field extension. The unnormalized four-dimensional Fourier kernel uses
$$
                  \psi\left(-\operatorname{tr}(AY)/p+2s m\right).
$$
Modulo the split errors, formula (3) in the finite Weil calculation with $\Delta=p\bmod q$ gives the coefficient on shell $d(Y)=p t^2$ with basis $W_{t\sqrt p}$ as
$$
          -q\sum_{s\in\mathbf F_q}
              \psi(2s m)\big(\psi(-2st)-\psi(2st)\big)
              =-q^2\big(\mathbf 1_{m=t}-\mathbf 1_{m=-t}\big).
$$
Thus the transform is $-q^2\Psi$ modulo those errors. The normalized Gaussian sum of the rank-four space is $-1$ by the nonsquare determinant, since four one-variable Gaussian factors give the determinant character after division by $q^2$. The Weil inversion operator has scalar $-q^{-2}$ on this Fourier transform, in either simultaneous sign convention. Hence inversion fixes the weight modulo the split errors. The additive phase operation fixes it by support on the zero cone. Together these give invariance modulo errors under the full local group.

It follows that for every $\gamma\in\Gamma_0(M)$ the Fourier expansion of $G_\eta|_5\gamma$ at infinity is integral at $p$ and reduces to the same series as $G_\eta$ up to a unit scalar. Indeed the old part involves just the upper triangular action, and in the $q$-part the only denominators are units at $p$. This explains why the finite calculation suffices without any unrestricted change of cusp at the study prime.

## The bound by a norm

Form the product of $G_\eta|_5\gamma$ over representatives for $\Gamma_0(Mq)\backslash\Gamma_0(M)$. There are $D=q+1$ factors. The product is modular at $\Gamma_0(M)$ of weight $5D$ with a finite character, and its expansion reduces to a unit times the $D$-th power of the original reduction. If the latter first has a nonzero coefficient at index $j$, the product has reduced order $Dj$. The usual Sturm bound, or the norm argument below, gives
$$
                Dj\ \le\ \frac{5D}{12}
                   [\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)].
$$

For detail one may first take a power killing the finite character. At the remaining cosets to full level all Fourier expansions have valuations bounded below because the harmonic theta transformation uses a fixed finite matrix on algebraic integral coefficient polynomials on the dual lattices, after clearing a fixed denominator. Scale each expansion by a constant so its reduction is nonzero and integral. The product of the scaled slashes is a constant times a full-level norm and has nonzero reduction by multiplication of power series in a common fractional parameter. Its reduced order is at least that of the original factor. At level one the integral triangular basis from $\Delta^j E_4^a E_6^b$, with $12j+4a+6b$ the weight and $b=0$ or $1$, bounds the reduced order by weight divided by twelve. Dividing by the power used to kill the character gives the displayed bound.

Finally $M=16Np$ and the level primes are $2,3,5,p$, so $5[\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)]/12=16N(p+1)$. Cancel $D$ as ordinary integers to obtain (1). This bound is on the contracted index. The positive ternary norms entering a coefficient can still be as large as $q$ times that index. We do not establish nonvanishing of the contraction at infinitely many study primes.
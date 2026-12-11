# R1819 — A joint residue obstruction for all four maps and linear degree on every division orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)。以下保留全部证明正文。

# A joint residue obstruction for all four maps and linear degree on every division orbit

Use [the fixed function and maps](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md), with $w=1/x^3$ on $E:y^2=x^3+225$. Put $B_E=B\circ w$ and write $\Delta_a H=H\circ[a]-H$ on $E$. Over the algebraic closure of $K$ or in every sufficiently large residue characteristic one has
$$
                 B_E\notin \sum_{i=1}^4\Delta_{a_i} k(E) .
                                                                    \tag{1}
$$
Here $k$ is the algebraically closed coefficient field. The same obstruction works simultaneously for **all** finite sums of differences for nonidentity products of the four maps, with arbitrary positive difference orders. In particular the use of rational functions of arbitrary degree on the curve itself cannot solve the global identity.

Nevertheless at every sifted conductor, $B$ is a sum of **second** differences over the integral division algebra by the automatic first-moment congruence. For order four the simultaneous moment obstruction remains. Whenever a fourth-difference solution exists on the orbit, even over a field, each choice of rational representatives $H_i\in k(w)$ regular on the orbit must satisfy
$$
          \sum_i (1+N a_i)^4\deg H_i \ \ge\ m-648,\qquad m=(q-1)/6.  \tag{2}
$$
For a single product $a$ replace the left side by $(1+Na)^4\deg H$. In this degree assertion the residue characteristic is also different from $q$. It applies in particular to every large study characteristic dividing the orbit order. No passage to a separable character decomposition at that characteristic is used.

## One functional with the original old character

Index the prime ideals of $K$ over $2,3,5,7$ by $\mathfrak l$. Choose a generator $\beta_{\mathfrak l}$ for each, taking the actual $a_i$ at its prime, and write $d_{\mathfrak l}=N\mathfrak l$, $r_{\mathfrak l}=v_{\mathfrak l}(90)$. Decompose the original primitive character $\epsilon$ into its local factors $\chi_{\mathfrak l}$, taking the trivial character at the two primes over seven. All these characters take values in the six roots of unity. Work on the subgroup of torsion of $E(k)$ supported on these primes. It is a direct sum of the local divisible torsion modules, each identified with $K_{\mathfrak l}/\mathcal O_{\mathfrak l}$ by a compatible basis. Choose these bases so that $T_1=\Omega/90$ has coordinate $1/\beta_{\mathfrak l}^{r_{\mathfrak l}}$ at the old primes. In good residue characteristic outside this support use the reductions of the same prime-to-characteristic modules. The identifications exist since the complex torsion is $\mathcal O_K$-free of rank one at each finite level and reduction preserves all the torsion in question.

For the prime of $a_i$ write
$$
            c_i=a_i\prod_{\mathfrak l\nmid (a_i)}
                                   \chi_{\mathfrak l}(a_i).
$$
Construct functions $W_{\mathfrak l}$ with unit action $\chi_{\mathfrak l}$ on the individual modules. For $r=r_{\mathfrak l}>0$ give every point of exact level $n<r$ value zero, including zero at level zero. At levels $n\ge r$ put
$$
      W_{\mathfrak l}(u/\beta_{\mathfrak l}^n)=h_n\chi_{\mathfrak l}(u),
                         \qquad u\in\mathcal O_{\mathfrak l}^{\times},
                         \quad h_r=1 .
$$
For a prime of $a_i$ take $h_{n+1}=c_i h_n/d_{\mathfrak l}$ for $n\ge r$. At the prime over five, unused by the four multipliers, take all higher values zero. When $r=0$ at a prime of $a_i$ put $W_{\mathfrak l}(0)=1$, assign the common value $(c_i-1)/(d_{\mathfrak l}-1)$ at level one and apply the same recurrence from level one onward.

For each prime of $a_i$ these definitions give
$$
              \sum_{a_i Q=P} W_{\mathfrak l}(Q)=c_i W_{\mathfrak l}(P)
$$
on its own module. For positive levels at least $r$ all $d_{\mathfrak l}$ lifts have the same character factor. At level $r-1$ when $r>1$ their sum is zero by primitivity on the last unit kernel. For $r=1$ over zero the sum over the nonzero lifts is zero by nontriviality, and the zero lift contributes zero. For $r=0$ the zero fiber is handled by the separately specified value at level one.

Let $W$ be the product of these functions on the indicated subgroup and zero on all other points. On the components away from $(a_i)$ the unique lift acts by $\chi_{\mathfrak l}(a_i)^{-1}$. A point outside the subgroup cannot have a lift inside it. Consequently
$$
             \sum_{[a_i]Q=P} W(Q)=a_i W(P),\qquad
                          W(T_b)=\epsilon(b)\quad (b\in U).          \tag{3}
$$
This identity holds in the coefficient field. Only fixed small primes are excluded for the denominators and the characters.

For an arbitrary rational function $G$ form
$$
                  \mathcal R(G)=\sum_P W(P)
                               \operatorname{Res}_P(G\,dz).
$$
This uses only finitely many terms even though $W$ has infinite support. For each $a_i$ the isogeny is étale, with $[a_i]^*dz=a_i\,dz$. Invariance of residues under a local isomorphism and (3) show that $\mathcal R(G\circ[a_i])=\mathcal R(G)$. The same holds for every product. But the simple polar terms in (1) of the fixed-function construction give
$$
                   \mathcal R(B_E)=
           \frac1{90}\sum_{b\in U}\epsilon(-b)\bar\epsilon(b)
                              =-\frac{|U|}{90}\ne0 .
$$
This proves (1) with arbitrary poles allowed on the right and retains the precise old character.

## Restriction to the finite algebras

On the rotation quotient the maps have degrees $Na_i$. For a rational representative of degree $h$ the pole degree after $j$ compositions is $(Na_i)^j h$. The pole divisor of the fourth difference is bounded above by the sum of the five pole divisors, even without binomial multiplicities. Bounding this sum by $(1+Na_i)^4 h$ suffices. By (1) the error after subtracting all four differences from $B$ is a nonzero rational function. It is regular and zero at the $m$ distinct points of the orbit, so its pole degree is at least $m$, giving (2). This also proves the single-product assertion.

For the integral second-difference statement apply the image identity of the fixed-function construction with $d=2$. At places dividing the orbit order the quotient modulo $z^2$ has only the augmentation and the first moment modulo $m$. These both vanish for $B$. At all other places the trace-kernel inverse there applies. Thus even unconditional solvability at the second order requires degrees tending at least linearly to infinity by the same proof with exponent two in (2). The residue functional distinguishes global identities from identities on the varying finite sets. It does not by itself force a failure at the fourth order on a finite set.

# R57.439. An exact conductor-25 certificate for independence in the second angular variable alone

Keep $K,F,M,G,\psi,b_F$ of R431. At the auxiliary prime 5 keep the **first** angular weight at zero. Vary only the $F$-character in the Katz interpolation. On each tame component reached by $b_F^t$ for $t\in\mathbf Z$, the four resulting functions for the genus labels $e\in G$ are linearly independent as analytic germs, over the completed coefficient field. This is independence in the transverse variable, which does not follow from independence along the diagonal.

We prove it by a 1200-class finite calculation on the weight-two Hamilton quaternion representation. All three tame components are included. The determinant tests below are exact finite-field certificates for algebraic numbers.

## 1. The pro-5 direction

Write $w^2=-30003$, and $\mathcal O_f=\mathbf Z+f\mathcal O_F$. The ring class number for $f=25$ is
$40\cdot25(1+1/5)=1200$ by R429 and inertness of 5. The exact sequence of ring class groups, on taking the inverse limit over powers of 5 and the pro-5 part, gives
$$
 0\to (\mathcal O_{F,5}^{\times}/\mathbf Z_5^\times)_{(5)}
 \longrightarrow \mathcal G\longrightarrow\mathrm{Cl}(F)_{(5)}\to0.
$$
Here the outer groups are $\mathbf Z_5$ by the local logarithm and $C_5$ by the class number. The prime over 19 dividing $\alpha=1564+w$ is nonprincipal, since the norm form represents no 19. As $N\alpha=19^5$ and $\alpha$ is not divisible by 19, its fifth power as an ideal is $(\alpha)$. Direct arithmetic modulo 25 gives
$$
      \alpha/\bar\alpha=7+22w,\qquad (\alpha/\bar\alpha)^6=1+5w
                           \quad\bmod25.
$$
Thus the principal local image of the fifth power generates the kernel (either reciprocity convention suffices). Therefore $\mathcal G\simeq\mathbf Z_5$ and its conductor-25 quotient is cyclic of order 25. All order-25 characters there have exact conductor 25, since the conductor-5 quotient has 5-part of order five.

The $5$-adic avatar of $b_F$ on ideals away from 5 has tame reduction of order dividing three. Indeed $\mathfrak a^{40}=(z)$ gives $z\bar z\equiv1\bmod5$ so $z/\bar z\equiv z^2$ in the order-six norm-one group. Its principal-unit part is nontrivial on $\mathcal G$, since on the prime just chosen $b_F=(\alpha/\bar\alpha)^8$. The avatar factors through the ring class tower since it kills rational ideals and on principal ideals is the fortieth power of the conjugate ratio, continuous modulo powers of 5. Pullback to $M$ by norm does not shrink the pro-5 quotient, since extension followed by norm is squaring.

For each tame character $\eta$ under consideration, write the four Katz series obtained by twisting the weight-zero Gaussian line with $\eta\tau_e$ and a variable character of $\mathcal G$, all $F$-factors pulled back by norm. They are power series on the open unit disk in the coordinate character-value on a generator minus one, by the bounded measure of Hida–Tilouine [Theorem II](https://www.numdam.org/article/ASENS_1993_4_26_2_189_0.pdf). The principal-unit angular exponent parametrizes a neighborhood of zero since its logarithm on a generator is nonzero. Thus any linear relation of the angular germs implies the corresponding identity of power series, which may be evaluated at the order-25 characters.

For a fixed such character $\nu$, the Katz row at first weight zero is proportional, with a common nonzero scalar, to the four primitive centers $L(E_1/F,\nu\eta\tau_e,1)$ in algebraic period normalization. Indeed the infinity type has $m_0=1,d=0$, the dyadic conductor is unchanged, and the two 5-local characters are the same across labels since 5 is inert in $F$ and its ideal is principal. The ramified local Gauss factors are nonzero and common. This applies equally if the convention inverts the finite characters. The base change identification is induction of the Gaussian CM line as in R423.

## 2. The quaternionic function

Let $\mathcal H$ be the Hurwitz order in the Hamilton algebra. Embed $F$ by sending $25w$ to the pure quaternion
$$
                     v_0=(1,2543,3505)
$$
in the $i,j,k$ coordinates. Its norm is $30003\cdot25^2$. The intersection with $\mathcal H$ is $\mathcal O_{25}$, since the first coordinate is one and all three are odd. Use the transfer of the weight-two form of $E_1$, spherical at the odd places, constant at infinity, invariant by $F_2^\times$ at 2 as in R428. The local invariant line exists also at weight two by the nonzero ground label 1 center in R428 and the same local criterion. At 2 the conductor exponent is 5, so the transfer is trivial on $1+\mathfrak P^4=1+4\mathcal H_2$, by the local conductor formula in K. Martin, [*The basis problem revisited*, pp. 8–9](https://arxiv.org/abs/1804.04234). The central character is trivial.

The resulting finite double quotient is
$$
       \mathcal H^\times\backslash\mathcal H_2^\times/
                 \mathcal O_{F,2}^\times(1+4\mathcal H_2).
$$
Indeed every right Hurwitz ideal is principal by norm Euclidean division (round to the nearest integer vector, using a half-integer vector in the equality case). This gives representatives at 2, and central ideles can be reduced to central units by a rational scalar. Before dividing on the left the sixteen right cosets identify with the conjugates of $v_0$ modulo $8\mathcal H_2$. To verify the stabilizer, use $t_0=(1+v_0)/2$ and write $\mathcal H_2=\mathcal O_{F,2}\oplus\mathcal O_{F,2}\Pi$ in the usual unramified presentation, $\Pi a=\bar a\Pi$. Commuting with $t_0$ modulo 4 requires the second coefficient to vanish modulo 4 since $t_0-\bar t_0$ is a unit. The cardinality is $192/12=16$ by reduction modulo 4.

In pure coordinates these residues are triples of odd numbers modulo 8 with the prescribed norm modulo 16 and prescribed product modulo 4. Indeed the norm condition follows by squaring. The product condition expresses equality of the residues of $(1+v)/2$ and $t_0$ in $\mathcal H_2/\mathfrak P$, since the norm of their difference is even exactly when an even number of coordinates differ modulo 4. Oddness follows from trace one and the Hurwitz lattice. The two conditions leave exactly sixteen triples by enumeration, so exhaust the cosets. The Hurwitz units act by cyclic permutation and an even number of sign changes. There are two orbits. One has all coordinates $\pm1\bmod8$, the other has exactly two coordinates $\pm3\bmod8$. The transferred function is nonconstant, since a constant would be in the trivial representation. It is therefore an affine function with nonzero slope of
$$
                  f(v)=1_{\text{all coordinates }\pm1\bmod8}.
$$
Any nontrivial character sum drops the constant.

## 3. Exact arithmetic on the ring classes

For an invertible ideal prime to 2 extend it to a right ideal $\beta\mathcal H$. The corresponding tuple in the period calculation is $\beta^{-1}v_0\beta$ up to Hurwitz conjugacy, since reducing the finite idele by $\beta^{-1}$ gives that representative at 2. This is unchanged up to conjugacy by changing the ideal in its class. The vector at 5 is the spherical vector with the chosen maximal order, whose torus intersection is $\mathcal O_{25,5}$. Thus the torus integral reduces with common volume to the sum over this ring class group.

The generators used below have norms $\ell=19,11,13,17$, with respective $r=2,1,1,3$ satisfying $r^2=-30003\cdot25^2\bmod\ell$. Use the ideals $(\ell,25w+r)$. To apply one generator at $v$, find an integral quaternion $q$ of norm $\ell$ with $(v-r)q\equiv0\bmod\ell$. Here and below a scalar in a quaternion expression acts on the real coordinate. In the split matrix algebra modulo $\ell$, the image of $v+r$ is the kernel of $v-r$. Thus $q\mathcal H$ equals the right ideal generated by $\ell,v+r$, since both have index $\ell^2$. Conjugating back by the current generator $\beta$ shows that $\beta q$ generates the right ideal after ideal multiplication. Hence the next tuple is $\bar q v q/\ell$, independently of the choice up to conjugacy.

Here is complete finite pseudocode. Quaternion products use $i^2=j^2=k^2=ijk=-1$. The function canon takes the lexicographic minimum over cyclic permutations and even sign changes. Each loop over integral quaternions need only try four coordinates from $-4$ through 4.

```text
L = [19,11,13,17]
R = [2,1,1,3]
V = [canon((1,2543,3505))]
E = [(0,0,0,0)]
A = (1,15,14,22)
B = (1,1,2,1)
M = [[1,1,1,1],[1,-1,-1,-1],[1,1,-1,1],[1,-1,1,-1]]
sign(z,e) = product(M[e,l]^z[l] for l in 0..3)
i = 0
while i < length(V):
    v = V[i]
    for l in 0..3:
        q = first integral quaternion of norm L[l] with (v-R[l])*q == 0 mod L[l]
        y = canon(conjugate(q)*v*q / L[l])
        z = E[i] + standard_basis_vector(l)
        if y not in V:
            append y to V and z to E
        j = index of y in V
        assert dot(A,z-E[j]) == 0 mod 25
        assert dot(B,z-E[j]) == 0 mod 3
        for e in 0..3:
            assert sign(z,e) == sign(E[j],e)
    i = i+1
assert length(V) == 1200 and sum(f(v) for v in V) == 292
for d in 0..2:
    for t in 1..4:
        for e in 0..3:
            for b in [1,-1]:
                S[b] = 0
                for j in 0..1199:
                    k = 3*t*dot(A,E[j]) + 25*d*dot(B,E[j])
                    S[b] += f(V[j])*sign(E[j],e)*5^((b*k) mod 75) mod 151
            W[t,e] = S[1]*S[-1] mod 151
    output W, det(W) mod 151
```

The 1200 distinct encountered triples up to conjugation certify that the generated classes exhaust the group and that the state map on it is bijective, since distinct states require distinct classes. The edge checks therefore certify additive characters with logs $A,B$ modulo 25 and 3 respectively, each surjective by its first value. The matrix $M$ in the pseudocode is just the Legendre symbol table $(e/\ell)$ with labels $1,73,137,10001$. The tame character of §1 is among the three powers of $B$, since the 3-part of the class number is exactly three and the tame reduction factors already through conductor 5. Each $t=1,2,3,4$ gives a primitive order-25 character on the 5-primary part. Reduction of a primitive 75th root to 5 modulo 151 is valid since $5^{75}=1,\ 5^{15}=59,\ 5^{25}=118\bmod151$.

For $d=0,1,2$, respectively, the outputs are
$$
 \begin{pmatrix}
 74&85&116&9\\42&50&49&55\\69&20&10&76\\37&55&32&97
 \end{pmatrix},\quad
 \begin{pmatrix}
 9&50&85&64\\59&25&84&8\\44&2&74&81\\124&81&86&74
 \end{pmatrix},\quad
 \begin{pmatrix}
 68&25&18&37\\80&5&148&103\\125&116&90&80\\86&121&90&105
 \end{pmatrix},
$$
with determinants $76,69,53\bmod151$. Every entry is nonzero as well.

## 4. From the finite sums to the asserted rank

Apply the Waldspurger identity in Cai–Shu–Tian [§2A (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), as in R428, to the vector of §2 and its conjugate. The character at 2 is trivial and the one at infinity is trivial. At 5 the four labels do not change the local character within any row. At primes dividing 30003 the finite character of order dividing 75 is unramified and trivial on the ramified uniformizer since its square is rational modulo units. In particular the normalized local computations of R428 are unchanged there. All other good normalized factors are one. The calculated nonzero period at every entry guarantees that the local projections are nonzero, so no division by a possibly zero test factor is needed. It follows that the matrix of primitive complex centers has the same rank as the period products: within each row the multiplier is common and nonzero. The reduction certifies rank four in characteristic zero since the products are cyclotomic integers. The algebraic ratios within each row therefore give the same rank in the 5-adic embedding. By §1 this proves the asserted independence. Inverting the characters only complex conjugates the individual sums and leaves the products unchanged.

The finite computation certifies an auxiliary interpolation rank. It makes no finiteness assertion for the original 5-primary groups or for an unbounded set of study primes.

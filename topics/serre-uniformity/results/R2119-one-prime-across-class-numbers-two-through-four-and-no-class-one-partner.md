# One prime across class numbers two through four, with no class-one partner

**Proved.** For any non-CM $E/\mathbf Q$ consider *all* its exceptional primes $p>37$ and their actual Cartan quadratic quotients. At most one such prime has quotient of ordinary class number $2,3$ or $4$ collectively. If one does, **every other exceptional prime has quotient class number at least five**. The one prime must be in
$$
                      \{41,43,47,53,59,71,83,107\}.
$$
Its normalizer depth equals one and some pole order is divisible by it exactly once. No existence claim is made. In particular for integral $j$, only class number one or at least five remains.

Use the [class-two exclusion](R2119-the-order-of-a-split-prime-above-two-or-three-in-any-actual-cartan-quotient-field.md), the [class-three theorem, §§2 and 4](R2119-at-most-one-class-number-three-quotient-prime-on-the-same-original-curve.md), and the [seven class-four pairs and their ramified signs](R2119-common-ramified-signs-and-the-seven-class-number-four-candidates-at-depth-one.md). The depth and individual prime conclusions, the uniqueness for class three, and the exclusion of class one alongside class three are already proved there. It remains to compare any class-four row $(D,p)$ with every other prime of class number at most four. Here $D$ is the positive discriminant magnitude.

## Two local comparisons

At the probes $5\le q\le31$ below there is no true pole, since any exceptional prime forces poles to be $\pm1$ modulo that prime. Take a single degree-one Frobenius lift on a totally ramified good model. Its trace $a$ is an integer with $|a|\le2\sqrt q<37$. If one field is unramified inert there, then $a=0$ by the exterior coset at its coefficient prime. So a split row forcing $a\ne0$ excludes any such inert partner.

Here are the split probes used for class four. Let $d$ be the positive squarefree radicand magnitude, $\beta=x+\sqrt{-d}$ of norm $mq$, $\alpha=\beta^2/m$, $t=\operatorname{Tr}\alpha$, and $\epsilon_m$ the ramified sign. All entries use $D=4d$.
$$
\begin{array}{c|r|r|r|r|r|r}
 D&p&q&m&x&t&\epsilon_m\\ \hline
168&47&13&6&6&-2&+1\\
168&47&17&3&3&-22&+1\\
168&47&29&2&4&-26&+1\\
228&71&11&6&3&-16&-1\\
372&83&29&6&9&-4&-1\\
532&59&13&14&7&-12&-1\\
708&47,83&31&6&3&-56&-1
\end{array}
$$
Each row forces $a\ne0$. In fact if $a=0$ then the actual eigenvalue squares to $-q$ and (1) of the class-four theorem yields $(\alpha/q)^6=\epsilon_m$ modulo $p$. Thus for the positive sign $t/q$ must be one of $\pm1,\pm2$, which fails directly in the first three rows. For the negative sign $t/q$ must be zero or have square three. The next three residues are $5,-3,-10$, respectively, failing that test. The last row already has $|a|\in\{4,7,11\}$ or $\{1,2\}$ by that theorem.

At two use [R2097, §1](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md). The class-four rows fall into three mutually exclusive sets on a given curve:
$$
           \{168\},\qquad\{228,708\},\qquad\{372,532,1012\}.
$$
The first has cyclic geometric inertia of order four, and the other two have quaternion inertia of order eight. This is one geometric inertia group for the curve, acting faithfully on the residual spaces for all primes under consideration. With quaternion inertia, *every* other quotient must ramify at two, as otherwise the whole nonabelian inertia would lie in its Cartan. For ramified two and quaternion inertia the local quadratic field is fixed by the original $j$ via R2097 (3). The two quaternion groups of rows have $d\equiv1$ and $5\bmod8$, respectively, giving distinct local squareclasses.

## All partners of the seven rows

For a second class-four prime of the same field use the seven-pair theorem, including its common trace at 31 for $D=708$. In the second set above, 11 is inert for 708 and the row for 228 forces a nonzero trace. In the third set, 29 is inert for both 532 and 1012, excluding each alongside 372. Finally 13 is inert for 1012, excluding it alongside 532.

For class one take the nine discriminant magnitudes $3,4,7,8,11,19,43,67,163$ of the class-three theorem §4. A quaternion row can only meet a ramified dyadic class-one row with odd radicand, hence $4$; its local squareclass then requires $D=228$ or $708$. But 11 and 31 respectively are inert in $\mathbf Q(i)$. For $D=168$, the probes $13,17,29$ above suffice: 13 is inert for $7,8,11,19,67,163$, 17 is inert for $3$, and 29 is inert for $43$. The remaining $4$ has quaternion inertia by R2097, excluded by cyclic inertia.

For class three all surviving fields in §2 of the cited theorem are unramified at two. Thus only $D=168$, $p=47$ can meet them. Denote the class-three discriminant magnitude by $D'$. The following nonzero traces forced by §4 of the class-three theorem contradict inertness in $\mathbf Q(\sqrt{-42})$:
$$
\begin{array}{c|l}
 q &D'\\ \hline
5&331,379,499\\
11&139,283,547\\
19&907
\end{array}
$$
For $D'=643$ use 13 in the opposite direction: it is inert there, whereas the 168 row forces nonzero trace. For $D'=883$ the coefficient is 41 or 47. It cannot be the same coefficient 47 with a different actual field. And 41 is impossible since the order-four geometric inertia at two lies in its Cartan by unramifiedness of the quotient, and would have to lie in the norm-one subgroup of order $41+1=42$. This exhausts the partners. Larger class numbers remain unrestricted by this comparison.

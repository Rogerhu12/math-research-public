# A rank conflict between two prescribed residue classes of primitive angles

**Theorem (proved).** Put $N=p+1$, $L=2^{v_2(N)}$, $\Gamma=(\mathbf Z/N)^\times$. Suppose that each $a\in\Gamma$ has a set $\mathcal F(a)$ of $t\ge1$ systems and that for every $c\in\Gamma$ a permutation of the systems carries $\mathcal F(a)$ to $\mathcal F(ca)$ simultaneously for every $a$. These permutations need not be chosen compatibly. Suppose a pairing matrix indexed by two copies of $\Gamma$ factors over a field of characteristic zero as a sum of rank-one terms, each supported on $A_F\times A_F$ for a system $F$, where
$$
                     A_F=\{a:F\in\mathcal F(a)\}.
$$
Use one term per system, allowing zero terms. Let $B\mid L$ be a power of two with $B>4t^2$. Then for some odd $v\not\equiv\pm1\bmod B$, the block $a\equiv1,\ b\equiv v\bmod B$ has rank at most
$$
                                  tNB/L.                             \tag{1}
$$
This holds also after reducing integral entries of the whole block at any place, even if its rank-one factors are not integral there.

For the lower bound take any $d\mid N$ divisible by $B$ and prime to three, $g=N/d$, $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Take a generator of the character group of the order-$d$ quotient of $T$, viewed as a character $\kappa$ over $\overline{\mathbf F}_3$. Let $h$ be a projectivity outside the normalizer of $T$. Identify projective directions $x$ with elements of $T$ by multiplication on a fixed direction. For any nonzero weights $w(x)$ the matrix
$$
             M_{a,b}=\sum_x w(x)\kappa^a(x)\kappa^b(hx)               \tag{2}
$$
has rank on **each** block with prescribed odd residues modulo $B$ at least
$$
                  \frac{N}{(gB\,2^{\omega(d)})^2}-2.                 \tag{3}
$$
The conclusion is unchanged by inversion of either character and nonzero row and column scalings. Thus when the reductions of all the blocks $1,v$ with $v\not\equiv\pm1$ have this form, (1) and (3) must be compatible.

## 1. Counting common systems

For a system that occurs, let $H_F$ be the multiplicative stabilizer of $A_F$ in $\Gamma$. Call $F$ small if $|H_F|<L/B$. Then the image of $H_F$ modulo $B$ lies in $\{1,-1\}$. Indeed if a unit differs from both signs there, choose its sign making it $1\bmod4$. The valuation $s$ of the difference from one then lies between two and $\log_2 B-1$. Successive squaring raises this valuation by exactly one each time. Its order modulo $L$ is at least $L/B$, as is the order before the choice of sign since the component $1\bmod4$ already has this order. This proves the claim, including the vacuous case $L=B$.

For each $F$ with $1\in A_F$, all the distinct translates $a^{-1}A_F$ for $a\in A_F$ occur as sets of systems' angles containing one. There are at most $t$ such sets. Thus each $A_F$ is a union of at most $t$ cosets of $H_F$. A small system occurring at one can share one with at most $2t$ distinct residue classes modulo $B$. The union for all small systems there occupies at most $2t^2$ classes before adjoining their negatives. To ensure the two signs are excluded, count the **two signs of each projected coset** in this same upper bound. If there are any small systems at one, the two signs of one have already been counted. If there are none, simply exclude these two residues. As $\varphi(B)>2t^2$, a residue $v$ outside the listed classes exists. By simultaneous translation, a small system meeting the two blocks would give a small system at one and at an exponent with residue $v$, impossible.

Every remaining system occurs at least $L/B$ times, while the sum of all incidences is $t\varphi(N)$. At most $tNB/L$ remain, proving (1). Vanishing of the larger minors persists on reduction.

## 2. Detecting each block in the residue field

Project $(x,hx)$ to the product of two copies of $T/\ker\kappa$ and add $w(x)$ at the resulting place in a matrix. Its double transform gives (2). The exponents obtained from $\Gamma$ fill the primitive characters on the quotient, including every prescribed odd residue modulo $B$ since $B\mid d$.

On each side convolve by the unnormalized character projector on the subgroup of order $B$ selecting the required restriction, and apply a difference by one element of order $q$ for each **odd** prime $q\mid d$. The Fourier multiplier is nonzero exactly on primitive characters of the prescribed residue, because characteristic three is prime to $d$. The resulting shifts are distinct, numbering at most $S=B\,2^{\omega(d)}$ on either side, with identity coefficient one. The rank of this matrix equals that of the requested block by invertibility of both Fourier transforms on the quotient.

At the projected unshifted position of $x$ there can be a different contribution only through equations
$$
                          y=r x,\qquad h y=s h x
$$
for at most $(gS)^2$ pairs $r,s\in T$ lifting the inverse shifts. Unless $r=s=1$ this allows at most two $x$, since the projectivities $hr$ and $sh$ are distinct. Indeed a nonidentity multiplication has as its geometric fixed points the two conjugate eigenlines defining the torus. Equality would identify the unordered eigenline pairs and force $h$ into the normalizer. For $r=s=1$ there is only the original term. Thus at least $N-2(gS)^2$ input directions give nonzero entries in their original positions. Each row accounts for at most $g$ such directions. On the other hand, each column has support of size at most $gS^2$, since the second shift leaves at most $gS$ choices of the input direction and each has at most $S$ first shifts. A column basis must cover all nonzero rows. Dividing the two bounds gives (3).

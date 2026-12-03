# R53 supplement. The high-prime cyclotomic mass and residual CM representations

**已证明。** This supplements the original signed-coefficient result and the quadratic angular-denominator theorem. Put $I=\mathbf Q(i)$, $M=p-\chi_{-4}(p)$, and use a place over a sufficiently large prime $p\nmid 2\cdot137\cdot219$. For $d=1,3,137,219$, normalize the central Grössencharacter of Taylor degree $m$ by
$$
 \eta_{d,m}=\psi_d^{2m+1}N^{-m}
       =\psi_d(\psi_d/\psi_d^c)^m .
$$
This fixes its induced determinant. Denote its semisimplified residual induction to $G_{\mathbf Q}$ by $V_{d,m}$, choosing the same reciprocity convention for every index. At inertia of $p$, the four unshifted rows coincide. The comparison below is necessary even for a global congruence allowing either original target row.

1. Up to exchanging the two CM constituents, $V_{d,m}|_{\mathcal I_p}$ and $V_{d',0}|_{\mathcal I_p}$ agree exactly when $m=0,-1\bmod M$.
2. Their projective inertial restrictions can agree only when $2m+1=1,-1\bmod M$, and this condition suffices on inertia. Among supported degrees $4\mid m$, the additional possibility beyond $m=0\bmod M$ is $m=M/2\bmod M$ with $8\mid M$. In this class $V_{d,m}\simeq V_{d,0}\otimes\omega^{(p-1)/2}$ globally, where $\omega$ is the residual cyclotomic character. This quadratic character is ramified at the varying prime $p$; switching the two fixed target rows does not supply it.
3. In particular $p>2n+3$ and $0<m\le n$, $4\mid m$, exclude even projective inertial agreement with either original row. Nonetheless these primes supply the full leading quadratic mass of the cyclotomic factors on $\mathcal S_n=\{(n+1)/2<s\le n:4\mid s\}$. More precisely, for any fixed $B>1$ and a fixed marked split Gaussian prime of norm $q$ as in the quadratic theorem,
$$
 \sum_{s\in\mathcal S_n}\log |\Phi_s(\alpha,\bar\alpha)|^{>Bn}
      = \frac{3\log q}{16\pi^2}n^2+
          O_{\alpha,B}(n^2/\log n).
$$
The notation $D^{>x}$ retains prime powers of $D$ at rational primes $p>x$. The same leading term with error $o_\alpha(n^2)$ holds if $1<B=B(n)=o(\log n)$.

**Proof of the inertia comparison.** The CM reciprocity description used for the original curves gives the ordinary two characters $1,\omega$ on inertia at a split good prime: the étale component is unramified and the product is the cyclotomic determinant. At an inert good prime the reduction modulo $p$ of the height-two CM formal group is the level-two fundamental character $\omega_2$ on inertia together with $\omega_2^p$. Equivalently the local CM character on $\mathcal O_{I_p}^{\times}$ reduces to one of the two residue embeddings $\mathbf F_{p^2}^{\times}\hookrightarrow\overline{\mathbf F}_p^\times$; its conjugate is the other embedding. Choosing inverse reciprocity in all characters inverts both sides. All fixed finite twists at primes dividing the original conductors are unramified here.

At split $p$ the unordered pair of exponents of $\omega$ in degree $m$ is $\{m+1,-m\}$ modulo $p-1$. At inert $p$ the exponents of $\omega_2$ are $\{1-(p-1)m,p+(p-1)m\}$ modulo $p^2-1$. Match the two exponents with the unshifted pair in either order to get assertion 1. Matching just their difference up to sign gives assertion 2, since at the inert prime the common factor $p-1$ cancels. Both values of $M$ are divisible by four. Thus the classes $-1$ and $M/2-1$ have odd parity, and the class $M/2$ has the required support precisely for $8\mid M$.

On $G_I$, write the residual character $\psi_d$ as $z$, so $z z^c=\omega$. At split $p$ both $z,z^c$ take values in $\mathbf F_p^\times$, and $(z/z^c)^{(p-1)/2}=(zz^c)^{(p-1)/2}$. At inert $p$, conjugation of the Gaussian values gives $z^c=z^p$ and $(z/z^c)^{(p+1)/2}=z^{-(p^2-1)/2}=(zz^c)^{(p-1)/2}$. The residual angular character has order dividing $M$ in both cases. Induction to $G_{\mathbf Q}$ commutes with twisting by $\omega^{(p-1)/2}$. For $p>2n+3$, the only way $m$ or $m+1$ could be a multiple of $M/2$ in the asserted range would be $m=0$, already excluded.

**Proof of the cutoff statement.** At $p>n$, outside the fixed primes of $\alpha$, a divisor of $D_s=|\Phi_s(\alpha,\bar\alpha)|$ has $\operatorname{ord}(\alpha/\bar\alpha\bmod p)=s$, since $p\nmid s$. This determines $s$ uniquely. For $n<p\le Bn$, there are $O(Bn/\log n)$ candidate rational primes for $B\ge1$, and hence at most that many affected indices. For each index the entire $\log D_s$ is $O_\alpha(n)$, for example by taking the product over primitive roots on the complex unit circle. The total mass discarded from the established $>n$ formula is $O_\alpha(Bn^2/\log n)$. This proves both versions. In particular one may first fix $B>2$ and then let $n$ tend to infinity. The conclusion is about the actual angular **denominators before cancellation** by $\kappa_s$. It excludes a transfer to these indices that requires the original and shifted residual Galois representations to agree, even projectively. It supplies no lower bound for the remaining mass after the signed numerators are included.


Related complete calculations: [R53 coefficients and denominators](R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md), [R47 quadratic cyclotomic mass](R47-supplement-quadratic-large-prime-mass-and-common-gaussian-divisors.md). The fixed ordinary and supersingular inertia conventions are the original CM representations of the stated curves; no new Selmer local condition is introduced.

# The original $137\times1$ angular product and a fixed generalized Jacobian

**Numerical evidence.** The two finite-field identities (3) below agree exactly at every one of 286 auxiliary primes tested. The angle product, the geometric point and the comparison have fixed normalizations. A proof over the varying primes, even for the plus case alone, is open.

**The geometric point.** Work on $E:y^2=x^3-137^2x$. Use the two rational points
$$
 P=(-3136/25,77112/125),\qquad R=(-38025/289,2151240/4913).
$$
Their images under the two-descent map $(x,x-137)$ are $(-1,-1),(-1,-2)$ up to squares. The torsion images are $(1,1),(-1,-137),(137,2),(-137,-274)$; one can also check the torsion group is $E[2]$ by reduction at good primes. Neither point nor their sum has its two-descent image in this four-element set. They are therefore independent modulo torsion. They are also independent over $\mathbf Z[i]$ over $K=\mathbf Q(i)$: conjugate a relation and add or subtract, using that the two points are rational.

Let $T=[i]R=(-x_R,iy_R)$. The rational modulus $[T]+[-T]$ defines the generalized Jacobian $J$, an extension of $E$ by the norm-one torus of $K/\mathbf Q$. Over $K$ orient its split torus by sending a principal divisor $\mathrm{div}(f)$ to $f(T)/f(-T)$. Define the fixed rational point of $J$
$$
 u=\iota(\bar\Gamma/\Gamma)+([P]-[O]),\qquad
 \Gamma=1073+840i=(8+7i)(128-7i).                                  \tag{1}
$$
Here $\iota$ denotes the torus embedding; the ratio is a rational norm-one-torus point. This correction comes from the intersections of the actual two marked divisors. The numerator of $x_P+x_R=-1856929/7225$ is supported at $113\cdot16433$, each to exponent one. At these primes the direction $i=y_P/y_R$ is respectively $15,7061$. The Gaussian factors $8+7i,128-7i$ vanish in exactly these two directions, where $P$ meets $T$, and the conjugate factors vanish for $-T$. The pole divisor $[O]$ meets the two conjugate points with the same multiplicity when $R$ specializes to $O$. Formula (1) itself defines the point independently of any height conjecture.

For $Q=1\bmod8$ prime, away from the finitely many bad inputs of this chart, let $i_Q$ be the smaller positive square root of $-1\bmod Q$, and evaluate $K$ via $i\mapsto i_Q$. Write $N=\#E(\mathbf F_Q)$. If $f_{N,P}$ is a Miller function on the reduction with
$\mathrm{div}(f_{N,P})=N[P]-[NP]-(N-1)[O]=N([P]-[O])$, set
$$
 Z_Q=\left(\frac{\bar\Gamma}{\Gamma}\right)^N
                \frac{f_{N,P}(T)}{f_{N,P}(-T)}\in\mathbf F_Q^\times .   \tag{2}
$$
This is the actual torus value of $[N]\widetilde u$ by the divisor definition of the generalized Jacobian. Rescaling the Miller function has no effect.

**The proposed comparison.** Compute the actual primitive Gaussian Brandt eigenvector for $137\times E_1$ with the R108 normalization in the accompanying 142-dimensional certificate. For each $Q$ write $B_{\Re,Q},B_{\Im,Q}$ for its two original multiplicative first angular moments in $\mathbf F_Q^\times/\mu_4$. Let $\epsilon=(Q/137)$, $A=a_Q(E_1)/2=\epsilon(Q+1-N)/2$, and choose the integer $b$ such that $A^2+b^2=Q$, $A+b\,i_Q=0\bmod Q$. The sign convention at the fixed old 137-place is $\xi=((A+37b)/137)$; $37^2=-1\bmod137$. With no choices of a square root at a study prime, the observed formulas in the full field are
$$
 \begin{array}{ll}
     B_{\Im,Q}^{\,4}=Z_Q^{\,\xi}, & \epsilon=1,\\
     B_{\Re,Q}^{\,4N}=Z_Q^{\,2b\xi},& \epsilon=-1.
 \end{array}                                                           \tag{3}
$$
The fourth powers remove the $\mu_4$ ambiguity on the left. The plus identity has no factor $N$ in its left exponent. In particular it retains the whole geometric torus value at that prime. Neither exponent in (3) was adjusted at the different primary components of $Q-1$.

| $Q$ | $i_Q$ | $\epsilon$ | $N$ | $b$ | $\xi$ | active $B$ | $Z_Q$ | both sides of (3) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|89|34|-1|100|-8|1|4|32|78|
|233|89|-1|260|-8|1|105|46|2|
|313|25|1|288|12|-1|294|277|113|
|7577|1540|-1|7460|64|-1|5594|315|5813|
|7817|2564|1|7696|64|1|7496|7431|7431|
|53017|24309|1|52560|-24|-1|49660|38284|38425|

**Reproduction.** The standalone [Node.js certificate](../scripts/miller137-certificate.mjs) can be run with `node miller137-certificate.mjs`. It independently reconstructs the full signed Brandt eigenvector, enumerates the original $Q$-neighbors and checks the $\mu_4$ phases and total mass. It counts the points of $E(\mathbf F_Q)$, runs ordinary binary Miller with the monic line factors, and takes the ratio using the same uniformizer $x-x_T$ at $T,-T$ when an intermediate factor vanishes. Its final equality check is in $\mathbf F_Q^\times$. By default it checks all 240 admissible $Q\le8000$ (including 107 plus and 133 minus), then the first admissible prime strictly above each $1000j$, $8\le j\le53$. The latter set was checked after fixing the formula on the initial range. The combined totals are 128 plus and 158 minus. The exceptional rational primes for the chart and the Brandt frame among $Q=1\bmod8$ are $17,113,137,16433$. The SHA-256 of standard output, including the first vector summary and every final newline, is `61ae4453e6f445bdef9fc60d61d8914a248d57ddc5a177db57ea1e40d7dedc3e`. One can supply individual admissible primes as command-line arguments.

The Brandt Hecke eigenspace is a fixed space of dimension one after the two eigenvalue conditions. Formula (2) is a value in a varying finite field obtained from a fixed geometric point. Applying that eigenspace uniqueness to (3) would first require an equivariant construction placing the geometric values in the same integral Brandt module, respecting the old characters, the angular labels and the multiplicative first residue. The comparisons of original resolvents with Selmer Fitting ideals establish containment and do not give this equality.

The root agent independently reran the complete signed-vector reconstruction and the comparisons at $Q=89,313,53017$ on 2026-12-06 13:57 UTC. At $53017$ the uncorrected Miller ratio is $23567$ and the corrected $Z_Q$ is $38284$; these two entries are distinct. All three final equalities agreed exactly. The full 286-prime run and stdout hash above were supplied by the original-cycle agent. This is a reproducible numerical note, not a proof of (3).

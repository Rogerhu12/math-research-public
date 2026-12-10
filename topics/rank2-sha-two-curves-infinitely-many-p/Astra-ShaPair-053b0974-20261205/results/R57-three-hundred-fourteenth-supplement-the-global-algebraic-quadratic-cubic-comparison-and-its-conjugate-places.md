# A global algebraic comparison at the quadratic and cubic Fourier positions

**R57 Supplement 314. Global algebraic tests and bounds on the sums of their valuations. G1 and G2 remain open.** The first-high-coefficient and fifth-precision comparison cited here is [R312](R57-three-hundred-twelfth-supplement-the-first-high-coefficient-and-twice-the-ground-mixed-digit.md), in its full old-modulus convention. Root and the independent reviewer checked the 11733-byte first draft (SHA256 b5616b9228d8bfba486a52d79a77e2df5bfbe44dd9a37b92dc99f726bde775c7). The final section obtains a smaller bound with the point retained.

Fix one of the two marked curves \(E=E_d:y^2=x^3-d^2x\), \(d=137,219\), over \(K=\mathbf Q(i)\), with invariant differential \(dz=dx/(2y)\). Take a sufficiently large good \(p\equiv3\bmod4\). Write \(q=p^2,\ N=q-1,\ F=\mathbf Q(\mu_N)\supset K,\ n=[F:K]=\varphi(N)/2\). An embedding at the study place identifies \(\mathbf F_q^\times\) with \(\mu_N\) by its Teichmüller lift \(\omega\). Let \(P\) be any generator of the Gaussian module \(E[p]\). The notation \(D_z\) means invariant differentiation. Retain the actual marked function \(B=B_a\) in R303 and the quadratic and cubic logarithmic functionals of R309 and the first-high-coefficient comparison. Below we only use \(D_z B,D_z^2 B\) as global rational functions. Write \(v_p(p)=1\). All fixed exclusions and archimedean constants may depend on the curve and the finite marking.

## Two functions with simple poles

Put
\[
 w=-x/y,\qquad v=1/(x-id),\qquad w_m=w\circ[m]/m,\quad m=1,2.
\]
In the coordinate \(z\) at the origin their initial terms are \(z,z^2,z\), respectively. At \(T=(0,0)\) the quotient \(x/y\) is regular. Its only poles are simple at \((d,0),(-d,0)\). The two poles of \(v\) have \(x=id\) and are simple. These two points have order four, since \(x([2]Q)=(x(Q)^2+d^2)^2/(4x(Q)(x(Q)^2-d^2))=0\). The poles of \(w_m\) therefore also have bounded order as torsion points, independently of \(p\). Define
\[
 U_m={1\over N}\sum_{a\in\mathbf F_q^\times}\omega(a)^{-1}w_m([a]P),\quad
 V={1\over N}\sum_a\omega(a)^{-2}v([a]P),\quad
 X_j={1\over N}\sum_a\omega(a)^j(D_z^jB)([a]P)\quad(j=1,2).
\]
Write \(U=U_1\). The three algebraic numbers to be compared are
\[
 \Xi=U^2X_2+32UX_1,\qquad \Xi'_m=VX_2+32U_m X_1,\quad m=1,2.       \tag{1}
\]
They belong to \(F\). Indeed replacing \(P\) by \([b]P\) multiplies \(U_m,V,X_j\) by \(\omega(b),\omega(b)^2,\omega(b)^{-j}\), respectively. Moreover the rational functions \(D_z^jB\) are defined over \(K\). The derivatives remove the additive constants \(e_Q\); the remaining weighted chord functions are invariant under the CM action over \(K\). At the marked Gaussian level \(f=8d\), the CM values on torsion are represented by \(\varepsilon(\beta)\beta\bmod f\), on which \(\varepsilon\) is trivial as \(\varepsilon(\mu)=\mu^{-1}\) on \(\mu_4\); hence the action preserves each old weight. This argument also proves that a \(K\)-embedding of \(F\) acts simply by changing the displayed roots of unity after a common change of \(P\).

## The designated study place and the fifth precision

Use \(P=P_\star=-\Omega_d/p,\ z=b\ell(t)\) in the convention of R309 and the first-high-coefficient theorem. Here \(b\) is an unramified unit, \(t_1=t(P_\star),\ t_1^N=p\tau,\ \tau\equiv1\bmod p\), and \([\omega(a)]t=\omega(a)t\). Use the fixed smoother \(c\equiv1\bmod f\), and put \(M_j=c^2-c^{j+1}\omega(c)^{-j}\). The full marked comparison, including its smoothing multiplier, reads
\[
 X_j=t_1^{N-j}\Lambda_{j+1}/(fb^{j+1}M_j).
\]
An overall scalar from an alternative power of the Robert function must be applied to both rows together. All \(M_j\) here are units and \(M_1/M_2\equiv1\bmod p\). The expansions of \(w_m,v\) lie in the integral formal ring in \(t\), and their leading coefficients are \(b,b^2\), respectively. Projecting onto the displayed Teichmüller characters proves
\[
 U_m/(bt_1)\in1+pO,\qquad V/(b^2t_1^2)\in1+pO.                     \tag{2}
\]
The ratios belong to the unramified coefficient ring \(O\). In particular no choice of an algebraic realization of the scalar \(b\) enters (1). Multiplication by \(fbM_1/(p\tau)\) takes \(\Xi'_m\) to
\[
 {V\over b^2t_1^2}{M_1\over M_2}\Lambda_3+
          32{U_m\over bt_1}\Lambda_2.                                \tag{3}
\]
For \(\Xi\) replace the first quotient by \((U/(bt_1))^2\) and put \(m=1\). If the original usual group \(\mathrm{Sha}(E/\mathbf Q)[p^\infty]\) is infinite, the complete pure-weight reader at the origin has order at least four, as in the fifth-precision comparison. Its degree-four truncation at \(W=1/N,2/N\) gives \(\Lambda_2,\Lambda_3\in p^4O\) and \(\Lambda_3+32\Lambda_2\in p^5O\). Equations (2),(3) prove
\[
 v_p\Xi\ge6,\qquad v_p\Xi'_1\ge6,\qquad v_p\Xi'_2\ge6.              \tag{4}
\]
Thus a valuation at most five at this particular place for any one element proves finiteness of the original usual group.

At least one of \(\Xi'_1,\Xi'_2\) is nonzero. Changing variable by \([m]\) in the finite sum gives \(U_m=(\omega(m)/m)U\). The factor \(\omega(2)/2\) differs from one in characteristic zero. The function \(U\) is nonzero by (2). The Mellin comparison for \(j=1\) identifies \(X_1\), up to nonzero explicit factors, with \(L_{fp}(1,\xi)\), where \(\xi=\bar\psi^2(\omega\circ\psi)/\mathrm N\) is unitary of infinite order. To check boundary nonvanishing, at \(\sigma>1\) the product \(\zeta_{K,fp}(\sigma)^3 |L_{fp}(\sigma,\xi)|^4|L_{fp}(\sigma,\xi^2)|\) is at least one, by its log Euler product and \(3+4\cos t+\cos(2t)\ge0\). The nontrivial infinity types give holomorphy of both Hecke functions at one, whereas the zeta factor has a simple pole there. A zero of \(L_{fp}(1,\xi)\) is impossible. Consequently \(\Xi'_2-\Xi'_1=32(\omega(2)/2-1)UX_1\ne0\). The absolute-convergence cubic endpoint in R309 similarly gives \(X_2\ne0\).

## The first coefficient at every actual place

The prime \((p)\) of \(K\) splits completely in \(F/K\): \(p\) has order two modulo \(N\), and its nontrivial Frobenius acts nontrivially on \(K\). The \(n\) places are indexed by \(u\in(\mathbf Z/N)^\times,\ u\equiv1\bmod4,\ 1\le u<N\), by applying \(\omega\mapsto\omega^u\) at the fixed study embedding. For an integer not divisible by \(N\), write \([a]_N\in[1,N-1]\) for its residue. Put
\[
 A_i=[t^i]w,\quad C_i=[t^i]v,\quad B_{j,i}=[t^i]D_z^j B,
       \qquad r=[2u]_N .
\]
These are coefficients in the same integral strict Honda frame; \(A_i,C_i\) here are not coefficients of the pure-weight reader. At the embedding indexed by \(u\), the sums \(U,V,X_1,X_2\) retain precisely the powers congruent to \(u,r,N-u,N-r\), respectively. Every full succeeding period of exponents costs a factor \(t_1^N=p\tau\). In particular all three numbers in (1) belong to \(pO\) at every place. Their first digits are
\[
\begin{split}
 p^{-1}\sigma_u(\Xi)&\equiv
  {\bf1}_{2u<N} A_u^2 B_{2,N-2u}
              +32 A_u B_{1,N-u},\\
 p^{-1}\sigma_u(\Xi'_m)&\equiv
 C_rB_{2,N-r}+32\bar m^{\,u-1} A_uB_{1,N-u}\pmod p .              \tag{5}
\end{split}
\]
In the first line the absent term is omitted when \(2u>N\); equality \(2u=N\) cannot occur. Reductions of the coefficients on the right are understood. The simplification uses \(\tau\equiv1\bmod p\). Formula (5) applies simultaneously to all places, including ones at which one or both Taylor coefficients vanish. The difference of the two digits in the second line is \(32(2^{u-1}-1)A_u B_{1,N-u}\). More generally one may use any fixed nonzero Gaussian endomorphism \(m\), at primes away from its norm, with the residue \(\bar m=m\bmod(p)\) here; it does not denote complex conjugation.

The two global Euler-system functionals at angle \(u\) have respective residual exponents \(2-u,3-2u\) on the Gaussian character. Requiring both to be its original exponent one forces \(u=1\bmod N\). The cubic character alone also agrees at \(1+N/2\), where the quadratic character differs. The two exponents cannot both equal the coefficient-conjugate exponent \(p\): their difference would force \(u=1\bmod N\) and hence \(p=1\bmod N\). A coefficient embedding therefore gives genuine additional readings (5), while (4) concerns one specified place.

## Absolute norms and the cost of the two finite projections

There is a fixed positive integer \(C_d\) for which \(C_d N^3\Xi\) and \(C_d N^2\Xi'_m\) are algebraic integers, for both \(m=1,2\). To verify the uniform denominator directly, take a fixed field over which the curve has good reduction above its finitely many bad places and all old poles are rational. Potentially good reduction holds for this CM curve, and a single finite compositum handles those places. Each of the finitely many rational functions \(w_m,v,D_z^j B\) then extends on the smooth integral elliptic model away from its horizontal polar sections after multiplication by a fixed integer, clearing its vertical divisor. At a place away from the study prime, every point of \(E[p]\setminus0\) reduces to a point of exact order \(p\), avoiding every old polar section, whose reduction has order dividing a fixed integer prime to \(p\). At the study prime the original functions are regular at the origin and the whole \(p\)-division orbit specializes there. Ramification of the fixed auxiliary field does not affect the resulting integrality. Multiplying the required finite sums and clearing their powers of \(N\) gives the assertion, which descends to \(F\).

For each complex embedding use the array \(P_a=[a]P\) on the fixed complex torus, of mesh comparable to \(1/p\). The distance of any such point to each fixed nonzero torsion pole of bounded order is at least \(c_d/p\); the same lower bound at \(O\) holds for all nonzero \(P_a\). A shell of radii \(k/p,(k+1)/p\) has \(O_d(k+1)\) points. Squaring and summing the pointwise pole estimates gives
\[
 \sum_a (|w_m(P_a)|^2+|v(P_a)|^2)\ll p^2\log p,\qquad
 \sum_a|D_z^j B(P_a)|^2\ll p^{2j+2}\quad(j=1,2).
\]
The constants cover the two possible embeddings of the fixed CM curve. Fourier Parseval on the finite cyclic group \(\mathbf F_q^\times\) now gives, over the actual \(n\) coefficient embeddings above \(K\), root mean squares
\[
 \|U_m\|_2+\|V\|_2\ll\sqrt{\log p/n},\qquad
 \|X_j\|_2\ll p^j/\sqrt n .                                           \tag{6}
\]
Here the norms use probability measure on these embeddings. For \(V,X_2\) each Fourier index occurs at most twice. The product norms are invariant under the common change of \(P\), so the possible choices made when extending an embedding do not affect their absolute values. These are estimates on the specified sequence of coefficient conjugates.

Using Cauchy–Schwarz, the geometric mean of \(|\Xi'_m|\) is at most its arithmetic mean and satisfies
\[
 |\mathrm N_{F/K}(\Xi'_m)|^{1/n}\ll p^2\sqrt{\log p}/n .              \tag{7}
\]
For the cubic expression apply Hölder to the \(2/3\)-moment of \(|U|^2|X_2|\), then the subadditivity of the \(2/3\)-power to add the term \(32|U||X_1|\). This gives
\[
 |\mathrm N_{F/K}(\Xi)|^{1/n}
 \ll p^2\log p/n^{3/2}+p\sqrt{\log p}/n.                             \tag{8}
\]
Since \(n=\varphi(p^2-1)/2\gg p^2/\log\log p\), (7) costs only \(p^{o(1)}\) and (8) is \(p^{-1+o(1)}\). The estimate for the simple-pole Fourier coefficients in (6) is an RMS bound; the argument uses no pointwise bound of this strength for a selected character.

For any nonzero Gaussian integer \(z\), \(|z|\ge p^{v_{(p)}z}\) as \(p\) is inert. Applying this to the relative norm after the indicated fixed denominator clearance gives, whenever the respective number is nonzero,
\[
 \sum_{\mathfrak P\mid p}v_{\mathfrak P}(\Xi'_m)\le (4+o(1))n,\qquad
 \sum_{\mathfrak P\mid p}v_{\mathfrak P}(\Xi)\le (5+o(1))n.           \tag{9}
\]
All residue degrees over \(K\) are one. At least one of the first two bounds in the sense \(m=1,2\) is genuinely finite by (3) and the nonvanishing argument. Subtracting the compulsory single digit (5) at every place leaves total budgets \((3+o(1))n\) and \((4+o(1))n\). Even after this subtraction these estimates admit a valuation six at the particular place \(u=1\). A further input on the specified coefficient digits or their complete \(p\)-adic lifts is required to force the weak usual conclusion along infinitely many study primes.

## A single finite projection with the division point retained

One may improve the total remaining budget by keeping the point in the field instead of projecting both factors down to \(F\). Put \(L=F(E[p])\) and define
\[
 Y=w(P)\,N X_2+32 N X_1\quad\text{in }L .                            \tag{10}
\]
Here \(w=-x/y\) is the rational function above, not the square-root parameter of R309. For a place \(\mathfrak P_u\) of \(F\) over \(p\) there is a unique place of \(L\) above it. Write \(v_u\) for its valuation with \(v_u(p)=1\), and \(r=[2u]_N\). Then \(Y\ne0\), and
\[
 \begin{aligned}
 v_u(Y)&\ge b_u:=\min\{(N+1-r)/N,(N-u)/N\},\\
 \mathrm{Sha}(E/\mathbf Q)[p^\infty]\ \text{infinite}
       &\Longrightarrow\ v_1(Y)\ge 5+3/N,\\
 \sum_u(v_u(Y)-b_u)&\le (21/8+o(1))\,n.                              \tag{11}
 \end{aligned}
\]
In particular \(v_1(Y)\le5\) also proves finiteness.

To check the field assertion, the Galois group over \(K\) of the full \(p\)-division field acts through the units of the Gaussian residue field, of order \(N\). At the study prime the formal group gives a primitive point with integral parameter of valuation \(1/N\) by R309, so this local ramification index already exhausts the global degree. The field \(F/K\) is unramified at \(p\), indeed split there. Adjoining the primitive point to each completion therefore gives local degree and ramification index \(N\), also the degree of \(L/F\). Its relative Galois group acts by all the substitutions \(P\mapsto[a]P\). If (10) were zero, every one of these substitutions would give \(w([a]P)=\omega(a)w(P)\) by \(X_2\ne0\) and the displayed characters of \(X_j\). Thus every nonzero \(p\)-division value of \(w\) in the complex torus would have the same absolute value. A grid point approaching zero has value tending to zero, whereas one approaching a fixed regular point of nonzero value does not. This is impossible for all sufficiently large \(p\), uniformly in the chosen generator.

At each \(u\), \(w(P)\) has valuation \(1/N\); the lowest possible exponents of \(X_2,X_1\) in (5) yield the bound \(b_u\). At \(u=1\) use \(P=P_\star\) and
\[
 Y=\frac{Np\tau}{fb^2 M_1t_1}
       \left(\frac{w(P)}{bt_1}\frac{M_1}{M_2}\Lambda_3+32\Lambda_2\right).
\]
Since \([i]\) acts linearly on the strict frame and \(w(iP)=i w(P)\), \(w(P)/(bt_1)\) differs from one by a term of valuation at least \(4/N\). Under the infinitude hypothesis R312 gives valuation at least \(5\) for the sum before these multipliers, and at least four for each individual term. The bracket has valuation at least \(4+4/N\); the prefactor contributes \(1-1/N\). Changing the primitive point does not change the valuation, by uniqueness of the extension of the place.

The same denominator argument as before makes \(C_dY\) integral for a fixed integer \(C_d\), increasing it if necessary. For fixed \(u\), as the \(N\) extensions of a complex embedding are taken, the absolute values of \(X_j\) are constant and the absolute values of \(w(P)\) traverse the full grid. The latter have root mean square \(O(\sqrt{\log p})\) by the shell estimate. In view of (6), the arithmetic and hence geometric mean of the absolute values of \(Y\) over all these embeddings is at most
\[
 O_d\!\left(N\sqrt{\log p}\,p^2/\sqrt n+N p/\sqrt n\right)=p^{3+o(1)}
 \quad\text{as an upper bound}.
\]
In the relative norm of \(C_dY\) down to \(K\), the valuation at \((p)\) is \(N\sum_u v_u(Y)\) for large \(p\). Applying the Gaussian integer inequality to this norm gives \(\sum_u v_u(Y)\le(3+o(1))n\).

Finally these \(u/N\), with \(u\equiv1\bmod4\) and \(\gcd(u,N)=1\), become uniformly distributed in \([0,1]\). To see this, apply inclusion-exclusion over odd divisors of \(N\) to a fixed interval, keeping the congruence modulo four by CRT. The count equals its length times \(n\) up to \(O(2^{\omega_{\rm ar}(N)})=o(n)\), where \(\omega_{\rm ar}\) counts distinct primes; the error estimate follows for example by bounding \(2\) by \(\sqrt\ell\) at each prime \(\ell\ge5\) and using \(\varphi(N)\gg N/\log\log N\). For \(x=u/N\), \(b_u\) differs by at most \(1/N\) from \(1-2x\) on \(x<1/2\) and from \(1-x\) on \(x>1/2\). The integral of that piecewise function is \(1/4+1/8=3/8\). Subtracting this compulsory contribution gives the last bound of (11). Unlike a transfer of the original Selmer condition to every coefficient embedding, the subtraction uses only the actual two angular exponents. The remaining total still grows with \(p\), so (11) does not force the specified place to miss the threshold in infinitely many cases.

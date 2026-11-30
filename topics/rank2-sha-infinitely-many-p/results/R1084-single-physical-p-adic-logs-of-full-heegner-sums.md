# Single physical p-adic logarithms of the full tame Heegner sums

**会话核验：2026-11-30。** 接续[原 Heegner 单循环整数压缩](R1084-single-cyclic-whole-heegner-binomial-compression.md)及[同一循环塔多数阶非零](R1084-single-cyclic-tower-heegner-nonvanishing-and-faithful-sha.md)。根核整个整数多项式、两真实 p 位的类关系、Newton 下包络，以及普通分支由实际负点构成的单位输入；保留指定精度 m。

Take the integral constructions and original parametrization of *One cyclic field for a prescribed usual Selmer class, using complete ring-class traces of actual Heegner points*. Assume the study prime p splits in K. At a supersingular p use the ramified-389 K specified there. For an ordinary p use a classical split-389 K of odd discriminant less than -4. Impose a_p(E) not equal to 1 modulo p, as is automatic in the supersingular case. Let omega be the fixed minimal differential. Projection off the prime-to-p reduction torsion, followed by p^(-1) times the formal logarithm for omega, defines an isomorphism
\[
 \lambda:E(\mathbb Q_p)\widehat\otimes\mathbb Z_p\longrightarrow\mathbb Z_p .
\]
Indeed the good reduction sequence has quotient of order p+1-a_p a p-unit. The kernel has the formal parameter in p Z_p, on which the formal logarithm is a bijection onto p Z_p. This fixes the normalization without a transcendental complex period.

For the positive input choose an actual point P in E(Q) that is primitive in the global p-adic Mordell--Weil lattice (a point in any fixed integral free basis suffices). Its Kummer classes Y_m are primitive. Since P has infinite order, its image under lambda is nonzero. Fix d=v_p(lambda(P)), with no unit assertion about P. Let delta,t be as in the preceding result.

One can impose COMPLETE SPLITTING of both study-p primes in every cyclic ray quotient in that result. In the old-class presentation write the chosen p-prime times a product of the inverse old generators as a principal ideal (beta); the old exponents are fixed by the old ideal class of the p-prime. After assigning zero to the chosen old lifts, the new character evaluated at the p-prime is the sum over the local indices of beta/bar(beta). Add its p^k-th root and conjugates to the same radical field and impose actual complex conjugation there, which makes each local index zero modulo p^k. This operation imposes conditions only at the auxiliary primes q_i, and the previous solvable-field/translation independence proof applies unchanged. The conjugate p-prime has the inverse Artin value. In particular a single embedding of the selected degree-p^k field C in an algebraic closure of Q_p has completion precisely Q_p. All points of E(C) can be evaluated there by lambda.

Fix b>d and choose the core using m=delta+b, in sufficiently large auxiliary division depth. Set h=delta+d and take an integer M0>=max(m,h+t+1). For any k>=M0+floor(log_p t), ensure that the auxiliary depth A>=max(k,M0,2m-1) and impose the extra radical just described. For any of the all-unit directions theta to Z/p^k and any of these fixed p-adic embeddings of C, define the scalar polynomial
\[
 G(X)=\sum_{s=0}^{p^k-1}\lambda(B_s)(1+X)^s\ \in \mathbb Z_p[X],\qquad
 B_s=\sum_{\theta(g)=s}g y_Q .
\]
Every coefficient [X^j]G for j<t is divisible by p^M0. The coefficient at t has EXACT valuation h. For the first assertion apply the unnormalized Vandermonde identity with all original norms to the whole B_s in E(C) before evaluating lambda. For the second, divide the t-th coefficient by p^delta in E(C), as in equation (4) of the compression result. Its Kummer class modulo p^b is a unit times res Y_b. In Q_p, where the completion is the base field, the reduction of lambda of that divided point is the same unit times lambda(P) mod p^b. This has precisely valuation d since b>d, which proves the assertion. It works for every choice of the embedding: the source relation is an equality over C and the input P is rational.

For all but at most h distinct integers j with 1<=j<=k, every primitive character of level p^j on the fixed cyclic line then satisfies the bound
\[
 v_p\!\left(p^{-1}\log_\omega Z_\chi\right)
     \ \le\ h+\frac{t}{\phi(p^j)} .
\tag{1}
\]
Here the notation on the left means the p-adic linear evaluation of the actual complete character sum, namely G(zeta-1) for a primitive p^j-th root matching chi, and not a scalar obtained by a complex absolute value. Equality of valuations for conjugate roots on the same level follows from G in Z_p[X]. To prove (1), consider the minimum of v_p([X^i]G)+i w for 0<w<=1/(p-1), omitting zero coefficients. No i<t attains this minimum by the M0 bound and the available term h+t w. Each minimizing i>=t has integer coefficient valuation between 0 and h. As w decreases, the minimizing index increases, and at any positive break it changes to an index of strictly lower integer valuation. The number of breakpoints is consequently at most h. For w=1/phi(p^j) outside them the minimum is unique, so substitution X=zeta-1 has that valuation, at most h+t w. This gives the assertion independently for each physical embedding; indeed all embeddings of C over the same base place of K differ by a Galois power, which multiplies each character sum by a root of unity and preserves its valuation. The two conjugate base places carry the same valuation as well when the even/odd input is used with conjugate differential and label, although the proof of the per-place bound does not require this last observation.

There is an ordinary version with NO unknown p-adic constant and no exceptional shell. For every sufficiently large good ordinary p with a_p not congruent to 1 mod p one may take a p-dependent imaginary quadratic field K with 2,p,389 all split and an actual negative point P in E(K) whose lambda is a unit at both p places. For the model y^2+y=x^3+x^2-2x take D(x)=4x^3+4x^2-8x+1. At the p place choose R in the first but not the second formal subgroup of E(Q_p), with nonzero minimal logarithm of valuation 1. It is a smooth unramified point of the map x:E->P^1 over Q_p since it has neither order two nor is O. An open neighborhood of x(R) therefore consists of x values giving square D(x), with the corresponding choice of point still in that formal annulus. Require D(x) to be a local square at 2 and 389 by taking x sufficiently close to 0 there (D(0)=1), and take x large negative in R to give D(x)<0. Weak approximation gives a rational x satisfying all these conditions. Now K=Q(sqrt(D(x))) is imaginary quadratic, 2 splits so its discriminant is odd and it is not Q(sqrt(-3)) or Q(i), and its two p-embeddings give the points R' and -R' for
\[
 P=(x,(-1+\sqrt{D(x)})/2).
\]
Thus P is globally non-torsion, has negative sign, and has local normalized logarithm a unit at both p places. Also its global Kummer reduction is primitive. This step uses no assertion about the analytic rank of E^K: the ordinary result invoked is Wei Zhang Theorem 1.1, not the supersingular theorem with its companion-rank assumption.

Preserve this negative Y instead of a positive line in the vertex selection. At each stage lower the positive dimension whenever it is nonzero, and lower the negative dimension whenever it is greater than one while keeping Y. In t=max(d_+,d_--1) (even) steps one reaches dimensions (0,1). Throughout, rational Frobenius (cg)^2 acts on the restrictions of negative classes by the appropriate negative projection, while the choice y_m(g)=0 still keeps the entire given class zero locally. Class number divisible by p is allowed by the explicit class-relation radicals. Here delta=0 from Zhang, and both normalized local values of P have d=0.

For every k>=1 and every all-unit direction to a cyclic degree-p^k quotient, choose the auxiliary division precision at least k and B, where B(p-1)>t, and give all its study-p Artin symbols value zero. At each 1<=j<=k the complete character point at a primitive p^j-th root zeta (with varpi_j=zeta-1) satisfies
\[
 v_p\!\left(p^{-1}\log_\omega Z_\chi\right)=\frac{t}{\phi(p^j)}
\tag{2}
\]
at either physical p place, including after arbitrary Galois conjugation of zeta. In detail, expand the full product of (1+varpi_j)^{a_i j_i} directly on the actual local circles and the full old class section. Every lower-degree term misses a coordinate and contributes a p^B-multiple of a true norm, hence is zero mod varpi_j^{t+1}. The all-linear term at degree t is (product a_i) times the raw derivative. Its normalized local Kummer image is a unit times the actual negative P modulo p, by the one-dimensional core and Kummer descent; the completion Q_p ensures the value is a local unit. The leading coefficient therefore remains a unit after taking the actual normalized logarithm at the chosen embedding. This proves (2) even when t>=p and k=1, with no factorial and no lower bound on k from the binomial approximation.

The tame conductor can vary with k and its support contains t primes selected to obtain that core. In particular t is not identified with a fixed small integer independent of the original Selmer group. Formula (2) concerns the actual elliptic logarithm on E389, whereas a conclusion about the usual Sha of the base E389/Q still requires an independent comparison with a low-order base condition.


## Root precision and same-field check

The condition M0>=m is included so that the integral coefficient at degree t agrees with the full raw derivative modulo p^m before division by p^delta. It gives the stated congruence modulo p^b without losing precision. For formula (2), divide the complete character point by varpi_j^t in the global Mordell--Weil lattice and descend that quotient to C_j first. Its residual Kummer class over C_j is the restriction of the retained negative point, by global restriction injectivity. Evaluation at the actual completion C_j,w=Q_p then gives a unit through lambda. No saturation assertion at a completion of the larger ring class field is needed.

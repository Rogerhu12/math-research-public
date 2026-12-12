# Successive triples force unramified cubic classes when their rotations coincide

Use the original $R_i$, $r_i=R_i/R_{i+1}$ and $z_i=R_i^3/\prod_j R_j$ and the fields $F_0\subset L$ of [the second cubic field theorem](R2119-a-second-cubic-field-in-each-dimension-of-the-raw-rotation-module.md). Thus
$$
                  z_i=r_i/r_{i-1},\qquad r_i^3=z_i/z_{i+1}.
$$
Write $W(x)=\omega^2(x-\omega)/(x-\omega^2)$ as in [the abelian independence theorem](R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields.md). Say a triple $(x_i)$ has equal classes if the three $[W(x_i)]$ in $L^\times/L^{\times3}$ coincide. Let $S$ consist of the places of $L$ over three and all true poles. Write $\rho_S(L)$ for the dimension of the maximal everywhere unramified elementary abelian three-extension of $L$ split at $S$, i.e. the three-rank of the ideal class group modulo the classes of primes at $S$.

**Theorem (proved).** Fix $m\ge1$ and take $p$ sufficiently large in terms of $m$. For any one retained profile form the ordered list
$$
        (r_i),\ (z_i),\ (r_i^3),\ (z_i^3),\ldots,
              (r_i^{3^{m-1}}),\ (z_i^{3^{m-1}}),\ (r_i^{3^m}).
$$
Let $b_z,b_r$ count the entries of the respective kind, excluding the very first entry, for which both that entry and the immediately preceding entry have equal classes. Then
$$
              \rho_S(L)\ \ge\
              \begin{cases}
                b_z+b_r-3[L:\mathbf Q],&\delta\ne1,\\
                \max(b_z,b_r)-3[L:\mathbf Q],&\delta=1 .
              \end{cases}                                          \tag{1}
$$
In fact all the classes counted by $b_z,b_r$ cut out extensions unramified outside three before imposing splitting at three. This gives a test on the actual original label field, without moving the three marked ratios. The threshold in this statement is for fixed $m$.

## 1. A local calculation with two triples

Use a normalized discrete valuation at any finite place of $L$ of residue characteristic different from three. Suppose $\prod_i x_i=1$ and $y_i=x_i/x_{i-1}$, or the cyclic reverse of this rule. Assume both triples have equal classes and all the values in question are defined and nonzero. We claim
$$
                             3\mid v(W(y_i))\quad\text{for all }i .
$$
If not, the three valuations are all nonzero modulo three. The reductions of all $y_i$ must be $\omega$ or $\omega^2$, since these are the only zero and pole, and are distinct at the chosen place. The product forces the same primitive root for all three. Then the $x_i$ have the same valuation, necessarily zero. Their three residues are a common multiple of $1,\omega,\omega^2$, and the product condition makes this common multiple a cube root of unity. Hence one of the $x_i$ reduces to one. Its $W$-value is a unit, so all three $v(W(x_i))$ are divisible by three.

Write $x_i=\theta_i(1+u_i)$ with $\theta_i\in\mu_3$ the indicated distinct lifts. For the two indices with $\theta_i\ne1$ we have $v(u_i)=|v(W(x_i))|$, a finite multiple of three. The minimum $a$ of all three $v(u_i)$ occurs at least twice by $\prod_i(1+u_i)=1$, so is a positive multiple of three. The least order of the differences $u_i-u_{i-1}$ is also $a$. Otherwise all three leading residues at that order would coincide, whereas their sum is zero by the product and three is invertible. Since the common residue of the $y_i$ is primitive, this gives $\min_i|v(W(y_i))|=a$, a contradiction. The same computation uses $u_i-u_{i+1}$ for the reverse rule.

## 2. Independence and passage to the class group

The local calculation applies to every pair of consecutive entries counted in (1). Divisibility of the valuations by three gives unramified cubic radicals away from three, including places ramified in the original label fields. All these radicals are locally split at every true pole by reduction to $W(1)=-1$. The values are defined since the heights of the $r_i,z_i$ tend uniformly to infinity.

For a fixed label the $z$-column classes are independent by the abelian independence theorem. The $r$-column classes are independent by [the fixed shift theorem](R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair.md): over the fixed cyclotomic field containing $\mu_{3^{m+1}}$, the shifted linear factors in $W(r^{3^j})$ are simple, supported at roots of exact order $3^{j+1}$. These sets are disjoint and the constant factors are roots of unity. Thus independence holds already over $L$. When $\delta\ne1$ the two counted subspaces have zero intersection. Indeed on equal classes the permutations drop out and the two characters are respectively $\eta\varepsilon$ and $\eta\varepsilon\delta$, distinct over $\mathbf F_3$ by the transformation laws of the two cited results.

Finally the dimension of the product of the local cube-class spaces at places over three is at most $3[L:\mathbf Q]$. At a local field of degree $d$ over $\mathbf Q_3$ the valuation gives one dimension, the principal units give at most $d+1$ by the local logarithm on a deep open subgroup and cyclicity of the torsion, and the residue units contribute none. Summing gives the stated bound. Taking the kernel of localization at these places therefore gives (1) by Kummer theory and the Hilbert class field theorem. The class-group term remains variable; (1) does not give a uniform bound for $p$.

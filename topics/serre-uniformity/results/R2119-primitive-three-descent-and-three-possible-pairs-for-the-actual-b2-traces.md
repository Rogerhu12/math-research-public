# Primitive three-descent and three possible pairs for the actual B2 traces

**Proved.** Assume the hypotheses and notation of
[the exact rational thirds theorem](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md),
and in addition $v_3(u)=0$. Thus
$$
 p+1=3m,\quad3\nmid m,\quad d=1-(u/24)^2,\quad
 E_i:y^2=x^3+\xi_i^2,\quad \xi_\pm=d^2\kappa_p^{\pm1}.
$$
Let $Q_\pm$ be the canonical rational even points that are formal at three and satisfy
$$
                        3Q_i=W_i,\qquad S_0=Q_++Q_-.
$$
Their rational three-descent classes are
$$
 c_i=\left[\frac{Z_i-1}{Z_i+1}\right],\qquad
 Z_i=y(Q_i)/\xi_i,
$$
with $c_i=1$ for $Q_i=O$.

There is a unique $s\in\{1,-1\}$ such that
$$
                      [\kappa_p]_3=[\kappa_2]_3^s,\qquad
                  \kappa_2=\left[\frac{u/24-1}{u/24+1}\right].
                                                               \tag{1}
$$
Both $c_i$ are cubes over $\mathbf Q_3$, and their global product is exactly
$$
                 c_+c_-=D,\qquad
                 D=\kappa_2^m\kappa_p^B,\qquad B=-m/s\in\mathbf F_3 .
                                                               \tag{2}
$$
At least one of the two actual traces satisfies
$$
                           W_i\in3E_i(\mathbf Q)\setminus9E_i(\mathbf Q).
                                                               \tag{3}
$$
For that index the point $Q_i$ has a nonzero class in
$$
 E_i(\mathbf Q)\big/
 \left(\widehat\phi_i E_i'(\mathbf Q)+E_i(\mathbf Q)[3]\right),
 \qquad E_i':y^2=x^3-27\xi_i^2,                                  \tag{4}
$$
where $\widehat\phi_i$ is the dual of the standard rational three-isogeny from $E_i$.

If $J$ is integral, the actual ordered pair $(c_+,c_-)$ belongs to an explicitly defined set of at most three pairs, determined by $d,\kappa_2,\kappa_p$ and $m$. Its further local cubic norm conditions are an affine linear system in one variable over $\mathbf F_3$.

These assertions retain the actual points and their simultaneous covers. They do not prove that this linear system is inconsistent for every actual original pair.

## 1. The wild cubic line at three

Here $v_3(d)=-2$. The wild-kernel calculation in
[the local ternary-block restrictions](R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family.md),
Sections 2–3, proves (1), without assuming that the block is torsion. Its relevant facts are as follows.

The oriented binary cubic has nonzero rational unit class $\kappa_2$ over $\mathbf Q_3$. The original curve has wild projective inertia of order three at this place. The mod-two and mod-$p$ actions detect the same geometric wild kernel. Since $v_3(p+1)=1$, passage to the cubic character of the $p$-Cartan still detects that kernel. The two characters therefore agree or are inverse on wild inertia.

Their ratio is a rational cube class whose extension over $M_3=\mathbf Q_3(\omega)$ is unramified. Such a nonzero rational class would make a cubic extension over $M_3$ both unramified, giving an abelian degree-six local extension over $\mathbf Q_3$, and the splitting field of a rational pure cubic, giving nonabelian group $S_3$. This is impossible. It proves (1) in the full local cube-class group. In particular
$$
                     v_3(\kappa_p)\equiv0\pmod3,\qquad
                     v_3(\xi_i)\equiv2\pmod3.                   \tag{5}
$$

## 2. Formal normalization fixes the entire local descent class

For $Q_i\ne O$ its rational normalized coordinates satisfy
$$
       Z_i^2-1=\xi_i U_i^3,\qquad U_i=x(Q_i)/\xi_i\in\mathbf Q.
                                                               \tag{6}
$$
Since its image on $A:y^2=x^3+1$ is formal, the integer
$t=v_3(Z_i)$ is negative. Equations (5)–(6) give
$$
                           2t\equiv2\pmod3,\qquad t\equiv1\pmod3.
$$
Thus $t\le-2$ and
$$
       \frac{Z_i-1}{Z_i+1}
             =\frac{1-1/Z_i}{1+1/Z_i}\in1+9\mathbf Z_3
                                               \subset\mathbf Q_3^{\times3}.
                                                               \tag{7}
$$
The last inclusion follows from the three-adic logarithm on $1+3\mathbf Z_3$. The statement also holds for $Q_i=O$ by definition.

The exact thirds theorem had given
$$
                        c_+c_-=\kappa_2^m d^a\kappa_p^b
                                     \quad(a,b\in\mathbf F_3).
$$
Localizing at three and taking valuations first forces $a=0$, since $v_3(d)=-2$ and the other two classes are units. Then (1), (7), and the nonzero local class of $\kappa_2$ give $m+sb=0$. This proves (2), including its absence of a $d$ ambiguity.

## 3. A genuine primitive class on at least one rational twist

The dual-isogeny descent on $E_i$ is represented by $y-\xi_i$. By (6) its value on $Q_i$ is $c_i^2$. The rational three-torsion is exactly
$$
                              O,\quad P_i=(0,\xi_i),\quad-P_i.
$$
Indeed any further three-torsion would have $x^3=-4\xi_i^2$, incompatible with (5) for a rational $x$.

The extended descent value at $P_i$ is
$$
                            \delta_{\widehat\phi_i}(P_i)=(2\xi_i)^{-1}.
                                                               \tag{8}
$$
For example, $x^3=(y-\xi_i)(y+\xi_i)$ gives this value after removal of the local cube $x^3$. Both nontrivial powers of (8) have nonzero three-adic valuation modulo three. Consequently a nontrivial global $c_i$ satisfying (7) cannot be the descent class of any rational three-torsion translate of a point in $\widehat\phi_i E_i'(\mathbf Q)$.

At two, both $d$ and $\kappa_p$ are local cubes, whereas
$$
                               v_2(\kappa_2)\not\equiv0\pmod3.
$$
These are the dyadic properties of the actual B2 fields. Since $3\nmid m$, equation (2) gives
$$
                               v_2(c_+c_-)\not\equiv0\pmod3.
$$
At least one $c_i$ is therefore nontrivial globally. The preceding argument proves (4) for that index.

If its trace satisfied $W_i=9R$ with $R\in E_i(\mathbf Q)$, then
$Q_i-3R\in E_i(\mathbf Q)[3]$. Since $[3]=\widehat\phi_i\phi_i$, this would contradict (4). This proves (3).

## 4. Support away from two, three and p

Assume henceforth $J\in\mathbf Z$. Let $q\nmid6p$ and write
$$
                                  t_q=v_q(d)\ge0 .
$$
If $3\mid t_q$, the relation $J-1728=-3u^2$ shows that the curve has a good quadratic twist at $q$. At $j=0$, the discriminant exponent is a multiple of six. At $j=1728$, its even contact order gives the same conclusion. If neither reduction is special, good reduction up to a quadratic twist is immediate. Thus projective inertia is trivial, and
$$
                                  v_q(\kappa_p)\equiv0\pmod3.     \tag{9}
$$

If $3\nmid t_q$, use the rational model
$$
       y^2=x^3-3cx-2c,\qquad c=\frac J{J-1728},
$$
which has the original $j$ and differs from $E$ by a quadratic twist. Here $v_q(c)=t_q$. Adjoin $w$ with $w^6=-2c$ and scale by $(x,y)=(w^2x',w^3y')$. The resulting equation is
$$
                         y'^2=x'^3-\frac{3c}{w^4}x'+1,
$$
where $v_q(c/w^4)=t_q/3>0$. It has good reduction with $j=0$. Its tame projective inertia has order three. This action remains nontrivial on $E[p]$, since $p>3$ and an automorphism of order three is nonscalar there for $p\equiv2\pmod3$. The quotient to the cubic $p$-character detects it because $3\parallel p+1$.

Hence there are well-defined signs
$$
         s_q=\frac{v_q(\kappa_p)}{t_q}\in\{1,-1\},\qquad
         \epsilon_q=\frac{v_q(\kappa_2)}{t_q}\in\{1,-1\}
                          \quad\text{in }\mathbf F_3.            \tag{10}
$$
For the second sign, exactly one of $Y-1,Y+1$ has positive valuation, because $q\ne2$ and their product is $-d$.

We also need a simple support property of the rational descent classes. If
$v_q(\xi_i)\equiv0\pmod3$, then $v_q(c_i)\equiv0\pmod3$. For $v_q(Z_i)<0$, the ratio defining $c_i$ is a unit. For $v_q(Z_i)\ge0$, the factors $Z_i-1,Z_i+1$ are relatively prime at $q$. Their total valuation is a multiple of three by (6), so each individual valuation is a multiple of three.

If $s_q=1$, the class $\xi_+$ has zero valuation and $\xi_-$ has nonzero valuation. If $s_q=-1$, these roles are reversed. Equations (2), (9), and (10) therefore imply
$$
 \begin{cases}
 v_q(c_+)=v_q(D),\ v_q(c_-)=0 &\text{if }3\nmid t_q,\ s_q=-1,\\
 v_q(c_+)=0,\ v_q(c_-)=v_q(D) &\text{if }3\nmid t_q,\ s_q=1,\\
 v_q(c_+)=v_q(c_-)=0 &\text{if }3\mid t_q,
 \end{cases}
 \qquad\pmod3 .                                                   \tag{11}
$$

## 5. At most three candidate pairs

Define the rational number
$$
              C_0=\prod_{\substack{q\nmid6p\\3\nmid t_q,\ s_q=-1}}
                                  q^{e_q},
       \qquad e_q\in\{0,1,2\},\quad e_q\equiv v_q(D)\pmod3.
                                                               \tag{12}
$$
The product is finite. Equations (7) and (11), and the fact that $-1$ is a rational cube, imply
$$
                 c_+=C_0\,2^x p^y,\qquad
                 c_-=D/(C_0\,2^x p^y),\qquad x,y\in\mathbf F_3.
                                                               \tag{13}
$$
There is no independent prime-three factor, since $c_+$ has valuation zero modulo three there.

The unit cube quotient of $\mathbf Q_3$ has order three and is generated by $[2]$. Both $C_0$ and $p$ are three-adic units. Thus, for each $y\in\mathbf F_3$, exactly one $x=x(y)$ makes $C_0\,2^xp^y$ a cube over $\mathbf Q_3$. The map $x(y)$ is affine linear. Equation (2) already makes $D$ a local cube, so the other class is then also a cube. These are the at most three pairs asserted in the theorem.

At $p$ one may further impose the same support condition used above,
$$
                v_p(\xi_i)\equiv0\pmod3
                              \ \Longrightarrow\ v_p(c_i)\equiv0\pmod3.
                                                               \tag{14}
$$
Here $p>3$, so the same elementary proof applies. This can remove candidates without changing the three-pair bound.

## 6. Norm equations give a linear test

The same actual points realize the rational cubic equations
$$
                        V_i^3/C_i^2-C_i^2U_i^3=2\xi_i Z_i'^3
                                                               \tag{15}
$$
for representatives $C_i$ of the classes (13). Over $M$, the left side is the norm from $M(\sqrt[3]{C_i})$ of
$$
                         C_i^{-1}\sqrt[3]{C_i}\,V_i
                                       -(\sqrt[3]{C_i})^2U_i.
$$
If $c_i$ is nontrivial, a rational point in (15) cannot have $Z_i'=0$. Thus $2\xi_i$ is a local norm at every place, and
$$
                                  (c_i,2\xi_i)_{3,\lambda}=1     \tag{16}
$$
for every cubic Hilbert symbol over $M$. For trivial $c_i$ this identity is automatic.

Using $x(y)=x_0+x_1y$ in (13), each equation (16) is affine linear in the single variable $y\in\mathbf F_3$, by bilinearity of the symbol. Only primes dividing the displayed coefficients can contribute. A disagreement between two required values of $y$, or an inconsistent constant equation, excludes the original pair.

There is no assertion that such a disagreement always occurs.

## 7. A branch where the local cubic tests all pass

The limitation of a purely local argument can be made precise. Suppose every prime
$q\nmid6p$ with $3\nmid t_q$ is inert in $M$, so $q\equiv2\pmod3$. Then any pair in (13) satisfying (14) makes both cubic curves (15) soluble over every completion of $\mathbf Q$.

At three, $C_i$ is a cube by construction, so the point at infinity exists. At any prime $q\equiv2\pmod3$, the cube map on $\mathbf Z_q^\times$ is bijective. Reduce the coefficient valuations of the three terms of (15) modulo three. At an odd such prime where $\xi_i$ is ramified, the residues are
$$
                             -2a,\quad2a,\quad e,
       \qquad a=v_q(C_i),\quad e=v_q(\xi_i)\in\{1,2\}.
$$
At least two are equal for every $a\in\mathbf F_3$. After rescaling the variables by powers of $q$, those two coefficients have cube ratio. Setting the third variable to zero gives a local point. At an unramified odd prime, the support condition makes $a=0$, so the point at infinity exists. This includes $p$ by (14). At two, $\xi_i$ is a local cube and the valuation of $2\xi_i$ is one modulo three. The same two-equal-residues argument applies.

At a split prime $q\ne3$, all coefficient valuations are multiples of three under the stated hypothesis and (11). After rescaling, the diagonal cubic has a smooth model with unit coefficients. Its reduction is a smooth genus-one curve over $\mathbf F_q$, so the Hasse bound supplies a point and Hensel's lemma lifts it. At the real place a cube root directly gives a point.

This proves local solubility in that branch. It does not assert that such field data are realized by an actual exceptional curve or that the cubic curves have rational points. A global obstruction to their simultaneous rational points, or a uniform restriction on the actual field data, is still required.

## Earlier inputs

* [Exact rational thirds of the actual cubic traces](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md), for the same-point decomposition and its descent product.
* [Local ternary-block restrictions](R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family.md), for the actual wild cubic line at three.
* [Actual ternary blocks](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md), for the dyadic fields and nonzero binary class.

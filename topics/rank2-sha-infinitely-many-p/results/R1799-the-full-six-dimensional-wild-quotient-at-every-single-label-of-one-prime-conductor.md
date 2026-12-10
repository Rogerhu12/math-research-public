# R1799 — The full six-dimensional wild quotient at every single label of one prime conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。以下保留全部证明正文。

# The full six-dimensional wild quotient at every single label of one prime conductor

For every sufficiently large $p\equiv71\bmod120$ use the [exact differential quotient](../notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md) $J/z^3J$ of dimension six, $z=\sigma-1$, over $k=\overline{\mathbf F}_p$ for the actual $E_{225}$ differential. There is a positive-density set of single admissible primes $q$ with $p\parallel q-1$ such that the following holds simultaneously:

* At every rational old source $V$ where $f$ is nonzero, and **within each one** of the $p$ labels $u_q=l$, the actual terms $D_{(V,C)}$ span $J/z^3J$.
* One can use only lines returning to the same marked source. In each label the affine span using these particular lines has dimension five, with the first coefficient fixed and nonzero.

There are such sources for all sufficiently large $p$ by [the old zero count](../notes/2026-12-10-nonzero-lines-over-every-source-and-exact-horizontal-sums-in-the-rational-wild-test.md). In particular this is a statement inside a prescribed logarithm fiber of the true prime conductor. We give all six coordinates and check that the last one survives the changes of parameter.

## Coordinates on the quotient

For an exact differential write $a_j$ for the coefficient of degree $j$ in its local primitive, only using $p\nmid j$. We take $j<2p$, so these are intrinsic after fixing the parameter. Use a parameter $T$ in which the rational wild generator is $T/(1+T)$ through degree $p+2$, as constructed in [the commutator proof](../notes/2026-12-10-the-central-commutator-in-degree-p-plus-two-on-the-actual-supersingular-disks.md). A basis of the dual of the quotient is
$$
                     a_1,\ a_2,\ a_3,\ a_{p+1},\ a_{p+2},\
                                      a_{p+3}-a_4 .                \tag{1}
$$
Indeed substitution by the $s$-th iterate into a primitive, through degree $p+3$, is substitution by $T/(1+sT)$ with a possible correction $s e T^{p+3}$ to the parameter for a fixed $e$. The latter correction follows by composition, since every disk map involved has derivative one and the correction is in the last degree. It changes the primitive's last coefficient by $s e a_1$. At order $n$ the pure fractional substitution has coefficient from $T^j$ equal to $\binom{n-1}{j-1}(-s)^{n-j}$. For $n=p+1,p+2,p+3$ only the indices with $j-1$ equal to $0,\ldots,n-1-p$ or these indices plus $p$ survive, by $(1+x)^p=1+x^p$. With $s^p=s$, the only cubic term at $p+3$ is $-s^3a_1$, identical to the cubic term at four. Thus every coordinate in (1) varies by a polynomial of degree at most two. Third differences vanish, including for the last coordinate. Independence follows by evaluating on the differentials of the six monomials of indices $1,2,3,p+1,p+2,p+3$, and the dimension calculation proves the basis assertion.

## Four coordinates from the tangent directions

Take the simultaneous [returning lines](../notes/2026-12-10-one-prime-supplies-returning-lines-at-every-label-and-every-nonrational-tangent-direction.md). When varying $C$ at one $V$, the initial old transport in the definition of $D_B$ can be taken to be the same on the truncated disk for every line. Indeed $\chi_0$ factors through the conductor-$p$ group, independently of the $q$-line, and the initial transports to the same complementary line agree on this disk. They intertwine the rational wild actions since they commute with Frobenius. It therefore suffices to prove the result on the disk at $V$ before this common invertible pullback.

First use the Laurent parameter $t$ of the commutator proof. Write the first primitive coefficients of $f$ in this parameter as $b_i$, so $b_1\ne0$. For a disk map $g$ from a selected returning line,
$$
           \frac1{g(t)}
            =\frac1t+\lambda-2\lambda^p t^{p-1}
                             +d t^p+O(t^{p+1}).
$$
The first three primitive coefficients of $g^*f$ are therefore
$$
          b_1,\qquad b_2-\lambda b_1,\qquad
                          b_3-2\lambda b_2+\lambda^2 b_1 .
$$
The primitive coefficient at $p+1$ is $b_{p+1}+\lambda^p b_1$. For the pure fractional substitution the extra term is $-\lambda^p b_1$, and inversion of the Laurent correction contributes $2\lambda^p b_1$. These four coordinate functionals have the same span as the first four in (1). Indeed the parameter adjustment there, after a scalar change, has $T=t+O(t^p)$; the effect on degree $p+1$ uses only degrees one and two in addition to the original degree $p+1$. The indeterminate $p$-th power of a primitive cannot contribute in this degree.

Within any single label the available $\lambda$ include $\lambda_0\zeta$ for all $\zeta\in\mu_{p+1}\setminus\{1,-1\}$. The functions $1,\lambda,\lambda^2,\lambda^p$ are independent on these choices. In fact $\zeta^p=\zeta^{-1}$, so multiplying a relation by $\zeta$ gives a polynomial of degree at most three with more than three roots. This proves rank four in the first four coordinates.

## Two more coordinates from the same labels

For fixed $\lambda$, the coefficient of $t^{p+1}$ in $1/g(t)$ is independent of $d$ and all other data of the selected line. To check it, write the normalized differential used in the commutator proof as
$$
       \mathcal D=d(1/t)+E(t)dt,\qquad E(t)=O(t^{p-1}).
$$
One has $g^*\mathcal D=\gamma^{2p}\mathcal D$ with $\gamma=1-\lambda t+O(t^2)$. The coefficient in degree $p$ of $(\gamma^{2p}-1)\mathcal D$ is determined by $\lambda$ (in fact it is zero for $p>2$). The coefficient in degree $p$ of $g^*(E(t)dt)-E(t)dt$ uses only the quadratic parameter term and the fixed $E$. Thus $[t^p]d(1/g-1/t)/dt$ depends only on $\lambda$. Since $p+1$ is a unit, this proves the assertion.

Choose two returning lines at this $\lambda$ and label with difference $\delta\ne0$ of their $d$ parameters. The differences of their parameter maps, then of the indicated primitive coefficients, are
$$
 \begin{split}
          \Delta g&=-\delta\,t^{p+2}+2\lambda\delta\,t^{p+3}
                                                  +O(t^{p+4}),\\
  \big(\Delta b_{p+2}(g),\Delta b_{p+3}(g)\big)
                &=\delta\big(-b_1,\ 2\lambda b_1-2b_2\big).
 \end{split}
$$
The first equality follows by inverting the reciprocal series, using the equality just established in the next Laurent degree. The second follows by substituting into the primitive. These differences vanish in all earlier coefficients used in (1). Changing to $T$ applies an invertible triangular transformation to the last pair, independent of $\lambda$, and leaves their fourth-degree difference zero. Hence two distinct $\lambda$ give two independent vectors in the kernel of the four-coordinate projection. This proves the full rank six. All selected vectors have the same nonzero first coordinate, giving the asserted affine span.

In the actual arithmetic obstruction the term at a label is the **sum** of the terms with that label. Its coefficients are prescribed. In particular this rank theorem does not yet show nonvanishing of a required moment.

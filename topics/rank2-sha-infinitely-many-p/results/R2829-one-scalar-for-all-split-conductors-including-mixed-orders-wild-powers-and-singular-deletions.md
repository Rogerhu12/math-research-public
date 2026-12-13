# R2829 — One scalar for all split conductors including mixed orders, wild powers and singular deletions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-scalar-for-all-split-conductors-including-mixed-orders-wild-powers-and-singular-deletions.md)。以下保留全部证明正文。

# One scalar for all split conductors including mixed orders, wild powers and singular deletions

Use the fixed old tests of [R2817](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md) and [R2821](../notes/2026-12-13-one-sign-across-all-study-primes-and-a-linear-identity-of-the-canonical-wild-cm-measure-with-the-ordinary-brandt-measure.md). Let $\chi$ have arbitrary finite order supported on sufficiently large prime divisors, and be the product of primitive ratio characters at good split primes $q$ of arbitrary conductor exponents $d_q\ge1$, away from the fixed old data. In particular different order primes can occur at the same conductor, and a conductor prime can occur in its own angle or another angle. Let $Z(\chi)$ be the fixed $\mu_B$-period of the Fourier-normalized weight-one form $\theta(\Omega\chi)$ on the oriented horizontal subgroups of orders $q^{2d_q}$. Write $T'(\chi)$ for the R2684 unaveraged downward sum of depths $d_q$, with the half-reversal translation, evaluated at this character.

With **exactly the same constant** as R2821 we have
$$
         \boxed{\quad \left(\prod_q\bar b_q^{\,d_q}\right)Z(\chi)
                                 =c_* T'(\chi).\quad}                  \tag{1}
$$
Here $b_q=b_q^\circ$ is the arithmetic root in the chosen split Mellin coordinate, as in R2817. There is no regularity assumption at any of the order primes. No nonvanishing of periods at the lower conductors is assumed. For squarefree split conductor, formula (2) of R2817 therefore gives the equality $\mathcal D_\Sigma=c_*T'_\Sigma$ on the entire product of the allowed angle groups in characteristic zero, by comparing all character values, including those missing several letters. One can use the same equality on any quotient. The fixed bound on excluded order primes is independent of all conductor choices.

## Comparison along a fresh split tower

Fix a good split prime $l$ away from the conductor and order primes and the fixed exceptions. Use a coherent ray and the pure wild $l$-power group in R2821. For a character $\nu$ there of conductor $l^m$, $m\ge2$, consider the two primitive expressions
$$
 D(\chi\nu)=\bar b_l^{\,m}\left(\prod_q\bar b_q^{\,d_q}\right)Z(\chi\nu),
             \qquad T'(\chi\nu).
$$
The same square comparison as in R2821 gives $D(\chi\nu)^2=c_*^2 T'(\chi\nu)^2$. Indeed its higher-depth local computation applies separately at every marked prime: for primitive ratio character of depth $d$ the downward squared index and matrix coefficient together give $q^d$, and the horizontal reversal compensates with $\bar b_q^d$. All characters have odd order prime to three and all the old data are unchanged.

Normalize both sides linearly by $u_l^{-m}$ with $u_l=\bar b_l$ the $l$-adic unit root on the canonical branch. The two expressions are specializations of bounded measures over a fixed finite extension at $l$, exactly as in R2821. To spell out the dependencies, the fixed theta twist now has conductor possibly divisible by split prime powers, all away from $l$, and its coefficients are sums of roots of unity in a fixed number field. Pullback along the canonical $l$-power subgroups still gives the same integral expansion on the fixed ordinary branch. The trace recurrence for the downward side involves only the new split prime and is unchanged with these other fixed levels. Its ordinary regularization and the horizontal measure both have the same augmentation multiplier
$$
                   (1-z_l/u_l)(1-z_l^{-1}/u_l),\qquad
                    z_l=\Omega(\mathfrak l)\chi(\mathfrak l)
$$
on their respective original values. Thus their squares agree as series, and they have a common linear sign at **all** primitive levels, since the series ring is a domain. Write this relation
$$
                   D(\chi\nu)=s(\chi,l)c_* T'(\chi\nu),
                          \qquad s(\chi,l)\in\{1,-1\}.                 \tag{2}
$$
The sign is uniquely defined even when the original value is zero: [R2825](../notes/2026-12-13-primitive-unit-values-above-arbitrary-split-angular-markings-even-when-the-exterior-prime-divides-the-marking-order.md) with any further sufficiently large exterior prime gives nonzero new values. The sign at $\chi=1$ is one by R2821.

## Stripping the smallest order prime

Let $p$ be the smallest prime divisor of the order of $\chi$ and write $\chi=\chi_p\chi'$ with $\chi_p$ of $p$-power order and $\chi'$ of order prime to $p$. Work at a place above $p$, choosing the canonical horizontal place if $p$ itself occurs in the conductor. The character $\chi'$ has no conductor at $p$: the order of its local factor there divides $p-1$ and has no prime divisor smaller than $p$. At a split $q\ne p$ of depth $d_q>1$ the last unit group is a $q$-group, so removing $\chi_p$ does not decrease this depth. The only possible lost letters other than $p$ are therefore tame primes $q\equiv1\bmod p$ of depth one.

Reduce (2) modulo the chosen maximal ideal, with $\nu$ fixed. The horizontal Fourier expansion reduces to that for $\chi'\nu$ with both local Euler terms removed at every lost prime. To justify the reduction, present the two series on the common levels using the depletion operators at lost primes. Each coefficient agrees after reduction by the ideal expansion. Away from $p$ this is equality of reduced modular sections by the expansion principle. At $p$ use the ordinary canonical section as in R2955, also with the fixed prime-to-$p$ markings. The depleted form there has level at most $p^2$ in this coordinate and is evaluated by forgetting the extra levels on the same canonical branch. The period uses the same fixed weight and the clearing powers $\bar b_p^{d_p}$ are units at this place. On the downward side direct reduction removes $\chi_p$ in the weights, but retains the entire sum at each conductor. Its reversal translation reduces compatibly, since the half labels project and all orders are odd.

At a lost $q\ne p$ the two resulting multipliers agree modulo $p$ by (7) of R2817, with $z_q=\Omega(\mathfrak q)(\chi'\nu)(\mathfrak q)$:
$$
        \bar b_q(1-z_q/\bar b_q)(1-z_q^{-1}/\bar b_q)
               \equiv a_q(B)-z_q-z_q^{-1} \pmod p.
$$
This calculation covers arbitrarily many lost letters, as only the surviving character enters the unramified factors.

If the prime $p$ itself is lost, its depth $d$ is at least two. Write $a=a_p(B)$, $u=\bar b_p$, $z=z_p$. The horizontal multiplier after reduction is
$$
                       u^d(1-z/u)(1-z^{-1}/u).
$$
The unaveraged downward multiplier at the trivial local character is $R_d$ where
$$
  R_0=1,\quad R_1=a-z-z^{-1},\quad R_2=aR_1-(p-1),\quad
                R_i=aR_{i-1}-pR_{i-2}\quad(i\ge3).
$$
These identities follow by summing all the fibers in (2) of R2821. As $a\equiv u\bmod p$ at this place, for $d\ge2$ this becomes
$$
            R_d\equiv u^{d-2}(u^2-u(z+z^{-1})+1) \pmod p ,
$$
exactly the horizontal multiplier. The first reverse-edge count $p-1$ is essential.

For all sufficiently deep $\nu$ each common reduced multiplier is nonzero. Indeed for each lost rational prime the Frobenius ratio in the pure wild tower at $l$ has infinite order, since a generator of the prime ideal divided by its conjugate cannot be a root of unity. Its values at primitive $\nu$ have unbounded $l$-power order even in reduction at $p$, whereas the forbidden values for $z_q$ lie in the roots of one fixed nonzero quadratic. There are only finitely many lost primes.

Apply R2825 at this $p$ to the surviving conductor of $\chi'$ and choose one such deep $\nu$ with $T'(\chi'\nu)$ a unit. The reduced forms of (2) for $\chi$ and $\chi'$ now have the same nonzero comparison after cancelling the common multipliers. Since $p$ is odd and $c_*$ is a unit, this forces
$$
                              s(\chi,l)=s(\chi',l).
$$
Repeat for the next smallest prime divisor. The same auxiliary $l$ works throughout and the choice of depth or exterior embedding at each comparison can be different because (2) was an equality of algebraic numbers with a sign independent of depth. This proves $s(\chi,l)=1$.

Finally specialize the measures at the trivial wild character. The common augmentation factor at $l$ is nonzero by the complex sizes $|u_l|=\sqrt l$ and $|z_l|=1$. Cancelling it proves (1). In particular no step cancelled a potentially singular old tame deletion modulo its own study prime.

This identifies the characteristic-zero values across all the indicated angle orders. A nonzero derivative at infinitely many different study primes still requires control of the original weighted sums.

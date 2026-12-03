# R19 — Integral ordinary derivatives of the same fixed Gaussian equation

**已证明，中间结果。主目标尚未解决。** The original objects and character tests are [R12](R12-the-ordinary-first-shell-of-the-same-original-elliptic-germs.md), [R15](R15-all-ordinary-torsion-shells-with-the-actual-marking-characters.md) and [the fixed global vector of R9](R9-supplement-one-global-vector-and-weighted-product-denominators.md).

Fix an individual original conductor-800 based numerator $J=\log_A(F-F(0))$ in the setting of R12 and R15. The map has fourth contact at the center. At a sufficiently large split prime use the original marked Serre–Tate coordinate $q=1+s$, $D=q\,d/dq$, the two actual deck factors $e_c=e_{\pi,d}$, $e_e=e_{\bar\pi,d}$, and $u=\bar\pi^2\in\mathbf Z_p^\times$. Take the nontorsion Gaussian rotation $\beta$ of R15, including the product chosen to generate the closure of a given list of angles. Put $U=\mathbf Z_p^\times$ and $H=\overline{\langle\beta,\mu_4\rangle}$. Let $j\ge1$ be fixed and let $Y_j$ be the uniquely centered formal solution of $(A_\beta^*-1)^jY_j=J$. Then the following are equivalent.

1. The given R15 branches $B_\chi(T)$ have order at least $j$ at zero for every character of $U/H$.
2. $DY_j$ has integral $s$-coefficients, equivalently it is the additive Amice transform of an integral bounded measure on all of $\mathbf Z_p$.
3. $Y_j$ is analytic on the open unit disk.

In particular, at any such ordinary place where $H=U$, usual primary infinity of the original row forces **every coefficient** of $dY_2$ to be integral in the marked algebraic parameter. R12 supplies precisely the order-two zero of the original trivial branch in this implication. At proper $H$ all quotient-character tests are retained, including principal finite-order characters.

## The integral inverse on the units

Let $\mu$ be R12's integral bounded measure with Amice transform $DJ(1+s)$. For a scalar $b$ write $S_b$ for pushforward by $x\mapsto bx$, on the indicated domain. Substitution on a differential $h(q)d\log q$ by $q\mapsto q^\beta$ carries its measure to $\beta S_\beta\mu_h$. Thus the operator to invert on measures is $L=\beta S_\beta-1$. Multiplying a unit-shell measure by the function $x^{-1}$ conjugates $\beta S_\beta$ to $S_\beta$. The measure $\lambda=x^{-1}\mu|_U$ has integral norm. It satisfies $S_i\lambda=\lambda$ for every fourth root $i$, because $J(q^i)=J(q)$ gives $i S_i\mu=\mu$.

Use the integral multiplicative measure algebra on $U=\mu_{p-1}\times(1+p\mathbf Z_p)$, with principal coordinate $T$ corresponding to $1+p$. In the tame Mellin component with character $\omega^a$, the transform of $\lambda$ is exactly $H_{J,a}(T)$ from R12. Its $S_\beta-1$ multiplier is
$$
              \omega(\beta)^a(1+T)^b-1,\qquad
               b=\frac{\log_p\beta}{\log_p(1+p)}.
$$
The tame idempotents are integral since $p-1$ is a unit. The components whose tame characters do not kill $\mu_4$ vanish. If $\omega(\beta)^a\ne1$ the multiplier is a unit. In the remaining components let $h=v_p(b)\ge0$. The multiplier is a unit times the distinguished polynomial $P_h(T)=(1+T)^{p^h}-1$: on putting $b=p^h b'$ the quotient is the binomial expansion $((1+P_h)^{b'}-1)/P_h$, with unit constant $b'$.

For such a remaining $a$, the characters of $U/H$ with tame part $\omega^a$ have exactly the principal values $\xi$ on $1+p$ satisfying $\xi^{p^h}=1$. Indeed the tame and principal components of the closure of a single generator separate by coprimality. R15 has $B_\chi(T)=H_{J,a}(\xi(1+T)-1)$. Therefore condition 1 is divisibility at all the simple roots of $P_h$, each with multiplicity $j$. Integral division by the monic distinguished $P_h^j$ gives zero remainder: the remainder belongs to the integral coefficient ring and must vanish identically over the fraction field by its degree and the root multiplicities. This proves divisibility by the operator's $j$-th power in the original integral Iwasawa algebra. Equivalently there is an integral measure $\nu_0$ on $U$ with
$$
                       L^j\nu_0=\mu|_U .
$$
Here we untwist the quotient measure by multiplying it by $x$, a unit on this shell. The transform between integral measures and integral series is the integral Mahler–Amice correspondence; in this form it follows directly from the Mahler basis $\binom{x}{n}$ and uniform approximation of continuous functions. See [Ehud de Shalit, *Mahler bases and elementary p-adic analysis*, Journal de Théorie des Nombres de Bordeaux 28 (2016), 597–620, §3](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.955.pdf). The scalar ring may be taken to be the completed unramified coefficient ring of R12 before adjoining the finite roots for the divisibility test. Division by the distinguished polynomial takes place in that original complete discrete valuation ring.

## The same integral bound on every nonunit shell

The marked weight-two moving Hecke equation of R15, including its off-ray deck factors, is
$$
           e_c J(q^{p/u})+e_e\sum_{Y^p=q^u}J(Y)=a_p J(q).
$$
Apply $D$. On the root sum the logarithmic derivative on each branch is $u/p$ times the target $D$. The complete finite sum of the transforms $\int Y^x d\mu(x)$ kills all additive exponents outside $p\mathbf Z_p$ and multiplies the rest by $p$. This follows from finite root orthogonality, first on integral exponents and then on $\mathbf Z_p$ by continuity. Equivalently this is the additive depletion in R50 with R15's weight-two factors. As measures on $\mathbf Z_p$ the resulting identity is
$$
   a_p\mu=e_c\,\frac p u S_{p/u}\mu+
              e_e\,u S_u S_{1/p}(\mu|_{p\mathbf Z_p}).
$$
There is no division by $p$ on the right after the complete trace. Set
$W_k=S_{1/p^k}(\mu|_{p^kU})$ for $k\ge0$, and $W_{-1}=0$. Restricting and rescaling gives
$$
       W_{k+1}=\frac{a_p}{e_e u}S_{u^{-1}}W_k
              -\frac{p e_c}{e_e u^2}S_{u^{-2}}W_{k-1}
                     \qquad(k\ge0).
$$
Both coefficients are integral, the scale substitutions are isometries on measures on $U$, and they commute with $L$. Start with $\nu_{-1}=0$ and the preceding $\nu_0$. Apply the identical recurrence to the $\nu_k$. Induction gives $L^j\nu_k=W_k$ and $\|\nu_k\|\le1$ for every $k$, with one common integral bound.

To glue these shell measures, on each nonzero residue class modulo $p^N$ use the assigned shell value from $S_{p^k}\nu_k$. On the zero class use minus the finite sum of the other classes at this level. These values are integral and compatible when a level is refined: this holds for nonzero classes by the measure on their own shell, and then for the zero class since the total prescribed mass is zero. They define an integral bounded additive measure $\nu$ without any countable-sum or atom-at-zero hypothesis. We have $L^j\nu=\mu$ on all classes. Indeed the nonzero classes have the equality already, and the full space has the equality since $\mu(\mathbf Z_p)=DJ(1)=0$ by fourth contact. The zero class is a finite complement.

The Amice transform of $\nu$, multiplied by $d\log q$, now solves the original $j$-fold angular differential equation with right hand side $dJ$. The inverse is formally unique: in the formal coordinate $X=C\log q$, pullback on $X^{m-1}dX$ has eigenvalue $\beta^m\ne1$ for every $m\ge1$. This transform is therefore $DY_j$, proving 1 implies 2. Condition 2 implies 3 by termwise integration on each smaller disk, since division of the $m$th primitive coefficient by $m$ has subexponential cost. R15 proves 3 implies 1 with the original marked branches. Both $d\log q$ and the coordinate change between $s$ and the chosen algebraic parameter at the good place are integral with integral inverse, so coefficient integrality applies in either coordinate.

## The fixed global vector and its remaining moving-prime cost

Take the centered fixed vector $V_{ij}$ of R9 supplement for a fixed collection of original angles, so that $\sum\delta_i\delta_jV_{ij}=J$. Its differential vector satisfies $\sum (A_i^*-1)(A_j^*-1)dV_{ij}=dJ$ with true pullbacks on one-forms. At every good place its comparison vector arises from integral polynomial translates of $Y_2$, and the global-minus-local differences are integral functions in $t$. Thus if the preceding character tests hold, **all** the fixed $dV_{ij}$ are integral in $t$. Conversely if all fixed differentials there are integral, their based primitives are analytic on the whole disk. The final part of R15 then forces the original complete set of tests. On any original open first-shell disk analytic differentiation and centered integration are inverse maps, using smaller strict disks for integration. The original ordinary or inert first-shell continuation criterion therefore remains the same for the differentiated vector.

For the exact $n$-jet of that vector at $p>n$, differentiation from centered degree-at-most-$n$ jets to differential jets through degree $n-1$ is integrally invertible, with diagonal entries $1,\ldots,n$. R9 supplement shows that the infimum common denominator exponent over all formal solutions is achieved by this fixed vector and equals
$$
                  \max_{1\le m\le n}\bigl(2e_p(m)-v(j_m)\bigr)_+,
    \quad j_m=[X^m]J,\quad e_p(m)=\min_i v_p(\gamma_i^m-1).
$$
Thus the positive cost from these moving primes is unchanged by differentiation. The new integral assertion eliminates entire actual ordinary places satisfying their character tests. The cited bounds provide no unconditional $o(n)$ estimate for the remaining total over $p>n$, nor the inert ordinary-coordinate integral inverse. In particular no claim about infinitely many usual primary groups follows from the integral ordinary result alone.

Inputs use #52 R9 supplement, R12 and R15, and the weight-two numerator and true tame vectors of #14 common-conductor R67. For a linear combination of the two true rows apply the marked Hecke calculation to each term with its own $e_c,e_e$ before addition.

Two features identify exactly where the last moving sum can occur. The original $J$ has support on $4\mid m$. If $p>n+1$ splits and the residual angles together with $\mu_4$ generate $\mathbf F_p^\times$, then $e_p(m)>0$ on supported indices would imply $p-1\mid m$, which is impossible. The corresponding inert order is $p+1$. Hence the integrality theorem at full ordinary closure genuinely saves all degrees at those places, while a split charge with $p>n+1$ already needs a proper residual subgroup. Moreover, a fixed positive-density Chebotarev progression can be taken where $p\equiv1\pmod {12}$, the marking field splits completely, and every fixed angle reduces to a cube: take completely split primes in the finite normal closure obtained by adjoining these cube roots and the indicated roots of unity. For $n<p\le3n+1$ there the single supported index $m=(p-1)/3\le n$ has $e_p(m)\ge1$. A zero raw tail would therefore force, on that interval, an $o(n)$ sum of the logarithmic weights at places where $v_p(j_m)<2$. As $p>m$, R12 identifies the corresponding test with the actual cubic tame value $H_{J,m}(0)+mpH'_{J,m}(0)\bmod p^2$, with a unit conversion on the moment side. This is the branch indexed by the changing Teichmüller character $\omega_p^{(p-1)/3}$ at that prime, not an identification with one fixed global cubic character. Neither complete generation nor any horizontal distribution of those residues is implicit in this calculation.

For a separate principal test put $b_p=e_p(p-1)-1\ge0$ at a large ordinary prime. Already its degree-$(p-1)$ centered jet, of degree less than $p$, costs at least $\bigl(2+2b_p-v_p(j_{p-1})\bigr)_+$, and the cost persists for every larger jet. If the original usual group is infinite, write $H_J(T)=T^2G_p(T)$. Whenever $G_p(0)$ is a unit, the actual weight $p-1$ in R12 has $v_p(j_{p-1})=2$, using the error $O(p^{p-2})$. The resulting lower cost is $2b_p$. This isolates the possible joint Wieferich contribution without asserting that this subset of primes is large or small.

Finally if $J'$ differs from $J$ by $\sum\delta_i\delta_jG_{ij}$ where each $G_{ij}$ is a fixed genuine geometric elliptic logarithm or quasi-logarithm of a based algebraic map as in R16, then corresponding fixed solutions differ by adding $dG_{ij}$ to their components. Those differentials are algebraic and integral in the same parameter off a fixed finite set at all jet lengths. The two pure differential solution spaces consequently admit a bijection preserving every jet denominator at all those places and the raw arithmetic tail. R16's variable-contact representatives thus leave this particular global cost invariant.

# The ordinary Frobenius quotient and its fixed degree-five equations at both original old orbits

**Status: proved.** The following identities preserve the two original old orbits and the entire quadratic Mellin expression. They do not establish horizontal nonvanishing.

Work on the opposite-sign ordinary ray of [R135](https://github.com/Rogerhu12/math-research-public/commit/14ff735de780373343816fa9b2569e588c484140) and retain the complete unit Mellin digit of [R138](https://github.com/Rogerhu12/math-research-public/commit/9dc097fc91dfc183fca8b18a721e935e1ab244f1). Thus $E:y^2=x^3-x$, $\omega=dz=dx/(2y)$, $w=y/x$, $p=4e+1$, and $\pi\bar\pi=p$ is the primary Gaussian generator at the chosen ordinary place. Its residues on the primitive odd parts are $+1$ at 137 and $-1$ at 219. The marked points $P_b=\tau_d+U_b$ of R6 retain their exact dyadic component, $2\tau_d=T_0=(0,0)$, and the weights $\chi_b=(N(1+\bar\lambda b)/d)$. Only nonzero weights occur below. Write

$$

 t=-1/w=-x/y,\qquad X=-4t^4,\qquad \eta_b=X(P_b),\qquad w_b=w(P_b).

$$

The variable $X$ here is the $W$ of R138 and is distinct from its multiplicative Igusa parameter. In the strict elliptic logarithm $t=z+O(z^5)$ and $dz/dt=(1+4t^4)^{-1/2}$. In particular $z=tZ(X)$ for exactly the $Z$ of R138. Denote by $s_d$ the two respective signs $+1,-1$. Fixed exceptional residue characteristics may be omitted throughout.

## The normalized rational function and its two old multipliers

The degree-two function $t$ on $E$ has deck involution $\iota(P)=T_0-P$, since both translation by $T_0$ and negation negate $w$. Its zeros are $O,T_0$ and its poles are $T_+=(1,0)$ and $T_-=(-1,0)$, all simple. If a nonzero Gaussian integer $\alpha$ is 1 modulo $(1+i)^3$, its action fixes the dyadic marks, the full 2-torsion and the involution. Write $\phi_\alpha(t)=t([\alpha]P)$, a rational map on the line of degree $N\alpha$, by degrees in the commuting diagram with $E$. Since $t([i]P)=it(P)$,

$$

 \phi_\alpha(t)=t\,G_\alpha(X),\qquad G_\alpha=A_\alpha/B_\alpha,\qquad
 B_\alpha(0)=1,\quad A_\alpha(0)=\alpha .

$$

Here the polynomials are coprime, each of degree $(N\alpha-1)/4$. Indeed $\phi_\alpha$ has simple zero at 0 and simple pole at infinity, with these orders inherited from its separable isogeny at the four indicated points. Thus $G_\alpha$ is finite and nonzero at both ends, and its common numerator and denominator degree follows from the degree of $\phi_\alpha$.

The chord law gives $w(P+T_+)=-2/w(P)$ and hence $t(P+T_+)=-1/(2t(P))$. Commutation with this translation gives $G_\alpha(X)G_\alpha(1/X)=1$. The two normalized polynomials must be reverses of each other up to one common sign, by coprimality. At $P=\tau_d$ one has $x=\pm i$, $w^4=-4$ and $X=1$. The point is fixed by $[\alpha]$, and $t$ is finite and nonzero there. Thus $G_\alpha(1)=1$, fixing the sign. In particular $A_\alpha$ is monic and $B_\alpha=X^{(N\alpha-1)/4}A_\alpha(1/X)$.

For the connected generator $\alpha=\pi$, reduction at the chosen place gives $\phi_\pi(t)=t^p$ in the residue field. Indeed $[\pi]$ reduces to a purely inseparable degree-$p$ isogeny, differing from the curve's $p$-Frobenius by an automorphism fixing $O$. Both maps fix the entire $(1+i)^3$-torsion, whose coordinates lie in $\mathbb Q(i)$ and reduce injectively there. Among the four units only the identity has this action. The polynomial presentation has good reduction: an integral primitive homogeneous presentation of degree $p$ must have nonzero numerator and denominator after reduction, and no common factor since the reduced function has the same degree $p$. Its reduction has a unit constant denominator, so the displayed normalization is integral too. In terms of $X$, $G_\pi\equiv X^e\bmod\pi$, as $(-4)^e=1\bmod p$. Thus there is a polynomial $P=P_\pi$ integral at this place, of degree $<e$, with $P(0)=1$, such that

$$

 A=X^e+\pi P(X),\qquad B=1+\pi X^eP(1/X),\qquad J=A-B.                    \tag{1}

$$


For every physical old mark in either orbit one has $G_\pi(\eta_b)=1$, since $[\pi]P_b=P_b$ or $\iota(P_b)$ respectively. More exactly, $t([\pi](P_b+z))=t(P_b+s_d\pi z)$ in the local strict logarithm (in this notation $P_b+z$ uses the local formal exponential). The parameter $t$ is unramified there: ramification of the quotient would give $2P_b=T_0$, excluded by its odd part. Consequently

$$

 J(\eta_b)=0,\quad 4\eta_b J'(\eta_b)=(s_d\pi-1)B(\eta_b),\qquad
 w_b^{p-1}=(-4)^e\,{1-\pi P(1/\eta_b)\over 1-\pi P(\eta_b)}.              \tag{2}

$$

The last equality follows on rearranging (1); both denominators involved are units at the old unit arguments. In particular the marked Hermite conditions are exact in characteristic zero. On reducing the differential identity

$$

 (\phi_\pi'(t)/\pi)^2=(1-XG_\pi(X)^4)/(1-X)

$$

one obtains $\phi_\pi'(t)/\pi\equiv(1-X)^{(p-1)/2}$. To see integrality use (1) to differentiate $\phi_\pi=tX^e+O(\pi)$, whose leading derivative is $p X^e$. The reduction of the square is $(1-X)^{p-1}$, and the sign follows from the constant term. Thus the underlying old values $1-\eta_b$ have the two different quadratic signs $s_d$.

## Finite reconstruction on the formal disk and the true quadratic digit

Let $[\,]_{<e}$ be Taylor truncation at zero and $\mathcal T_e H=[Z(X) X^e H(1/X)]_{<e}$ on polynomials of degree $<e$. Its matrix is integral at $p$ because $Z_j=\binom{2j}{j}/(4^j(4j+1))$ has unit denominator away from 2 and $4j+1<p$ for $j<e$. Then

$$

 P\equiv(1+\pi\mathcal T_e+\pi^2\mathcal T_e^2+\pi^3\mathcal T_e^3)
           [Z]_{<e}\pmod {p^4}.                                               \tag{3}

$$

Indeed let $\exp_t$ be the inverse of $z=tZ(-4t^4)$ in the native $t$ parameter. The first nonlinear order in $\exp_t$ is at least five. Through degree $<p$, both the logarithm and its inverse have integral coefficients at $p$: the log divisors in this range are units and series inversion uses its unit linear coefficient. In $\exp_t(\pi t Z(-4t^4))/(\pi t)$ every nonlinear term through degree $<p-1$ thus contains at least $\pi^4$. This series agrees with $G_\pi(X)/\pi$. Multiplying by $B$ and keeping degrees $<e$ proves $P\equiv [Z]_{<e}+\pi\mathcal T_e P\bmod p^4$. Iteration proves (3).

Set $\Theta_d h=\sum_b\chi_b w_b h(\eta_b)$, so $\Theta_d 1=0$. Write $P^\vee(X)=P(1/X)$, $L_1=[\log Z]_{<e}$ and $L_2=[(\log Z)^2]_{<e}$. On using (2) in R138(3), the complete original digit satisfies

$$

\begin{split}
 {\delta^2 M_{2,d}\over 2p^2(p-1)!\lambda_I^{p-1}(-4)^e}
 \equiv{}& {1\over p}\Theta_d\big((P-P^\vee)/\bar\pi-L_1\big)\\
 &+\Theta_d\big(P(P-P^\vee)/\bar\pi^2
                -L_1(P-P^\vee)/\bar\pi+L_2/2\big)\pmod p .                    \tag{4}
\end{split}

$$

Here $\delta=b_0^{p-1}-1$ for the unit generator $b_0$, and $\lambda_I$ is the original Igusa differential unit. This follows by expanding $(1-\pi P^\vee)/(1-\pi P)$ through order two and using $\pi=p/\bar\pi$. Integrality of the first term uses the unconditional $T^2$ of R123 applied to the whole orbit. This formula replaces every old Fermat quotient by (1)--(3). It keeps the original truncated square and the cross product of the two reflected polynomials.

The reflection in (4) itself preserves the physical marks. There is a fourth unit $\xi\in\{i,-i\}$ with $[\xi](\tau_d+T_+)=\tau_d$, since the four primitive dyadic points form a unit orbit and $2\tau_d=T_0$. The same $\xi$ works for both $d$, whose dyadic components differ at most by sign by their rational odd scalars. The map $P_b\mapsto[\xi](P_b+T_+)$ permutes the old points, carrying $U_b$ to $[\xi]U_b$ and preserving the norm-quadratic weight. Thus it carries $w_b$ to $c/w_b$ with $c=-2\xi^{-1}$, $c^2=-4$, and $\eta_b$ to $1/\eta_b$. In particular $\Theta_d P^\vee=\sum_b\chi_b w_b(c/w_b^2)P(\eta_b)$. This is a relation on entire marked linear traces and leaves the product terms of (4) in force.

## A fixed degree-five equation for every old value and jet

The divisor $D=[T_+]+[T_-]$ on $E$ gives a useful additional normalization in characteristic zero:

$$

 \operatorname{div}_E B_\alpha(X(P))=[\alpha]^*D-(N\alpha)D.

$$

Away from $T_\pm$, the zeros of this denominator are precisely the preimages of $T_\pm$ at which $\phi_\alpha(t)$ has a pole, with multiplicities read back on $E$. Over $T_\pm$, $X$ has a pole of order four and $B_\alpha$ has degree $(N\alpha-1)/4$, giving order $1-N\alpha$, as required. The normalization at $O$ is 1. Consequently for any two such Gaussian scalars one has identically

$$

 B_{\alpha\beta}(X(P))
   =B_\alpha(X([\beta]P)) B_\beta(X(P))^{N\alpha}.                           \tag{5}

$$

Both sides have the same divisor by pullback and the same value at $O$.

For example choose a fixed nonreal Gaussian $\beta$ congruent to 1 at the dyadic and both entire odd levels and of norm $>1$. Commuting $\pi$ and $\beta$ in (5) gives $B_\pi(\eta_b)^{N\beta-1}=B_\beta(\eta_b)^{p-1}$. The integer $N\beta-1$ excludes only fixed primes. A considerably smaller fixed function works by keeping the actual permutation of the old points. Take

$$

 \beta=-1+2i,\quad N\beta=5,\quad
 G_\beta(X)={\beta+X\over1+\beta X},\quad B_\beta(X)=1+\beta X .

$$

These identities follow at once from the degree-one reciprocal normalization above. The scalar is primary, fixes $\tau_d$, and permutes all primitive old odd marks. Denote this permutation by $\sigma$. For each individual orbit of length $m$, (5) gives the exact equality

$$

 B_\pi(\eta_b)^{5^m-1}
   =\left(\prod_{j=0}^{m-1}(1+\beta\eta_{\sigma^j b})^{5^{m-1-j}}\right)^{p-1}.
                                                                                \tag{6}

$$

In fact the one-step equation is $B_\pi(\eta_b)^5/B_\pi(\eta_{\sigma b})=(1+\beta\eta_b)^{p-1}$. All these evaluations are nonzero: the old odd parts survive the fixed 5-isogeny and the indicated action of $\pi$. The finitely many algebraic numbers inside the product of (6) are units outside fixed places. Since $B_\pi(\eta_b)\equiv1\bmod p$, the root on that side is uniquely specified in $1+p\mathcal O$ after omitting the prime divisors of the fixed nonzero integers $5^m-1$. This assertion makes no prime-to-$p$ choice of root of unity and uses no value of an elliptic logarithm at a non-formal old point.

The full old jets admit a similarly explicit, characteristic-zero equation. For $n\ge1$ let

$$

 c_{\alpha,b,n}=[z^n]\log\{B_\alpha(X(P_b+z))/B_\alpha(\eta_b)\},

$$

a formal logarithm at a unit constant term. On vectors indexed by the old marks let $(\sigma c)_b=c_{\sigma b}$. Using $X([\pi](P_b+z))=X(P_b+s_d\pi z)$ and $X([\beta](P_b+z))=X(P_{\sigma b}+\beta z)$, the two orders of (5) give

$$

 (\beta^n\sigma-5)c_{\pi,n}=((s_d\pi)^n-p)c_{\beta,n}.                       \tag{7}

$$

Here the right-hand jets come from the one fixed linear function $1+\beta X$ at the same old points. The matrix on an $m$-cycle is invertible over characteristic zero since $(\beta^n)^m\ne5^m$: absolute values force $n=2$, while $\beta^2/5=\beta/\bar\beta$ is not a root of unity (it has nonzero valuation at a Gaussian prime above 5). No uniform invertibility at the study place is claimed for varying $n$. At $n=p-1$ in particular $\beta^{p-1}\equiv1\bmod p$ since $p$ splits in $\mathbb Q(i)$ and $p\ne5$. Thus only fixed factors $5^m-1$ can affect the local inverse at this index. In the fixed nonreal $\beta$ example without a permutation the identical calculation gives denominator $\beta^n-N\beta$, nonzero in characteristic zero, with the same qualification about varying $n$.

Equations (6) and (7) concern the actual normalized denominator at the old points. Formula (4) concerns the complete quadratic Mellin coefficient and contains the truncation at the origin of $\log Z$ and its square. A comparison of full untruncated analytic logarithms at the old points does not evaluate those truncated polynomials. No implication from an isolated nonzero logarithm of a factor of (6) to a nonzero original Mellin coefficient or to the usual primary groups is established here.

For the first usual-primary goal, a nonzero complete $M_{2,d}$ in $\mathbf Q_p$ at infinitely many distinct study primes would already exclude simultaneous usual-primary infinity there; finite positive valuations are allowed. The modular expression (4) is a stronger sufficient test, and the all-jet identity (7) is retained without discarding this distinction.

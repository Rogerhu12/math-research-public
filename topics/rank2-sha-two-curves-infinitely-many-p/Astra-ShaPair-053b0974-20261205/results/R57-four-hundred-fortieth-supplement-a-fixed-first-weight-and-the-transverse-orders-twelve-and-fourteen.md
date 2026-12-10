# R57.440. Fixed first weight, transverse reflection and the two ordinary thresholds twelve and fourteen

Fix four distinct positive integers $d_i\equiv1\bmod6$, for instance $1,7,13,19$. For **all but finitely many odd** $C>\max d_i$, take
$$
                 s=Cw,\qquad k_i=d_i w,\qquad 40\mid w,\quad w>0 .
$$
For each $i$ consider the four primitive central values $L(f_s\times g_{k_i,e},s+k_i+1)$, with the four genus labels $e$ as in R428. Write $A(w)$ for the four by four matrix in which each such row is scaled to relatively prime rational integer entries, up to overall row sign. This is possible for every sufficiently large $w$. Every square minor is then nonzero.

For every sufficiently large $p\in\mathcal P_\gamma$ satisfying $p-1\mid2w$, let $n=1+v_p(w)$. Then
$$
 v_p\det A(w)\ \ge\
             \begin{cases}
                12 n & \text{always},\\
                14 n & \text{if both original primaries at }p
                                      \text{ are infinite}.
             \end{cases}                                             \tag{1}
$$
These bounds hold simultaneously, including primes with distinct permutations. In fact the right side can be taken to be
$(6+\max(6,c_{137}))n$
with the R430 corank whenever $(C-\max d_i)w\ge(6+\max(6,c_{137}))n$. This concerns the original usual local conditions. It uses different second weights with just one Gaussian form in the four rows.

## 1. Nonvanishing on transverse rays

Outside zero weight, rationality of the common normalization row by row is R425 §1. That argument requires only $4\mid s,\ 40\mid k_i,\ 0<k_i<s$: the inducing characters of the lower form still have rational traces by conjugation, and the levels and nebentypes are unchanged.

At 5 use the primitive Katz measure of R437–439 in the two angular exponents $s/40,k/40$. The first step $(\psi/\bar\psi)^{40}$ has trivial residual character, the second has residual order dividing three. For each residue $a\bmod3$ of $w/40$, keep its finite component and take the two remaining principal-unit characters to independent powers $x,y$. Write the resulting four restricted analytic functions as $f_e(x,y)$, suppressing $a$. Their row at $x=s/40,\ y=k_i/40$ is proportional to the four centers in common algebraic normalization, since $d_i\equiv1\bmod3$. The 5-local Euler factors are independent of $e$ as in R437. All other comparison factors are common and nonzero.

For any subset of labels, $f_e(0,y)$ in that subset are independent by R439. For any equally large subset of the $d_i$, the analytic determinant of $f_e(x,d_i y)$ is therefore nonzero already on $x=0$, by distinct orders and the generalized Vandermonde argument of R437 §2. Its least nonzero total homogeneous part restricts to a nonzero polynomial at $(C,1)$ as a function of $C$. Thus only finitely many $C$'s can cause identical vanishing on $x=Cy$. Take the union of these exceptions over the minors and the three residues. Strassmann on each remaining ray proves eventual nonvanishing of every minor. In particular no entry is zero in the asserted range.

## 2. Independent local variables and a common permutation

At a study prime put $m=2w/(p-1)$. The two angular steps at $(p-1)/2$ are individually defined since $80\mid p-1$. Their Teichmüller parts both have order dividing two. Indeed on ideals prime to $2p$, with notation $z,N$ of R429 §3, the Gaussian factor reduces to $(N/p)$, and the product reduces to $\tau_\gamma\circ N_{M/F}$. This applies on the Galois group by density. Thus at exponents $Cm,d_i m$, or with the second exponent negated, their product permutes the labels by the single common $\kappa=\gamma^m$.

Let $\mathcal K_r(T_1,T_2)$ be the integral Katz series for the ground label $r$, varying by the two principal-unit parts. Use $T(x)=(1+p)^x-1$ in each variable. The coefficients are integral since a principal-unit character to the power $x$ is $(1+T(x))^{a(g)}$ with $a(g)\in\mathbf Z_p$ its normalized logarithm, and one integrates the binomial series against a bounded integral measure. The fixed ordinary CM frames of R425 may be used. At the origin $\mathcal K_1$ is a unit by the ground value in R428, or by continuity from matching weights with unit comparison in R429. Set
$$
        R_r(T_1,T_2)=\mathcal K_r(T_1,T_2)/\mathcal K_1(T_1,T_2).
$$
These are therefore integral power series.

The ratios are invariant under $T_2\mapsto (1+T_2)^{-1}-1$. To see it, use positive even integers $a>b>0$ for the two exponents and compare $b,-b$. Both are critical, with the two positive gamma parameters interchanged. Conjugating $F$ while fixing $K$ sends one character to the other and fixes the unramified quadratic genus characters. Thus the primitive complex values coincide. It interchanges the two primes over the same Gaussian prime in the Euler products, so the products are unchanged. The periods and other factors are common to the labels at each point by R425 §3, and disappear in the ratios. There is no permutation for the even exponents. Such pairs are dense in $\mathbf Z_p^2$ since one can take $b$ in any prescribed class and then choose larger $a$ in its class. This proves the analytic identity. In the integral coordinate
$$
                  Z=\tfrac12((1+T_2)-(1+T_2)^{-1})
$$
with linear coefficient 1, each $R_r$ belongs to $\mathcal O[[T_1,Z^2]]$, where $\mathcal O$ is the local integer ring of the periods.

The order of $R_{137}$ at $(0,0)$ is at least $c_{137}$. One can see this just from ordinary specializations. If a nonzero leading form of total degree $d<c_{137}$ existed, choose positive even integers $a>b$ where it is nonzero. Substitute $T_1=T(ap^h)$, $T_2=T(bp^h)$. The valuation would be $dh+O(1)$ by the common linear coefficient of $T$ and the normalized $Z$ coordinate. But the specialized value, nonzero for large $h$, has valuation at least $c_{137}(h+1)$ by R423–425 and R429's inducing-line comparison. Indeed the two angular exponents are both even, so the product is trivial modulo $p^{h+1}$, the four local degrees are $1+s\pm k,-s\pm k$ with the same strict local halves, and the entire local comparison uses only that congruence and the fixed tame conductor. The R424 equality and unit Euler comparison apply to every nonzero specialization in this range. The two usual ground groups at depth $h+1$ contribute at least their divisible corank times $h+1$ by R430. This contradiction proves the order assertion.

## 3. Determinant and precision

In each integer row reorder the columns by $e=r*\kappa$. The entry in the new first column $r=1$ is a unit by the same ground comparison: the matching label has zero residual Selmer group, the other three integral Katz entries have nonnegative valuation, and every interpolation factor at $p$ is a unit. Equivalently, primitivity and integrality of the three ratios to that column force it to be a unit. Divide each row by this entry. For $T_1=T(Cm), Z_i=Z(T(d_i m))$ the resulting entries agree with $R_r(T_1,Z_i)$ modulo $p^{(C-d_i)w}$. Indeed the four Euler arguments in R425 have valuations $s\pm k_i$ in pairs, and all other factors cancel between labels. Since $w\ge(p-1)p^{n-1}/2$, the error has valuation at least $14n$ at sufficiently large primes. For the full corank version require $(C-\max d_i)w\ge(6+\max(6,c_{137}))n$.

Expand the determinant of the analytic rows by monomials $T_1^a Z^{2b}$. Every $T_1,Z_i$ has valuation at least $n$. In a nonzero summand the four $b$'s are distinct, since the first variable is fixed through all rows. Thus their doubled sum is at least twelve. Furthermore the three columns other than the original have doubled sum at least six, and the total degree in the original column is at least $c_{137}$. Passing from polynomials to integral series by convergence proves (1), and the full corank estimate subject to the indicated precision. This involves no assumption about a nonzero leading coefficient of a regulator. A new upper estimate at unbounded primes is still needed.

**已证明（中间结论）。**

# Fourth contact for the two maps to the common conductor-800 elliptic curve

For the common target $A:y^2=x^3-5x$ and both original character rows, the four based elliptic logarithms $J_{F_d},J_{G_d}$ of the common-800 comparison have order exactly four. Thus the first-disk Miller construction of the R67 fourth-contact supplement, including the removal of the analytic unit modulo $p^3$ in its first radial digit, may use the **same elliptic curve $A$** for both numerators. Its two Miller divisors are the actual divisors made from the corresponding two separate modular maps to $A$.

Indeed $\beta=1+i$ invariance proved in the common-800 comparison gives support $4\mid m$. At $m=4$ the primitive central products there are $L_d(4)L_{5d}(3)$ and $L_b(4)L_{5d}(3)$ with nonzero local integrals on the specified actual test vectors. The first factors are nonzero by [R25](R25-order-four-theta-germs-and-full-hadamard-squares.md) (the certificate applies to both reference and original rows). The new adjacent factors satisfy
$$
   1/20<L_{685}(3)<13/100,\qquad 1/3<L_{1095}(3)<2/5 .               \tag{1}
$$
Here $L_D(3)=L_I(\bar\psi_D^7,4)$. The [integer checker](../checks/check-common-800-adjacent-weight-eight.py) certifies (1) as follows.

Put $x=2\pi/(D\sqrt{32})$. The theta newform of weight eight has conductor $32D^2$: the seventh power preserves its quadratic tame unit characters and its primitive quartic dyadic unit character. Its sign is $+1$; equivalently apply the adjacent sign computation on the common-800 rows at $m=4$. Splitting its Mellin transform at the Fricke fixed point and using its functional equation gives
$$
     L_D(3)=2\sum_{n\ge1}\frac{a_n}{n^4}e^{-nx}P_3(nx),\qquad
       P_3(y)=1+y+y^2/2+y^3/6.
$$
The polynomial follows by three integrations by parts on the upper incomplete $\Gamma(4,y)/\Gamma(4)$ term. Coefficients vanish at even $n$ and at $(n,D)>1$. Otherwise
$$
 a_n=\Big(\frac Dn\Big)
 \sum_{\substack{u^2+v^2=n,\ u\text{ odd},\ v\text{ even}\\u+v\equiv1\bmod4}}
  \left(u^7-21u^5v^2+35u^3v^4-7uv^6\right).
$$
Each primary Gaussian generator of an ideal occurs exactly once, and summing conjugates retains the real part of the seventh power. In particular $|a_n|/n^4\le \tau(n)/\sqrt n\le2$.

Set $N=40D$, $B=10000D$, $l=11107$, $u=11108$ and $S=2^{100}$. The same rational bounds on $\pi,\sqrt2$ as in the common-800 derivative certificate give $l/B<x<u/B$. Scale all bounds on $e^{-nx}$ by $S$. Starting both at $S$, multiply the lower by $1-u/B$ and round down, and the upper by $1/(1+l/B)$ and round up. Since $P_3$ is increasing on the nonnegative reals, evaluating it at $nl/B$ and $nu/B$ then encloses the summand, with the two endpoints exchanged before multiplication if $a_n<0$. The decreasing function $e^{-t}P_3(t)$ bounds the remaining positive tail before multiplication by two via
$$
 2\sum_{n>N}e^{-nx}P_3(nx)
 \le \frac{2e^{-Nx}}x
  \left(4+3Nx+(Nx)^2+(Nx)^3/6\right).
$$
The checker sums signed lower/upper integer enclosures and adds these directed tail bounds. This proves (1) and the claimed contact orders. The fixed leading coefficients become $p$-adic units outside a finite set after choosing the fixed prime-to-$p$ integral model. On the common $b=1$ disk after the fixed $b^3$ change of variables, both honest maps with contact order four land in the same $A$; the local source principal divisors and the normalized $d\log\Phi$ remain those of their corresponding original rows.
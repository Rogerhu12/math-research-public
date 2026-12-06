# An integral bound on the unit-cell coordinates of the original dilation module

Fix either $d=137$ or $219$ and one sufficiently large ordinary split study prime $p=\pi\bar\pi$, oriented by $v_p(\pi)=1$. Use the original integral Igusa frame and put $W=W(\overline{\mathbb F}_p)$. Write $P(X)=\int_{\mathbb Z_p}(1+X)^x\,d\mu_d(x)$ for the actual Amice transform of the signed Jacobi section $P_d$ of R43, including all its old markings. The original annulus identity and fourth derivative give
$$
 \int_{\mathbb Z_p^\times}x^4\,d\mu_d
 =\big(1-\epsilon_d(\pi/\bar\pi)^4/\bar\pi\big)\Omega_p^4P_d^{(4)}(0)
 \in W^\times .                                                     \tag{1}
$$
Here $P_d^{(4)}(0)$ is $32640$ or $-23040$, respectively, and $\Omega_p$ is a unit. In particular there is $a\in\{1,\ldots,p-1\}$ with $\mu_d(a+p\mathbb Z_p)\in W^\times$, since reducing (1) groups the fourth moment by residue modulo $p$.

Set $q=p^k$, $k\ge1$, $w=1+Y=(1+X)^q$, $R=W[[Y]]$ and $A=W[[X]]$. For $0\le t<q$ the coordinate of a measure $\nu$ in the $R$-basis $(1+X)^t$ of $A$ is
$$
   \int_{z\equiv t\ (q)} w^{(z-t)/q}\,d\nu(z).
$$
Let $\operatorname{pr}_\times:A\longrightarrow R^{\varphi(q)}$ keep the coordinates with $p\nmid t$. For a Gaussian $p$-unit $\alpha$ write $[\alpha]P(X)=P((1+X)^\alpha-1)$ using the chosen split embedding. The true module $V_k$ generated over $R$ by these dilations satisfies
$$
               Y^{p-1}R^{\varphi(q)}\ \subseteq\
               \operatorname{pr}_\times(V_k).                        \tag{2}
$$
There is no power of $p$ in (2), and the exponent of $Y$ is independent of $k$. One can restrict to $dN\alpha\equiv C\bmod q$ for any fixed $p$-unit integer $C$, with any specified congruence away from $p$. The base-coordinate change $w\mapsto w^{\bar\pi^{-k}}$ for the connected Gaussian isogeny preserves $R$ and the ideal $(Y)$.

Choose an integer $B>0$ prime to $p$ and divisible by the requested old modulus. For every $\bar u\in(\mathbb Z/q)^\times$ choose one Gaussian $u$ lifting $\bar u$ at the study embedding, prescribing the opposite coordinate $C/(d\bar u)\bmod q$ and the indicated old congruence by the Chinese remainder theorem. All actual dilations used below are $u+qBj,\ 0\le j<p$; these satisfy all the same conditions.

Use the degree $p-1$ polynomial in $Z$
$$
 L_a(Z;Y)=\prod_{\substack{0\le j<p\\ j\ne a}}
                    \frac{Z-w^{Bj}}{w^{Ba}-w^{Bj}} .
$$
Each $(w^{Ba}-w^{Bj})/Y$ has constant term $B(a-j)\in W^\times$. Thus $Y^{p-1}L_a(Z;Y)$ lies in $R[Z]$. For $x\in\mathbb Z_p$ the specialization $L_a(w^{Bx};Y)$ itself lies in $R$ because each numerator is divisible by $Y$. Its coefficients are continuous integral functions of $x$, as follows from the integral binomial coefficients $\binom{Bx}{h}$ and the fixed unit denominator after removing $Y$. Its constant term is the ordinary Lagrange polynomial $\prod_{j\ne a}(x-j)/(a-j)$, whose reduction in $W/p$ is exactly $1_{x\equiv a\ (p)}$.

For the chosen $u$ put
$$
 G_u=\int_{\mathbb Z_p}(1+X)^{ux}L_a(w^{Bx};Y)\,d\mu_d(x)\in A .
$$
If $Y^{p-1}L_a(Z;Y)=\sum_{j<p} l_j(Y)Z^j$, the exact identity
$$
            Y^{p-1}G_u=\sum_{j<p} l_j(Y)[u+qBj]P                      \tag{3}
$$
exhibits an integral element of the required module. For $t\in(\mathbb Z/q)^\times$ the $(t,\bar u)$ entry of the matrix with columns $\operatorname{pr}_\times G_u$ is
$$
    \int_{ux\equiv t\ (q)} w^{(ux-t)/q} L_a(w^{Bx};Y)\,d\mu_d(x).
$$
Modulo the maximal ideal $(p,Y)$ it is zero unless $t/\bar u\equiv a\bmod p$, in which case it is the reduction of $m_{t/\bar u,k}=\mu_d(t/\bar u+q\mathbb Z_p)$. The $p-1$ residue classes of the columns therefore match bijectively with the $p-1$ residue classes of the rows by multiplication by $a$. Within each matched pair choose representatives $u_*,t_*=a u_*\bmod q$. Writing $\bar u=u_*h'$, $t=t_*h$ identifies that block with the matrix of convolution on the finite $p$-group $H_k=(1+p\mathbb Z_p)/(1+q\mathbb Z_p)$ by $\sum_{h\in H_k}\overline m_{ah,k}[h]$. Its augmentation is $\overline{\mu_d(a+p\mathbb Z_p)}\ne0$. The augmentation ideal of $(W/p)[H_k]$ is nilpotent, so every block is invertible, including $k=1$ when $H_k$ is trivial. The integral matrix over $R$ thus has unit determinant. Multiplying its inverse by (3) proves (2) for the entire disk, including the nonreduced origin.

The projection in (2) keeps the actual additive cells with unit labels, with their full $Y$-series. Its coordinates retain both the complete tame and wild variation of the original signed measure. The values on the omitted cells are unconstrained by this representation. Consequently the assertion alone does not construct a whole-base certificate for the original donor.

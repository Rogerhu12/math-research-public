# Prescribed angular cylinders and consecutive zeros of the two complete diagonal rows

Fix a sufficiently large good split prime $q=\lambda\bar\lambda$, write $O=\mathbf Z[i]$, and put $U_J=(O/\lambda^J)^\times$. Work with the actual unaveraged tables $X^{137,137}_{\lambda^J}$ and $X^{219,219}_{\lambda^J}$. Write $Y_J=X^{137,137}_{\lambda^J}+3X^{219,219}_{\lambda^J}$. All zeros below occur in each of the two rows separately.

Fix $L>0$ and finitely many Gaussian primes $\delta_i$, of pairwise distinct odd rational norms $\ell_i\ne q$, and set $g_i=\delta_i/\bar\delta_i$. The primes may be chosen so each $g_i$ generates $U_J$ for every $J$. In fact prescribe $\delta_i$ modulo $\lambda^2$ to be a primitive root modulo $q^2$ under the selected identification, and modulo $\bar\lambda^2$ to be 1. Dirichlet's theorem on prime ideals in Gaussian ray classes gives infinitely many degree-one prime ideals with a generator in this residue class, by the prime ideal theorem in that ray class and the $O(\sqrt x)$ bound for degree-two primes of norm at most $x$. The reductions of the chosen ratio generate all higher levels since $q$ is odd. Fix the directions after this choice; they may depend on $q$.

**Angular boxes.** Fix $\eta>0$. On a positive-lower-density subset of the multiples $J$ of $L$, the following holds for every sufficiently large $J$ in that subset. For any integers $1\le k\le J$ and $H_i\ge0$ satisfying
$$
       q^k\prod_i\ell_i^{H_i}\ \le\ q^{J/(12+\eta)},                 \tag{1}
$$
and every prescribed $c_0\in U_k$, there is a lift $c\in U_J$ such that
$$
  X_{\lambda^J}^{d,d}\!\left(c\prod_i g_i^{a_i}\right)=0
  \quad (d=137,219,\ 0\le a_i\le H_i).                              \tag{2}
$$
The vertices of each box are distinct. The same levels work for all the allowed $k,H_i,c_0$.

To prove the statement use the level progression of the square-root zero-pool supplement. With $d_*=\operatorname{lcm}(137,219)$ and $B=\operatorname{Im}\lambda^J$, it provides a fixed $v\ge3$ and an odd integer $h=|B|/(2^v d_*)\asymp_{q,L}q^{J/2}$, prime to $q$. For any Gaussian pair $x,y$ both units modulo $\lambda$, the exact section return used there gives
$$
  Nx+Ny=h\quad\Longrightarrow\quad
  X_{\lambda^J}^{137,137}(y/x)=X_{\lambda^J}^{219,219}(y/x)=0.     \tag{3}
$$
Indeed $4d_*h\mid B$, and the doubled-lattice multiplier for $F_d(xz)F_d(yz)$ has degree $4dh$. Common Gaussian primitivity was used to count distinct slopes in that supplement. Formula (3) requires only the two unit coordinates and their norm sum.

Apply N. T. Sardari, *Optimal strong approximation for quadratic forms*, Duke Math. J. 168 (2019), 1887–1927, Theorem 1.2, to the sum of four squares and the odd target $h$. The theorem permits an arbitrary modulus $m$ and a prescribed vector modulo $m$ which lifts to exact solutions at every finite place. For any fixed open real ball on the unit sphere, the required lower bound is $h\gg_\epsilon m^{6+\epsilon}$. Choose $0<2\epsilon<\eta$ and $m=q^k\prod_i\ell_i^{H_i}$. Condition (1) supplies a fixed positive exponent of slack. Fix a real ball avoiding both zero complex coordinates. [Published article](https://doi.org/10.1215/00127094-2019-0007) and [author's theorem statement](https://arxiv.org/pdf/1510.00462#page=2).

In the $+$ and $-$ coordinates of $O\otimes\mathbf Z_q\simeq\mathbf Z_q^2$, take the exact local solution $(x^+,x^-,y^+,y^-)=(1,h,\tilde c_0,0)$, with $+$ corresponding to $\lambda$. Here $\tilde c_0$ is any lift. The norm equation is $x^+x^-+y^+y^-=h$. At each $\ell_i$ use $(1,h,1,0)$ with the minus coordinate at $\bar\delta_i$. At odd split primes this change from the four ordinary integer coordinates is in $\mathrm{GL}_4(\mathbf Z_\ell)$. These vectors give one Chinese-remainder class modulo $m$; no condition $\ell_i\nmid h$ is necessary. At the other finite places any integral four-square representation of $h$ provides an exact solution. The theorem gives $x,y\in O$ with those local conditions and $Nx+Ny=h$. The two entries are $\lambda$-units, $y/x\equiv c_0\bmod\lambda^k$, and $\prod_i\bar\delta_i^{H_i}\mid y$. Thus every $y_{\boldsymbol a}=y\prod_i g_i^{a_i}$ in (2) is Gaussian integral with $Ny_{\boldsymbol a}=Ny$. Formula (3) proves (2).

To check distinctness, equality of two vertex labels would give $\prod_i g_i^{b_i}\equiv1\bmod\lambda^J$ with $|b_i|\le H_i$. Clearing Gaussian denominators gives a difference of two Gaussian integers of complex absolute value at most $2\prod_i\ell_i^{H_i/2}<|\lambda|^J$ by (1). Hence that difference vanishes. Unique factorization at each $\delta_i$ gives $b_i=0$.

**Exact constraints on one raw primitive.** Take one selected generator $g$. Let $Q_J\in\mathbf Q[U_J]$ be the unique augmentation-zero solution to $([g]-1)([g^{-1}]-1)Q_J=Y_J$. Then for every prescribed $c_0$ a lift $c$ in (2) satisfies
$$
 Q_J(cg^a)=Q_J(c)+a\big(Q_J(cg)-Q_J(c)\big)
             \qquad(-1\le a\le H+1),                                 \tag{4}
$$
where $H\ge1$ satisfies (1). The consecutive second differences vanish by the original coefficient equation. One may take $k=\lfloor\kappa J\rfloor$ and $H=\lfloor\nu J\rfloor$ for any fixed positive $\kappa,\nu$ with $\kappa\log q+\nu\log\ell<\log q/(12+\eta)$. At least $\lfloor\varphi(q^k)/(H+3)\rfloor$ of these intervals may be chosen disjoint by taking start residues separated by $H+3$ powers of $g\bmod\lambda^k$. If $64Y_J\in I^4$ as proved for each original self row in the [full self-tower supplement](R99-supplement-the-self-rows-on-the-full-sifted-tower.md) under its cofinite double-vanishing hypothesis, then $64Q_J$ and its slopes are integers, by the unimodular generator change on the augmentation lattice.

There is a two-direction statement on the same raw table. With generators $g_1,g_2$, solve $([g_1^{-1}]-1)([g_2^{-1}]-1)\widetilde Q_J=Y_J$ on the augmentation-zero subspace. The mixed forward differences on (2) vanish. Telescoping over $[0,a-1]\times[0,b-1]$ gives
$$
 \widetilde Q_J(cg_1^a g_2^b)
  =\widetilde Q_J(cg_1^a)+\widetilde Q_J(cg_2^b)-\widetilde Q_J(c)
 \qquad(0\le a\le H_1+1,\ 0\le b\le H_2+1).                         \tag{5}
$$
Every term in (4) or (5) belongs to one solution on the original complete cyclic group. These identities locate long portions of a given primitive above prescribed residue classes. They leave open its value and slope at the exact identity, as well as the whole-fibre sums which give the two principal derivatives.

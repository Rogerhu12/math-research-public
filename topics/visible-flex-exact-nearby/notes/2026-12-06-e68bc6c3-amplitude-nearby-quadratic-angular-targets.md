# Two nearby quadratic rotation targets with full integer and shifted lower bounds

For the 848-node physical scalar trial the reported direct spectral return is around $-.6549312$. A rotation number for an exact closed embedding has not yet been produced. The following two *fixed target numbers* have certified all-order separation. The chosen interval for the subprincipal coefficient is $b\in[.688,.711]$.

| $\alpha$ | $j\|j\alpha\|$ | $\operatorname{dist}(|j(j\alpha-m-\tfrac12)|,[.688,.711])$ |
|---|---:|---:|
| $(-188-\sqrt{154})/306$ | $>.0396$ | $>.0214$ |
| $(-1114+3\sqrt3)/1693$ | $>.0790$ | $>.0284$ |

All assertions hold for every positive integer $j$ and every $m\in\mathbb Z$. The values are approximately $-.6549335740065061$ and $-.6549343458814490$.

Take the primitive equations $A\alpha^2+B\alpha+C=0$ given by $(A,B,C)=(306,376,115)$ and $(1693,2228,733)$, with discriminants $\Delta=616$ and $108$, and signs $2A\alpha+B=-\sqrt{616},+\sqrt{108}$ respectively. If $m$ is a nearest integer to $j\alpha$, then
$$
 1\le |Am^2+Bjm+Cj^2|
 \le|j\alpha-m|(\sqrt\Delta\,j+A/2).
$$
This suffices for $j\ge400$. The smaller $j$ are checked directly with outward dyadic arithmetic.

For the shifted bound put $h=j(j\alpha-m-\tfrac12)$, $x=2m+1$, $y=2j$. The exact numerator is
$$
 N=Ax^2+Bxy+Cy^2=-4(2A\alpha+B)h+4Ah^2/j^2 .
$$
In the first case $N$ is $2$ or $14$ modulo 16. In the second case $N=1$ modulo 4 and $N$ is a square modulo 3. Consequently $|N|\notin(66,78)$ and $|N|\notin(27,33)$ respectively. If $|h|\ge.75$, the required shifted distance is at least $.039$. Otherwise the discrepancy of $|h|$ from $|N|/(4\sqrt\Delta)$ is at most $A(.75)^2/(\sqrt\Delta\,j^2)$. Using $j\ge64$ in the first case and $j\ge96$ in the second gives the stated constants on the entire $b$ interval. The [100-bit certificate](2026-12-06-e68bc6c3-amplitude-nearby-quadratic-angular-targets.mjs) checks the residue sets, endpoint distances and all remaining small integers (including both signs of $h$). The [receipt](2026-12-06-e68bc6c3-amplitude-nearby-quadratic-angular-targets-receipt.json) contains the dyadic interval endpoints.

These targets are choices for a subsequent full optical shooting problem. Finite target proximity does not establish the true rotation number, the transfer normal form or the global nonlinear inverse.

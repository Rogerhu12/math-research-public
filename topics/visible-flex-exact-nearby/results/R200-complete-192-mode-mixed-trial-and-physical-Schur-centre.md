# R200. The complete 192-mode mixed trial and its rational physical 96-dimensional Schur centre

On the actual selected member, the globally constructed 192-mode trial gives a new signed dyadic waist state for all 128 original root inputs. In the original unscaled $Iu$ norm, take physical rows $1{:}128$ at the true waist and split both rows and inputs as $96+32$. For this finite rational centre write $W=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ and $S=A-BD^{-1}C$. The certified strict singular-value lower bounds and graph upper bounds are
\[
 \sigma_{\min}(A)>.00009643859,\quad
 \sigma_{\min}(D)>.000018044897,\quad
 \sigma_{\min}(W)>.000016724476,\quad
 \sigma_{\min}(S)>.00013580074699,\qquad
 \|BD^{-1}\|<1.588038,\quad \|D^{-1}C\|<12.267802 .
\]
The two group sizes refer to the original 96 free even root coordinates and 32 original incoming stable coordinates. The new stable inputs $s_{129:\infty}$ are homogeneous. All free positive outputs to 192, the independent mean and their full negative evolution are included in the trial. The actual PDE estimate still requires a bilateral volume residual and the infinite-dimensional graph.

## The received arrays and exact finite arithmetic

The [original mixed proposal](https://github.com/Rogerhu12/math-research-public/actions/runs/46383399073) completed on attempt 1, job 141727666083, event 5bc5241835f7707a97f929c81d822d3834bebfd1. The [public receiver](https://github.com/Rogerhu12/math-research-public/actions/runs/46387338519) completed on attempt 1, job 141740870946, event 4586a79d06c90da1743a606de78c5f3f5d09deea. Its full 6368-byte canonical receipt has SHA256 db562b7e77b2c7f42c88db5cb6fd2d45b80579924837b5cae812662c64493167. The original science source SHA256 is 5374c0afe3c64853eec0d8b76db54b46ef390f81908a15eba4886ba1d8095c74. The original whole bilateral terminal SHA256 is ca88bfb6f3dfe464ac4bc7d31577a4435c2bcad7f4148b997d2c1e493a9381b0. The complete 385060616-byte provider log had SHA256 9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac.

The [complete receiver](../scripts/fourfold_codazzi_complete192_graph_log_receipt.py), SHA256 79ff541983b99e60e86ea3398561e75f247004fc15789246319f1e5708509195, decoded every chunk of all 865 arrays, 296962048 uncompressed bytes. It checked each shape, compressed and uncompressed hash, all finite entries, the full array header chain, ordered positive reverse chart/link chain and signed state chain. The positive endpoint state at cut 4655 and negative endpoint at cut 3073 have raw SHA256 dc74ac36cb25bef454d3ba0e9a32dcb64636d81681b12ebf5f374f83a88afba9 and 95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac. The positive and negative shared nominal centres agree bit for bit, SHA256 6903593a4132af10a9ab113bf5b96bd1e40a69216ee73afcc754d2067eae07e4. Each original pair of high enclosures satisfies the exact cubed root-port relation, including the original imposed stable direction and all modes through 192. The positive graph traverses 4655 original cells in the correct mixed direction; its common root state supplies the full negative proposal through 3073 original cells with zero midcourse resets. Each chart/link and state at the specified stored cuts was received. Ordinary cuts are 32 cells apart with denser root/terminal ranges.

For the $j$th physical odd state row multiply its signed dyadic entries by exactly $-1/(4j)$ to form the raw $Iu$ output. The [exact matrix arithmetic](../scripts/fourfold_codazzi_waist_receipt_arithmetic.py) verifies strict lower singular bounds on $A,D,W$ by rational positive definiteness after numerical congruence proposals. For the [finite Schur calculation](../scripts/fourfold_codazzi_negative_dense192.py), a dyadic proposal $X$ for $D^{-1}C$ has exact Frobenius residual $\|DX-C\|_F<9.056386\,10^{-19}$. Hence
\[
 \sigma_{\min}(S)\ge\sigma_{\min}(A-BX)
                 -\|B\|_F\|DX-C\|_F/\sigma_{\min}(D).
\]
The full rational result exceeds the displayed bound. The two graph norms use the separate rational proposals $X,Z$ for $D^{-1}C,BD^{-1}$ and exact upper bounds on $X,Z$ plus $\|DX-C\|_F/\sigma_{\min}(D)$ and $\|ZD-B\|_F/\sigma_{\min}(D)$ respectively. The finite matrix uses 128 physical rows; rows 129–192 are reported as their own outgoing map.

Comparing this centre with the earlier full 128-mode trial centre gives operator upper bounds
\[
 \begin{pmatrix}7.429\,10^{-13}&3.81\,10^{-14}\\
                 2.098\,10^{-13}&.000161341310317\end{pmatrix}.
\]
The latter entry is an upper bound on the change in the physical $97{:}128$ square. It does not give a lower bound on the difference or on a PDE approximation error. For this new centre separately, if every one of the four actual omitted block operators is eventually bounded by $8\,10^{-6}$, the whole perturbation is at most $1.6\,10^{-5}$. Both $D'$ and $W'$ then remain invertible and $\sigma_{\min}(S')>.000000724476$. Indeed apply $W'$ to $(x,-D'^{-1}C'x)$ and use the lower bound for $W'$.

## Endpoint directions, both means, and the outgoing block

The two operator upper bounds for the raw physical $Iu$ output on $129{:}192$, from each original input group in order, are $6.665\,10^{-18}$ and $.000359749205$. This is an output on the reverse/trial graph only. It needs the true incoming inverse, outgoing restriction and integration with all $>192$ feedback to enter a 96-dimensional Schur complement. The separate old-circle even waist mean of the trial has respective group upper bounds $2.358791\,10^{-14}$ and $1.527009\,10^{-16}$.

The same archive independently supplies the complete positive terminal state. Write $U,V$ for its 192 odd/even rows and $Z$ for its independent even mean. In each input group the receiver evaluates
\[
 D_e=\max_{p\in\{.1428571428570,.171097772394\}}\|U+pV\|_F
       +.000002522949\|V\|_F,\quad
 g=\|Z\|_F+.000001083805\|V\|_F,\quad
 B_e=\bigl((D_e+.000001083805\,g)^2/.14+g^2\bigr)^{1/2}.
\]
The resulting true nonmean Robin residual, mean residual, combined boundary data and unscaled waist fee are

| Original inputs | Nonmean Robin | Independent mean | $B_e$ | Unscaled waist fee |
|---|---:|---:|---:|---:|
| 96 | $3.783439\,10^{-13}$ | $1.451859\,10^{-17}$ | $1.011167\,10^{-12}$ | $1.131960\,10^{-16}$ |
| 32 | $3.830700\,10^{-32}$ | $1.469995\,10^{-36}$ | $1.023798\,10^{-31}$ | $1.146100\,10^{-35}$ |

These are upper bounds. The last column is the original terminal-to-waist fee $7.83(1.938748)(.000005422)B_e/.73524916$. The physical projected WPL, the joint characteristic primitive/mean readout and the independently normalized input keep their own factors. The archived centre and the true boundary term do not give the missing volume costs, the true root versus midpoint trial correction, or an infinite feedback inverse.

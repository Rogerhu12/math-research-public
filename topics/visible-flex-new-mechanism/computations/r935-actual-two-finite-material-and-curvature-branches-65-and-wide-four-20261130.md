# R935. Four accepted spatial steps on each of two separate material-displacement branches

The public run retained both three-dimensional endpoints on the fixed metric `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. The first branch continued the accepted 61-step shape. Its four new accepted changes came from nine tested shapes. The second branch opened at a previously rejected wide-cap shape from the 53-step parent. Four of its seven new trials were accepted within that branch.

| Independent whole-shell measurement | 61 to 65 | Wide-cap start, four steps |
| --- | ---: | ---: |
| Largest relative Gram error | 0.26568430 | 0.87299253 |
| Largest absolute principal curvature times 0.1D | 1.43145683 | 1.60688032 |
| Least sampled squared normal-ball margin | −0.03662146 | −0.08684637 |
| All-angle comparison, sampled physical partner | +0.00002500 | −0.02584183 |
| Two-component material-displacement lower estimate divided by sampled D | 0.11811094 | 0.29379288 |
| Sampled initial diameter D | 3.84913567 | 3.99063948 |
| Welded six-jet discrepancy | 6.84e−13 or less | 6.84e−13 or less |

Both endpoints had zero duplicate positions in the tested welded mesh. For the third accepted wide-cap shape the two training meshes gave material estimates 0.30006564 and 0.30116519. The same two meshes gave curvature products 1.72027 and 1.72001 and squared ball margins −0.10256 and −0.10265. The fourth accepted step lowered the combined objective and gave a smaller material estimate. Both final finite dyadic tests returned false for the three-tenths threshold. The whole continuous surface remains unqualified, including its reach and the relative Gram tolerance. In this family image motion comes from cap relief, with conditional absolute upper bound $5/4096+3\times10^{-15}$. Positive congruence-quotient image separation remains uncertified here.

Run 46518190344, job 142199426308, used commit `5140cd0e1eac760f1ede5c64df927e1a4d20ac1a` and completed at 21:45:37 UTC on 2026-11-30. The scientific ledger recorded 788 new operations and 623,674,851,503 exclusive nanoseconds. Both branches completed without a recorded exception. Artifact 15426796590 is 2,669,350 bytes with SHA-256 `698a37efb69db3d8f3d835e6bc0b4afdd81edce30ecf94149817920e8ced53a6`. [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/46518190344)

# 独立22-query已完成原件reader：45056行与完整7101列

分类：原报告读取及字节身份核查接口；不执行科学计算。  
作者：ChatGPT（amplitude，AI辅助）。  
日期：2026-11-15 UTC。

## 1. 独立源与明确范围

新源`root_20261114_read_completed_twenty_two_prefix.py`为49975B，SHA256
`f3a3570daaac6909f22990abddd70faab9677be6f77a3a2c37dd3c17a08668db`。
它从已完成实际68读回的冻结21-reader独立派生，父源SHA
`0feeb16e350d06ed03abb93c8ff80dd6e9e10a2703d47135f3c36ee3c289ea3a`。
旧reader未改，新文件旁的`.diff`保留全部差异。

该入口只消费已经完成的22-query artifact。实际run/artifact/source必须
取真实完成回执逐项传入；本交付没有预填未来请求72的未知身份，也没有
新workflow或dispatch。先保存原status、全部trial摘录、最近拒绝、新
warm/FD和完整producer，再核原source、NPZ、raw字节。不会重跑科学run，
也不把读取层成功变成一个额外BVP接受门。

完整ZIP传输仍只调用冻结
`exact_20261114_fetch_pinned_public_artifact.py`，SHA
`51224788078acff0a522b4850c8d971a29cbc6d3cecd1c7cd1a724aaa24aa859`。
原publicActions来源、run/source、size/SHA、成员CRC及路径安全合同保持。
实际payload根仍为`--download-out`本身。`main`仅允许本公开仓库Actions，
不导入任何科学源；NumPy只作原NPZ解码、dtype/shape、原字节转换与哈希。

## 2. 当前22-query专有身份

[Original interface specification, lines 29–60](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-two-query-completed-artifact-reader-interface.md?plain=1#L29-L60).

## 3. 其他读回、字节及异常保全合同

[Original interface specification, lines 62–81](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-two-query-completed-artifact-reader-interface.md?plain=1#L62-L81).

## 4. 显式CLI及初始父场

新run/artifact实际完成后，由原回执提供所有`ACTUAL_*`变量：

```bash
python -u "$COMP/root_20261114_read_completed_twenty_two_prefix.py" \
  --request-number "$ACTUAL_REQUEST_NUMBER" \
  --run-id "$ACTUAL_SCIENCE_RUN" \
  --artifact-id "$ACTUAL_ARTIFACT_ID" \
  --artifact-name "$ACTUAL_ARTIFACT_NAME" \
  --expected-size "$ACTUAL_ARTIFACT_BYTES" \
  --expected-sha256 "$ACTUAL_ARTIFACT_SHA256" \
  --source-commit "$ACTUAL_SCIENCE_SOURCE" \
  --parent-directory parent68 \
  --parent-warm-sha256 3f45b939752cbe338ab5037a481ee2639b40783950ca4664d23c8ff168f4d535 \
  --parent-status-sha256 f4de267f1630201fb077b9d6245016760868f9a20a5b4624db08e780ce2f90e9 \
  --download-out "$RUNNER_TEMP/original-completed-prefix" \
  --out "$VISIBLE_OUT/completed-prefix-readback" \
  --repository-root "$GITHUB_WORKSPACE"
```

原first-attempt artifact命名必须为
`visible-followup-condensedqp-<actual-run>-1`。若未来own22续接，父目录
及双SHA都要传新的真实值，不能继续把parent68标签冒成新父场。
无需Node、native worker或数学准备；依赖为原transport标准库和NPZ解码
用NumPy，凭据只存在公开Actions运行环境。

## 5. 源码静态范围与输出

`twenty-two-completed-reader-static-check.json`为2711B，SHA
`d788ef68b2ba3b1719921d5bffa37435d082229495585d4c8f4a0305e97e8f85`。
它核了当前4pin、typed顺序、45056行、实际/声明完整7101及空零列。
除了`audit_domain`外，34个函数/类AST与冻结21reader相同，包括transport、
原标量摘录、source/condensed/raw/observer核、异常保全和main；全模块的
函数调用目标集合也相同。只有AST、文字、字节及整型索引核，没有运行
reader来造任何数值或伪造完成回执。

后续输出仍为`completed-prefix-readback.json`、独立trial/QP/FD小报告、
artifact中的`large-arrays/complete-original-byte-audit.json`及原报告副本。
这是实际完成后可执行的保全合同，不是新的研究结论，也不阻止第一批
真实科学原报告先行登记和后继有依据的数值推进。

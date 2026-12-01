# Comparative Judgment Method & Related Works

**Author:** Wei Hua (花潍), independent researcher
**ORCID:** [0009-0003-3040-0750](https://orcid.org/0009-0003-3040-0750)
**Contact:** topyeah@163.com

---

## Purpose of this repository

This repository serves as a **public, timestamped record of authorship** for two works. Git commits carry server-verifiable timestamps; the SHA-256 manifest below provides content-integrity commitments. No preprint platform approval is required for a record to exist here.

## Works

### 1. The Comparative Judgment Method — Methodological Paper Report
A methodological framework for auditable text judgment: ternary decomposition (information | condition | result), collision alignment, and residual bucketing. Includes experimental validation (structural simulation N=40,000 x 2; three-arm ablation; 1,802-document corpus test).

- English PDF: `papers/comparative_judgment_method_en.pdf`
- Chinese PDF: `papers/comparative_judgment_method_zh.pdf`

### 2. Why Mathematics Works — Wigner's Question
An essay addressing the unreasonable effectiveness of mathematics in the natural sciences.

- English PDF: `papers/why_mathematics_works_wigner_question_en.pdf`

## Open data

`data/` contains a de-identified statistical summary, reproducible simulation suite, verification log, and README. See `data/README.txt`.

**Data-access statement:** The complete raw session logs (34.6 MB JSONL) contain confidential material and are not published. A SHA-256 fingerprint is committed in `hashes/SHA256SUMS.txt`; integrity can be verified on request against the author's copy. De-identified aggregate results and reproducible code are public.

## Integrity

All published files are committed to SHA-256 in `hashes/SHA256SUMS.txt`. Verify with:

```
sha256sum -c hashes/SHA256SUMS.txt
```

## AI-use disclosure

AI-assisted tools were used for drafting, translation, and document formatting of these works. The author reviewed, verified, and takes full responsibility for all content.

## Context: AI, screening cost, and the intended role of this work / 背景：AI、审核成本与本方法的定位

EN. Both works in this repository were written with AI assistance and did not enter publication through eight preprint platforms. This section records the reasoning behind that outcome and the role this method is proposed to play. It is context, not a claim extending the timestamp record above.

AI in the real world. AI-generated text is growing faster than the systems that evaluate it. The bottleneck has moved from production to assessment.

The conflict. Screening is cheap; reading carefully is expensive. Under a surge of submissions, platforms reached for the cheapest available filter — whether a work was AI-generated — replacing an evaluation of content with an evaluation of origin. Science asks only whether a claim is correct and whether the evidence supports it.

The cost constraint, stated fairly. This was not malice: with seconds per submission, a cheap proxy is rational. But it solves "we cannot afford to read" by sacrificing "reading correctly." When genuine value is sparse, even a 1% false-rejection rate removes almost all of it from the pool — the platform sees efficiency, science absorbs the loss.

Where AI's value should go. Not into detecting who wrote a text — that filter adapts poorly — but into lowering the cost of reading the text itself. If machine-assisted first-pass review can break a claim into checkable items (information, condition, result, residual), case-by-case content evaluation becomes affordable again. This method is offered as a candidate infrastructure for that shift: it emits a directional reading with ε and an explicit residual bucket, so undecidable cases are flagged rather than discarded.

中文. 本仓库两篇论文均由 AI 辅助撰写，未能在八个预印本平台进入发表流程。本节记录这一结果背后的推理，以及本方法被期望发挥的作用。这是背景说明，不扩展上文时间戳记录所证明的范围。

AI 在现实世界的作用。 AI 生成文本的增长速度超过了评估它的系统。瓶颈已从生产转向评估。

社会的矛盾冲突。 筛查便宜，细读昂贵。面对投稿激增，平台采用了最便宜的过滤器——判断作品是否由 AI 生成——把对内容的评估替换成了对来源的评估；而科学只问主张是否正确、证据是否充分。

审核成本考量的无奈。 这并非恶意：每篇只有数秒预算时，廉价代理指标是理性选择。但它以牺牲"审对了"来解决"审不起"。当真正的价值极为稀疏时，即使 1% 的误杀率也几乎将其全部抹去——平台看到效率，科学承受损失。

AI 真正价值应发挥之处。 不在检测文本是谁写的——这类过滤器难以跟上适应性变化——而在降低阅读文本本身的成本。若机器辅助的初筛能把主张拆成可核对项（信息、条件、结果、残差），逐例内容评估便重新可负担。本方法作为这一转向的基础设施候选而提出：它输出带 ε 的方向读数和显式残差桶，使无法判定的情形被标记而非丢弃。

## License

All content is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) unless otherwise noted.

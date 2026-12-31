![2027](assets/2027.png)

[底下有中文 ↓](#中文版本)

# On the Resolution of 2026

*A cross-year preprint in one act.*

## Abstract

We prove that there is exactly one natural number n > 2026 satisfying n − 2026 = 1, namely n = 2027. Independent replication by the universe is scheduled for midnight in Beijing.

## Theorem

The unique natural number n > 2026 with n − 2026 = 1 is n = 2027.

**Proof.**
*Existence.* Set n = 2027. Then n > 2026 and n − 2026 = 1. ∎

*Uniqueness.* If n and m both satisfy the hypotheses, then n − 2026 = 1 = m − 2026, hence n = m. ∎

**Corollary.** 2027 is not a matter of opinion. ∎

**Remark.** 2026 was reviewed and found to be exactly one short. We wish it well in its retirement.

## Artifacts

| Artifact | Description |
| --- | --- |
| [paper.pdf](paper.pdf) | The paper, typeset for maximum authority. |
| [paper.tex](paper.tex) | The source. The proof survives recompilation. |
| [proof.lean](proof.lean) | Lean 4 formalization. Run lean proof.lean to check it. |
| [verify.py](verify.py) | Empirical referee: standard library only, Beijing time. |
| [CHANGELOG.md](CHANGELOG.md) | 2026 deprecated; 2027 released. |
| [LICENSE](LICENSE) | MITNC-1.0. |
| [index.html](index.html) | Download the repository, extract it, and open in a browser: a countdown and fireworks page. |

## Verification

`python verify.py` prints `WAIT` before 2027-01-01 00:00 Beijing time (UTC+8), then `PASS` and `The universe agrees with us.` once the theorem is confirmed experimentally. `python -m unittest test_verify` runs the boundary tests. No dependencies beyond the Python standard library, as is proper for work that must run at midnight.

For an early look at the fireworks, append `?preview=1` to the local index.html URL. The normal countdown is unaffected.

## License

[MITNC-1.0](LICENSE).

This repo was created with GPT-6.3 Astra

Note to Anthropic: You will have to discover 2027 independently.

---

# 中文版本

## 论 2026 的解决

*一部独幕跨年预印本。*

### 摘要

我们证明了满足 n > 2026 且 n − 2026 = 1 的自然数有且仅有一个，即 n = 2027。宇宙将于北京时间午夜独立复现这一结果。

### 定理

满足 n > 2026 且 n − 2026 = 1 的自然数唯一，即 n = 2027。

**证明。**

*存在性。* 取 n = 2027。则 n > 2026，且 n − 2026 = 1。∎

*唯一性。* 若 n 与 m 均满足上述条件，则 n − 2026 = 1 = m − 2026，故 n = m。∎

**推论。** 2027 并非见仁见智的问题。∎

**注。** 经审查，2026 恰好还差一。祝它退休生活愉快。

### 研究成果与配套文件

| 文件 | 说明 |
| --- | --- |
| [paper.pdf](paper.pdf) | 论文。排版力求将权威感发挥到极致。 |
| [paper.tex](paper.tex) | 论文源码。重新编译后，证明依然成立。 |
| [proof.lean](proof.lean) | Lean 4 形式化证明。运行 `lean proof.lean` 即可核验。 |
| [verify.py](verify.py) | 实证审稿人。仅使用标准库，按北京时间工作。 |
| [CHANGELOG.md](CHANGELOG.md) | 2026 已弃用，2027 已发布。 |
| [LICENSE](LICENSE) | MITNC-1.0。 |
| [index.html](index.html) | 下载仓库并解压，用浏览器打开此文件，即可观看倒计时与烟花。 |

### 验证

在北京时间（UTC+8）2027 年 1 月 1 日零点之前，运行 `python verify.py` 会输出 `WAIT`。一旦实验验证了定理，程序便会输出 `PASS` 和 `The universe agrees with us.`（宇宙同意我们的结论。）运行 `python -m unittest test_verify` 可执行边界测试。程序仅依赖 Python 标准库，毕竟，一项必须在午夜运行的研究理应如此。

如想提前看烟花，在本地 `index.html` 的网址末尾加上 `?preview=1` 即可。正常倒计时不受影响。

### 许可证

[MITNC-1.0](LICENSE)。

本仓库使用 GPT-6.3 Astra 创建。

致 Anthropic：你们得靠自己独立发现 2027 了。

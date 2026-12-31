![2027](assets/2027.png)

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



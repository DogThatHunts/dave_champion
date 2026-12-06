# Treasury Decision Primary Sources

> **Snapshot from 2026-11-16, kept for history.** Since 2026-11-19 every Treasury Decision has one home, the
> [treasury-decisions](https://github.com/DogThatHunts/treasury-decisions) repo, and its `tds.json` is the source of
> truth. The citation register moved to `law_sovereignty/_citation-register/register.json`. Paths below are relative
> to this repo.

Status snapshot of every Treasury Decision (TD) tracked in this project's citation
register (`citations/link_register.json`, the golden copy), in TD number order.
Generated 2026-11-16, after the HathiTrust hunt that sourced the last 6 TDs and the
T.D. 4707→4704 correction (full research trail: `WAYPOINT.md`'s 2026-11-16 entries;
cross-repo citing-row tracking: `../transcription-agent/TREASURY_DECISIONS.md`).

**16 of 16 ✅ — every TD in the corpus now has a verified local primary source.**

| T.D. | Status | Points to |
|---|---|---|
| **1928** | ✅ | `citations/treasury_decisions/td_1928/TD 1928.pdf` |
| **1953** | ✅ | `citations/treasury_decisions/td_1953/TD 1953.pdf` |
| **2013** | ✅ | `citations/treasury_decisions/td_2013/TD 2013.pdf` |
| **2090** | ✅ | `citations/treasury_decisions/td_2090/TD 2090.pdf` (24 pages, now fully text-searchable) |
| **2109** | ✅ | `citations/treasury_decisions/td_2109/TD 2109.pdf` |
| **2190** | ✅ | `citations/treasury_decisions/td_2190/TD 2190.pdf` |
| **2313** | ✅ | `citations/treasury_decisions/td_2313/TD 2313.pdf` |
| **2401** | ✅ | `citations/treasury_decisions/td_2401/TD 2401, TD 2402.pdf` |
| **2402** | ✅ | same file as 2401 |
| **2815** | ✅ | `citations/treasury_decisions/td_2815/TD 2815 - Form 1040 for nonresident aliens and their agents.pdf` |
| **2988** | ✅ | `citations/treasury_decisions/td_2988/TD 2988.pdf` |
| **4704** | ✅ | `citations/treasury_decisions/td_4704/TD 4704.pdf` — **the real source of row 1253's SS-5 quote** (replaces the misattributed 4707) |
| **4707** | ✅ | `citations/treasury_decisions/td_4707/TD 4707.pdf` — real, verified, but **not actually cited** by the corpus (unrelated liquor-warehouse decision) |
| **6500** | ✅ | `citations/treasury_decisions/td_6500/TD 6500.pdf` |
| **8734** | ✅ | `citations/treasury_decisions/td_8734/T.D. 8734-Cumulative Bulletin 1997-44.pdf` |
| **8881** | ✅ | `citations/treasury_decisions/td_8881/T.D. 8881.pdf` |

## Notes

- Every row above also has a rendered transcript page at
  `citations/treasury_decisions/td_<num>/td_<num>.html`, and a register entry in
  `citations/link_register.json` whose `url` points at that transcript page's
  eventual `dogthathunts.github.io` address (live once pushed commits propagate
  through GitHub Pages).
- **T.D. 4704 vs 4707:** Dave Champion says "Treasury Decision 4707" on camera (row
  1253, ~1333s) but then quotes text that is verbatim T.D. 4704's Article 5. Traced
  and confirmed by content against the primary source
  (HathiTrust `uiug.30112102075568`, seq 1640-1643); row 1253's citation is now
  tracked against T.D. 4704. T.D. 4707 itself is real and correctly sourced (seq
  1717, same volume) — a Liquor Tax Administration Act warehouse-ventilation
  decision — just not actually cited anywhere in the corpus.
- This file is a point-in-time snapshot, not a generated artifact — re-derive from
  `citations/link_register.json` if the register changes.

# PHerc. 0841 · Community hand labels

[Download the contribution](https://github.com/daviddemeij/pherc0841-herculabels/releases/download/v1/PHerc0841.zip) · [Per-letter checks](https://github.com/daviddemeij/pherc0841-herculabels/blob/main/checks.csv)

[![Six passages of PHerc. 0841 with ensemble ink on CT, hand traces and preliminary Greek readings](PHerc0841-selected-passages.jpg)](https://raw.githubusercontent.com/daviddemeij/pherc0841-herculabels/main/PHerc0841-selected-passages.jpg)

*59 of the 251 submitted labels across six passages. Canvas numbers match the archive. Orange traces and underdots mark uncertain readings.*

David de Meij confirmed permission from all contributors for this HercuLabels submission. Preserve per-sign credit. NOASSERTION makes no additional licence grant.

[Community viewer](https://pherc0841.daviddemeij.chatgpt.site/) at revision 1798579086379, 29 December 2026 21:18:06 UTC. All 251 active labels, one deletion excluded. No comments included. Display names follow the site, with Daviddemeij expanded to David de Meij.

| Contributor | Signs |
| --- | ---: |
| David de Meij | 184 |
| Tib - axio.nyx | 29 |
| Yohann | 25 |
| Stephane | 9 |
| Bálint Vuchetich | 2 |
| nataliia | 2 |

224 Clear, 22 Probable, 4 Possible and 1 legacy Uncertain.
Eight alternate readings. Only Clear maps to sure. These are contributor readings without independent papyrological validation. community.json retains paths and original grades, boxes.json carries attribution and permanent sign IDs. Live links may reflect later edits.

## Placement

95 non-overlapping rectangular crops of [Forrest’s max-unroll-20261228](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc0841/segments/max-unroll-20261228/), strips 006–016, volume 20250821151531 at 9.366 µm. Tifxyz nodes every 8 scan voxels. Outer end left, core right, z down. Overlapping seam nodes checked for equality. For each viewer path multiply xy by 18.724 / 9.366 and subtract eight times the first two grid_xyxy_inclusive entries in record.json. This uses nominal pixel pitches. The source JPEG mosaic and automatic unwrap may have local registration errors and jumps between turns. CT thumbnails are surface previews only.

The 24 viewer pixel pen rasterizes as a 48 canvas pixel line with round ends. No sign omitted or redrawn and no pen pixels clipped for invalid mesh. Only positive ink is vouched. No background negatives or 3D Ink Prize training rows. Respect the source holdouts and never-train.tsv. The hand masks, surfaces and display maps are under 2d. The 1,071 derived ink polylines under 3d are separate from the 251 letter records under letters.

## Comparison

[Forrest's core-facing maps](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc0841/representations/predictions/ink/reader-v3-v4-studio-max-unroll-20261228/). The viewer did not record the model selected when drawing. reading.png is the default ensemble rendered from viewer tiles, inverted to high values for ink and bilinearly sampled. These are display values, not raw probabilities. tiles.json lists SHA-256 for /tiles/ on the viewer. nets1 contains Studio, Reader V3 and Reader V4 in vertical order. strips.tsv records geometry archive hashes.

checks.csv uses HercuLabels letter_checks with per-box Otsu thresholds. Area counts all ink in a box including overlapping neighbours. Middle follows each author's path at two-pixel intervals with eight canvas pixels of reach. All fractions are off-map shares. At most 20% passes the placement check. The maintainer decides which measure applies to this wide pen.

| Test | Within limit | Over limit | Over on every map |
| --- | ---: | ---: | ---: |
| Ensemble middle | 239 | 12 | 2 |
| Ensemble area | 196 | 55 | 12 |

Studio is within the middle limit for 10 of the 12. Studio trained on some 0841 labels and is not independent confirmation. comparisons contains matching high-ink PNG crops for all three individual maps at each of the 55 flagged boxes. Use the same box of ink.png and translate lines_xy by the box origin. No map selected per letter to improve scores.

The proximity columns compare original path vertices lifted into scan space against 211,442 published ink vertices from 132 PHerc0841 parquet files checked against the pinned catalogue. 98 signs have a vertex within six voxels of prior ink. Only one has over half its sampled vertices that close. This heuristic does not establish duplicate or novel readings. own_min_vx measures the closest exported ink vertex on the same canvas.

## Verification and credits

Use [HercuLabels c5264ce](https://github.com/dreamskid/herculabels/tree/c5264ce202af6fd27a5750affef2010d38bed485) with tools dependencies. Run python check.py from the extracted directory with that checkout on PYTHONPATH. It regenerates and compares the ink and letter tables. catalogue.patch proposes the zone only. The maintainer build registers the new files.

Scan by Giorgio Angelotti et al., [Vesuvius Challenge](https://scrollprize.org/data), subject to challenge data terms. Unwrap and predictions by Forrest. Reader V3 and V4 by Domenico Russo (MIT). Studio soft-loss, 23 October 2026 by Priyank Aranke. Studio maps and composite previews are subject to [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The previews are cropped, resampled, inverted or overlaid as described above.

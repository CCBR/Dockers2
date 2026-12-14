# Dockers2 #536 status and handoff

Status as of 2026-12-14 for [Keep active recipes](https://github.com/CCBR/Dockers2/issues/536).

## Status

The [recipe review branch](https://github.com/CCBR/Dockers2/tree/issue-536-recipe-imports)
contains [20 imports](https://github.com/CCBR/Dockers2/commit/359dad227593bae90c36034871304a547364d187)
from public upstream repositories. Each recipe is grouped by its main tool
or bundle purpose and includes its pinned source record, upstream license,
and required local build files. The immediate image directory and
`Dockerfile.<tag>` keep the original image name and tag. Static checks
verified all 20 image names, tags, and contexts. Workflow, catalog, and
inventory-export tests returned **168 passed, 1 skipped**.

| Inventory disposition | Tags |
| --- | ---: |
| Already covered by Dockers2 recipes | 10 |
| Imported on the review branch; build and smoke test pending | 20 |
| Skipped development or commit-hash tags | 7 |
| Kept in MOSuite or RECAP | 4 |
| Blocked on exact recipe provenance, redistribution clearance, or both | 48 |
| **Total** | **89** |

No PR is open as of this report. No container builds or smoke tests ran,
no tags were published or overwritten, and no pipeline references changed.
The detailed inventory and Docker Hub export are maintained separately;
they are not part of this public branch. Docker Hub last-pull timestamps are
global, not Biowulf usage records, and are not proof of recipe provenance.
GHCR discovery is out of scope.

## Recipes ready for build review

The first 12 recipes retain their Docker Hub `nciccbr` tags. The remaining
eight retain their image names and tags but will publish under `nciccbr`
instead of `dnousome`. LOGAN and XAVIER still use their existing references;
publishing new tags will not redirect those pipelines.

| Original Docker Hub tag | Dockers2 recipe |
| --- | --- |
| `nciccbr/carlisle_r:v5` | [R/Bioconductor](../../../r/carlisle_r/Dockerfile.v5) |
| `nciccbr/ccbr_clear:v2.0.1` | [CLEAR](../../../clear/ccbr_clear/Dockerfile.v2.0.1) |
| `nciccbr/ccbr_mutect:v0.1.0` | [MuTect](../../../mutect/ccbr_mutect/Dockerfile.v0.1.0) |
| `nciccbr/ccbr_wes_base:1.1.1` | [WES base](../../../master_images/ccbr_wes_base/Dockerfile.1.1.1) |
| `nciccbr/charlie_bowtie1:v0.1.1` | [Bowtie](../../../bowtie/charlie_bowtie1/Dockerfile.v0.1.1) |
| `nciccbr/charlie_circrna_finder:v1.0.1` | [circRNA_finder](../../../circrna-finder/charlie_circrna_finder/Dockerfile.v1.0.1) |
| `nciccbr/charlie_ciri2:v1.0.1` | [CIRI2](../../../ciri2/charlie_ciri2/Dockerfile.v1.0.1) |
| `nciccbr/charlie_cutadapt_fqfilter:v1.0.1` | [Cutadapt and FASTQ filter](../../../cutadapt/charlie_cutadapt_fqfilter/Dockerfile.v1.0.1) |
| `nciccbr/charlie_dcc:v0.2.1` | [DCC](../../../dcc/charlie_dcc/Dockerfile.v0.2.1) |
| `nciccbr/charlie_star_ucsc_cufflinks:v0.4.1` | [STAR, UCSC, and Cufflinks](../../../star/charlie_star_ucsc_cufflinks/Dockerfile.v0.4.1) |
| `nciccbr/crispin_bagel_2.0:0.1.0` | [BAGEL](../../../bagel/crispin_bagel_2.0/Dockerfile.0.1.0) |
| `nciccbr/crispin_drugz:0.1.0` | [drugZ](../../../drugz/crispin_drugz/Dockerfile.0.1.0) |
| `dnousome/ccbr_annotate_cnvsv:v0.0.2` | [AnnotSV bundle](../../../annotsv/ccbr_annotate_cnvsv/Dockerfile.v0.0.2) |
| `dnousome/ccbr_lofreq:v0.0.1` | [LoFreq](../../../lofreq/ccbr_lofreq/Dockerfile.v0.0.1) |
| `dnousome/ccbr_logan_base:v0.3.9` | [LOGAN base](../../../master_images/ccbr_logan_base/Dockerfile.v0.3.9) |
| `dnousome/ccbr_logan_cnv:v0.0.1` | [CNV calling bundle](../../../cnv-calling/ccbr_logan_cnv/Dockerfile.v0.0.1) |
| `dnousome/ccbr_logan_ffpe:v0.0.1` | [SOBDetector](../../../sobdetector/ccbr_logan_ffpe/Dockerfile.v0.0.1) |
| `dnousome/ccbr_logan_qc:v0.0.2` | [Sequencing QC bundle](../../../sequencing-qc/ccbr_logan_qc/Dockerfile.v0.0.2) |
| `dnousome/ccbr_logan_sv:v0.0.1` | [GRIDSS bundle](../../../gridss/ccbr_logan_sv/Dockerfile.v0.0.1) |
| `dnousome/ccbr_vcf2maf:v102.0.0` | [vcf2maf](../../../vcf2maf/ccbr_vcf2maf/Dockerfile.v102.0.0) |

## Handoff

1. **Open the [review PR](https://github.com/CCBR/Dockers2/compare/main...issue-536-recipe-imports?expand=1).**
   Reference #536 without closing it; the blocked tags are still in scope.
   Add a development changelog entry once the PR number is available.
2. **Build and smoke-test all 20 recipes on `linux/amd64` before merging.**
   Check the PR build results and run the primary tool with a small test
   input; for bundles, exercise the tools the pipeline invokes. Record the
   test command, result, image digest, and workflow run in the PR. A
   same-repository PR may publish `-dev` previews. If CI skips a build
   because the preview is current, confirm that it matches the PR revision
   or rebuild and test the PR checkout. See the [contribution guide](../../../docs/contribute.qmd).
3. **Record the stable Docker Hub digests and merge only after review.**
   Normal publication from `main` is authorized to replace existing
   `nciccbr` tags. Capture the Docker Hub tag and `linux/amd64` digests
   before and after the merge to see which tags changed, and check the
   stable build results. Coordinate any switch from `dnousome` with LOGAN
   and XAVIER maintainers as a separate change.
4. **Resolve the 48 blocked tags in batches.** Use the detailed working
   inventory to request exact build records or maintainer confirmation.
   For archived recipes, obtain redistribution clearance or find a
   licensed equivalent with verified provenance. A matching name or a
   successful rebuild does not establish which recipe produced an existing
   tag. Keep unresolved cases explicit; do not copy ordinary third-party
   dependencies, dev tags, commit-hash tags, or MOSuite and RECAP recipes.

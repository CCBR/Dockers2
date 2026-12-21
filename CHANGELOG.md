## Dockers2 development version

- Restore `ccbr_clear:2` with its original software versions so CHARLIE's fallback profile can keep its existing image tag. (#760, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_rsem_1.3.3:v1.0` with its original parent image and Ubuntu package versions. (#687, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_rna:v0.0.1` with its original Ubuntu, Python, and R package versions. (#690, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_arriba_2.0.0:v0.0.1` with its original Ubuntu, R, and source package versions. (#696, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_khmer_3.0.0:v1` with its original base image layers and package versions. (#628, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_qualimap:v0.0.1` with its original Ubuntu, QualiMap, and R package versions. (#695, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_fastqvalidator:v0.1.0` with its original Ubuntu package and fastQValidator source versions. (#668, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_cutadapt_1.18:v032219` with its original Ubuntu and Python package versions. (#664, @kelly-sovacool)
- Restore the recipes for rebuilding `ccbr_fastq_screen_0.13.0:v2.0` and `ccbr_fastq_screen_0.14.1:v1.0` with their original parent images and package versions. (#638, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_fastqc_0.11.9:v1.1` with its original parent image and package versions. (#637, @kelly-sovacool)
- Restore the recipe for rebuilding `ncigb_cutadapt_v1.18:latest` with its original parent image and Python package versions. (#616, @kelly-sovacool)
- Restore the recipes for rebuilding `ccbr_multiqc_1.15:v1` and `ccbr_multiqc_1.15:v2` with their original parent images and Python package versions. (#615, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_homer_4.11:v1` with its original base image layers and package versions. (#626, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_chipseeker:1.1.2` with its original parent image and conda package versions. (#669, @kelly-sovacool)
- Restore the recipes for rebuilding `ccbr_diffbind:v1`, `ccbr_manorm:v1` and `consensus_peaks:v1.1` with their original Ubuntu, CPAN and conda package versions. (#650, #651, #652, @kelly-sovacool)
- Restore the recipes for rebuilding `ccbr_deeptools_3.5.3:v1`, `ccbr_macs2_2.2.9.1:v1`, `ccbr_sicer2_1.0.3:v1` and `ccbr_frip:v1` with their original parent image and Python package versions. (#630, #631, #632, #633, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_build_rnaseq:v0.0.1` with its original Ubuntu and Python package versions. (#667, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_rstat:v0.0.1` with its original Ubuntu and Python package versions. (#658, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_bbtools_38.87:v0.0.1` with its original Ubuntu package versions. (#656, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_kraken_v2.1.1:v0.0.1` with its original Ubuntu package versions and Krona taxonomy. (#653, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_bam2strandedbw:v0.0.1` with its original Ubuntu package versions. (#649, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_tobias:v2` with its original parent image and Python package versions. (#623, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_ucsc:v1` with its original Ubuntu, conda, and Python package versions. (#676, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_circexplorer:v1.0` with its original parent image and package versions. (#614, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_star_2.7.6a:latest` with its original Ubuntu package versions. (#613, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_picard_2.27.5:v1` with its original Ubuntu, conda, and Python package versions. (#659, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_preseq:v0.0.1` with its original Ubuntu package versions. (#612, @kelly-sovacool)
- Restore the recipes for rebuilding `ccbr_ubuntu_base_20.04` `v5`, `v6`, `v6.1`, and `v7` with their original Ubuntu, conda, and Python package versions. (#601, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_cvbio_3.0.0:v1.0.1`, including its original untagged parent image, with the original package versions. (#666, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_r_4.3.0:v1` with its original parent image and CRAN and Bioconductor package versions. (#697, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_rseqc_4.0.0:v3` with its original Python package versions. (#602, @kelly-sovacool)
- Restore `ccbr_python:v0.0.1` with its original Ubuntu and Python package versions. (#582, @kelly-sovacool)
- Restore the recipe for rebuilding `ccrgb_qctools:v4.0`. (#583, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_picard:v0.0.1`. (#581, @kelly-sovacool)
- Restore the recipe for rebuilding `ccbr_atacseq:v1.10`. (#572, @kelly-sovacool)
- Import 20 active container recipes so their images can be rebuilt and published to Docker Hub and GHCR. (#538, @kelly-sovacool)
- Use a separately licensed Novoalign installation for CHARLIE reference creation and NCLscan with the STAR/UCSC/Cufflinks image. (#538, @kelly-sovacool)
- Restore builds of six existing container images for publication to both registries. (#520, @kelly-sovacool)
- Create a documentation website with a searchable container catalog: https://ccbr.github.io/Dockers2. (#490, @kelly-sovacool)
- Switch from GitFlow to GitHub Flow: publish stable images with version tags and `-dev` previews. (#461, @kelly-sovacool)
  - Prevent superseded builds from overwriting newer stable images. (#461, @kelly-sovacool)
  - Reject dispatch tags that would exceed Docker's length limit after adding `-dev`. (#461, @kelly-sovacool)
- Push containers to both dockerhub and ghcr. (#455, @kelly-sovacool)
- Support per-Dockerfile architecture declarations and multi-platform image builds. (#455, @kelly-sovacool)
- New base container for Ubuntu 26.04. (#368, @kelly-sovacool)
- Add SCOT to the seurat/seurat_5 container. (#419, @wong-nw)
- New versions of ROSE: [ccbr_rose](rose/ccbr_rose). (#355, @kopardev)

## Dockers2 0.1.2

- Create new containers for RENEE:
    - [arriba](arriba/ccbr_arriba_2.0.0)
    - [bbtools](bbtools/ccbr_bbtools_38.87)
    - [cutadapt](cutadapt/ccbr_cutadapt_1.18)
    - [fastqc](fastqc/ccbr_fastqc_0.11.9)
    - [fastqscreen](fastqscreen/ccbr_fastqscreen_0.14.1)
    - [fastqvalidator](fastqvalidator/ccbr_fastqvalidator_0.1.1)
    - [kraken](kraken/ccbr_kraken_2.1.1/)
    - [preseq](preseq/ccbr_preseq_v2.0/)
    - [qualimap](qualimap/ccbr_qualimap_2.2.1/)
    - [rsem](rsem/ccbr_rsem_1.3.1/)
    - [rseqc](rseqc/ccbr_rseqc_4.0.0/)
    - [ucsc](ucsc/ccbr_ucsc_v385/)
- Update `scripts/tool_version_commands.json` to specify different version commands for each tool.
- Add helper script for combining PRs: `scripts/combine_prs.sh`

## Dockers2 0.1.1

Update to base image. 🥳

- New base containers:
    - [ccbr_ubuntu_22.04:v4](base_images/ccbr_ubuntu_22.04)


## Dockers2 0.1.0

This is the first release of the new and improved dockers repo! 🎉

For the legacy repo, see [CCBR/Dockers](https://github.com/CCBR/dockers).

### features

- New github actions workflows to automatically build and push containers to dockerhub.
- New base containers:
    - [ccbr_ubuntu_20.02:v8](base_images/ccbr_ubuntu_20.02)
    - [ccbr_ubuntu_22.04:v3](base_images/ccbr_ubuntu_22.04)
- New cutadapt containers:
    - [ccbr_cutadapt_1.18:v2](cutadapt/ccbr_cutadapt_1.18)
    - [ccbr_cutadaptt_4.9:v1](cutadapt/ccbr_cutadapt_4.9)

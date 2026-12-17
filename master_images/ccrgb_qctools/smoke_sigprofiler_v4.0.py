"""Generate SBS matrices for GRCh37 and GRCh38 from VCFs with real reference bases."""

import os
import shutil
import sys
import tempfile

from SigProfilerMatrixGenerator.scripts import SigProfilerMatrixGeneratorFunc as matGen

REFERENCE_DIR = os.path.join(
    os.path.dirname(matGen.__file__), "..", "references", "chromosomes", "tsb"
)
BASES = "ACGT"
POSITIONS = {"1": [1_500_000, 2_500_000], "10": [5_000_000, 6_000_000]}


def reference_base(genome, chrom, position):
    with open(os.path.join(REFERENCE_DIR, genome, chrom + ".txt"), "rb") as handle:
        handle.seek(position - 1)
        code = handle.read(1)[0]
    if code >= 16:
        return None
    return BASES[code % 4]


def write_vcf(genome, directory):
    count = 0
    with open(os.path.join(directory, "smoke.vcf"), "w") as vcf:
        vcf.write("##fileformat=VCFv4.2\n")
        vcf.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")
        for chrom, positions in POSITIONS.items():
            for position in positions:
                ref = reference_base(genome, chrom, position)
                if ref is None:
                    sys.exit(f"{genome} {chrom}:{position} is not an A/C/G/T base")
                alt = BASES[(BASES.index(ref) + 1) % 4]
                vcf.write(f"{chrom}\t{position}\t.\t{ref}\t{alt}\t.\tPASS\t.\n")
                count += 1
    return count


def main():
    for genome in ("GRCh37", "GRCh38"):
        workdir = tempfile.mkdtemp()
        cwd = os.getcwd()
        try:
            os.chdir(workdir)
            expected = write_vcf(genome, workdir)
            matrices = matGen.SigProfilerMatrixGeneratorFunc(
                "smoke", genome, workdir + "/", plot=False, seqInfo=False
            )
            observed = int(matrices["96"].values.sum())
            if observed != expected:
                sys.exit(f"{genome}: expected {expected} SBS96 counts, got {observed}")
            print(f"{genome}: SigProfiler SBS96 smoke test passed")
        finally:
            os.chdir(cwd)
            shutil.rmtree(workdir)


if __name__ == "__main__":
    main()

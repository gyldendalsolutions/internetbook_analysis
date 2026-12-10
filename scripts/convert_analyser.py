"""Convert a GiellaLT analyser to the unweighted optimized-lookup format.

GiellaLT ships its analysers weighted (HFST_OLW). hfst-optimized-lookup, which
giellalt.py reads them with, looks up only unweighted ones (HFST_OL), and we
drop the weights anyway: the analyses, and their order, are unchanged.

Needs the `hfst` package, which has wheels for Linux x86_64 and macOS arm64:

    uv venv /tmp/hfst && uv pip install --python /tmp/hfst/bin/python hfst==3.16.0.1
    /tmp/hfst/bin/python scripts/convert_analyser.py analyser-gt-desc.hfstol \
        src/internetbook_analysis/morphology/kal-analyser-gt-desc.hfstol
"""

import argparse

import hfst


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("source", help="the weighted .hfstol from the giella-<code> package")
    parser.add_argument("target", help="where to write the unweighted .hfstol")
    args = parser.parse_args()

    transducer = hfst.HfstInputStream(args.source).read()
    # Through OpenFst: there is no direct conversion between the two lookup formats.
    transducer.convert(hfst.ImplementationType.TROPICAL_OPENFST_TYPE)
    transducer.convert(hfst.ImplementationType.HFST_OL_TYPE)
    out = hfst.HfstOutputStream(filename=args.target, type=hfst.ImplementationType.HFST_OL_TYPE)
    out.write(transducer)
    out.flush()
    out.close()


if __name__ == "__main__":
    main()

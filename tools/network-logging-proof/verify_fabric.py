"""Run the existing diagnostic against the exact Fabric client logging classpath."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile


def verify(classpath):
    source = Path(__file__).resolve().parent
    config = source.parents[1] / "config/log4j2.xml"
    cp = classpath.read_text(encoding="utf-8").strip()
    with tempfile.TemporaryDirectory(dir=classpath.parent) as temporary:
        work = Path(temporary).resolve()
        subprocess.run(["javac", "-proc:none", "-cp", cp, "-d", work,
                        source / "ConnectionLogProbe.java"], check=True, cwd=work)
        result = subprocess.run(["java", "-Dlog4j.configurationFile=" + str(config),
                                 "-cp", str(work) + os.pathsep + cp, "ConnectionLogProbe"],
                                check=True, cwd=work, capture_output=True, text=True)
        log = (work / "logs/latest.log").read_text(encoding="utf-8")
        for text in (log, result.stdout, result.stderr):
            if any(token in text for token in ("UNWANTED", "inecraftFormatting", "mainEx")):
                raise ValueError("Unexpected logging output")
        if (log.count("synthetic diagnostic") != 4 or log.count("ConnectionLogProbe.main(") != 5
                or (work / "logs/debug.log").exists()
                or not all("EXPECTED_" + level in log for level in ("INFO", "WARN", "ERROR"))):
            raise ValueError("Missing diagnostic or unexpected debug log")
    print("PASS: four bounded Connection diagnostics and the error retained complete stacks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("classpath", type=Path)
    verify(parser.parse_args().classpath)

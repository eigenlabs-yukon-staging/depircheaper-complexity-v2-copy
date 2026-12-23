"""Project a trusted organizer dossier with the pinned llm-verifier library."""
import argparse
import json
from pathlib import Path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dossier',type=Path)
    args=parser.parse_args()
    from llm_verifier.structured_metrics import metrics
    projected=metrics(json.loads(args.dossier.read_text(encoding='utf-8')))
    if not projected or 'pir' not in projected:
        parser.error('No accepted structured PIR metrics in this dossier')
    print(json.dumps(projected,indent=2))

if __name__=='__main__':main()

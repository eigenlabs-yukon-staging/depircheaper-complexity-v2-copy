"""Local syntax checks only. The hosted reviewer assesses the actual proof."""
import argparse
import json
from pathlib import Path
from complexity_bounds import growth

ROOT=Path(__file__).resolve().parent
ENVELOPE=json.loads((ROOT/'verifier.json').read_text())['structured_metrics']['envelope']


def validate(data):
    if type(data) is not dict or type(data.get('version')) is not int or data['version']!=1 or not isinstance(data.get('title'),str) or not data['title'].strip():
        raise ValueError('Expected version 1 and a title')
    if set(data)-{'version','title','claims','experiments','checks','prior_results'}:
        raise ValueError('Unknown manifest field')
    if data.get('experiments')!=[] or data.get('checks',[])!=[] or data.get('prior_results',[])!=[]:
        raise ValueError('This version accepts self-contained proofs only')
    claims=data.get('claims')
    if not isinstance(claims,list) or not claims:
        raise ValueError('Missing claims')
    if all(isinstance(c,str) and c.strip() for c in claims):return 'research'
    if len(claims)!=6:raise ValueError('Expected six construction claims')
    for symbol,c in zip('TSCPUL',claims):
        if not isinstance(c,dict) or set(c)!={'statement','evidence','score','structured'}:
            raise ValueError('Expected four fields for '+symbol)
        if not isinstance(c['statement'],str) or not c['statement'].strip():raise ValueError('Empty statement')
        if not isinstance(c['evidence'],list) or 'proof.md' not in c['evidence'] or not all(isinstance(s,str) and s for s in c['evidence']):
            raise ValueError('Each claim must cite proof.md')
        s=c['structured']
        if not isinstance(s,dict) or 'bound' not in s or s!={**ENVELOPE,'resource':symbol,'bound':s['bound']}:
            raise ValueError('Invalid structured claim for '+symbol)
        a=growth(s['bound'])
        if c['score']!={'numerator':str(a.numerator),'denominator':str(a.denominator)}:
            raise ValueError('Incorrect score for '+symbol)
    return 'construction'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path.cwd())
    base=(parser.parse_args().root/'submission').resolve()
    if any(f.name=='bounds.json' for f in base.rglob('*')):parser.error('Retired bounds.json')
    try:
        data=json.loads((base/'submission.json').read_text(encoding='utf-8'))
        kind=validate(data)
        for name in ['proof.md']+[e for c in data['claims'] if isinstance(c,dict) for e in c['evidence']]:
            path=(base/name).resolve()
            if Path(name).is_absolute() or not path.is_relative_to(base) or not path.is_file():
                raise ValueError('Invalid evidence path '+name)
    except (ValueError,OSError) as exc:parser.error(str(exc))
    print('Valid '+kind+' format. No mathematical review was run.')

if __name__=='__main__':main()

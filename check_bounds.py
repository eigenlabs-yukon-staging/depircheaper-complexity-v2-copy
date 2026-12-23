"""Optional local checks for the six bounds. Mathematical validity requires review."""
from fractions import Fraction
import json
from pathlib import Path


def rational(text):
    value = Fraction(text)
    if str(value) != text:
        raise ValueError('Expected a reduced rational string')
    return value


def term(item):
    if set(item) != {'coefficient', 'nPower', 'logPower'}:
        raise ValueError('Unexpected term keys')
    return tuple(rational(item[k]) for k in ('coefficient', 'nPower', 'logPower'))


def validate(claims):
    if len(claims) != 6:
        raise ValueError('Expected six claims')
    for label, claim in zip('QSCPUL', claims):
        data = claim['structured']
        if data['resource'] != label:
            raise ValueError('Expected resource ' + label)
        bound = dict(data['bound'])
        terms = bound.pop('exponent')
        if term(bound)[0] <= 0 or not isinstance(terms, list) or len(terms) > 64:
            raise ValueError('Invalid leading coefficient or exponent')
        seen = set()
        index = Fraction(0)
        for item in terms:
            a, p, q = term(item)
            if not a or (p, q) in seen or (p, q) > (1, 0):
                raise ValueError('Zero, duplicate or superlinear term')
            seen.add((p, q))
            if (p, q) == (1, 0):
                index = a
        if label == 'Q':
            if 'score' in claim or index < 0:
                raise ValueError('Probe claim must be unscored with nonnegative growth')
            continue
        expected = {'numerator': str(index.numerator), 'denominator': str(index.denominator)}
        if index < 0 or claim.get('score') != expected:
            raise ValueError('Wrong growth index for ' + label)


if __name__ == '__main__':
    path = Path(__file__).parent / 'submission' / 'submission.json'
    validate(json.loads(path.read_text(encoding='utf-8'))['claims'])
    print('Checked labels, expressions and growth indices for all six claims.')

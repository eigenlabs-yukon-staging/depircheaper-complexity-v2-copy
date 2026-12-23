"""Exact arithmetic for pir-bounds-v1. No network or review calls."""
from fractions import Fraction
import re


def rational(s):
    if type(s) is not str or not re.fullmatch(r'-?[0-9]{1,64}(?:/[1-9][0-9]{0,63})?', s):
        raise ValueError('Expected a rational string with at most 64 digits per part')
    x = Fraction(s)
    if str(x) != s or abs(x) > 10000:
        raise ValueError('Noncanonical or out-of-range rational')
    return x


def canonical_bound(b):
    if not isinstance(b, dict) or set(b) != {'coefficient','exponent','nPower','logPower'} or b['coefficient'] != '1':
        raise ValueError('An explicit Big-O bound needs coefficient 1 and three powers fields')
    terms = b['exponent']
    if not isinstance(terms, list) or len(terms) > 16:
        raise ValueError('Expected up to 16 exponent terms')
    previous = None
    for item in terms:
        if not isinstance(item, dict) or set(item) != {'coefficient','nPower','logPower'}:
            raise ValueError('Malformed exponent term')
        a = rational(item['coefficient'])
        pq = rational(item['nPower']), rational(item['logPower'])
        if not (0,0) < pq <= (1,0) or pq == (0,1) or not a:
            raise ValueError('Illegal exponent term. Fold plain log terms into nPower')
        if (previous is None and a < 0) or (previous is not None and pq >= previous):
            raise ValueError('Expected positive leading coefficient and strictly descending powers')
        previous = pq
    p,q = rational(b['nPower']),rational(b['logPower'])
    if not terms and (p,q) < (0,0):
        raise ValueError('A resource bound cannot tend to zero')
    return b


def growth(b):
    if isinstance(b,dict) and set(b)=={'kind','alpha'} and b['kind']=='exponent-only':
        value = rational(b['alpha'])
        if value < 0:
            raise ValueError('Negative fallback index')
        return value
    terms=canonical_bound(b)['exponent']
    if terms and (terms[0]['nPower'],terms[0]['logPower'])==('1','0'):
        return rational(terms[0]['coefficient'])
    return Fraction(0)


def compare(left,right):
    """Return -1, 0 or 1 for explicit bounds in asymptotic order."""
    def powers(b):
        terms=canonical_bound(b)['exponent']
        out={(rational(t['nPower']),rational(t['logPower'])):rational(t['coefficient']) for t in terms}
        out[0,1]=rational(b['nPower'])
        return out
    a,b=powers(left),powers(right)
    for key in sorted(a.keys()|b.keys(),reverse=True):
        d=a.get(key,0)-b.get(key,0)
        if d:return 1 if d>0 else -1
    d=rational(left['logPower'])-rational(right['logPower'])
    return (d>0)-(d<0)

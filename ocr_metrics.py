"""Compute corpus-level edit-distance error rates on synthetic text pairs."""
import unicodedata

def distance(a,b):
    if len(b)>len(a): a,b=b,a
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        curr=[i]
        for j,y in enumerate(b,1): curr.append(min(curr[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
        prev=curr
    return prev[-1]

def analyze(rows):
    if not isinstance(rows,list) or not 1<=len(rows)<=500: raise ValueError('invalid rows')
    ce=cn=we=wn=work=0
    for row in rows:
        if not isinstance(row,dict) or set(row)!={'reference','hypothesis'}: raise ValueError('invalid fields')
        a,b=row['reference'],row['hypothesis']
        if not all(isinstance(x,str) and len(x)<=4000 for x in (a,b)): raise ValueError('invalid text')
        a,b=(unicodedata.normalize('NFC',x) for x in (a,b))
        work+=len(a)*len(b)
        if work>4_000_000: raise ValueError('comparison budget exceeded')
        ce+=distance(a,b);cn+=len(a);we+=distance(a.split(),b.split());wn+=len(a.split())
    return dict(pairs=len(rows),character_edits=ce,reference_characters=cn,word_edits=we,reference_words=wn,cer=ce/cn if cn else None,wer=we/wn if wn else None)


def main():
    import argparse, json
    from pathlib import Path
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    args = p.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        print(json.dumps(analyze(json.loads(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        p.exit(2, f'Invalid input: {type(exc).__name__}\n')

if __name__ == '__main__':
    main()

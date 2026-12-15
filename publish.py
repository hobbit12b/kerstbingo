import os, json, shutil
from pathlib import Path
from datetime import datetime, date
from zoneinfo import ZoneInfo

def published(sequence, today):
    if len(sequence)!=18 or len(set(sequence))!=18 or any(type(n) is not int or not 1<=n<=30 for n in sequence):
        raise ValueError("Secret must contain 18 distinct integers from 1 to 30")
    count=max(0,min(18,(today-date(2026,12,17)).days+1))
    return sequence[:count]

if __name__ == '__main__':
    try:
        sequence=json.loads(os.environ['BINGO_ORDER'])
        draws=published(sequence,datetime.now(ZoneInfo('Europe/Amsterdam')).date())
    except (ValueError,TypeError,KeyError):
        raise SystemExit('Configure the BINGO_ORDER repository secret correctly.') from None
    dest=Path('_site'); dest.mkdir(exist_ok=True)
    shutil.copy('index.html',dest/'index.html')
    shutil.copytree('test',dest/'test',dirs_exist_ok=True)
    (dest/'draws.json').write_text(json.dumps({'draws':draws}))

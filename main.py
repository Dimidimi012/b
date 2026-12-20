import glob, re

DBL = re.compile(rb'(.)\1')
MERGE = re.compile(rb'([a-z])(?:1\1)+1')
CNT = [str(i).encode() for i in range(1000)]

f, = glob.glob('/input/*')
s = open(f, 'rb').read()
if s[-1:] == b'\n':
    s = s[:-1]
n = len(s)
out = bytearray(2 * n)
out[0::2] = s
out[1::2] = b'1' * n
if DBL.search(s):
    out = MERGE.sub(
        lambda m: m.group(1) + (CNT[(len(m.group(0)) + 1) // 2]
                                if len(m.group(0)) < 1999
                                else str((len(m.group(0)) + 1) // 2).encode()),
        bytes(out))
open('/output/' + f[7:-2] + 'out', 'wb').write(out)

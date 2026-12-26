import re
h = open('app/src/main/cpp/targets/S926BXXSJEZK1/offsets.h').read()
m = dict(re.findall(r'#define\s+(\w+)\s+(0x[0-9a-fA-F]+ULL|\d+)', h))
c = open('app/src/main/cpp/timer_samtimer.c').read()
c = re.sub(r'(#define\s+(\w+)\s+)(0x[0-9a-fA-F]+ULL|\d+)', lambda x: x.group(1) + m.get(x.group(2), x.group(3)), c)
c = c.replace('return bestc >= 4 ? best : 0;', 'return (bestc >= 4 && (best & 0x7fffffffULL) == 0) ? best : 0;')
c = c.replace('pin(g_cpu);', 'g_cpu = 9; pin(g_cpu);')
open('timer_patched.c', 'w').write(c)

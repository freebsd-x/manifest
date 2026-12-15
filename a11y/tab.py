# Press Tab N times in a headless compositor (com.freebsdx.Headless
# InjectInput), marking each press in the screen reader's log.
#   python3 tab.py SOCKET N LOGFILE
import socket, struct, sys, time

sock, n, log_path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
s = socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET)
s.connect(sock)

def key(code, down):
    inp = struct.pack('<IiiIi', 2, code, 1 if down else 0, 0, 0).ljust(256, b'\0')
    hdr = struct.pack('<II32sI', 0x58425553, 1, b'com.freebsdx.Headless', 3)
    s.sendmsg([hdr + inp], [], socket.MSG_EOR)

with open(log_path, 'a') as log:
    for i in range(n):
        log.write('--- tab %d\n' % (i + 1))
        log.flush()
        key(15, True)
        key(15, False)
        time.sleep(0.35)

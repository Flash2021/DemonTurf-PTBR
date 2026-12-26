# tela.py foto <nome> | tecla <tecla> [n] [espera] | foco
import sys, os, time, ctypes, ctypes.wintypes as W
from PIL import ImageGrab
u = ctypes.windll.user32
VK = {'enter':0x0D,'esc':0x1B,'up':0x26,'down':0x28,'left':0x25,'right':0x27,'space':0x20,'tab':0x09,
      'z':0x5A,'x':0x58,'e':0x45,'q':0x51,'w':0x57,'a':0x41,'s':0x53,'d':0x44,'j':0x4A,'k':0x4B,'f':0x46,'r':0x52}
def foco():
    hw = u.FindWindowW(None, 'Demon Turf')
    if hw: u.ShowWindow(hw, 9); u.SetForegroundWindow(hw)
    return hw
def tecla(k):
    v = VK[k]; sc = u.MapVirtualKeyW(v, 0)
    u.keybd_event(v, sc, 0, 0); time.sleep(0.08); u.keybd_event(v, sc, 2, 0)
a = sys.argv
if a[1] == 'foto':
    ImageGrab.grab().resize((1280, 720)).save(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'teste_jogo', a[2] + '.png'))
elif a[1] == 'tecla':
    foco(); time.sleep(0.3)
    for _ in range(int(a[3]) if len(a) > 3 else 1):
        tecla(a[2]); time.sleep(float(a[4]) if len(a) > 4 else 0.4)
elif a[1] == 'foco': print(foco())

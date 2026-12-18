import os, sys
# Penunjuk panel: menjalankan binary siap jalan. Tidak ada logika robot di sini.
BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
os.chmod(BASE + "/teamtalk-musik", 0o755)
os.execv(BASE + "/teamtalk-musik", [BASE + "/teamtalk-musik"])

"""sync_check: kernel/carriersets must be byte-identical to carriers/ (the canonical library), except the manifest,
which each run of library_verify.py rewrites for whichever mode ran last. --plant changes one byte in a temporary
copy; the check must then fail."""
import hashlib, os, shutil, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {os.path.join("manifests", "library_manifest.json")}
def tree(d):
    out = {}
    for dp, dn, fs in os.walk(d):
        dn[:] = [x for x in dn if x != "__pycache__"]
        for f in fs:
            rel = os.path.relpath(os.path.join(dp, f), d)
            if rel not in SKIP:
                out[rel] = hashlib.sha256(open(os.path.join(dp, f), "rb").read()).hexdigest()
    return out
a, b = os.path.join(ROOT, "carriers"), os.path.join(ROOT, "kernel", "carriersets")
if "--plant" in sys.argv:
    tmp = tempfile.mkdtemp(); shutil.copytree(b, os.path.join(tmp, "c")); b = os.path.join(tmp, "c")
    p = os.path.join(b, "carriers", "process.py"); s = open(p).read(); open(p, "w").write(s.replace("Z/4", "Z/5", 1))
ta, tb = tree(a), tree(b)
diff = sorted(k for k in set(ta) | set(tb) if ta.get(k) != tb.get(k))
print("sync:", "identical (%d files)" % len(ta) if not diff else "DIFFER: " + ", ".join(diff[:5]))
sys.exit(1 if diff else 0)

import sys

print("Python:", sys.version.split()[0])
if not (3, 10) <= sys.version_info[:2] <= (3, 12):
    print("WARNING: use Python 3.10 - 3.12")

packages = ["tensorflow", "PIL", "numpy", "matplotlib", "sklearn"]
ok = True
for name in packages:
    try:
        mod = __import__(name)
        print(f"OK   {name} {getattr(mod, '__version__', '')}")
    except Exception as e:
        ok = False
        print(f"FAIL {name}: {e}")

if ok:
    import tensorflow as tf
    gpus = tf.config.list_physical_devices("GPU")
    print("GPU found" if gpus else "No GPU (fine, CPU is OK for this project)")
    print("\nStep 1 is DONE.")
else:
    print("\nFix the FAIL lines above, then run this again.")
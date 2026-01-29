import sklearn
import sys
import importlib

base = 'sklearn._loss'
print(f"Investigating {base}...")

try:
    mod = importlib.import_module(base)
    print(f"Base {base} attrs: {dir(mod)}")
except Exception as e:
    print(f"Base error: {e}")

sub_modules = ['loss', '_loss']
for sub in sub_modules:
    full_name = f"{base}.{sub}"
    try:
        mod = importlib.import_module(full_name)
        print(f"Sub-module {full_name} attributes:")
        attrs = dir(mod)
        for attr in attrs:
            if 'CyHalfSquaredError' in attr or 'unpickle' in attr:
                print(f"  - {attr}")
    except Exception as e:
        print(f"Error importing {full_name}: {e}")

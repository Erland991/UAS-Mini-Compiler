import subprocess
import sys
import os

def test_compile_sample():
    here = os.path.dirname(__file__)
    root = os.path.abspath(os.path.join(here, '..'))
    sample = os.path.join(root, 'sample.myj')
    cli = os.path.join(root, 'cli.py')
    # Run compiler
    res = subprocess.run([sys.executable, cli, sample], capture_output=True, text=True)
    assert res.returncode == 0 or res.returncode is None
    outpy = os.path.join(root, 'sample.py')
    assert os.path.exists(outpy)
    # Optionally run the generated code (skip interactive input)
    # We'll just check it compiles
    res2 = subprocess.run([sys.executable, '-m', 'py_compile', outpy])
    assert res2.returncode == 0

if __name__ == '__main__':
    test_compile_sample()
    print('OK')

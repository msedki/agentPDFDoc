import ast
import importlib
import json
import shutil
import subprocess
import sys
import sysconfig
import tempfile
from pathlib import Path

root = Path.cwd()
module = importlib.import_module('tests.unit.test_dist_linux_install')
name = 'test_the_files_verified_before_the_copy_cover_what_the_derivation_loads'
original = subprocess.run(['git', 'show', 'HEAD:tests/unit/test_dist_linux_install.py'], check=True, capture_output=True, text=True).stdout
node = next(item for item in ast.parse(original).body if isinstance(item, ast.FunctionDef) and item.name == name)
namespace = vars(module).copy()
exec(compile(ast.Module(body=[node], type_ignores=[]), '<test-before-fix>', 'exec'), namespace)
stdlib = Path(sysconfig.get_path('stdlib'))
site_packages = Path(sysconfig.get_path('purelib'))
old_executable = sys.executable
with tempfile.TemporaryDirectory(prefix='import-boundary-', dir=root / '.runtime/qa/reprise-2026-12-06') as temporary:
    work = Path(temporary)
    runtime = work / '.runtime/python/relocated-cpython'
    python = runtime / 'bin/python3.12'
    python.parent.mkdir(parents=True)
    shutil.copy2(sys._base_executable, python)
    shutil.copytree(stdlib, runtime / 'lib/python3.12', ignore=shutil.ignore_patterns('site-packages', '__pycache__', 'config-*'))
    venv = work / '.venv'
    subprocess.run([str(python), '-B', '-I', '-m', 'venv', '--without-pip', str(venv)], capture_output=True, text=True, check=True)
    dependency_path = venv / 'lib/python3.12/site-packages'
    dependency_path.rmdir()
    dependency_path.symlink_to(site_packages, target_is_directory=True)
    executable = venv / 'bin/python'
    identity = subprocess.run([str(executable), '-B', '-I', '-c', 'import json,sys,sysconfig,yaml,pydantic; print(json.dumps({"version":sys.version,"prefix":sys.prefix,"base_prefix":sys.base_prefix,"stdlib":sysconfig.get_path("stdlib"),"yaml":yaml.__file__,"pydantic":pydantic.__file__}))'], capture_output=True, text=True, check=True)
    print('RELOCATED_IDENTITY', identity.stdout.strip())
    print('COPIED_RUNTIME_BYTES', sum(path.stat().st_size for path in runtime.rglob('*') if path.is_file()))
    sys.executable = str(executable)
    try:
        try:
            namespace[name](work / 'before')
        except AssertionError as error:
            files = error.args[0]
            assert isinstance(files, list), repr(error)
            runtime_files = [path for path in files if str(runtime.relative_to(root)) in path]
            assert runtime_files, files
            print('BEFORE_FIX', json.dumps({'status': 'EXPECTED_FAILURE', 'repository_files_count': len(files), 'runtime_files_count': len(runtime_files), 'runtime_sample': runtime_files[:3]}))
        else:
            raise AssertionError('The unchanged test did not reproduce the CI failure')
        getattr(module, name)(work / 'after')
        print('AFTER_FIX', json.dumps({'status': 'PASS', 'same_interpreter': True, 'native': 'NOT_RUN', 'final': 'NOT_RUN'}))
    finally:
        sys.executable = old_executable
print('TEMPORARY_RUNTIME_REMOVED', not work.exists())

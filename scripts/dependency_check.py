#!/usr/bin/env python3
"""
omgen Dependency Verification Script - Updated for Python 3.12 requirements
"""

import sys
import subprocess
import importlib
from typing import Dict, Tuple


def check_python_version() -> bool:
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    if version.major != 3 or version.minor < 10:
        print("❌ ERROR: Python 3.10+ required")
        return False
    elif version.minor >= 12:
        print("⚠️  WARNING: Python 3.12+ not fully tested")
    else:
        print("✅ Python version compatible")
    return True


def check_package_version(package: str, expected_version: str = None) -> Tuple[bool, str]:
    try:
        mod = importlib.import_module(package)
        version = getattr(mod, '__version__', 'unknown')

        if expected_version and version != 'unknown':
            if version.startswith(expected_version):
                return True, version
            else:
                print(f"⚠️  Version mismatch for {package}: expected {expected_version}*, found {version}")
                return False, version
        return True, version
    except ImportError:
        return False, None


def check_torch_ecosystem() -> bool:
    print("\n" + "="*80)
    print("PYTORCH ECOSYSTEM CHECK")
    print("="*80)

    success, version = check_package_version('torch', '2.4.')
    if not success:
        print("❌ PyTorch 2.4.x not installed")
        return False
    print(f"✅ PyTorch: {version}")

    import torch
    cuda_available = torch.cuda.is_available()
    if cuda_available:
        print(f"✅ CUDA Available: {torch.version.cuda}")
        print(f"   GPU Device: {torch.cuda.get_device_name(0)}")
        print(f"   GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
    else:
        print("⚠️  CUDA not available (CPU-only mode)")

    success_tv, tv_version = check_package_version('torchvision', '0.19.')
    if success_tv:
        print(f"✅ torchvision: {tv_version}")
    else:
        print("❌ torchvision 0.19.x not installed")

    success_ta, ta_version = check_package_version('torchaudio', '2.4.')
    if success_ta:
        print(f"✅ torchaudio: {ta_version}")
    else:
        print("❌ torchaudio 2.4.x not installed")

    if cuda_available:
        success_xf, xf_version = check_package_version('xformers')
        if success_xf:
            print(f"✅ xformers: {xf_version}")
        else:
            print("⚠️  xformers not installed (memory optimizations unavailable)")

    success_bb, bb_version = check_package_version('bitsandbytes', '0.43.')
    if success_bb:
        print(f"✅ bitsandbytes: {bb_version}")
    else:
        print("❌ bitsandbytes 0.43.x not installed")

    return all([success, success_tv, success_ta, success_bb])


def check_ai_packages() -> bool:
    print("\n" + "="*80)
    print("AI/ML PACKAGES CHECK")
    print("="*80)

    packages = [
        ('diffusers', 'Diffusers', '0.30.'),
        ('transformers', 'Transformers', '4.45.'),
        ('accelerate', 'Accelerate', '0.34.'),
        ('peft', 'PEFT (LoRA)', '0.13.'),
        ('safetensors', 'SafeTensors', '0.4.'),
        ('einops', 'Einops', '0.8.0'),
        ('omegaconf', 'OmegaConf', '2.3.0'),
        ('huggingface_hub', 'Huggingface Hub', '0.25.'),
        ('tokenizers', 'Tokenizers', '0.15.0'),
    ]

    all_ok = True
    for pkg, name, ver in packages:
        success, version = check_package_version(pkg, ver)
        if success:
            print(f"✅ {name}: {version}")
        else:
            print(f"❌ {name} not installed or wrong version (needs ~{ver}*)")
            all_ok = False
    return all_ok


def check_web_framework() -> bool:
    print("\n" + "="*80)
    print("WEB FRAMEWORK CHECK")
    print("="*80)

    packages = [
        ('fastapi', 'FastAPI', '0.115.'),
        ('uvicorn', 'Uvicorn', '0.30.6'),
        ('pydantic', 'Pydantic', '2.9.'),
        ('pydantic_settings', 'Pydantic Settings', '2.5.'),
        ('sqlalchemy', 'SQLAlchemy', '2.0.35'),
    ]

    all_ok = True
    for pkg, name, ver in packages:
        # Adjust for package names with underscores (like pydantic_settings)
        success, version = check_package_version(pkg if pkg != 'pydantic_settings' else 'pydantic_settings', ver)
        if success:
            print(f"✅ {name}: {version}")
            if name == 'Pydantic' and version.startswith('2.'):
                print("   ✅ Pydantic v2 (compatible with FastAPI 0.115+)")
            elif name == 'Pydantic' and version.startswith('1.'):
                print("   ⚠️  Pydantic v1 (requires FastAPI <0.100)")
        else:
            print(f"❌ {name} not installed or wrong version (needs ~{ver}*)")
            all_ok = False
    return all_ok


def check_database() -> bool:
    print("\n" + "="*80)
    print("DATABASE & CACHE CHECK")
    print("="*80)

    packages = [
        ('psycopg2', 'PostgreSQL Driver', '2.9.9'),
        ('redis', 'Redis Client', '5.0.1'),
        ('celery', 'Celery', '5.3.4'),
    ]

    all_ok = True
    for pkg, name, ver in packages:
        success, version = check_package_version(pkg, ver)
        if success:
            print(f"✅ {name}: {version}")
        else:
            print(f"❌ {name} not installed or wrong version (needs ~{ver}*)")
            all_ok = False

    # Redis server ping test
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, socket_connect_timeout=2)
        r.ping()
        print("✅ Redis server running")
    except Exception as e:
        print(f"⚠️  Redis server not accessible: {e}")

    try:
        import psycopg2
        print("ℹ️  PostgreSQL driver installed (connection not tested)")
    except ImportError:
        print("❌ PostgreSQL driver not installed")
        all_ok = False
    return all_ok


def check_vector_db() -> bool:
    print("\n" + "="*80)
    print("VECTOR DATABASE CHECK")
    print("="*80)

    packages = [
        ('faiss', 'FAISS-CPU/GPU', '1.7.4'),
        ('pinecone', 'Pinecone Client', '2.2.4'),
        ('weaviate', 'Weaviate Client', '3.25.3'),
    ]

    all_ok = True
    for pkg, name, ver in packages:
        success, version = check_package_version(pkg, ver)
        if success:
            print(f"✅ {name}: {version}")
        else:
            print(f"❌ {name} not installed or wrong version (needs ~{ver}*)")
            all_ok = False
    return all_ok


def check_video_processing() -> bool:
    print("\n" + "="*80)
    print("VIDEO PROCESSING CHECK")
    print("="*80)

    packages = [
        ('cv2', 'OpenCV-Python-Headless', '4.10.0'),
        ('moviepy.editor', 'MoviePy', '1.0.3'),
        ('ffmpeg', 'FFmpeg-Python', '0.2.0'),
        ('PIL', 'Pillow', '9.5.0'),
    ]

    all_ok = True
    for pkg, name, ver in packages:
        success, version = check_package_version(pkg, ver)
        if success:
            print(f"✅ {name}: {version}")
        else:
            print(f"❌ {name} not installed or wrong version (needs ~{ver}*)")
            all_ok = False

    try:
        result = subprocess.run(['ffmpeg', '-version'],
                                capture_output=True, text=True, timeout=5)
        if result.returncode == 0 and result.stdout:
            ffmpeg_version = result.stdout.split('\n')[0]
            print(f"✅ System FFmpeg: {ffmpeg_version}")
        else:
            print("❌ System FFmpeg not found")
            all_ok = False
    except Exception:
        print("❌ System FFmpeg not found")
        all_ok = False

    return all_ok


def check_numpy_version() -> bool:
    print("\n" + "="*80)
    print("NUMPY VERSION CHECK")
    print("="*80)

    success, version = check_package_version('numpy', '1.26.')
    if success:
        print(f"✅ NumPy: {version}")
        major = int(version.split('.')[0])
        if major >= 2:
            print("⚠️  NumPy 2.x detected - may have compatibility issues")
        else:
            print("✅ NumPy 1.x (recommended)")
        return True
    else:
        print("❌ NumPy not installed")
        return False


def check_misc_packages() -> bool:
    print("\n" + "="*80)
    print("MISCELLANEOUS TOOLS CHECK")
    print("="*80)

    packages = [
        ('loguru', 'Loguru', '0.7.2'),
        ('python_dotenv', 'python-dotenv', '1.0.1'),
        ('requests', 'Requests', '2.32.3'),
        ('pytest', 'Pytest', '7.4.3'),
        ('pytest_asyncio', 'Pytest Asyncio', '0.21.1'),
        ('black', 'Black', '23.12.1'),
        ('flake8', 'Flake8', '6.1.0'),
        ('mypy', 'Mypy', '1.7.1'),
    ]

    all_ok = True
    for pkg, name, ver in packages:
        success, version = check_package_version(pkg.replace('_', '-'), ver)
        if success:
            print(f"✅ {name}: {version}")
        else:
            print(f"❌ {name} not installed or wrong version (needs ~{ver}*)")
            all_ok = False
    return all_ok


def generate_summary(results: Dict[str, bool]) -> int:
    print("\n" + "="*80)
    print("VERIFICATION SUMMARY")
    print("="*80)

    total = len(results)
    passed = sum(value or 0 for value in results.values())

    print(f"\nTotal Checks: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")

    if passed == total:
        print("\n✅ ALL CHECKS PASSED - System ready for omgen")
        return 0
    elif passed > total * 0.8:
        print("\n⚠️  MOST CHECKS PASSED - System mostly ready, review warnings")
        return 0
    else:
        print("\n❌ MULTIPLE FAILURES - Review errors and install missing packages")
        return 1


def main() -> int:
    print("="*80)
    print("OMGEN DEPENDENCY VERIFICATION")
    print("="*80)
    print()

    results = {}
    results['python'] = check_python_version()
    results['torch'] = check_torch_ecosystem()
    results['ai'] = check_ai_packages()
    results['web'] = check_web_framework()
    results['database'] = check_database()
    results['vector'] = check_vector_db()
    results['video'] = check_video_processing()
    results['numpy'] = check_numpy_version()
    results['misc'] = check_misc_packages()

    return generate_summary(results)


if __name__ == '__main__':
    sys.exit(main())

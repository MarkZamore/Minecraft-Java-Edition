"""Resolve and authenticate the Mojang and Fabric build inputs."""
import concurrent.futures, hashlib, json, os, sys, time, urllib.request
from pathlib import Path
cache = Path(sys.argv[1]).resolve()
cache.mkdir(exist_ok=True, parents=True)
def fetch(row):
    p = cache / row['name']
    if p.parent != cache or not row['url'].startswith("https://"):
        raise ValueError(row['name'])
    if not p.exists():
        for attempt in range(3):
            try:
                with urllib.request.urlopen(row['url'], timeout=120) as response:
                    data = response.read()
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
        if hashlib.sha256(data).hexdigest() != row['sha256']:
            raise ValueError(p.name)
        p.write_bytes(data)
    if hashlib.sha256(p.read_bytes()).hexdigest() != row['sha256']:
        raise ValueError(p.name)
    return str(p)
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    paths = list(pool.map(fetch, json.loads(Path(__file__).with_name('inputs.json').read_bytes())))
(cache/'classpath.txt').write_text(os.pathsep.join(paths), encoding='utf8')

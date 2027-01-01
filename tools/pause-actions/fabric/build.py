"""Build the client-only Fabric 26.4.1 pause actions with JDK 25."""
import argparse, json, os, subprocess, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMMON = ROOT.parent / 'src/main/java/lanmc/pauseactions'
VERSION = '1.1.0'
MOD = 'lanmc_pause_actions'


def build(cp, output):
    classes = output / 'classes'
    classes.mkdir(parents=True, exist_ok=False)
    files = [COMMON / 'SteamWorldDiscovery.java', COMMON / 'mixin/ButtonActionAccessor.java',
             *sorted((ROOT / 'src').rglob('*.java'))]
    subprocess.run(['javac','--release','25','-proc:none','-encoding','UTF-8','-classpath',
                    cp.read_text(encoding='utf8').strip(),'-d',str(classes),*map(str,files)],check=True)
    contract = (ROOT / 'contract.json').read_bytes()
    doc = json.loads(contract)
    if doc['modVersion'] != VERSION or doc['modId'] != MOD:
        raise ValueError('Unexpected pause actions identity')
    mixins = 'lanmc-pause-actions.mixins.json'
    metadata = dict(schemaVersion=1,id=MOD,version=VERSION,name='Pause Menu Actions',environment='client',license='MIT',
                    contact={'homepage':doc['projectUrl']}, mixins=[mixins],
                    depends={'fabricloader':'>=0.20.1','minecraft':'26.4.1','java':'>=25'})
    config = {'required':True,'minVersion':'0.8.7','package':'lanmc.pauseactions.mixin',
              'compatibilityLevel':'JAVA_25','client':['ButtonActionAccessor','PauseScreenMixin'],
              'injectors':{'defaultRequire':1}}
    entries = {'META-INF/LICENSE.txt':(ROOT.parent/'src/main/resources/META-INF/LICENSE.txt').read_bytes(),'fabric.mod.json':json.dumps(metadata,indent=2).encode(),
               'META-INF/lanmc-pause-actions.json':contract,mixins:json.dumps(config,indent=2).encode()}
    for locale, label in [('en_us','Report Players'), ('ru_ru','Жалобы')]:
        entries[f'assets/{MOD}/lang/{locale}.json'] = json.dumps({'lanmc.pause.reports':label}).encode()
    entries.update({p.relative_to(classes).as_posix():p.read_bytes() for p in classes.rglob('*.class')})
    with zipfile.ZipFile(output / Path(doc['artifactPath']).name,'w') as z:
        for name,data in sorted(entries.items()):
            entry = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            # Pin the central directory creator byte for identical Windows and Linux output.
            entry.create_system = 0
            z.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('classpath',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    build(args.classpath,args.output)

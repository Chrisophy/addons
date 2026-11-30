# -*- coding: utf-8 -*-
# zusatzmetall | IT('s) Possible
# 2026.11.30
import gzip, hashlib, os, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

WURZEL = os.path.dirname(os.path.abspath(__file__))
ZIPS = os.path.join(WURZEL, 'zips')


def version_key(v):
    return [int(x) if x.isdigit() else x for x in re.split(r'[.\-_]', v)]


def lese_zip(pfad):
    with zipfile.ZipFile(pfad) as z:
        namen = [n for n in z.namelist() if n.count('/') == 1 and n.endswith('/addon.xml')]
        if not namen:
            return None
        text = z.read(namen[0]).decode('utf-8-sig')
        text = re.sub(r'&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)', '&amp;', text)
        wurzel = ET.fromstring(text)
        ordner = namen[0].split('/')[0]
        beigaben = {}
        for n in z.namelist():
            if n.startswith(ordner + '/') and n.lower().rsplit('/', 1)[-1] in ('icon.png', 'fanart.jpg', 'icon.jpg', 'fanart.png'):
                if n.count('/') == 1:
                    beigaben[n.rsplit('/', 1)[-1]] = z.read(n)
    return wurzel.get('id'), wurzel.get('version'), text, beigaben


def einsortieren():
    neu = 0
    for name in sorted(os.listdir(WURZEL)):
        quelle = os.path.join(WURZEL, name)
        if not (os.path.isfile(quelle) and name.lower().endswith('.zip')):
            continue
        info = lese_zip(quelle)
        if not info or not info[0] or not info[1]:
            print('uebersprungen (kein addon.xml):', name)
            continue
        aid, ver, _, beigaben = info
        ziel = os.path.join(ZIPS, aid)
        os.makedirs(ziel, exist_ok=True)
        shutil.move(quelle, os.path.join(ziel, '%s-%s.zip' % (aid, ver)))
        for dn, daten in beigaben.items():
            with open(os.path.join(ziel, dn), 'wb') as f:
                f.write(daten)
        neu += 1
        print('einsortiert:', aid, ver)
    return neu


def index_bauen():
    eintraege = []
    if not os.path.isdir(ZIPS):
        return 0
    for aid in sorted(os.listdir(ZIPS)):
        ordner = os.path.join(ZIPS, aid)
        if not os.path.isdir(ordner):
            continue
        beste = None
        for dn in os.listdir(ordner):
            m = re.match(re.escape(aid) + r'-(.+)\.zip$', dn)
            if m and (beste is None or version_key(m.group(1)) > version_key(beste[0])):
                beste = (m.group(1), dn)
        if not beste:
            continue
        try:
            info = lese_zip(os.path.join(ordner, beste[1]))
        except Exception as ex:
            print('uebersprungen (addon.xml defekt):', beste[1], ex)
            continue
        if not info:
            continue
        text = re.sub(r'^\s*<\?xml[^>]*\?>\s*', '', info[2]).strip()
        eintraege.append(text)
    xml = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n' + '\n'.join(eintraege) + '\n</addons>\n'
    daten = xml.encode('utf-8')
    with open(os.path.join(ZIPS, 'addons.xml'), 'wb') as f:
        f.write(daten)
    with open(os.path.join(ZIPS, 'addons.xml.md5'), 'w') as f:
        f.write(hashlib.md5(daten).hexdigest())
    with gzip.open(os.path.join(ZIPS, 'addons.xml.gz'), 'wb') as f:
        f.write(daten)
    return len(eintraege)


if __name__ == '__main__':
    os.makedirs(ZIPS, exist_ok=True)
    einsortieren()
    print('Addons im Index:', index_bauen())

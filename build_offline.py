#!/usr/bin/env python3
"""Builds a single-file offline copy of Med Arena.
Usage: python3 build_offline.py source.html output.html
Needs internet once, at build time. SPDX-License-Identifier: GPL-3.0-or-later"""
import base64, io, re, sys, tarfile, urllib.request

def package(name, version):
    url = f'https://registry.npmjs.org/{name}/-/{name.split("/")[-1]}-{version}.tgz'
    tar = tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(url).read()))
    return lambda path: tar.extractfile('package/' + path).read()

three = package('three', '0.128.0')
font = package('@fontsource/ibm-plex-sans-arabic', '5.1.0')
html = open(sys.argv[1], encoding='utf-8').read()

def swap(pattern, text):
    global html
    html, n = re.subn(pattern, lambda _: text, html)
    assert n == 1, f'expected one match: {pattern}'

for tag, path in [('three.min.js', 'build/three.min.js'),
                  ('GLTFLoader.js', 'examples/js/loaders/GLTFLoader.js'),
                  ('OrbitControls.js', 'examples/js/controls/OrbitControls.js')]:
    code = three(path).decode().replace('</script', '<\\/script')
    swap(rf'<script src="https://[^"]*/{re.escape(tag)}"></script>', f'<script>\n{code}\n</script>')

faces = []
for weight in (400, 700):
    css = font(f'{weight}.css').decode()
    css = re.sub(r",\s*url\([^)]*\.woff\)\s*format\('woff'\)", '', css)
    css = re.sub(r'url\(\./(files/[^)]*\.woff2)\)', lambda m:
                 'url(data:font/woff2;base64,' + base64.b64encode(font(m[1])).decode() + ')', css)
    faces.append(css)
swap(r'<link\s+rel="stylesheet"\s+href="https://fonts\.googleapis\.com[^"]*"\s*/>',
     '<style>\n' + ''.join(faces) + '</style>')

notices = ('Third-party components bundled in this file\n\n--- Three.js r128 ---\n' + three('LICENSE').decode()
           + '\n--- IBM Plex Sans Arabic ---\n' + font('LICENSE').decode()).replace('--!>', '').replace('-->', '')
swap(r'<html lang="ar" dir="rtl">', f'<!--\n{notices}\n-->\n<html lang="ar" dir="rtl">')
open(sys.argv[2], 'w', encoding='utf-8').write(html)

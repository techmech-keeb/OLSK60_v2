#!/usr/bin/env python3
"""公開の文書の検査。

確かめること:
  1. 文書の中のリンク先のファイルと見出し（アンカー）があること
  2. 手順・一覧のページが行数の目安を超えていないこと
  3. そろえると決めた言葉の、使わない形が残っていないこと

使い方: python3 tools/docs-check/check_docs.py
"""
import os
import re
import sys
import unicodedata

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PAGES = ['README.md', 'firmware/README.md'] + sorted(
    'docs/' + f for f in os.listdir(os.path.join(ROOT, 'docs')) if f.endswith('.md'))
MAX_LINES = 150
# 使わない形 → そろえる形
TERMS = {
    'Depress': '押し込みクリック',
    '押し下げクリック': '押し込みクリック',
    'デフォルト': '出荷時',
    '工場出荷': '出荷時の状態',
    'ブートローダーモード': '書き込みモード',
    'オートマウスレイヤー': 'オートレイヤー',
    '3-Split-Space': '3-Split Space',
    '5-Split-Space': '5-Split Space',
    '3 分割': '3-Split Space',
    '5 分割': '5-Split Space',
    'キー配列': 'キーマップ',
    'キーの並び': 'キーマップ',
    'キー配置': 'キーマップ（物理的な並びは「レイアウト」）',
    'スイッチプレート': 'トッププレート',
    'PCB': 'メイン基板',
    'Oリング': 'O リング',
    'バックスペース': 'Backspace',
    'エンター': 'Enter',
    '／': ' / ',
}


def slug(heading):
    """GitHub が見出しから作るアンカーと同じ形にする。"""
    text = re.sub(r'`|\*', '', heading).strip().lower()
    kept = [c for c in text
            if c in '-_ ' or unicodedata.category(c)[0] in ('L', 'N', 'M')]
    return ''.join(kept).replace(' ', '-')


def anchors(path):
    found, counts, fenced = set(), {}, False
    for line in open(path, encoding='utf-8'):
        if line.startswith('```'):
            fenced = not fenced
        m = None if fenced else re.match(r'#{1,6}\s+(.*)', line)
        if m:
            base = slug(m.group(1))
            n = counts.get(base, 0)
            counts[base] = n + 1
            found.add(base if n == 0 else '%s-%d' % (base, n))
    return found


def main():
    errors = []
    for page in PAGES:
        path = os.path.join(ROOT, page)
        text = open(path, encoding='utf-8').read()
        lines = text.splitlines()
        if len(lines) > MAX_LINES:
            errors.append('%s: %d 行（目安は %d 行まで）' % (page, len(lines), MAX_LINES))
        for no, line in enumerate(lines, 1):
            for bad, good in TERMS.items():
                if bad in line:
                    errors.append('%s:%d: 「%s」→「%s」' % (page, no, bad, good))
            for target in re.findall(r'\]\(([^)\s]+)\)', line):
                if re.match(r'[a-z]+:', target):
                    continue
                file_part, _, anchor = target.partition('#')
                dest = path if not file_part else os.path.normpath(
                    os.path.join(os.path.dirname(path), file_part))
                if not os.path.exists(dest):
                    errors.append('%s:%d: リンク先が無い: %s' % (page, no, target))
                elif anchor and dest.endswith('.md') and anchor not in anchors(dest):
                    errors.append('%s:%d: 見出しが無い: %s' % (page, no, target))
    for e in errors:
        print(e)
    print('NG: %d 件' % len(errors) if errors else 'OK: %d ページ' % len(PAGES))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())

# Gera traducao/ui_en.tsv: frases de interface únicas dos 3 jogos (campo, ocorrências, jogos, texto)
import re, collections, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLHAS = {'m_text', 'm_Text', 'dialogue', 'levelName', 'hint', 'artistStatement', 'description',
          'labelName', 'unlockedLabel', 'completeableLabel', 'challengeLabel', 'label', 'promptContent',
          'petShopHint', 'modShopHint', 'dyeShopHint', 'disclaimerActive', 'disclaimerOver',
          'bindingPromptText', 'nextHexIndicatorContent', 'displayName', 'customText'}
# 'name' só nestes contextos
NOME_OK = re.compile(r'(Records\._values\[\d+\]\.name$)|(\.(warning|pullWarning|escapeWarning|transitionWarning|bellyHitHint|popInDialogue_\w+|warningPopIn_\w+)\.name$)|(Dialogue\[\d+\]\.name$)|(dialogueContent\[\d+\]\.name$)')
IGNORA_TXT = re.compile(r'^(New Text|Text|Button|Label|\d+|[\d\W]+)$')

def folha(p):
    return re.sub(r'\[\d+\]', '', p).split('.')[-1]

def main():
    occ = collections.Counter(); jogos = collections.defaultdict(set); campo = {}
    for j in ('dt', 'ns', 'tw'):
        for l in open(RAIZ + f'/extraido/{j}.tsv', encoding='utf-8'):
            r = l.rstrip('\n').split('\t')
            if len(r) < 5 or r[2] in ('Story', 'TextAsset'): continue
            p, s = r[3], r[4]
            f = folha(p)
            ok = (f in FOLHAS and 'PersistentCalls' not in p) or (f == 'name' and NOME_OK.search(p))
            if f == 'm_Text' and '.m_Options' in p: ok = True
            if not ok or IGNORA_TXT.match(s.strip()): continue
            occ[s] += 1; jogos[s].add(j); campo.setdefault(s, f)
        for l in open(RAIZ + f'/extraido/calls_{j}.tsv', encoding='utf-8'):
            m, c, n, s = l.rstrip('\n').split('\t')
            if m in ('set_text', 'ProcessText') and not IGNORA_TXT.match(s.strip()):
                occ[s] += int(n); jogos[s].add(j); campo.setdefault(s, 'call:' + m)
    with open(RAIZ + '/traducao/ui_en.tsv', 'w', encoding='utf-8', newline='\n') as fo:
        for i, s in enumerate(sorted(occ, key=lambda x: (campo[x], x.lower()))):
            fo.write(f"U{i+1:04d}\t{campo[s]}\t{occ[s]}\t{''.join(sorted(jogos[s]))}\t{s}\n")
    print(len(occ), sum(len(s) for s in occ))
    print(collections.Counter(campo.values()).most_common())

main()
